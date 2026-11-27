"""Exact finite evidence for growing burst arithmetic, without a convergence claim."""

from fractions import Fraction

from tools import Checker, evidence_parser
from util import lattice_checks, product_checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    reports = []
    for label, run in (
        ("products, positive partitions, conductors and completion controls", product_checks.run),
        ("nested relation lattices, saturation, small-Q example and repetitions", lattice_checks.run),
    ):
        try:
            result = run()
        except (RuntimeError, ArithmeticError, ValueError, OSError) as error:
            checker.check(label, False, str(error))
        else:
            reports.append(result)
            counts = result.get("counts", result.get("checks"))
            checker.check(label, bool(counts) and all(n > 0 for n in counts.values()), str(counts))
    if len(reports) == 2:
        products, lattices = reports
        gaps = products["large_gap_panel"]
        checker.check(
            "stated finite gap maxima by exact rational comparison",
            [gaps[g]["max_r"] for g in (3, 4, 6)] == [17, 9, 5]
            and [gaps[g]["max_ratio"] for g in (3, 4, 6)]
            == [Fraction(2**46, 14780), Fraction(2**23, 2524), Fraction(64)],
        )
        tapes = lattices["growing_nonconstant_tapes"]
        checker.check(
            "guarded nonconstant tapes retain the stated dimensions and source heights",
            [row["r"] for row in tapes] == [8, 16, 32, 64, 128]
            and [row["source_bits"] for row in tapes] == [29, 50, 113, 225, 449]
            and all(row["index"] == 1 and row["max_local_coefficient"] == 27
                    and row["max_burst_block_repetitions"] == 2 for row in tapes),
        )
        checker.check(
            "full-conductor primitive short-chain lifts",
            [(row["r"], row["primitive_lift"]) for row in products["full_chain_checks"]]
            == [(4, 1), (8, 0), (32, 0), (64, 0), (128, 0)],
        )
        long_row = products["products"][-1]["rows"][-1]
        checker.check(
            "retained original fails both large-Q threshold tests exactly",
            (long_row["r"], long_row["A"], long_row["E"]) == (1668, 7436, 3331)
            and not long_row["reaches_balanced_threshold"]
            and not long_row["nested_reaches_threshold"]
            and lattices["large_fixture"]["long_tails"] == 411,
        )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
