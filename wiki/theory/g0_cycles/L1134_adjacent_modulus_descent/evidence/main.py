"""Check the transfer fixtures and the adjacent-modulus counterexample.

Domain: the L1057 word, two specified letter swaps, the L1058 UUV fixture,
and eight integral affine cycles. Arithmetic is integer/Fraction throughout;
displayed decimals are not premises. The full run checks all finite weight
remainders plus exact reductions of the infinite tails, conditional on the
published logarithm bounds identified in the mathematical owner. It also
checks the complete initial-word descent tests. --quick omits those finite
weight remainders and complete descent tests; it does not verify L1134.

Run from the repository root with uv run --no-sync python -O followed by
this path. Dependencies: Python standard library, tools.Checker, and the
declared canonical word and exact helpers in L1057. Expected full runtime:
one to three minutes on one core. No discovery output is read.
"""

from fractions import Fraction
import json
from pathlib import Path
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "wiki").is_dir())
sys.path.insert(0, str(ROOT))

from tools import Checker, evidence_parser
from util import rank, transfer, weighted_pairs


def initial_descent():
    """Check every possible finite F>=1 and all of its neighbors."""
    base = json.loads(transfer.WORD_PATH.read_text())
    counts = []
    for swap in (None, (195, 264)):
        word = base.copy()
        if swap:
            i, j = swap
            word[i], word[j] = word[j], word[i]
        delta, values = transfer.rotations(word)
        cache = {}

        def minimum(a, b):
            if (a, b) not in cache:
                m = 2**a * 3**b
                table = transfer.tables(values, delta, m)
                n = min((left[0] + table[-r % m][0]
                         for r, left in table.items() if -r % m in table),
                        default=None)
                cache[a, b] = None if n is None else Fraction(n, m * delta)
            return cache[a, b]

        bad = []
        a = 0
        while 2**a * delta <= 4 * max(values):
            b = 0
            while 2**a * 3**b * delta <= 4 * max(values):
                value = minimum(a, b)
                if value is not None and value >= 1:
                    bad.append((a, b, value))
                b += 1
            a += 1
        for a, b, value in bad:
            adjacent = [(c, d) for c, d in ((a-1, b), (a+1, b),
                                          (a, b-1), (a, b+1))
                        if c >= 0 and d >= 0]
            transfer.require(any((v := minimum(c, d)) is not None and v < value
                                 for c, d in adjacent),
                             "initial fixture has an improving neighbor")
        counts.append(len(bad))
    transfer.require(counts == [103, 101], "complete initial bad-cell counts")
    return counts


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        result = transfer.verify()
        checker.check("local residues and the global height envelope construct the original match",
                      result["K"] == 306 and result["A"] == 485
                      and result["pair_support"] == 11742
                      and result["ordered_complementary_matches"] == 4
                      and len(result["winners"]) == 1
                      and result["winners"][0]["indices"] == (167, 170, 170, 189)
                      and result["envelope_matches"][0]["upper_sum_floor"] < 33258)
        checker.check("coarse transfer loses minima, lifted transfer retains them",
                      result["one_state_signatures"] == 286
                      and result["coarse_transfer_failure"]["direct_support"] == 265
                      and result["coarse_transfer_failure"]["transferred_support"] == 249
                      and result["coarse_transfer_failure"]["lost_count"] == 16)
        checker.check("L1058 pair alternative and eight integer controls",
                      result["controls"]["integer_controls"] == 8
                      and result["l1058_family"]["proven_v2_at_least"] == 2301)

        for swap, modulus, cutoff, floor in (
            ((195, 264), 62208, 69, Fraction(2387899, 250000000000)),
            ((155, 147), 52488, 68, Fraction(34575911, 10**12)),
        ):
            data = weighted_pairs.verify(swap, (34992, modulus), full=not args.quick)
            checker.check(f"source specialization, exact tail reductions and modulus change {swap}",
                          data["mixed_cutoff"] == cutoff
                          and Fraction(data["eta_lower"]) == floor
                          and not data["fixed_moduli"][34992]["certificate"]
                          and data["fixed_moduli"][modulus]["certificate"])
            checker.check(f"displayed least positive axis residues {swap}",
                          data["tail_least_exponents"] == (
                              [1883374237252436223503259753705212, 55290798818526122526077]
                              if swap == (195,264) else
                              [974497783414242475912093608693354, 205350934411296893049625]))
            checker.check(f"global envelope supplies the repairing certificate {swap}",
                          data["envelope_upper_bounds"][modulus]
                          <= (52577 if modulus == 62208 else 44079))
            if not args.quick:
                checker.check(f"complete finite weight remainders {swap}",
                              data["finite_remainders_rerun"])

        data = rank.verify()
        checker.check("six exact minima, strict local trap, optimal barrier and diagonal repair",
                      data["K"] == 306 and data["A"] == 485 and data["m"] == 110
                      and data["barrier_path"] == [(4, 7), (4, 8), (3, 8)]
                      and len(data["tables"]) == 6)
        checker.check("integer controls retain their nondecreasing minimum",
                      [Fraction(x["minimum_four_sum_norm"])
                       for x in data["integer_controls"]] == [1, 1, 1, 1, 1, 1, 3, 3])
        for row in data["tables"]:
            print(f'  cell {row["cell"]}: F={row["ratio"]}; phases={row["indices"]}')
        if not args.quick:
            checker.check("complete initial-word adjacent-descent tests",
                          initial_descent() == [103, 101])
        else:
            print("QUICK: finite weight remainders and complete initial descent tests omitted; "
                  "this run does not establish the all-weight hypothesis of L1134.")
    except (ArithmeticError, ValueError, KeyError, TypeError) as exc:
        checker.check("exact evidence obligations", False, str(exc))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
