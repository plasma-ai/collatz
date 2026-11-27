"""Exact whole-block transport and W/Y lattice controls for L2121."""
from tools import evidence_parser
from transport import CHECKER, first_test, lattice_checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for gaps in ((12, 13, 14, 17), (12, 13, 14, 20)):
        for coordinate in ("W", "Y"):
            first_test(coordinate, gaps)
    lattice_checks()
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
