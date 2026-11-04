"""Run finite exact checks for the class-transposition finite-orbit arguments.

Command from the repository root:
    uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/main.py

The repository Python environment supplies the shared evidence harness. The
checks take seconds and exit nonzero on failure. They check finite computation
components, exact compiler arithmetic, clock-only synchronization, an exhaustive
small-modulus classifier census, the three-generator 4/3 equivalence, and two
exact four-generator arithmetic families. They do not prove universality or
replace the universal mathematical arguments.
"""

from corner_families import main as check_corner_families
from endpoint_families import main as check_endpoint_families
from fixed_generators import main as check_fixed_generators
from four_thirds import main as check_four_thirds
from two_generators import main as check_two_generators
from uniform_generators import main as check_uniform_generators
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name, run in (
        ('finite-budget components and exact graph compiler', check_fixed_generators),
        (
            'uniform synchronization and ten-generator clock-only compiler',
            check_uniform_generators,
        ),
        (
            'complete two-generator classifier on all small-modulus pairs',
            check_two_generators,
        ),
        (
            'signed 4/3 graph and three-transposition orbit equivalence',
            check_four_thirds,
        ),
        (
            'four-transposition endpoint families and finite predecessors',
            check_endpoint_families,
        ),
        (
            'four-transposition corner families and finite itineraries',
            check_corner_families,
        ),
    ):
        try:
            run()
        except AssertionError as exc:
            checker.check(name, False, repr(exc))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
