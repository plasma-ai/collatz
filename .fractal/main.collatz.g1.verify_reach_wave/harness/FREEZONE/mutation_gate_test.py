#!/usr/bin/env python3
"""Mutate each advertised computed-result family and audit the exit gate."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


MUTATIONS = {
    "row_counter_plus_one": (
        '"ceiling_checks": checks,',
        '"ceiling_checks": checks + 1,',
    ),
    "ladder_window_plus_one": (
        '"window_14_41_strip": free_zone_window(region_near_critical, M),',
        '"window_14_41_strip": free_zone_window(region_near_critical, M) + 1,',
    ),
    "reported_bracket_plus_one": (
        'out["strip_window_slope_bracket"] = [str(w_lo), str(w_hi)]',
        'out["strip_window_slope_bracket"] = [str(w_lo + 1), str(w_hi)]',
    ),
    "attainability_floor_hit_plus_one": (
        '"late_conductor_floor_hits": floor_hits,',
        '"late_conductor_floor_hits": floor_hits + 1,',
    ),
    "closing_status_fail": (
        '"status": "PASS",',
        '"status": "FAIL",',
    ),
}

RED_CONTROL = (
    "assert 3 ** 14 == 4782969 and 2 ** 55 == 36028797018963968",
    "assert 3 ** 14 == 4782968 and 2 ** 55 == 36028797018963968",
)


def replace_once(text: str, old: str, new: str) -> str:
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"expected one replacement site, found {count}: {old}")
    return text.replace(old, new, 1)


def run_variant(name: str, text: str, scratch: Path, out: Path) -> dict[str, object]:
    variant = scratch / name
    variant.mkdir(parents=True, exist_ok=True)
    script = variant / "main.py"
    result_dir = variant / "result"
    script.write_text(text)
    proc = subprocess.run(
        [sys.executable, str(script), str(result_dir)],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    transcript = out / f"mutation_{name}.txt"
    transcript.write_text(proc.stdout + f"\nEXIT={proc.returncode}\n")
    payload_path = result_dir / "free_zone_test.json"
    payload = json.loads(payload_path.read_text()) if payload_path.exists() else None
    return {
        "name": name,
        "exit": proc.returncode,
        "printed_status": payload.get("status") if payload else None,
        "transcript": str(transcript),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, type=Path)
    ap.add_argument("--scratch", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument(
        "--only",
        choices=[*MUTATIONS, "planted_assertion_control"],
        help="run one mutation (useful for bounded per-family replay)",
    )
    args = ap.parse_args()
    args.scratch.mkdir(parents=True, exist_ok=True)
    args.out.mkdir(parents=True, exist_ok=True)
    original = args.source.read_text()

    selected = MUTATIONS.items()
    if args.only and args.only != "planted_assertion_control":
        selected = [(args.only, MUTATIONS[args.only])]
    elif args.only == "planted_assertion_control":
        selected = []

    results = []
    for name, (old, new) in selected:
        results.append(run_variant(name, replace_once(original, old, new),
                                   args.scratch, args.out))
    run_control = args.only in (None, "planted_assertion_control")
    control = None
    if run_control:
        control_text = replace_once(original, *RED_CONTROL)
        control = run_variant("planted_assertion_control", control_text,
                              args.scratch, args.out)

    all_advertised_mutations_green = all(item["exit"] == 0 for item in results)
    control_red = control is not None and control["exit"] != 0
    if args.only == "planted_assertion_control":
        reproduced = control_red
    elif args.only:
        reproduced = all_advertised_mutations_green
    else:
        reproduced = all_advertised_mutations_green and control_red
    for item in results:
        print(
            f"MUTATION={item['name']} EXIT={item['exit']} "
            f"PRINTED_STATUS={item['printed_status']}"
        )
    if control is not None:
        print(f"CONTROL={control['name']} EXIT={control['exit']}")
    print(f"ALL_ADVERTISED_RESULT_MUTATIONS_STAY_GREEN={all_advertised_mutations_green}")
    print(f"PLANTED_ASSERTION_CONTROL_RED={control_red}")
    print(f"EVIDENCE_CANNOT_FAIL_REFUTATION_REPRODUCED={reproduced}")
    return 0 if reproduced else 1


if __name__ == "__main__":
    raise SystemExit(main())
