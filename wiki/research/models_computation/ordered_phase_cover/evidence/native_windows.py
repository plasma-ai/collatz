# evidence: entry
"""Exact finite native residue-window evidence.

Run from the repository root with uv run --no-sync python followed by this
file's repository-relative path. Default covers all declared cells through
(190537,301994), both complete long witnesses, controls, translated windows,
and the exact reciprocal-weight countermodels. Expected runtime: a few minutes.
--quick omits the two largest cells and the largest translated-window test.
No mode proves the uniform joint-count estimate or any all-height exclusion.
--exploratory additionally prints floating Fourier and strip diagnostics;
those displays carry no rigorous analytic or asymptotic warrant.
"""

from __future__ import annotations

from util.native_checks import tests

from tools import Checker, evidence_parser


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--exploratory', action='store_true')
    args = parser.parse_args()
    checker = Checker()
    for name, run in tests(args.quick):
        try:
            run()
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
        else:
            checker.check(name, True)
    if args.exploratory:
        from util.residue_cubes import fourier, strip

        print(
            'EXPLORATORY floating diagnostics; not theorem evidence:',
            fourier(),
            strip(),
        )
    if args.quick:
        print('QUICK scope: largest cells and translated window omitted.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
