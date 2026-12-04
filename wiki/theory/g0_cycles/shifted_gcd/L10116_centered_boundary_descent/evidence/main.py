"""Exact author checks. Run from the repository root:

uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10116_centered_boundary_descent/evidence/main.py

Full coverage is used in both modes. Standard-library arithmetic
and the repository Checker are required. No files are written.
This is author evidence, not an independent examination.
"""
from tools import Checker, evidence_parser

evidence_parser("Check L10116 exact obligations.").parse_args()
CHECKER = Checker(quiet=True)

import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
INTERNAL = {(4, 5820), (5, 18970), (5, 19255), (5, 21370), (6, 101175), (6, 102695),
            (6, 110375), (6, 110780), (6, 151740), (7, 766140), (7, 771840), (7, 1214095)}
BOUNDARY = {(8, 6400640), (8, 10394775)}
H = INTERNAL | BOUNDARY


checks = 0


def require(ok, message):
    global checks
    checks += 1
    if not CHECKER.check(message, bool(ok)):
        raise ValueError(message)


def val(n):
    if n == 0:
        return 10**9
    return (abs(n) & -abs(n)).bit_length() - 1


def row(A, C, e):
    t = 3*C + 5
    require(val(t) == e and val(3*A) > e, 'exact cylinder valuation')
    return 3*A // 2**e, t // 2**e


s, h = F(5, 21), F(5, 42)
case_rows = []
for l, a in sorted(BOUNDARY):
    alpha0 = F(a, 8**l)
    p = alpha0 + s/8**l - s/8
    require(p > 0 and 4*F(7, 8) > p, 'positive coefficient and monotonicity')
    for j, b in sorted(H):
        rhs = F(b, 8**j) + s/8**j - s/8
        t = (rhs - F(7, 8)*F(5, 16))/p
        slope = 2**j*t - 2**l
        margin = slope*4 + 2**j*F(5, 16)
        require(slope < 0 and margin < 0, 'whole positive integer domain u>=4')
        case_rows.append(dict(source=[l, a], target=[j, b], Amax=str(t),
                              slope=str(slope), at_four=str(margin)))
        require(rhs/p < F(81, 16), 'at most three rows without a low reset')
    # Three simultaneous low ones have root u=0 modulo eight.
    A, C = 14*8, -5
    B, D = 14*8**l*8, -14*a-5
    level = l
    for _ in range(3):
        e, f = val(3*C+5), val(3*D+5)
        require(e == 1 and f % 3 == 1, 'coast word')
        A, C = row(A, C, e)
        B, D = row(B, D, f)
        level += (e-f)//3
        off = F(8**level*(C+5)-(D+5), 14)
        require(off.denominator == 1 and (level, off.numerator) not in H,
                'no H hit along the possible reset-free words')
    # u=1,3 reject immediately; u=2 has one allowed row, outside H.
    for u in (1, 2, 3):
        x, y = u, 8**l*u-a
        level = l
        for clock in range(2):
            e, f = val(42*x-10), val(42*y-10)
            if e % 3 != 1 or f % 3 != 1:
                break
            x = ((42*x-10)//2**e+5)//14
            y = ((42*y-10)//2**f+5)//14
            level += (e-f)//3
            require((level, 8**level*x-y) not in H, 'small input has no prior H hit')
        else:
            raise AssertionError('small input did not reject')
        require(True, 'small input rejection')

asset = ROOT / 'wiki/theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/evidence/assets/tested_boundary_returns.json'
replayed = 0
for source in json.loads(asset.read_text()):
    l, a = source['source']
    for ret in source['returns']:
        j, b = ret['target']
        wl, wh = ret['word']
        A, c, cv, dv, lev = F(1), F(0), F(0), F(0), l
        for e, f in zip(wl, wh):
            m = F(3, 2**e)
            kap = F(5, 14)*(1-F(1, 2**(e-1)))
            lev += (e-f)//3
            A, c = m*A, m*c+kap
            cv, dv = m*cv+h, m*dv+h/F(8)**lev
        beta0 = F(a, 8**l)-s+s/8**l
        betae = F(b, 8**j)-s+s/8**j
        require(lev == j and betae == A*beta0+cv-dv, 'centered identity')
        require(cv == c+s*(A-1) and 0 < dv <= cv/8, 'constant kick and level-one bound')
        replayed += 1
require(replayed == 24, 'all retained boundary returns replayed')

require(case_rows == json.loads((HERE/'assets/case_table.json').read_text()), 'complete retained endpoint table')
require(F(5,42) > F(5,336), 'level-zero estimate fails at the stated ordinary crossing')
print('28 endpoint cases, exact coasts and small inputs, 24 retained excursion identities.')

raise SystemExit(CHECKER.finish())
