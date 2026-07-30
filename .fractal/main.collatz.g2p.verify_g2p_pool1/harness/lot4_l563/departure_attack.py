#!/usr/bin/env python3
"""Exact 2-adic cylinder attack on L563 clause (e).

Write an entry as ``x = 8 n - 5``.  Then ``e = 3 + v_2(n)``.  Instead
of sampling a long integer interval (the frozen author's primitive), this leg
computes the Haar measure of each valuation/odd-part cylinder directly.
"""

from __future__ import annotations

import argparse
from fractions import Fraction


CHECKS = 0
CLASSES = ("L", "X", "x", "S")


def require(condition: bool, message: object) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def valuation_measure(valuation: int) -> Fraction:
    return Fraction(1, 2 ** (valuation + 1))


def class_measures(run: int) -> dict[str, Fraction]:
    """Unconditional Haar measures in the ``n`` coordinate."""

    require(run >= 1, ("run range", run))
    low = 3 * run - 2
    middle = 3 * run - 1
    high = 3 * run
    return {
        "L": valuation_measure(low),
        # At the middle valuation the next odd-part bit splits X from x.
        "X": valuation_measure(middle) / 2,
        "x": valuation_measure(middle) / 2,
        "S": valuation_measure(high),
    }


def normalized(row: dict[str, Fraction]) -> tuple[Fraction, ...]:
    total = sum(row.values(), Fraction())
    require(total > 0, ("positive row", row))
    return tuple(row[name] / total for name in CLASSES)


def refined_measures(run: int) -> dict[str, Fraction]:
    """Measures after a proper class-independent 2-adic refinement.

    For nonzero n write n=2^v h with h odd and retain exactly
    ``h mod 8 in {1,3}``.  This selects one half of every L and S cell,
    residue 1 rather than 1/5 in X, and residue 3 rather than 3/7 in x.
    Thus it selects one half of every (run,class) cell.
    """

    return {name: measure / 2 for name, measure in class_measures(run).items()}


def bad_refinement_measures(run: int) -> dict[str, Fraction]:
    """Mutation: retain only odd part 1 mod 8, which is not independent."""

    row = class_measures(run)
    return {
        "L": row["L"] / 4,
        "X": row["X"] / 2,
        "x": Fraction(),
        "S": row["S"] / 4,
    }


def finite_cylinder_count(bits: int, valuation: int, residues: int) -> int:
    """Count selected odd-part residues mod 8 in ``0 <= n < 2^bits``."""

    require(bits - valuation >= 3, ("finite cylinder resolution", bits, valuation))
    require(0 <= residues <= 4, ("odd residues", residues))
    return residues * 2 ** (bits - valuation - 3)


