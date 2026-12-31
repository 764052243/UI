"""Read-only pixel probes for lossless UI samples prepared in the same color space."""

import argparse
import json
import sys

try:
    from PIL import Image, ImageChops
except ImportError:
    sys.exit("Pillow unavailable. Use the manual checks in references/checks.md.")


def read_png(path, size=None):
    with Image.open(path, formats=["PNG"]) as image:
        if image.n_frames != 1 or image.mode not in ("1", "L", "LA", "P", "RGB", "RGBA"):
            raise ValueError(f"{path}: expected a single 8-bit or binary PNG")
        if size and image.size != size:
            raise ValueError(f"{path}: expected {size}, got {image.size}")
        return image.convert("RGBA")


def read_mask(path, size):
    image = read_png(path, size)
    red, green, blue, alpha = image.split()
    if (
        alpha.getextrema() != (255, 255)
        or ImageChops.difference(red, green).getbbox()
        or ImageChops.difference(red, blue).getbbox()
        or sum(red.histogram()[1:255])
    ):
        raise ValueError(f"{path}: use opaque black and white pixels only")
    if not red.getbbox():
        raise ValueError(f"{path}: empty selection")
    return red


def difference(first, second):
    # Include RGB changes even if alpha is constant. RGBA.getbbox() can miss those.
    channels = ImageChops.difference(first, second).split()
    result = channels[0]
    for channel in channels[1:]:
        result = ImageChops.lighter(result, channel)
    return result


def stats(delta):
    return {
        "pixels": delta.width * delta.height - delta.histogram()[0],
        "bbox": delta.getbbox(),
        "max_delta": delta.getextrema()[1],
    }


def check_edit(args):
    original = read_png(args.base)
    candidate = read_png(args.candidate, original.size)
    allowed = read_mask(args.allow, original.size)
    if not ImageChops.invert(allowed).getbbox():
        raise ValueError("A local edit needs a protected region")
    baseline_delta = difference(original, candidate)
    outside = ImageChops.multiply(baseline_delta, ImageChops.invert(allowed))
    report = {"vs_base": stats(baseline_delta), "outside": stats(outside)}
    step = baseline_delta
    if args.previous:
        previous = read_png(args.previous, original.size)
        step = difference(previous, candidate)
        report["vs_previous"] = stats(step)

    failed = bool(outside.getbbox())
    targets = []
    for path in args.target or [args.allow]:
        mask = read_mask(path, original.size)
        if ImageChops.subtract(mask, allowed).getbbox():
            raise ValueError(f"{path}: target outside allowed mask")
        before = stats(ImageChops.multiply(baseline_delta, mask))
        latest = stats(ImageChops.multiply(step, mask))
        targets.append({"mask": path, "vs_base": before, "vs_step_input": latest})
        if args.restore:
            failed |= before["pixels"] != 0
        else:
            failed |= before["pixels"] == 0 or latest["pixels"] == 0
    report["targets"] = targets
    return report, failed


def check_matte(args):
    asset = read_png(args.asset)
    black = read_png(args.black)
    white = read_png(args.white, black.size)
    x, y = args.at
    if x < 0 or y < 0 or x + asset.width > black.width or y + asset.height > black.height:
        raise ValueError("Asset extends beyond the reference canvas")
    results = {}
    for name, value, reference in [("black", 0, black), ("white", 255, white)]:
        if reference.getchannel("A").getextrema() != (255, 255):
            raise ValueError(f"{name} reference must be opaque")
        composite = Image.new("RGBA", reference.size, (value, value, value, 255))
        composite.alpha_composite(asset, dest=(x, y))
        results[name] = stats(difference(composite, reference))
    return results, any(item["pixels"] for item in results.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(required=True)
    edit = modes.add_parser("edit", help="Check allowed area and required changes")
    edit.add_argument("base")
    edit.add_argument("candidate")
    edit.add_argument("allow")
    edit.add_argument("--previous")
    edit.add_argument("--target", action="append", help="Repeat for each required area")
    edit.add_argument("--restore", action="store_true", help="Expect targets equal to base")
    edit.set_defaults(run=check_edit)
    matte = modes.add_parser("matte", help="Compare a PNG to two independent opaque renders")
    matte.add_argument("asset")
    matte.add_argument("black")
    matte.add_argument("white")
    matte.add_argument("--at", nargs=2, type=int, default=(0, 0), metavar=("X", "Y"))
    matte.set_defaults(run=check_matte)
    args = parser.parse_args()
    try:
        report, failed = args.run(args)
    except (OSError, ValueError, Image.DecompressionBombError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
