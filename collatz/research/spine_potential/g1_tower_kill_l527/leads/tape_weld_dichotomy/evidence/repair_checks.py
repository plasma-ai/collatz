#!/usr/bin/env python3
"""Exit-determining checks for the weld repairs.

This leg checks the fixed prefix-determined lift rule omitted by the old
universal dichotomy, the exact finite-prefix transformation algebra used in
the repaired clause (g), and a parity-word control showing why "P_N tends to
infinity or P_N is bounded" is not a dichotomy.

Deterministic, standard library only. Usage:
    repair_checks.py [output_dir]
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
FAILURES: list[str] = []
CHECKS = 0
ROWS: dict[str, object] = {}


def check(ok: bool, label: str, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    print(("PASS " if ok else "FAIL ") + label
          + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILURES.append(label)


def numerator(mask: int, A: int, K: int) -> int:
    """Canonical Xhat from the raw cylinder recursion, LSB-first."""
    mod = 1 << A
    carry = ones = 0
    for n in range(A):
        if (mask >> n) & 1:
            carry = (3 * carry + (1 << n)) % mod
            ones += 1
    residue = (-carry * pow(pow(3, ones, mod), -1, mod)) % mod
    conductor = abs(mod - 3**K)
    return residue * conductor % mod


def omitted_rule_checks() -> None:
    A, K, D = 8, 5, 13
    mod = 1 << A
    inv_mod = pow(mod, -1, D)
    targets: list[int] = []
    canonical_matches = 0
    valid_lifts = 0
    for mask in range(mod):
        xhat = numerator(mask, A, K)
        w0 = mask & 1
        target = w0
        m = ((target - xhat) * inv_mod) % D
        lift = xhat + mod * m
        targets.append(lift % D)
        valid_lifts += (lift - xhat) % mod == 0
        canonical_matches += lift == xhat

    check(
        valid_lifts == mod and set(targets) == {0, 1},
        "R1 omitted rule: all 256 outputs are valid lifts landing in {0,1}",
        f"valid={valid_lifts}, target_set={sorted(set(targets))}",
    )
    check(
        sum(t == 1 for t in targets) == 128
        and all(targets[mask] == (mask & 1) for mask in range(mod)),
        "R2 omitted rule: membership in {1} is exactly the nonconstant bit w_0",
        f"ones={sum(t == 1 for t in targets)}, zeros={sum(t == 0 for t in targets)}",
    )
    check(
        0 < canonical_matches < mod,
        "R3 omitted rule is a fixed selected lift and is not the canonical rule",
        f"canonical_matches={canonical_matches}, noncanonical={mod-canonical_matches}",
    )
    ROWS["omitted_rule"] = {
        "A": A,
        "K": K,
        "D": D,
        "valid_lifts": valid_lifts,
        "targets_0": sum(t == 0 for t in targets),
        "targets_1": sum(t == 1 for t in targets),
        "canonical_matches": canonical_matches,
    }


def pow3(c: int) -> Fraction:
    return Fraction(3**c, 1) if c >= 0 else Fraction(1, 3**(-c))


def finite_prefix_algebra_checks() -> None:
    cases = 0
    bad: list[tuple[object, ...]] = []
    for c in range(-3, 4):
        for E in (Fraction(0), Fraction(1, 9), Fraction(7, 5)):
            for Eprime in (Fraction(0), Fraction(2, 7), Fraction(3)):
                for P in (Fraction(1, 16), Fraction(5, 3), Fraction(81)):
                    for tail in (Fraction(0), Fraction(4, 11), Fraction(19)):
                        S = E + tail
                        Pprime = pow3(c) * P
                        Sprime = Eprime + pow3(-c) * tail
                        lhs = Pprime * (1 + Sprime)
                        rhs = pow3(c) * P * (1 + Eprime) + P * tail
                        cases += 1
                        if lhs != rhs or S - E < 0:
                            bad.append((c, E, Eprime, P, tail, lhs, rhs))
    check(
        not bad,
        "R4 finite-prefix identity: P'(1+S') = 3^c P(1+E') + P(S-E)",
        f"{cases} exact Fraction cases, failures={len(bad)}",
    )
    ROWS["finite_prefix_algebra"] = {"cases": cases, "failures": len(bad)}


def oscillating_parity_control() -> None:
    """Build a parity word whose P_N is unbounded but does not tend to infinity."""
    P = Fraction(1)
    bits: list[int] = []
    highs: list[Fraction] = []
    lows: list[Fraction] = []
    for j in range(1, 9):
        while P < 2**j:
            bits.append(1)
            P *= Fraction(3, 2)
        highs.append(P)
        while P > Fraction(1, 2**j):
            bits.append(0)
            P *= Fraction(1, 2)
        lows.append(P)
    check(
        all(highs[j] >= 2 ** (j + 1) for j in range(len(highs)))
        and all(lows[j] <= Fraction(1, 2 ** (j + 1))
                for j in range(len(lows))),
        "R5 old sequence dichotomy fails on an explicit parity word",
        f"letters={len(bits)}, high_last={highs[-1]}, low_last={lows[-1]}",
    )
    ROWS["oscillating_parity"] = {
        "letters": len(bits),
        "highs": [str(x) for x in highs],
        "lows": [str(x) for x in lows],
    }


def main() -> int:
    omitted_rule_checks()
    finite_prefix_algebra_checks()
    oscillating_parity_control()
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "output" / "repair_output"
    out.mkdir(parents=True, exist_ok=True)
    result = {
        "checks": CHECKS,
        "failures": FAILURES,
        "rows": ROWS,
        "result": "PASS" if not FAILURES else "FAIL",
    }
    target = out / "repair_checks.json"
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    if json.loads(target.read_text()) != result:
        print("FAIL R6 output read-back")
        return 1
    print()
    print(f"CHECKS={CHECKS} FAILURES={len(FAILURES)}")
    print("RESULT " + result["result"])
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    raise SystemExit(main())
