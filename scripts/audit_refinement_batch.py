#!/usr/bin/env python3
"""Read-only preflight/postflight for independent PNG refinement tasks.
Declared identities and pixel comparisons, not a controller for image tools.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path
import verify_micro_edit as micro


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def file_at(root, name):
    require(nonempty(name), "file path required")
    p = (root / name).resolve()
    require(not Path(name).is_absolute() and p.is_relative_to(root.resolve()), "path outside root")
    return p


def load_input(root, spec):
    path = file_at(root, spec["path"])
    require(path.is_file(), "missing input: " + str(path))
    require(digest(path) == spec.get("sha256"), "input SHA256 mismatch: " + spec["path"])
    return micro.read_png(path)


def index(items, label):
    require(isinstance(items, list) and items, label + " must be nonempty list")
    out = {}
    for item in items:
        key = item.get("id")
        require(nonempty(key) and key not in out, "duplicate/missing " + label + " id")
        out[key] = item
    return out


def source(inputs, images, key):
    require(key in inputs, "unknown source id: " + str(key))
    require(inputs[key]["role"] == "approved_source", "annotation/reference cannot become approved source: " + key)
    return images[key]


def prepare(root, plan):
    require(plan.get("schema_version") == "1.0", "schema_version must be 1.0")
    inputs = index(plan["inputs"], "input")
    tasks = index(plan["tasks"], "task")
    require(type(plan.get("expected_count")) is int and plan["expected_count"] == len(tasks),
            "task count differs from requested count")
    images = {}
    for key, item in inputs.items():
        require(item.get("role") in ("approved_source", "annotation", "reference"), "invalid input role")
        images[key] = load_input(root, item)
    outputs = set()
    for key, task in tasks.items():
        base = source(inputs, images, task["baseline_id"])
        require(task.get("canvas") == list(base.size), "task canvas mismatch: " + key)
        path = file_at(root, task["output_path"])
        require(path not in outputs and path not in [file_at(root, i["path"]) for i in inputs.values()],
                "output reused or overwrites input")
        outputs.add(path)
        method = task.get("method")
        require(nonempty(method), "execution method required")
        blocked = task.get("blocked_methods", [])
        require(isinstance(blocked, list) and all(nonempty(x) for x in blocked), "invalid blocked_methods")
        require(method not in blocked, "known failed method blocked: " + str(method))
        require(method in ("layer_composite", "local_pixel_edit", "vector_render", "dom_render"),
                "unverifiable whole-image method not allowed for precise refinement")
        edit = task["edit"]
        require(edit.get("baseline_reference_id") == task["baseline_id"] and edit.get("target_id") == key,
                "edit plan identity mismatch")
        require(edit.get("pixel_tolerance", 0) == 0, "strict PNG refinement requires zero tolerance")
        # Validate ROI contract even before any candidate is generated.
        micro.check(base, base, edit)
        for group in ("protected_sources", "repair_targets"):
            entries = index(task[group], group)
            for name, entry in entries.items():
                src = source(inputs, images, entry["source_id"])
                rect = micro.rectangle(entry["rect"], base.size, name)
                src_rect = micro.rectangle(entry["source_rect"], src.size, name + " source")
                require((rect[2]-rect[0], rect[3]-rect[1]) ==
                        (src_rect[2]-src_rect[0], src_rect[3]-src_rect[1]), "ROI size mismatch")
                if group == "repair_targets":
                    # The trusted clean ROI must differ from the task baseline.
                    require(base.crop(rect).tobytes() != src.crop(src_rect).tobytes(),
                            "repair reference does not differ from baseline: " + name)
                    allowed = [micro.rectangle(x, base.size, "allowed") for x in edit["allowed_regions"]]
                    protected = [micro.rectangle(x, base.size, "protected") for x in edit.get("protected_regions", [])]
                    for y in range(rect[1], rect[3]):
                        for x in range(rect[0], rect[2]):
                            require(micro.inside(x, y, allowed) and not micro.inside(x, y, protected),
                                    "repair ROI outside allowed region or overlaps protection")
    return inputs, tasks, images


def audit(root, plan, plan_sha, execution=None):
    inputs, tasks, images = prepare(root, plan)
    if execution is None:
        return {"status": "PASS", "phase": "preflight", "plan_sha256": plan_sha,
                "task_ids": list(tasks), "release_verified": False}
    require(execution.get("plan_sha256") == plan_sha, "execution not bound to preflight plan SHA256")
    records = index(execution["outputs"], "output")
    require(set(records) == set(tasks), "missing or extra task outputs")
    reports = []
    seen_hashes = set()
    seen_pixels = set()
    for key, task in tasks.items():
        record = records[key]
        require(record.get("baseline_id") == task["baseline_id"], "wrong task baseline: " + key)
        require(record.get("method") == task["method"], "execution method differs from plan: " + key)
        require(record.get("path") == task["output_path"], "wrong output path: " + key)
        path = file_at(root, record["path"])
        require(path.is_file(), "missing output: " + key)
        sha = digest(path)
        require(sha == record.get("sha256"), "output SHA256 mismatch: " + key)
        require(sha not in seen_hashes, "duplicate output file content")
        seen_hashes.add(sha)
        after = micro.read_png(path)
        pixel_hash = hashlib.sha256(after.tobytes()).hexdigest()
        require(pixel_hash not in seen_pixels, "duplicate decoded output pixels")
        seen_pixels.add(pixel_hash)
        require(list(after.size) == task["canvas"], "output canvas mismatch: " + key)
        base = images[task["baseline_id"]]
        diff = micro.check(base, after, task["edit"])
        failures = list(diff["errors"])
        comparisons = []
        for group in ("protected_sources", "repair_targets"):
            for entry in task[group]:
                src = images[entry["source_id"]]
                rect = micro.rectangle(entry["rect"], after.size, entry["id"])
                src_rect = micro.rectangle(entry["source_rect"], src.size, entry["id"])
                same = after.crop(rect).tobytes() == src.crop(src_rect).tobytes()
                comparisons.append({"id": entry["id"], "kind": group, "pass": same})
                if not same:
                    failures.append(group + " mismatch: " + entry["id"])
        reports.append({"id": key, "sha256": sha, "status": "FAIL" if failures else "PASS",
                        "pixel_diff": diff, "comparisons": comparisons, "errors": failures})
    passed = all(x["status"] == "PASS" for x in reports)
    return {"status": "PASS" if passed else "FAIL", "phase": "postflight",
            "plan_sha256": plan_sha, "tasks": reports, "release_verified": False,
            "manual_visual_review_required": True,
            "notes": "Declared input identity and exact PNG ROIs only; cannot prove user approval, actual tool invocation, transparent-layer recovery, visual quality or chat preview."}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, required=True)
    p.add_argument("--plan", type=Path, required=True)
    p.add_argument("--execution", type=Path)
    p.add_argument("--report", type=Path)
    args = p.parse_args()
    try:
        plan_bytes = args.plan.read_bytes()
        result = audit(args.root, json.loads(plan_bytes), hashlib.sha256(plan_bytes).hexdigest(),
                       json.loads(args.execution.read_text(encoding="utf-8")) if args.execution else None)
        status = 0 if result["status"] == "PASS" else 1
    except (ValueError, OSError, KeyError, TypeError, AttributeError) as exc:
        result, status = {"status": "FAIL", "error": str(exc), "release_verified": False}, 2
    payload = json.dumps(result, ensure_ascii=False, indent=2)
    print(payload)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(payload + "\n", encoding="utf-8")
    return status


if __name__ == "__main__":
    sys.exit(main())
