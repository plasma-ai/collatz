"""Exact coupled moments, rank/sign controls, and mixed-shift finite witnesses."""
import contextlib
import io
from tools import evidence_parser
from util.common import CHECKER, verify
from util.coupled import solve
from util.moments import moments
from util.mixed import mix
from util.displacement import run as displacement

def main():
    args = evidence_parser(__doc__).parse_args()
    displacement()
    for D in ((2, 4) if args.quick else (2, 4, 7, 14)):
        for delta in (0, 3):
            for k in (0, D):
                report = moments(D, k, delta)
                verify(report['alignment_rank'] == 2 and report['dimension'] == delta+1,
                       'declared finite point-alignment rank and kernel dimension')
                verify(report['best']['root_negative'], 'plus-map coefficient sign in moment fixtures')
    for multiplier in (3, 5):
        for sign in (-1, 1):
            report = moments(4, -2, 0, multiplier, sign)
            verify(report['alignment_rank'] == 2 and report['dimension'] == 1,
                   'control point-alignment rank')
            verify(report['best']['root_negative'] == (sign == 1),
                   'exact sign reversal of control form')
    if not args.quick:
        # Full initial single-form grid and the sign/height repairs.
        for D in (2, 4, 7, 14):
            for D0 in (D-1, D, D+1):
                for k in sorted({0, 1, D//4, D//2, D, 2*D}):
                    solve(D, D0, k)
        for D in (4, 7, 14):
            solve(D, D-1, -2*D)
            for delta in (1, 3, 7):
                for k in sorted({-max(1, D//3), 0, max(1, D//3)}):
                    solve(D, D-1, k, deficit=delta)
        for k in (-2, 0, 2):
            solve(7, 6, k, multiplier=5, deficit=3)
        for D in (7, 14, 28):
            for delta in (D, 2*D, 3*D):
                for k in (-(D//3), 0, D//3):
                    solve(D, D-1, k, deficit=delta)
    total = 0
    expected = {4: (256, 504, 248, 253, 254),
                7: (853, 1596, 743, 851, 852),
                14: (3603, 6443, 2840, 3598, 3599)}
    for D in ((4,) if args.quick else (4, 7, 14)):
        ks = sorted({-max(1, D//3), 0, max(1, D//3), max(2, 2*D//3), D})
        for delta in (3, D):
            families = []
            for k in ks:
                with contextlib.redirect_stdout(io.StringIO()):
                    families.append(solve(D, D-1, k, deficit=delta))
            for start in range(len(ks)):
                for end in range(start+1, len(ks)):
                    forms = [f for family in families[start:end+1] for f in family]
                    report = mix(forms, dict(D=D, delta=delta, shifts=ks[start:end+1]))
                    best = report['best_negative']
                    verify(best is not None and best['margin'] > 0,
                           'positive-cone witness with positive actual margin')
                    verify(not best['certified_small_real_error'],
                           'selected mixed witness has no small-real-error certificate')
                    if start == 0 and end == len(ks)-1 and delta == 3:
                        row = tuple(best[key] for key in ('H', 'V', 'margin',
                            'real_error_lower_log', 'real_error_upper_log'))
                        verify(row == expected[D], 'named full-shift witness and real-error enclosure')
                    total += 1
    verify(total == (20 if args.quick else 60), 'complete declared mixed-shift grid')
    return CHECKER.finish()

if __name__ == '__main__':
    raise SystemExit(main())
