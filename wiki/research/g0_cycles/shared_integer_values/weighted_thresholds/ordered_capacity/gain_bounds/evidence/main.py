"""Check shifted gains, record controls, literal ascent costs and clock resets.

Default coverage includes all 6,553,600 declared three-ascent cylinders.
All obligations use integers or exact fractions and survive python -O.
"""

from tools import Checker, evidence_parser
from util.checks import clock_resets, ordinary_sources, record_controls
from util.three_runs import check_box


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for label, operation in (
        ('record identities, rational failures and literal controls', record_controls),
        ('ten complete ordinary trajectories and restricted gain bounds', ordinary_sources),
        ('single-orbit resets and repeated-block divisibility', clock_resets),
        ('6553600 exact three-ascent cylinders and 225 path replays', check_box),
    ):
        try:
            operation()
            checker.check(label, True)
        except (ValueError, TypeError, KeyError, IndexError, OSError, ZeroDivisionError) as exc:
            checker.check(label, False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
