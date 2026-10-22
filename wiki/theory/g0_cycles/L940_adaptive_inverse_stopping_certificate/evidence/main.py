"""Exact finite policy certificate for L940.

From the repository root run uv run --no-sync python followed by this path.
Default and --quick agree. At s=3/2, c=200001/200000, kill every odd
integer through 199999 and retain every actual inverse branch. Starting
at n=86093441, evaluate the entire reachable graph below H=86093441000;
all branches leaving H pay the complete geometric boundary tail.
Integer intervals with scale 2^80 enclose all weights and operations.
Fail if a cycle or the 250000-state cap prevents completion. Check that
the resulting cost is strictly below 691/1000 and has a depth bound at
most 106. The node count is an audit, not a replacement for a bound.

Small boundary cases include a killed root, a root divisible by three,
and a one-step root whose actual children all leave the height interval.
No external input, cached verdict or output file. Expected runtime:
under five seconds. The all-integer supplier is not asserted; the
unbounded conditional cycle consumer is proved in _proof.md. Finite
entry of F is the separately checked dependency L933(f).
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser

from util.policy import finite_policy


def main() -> int:
    """Run the boundary checks and the complete claimed policy."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    killed = finite_policy(1, 199999)
    dead = finite_policy(200001, 200001)
    boundary = finite_policy(200005, 200005)
    checks.check("F is killed at depth zero", killed.lower == killed.upper == killed.depth == 0)
    checks.check("a multiple of three has an empty inverse row", dead.lower == dead.upper == 0 and dead.depth == 1)
    # 200005=1 mod 3, and its smallest child exceeds H. Exact row is c*3 sqrt(3)/7.
    exact_square = Fraction(200001, 200000) ** 2 * Fraction(27, 49)
    checks.check(
        "the all-boundary row encloses its exact complete geometric sum",
        boundary.depth == 1 and boundary.states == 1
        and Fraction(boundary.lower, boundary.scale) ** 2 <= exact_square
        <= Fraction(boundary.upper, boundary.scale) ** 2,
    )
    result = finite_policy(86093441, 86093441000)
    detail = (
        f"states={result.states}, depth={result.depth}, "
        f"cost in [{result.lower}/{result.scale}, {result.upper}/{result.scale}]"
    )
    print(f"  {detail}")
    checks.check("the entire finite-height policy has settled", result.states == 105743)
    checks.check("depth 106 suffices for the enclosed policy", result.depth <= 106)
    checks.check("the complete priced stopping cost is below 691/1000", 1000 * result.upper < 691 * result.scale)
    checks.check("the concrete price exceeds exp(s/600000)", Fraction(1, 200001) > Fraction(1, 400000))
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
