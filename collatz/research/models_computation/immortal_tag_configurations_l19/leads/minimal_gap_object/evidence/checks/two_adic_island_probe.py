#!/usr/bin/env python3
"""Exact orbit-grade one-step power-of-two masking obstruction.

The fixture is

    S: DECJZ(y; nonzero -> T, zero -> Z)
    Z: INC(y) -> S
    T: INC(x) -> S.

Its orbit from (S,0,0) reaches (S,x,0) and (S,x,1) for every x.  Four
reachable source encodings in one residue class force slopes 1 and 1/3.

Usage: two_adic_island_probe.py [--output-dir DIR] [--inject-fault]
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def v2(n: int) -> int:
    ans = 0
    while n % 2 == 0:
        n //= 2
        ans += 1
    return ans


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path,
                        default=Path(__file__).with_name("output"))
    parser.add_argument("--inject-fault", action="store_true",
                        help="erase the decrement, making both forced slopes 1")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    rows: list[dict[str, object]] = []
    failures: list[dict[str, object]] = []
    for k in range(1, 17):
        modulus = 1 << k
        for Q in range(1, 17):
            x = max(0, k - v2(Q))
            for C in (1, 7):
                for labels in ((0, 1, 2), (5, 8, 13)):
                    ell_s, ell_z, ell_t = labels

                    def enc(label: int, xx: int, yy: int) -> int:
                        return Q * (C + 2**xx * 3**yy) + label

                    sources = [
                        enc(ell_s, x, 0), enc(ell_s, x + 1, 0),
                        enc(ell_s, x, 1), enc(ell_s, x + 1, 1),
                    ]
                    same_class = len({n % modulus for n in sources}) == 1
                    zero_targets = [
                        enc(ell_z, x, 0), enc(ell_z, x + 1, 0)]
                    nonzero_targets = [
                        enc(ell_t, x, 1 if args.inject_fault else 0),
                        enc(ell_t, x + 1, 1 if args.inject_fault else 0)]
                    slope_zero = Fraction(
                        zero_targets[1] - zero_targets[0],
                        sources[1] - sources[0])
                    slope_nonzero = Fraction(
                        nonzero_targets[1] - nonzero_targets[0],
                        sources[3] - sources[2])
                    obstructed = (same_class and slope_zero == 1
                                  and slope_nonzero == Fraction(1, 3))
                    row = {
                        "k": k, "Q": Q, "C": C, "labels": list(labels),
                        "x": x, "residue": sources[0] % modulus,
                        "same_class": same_class,
                        "zero_slope": str(slope_zero),
                        "nonzero_slope": str(slope_nonzero),
                        "obstructed": obstructed,
                    }
                    rows.append(row)
                    if not obstructed:
                        failures.append(row)

    expected = 16 * 16 * 2 * 2
    ok = len(rows) == expected and not failures
    report = {
        "rows": len(rows), "failures": len(failures),
        "first_failure": failures[:1],
        "inject_fault": args.inject_fault,
        "result": "PASS" if ok else "FAIL",
    }
    target = args.output_dir / "two_adic_island_probe.json"
    target.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"{report['result']}: {len(rows)} exact witnesses; "
          f"failures={len(failures)}; inject_fault={args.inject_fault}")
    if failures:
        print("first failure: " + json.dumps(failures[0], sort_keys=True))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
