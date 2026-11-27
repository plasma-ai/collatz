"""Check exact rewrite semantics, subsystem cones, and 72 rational certificates.

No optimization is performed and no cached solver verdict is consumed.
The complete finite suite also runs in --quick mode.
"""

from tools import Checker, evidence_parser
from util.certificates import check_all
from util.cones import main as cone_controls
from util.rewrites import diagnostics


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, operation in (
        ('literal rewrites, exact reachable guards, and native cycles', diagnostics),
        ('explicit odd-only and even-only cone certificates', cone_controls),
        ('all 72 exact rational exclusion certificates', check_all),
    ):
        try:
            operation()
        except (ValueError, OSError, KeyError, TypeError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
