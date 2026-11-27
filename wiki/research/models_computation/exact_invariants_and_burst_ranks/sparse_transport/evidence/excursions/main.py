"""Exact author evidence for sparse precision and coupled pair excursions.

Checks the declared finite panels using integer and Fraction arithmetic;
all witnesses and domains are generated from constants in the local modules.
Default and --quick run the same full suite, normally a few seconds.
No cached outputs or external inputs are read. Universal claims also have
mathematical proofs; these checks prove neither convergence nor an energy bound.
Run from the repository root with uv run --no-sync python and this path.
"""

from tools import Checker, evidence_parser
from util import adjacent, closed, meetings, precision


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for module in (precision, adjacent, meetings, closed):
        module.run(checker)
        print(module.__doc__)
    print(
        "Scope: exact finite panels and witnesses; no global production or occupation estimate."
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
