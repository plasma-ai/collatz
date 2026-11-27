"""Check original preparations, return-word prices and actual controls."""

from tools import Checker, evidence_parser
from util import loops, preparation


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, check in (("ordinary preparations and inverse records", preparation.checks),
                        ("original return words and inverse prices", loops.checks)):
        try:
            check()
            checker.check(name, True)
        except Exception as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
