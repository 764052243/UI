#!/usr/bin/env python3
"""Read-only QA for soft-shadow/glow cutouts.

Checks that a layer export preserves its source RGBA pixels at the declared
placement and that the assembled composite matches a same-canvas reference.
It does not extract, blur, recolor, threshold, or repair shadows. Pillow needed.
"""
import argparse
import json
import sys
from pathlib import Path, PurePosixPath
from PIL import Image, ImageChops, UnidentifiedImageError


def safe_file(root, value, label):
    if not isinstance(value, str) or not value or "\\" in value or ":" in value:
        raise ValueError(label + " must be a POSIX relative path")
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(label + " must not be absolute or traverse directories")
    target = root / value
    if not target.is_file():
        raise ValueError(label + " missing: " + value)
    return target


def load_rgba(path, label):
    try:
        with Image.open(path) as source:
            if source.format != "PNG":
                raise ValueError(label + " must be PNG: " + str(path))
            source.load()
            return source.convert("RGBA")
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("cannot decode " + label + ": " + str(exc)) from exc


def alpha_summary(image):
    alpha = image.getchannel("A")
    bbox = alpha.getbbox()
    if bbox is None:
        raise ValueError("soft-shadow asset is fully transparent")
    hist = alpha.histogram()
    partial = sum(hist[1:255])
    return {
        "canvas_px": list(image.size),
        "alpha_bbox_xyxy": list(bbox),
        "alpha_range": list(alpha.getextrema()),
        "partial_alpha_pixels": partial,
        "visible_alpha_pixels": sum(hist[1:]),
        "touches_canvas_edge": {
            "left": bbox[0] == 0,
            "top": bbox[1] == 0,
            "right": bbox[2] == image.width,
            "bottom": bbox[3] == image.height,
        },
    }


def compare_layer_at_offset(source, exported, offset_xy):
    """Compare all source/export RGBA pixels after placing export on source canvas."""
    ox, oy = offset_xy
    different_alpha = 0
    different_visible_rgb = 0
    missing_source_visible = 0
    extra_export_visible = 0
    for sy in range(source.height):
        ey = sy - oy
        for sx in range(source.width):
            ex = sx - ox
            src = source.getpixel((sx, sy))
            if 0 <= ex < exported.width and 0 <= ey < exported.height:
                out = exported.getpixel((ex, ey))
            else:
                out = (0, 0, 0, 0)
            if src[3] != out[3]:
                different_alpha += 1
            if src[3] > 0 and out[3] > 0 and src[:3] != out[:3]:
                different_visible_rgb += 1
            if src[3] > 0 and out[3] == 0:
                missing_source_visible += 1
            if src[3] == 0 and out[3] > 0:
                extra_export_visible += 1
    # Also detect exported visible pixels extending beyond the source canvas.
    for ey in range(exported.height):
        sy = oy + ey
        for ex in range(exported.width):
            sx = ox + ex
            if not (0 <= sx < source.width and 0 <= sy < source.height):
                if exported.getpixel((ex, ey))[3] > 0:
                    extra_export_visible += 1
    total = source.width * source.height
    exact = (different_alpha == 0 and different_visible_rgb == 0 and
             missing_source_visible == 0 and extra_export_visible == 0)
    return {
        "pass": exact,
        "source_canvas_px": list(source.size),
        "export_canvas_px": list(exported.size),
        "export_offset_xy": [ox, oy],
        "different_alpha_pixels": different_alpha,
        "different_visible_rgb_pixels": different_visible_rgb,
        "missing_source_visible_pixels": missing_source_visible,
        "extra_export_visible_pixels": extra_export_visible,
        "different_alpha_fraction": round(different_alpha / total, 8),
        "reason": "source RGBA preserved exactly" if exact else
                  "export differs from source layer; shadow pixels/alpha/color may be clipped or altered",
    }


def compare_composites(root, spec):
    if not isinstance(spec, dict):
        raise ValueError("composite evidence is required; include reference_path and candidate_path")
    ref_path = safe_file(root, spec.get("reference_path"), "composite.reference_path")
    cand_path = safe_file(root, spec.get("candidate_path"), "composite.candidate_path")
    reference = load_rgba(ref_path, "reference composite")
    candidate = load_rgba(cand_path, "candidate composite")
    if reference.size != candidate.size:
        raise ValueError("reference and candidate composites must have identical canvas dimensions")
    roi = spec.get("roi_xywh", [0, 0, reference.width, reference.height])
    if (not isinstance(roi, list) or len(roi) != 4 or
            any(type(v) is not int for v in roi)):
        raise ValueError("composite.roi_xywh must be [x, y, width, height] integers")
    x, y, width, height = roi
    if x < 0 or y < 0 or width <= 0 or height <= 0 or x + width > reference.width or y + height > reference.height:
        raise ValueError("composite ROI is outside the image canvas")
    tolerance = spec.get("max_channel_delta", 0)
    if type(tolerance) is not int or not 0 <= tolerance <= 255:
        raise ValueError("composite.max_channel_delta must be integer 0..255")
    if tolerance > 0 and not str(spec.get("tolerance_reason", "")).strip():
        raise ValueError("tolerance_reason is required when max_channel_delta is greater than zero")
    ref_roi = reference.crop((x, y, x + width, y + height))
    cand_roi = candidate.crop((x, y, x + width, y + height))
    ref_bytes = ref_roi.tobytes()
    cand_bytes = cand_roi.tobytes()
    changed = 0
    total_delta = 0
    max_delta = 0
    for index in range(0, len(ref_bytes), 4):
        before = ref_bytes[index:index + 4]
        after = cand_bytes[index:index + 4]
        channel_delta = [abs(before[3] - after[3])]
        if before[3] > 0 or after[3] > 0:
            channel_delta.extend(abs(before[i] - after[i]) for i in range(3))
        pixel_delta = max(channel_delta)
        max_delta = max(max_delta, pixel_delta)
        total_delta += pixel_delta
        if pixel_delta > tolerance:
            changed += 1
    total = width * height
    return {
        "pass": changed == 0,
        "canvas_px": list(reference.size),
        "roi_xywh": roi,
        "max_channel_delta_observed": max_delta,
        "allowed_max_channel_delta": tolerance,
        "changed_pixels_over_tolerance": changed,
        "changed_pixel_fraction": round(changed / total, 8),
        "mean_max_channel_delta": round(total_delta / total, 4),
        "tolerance_reason": spec.get("tolerance_reason"),
    }


