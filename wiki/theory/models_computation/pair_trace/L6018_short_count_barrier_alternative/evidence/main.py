"""Verify the exact 44-symbol counterexample, including all short-count heads.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/evidence/main.py

Both modes check the full witness, all P<=28 improving lengths, all equal
clocks, literal small-word controls, and a separate shortest-word recursion.
Exact integers/Fraction, tools, retained L6016 and inverse-efficiency helpers.
Normally seconds; no external data or output files. P>28 is not excluded.
"""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import runpy

from tools import Checker, evidence_parser
from util.short_count import data, equal_words, find_gain

PAIR = Path(__file__).resolve().parents[2]
helpers = runpy.run_path(str(PAIR / (
    "L6016_shifted_completion_comparison/evidence/util/completion.py"
)))
require, trajectory = helpers["require"], helpers["trajectory"]


def literal_controls(checker):
    words = ["".join(bits) for length in range(9) for bits in product("01", repeat=length)]
    # Literal enumeration does not use the decreasing-count transition.
    rows = [(word, *data(word)) for word in words]
    buckets = {}
    for word, length, count, carry in rows:
        residue = carry * pow(2**length, -1, 3**count) % 3**count
        buckets.setdefault((count, residue), []).append((word, length, carry))
    for word, length, count, carry in rows:
        literal = False
        for odd in range(1, count + 1):
            residue = carry * pow(2**length, -1, 3**odd) % 3**odd
            if any(3**odd * 2**length > 3**count * 2**m
                   for _, m, _ in buckets.get((odd, residue), [])):
                literal = True
        answer, _ = find_gain(word)
        require((answer is not None) == literal, "short-count recursion vs literal words")
        if answer is not None:
            m, p, c = data(answer)
            require(3**p * 2**length > 3**count * 2**m,
                    "returned strict gain")
            require((2**m * carry - 2**length * c) % 3**p == 0,
                    "returned full conductor")
        if word.startswith("1"):
            residue = carry * pow(2**length, -1, 3**count) % 3**count
            literal_ties = [(v, c) for v, m, c in buckets[(count, residue)]
                            if m == length and v.startswith("1")]
            result, _ = equal_words(word)
            require(result is not None and result[2] == len(literal_ties)
                    and result[0] == max(c for _, c in literal_ties),
                    "equal-clock count and maximum carry vs literal words")
    checker.check("all 511 short words: recursions match literal enumeration", len(words) == 511)


def witness(checker):
    word, source = "11011011010" * 4, 16199998659579
    length, count, carry = data(word)
    require((length, count, carry) == (44, 28, 143216635600885), "exact word data")
    left, side = trajectory(source, length), trajectory(source + 4, length)
    require(left[-1].word == word, "one actual original integer")
    require(all(row.clock >= 1 for row in left), "original noncontracting prefix")
    require(source < source + 4 < left[-1].completion, "larger candidate in source pool")
    require(all(row.clock >= 1 and row.completion < left[-1].completion
                and row.shifted < left[-1].shifted for row in side),
            "no side stopping event through the original horizon")
    require(side[-1].clock == 27 * left[-1].clock, "side clock is not an endpoint join")
    checker.check("fixed positive 44-symbol counterexample evades both barriers", True)
    answer, states = find_gain(word)
    require(answer is None, "all strict improvements with P<=28 excluded")
    checker.check("finite length bound exhausts all short-count heads", True)
    tie, tie_states = equal_words(word)
    require(tie == (carry, word, 1), "unique equal-clock word and no smaller tie")
    checker.check("all equal clocks have the original source", True)

    wiki = Path(__file__).resolve().parents[5]
    reference = wiki / (
        "research/spine_potential/g2_prime_top_density_kill_l528/leads/"
        "post_floor_residual/source_conditioned_inverse_join/"
        "evidence/util/inverse_efficiency.py"
    )
    shortest = runpy.run_path(str(reference))["shortest"]
    positions = [i for i, bit in enumerate(word) if bit == "1"]
    minima = []
    for odd in range(1, count + 1):
        suffix = word[positions[-odd]:]
        best, _ = shortest(suffix)
        m, p, c = data(best)
        require(p == odd, "separate minimum preserves count")
        require((2**m * carry - 2**length * c) % 3**p == 0,
                "separate solver full conductor")
        require(F(3**p * 2**length, 2**m * 3**count) <= 1, "minimum does not improve")
        minima.append(m)
    checker.check("separate last-odd-suffix minima",
                  minima == [2, 4, 5, 7, 8, 10, 11, 13, 15, 16, 18, 19, 21, 22,
                             24, 26, 27, 29, 30, 32, 33, 35, 37, 38, 40, 41, 43, 44])
    print(f"  exhaustive recursion states: strict {states}, equal {tie_states}")


def main():
    evidence_parser("Exact finite-alternative refutation; full in both modes.").parse_args()
    checker = Checker()
    literal_controls(checker)
    witness(checker)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
