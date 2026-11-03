"""Check the two-generator finite-orbit classifier on small moduli.

Run from the repository root:
    uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/main.py

The repository Python environment supplies the shared evidence harness. The
finite census uses exact integers and takes seconds. Bounded trajectories
check consistency, not the universal mathematical argument. Failure gives a
nonzero exit; assertion-disabled execution is rejected by the check module.
"""

from two_generators import main as check_two_generators
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    name = 'complete two-generator classifier on all small-modulus pairs'
    try:
        check_two_generators()
    except AssertionError as exc:
        checker.check(name, False, repr(exc))
    else:
        checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
