#!/usr/bin/env python3
"""Single exit-bound entry point for the independent supply-docket harness."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import sympy

import d1_endpoint
import d2_depth
import d3_visits
import d4_nonlocal


def portable(value):
    if isinstance(value, dict):
        return {str(k): portable(v) for k, v in value.items()
                if not str(k).startswith("_")}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [portable(x) for x in value]
    return value


def main() -> int:
    print(f"HARNESS python={sys.version.split()[0]} sympy={sympy.__version__}")
    assert sympy.__version__ == "1.14.0"
    results = {}
    legs = (
        ("D1", lambda: d1_endpoint.run()),
        ("D2", lambda: d2_depth.run()),
        ("D3", lambda: d3_visits.run(results["D2"])),
        ("D4", lambda: d4_nonlocal.run(results["D3"])),
    )
    failed = []
    for name, leg in legs:
        print(f"== {name} START ==", flush=True)
        try:
            results[name] = leg()
        except Exception as exc:  # exit-bound: every unexpected cap/error is red.
            failed.append(name)
            print(f"== {name} FAIL {type(exc).__name__}: {exc} ==", flush=True)
        else:
            print(f"== {name} PASS ==", flush=True)
    out = Path(__file__).with_name("output") / "last_results.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(portable(results), indent=2, sort_keys=True) + "\n")
    status = "PASS" if not failed else "FAIL"
    print(f"VERIFY SUPPLY HARNESS: {status} legs=4 failed={failed or 'none'}")
    print(f"results={out}")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
