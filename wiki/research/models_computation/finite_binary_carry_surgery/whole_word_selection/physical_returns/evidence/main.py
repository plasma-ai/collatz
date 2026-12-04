"""Exact evidence for affine transfer, physical returns, and rotation defects.

Checks embedded fixed words, complete finite seed domains, all vertices in two
strict bounded graphs, and all specified rotation pairs and translations.
Integer/Fraction arithmetic only; no search logs or external data. The written
proofs, not this finite check, establish the general conditional theorems.
No arbitrary ordinary-unit source-forcing assertion is checked or claimed.
"""

from contextlib import redirect_stdout
from io import StringIO

from util.checks import affine_checks, control_checks, defect_checks, return_checks

from tools import Checker, evidence_parser


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--details', action='store_true')
    args = parser.parse_args()
    checker = Checker()
    cases = [
        ('full affine transfer and its coefficient limits', affine_checks),
        ('pure-return certificate and complete bounded graphs', return_checks),
        ('all rotation defects and complete specified translations', defect_checks),
        ('native controls and exact failed seed mechanisms', control_checks),
    ]
    for name, run in cases:
        output = StringIO()
        try:
            with redirect_stdout(output):
                run()
        except Exception as error:
            checker.check(name, False, repr(error))
            print(output.getvalue(), end='')
        else:
            checker.check(name, True)
            if args.details:
                print(output.getvalue(), end='')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
