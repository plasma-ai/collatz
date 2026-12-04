"""Exact replay of eight native original mergers and their infinite residue guards."""
from fractions import Fraction as F
import json
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
HERE = Path(__file__).resolve().parent
AREA = HERE.parent.parent
A0, DA = 121033243190, 125524238436
N0, DN = 181549864782, 188286357654


def need(name, condition):
    if not CHECKER.check(name, condition):
        raise ValueError(name)


def native(y, cap, c0=-10):
    z, o, c = (y + c0) % (1 << (cap + 8)), 0, c0
    rows, word = [(o, c)], []
    for t in range(cap):
        b = z & 1
        word.append(b)
        if b:
            o, c, z = o + 1, 3*c + 2**t, (3*z + 1)//2
        else:
            z //= 2
        rows.append((o, c))
    return rows, word


def originals():
    path = AREA / 'L10002_center_exit_mergers/evidence/assets/originals.json'
    return json.loads(path.read_text())


def v2(n):
    if not n:
        raise ValueError('v2 of zero: insufficient precision or false nonzero hypothesis')
    return (n & -n).bit_length() - 1


def first_meeting(y, rows, cap, mod):
    best = None
    for d in range(-cap, cap + 1):
        z, p, c = (pow(3, d, mod)*y - 1) % mod, 0, -1
        for t in range((best[0] if best else cap + 1)):
            if rows[t] == (d+p, c):
                best = (t, d)
                break
            if z & 1:
                p, c, z = p+1, 3*c+2**t, (3*z+1)//2
            else:
                z //= 2
    return best


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = originals()
    need('eight original inputs', len(data) == 8)
    for r in data:
        a, n = A0+DA*r['j'], N0+DN*r['j']
        tm, d = r['tm'], r['d']
        mod = 1 << (tm+12)
        y = pow(3, a, mod)
        rows, bits = native(y, tm+4)
        first_floor = next(t for t, (_,c) in enumerate(rows) if c >= -2**t)
        first_positive = next(t for t, (_,c) in enumerate(rows) if c > 0)
        need(r['label']+' first floor', first_floor == r['tb'])
        need(r['label']+' first positive', first_positive == r['positive'])
        if r['label'].startswith('k=') or r['label']=='carry_counterexample':
            k = int(r['label'][2:]) if r['label'].startswith('k=') else 9
            q, p = 3**k-2**(k+1), 9*(3**k-2**(k+1))-2**k
            expected = [int(t%(k+1)<k) for t in range(tm)]
            need('resonance '+r['label'], 2+v2(a-2)==k)
        elif r['label']=='zero_tail':
            q, p = 81, 745
            expected = [1]*4+[0]*(tm-4)
        else:
            q, p = 2187, -109
            prefix = 'OOOOEEEEOOEEEEO'
            expected = [int(b=='O') for b in prefix]+[0]*(tm-len(prefix))
        need('exact shadow valuation '+r['label'], v2((q*y-p)%mod)==r['exit'])
        need('actual exit letter '+r['label'],
             next(t for t in range(tm) if bits[t]!=expected[t])==r['exit'])
        crows, cw = native(pow(3,d,mod)*y%mod, tm, -1)
        need('native affine meeting '+r['label'], rows[tm]==(d+crows[tm][0],crows[tm][1]))
        earliest = first_meeting(y, rows, tm, mod)
        need('complete first formal clock '+r['label'], earliest is not None and earliest[0]==tm)
        need('unchanged original price '+r['label'], 1<=a+d<n-1 and 2*tm+10<n//35)
        guard = 1 << (tm-4)
        for mult in (1,3):
            y2 = pow(3,a+DA*guard*mult,mod)
            need('source guard '+r['label'], native(y2,tm)[1]==bits[:tm])
            need('companion guard '+r['label'], native(pow(3,d,mod)*y2%mod,tm,-1)[1]==cw)
        y3 = pow(3,a+DA*(guard//2),mod)
        need('half guard changes word '+r['label'], native(y3,tm)[1]!=bits[:tm])
        print(f"{r['label']}: exit={r['exit']} b={first_floor} tau={first_positive} meeting=({tm},{d})")
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