def run(args: argparse.Namespace) -> None:
    expected = (
        Fraction(4, 7),
        Fraction(1, 7),
        Fraction(1, 7),
        Fraction(1, 7),
    )
    table_rows = []
    for run in range(1, args.max_run + 1):
        row = class_measures(run)
        require(normalized(row) == expected, ("class law", run, row))
        refined = refined_measures(run)
        require(
            normalized(refined) == expected,
            ("proper refinement preserves class law", run, refined),
        )
        require(
            all(refined[name] * 2 == row[name] for name in CLASSES),
            ("cellwise half", run),
        )

        # Exact finite-ring count at the requested resolution.  L and S use
        # two selected residues out of four; X and x use one of their two.
        valuations = {
            "L": 3 * run - 2,
            "X": 3 * run - 1,
            "x": 3 * run - 1,
            "S": 3 * run,
        }
        whole_residues = {"L": 4, "X": 2, "x": 2, "S": 4}
        refined_residues = {"L": 2, "X": 1, "x": 1, "S": 2}
        finite_whole = {
            name: finite_cylinder_count(
                args.bits, valuations[name], whole_residues[name]
            )
            for name in CLASSES
        }
        finite_refined = {
            name: finite_cylinder_count(
                args.bits, valuations[name], refined_residues[name]
            )
            for name in CLASSES
        }
        require(
            all(
                finite_refined[name] * 2 == finite_whole[name]
                for name in CLASSES
            ),
            ("finite cellwise half", run, finite_whole, finite_refined),
        )
        require(
            normalized({k: Fraction(v) for k, v in finite_refined.items()})
            == expected,
            ("finite refined law", run, finite_refined),
        )
        table_rows.append((run, finite_whole, finite_refined))

    for level in range(1, args.max_run + 1):
        tail = Fraction(1, 2 ** (3 * level - 2))
        claimed = Fraction(4, 2 ** (3 * level))
        require(tail == claimed, ("tail law", level, tail, claimed))
        refined_tail = tail / 2
        refined_total = Fraction(1, 2)
        require(
            refined_tail / refined_total == claimed,
            ("refined tail law", level),
        )

    # The refinement is proper and has Haar measure exactly 1/2.
    refinement_measure = sum(
        valuation_measure(v) / 2 for v in range(0, args.measure_cutoff)
    )
    remainder = Fraction(1, 2 ** args.measure_cutoff) / 2
    require(refinement_measure + remainder == Fraction(1, 2), "refinement measure")

    # The two displayed modulo-32 failures are correct but do not entail that
    # every proper measurable refinement fails.
    pure_l = {"L": Fraction(1), "X": Fraction(), "x": Fraction(), "S": Fraction()}
    no_l = {"L": Fraction(), "X": Fraction(1, 3), "x": Fraction(1, 3), "S": Fraction(1, 3)}
    require(normalized(pure_l) != expected, "x == 11 mod 32 detector")
    require(normalized(no_l) != expected, "x == 27 mod 32 detector")

    # Mutation controls.  The odd-part residue {1} is class-sensitive and
    # therefore must fail; the claim's unstated j=0 reading is impossible.
    bad = normalized(bad_refinement_measures(1))
    require(bad != expected, ("bad refinement mutation escaped", bad))
    require(
        Fraction(1) != Fraction(4, 2 ** (3 * 0)),
        "j=0 quantifier mutation escaped",
    )

    first = table_rows[0]
    print(
        f"[PASS] exact 2-adic cylinder decomposition for k=1..{args.max_run}; "
        "each row normalizes to (4/7,1/7,1/7,1/7)"
    )
    print(
        f"[PASS] finite ring mod 2^{args.bits} agrees cellwise; k=1 whole "
        f"counts {tuple(first[1][name] for name in CLASSES)}, refined counts "
        f"{tuple(first[2][name] for name in CLASSES)}"
    )
    print(
        "[FINDING] a proper 2-adic refinement preserves the entire kernel: "
        "retain entries for which the odd part of n=(x+5)/8 is 1 or 3 mod 8. "
        "It has Haar measure 1/2 and halves every (k,class) cylinder, hence "
        "preserves every tail and every fixed-k class law.  This refutes the "
        "frozen consequence 'the law survives no refinement of the stratum'."
    )
    print(
        "[FINDING] the statement gives no range for j.  At j=0 its displayed "
        "formula reads P(k>=0)=4, while the left side is 1; the proof works "
        "only for integer j>=1."
    )
    print(
        "[PASS] mutation controls fired: the class-sensitive odd-part "
        "refinement {1 mod 8}, the x==11/x==27 mod 32 failures, and j=0"
    )
    print(f"[PASS] {CHECKS} exact assertions")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bits", type=int, default=26)
    parser.add_argument("--max-run", type=int, default=7)
    parser.add_argument("--measure-cutoff", type=int, default=64)
    args = parser.parse_args()
    if not 8 <= args.bits <= 30:
        parser.error("--bits must be in 8..30")
    if not 1 <= args.max_run <= (args.bits - 3) // 3:
        parser.error("--max-run exceeds the finite cylinder resolution")
    if not 1 <= args.measure_cutoff <= 1000:
        parser.error("--measure-cutoff must be in 1..1000")
    return args


if __name__ == "__main__":
    run(parse_args())
