"""Exact author checks; finite panels supplement the owning proof."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from fractions import Fraction
from pathlib import Path
import json

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)

def require(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)

CYCLE=[17,25,37,55,82,41,61,91,136,68,34]

def U(x):
    return (3 * x - 1) // 2 if x % 2 else x // 2

def v3(x):
    require(x, 'x')
    ans = 0
    while x % 3 == 0:
        x //= 3
        ans += 1
    return ans

def heads(bound):
    out = []
    for B in range(1, bound + 1, 2):
        x, w, seen = (B, '', set())
        while x not in CYCLE and x not in (1, 5, 7, 10) and (x not in seen) and (len(w) < 2000):
            seen.add(x)
            w += 'O' if x % 2 else 'E'
            x = U(x)
        require(len(w) < 2000, 'len(w) < 2000')
        if x in CYCLE:
            out.append((B, x, w))
    return out

def rational_tail(n, q, cap=5000):
    d = 3 ** q
    word = []
    seen = set()
    for _ in range(cap):
        if n == -d:
            return ('minus_one', ''.join(word), n, q)
        if n >= 0:
            return ('nonnegative', ''.join(word), n, q)
        if q == 0:
            if n in seen:
                return ('cycle', ''.join(word), n, q)
            seen.add(n)
        odd = n % 2
        word.append('O' if odd else 'E')
        if odd and q:
            d //= 3
            n = (n + d) // 2
            q -= 1
        elif odd:
            n = (3 * n + 1) // 2
        else:
            n //= 2
    return ('cap', ''.join(word), n, q)

def residual(r, c, B, C, head):
    k, A = (8, 13103)
    a, o = (len(head), head.count('O'))
    if 3 * r - k < a:
        return None
    j = (3 * r - k - a) // 11
    b = 3 * r - k - a - 11 * j
    s = v3(c * A)
    q0 = 2 * r + 6 - s
    q = q0 - o - 7 * j
    require(q >= 1, 'q >= 1')
    N = c * A // 3 ** s
    n = N * 2 ** b - C * 3 ** q
    return dict(r=r, c=c, B=B, C=C, head=head, a=a, o=o, j=j, b=b, q0=q0, q=q, n=n, pre=a + 11 * j, pre_odd=o + 7 * j)

def census(last=600, bound=255):
    palette = heads(bound)
    rows = []
    for r in range(24, last + 1):
        best = None
        caps = 0
        for B, C, head in palette:
            for c in (1, 2, 3):
                row = residual(r, c, B, C, head)
                if row is None:
                    continue
                st, w, n, q = rational_tail(row['n'], row['q'])
                caps += st == 'cap'
                if st == 'minus_one':
                    P = row['pre'] + len(w)
                    if best is None or P < best['P']:
                        best = dict(row, P=P, tail=w, extra=P - 3 * r, even=P - row['pre_odd'] - w.count('O'))
        rows.append(dict(r=r, best=best, caps=caps))
    missing = [x['r'] for x in rows if not x['best']]
    require(last == 600 and bound == 255 and len(palette) == 41 and len(rows) == 577,
            'complete declared seventeen-cycle panel')
    require(len(missing) == 221 and missing[0] == 327 and not any(x['caps'] for x in rows),
            'declared exact finite failures without capped trajectories')
    print('Certified integer heads:', len(palette))
    print('Tested r:', len(rows), 'missing:', missing[:30], 'total missing:', len(missing), 'capped:', sum((x['caps'] for x in rows)))
    print('Largest extra:', max(((x['best']['extra'], x['r']) for x in rows if x['best'])))
    for r in (24, 48, 80, last):
        b = rows[r - 24]['best']
        print(r, {k: b[k] for k in ('c', 'B', 'q', 'P', 'extra')} if b else None)

def missing_witness(r=327, bound=255):
    rows = []
    for B, C, head in heads(bound):
        for c in (1, 2, 3):
            row = residual(r, c, B, C, head)
            require(row is not None, 'row is not None')
            st, w, n, q = rational_tail(row['n'], row['q'])
            require(st == 'nonnegative', 'each failed r327 path becomes nonnegative')
            rows.append(dict(row, status=st, tail=w, terminal_n=n, terminal_q=q))
    from collections import Counter
    require(len(rows) == 123, 'complete failed r327 palette')
    print('Exact failed palette witness:', r, len(rows), dict(Counter((x['status'] for x in rows))))

def cycle_center(bits):
    """Fixed point of OOE (0) / OEO (1) blocks."""
    a, b = (F(1), F(0))
    for bit in bits:
        a, b = (9 * a / 8, (9 * b + (7 if bit else 5)) / 8)
    return b / (1 - a)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    row=json.loads((Path(__file__).resolve().parent/'assets/lift_debt.json').read_text())
    x=F(13103*2**64,3**53)-25
    for a in row['prefix']:
        require((x.numerator%2==1)==(a=='O'), "native original center prefix")
        x=(3*x+1)/2 if a=='O' else x/2
    require(x==F(row['n'],3**row['q']), "exact residual center")
    y=F(row['NW'],3**row['q'])
    for a in row['word']:
        require((y.numerator%2==1)==(a=='O'), "native compiled residual word")
        y=(3*y+1)/2 if a=='O' else y/2
    require(y==-1 and len(row['word'])==136 and row['word'].count('O')==18, "compiled residual endpoint")
    d=F(row['n']-row['NW'],3**row['q'])
    require(d.denominator==1 and d==row['Btail'] and v3(d.numerator)==0, "lost original lift digits")
    Bnew=25+F(2**55*d,3**35)
    require(str(Bnew)==row['Boriginal'] and Bnew.denominator==3**35, "nonintegral original pullback")
    require(abs(row['n'])<F(3**53,2), "nontrivial splice size regime")
    missing_witness()
    census(600,255)
    for r in (24,80,327):
        for B,C,head in heads(255):
            for c in (1,2,3):
                a=residual(r,c,B,C,head)
                b=residual(r+11,c,B,C,head)
                require(a['b']==b['b'] and b['q']==a['q']+1 and b['pre']==a['pre']+33, "seventeen-cycle rate deficit")
    for p in (1,2,7,24,25,40):
        kap=cycle_center([1]+[0]*(p-1))
        require(kap.denominator==9**p-8**p, "one-exception period denominator")
    require((9**25-8**25-1).bit_length()==80 and 3*25+4==79, "one-period depth failure")
    print("Full-lift witness, exact finite palette failures and denominator costs checked")
    return CHECKER.finish()

if __name__ == "__main__":
    raise SystemExit(main())
