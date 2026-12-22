"""Check a numerical example of five canonical class transpositions.

Run uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/five_generators/evidence/main.py.
The repository harness and Python integers and fractions suffice.
Allow a few minutes for 664 exchanges and the reverse walk at T=4, d=5,
J=2 and input 12. With --quick, check the construction and only the first
28 exchanges in each direction. Neither mode proves the uniform reduction.
"""

from tools import Checker, evidence_parser
from util.round_trip import check_round


def main() -> int:
    quick = evidence_parser(__doc__).parse_args().quick
    checker = Checker()
    label = 'first transfer and inverse' if quick else '12 to 204 and back'
    try:
        check_round(quick)
    except Exception as exc:
        checker.check(label, False, repr(exc))
    else:
        checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
