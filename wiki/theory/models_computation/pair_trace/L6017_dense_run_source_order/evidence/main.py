"""Replay dense-run source-order certificates and their controls.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6017_dense_run_source_order/evidence/main.py

Full in both modes: 258 varying-run fixtures, 75 periodic specializations,
and four plus-five prefixes. Exact integers/Fraction, tools and the retained
L6016 trajectory helper; normally seconds, no output files. The potential
proof, not these finite replays, establishes the full language theorem.
"""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import runpy

from tools import Checker, evidence_parser

COMMON = Path(__file__).resolve().parents[2] / (
    "L6016_shifted_completion_comparison/evidence/util/completion.py"
)
helpers = runpy.run_path(str(COMMON))
data, realizer = helpers["data"], helpers["realizer"]
require, trajectory = helpers["require"], helpers["trajectory"]


def dense_case(runs, lift):
    word = "".join("1" * run + "0" for run in runs)
    source = realizer(word, lift)
    rows = trajectory(source, len(word))
    require(source > 0 and source % 4 == 3, "ordinary integer source gap")
    require(rows[-1].word == word, "complete actual parity word")
    side = trajectory(source + 2, 2)
    require(side[-1].clock == F(3, 4), "only larger candidate contracts")
    for row in rows:
        require(row.clock >= 1, "dense coefficient prefix noncontracting")
        require(F(row.value + 5) / row.clock <= source + 5, "shift-five bound")
        require(row.shifted < source + 5, "shift-one source ceiling")
        if row.clock < F(3, 2):
            require(side[1].value > row.value, "one-step head cannot meet")
    start = 0
    for run in runs:
        before, after = rows[start], rows[start + run + 1]
        charge = F(after.value + 5) / after.clock - F(before.value + 5) / before.clock
        require(charge == (9 * F(2, 3)**run - 4) / before.clock <= 0,
                "exact block charge")
        start += run + 1


def periodic_case(run, repeats, lift):
    word = ("1" * run + "0") * repeats
    source = realizer(word, lift)
    radius = F(3**run - 2**run, 3**run - 2**(run + 1))
    rows = trajectory(source, len(word))
    require(rows[-1].word == word, "periodic finite integer realizer")
    for row in rows:
        phase = row.time % (run + 1)
        rho = 1 + F(3, 2)**phase * (radius - 1)
        require(row.value == row.clock * (source + radius) - rho,
                "negative fixed point affine identity")
        require(row.shifted < source + radius, "periodic shifted ceiling")
    if run == 2:
        require(source == 8**repeats * (lift + 1) - 5, "closed physical source")
    else:
        require(radius < 2, "no larger odd source fits")


def controls(checker):
    lengths = []
    for source in (7, 13, 31, 127):
        rows = trajectory(source, 100, multiplier=5)
        stop = next(row.time for row in rows if row.word.endswith("00"))
        for row in rows[1:stop]:
            require(row.clock >= 1, "plus-five dense prefix noncontraction")
            require(row.shifted <= source + 1, "plus-five comparison potential")
            require((F(row.value) + F(1, 3)) / row.clock < source + 1,
                    "natural plus-five shifted ceiling")
        lengths.append(stop - 1)
    checker.check("plus-five comparison controls do not force convergence",
                  lengths == [24, 4, 7, 11])
    require(9 * F(2, 3) - 4 == 2, "singleton odd block has positive charge")
    checker.check("singleton odd runs defeat the nonpositive-charge extension", True)


def main():
    evidence_parser("Exact dense-run comparisons; full in both modes.").parse_args()
    checker = Checker()
    cases = list(product((2, 3, 5), repeat=4))
    cases += [(2,) * 12, (2, 3) * 8, (3, 2, 4, 2, 5, 2, 6, 2),
              (2, 7, 2, 2, 4, 3, 2, 9), (4,) * 7]
    for runs in cases:
        for lift in (0, 1, 11):
            dense_case(runs, lift)
    checker.check("all 258 varying-run physical source replays", len(cases) * 3 == 258)
    for run in range(2, 7):
        for repeats in (1, 2, 4, 12, 30):
            for lift in (0, 1, 7):
                periodic_case(run, repeats, lift)
    checker.check("all 75 periodic closed-form replays", True)
    controls(checker)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
