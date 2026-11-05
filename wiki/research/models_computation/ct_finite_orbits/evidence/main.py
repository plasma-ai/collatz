"""Run finite exact checks for the class-transposition finite-orbit arguments.

Command from the repository root:
    uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/main.py

The repository Python environment supplies the shared evidence harness. The
checks take seconds and exit nonzero on failure. They check finite computation
components, exact compiler arithmetic, reserve and clock synchronization, an
exhaustive small-modulus classifier census, the three-generator 4/3 equivalence,
and exact arithmetic families with three or four generators. They do not prove
universality or replace the universal mathematical arguments.
"""

from corner_families import main as check_corner_families
from coupled_headers import main as check_coupled_headers
from eight_generators import main as check_eight_generators
from eight_source import main as check_eight_source
from endpoint_families import main as check_endpoint_families
from fixed_generators import main as check_fixed_generators
from four_thirds import main as check_four_thirds
from nine_generators import main as check_nine_generators
from two_generators import main as check_two_generators
from two_sheet_program import main as check_two_sheet_program
from uniform_generators import main as check_uniform_generators
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name, run in (
        ('two-phase source and positive-mask synchronization', check_eight_source),
        (
            'seven-row floor interpreter and eight-generator compiler',
            check_eight_generators,
        ),
        (
            'eight-branch ceiling interpreter and nine-generator reserve compiler',
            check_nine_generators,
        ),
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
        (
            'four-transposition coupled headers and signed digit instructions',
            check_coupled_headers,
        ),
        (
            'three-transposition two-sheet program and delimiter counterexample',
            check_two_sheet_program,
        ),
    ):
        try:
            result = run()
        except AssertionError as exc:
            checker.check(name, False, repr(exc))
        else:
            checker.check(name, result in (None, 0), f'check returned {result!r}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
