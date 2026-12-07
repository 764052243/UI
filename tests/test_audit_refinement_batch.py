"""Synthetic multi-source refinement tests; no private design files."""
import copy
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit_refinement_batch as batch


class RefinementBatchTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.plan_sha = "a" * 64
        self.plan = {"schema_version": "1.0", "expected_count": 2, "inputs": [], "tasks": []}
        self.execution = {"plan_sha256": self.plan_sha, "outputs": []}
        clean = Image.new("RGBA", (8, 6), (210, 220, 230, 255))
        clean.paste((125, 135, 145, 255), (5, 2, 7, 4))
        self.input("component", clean, "approved_source")
        self.input("marked", clean, "annotation")
        for key, color in (("a", (20, 60, 90, 255)), ("b", (35, 70, 85, 255))):
            before = clean.copy()
            before.paste(color, (0, 0, 4, 6))
            before.paste((255, 255, 255, 255), (5, 2, 7, 4))
            self.input(key, before, "approved_source")
            task = {"id": key, "baseline_id": key, "canvas": [8, 6],
                    "output_path": key + "-out.png", "method": "local_pixel_edit",
                    "blocked_methods": ["whole_image_generation"],
                    "edit": {"schema_version": "1.0", "baseline_reference_id": key, "target_id": key,
                             "allowed_regions": [[5, 2, 2, 2]], "protected_regions": [[4, 0, 4, 2]],
                             "pixel_tolerance": 0},
                    "protected_sources": [{"id": "panel", "source_id": "component",
                                           "rect": [4, 0, 4, 2], "source_rect": [4, 0, 4, 2]}],
                    "repair_targets": [{"id": "defect", "source_id": "component",
                                        "rect": [5, 2, 2, 2], "source_rect": [5, 2, 2, 2]}]}
            self.plan["tasks"].append(task)
            after = before.copy()
            after.paste(clean.crop((5, 2, 7, 4)), (5, 2))
            after.save(self.root / task["output_path"])
            self.execution["outputs"].append({"id": key, "baseline_id": key, "method": task["method"],
                                              "path": task["output_path"],
                                              "sha256": batch.digest(self.root / task["output_path"])})

    def input(self, key, im, role):
        path = self.root / (key + ".png")
        im.save(path)
        self.plan["inputs"].append({"id": key, "path": path.name, "role": role, "sha256": batch.digest(path)})

    def audit(self):
        return batch.audit(self.root, self.plan, self.plan_sha, self.execution)

    def rewrite(self, key, image):
        record = next(r for r in self.execution["outputs"] if r["id"] == key)
        path = self.root / record["path"]
        image.save(path)
        record["sha256"] = batch.digest(path)

    def test_preflight_and_independent_repairs_pass(self):
        pre = batch.audit(self.root, self.plan, self.plan_sha)
        self.assertEqual(pre["status"], "PASS")
        result = self.audit()
        self.assertEqual(result["status"], "PASS", result)
        self.assertFalse(result["release_verified"])

    def test_annotation_cannot_replace_baseline(self):
        self.plan["tasks"][0]["baseline_id"] = "marked"
        with self.assertRaisesRegex(ValueError, "annotation/reference"):
            self.audit()

    def test_known_failed_path_blocked(self):
        self.plan["tasks"][0]["method"] = "whole_image_generation"
        with self.assertRaisesRegex(ValueError, "known failed method"):
            self.audit()

    def test_wrong_baseline_binding(self):
        self.execution["outputs"][0]["baseline_id"] = "b"
        with self.assertRaisesRegex(ValueError, "wrong task baseline"):
            self.audit()

    def test_missing_independent_output(self):
        self.execution["outputs"].pop()
        with self.assertRaisesRegex(ValueError, "missing or extra"):
            self.audit()

    def test_residual_defect_even_with_some_pixel_change(self):
        im = batch.micro.read_png(self.root / "a-out.png")
        im.putpixel((5, 2), (255, 255, 255, 255))
        self.rewrite("a", im)
        result = self.audit()
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(result["tasks"][0]["pixel_diff"]["target_effect_verified"])
        self.assertIn("repair_targets mismatch: defect", result["tasks"][0]["errors"])

    def test_wrong_background_pixels_rejected(self):
        im = batch.micro.read_png(self.root / "a-out.png")
        im.paste((35, 70, 85, 255), (0, 0, 4, 6))
        self.rewrite("a", im)
        # Different file encoding does not excuse identical decoded pixels.
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.audit()

    def test_frozen_component_drift_rejected(self):
        im = batch.micro.read_png(self.root / "a-out.png")
        im.putpixel((4, 0), (0, 0, 0, 255))
        self.rewrite("a", im)
        result = self.audit()
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("protected_sources mismatch: panel", result["tasks"][0]["errors"])

    def test_changed_input_bytes_rejected(self):
        (self.root / "a.png").write_bytes(b"modified")
        with self.assertRaisesRegex(ValueError, "input SHA256 mismatch"):
            self.audit()

    def test_changed_plan_hash_rejected(self):
        self.execution["plan_sha256"] = "b" * 64
        with self.assertRaisesRegex(ValueError, "preflight plan SHA256"):
            self.audit()


if __name__ == "__main__":
    unittest.main()
