"""Synthetic regression fixtures only; no private user artwork is committed."""
import importlib.util
import tempfile
import unittest
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_soft_shadow_preservation.py"
spec = importlib.util.spec_from_file_location("audit_soft_shadow_preservation", SCRIPT)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class SoftShadowPreservationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for folder in ("assets", "source", "preview", "reports"):
            (self.root / folder).mkdir()

    def make_shadow(self, size, blur_radius):
        mask = Image.new("L", size, 0)
        draw = ImageDraw.Draw(mask)
        w, h = size
        draw.polygon([(w * .22, h * .40), (w * .63, h * .31),
                      (w * .78, h * .53), (w * .57, h * .72),
                      (w * .30, h * .66)], fill=210)
        draw.ellipse((w * .52, h * .44, w * .82, h * .78), fill=235)
        alpha = mask.filter(ImageFilter.GaussianBlur(blur_radius))
        layer = Image.new("RGBA", size, (28, 35, 42, 0))
        layer.putalpha(alpha)
        return layer

    def composite(self, layer, size):
        background = Image.new("RGBA", size, (18, 25, 32, 255))
        return Image.alpha_composite(background, layer)

    def write_case(self, source, exported=None, offset=(0, 0), candidate=None,
                   source_kind="layer_export", edge_policy="closed"):
        source_path = self.root / "source/shadow.png"
        asset_path = self.root / "assets/shadow.png"
        reference_path = self.root / "preview/reference.png"
        candidate_path = self.root / "preview/candidate.png"
        source.save(source_path)
        (exported or source).save(asset_path)
        self.composite(source, source.size).save(reference_path)
        if candidate is None:
            placed = Image.new("RGBA", source.size, (0, 0, 0, 0))
            placed.alpha_composite(exported or source, offset)
            candidate = self.composite(placed, source.size)
        candidate.save(candidate_path)
        item = {"asset_path": "assets/shadow.png", "source_kind": source_kind,
                "edge_policy": edge_policy, "soft_edge_required": True}
        if source_kind == "layer_export":
            item.update({"source_layer_path": "source/shadow.png", "offset_xy": list(offset)})
        self.plan = {"schema_version": "1.0", "assets": [item],
                     "composite": {"reference_path": "preview/reference.png",
                                   "candidate_path": "preview/candidate.png"}}
        return audit.check(self.root, self.plan)

    def test_varied_canvas_sizes_blur_radii_and_irregular_shapes_pass(self):
        cases = [((240, 160), 4), ((420, 280), 13), ((640, 360), 27)]
        for size, radius in cases:
            with self.subTest(size=size, radius=radius):
                source = self.make_shadow(size, radius)
                result = self.write_case(source)
                self.assertEqual(result["status"], "PASS", result["failures"])
                self.assertEqual(result["assets"][0]["source_integrity"]["different_alpha_pixels"], 0)
                self.assertGreater(result["assets"][0]["partial_alpha_pixels"], 0)
                self.assertEqual(result["composite"]["changed_pixels_over_tolerance"], 0)

    def test_fixed_38px_crop_fails_when_diffusion_extends_beyond_crop(self):
        source = self.make_shadow((420, 280), 27)
        exported = source.crop((38, 38, source.width - 38, source.height - 38))
        result = self.write_case(source, exported=exported, offset=(38, 38))
        self.assertEqual(result["status"], "FAIL")
        self.assertGreater(result["assets"][0]["source_integrity"]["missing_source_visible_pixels"], 0)

    def test_hard_alpha_zeroing_fails_even_with_padding(self):
        source = self.make_shadow((420, 280), 13)
        exported = source.copy()
        alpha = exported.getchannel("A")
        draw = ImageDraw.Draw(alpha)
        draw.rectangle((0, 0, 80, exported.height - 1), fill=0)
        exported.putalpha(alpha)
        result = self.write_case(source, exported=exported)
        self.assertEqual(result["status"], "FAIL")
        self.assertGreater(result["assets"][0]["source_integrity"]["different_alpha_pixels"], 0)

    def test_hard_edged_alpha_is_rejected_for_soft_shadow(self):
        size = (240, 160)
        mask = Image.new("L", size, 0)
        ImageDraw.Draw(mask).polygon([(50, 50), (180, 40), (190, 110), (80, 130)], fill=255)
        source = Image.new("RGBA", size, (30, 40, 50, 0))
        source.putalpha(mask)
        result = self.write_case(source)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("no partial-alpha" in x["message"] for x in result["failures"]))

    def test_composite_seam_mismatch_fails_even_when_asset_layer_is_exact(self):
        source = self.make_shadow((240, 160), 8)
        candidate = self.composite(source, source.size)
        draw = ImageDraw.Draw(candidate)
        draw.line((0, 80, 239, 80), fill=(255, 0, 0, 255), width=2)
        result = self.write_case(source, candidate=candidate)
        self.assertEqual(result["status"], "FAIL")
        self.assertFalse(result["composite"]["pass"])

    def test_flattened_reconstruction_can_only_pass_with_composite_evidence(self):
        source = self.make_shadow((240, 160), 8)
        result = self.write_case(source, source_kind="reconstructed")
        self.assertEqual(result["status"], "PASS", result["failures"])
        self.assertIsNone(result["assets"][0]["source_integrity"])
        self.assertTrue(result["manual_visual_review_required"])

    def test_closed_asset_touching_canvas_edge_fails(self):
        source = self.make_shadow((240, 160), 8)
        alpha = source.getchannel("A")
        crop = alpha.crop(alpha.getbbox())
        edge_alpha = Image.new("L", source.size, 0)
        edge_alpha.paste(crop, (0, 0))
        source.putalpha(edge_alpha)
        result = self.write_case(source)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("touches export canvas edge" in x["message"] for x in result["failures"]))

    def test_intentional_bleed_requires_a_reason(self):
        source = self.make_shadow((240, 160), 8)
        alpha = source.getchannel("A")
        crop = alpha.crop(alpha.getbbox())
        edge_alpha = Image.new("L", source.size, 0)
        edge_alpha.paste(crop, (0, 0))
        source.putalpha(edge_alpha)
        result = self.write_case(source, edge_policy="intentional_bleed")
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("bleed_reason is required" in x["message"] for x in result["failures"]))

    def test_tolerance_requires_a_reason(self):
        source = self.make_shadow((240, 160), 8)
        self.write_case(source)
        self.plan["composite"]["max_channel_delta"] = 2
        with self.assertRaisesRegex(ValueError, "tolerance_reason"):
            audit.check(self.root, self.plan)

    def test_roi_outside_canvas_is_rejected(self):
        source = self.make_shadow((240, 160), 8)
        self.write_case(source)
        self.plan["composite"]["roi_xywh"] = [200, 120, 80, 60]
        with self.assertRaisesRegex(ValueError, "outside the image canvas"):
            audit.check(self.root, self.plan)


if __name__ == "__main__":
    unittest.main()
