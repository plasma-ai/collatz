# evidence: entry
"""Exact evidence for norm, native return, joint-majorant and spacing claims.

Run with uv run --no-sync python followed by this repository-relative path.
Default covers 35042 band words in 36 cells, 53 small rank norms, the retained
three-interval norm escape, native controls and both complete long words,
four kernel cells through (15601,24727), and all declared spacing tests.
Arithmetic is exact integer/rational arithmetic; SymPy supplies resultants,
and NumPy sorts checked-width integer arrays. Floating output is display only.
Expected runtime: seconds to a few minutes. No uniform or all-height exclusion
is checked. --quick reduces the band domain and omits the largest full kernel,
one-bit and translated-window scans, but still rechecks every retained pair.
"""
from tools import Checker, evidence_parser
from util.joint_checks import tests


def main():
    args=evidence_parser(__doc__).parse_args()
    checker=Checker()
    for name,run in tests(args.quick):
        try:
            run()
        except Exception as exc:
            checker.check(name,False,f'{type(exc).__name__}: {exc}')
        else:
            checker.check(name,True)
    if args.quick:
        print('QUICK scope: largest scans and band-domain tails omitted.')
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
