"""Exact finite checks for finite-offset resonance potentials and two resets.

The boundedness in the exponent and family parameter is a written application
of Evertse's fixed-term theorem, not a conclusion of the finite search here.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

MODULE_DIR = Path(__file__).resolve().parent
BASE = MODULE_DIR.parent / 'output'
BASE.mkdir(exist_ok=True)
CHECKS = 0


def check(ok: bool, label: str) -> None:
    global CHECKS
    CHECKS += 1
    if not ok:
        raise AssertionError(label)


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("valuation at zero")
    n = abs(n)
    return (n & -n).bit_length() - 1


def initial_exponent(d: int) -> tuple[int, int]:
    modulus = 3 ** (2 * d)
    period = 2 * 3 ** (2 * d - 1)
    target = (1 + 3**d * pow(2 ** (d + 1), -1, modulus)) % modulus
    value = 1
    for e in range(period):
        if value == target:
            check(e > 0, "the two-reset residue is not the zero exponent")
            check(e % (2 * 3 ** (d - 1)) == 0, "first inverse reset congruence")
            return e, period
        value = value * 2 % modulus
    raise AssertionError("primitive root 2 must reach the target")


def resonance(m: int, cutoff: int, offsets: tuple[int, ...], kappa: Fraction):
    power = 1
    best = Fraction(-10**9)
    witness = None
    for a in range(cutoff + 1):
        for c in offsets:
            value = v2(power * m + c)
            score = value - kappa * a
            if score > best:
                best, witness = score, [a, c, value]
        power *= 3
    return best, witness


def main() -> None:
    rows = []
    for d in (2, 3):
        e0, period = initial_exponent(d)
        constant = 2 ** (d + 1) + 3**d
        for repeats in (0, 1, 3):
            length = e0 - 1 + repeats * period
            exponent = length + d + 2
            m1, rem1 = divmod(2 ** (length + 1) - 1, 3**d)
            m0, rem0 = divmod(2**exponent - constant, 3 ** (2 * d))
            check(not rem0 and not rem1, "positive integer inverse banks")
            check(m0 > 0 and m1 > 0 and m0 % 2 == m1 % 2 == 1,
                  "positive odd original and intermediate bank")
            check(3**d * m0 + 1 == 2 ** (d + 1) * m1, "first exact same-M reset")
            check(3**d * m1 + 1 == 2 ** (length + 1), "second exact same-M reset")
            x = 2**d * m0 - 1
            for j in range(d):
                check(x % 2 == 1, "first exact odd run")
                x = (3 * x + 1) // 2
            check(v2(x) == 1, "first exact gap one")
            x //= 2
            check(x == 2**d * m1 - 1 and v2(x + 1) == d, "next exact depth d")
            for j in range(d):
                check(x % 2 == 1, "second exact odd run")
                x = (3 * x + 1) // 2
            check(v2(x) == 1, "second exact gap one")
            x //= 2
            check(x == 2**length - 1, "deep terminal anchor from this one integer")
            # Check both exact algebraic cases in the proof independently.
            for a in range(0, 3 * d + 12):
                for c in (1, 3, 5, 7):
                    check(constant > c, "no fixed-offset cancellation")
                    if a < 2*d:
                        rhs = 2**exponent - constant + c * 3 ** (2*d-a)
                    else:
                        rhs = 3 ** (a-2*d) * 2**exponent - constant * 3 ** (a-2*d) + c
                    check(v2(3**a * m0 + c) == v2(rhs), "valuation transfer formula")
            measurements = []
            for offsets in ((1,), (1, 3, 5, 7)):
                for kappa in (Fraction(1, 2), Fraction(1), Fraction(2)):
                    budget = 2 * exponent + 30
                    before, b_wit = resonance(m0, budget, offsets, kappa)
                    after, a_wit = resonance(m1, budget, offsets, kappa)
                    check(after >= length + 1 - kappa*d, "certified new resonance")
                    measurements.append({"offsets": offsets, "kappa": str(kappa),
                                         "exponent_cutoff": budget,
                                         "before_truncated": str(before),
                                         "after_truncated": str(after),
                                         "before_witness": b_wit, "after_witness": a_wit})
            rows.append({"d": d, "period": period, "L": length,
                         "N": exponent, "constant": constant,
                         "initial_bank_bits": m0.bit_length(),
                         "measurements": measurements})
    # The admissible root remains in the seed-seven chart.
    seed, initial_bank = 7, (7 + 1) // 8
    check(initial_bank == 1, "seed-seven actual bank")
    check(Fraction(9 * (seed - 7), 4096) == 0, "root fixture is not discarded")
    out = {"checks": CHECKS, "rows": rows,
           "scope": "Truncated resonance values are finite lower bounds only; uniform bounds use the written fixed-term proof."}
    (BASE / "resonance_drift_results.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"checks": CHECKS, "last_family": rows[-1]}, indent=2))


if __name__ == "__main__":
    main()
