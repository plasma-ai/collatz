"""Check actual return domains, all-power reductions and native controls."""

import contextlib
import importlib
import io
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    reports = {}
    for name in ['operations', 'powers', 'commutator', 'center_scan', 'controls']:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                module = importlib.import_module('util.' + name)
                report = module.result if name == 'controls' else module.main()
            reports[name] = report
            checker.check(name, True)
        except Exception as error:
            checker.check(name, False, str(error))
    if 'operations' in reports:
        rows = reports['operations']['sources']
        checker.check(
            'one-copy scope and identity outcomes',
            [r['loops'] for r in rows] == [0, 0, 16, 56, 4, 11]
            and sum(r['counts'].get('integral', 0) for r in rows) == 292
            and all(r['counts'].get('integral_nonidentity', 0) == 0 for r in rows),
        )
    if 'powers' in reports:
        rows = reports['powers']['controls']
        checker.check(
            'all-power candidate table',
            [
                (
                    r['counts'].get('candidates', 0),
                    r['counts'].get('valid_candidates', 0),
                )
                for r in rows
            ]
            == [(0, 0), (0, 0), (14, 12), (418, 258), (0, 0), (14, 3)],
        )
        checker.check(
            'no integral distinct-center candidate',
            all(r['counts'].get('valid_integer', 0) == 0 for r in rows),
        )
    if 'commutator' in reports:
        rows = reports['commutator']['controls']
        checker.check(
            'commutator domain table',
            [r['counts'].get('valid', 0) for r in rows] == [0, 0, 0, 19, 0, 0],
        )
        checker.check(
            'commutator nonintegrality',
            all(r['counts'].get('valid_integer', 0) == 0 for r in rows),
        )
    if 'center_scan' in reports:
        checker.check(
            'outside-class census',
            reports['center_scan']['counts']
            == {
                'sources': 1666,
                'loops': 6352,
                'nonnegative_center': 157,
                'ordinary_descent': 157,
                'floor_descent': 0,
            },
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
