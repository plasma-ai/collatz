#!/usr/bin/env python3
"""Fast fixture mutations proving the extended probe's seams determine exit."""

from __future__ import annotations

import argparse
import copy
import json
import subprocess
import sys
from pathlib import Path

import importlib.util


def load_canonical_fixture() -> dict:
    spec = importlib.util.spec_from_file_location(
        "extended_probe_main", Path(__file__).with_name("main.py")
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.CANONICAL_FIXTURE


CANONICAL_FIXTURE = load_canonical_fixture()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output") / "probe_mutations",
    )
    ns = ap.parse_args()
    ns.output_dir.mkdir(parents=True, exist_ok=True)
    driver = Path(__file__).with_name("main.py")
    mutations = []
    for key in (
        "baseline_k_cap",
        "bounded_b_max",
        "joint_signed_point_budget",
        "window_extra_bits",
        "small_threshold",
        "large_conductor_alert_bits",
    ):
        f = copy.deepcopy(CANONICAL_FIXTURE)
        f[key] += 1
        mutations.append((f"{key}_plus_one", f))
    f = copy.deepcopy(CANONICAL_FIXTURE)
    f["per_sign"] = False
    mutations.append(("per_sign_removed", f))
    f = copy.deepcopy(CANONICAL_FIXTURE)
    f["chain_rule"] = "choose_largest"
    mutations.append(("chain_head_rule_reversed", f))
    f = copy.deepcopy(CANONICAL_FIXTURE)
    f["known_identity"]["s"] += 1
    mutations.append(("known_identity_corrupted", f))
    f = copy.deepcopy(CANONICAL_FIXTURE)
    f["planted_small_events"] = [{"K": 100000, "y": 1, "claim": "fake recurrence"}]
    mutations.append(("fake_large_recurrence", f))

    transcript = []
    for name, fixture in mutations:
        inp = ns.output_dir / f"{name}.json"
        inp.write_text(json.dumps(fixture, indent=2, sort_keys=True) + "\n")
        proc = subprocess.run(
            [
                sys.executable,
                str(driver),
                "--fixture",
                str(inp),
                "--output-dir",
                str(ns.output_dir / f"run_{name}"),
            ],
            text=True,
            capture_output=True,
            check=False,
        )
        transcript.append(
            {
                "mutation": name,
                "returncode": proc.returncode,
                "rejected": proc.returncode != 0,
                "stdout": proc.stdout,
                "stderr": proc.stderr,
            }
        )
        if proc.returncode == 0:
            print(f"PROBE MUTATION TOOTH FAILED: {name} was accepted", file=sys.stderr)
            return 1
    out = ns.output_dir / "mutation_transcript.json"
    out.write_text(json.dumps(transcript, indent=2, sort_keys=True) + "\n")
    print(
        f"PROBE MUTATION AUDIT PASSED: {len(transcript)}/{len(transcript)} "
        f"corruptions forced nonzero exit; output={out}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
