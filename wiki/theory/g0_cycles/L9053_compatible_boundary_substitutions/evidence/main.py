"""Replay the six-length and two-state literal substitutions.

uv run --no-sync python -O wiki/theory/g0_cycles/L9053_compatible_boundary_substitutions/evidence/main.py

Exact integers/Fractions; no external mathematical inputs or outputs.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

X121 = {r: tuple(map(int, x)) for r, x in enumerate((
    '12141', '113131', '1111511', '11131311', '111214111', '1112222111',
), 1)}
ROWS = (
    (1,0,1,17,'152123111212111234'),
    (1,1,1,17,'432123111212111234'),
    (2,0,0,14,'1114122151131114'),
    (2,1,0,14,'3122122151131114'),
    (3,0,1,16,'1141313112111121234'),
    (3,1,1,16,'3221313112111121234'),
    (4,0,0,14,'112313112211241114'),
    (7,0,0,14,'112111312141112213114'),
    (11,0,0,12,'11211111112121222131151'),
    (13,0,0,14,'112111111113113122112213114'),
)
EDGES = {(r,i): (j,h,tuple(map(int,x))) for r,i,j,h,x in ROWS}
W = tuple(map(int, '112111111112'))
V = tuple(map(int, '2113122112213114'))


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def numerator(w, m=3):
    n = a = 0
    for e in w:
        n, a = m*n + 2**a, a+e
    return n


def conductor(w, m=3):
    return 2**sum(w)-m**len(w)


def affine(w):
    return F(3**len(w), 2**sum(w)), F(numerator(w), 2**sum(w))


def compose(f, g):
    return f[0]*g[0], f[0]*g[1]+f[1]


def state(i):
    z = F(2**i * 614269, 3**12)
    return z, 1-z


def edge(r, i):
    if r >= 14 and i == 0:
        return 0, 14, W+(1,)*(r-14)+V
    return EDGES.get((r,i))


def root(w):
    for k in range(1,len(w)+1):
        if len(w)%k == 0 and w[:k]*(len(w)//k) == w:
            return w[:k]
    raise ArithmeticError('no primitive root')


def rank(w):
    w = root(w)
    return sum(w)-len(w), sum(e>1 for e in w)


def rotations(w, g):
    d, n = conductor(w), numerator(w)
    initial = n
    for e in w:
        require(gcd(n,d) == g, 'complete rotation gcd')
        n, rem = divmod(3*n+d, 2**e)
        require(rem == 0 and n%2, 'exact rotation numerator')
    require(n == initial, 'rotation closure')


def check_complete(w, t, p, q, a, strict):
    d, nw, nt = conductor(w), numerator(w), numerator(t)
    require((len(w),sum(w)) == (len(t),sum(t)), 'complete counts')
    require(q*nt == a*nw+(q-a)*d, 'full closing divisor identity')
    require(d>0, 'positive test source')
    g, gt = gcd(nw,d), gcd(nt,d)
    require(gt == g*gcd(p,d//g), 'full gcd factor')
    rotations(w,g)
    rotations(t,gt)
    require((max(t)>2) == strict, 'exact strict language')
    if strict:
        require(rank(t)<rank(w), 'original primitive rank')
    for m in (2,3):
        ww, tt = w*m, t*m
        dd = conductor(ww)
        f, rem = divmod(dd,d)
        require(rem == 0 and numerator(ww) == f*nw and numerator(tt) == f*nt, 'repeated full numerators')
        require(gcd(numerator(tt),dd) == f*gt, 'complete repeated gcd')
        if strict:
            require(rank(tt)<rank(ww), 'repeated primitive rank')


def check_cores():
    b = F(121,81), F(-40,81)
    for r, x in X121.items():
        require((len(x),sum(x)) == (r+4,r+8), '121 core counts')
        require(numerator(x)-conductor(x) == 242*(3**r-2**r), '121 integer certificate')
        require(compose(affine(x),b) == compose(b,affine((1,)*r+(2,)*4)), '121 both coefficients')
    for (r,i), (j,h,x) in EDGES.items():
        require((len(x),sum(x)) == (r+h,r+2*h+i-j), 'two-state count charge')
        require(min(x)>0 and max(x)>2, 'positive nonbinary core')
        require(compose(affine(x),state(i)) == compose(state(j),affine((1,)*r+(2,)*h)), 'two-state both coefficients')
    a = F(614269,2**14), F(614269,2**14)-1
    require(compose(affine(W),state(0)) == a, 'B to A core')
    require(compose(affine(V),a) == compose(state(0),affine((1,)*14+(2,)*14)), 'A to B core')
    require(compose(a,affine((1,))) == compose(affine((1,)),a), 'free one-run')
    for z in (b,state(0),state(1)):
        require(compose(z,affine((2,))) == compose(affine((2,)),z), 'free two-run')


def check_compositions():
    for rs in product(range(1,7), repeat=3):
        w = sum(((1,)*r+(2,)*(20+j) for j,r in enumerate(rs)), ())
        t = sum((X121[r]+(2,)*(16+j) for j,r in enumerate(rs)), ())
        check_complete(w,t,121,81,121,any(r<=5 for r in rs))
    alphabet = (1,2,3,4,7,11,13,14,15,21)
    tested = accepted = 0
    for m in (1,2,3):
        for rs in product(alphabet,repeat=m):
            tested += 1
            for initial in (0,1):
                st, path = initial, []
                for r in rs:
                    e = edge(r,st)
                    if e is None:
                        break
                    path.append((r,e))
                    st = e[0]
                else:
                    if st != initial:
                        continue
                    w = t = ()
                    for idx, (r, (_,h,x)) in enumerate(path):
                        n = h+20+idx
                        w += (1,)*r+(2,)*n
                        t += x+(2,)*(n-h)
                    check_complete(w,t,614269,3**12,2**initial*614269,True)
                    accepted += 1
                    break
    require((tested,accepted) == (1110,662), 'declared complete grammar domain')


def native(start,w,m=3,c=1):
    x = start
    for e in w:
        x, rem = divmod(m*x+c,2**e)
        require(rem == 0 and x%2, 'native exact valuation')
    require(x == start, 'native closure')


def check_controls():
    for x,w in ((1,(1,)),(5,(1,2)),(17,(1,1,1,2,1,1,4))):
        native(x,w,c=-1)
        native(-x,w)
    native(13,(1,1,5),m=5)
    native(17,(1,3,3),m=5)
    native(1,(2,))
    native(1,(2,2))
    w,t = (1,)+(2,)*20, X121[1]+(2,)*16
    require(81*numerator(t,5) != 121*numerator(w,5)-40*conductor(w,5), 'unit-three identity does not transfer to five')
    x = 1-2*F(121,81)*(1-F(2,3)**7)
    failure = tuple(map(int,'1112853121114'))
    for e in failure:
        require(x != 1, 'r7 first return only at final core letter')
        z = 3*x+1
        a = abs(z.numerator)
        require(z.denominator%2 == 1 and (a&-a).bit_length()-1 == e, 'r7 forced virtual valuation')
        x = z/2**e
    require(x == 1 and len(failure) == 13 and sum(failure) == 31, 'r7 twelve-division discrepancy')


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker = Checker()
    for label, run in (
        ('six common-map cores, ten bridges and the unbounded coefficients',check_cores),
        ('complete compositions, gcds, rotations, repetitions and ranks',check_compositions),
        ('native signed and multiplier-five controls',check_controls),
    ):
        try:
            run()
        except Exception as exc:
            checker.check(label,False,repr(exc))
        else:
            checker.check(label,True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
