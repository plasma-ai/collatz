"""Compute the exact relaxed adelic boundary budget and its certified tail.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/evidence/main.py

Full in both modes. Python, tools and exact fractions; typically seconds and
under 1 GiB. Resolves every odd integer through 1000000 under 3x-1 by its
first hit of 2 or an explicitly detected cycle. A path reaching the 100000
step safety limit fails, rather than being discarded. The analytic tail in
the proof handles every omitted integer without a convergence assumption.
Also checks the five-map first generation; it supplies no five-map tail.
All inputs are in the code, with no external data or output files.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser
from util.five_flow import first_generation
from util.tree_budget import tree_budget


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    row = tree_budget()
    expected = F(
        1647939497089804932530398381413800206932955568518088674660335603,
        32910091146424120843099383651147010099654717312671597266972180480,
    )
    checker.check("163485 odd first-hit-tree members through one million",
                  row["tree_count"] == 163485 and row["limit"] == 1000000)
    checker.check("exact finite boundary sum", F(row["H"]) == expected)
    checker.check("certified all-integer tail and strict bound 626/12500",
                  F(row["tail"]) == F(5, 5999994)
                  and F(row["bound"]) == expected + F(5, 5999994)
                  and F(row["bound"]) < F(626, 12500))
    checker.check("five-map first generation only", first_generation() == F(35296, 209715))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
