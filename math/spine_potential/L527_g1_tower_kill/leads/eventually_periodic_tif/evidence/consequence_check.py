#!/usr/bin/env python3
"""Exact checks for the repaired structured-weld consequence.

This checker separates the proved implication

    eventual parity word => rational 2-adic seed

from its open converse and checks the pure-period 1110 witness to the
discarded exact-rational/TIF* disjointness claim.  Stdlib only.

Usage: consequence_check.py [output_dir]
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


FAILURES: list[str] = []
CHECKS = 0


def check(ok: bool, label: str, detail: str) -> None:
    global CHECKS
    CHECKS += 1
    print(("PASS " if ok else "FAIL ") + label + " :: " + detail)
    if not ok:
        FAILURES.append(label)


def cyl(bits: tuple[int, ...]) -> tuple[int, int]:
    c = o = 0
    for n, bit in enumerate(bits):
        if bit:
            c = 3 * c + (1 << n)
            o += 1
    return o, c


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
    out.mkdir(parents=True, exist_ok=True)

    # E => R does not entail R => E: E=False, R=True is a truth-table model.
    E, R = False, True
    forward = (not E) or R
    converse = (not R) or E
    check(forward and not converse,
          "B1 the proved implication E=>R does not supply the open converse R=>E",
          f"countermodel E={E}, R={R}, E=>R={forward}, R=>E={converse}")

    bits = (1, 1, 1, 0)
    p = len(bits)
    k, Cp = cyl(bits)
    D = 3**k - 2**p
    nu = Fraction(-Cp, D)
    residue_ok = True
    residues: dict[str, int] = {}
    for A in (4, 16, 64, 128):
        mod = 1 << A
        rational_residue = (nu.numerator *
                            pow(nu.denominator % mod, -1, mod)) % mod
        periodic_residue = (-Cp * pow(D, -1, mod)) % mod
        residues[str(A)] = rational_residue
        residue_ok &= rational_residue == periodic_residue
    check((k, p, Cp, D, nu) == (3, 4, 19, 11, Fraction(-19, 11))
          and residue_ok,
          "B2 pure period 1110 has the exact rational tape nu=-19/11",
          f"k={k}, p={p}, C_p={Cp}, D={D}, residues_match={residue_ok}")

    mod = 1 << 320
    r = (nu.numerator * pow(nu.denominator % mod, -1, mod)) % mod
    band_counts = [((r >> lo) & ((1 << 40) - 1)).bit_count()
                   for lo in range(80, 320, 40)]
    div_star = 3**k > 2**p
    check(div_star and all(count > 0 for count in band_counts),
          "B3 the exact-rational 1110 tape also satisfies periodic TIF*",
          f"3^k={3**k}>2^p={2**p}; high-band one-counts={band_counts}")

    result = {
        "checks": CHECKS,
        "failures": FAILURES,
        "witness": {"bits": list(bits), "k": k, "p": p, "C_p": Cp,
                    "D": D, "nu": str(nu), "residues": residues,
                    "high_band_one_counts": band_counts},
        "result": "PASS" if not FAILURES else "FAIL",
    }
    target = out / "consequence_check.json"
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    if json.loads(target.read_text()) != result:
        print("FAIL output read-back")
        return 1
    print(f"CHECKS={CHECKS} FAILURES={len(FAILURES)}")
    print("RESULT " + result["result"])
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    raise SystemExit(main())
