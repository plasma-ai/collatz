"""Exact common arithmetic; no private-path inputs."""
from fractions import Fraction as F
import math
from local_checks import require

def lg(n):
    shift = max(n.bit_length() - 60, 0)
    return shift + math.log2(n >> shift)

def H(q):
    return max(abs(q.numerator), q.denominator)

def outside(n):
    n = abs(n)
    require(n, 'common:22: n')
    n >>= (n & -n).bit_length() - 1
    while n % 3 == 0:
        n //= 3
    return n

def price(M, m, N, S, q0, qj):
    A, B = (M + q0, m + qj)
    if A <= 0 or B <= 0:
        return None
    L = math.lcm(A.denominator, B.denominator)
    U = int(L * A)
    V = int(L * B)
    aa = 3 ** S * U
    rr = (V << N) - aa
    if rr == 0:
        return None
    g = math.gcd(aa, rr)
    Q = rr // g
    W = (M + 1) * H(q0) * H(qj) * outside(Q)
    return (W, Q, g)

def cfs(q):
    n, d = (q.numerator, q.denominator)
    p0, p1, r0, r1 = (0, 1, 1, 0)
    while d:
        a, n1 = divmod(n, d)
        p, r = (a * p1 + p0, a * r1 + r0)
        yield F(p, r)
        p0, p1, r0, r1 = (p1, p, r1, r)
        n, d = (d, n1)

def exponent(K):
    target = (1 << K) - 7
    D = 0
    for j in range(3, K + 1):
        if pow(3, D, 1 << j + 1) != target % (1 << j + 1):
            D += 1 << j - 2
    D += 1 << K - 1
    require(pow(3, D, 1 << K + 1) == target % (1 << K + 1), 'common:23: pow(3, D, 1 << K + 1) == target % (1 << K + 1)')
    return D

def build(M, edges):
    ms, ns, ss, us = ([M], [0], [0], [F(M)])
    for D, K, C in edges:
        m, rem = divmod(3 ** D * ms[-1] + C, 1 << K)
        require(not rem and m > 0 and (math.gcd(6, m * C) == 1), 'common:31: not rem and m > 0 and (math.gcd(6, m * C) == 1)')
        ms.append(m)
        ns.append(ns[-1] + K)
        ss.append(ss[-1] + D)
        us.append(F(m << ns[-1], 3 ** ss[-1]))
    return (ms, ns, ss, us)

def convergents(num, den):
    n, d = (num, den)
    pm, p, rm, r = (0, 1, 1, 0)
    em, err = (-num, den)
    while d:
        a, rem = divmod(n, d)
        pn, rn, en = (a * p + pm, a * r + rm, a * err + em)
        if rem:
            yield (pn, rn, en, d // rem)
        pm, p, rm, r, em, err = (p, pn, r, rn, err, en)
        n, d = (d, rem)

def check_candidate(M, hist, edges, e, j, g, s, z, w, b, r, Q, an):
    ms, ns, ss, us = hist
    me, m, N, S = (ms[e], ms[j], ns[j], ss[j])
    L, T = (N - ns[e], S - ss[e])
    h = me // g
    if b < 1 or math.gcd(r, 6 * g) != 1 or math.gcd(b, 3 * h) != 1 or (s and b % 2 == 0):
        return None
    d = (1 << s) * 3 ** z * r
    u = g * 3 ** w * b - m * d
    require(math.gcd(u, d) == 1 and Q and (math.gcd(Q, 6) == 1), 'common:61: math.gcd(u, d) == 1 and Q and (math.gcd(Q, 6) == 1)')
    q, q0 = (F(u, d), us[e] - M)
    P0 = (M + 1) * H(q0)
    gamma = max(F(1), abs(q))
    W = P0 * H(q) * abs(Q)
    omega = F(W, 1 << N)
    delta = F(m) * (1 - us[e] / us[j])
    error = q + delta
    require(error == F(g * 3 ** w * Q, (1 << L) * 3 ** z * r), 'common:69: error == F(g * 3 ** w * Q, (1 << L) * 3 ** z * r)')
    require(abs(error) <= (m + 1) * omega, 'common:70: abs(error) <= (m + 1) * omega')
    D, _, C = edges[e]
    factor = F(C * m, 3 ** D) * (us[e] / us[j]) / (1 + (m + 1) * omega)
    require(me * gamma >= factor, 'common:73: me * gamma >= factor')
    lam = F(1 << L - s, r * abs(Q))
    require(F(an) <= lam < an + 2, 'common:75: F(an) <= lam < an + 2')
    require(F(W) == F(P0 * 3 ** z * (1 << L)) * gamma / lam, 'common:76: F(W) == F(P0 * 3 ** z * (1 << L)) * gamma / lam')
    require(lam >= factor * 3 ** z / omega, 'common:77: lam >= factor * 3 ** z / omega')
    return dict(e=e, s=s, z=z, w=w, g=str(g), b=str(b), r=str(r), Q=str(Q), a_next=an, W=str(W), source_cost=str(P0), endpoint_shift=str(q), J_over_N=lg(W) / N, cheap=W ** 100 < 1 << 99 * N)

def realizer(word):
    """Least x0>=1 whose T-parity word starts with `word` (list of 0/1)."""
    r, v, o = (0, 0, 0)
    for j, a in enumerate(word):
        if v & 1 != a:
            r += 1 << j
            v += 3 ** o
        if a:
            v = (3 * v + 1) // 2
            o += 1
        else:
            v //= 2
    if r == 0:
        r = 1 << len(word)
    return r