def check(root, plan):
    if not isinstance(plan, dict) or plan.get("schema_version") != "1.0":
        raise ValueError("unsupported soft-shadow plan schema_version; expected 1.0")
    assets = plan.get("assets")
    if not isinstance(assets, list) or not assets:
        raise ValueError("assets must be a nonempty list")
    reports, failures = [], []
    for item in assets:
        if not isinstance(item, dict):
            raise ValueError("each asset must be an object")
        asset_path = safe_file(root, item.get("asset_path"), "asset_path")
        exported = load_rgba(asset_path, "exported asset")
        report = alpha_summary(exported)
        source_kind = item.get("source_kind")
        if source_kind not in ("layer_export", "masked", "reconstructed"):
            raise ValueError("source_kind must be layer_export, masked, or reconstructed")
        edge_policy = item.get("edge_policy", "closed")
        if edge_policy not in ("closed", "intentional_bleed"):
            raise ValueError("edge_policy must be closed or intentional_bleed")
        errors = []
        if item.get("soft_edge_required", True) and report["partial_alpha_pixels"] == 0:
            errors.append("soft edge required but exported PNG has no partial-alpha pixels")
        touches_edge = any(report["touches_canvas_edge"].values())
        if edge_policy == "closed" and touches_edge:
            errors.append("visible alpha touches export canvas edge; possible hard crop of shadow/glow")
        if edge_policy == "intentional_bleed" and touches_edge and not str(item.get("bleed_reason", "")).strip():
            errors.append("bleed_reason is required when visible alpha intentionally touches the export canvas edge")
        source_check = None
        if source_kind == "layer_export":
            source_path = safe_file(root, item.get("source_layer_path"), "source_layer_path")
            source = load_rgba(source_path, "source layer")
            if source.getchannel("A").getextrema()[0] == 255:
                raise ValueError("source_layer_path must be an isolated transparent RGBA layer, not an opaque screenshot")
            offset = item.get("offset_xy")
            if (not isinstance(offset, list) or len(offset) != 2 or
                    any(type(v) is not int for v in offset)):
                raise ValueError("offset_xy must be [x, y] integers for layer_export")
            source_check = compare_layer_at_offset(source, exported, offset)
            if not source_check["pass"]:
                errors.append(source_check["reason"])
        elif item.get("source_layer_path") or item.get("offset_xy") is not None:
            raise ValueError("source_layer_path/offset_xy are only valid for layer_export")
        report.update({
            "asset_path": item.get("asset_path"),
            "source_kind": source_kind,
            "edge_policy": edge_policy,
            "source_integrity": source_check,
            "errors": errors,
            "status": "FAIL" if errors else "PASS",
        })
        reports.append(report)
        failures.extend({"asset": item.get("asset_path"), "message": message} for message in errors)
    composite = compare_composites(root, plan.get("composite"))
    if not composite["pass"]:
        failures.append({"composite": True, "message": "assembled composite differs from reference in the declared review ROI"})
    return {
        "status": "FAIL" if failures else "PASS",
        "assets": reports,
        "composite": composite,
        "failures": failures,
        "automated_checks_passed": not failures,
        "quality_verified": False,
        "manual_visual_review_required": True,
        "photoshop_executed": False,
        "notes": [
            "No fixed pixel padding, blur radius, or alpha threshold is used to define the extraction boundary.",
            "For layer_export, exact source RGBA comparison detects clipped, recolored, blurred, or alpha-truncated pixels.",
            "For masked/reconstructed assets, source-layer pixel conservation is not provable; the composite comparison is required and manual golden-master review remains mandatory.",
            "The composite ROI is a review region, not an asset crop boundary.",
            "PASS means the declared automated comparisons passed; it does not claim Photoshop ran or user acceptance was obtained."
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
        result = check(args.root, plan)
        code = 0 if result["status"] == "PASS" else 1
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        result, code = {"status": "FAIL", "error": str(exc),
                        "automated_checks_passed": False, "quality_verified": False,
                        "photoshop_executed": False}, 2
    payload = json.dumps(result, ensure_ascii=False, indent=2)
    print(payload)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(payload + "\n", encoding="utf-8")
    return code


if __name__ == "__main__":
    sys.exit(main())
