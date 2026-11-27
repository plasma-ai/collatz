"""Exact complete prototype ratio bank, rebuilt from its mathematical bounds."""
from fractions import Fraction as F
from math import gcd, isqrt
from arithmetic_checks import need, orbit as history

N0=59718906902231428199135911
INIT=(133734320049626216811,308396621495008988467)
CUTS=[71,104,109,112,118,140,148]

def unit(x):
    x = abs(x)
    while x % 2 == 0:
        x //= 2
    while x % 3 == 0:
        x //= 3
    return x


def triple_key(ratio):
    """All complementary orientations of one primitive triple share a key."""
    R, S = ratio.numerator, ratio.denominator
    return tuple(sorted((R, S, abs(R-S))))


def powers(p, ceiling):
    out, x = [], p
    while x <= ceiling:
        out.append(x)
        x *= p
    return out


def triples(X, cap):
    """All colored triples with M <= 2 cap^2 X, 2CS < M, X CS^16 <= 2^16 M^16."""
    ceiling = 2 * cap * cap * X
    out = []
    for first, second in ((2, 3), (3, 2)):
        P1, P2 = powers(first, ceiling), powers(second, ceiling)
        for MS in P1:
            for QS in P2:
                # principal convergents u/v of QS/MS, inline
                num, den = QS, MS
                pm2, pm1, qm2, qm1 = 0, 1, 1, 0
                while den:
                    digit, rem = divmod(num, den)
                    u, v = digit * pm1 + pm2, digit * qm1 + qm2
                    pm2, pm1, qm2, qm1 = pm1, u, qm1, v
                    num, den = den, rem
                    M = u * MS
                    if M > ceiling:
                        break
                    if u == 0 or u % 2 == 0 or u % 3 == 0 or v % 2 == 0 or v % 3 == 0:
                        continue
                    Q = v * QS
                    if not 0 < Q < M:
                        continue
                    D = M - Q
                    CS = u * v * D
                    if 2 * CS >= M or X * CS**16 > 2**16 * M**16:
                        continue
                    out.append((M, Q, D, CS, u, v, MS, QS))
    return out


def index(trs):
    """S0 -> list of (top, bottom, M, CS, face)."""
    idx = {}
    for M, Q, D, CS, u, v, MS, QS in trs:
        for top, bottom, face in ((Q, M, 'near_down'), (M, Q, 'near_up'),
                                  (D, M, 'small_out'), (M, D, 'large_out')):
            idx.setdefault(unit(bottom), []).append((top, bottom, M, CS, face))
    return idx


class Cut:
    def __init__(self, z):
        self.z, self.t, self.s = z, z['t'], z['s']
        self.X = z['x']
        self.cap = isqrt(self.X**3)
        self.P = F(3**self.s, 2**self.t)

    def local(self, q):
        y = self.P * q
        return y.numerator, y.denominator  # N, a

    def body(self, q):
        N, a = self.local(q)
        return a <= self.cap and 0 < N <= 2 * a * self.X


def outgoing(cut, q, idx, kinds, large=False):
    X, cap = cut.X, cut.cap
    N, a = cut.local(q)
    need(a <= cap and 0 < N <= 2 * a * X, 'incoming paid')
    U, V = unit(N), unit(a)
    keys = []
    if 'plant' in kinds:
        keys.append(1)
    if 'exchange' in kinds:
        keys += [k for k in idx if k > 1 and U % k == 0]
    res = []
    for k in keys:
        for top, bottom, M, CS, face in idx.get(k, ()):
            if k == 1 and unit(top) == 1:
                continue  # pure native ratio plants nothing
            numerator, denominator = top * N, bottom * a
            g = gcd(numerator, denominator)
            numer, c = numerator // g, denominator // g
            if c > cap or numer > 2 * c * X:
                continue
            if V % unit(c):
                continue  # new nonnative denominator
            # Y = max(N/a, numer/c); 2Y >= X
            if 2 * N < X * a and 2 * numer < X * c:
                continue
            Y = F(N, a) if N * c >= numer * a else F(numer, c)
            J = Y * F(CS, M)
            if 4 * J >= X or J**16 > X**15:
                continue
            if large and 2 * numer < X * c:
                continue
            res.append(dict(q=q * F(top, bottom), ratio=F(top, bottom), face=face,
                            S0=k, R0=unit(top), J=J, c=c, Omega=unit(top) * k))
    return res



_built={}

def build(times, hs):
    key=tuple((t,hs[t]['x'],hs[t]['s']) for t in times)
    if key not in _built:
        cuts={t:Cut(hs[t]) for t in times}
        ts={t:triples(cuts[t].X,cuts[t].cap) for t in times}
        _built[key]=(cuts,{t:index(ts[t]) for t in times},ts)
    return _built[key][:2]


def regenerated_counts(times,hs):
    build(times,hs)
    key=tuple((t,hs[t]['x'],hs[t]['s']) for t in times)
    return [len(_built[key][2][t]) for t in times]
