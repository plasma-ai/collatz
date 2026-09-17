#!/usr/bin/env python3
"""Aggregate the preserved independent ESSCOUNT reproduction leg.

The helper is an exact byte-copy of the fresh-context verifier's disjoint
implementation, retained as committed at util/verify_leg.py.  This
wrapper supplies the corpus evidence contract: deterministic fixed bounds, a
default output beside the driver, read-back checks, and nonzero exit on any
failed asserted content.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
HELPER = HERE / "util" / "verify_leg.py"


def load_helper():
    spec = importlib.util.spec_from_file_location("ess_verify_leg", HELPER)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load preserved ESS verification helper")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=HERE / "output",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    helper = load_helper()
    payload = helper.run(max_seed=10_000, max_w=4, step_cap=1_000)
    expected_counts = {"1": 5000, "2": 5000, "3": 5000, "4": 5000}
    checks = {
        "20,000 distinct real chains checked": (
            payload["unique_chains_checked"] == expected_counts
        ),
        "symbolic ranks are 3,5,7,9": (
            [record["rank"] for record in payload["symbolic"]]
            == [3, 5, 7, 9]
        ),
        "constant-offset mutations rejected": all(
            record["constant_offset_mutation_rejected"]
            for record in payload["symbolic"]
        ),
        "bridge-sign mutation rejected": payload["mutation"][
            "reversed_bridge_sign_rejected"
        ],
        "sentinel exact": payload["sentinel"] == "ESS_STRUCTURE_PASS",
    }
    result = {
        "source": (
            "the fresh-context verifier's check, preserved as "
            "util/verify_leg.py with its sentinel named for the subject"
        ),
        "bounds": {"max_seed": 10000, "max_W": 4, "step_cap": 1000},
        "checks": checks,
        "payload": payload,
        "result": "PASS" if all(checks.values()) else "FAIL",
    }
    target = args.output_dir / "results.json"
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    reread = json.loads(target.read_text())
    if reread != result:
        print("FAIL output read-back mismatch")
        return 1
    for label, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'} {label}")
    print(result["result"])
    return 0 if result["result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
