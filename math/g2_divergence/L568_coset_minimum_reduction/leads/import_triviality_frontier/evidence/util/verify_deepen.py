#!/usr/bin/env python3
"""Independent exact landing/lift verifier for saved winning certificates.

The byte-identical deterministic rerun independently repeats the full argmin
sweep; this verifier checks the saved winners and aggregate identities without
claiming to redo discrete logarithms.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("certificate")
    args = ap.parse_args()
    data = json.loads(Path(args.certificate).read_text())
    d, dp, p = (data["rung"][k] for k in ("D", "D_prev", "P"))
    inv = pow(dp, -1, d)
    failures = []
    checked = 0
    for row in data["rows"]:
        for head in row["heads"]:
            best = head["best"]
            w = best["sigma"] * best["q"] * 3 ** best["beta"]
            t = best["t"]
            u = w * (1 << t)
            y = head["value"]
            if u * inv % d != y:
                failures.append((row["coset_key"], y, "landing"))
                continue
            lam = (dp * y - u) // (d * dp)
            if abs(lam).bit_length() != best["abs_lambda_bits"]:
                failures.append((row["coset_key"], y, "bits"))
            checked += 1
    summary = data["summary"]
    all_t = [h["best"]["t"] for row in data["rows"] for h in row["heads"]]
    checks = [
        ("head count", checked == summary["total_unique_zone_ii_heads"]),
        ("distinct t", len(set(all_t)) == summary["distinct_argmin_t_global"]),
        ("mutation", summary["mutation_t_only_changed"] > 0),
        ("verdict", data["verdict"] == "SURVIVED_COVER_GENERIC_DEMAND_UNSUPPORTED"),
        ("landing certificates", not failures),
    ]
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'} {name}")
    if failures:
        print("first failures", failures[:5])
    print(f"VERIFIER={'PASS' if all(ok for _, ok in checks) else 'FAIL'} heads={checked}")
    return 0 if all(ok for _, ok in checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
