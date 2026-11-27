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

def digit(x, i):
    return x // 3 ** i % 3

def build(q, U, F, P):
    """Return distances d_1<...<d_q=P (from word end) or raise."""
    mod = 3 ** (q + 1)
    require(q >= 2 and U % 3 != 0 and (F % 3 ** q == U % 3 ** q), 'q >= 2 and U % 3 != 0 and (F % 3 ** q == U % 3 ** q)')
    require(pow(2, -P, 3) * U % 3 == 1, 'pow(2, -P, 3) * U % 3 == 1')
    phi = -pow(2, -P, mod) * U % mod
    forb = -pow(2, -P, mod) * F % mod
    term = lambda i, d: 3 ** (i - 1) * pow(2, -d, mod) % mod
    ds = []
    S = 1
    if q >= 3:
        for d1 in (4, 6, 8):
            S1 = (S + term(1, d1)) % mod
            if digit(S1, 1) != digit(phi, 1):
                break
        ds.append(d1)
        S = S1
        for j in range(2, q - 1):
            ok = False
            for dl in range(2, 8):
                dj = ds[-1] + dl
                Sj = (S + term(j, dj)) % mod
                if Sj % 3 ** j == phi % 3 ** j and digit(Sj, j) != digit(phi, j):
                    ok = True
                    break
            if not ok:
                raise RuntimeError(f'phase A stuck q={q} j={j}')
            ds.append(dj)
            S = Sj
    lo = max(P - 19, ds[-1] + 1 if ds else 4, 4)
    last = term(q, P)
    for d in range(lo, P - 1):
        if q == 2 and d % 2:
            continue
        Sx = (S + term(q - 1, d) + last) % mod
        if Sx % 3 ** q == phi % 3 ** q and Sx != forb:
            ds += [d, P]
            return ds
    raise RuntimeError(f'finisher stuck q={q}')

def word_from(ds):
    q, P = (len(ds), ds[-1])
    s = sorted((P - d for d in ds))
    w = ['E'] * P
    for p in s:
        w[p] = 'O'
    return ''.join(w)

def compile_word(q, U, F, P):
    ds = build(q, U, F, P)
    w = word_from(ds)
    require(len(w) == P and w.count('O') == q and (w[0] == 'O'), "len(w) == P and w.count('O') == q and (w[0] == 'O')")
    require('OO' not in w, "'OO' not in w")
    t = len(w) - 1 - w.rfind('O')
    require(t % 2 == 1 and t >= 3, 't % 2 == 1 and t >= 3')
    cw = 0
    ones = 0
    for idx, ch in enumerate(w):
        if ch == 'O':
            ones += 1
    s = [i for i, ch in enumerate(w) if ch == 'O']
    cw = sum((3 ** (q - k - 1) * 2 ** s[k] for k in range(q)))
    N = -(2 ** P + cw)
    require(N % 3 ** q == U % 3 ** q and N % 3 ** (q + 1) != F % 3 ** (q + 1) and N % 3, 'N % 3 ** q == U % 3 ** q and N % 3 ** (q + 1) != F % 3 ** (q + 1) and N % 3')
    x = Fraction(N, 3 ** q)
    for ch in w:
        par = x.numerator * pow(x.denominator, -1, 2) % 2
        require((ch == 'O') == (par == 1), "(ch == 'O') == (par == 1)")
        x = (3 * x + 1) / 2 if par else x / 2
    require(x == -1, 'x == -1')
    return w

def pmin(q, U):
    P = 7 * q + 9
    while pow(2, -P, 3) * U % 3 != 1:
        P += 1
    return P

def rational_word(x, limit=3000):
    """Native forward word until -1, positive, zero, repeated rational or cap."""
    seen = set()
    w = []
    for _ in range(limit):
        if x == -1:
            return ('minus_one', ''.join(w), x)
        if x >= 0:
            return ('nonnegative', ''.join(w), x)
        if x in seen:
            return ('cycle', ''.join(w), x)
        seen.add(x)
        odd = x.numerator % 2
        w.append('O' if odd else 'E')
        x = (3 * x + 1) / 2 if odd else x / 2
    return ('cap', ''.join(w), x)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    count=0
    for q in range(2,7):
        for U in range(1,3**q):
            if U%3==0:
                continue
            for lift in range(3):
                for extra in (0,2):
                    compile_word(q,U,U+lift*3**q,pmin(q,U)+extra)
                    count+=1
    require(count==4356, "full small compiler grid")
    for q in (7,13,53,80,120):
        for U in (1,2,3**q-1):
            for lift in range(3):
                for extra in (0,2):
                    compile_word(q,U,U+lift*3**q,pmin(q,U)+extra)
                    count+=1
    require(count==4446, "declared compiler grid")
    for j in range(2,14):
        B=(2**(2*j+1)+1)//3
        status,word,end=rational_word(F(-B))
        require(status=='minus_one' and word=='O'+'E'*(2*j) and B%2, "odd integer fallback")
    require({((2**(2*j+1)+1)//3)%3 for j in (2,3,4)}=={0,1,2}, "integer fallback residues")
    for t in (3,5,7):
        xi=-F(2**(t+1)+1,3)
        require(rational_word(xi)[:2]==('minus_one','O'+'E'*t), "denominator-three fallback")
    require({(-(2**(t+1)+1))%9 for t in (3,5,7)}=={1,4,7}, "three ternary lifts")
    nums={-(2**(e+1)+1)%27 for e in (3,5,7)}
    nums={(2**(a+1)*p-3)%27 for p in nums for a in range(1,6)}
    require(sorted(n for n in nums if n%9==2)==[20] and sorted(n for n in nums if n%9==4)==[22], "q=2,A=2 narrow-alphabet failure")
    for e,B in ((5,15),(11,911),(17,58255)):
        xi=F(4*(1-2**e),9)-1
        require(F(2,9)-xi==B and rational_word(xi)[:2]==('minus_one','OO'+'E'*e), "separate q=2 fallback")
    alpha=-F(2**72*(2**100+1),9)
    require(alpha+F(5*2**24,4*9)<1, "fixed denominator does not control height")
    require(72+51-5==118 and 7*53+9==380, "fixed-original precision counterexample")
    print("Native compiler cases:",count,"; all stated fallback and qualification checks passed")
    return CHECKER.finish()

if __name__ == "__main__":
    raise SystemExit(main())
