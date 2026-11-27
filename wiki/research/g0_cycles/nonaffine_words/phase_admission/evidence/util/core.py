"""Exact carries, full pair coordinates and source-phase quotients.

All mathematical checks raise explicitly and survive python -O.
"""

from fractions import Fraction
from math import gcd, log2


def need(condition, message):
    if not condition:
        raise ValueError(str(message))


def carry(word):
    c, p = (0, 1)
    for e in word:
        c = 3 * c + p
        p <<= e
    return c


def pword(u, v, w):
    return (2,) * (u + 1) + (5,) + (1,) * v + (4,) + (1,) * (w + 3) + (2, 1)


def qword(u, v, w):
    return (2,) * u + (3,) + (1,) * (v + 2) + (2, 5) + (1,) * w + (3, 1, 1)


Z, ZZ = (2, 1, 3, 1, 1, 3), (1, 1, 2, 5, 1, 1)


def cm(word, m=3):
    c, p = (0, 1)
    for e in word:
        c = m * c + p
        p <<= e
    return c


def val(n, p):
    if not n:
        return None
    n = abs(n)
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


class Ring:
    def __init__(self, K, A, m=3):
        self.K, self.A, self.m = (K, A, m)
        self.D = 2**A - m**K

    def key(self, k, a):
        q, r = divmod(k, self.K)
        return (r, a - q * self.A)

    def add(self, out, k, a, c):
        key = self.key(k, a)
        out[key] = out.get(key, 0) + c
        if not out[key]:
            del out[key]

    def diff(self, F, X):
        out = dict(F)
        out = {key: -c for key, c in out.items()}
        for (k, a), c in F.items():
            self.add(out, k + X[0], a + X[1], c)
        return out

    def unit(self, k, a):
        D = abs(self.D)
        return pow(2, a, D) * pow(self.m, -k, D) % D

    def residue(self, F):
        D = abs(self.D)
        if not F:
            return 0
        amin = min((a for k, a in F))
        kmax = max((k for k, a in F))
        powers = {k: self.m ** (kmax - k) for k, a in F}
        numerator = sum((c * powers[k] << a - amin for (k, a), c in F.items()))
        return numerator * self.unit(kmax, amin) % D

    def cleared(self, F, start=None, exact=True):
        """Clear the exact integer; the geometric bound is only for positive D."""
        if not F:
            return dict(zero=True, bits=0, value=0, gap=self.K)
        clocks = sorted({k for k, a in F})
        gaps = [
            (
                (clocks[(i + 1) % len(clocks)] - clocks[i]) % self.K,
                clocks[(i + 1) % len(clocks)],
            )
            for i in range(len(clocks))
        ]
        gap, best_start = max(gaps) if len(clocks) > 1 else (self.K, clocks[0])
        if start is None:
            start = best_start
        reps = []
        for (k, a), c in F.items():
            shift = (start - k + self.K - 1) // self.K
            reps.append((k + shift * self.K, a + shift * self.A, c))
        amin = min((a for k, a, c in reps))
        kmax = max((k for k, a, c in reps))
        kmin = min((k for k, a, c in reps))
        hs = [self.K * a - self.A * k for k, a, c in reps]
        tau = Fraction(max(hs) - min(hs), self.K)
        l1 = sum((abs(c) for k, a, c in reps))
        rational_height = Fraction(self.A * (kmax - kmin), self.K) + tau
        ceil_height = (
            rational_height.numerator + rational_height.denominator - 1
        ) // rational_height.denominator
        rows = sorted(reps, key=lambda z: (z[1], z[0]))
        low = [(k, a, c) for k, a, c in reps if a == amin]
        klow = max((k for k, a, c in low))
        low_sum = sum((c * self.m ** (klow - k) for k, a, c in low))
        next_gap = min((a - amin for k, a, c in reps if a > amin), default=None)
        out = dict(
            gap=gap,
            start=start,
            L=kmax - kmin,
            tau=str(tau),
            log_l1=log2(l1),
            bound=self.A / self.K * (kmax - kmin) + float(tau) + log2(l1),
            amin=amin,
            kmax=kmax,
            low=low,
            low_v2=val(low_sum, 2),
            next_a_gap=next_gap,
            terms=len(F),
            bound_exp=ceil_height + l1.bit_length(),
        )
        if self.D < 0:
            out['bound'] = None
            out['bound_exp'] = None
        if exact:
            powers = {k: self.m ** (kmax - k) for k, a, c in reps}
            V = sum((c * powers[k] << a - amin for k, a, c in reps))
            out.update(
                value=V,
                bits=abs(V).bit_length(),
                zero=V == 0,
                v2=val(V, 2),
                v3=val(V, 3),
                below=0 < abs(V) < abs(self.D),
            )
            out['congruence'] = V % abs(self.D) == self.unit(
                -kmax, -amin
            ) * self.residue(F) % abs(self.D)
        return out


def source(params):
    us = [pword(*x) for x in params]
    vs = [qword(*x) for x in params]
    U = (1, 1, 3) + tuple((e for b in us for e in b)) + (2, 1, 3)
    V = (5, 1, 1) + tuple((e for b in vs for e in b)) + (1, 1, 2)
    t, R = (len(U), sum(U))
    ring = Ring(t, R)
    F = {}
    k = a = 0
    for ub, vb in zip(us + [Z], vs + [ZZ]):
        ring.add(F, k + len(ub) - t, a, carry(ub) + 4 * carry(vb))
        k += len(ub)
        a += sum(ub)
    need(k == t and a == R, 'k == t and a == R')
    return (ring, F, U, V)


def christoffel(s, p, base=7):
    n = s + p
    return [(0, 0, base + ((i + 1) * p // n - i * p // n)) for i in range(n)]


def theta(s, p, base=7):
    n = s + p
    ell = pow(p, -1, n)
    b = (1 + s * ell) // n
    return (
        b * (base + 8) + (ell - b) * (base + 9),
        b * (base + 17) + (ell - b) * (base + 18),
    )


def raw(word, m=3):
    K, A = (len(word), sum(word))
    ring = Ring(K, A, m)
    F = {}
    a = 0
    for i, e in enumerate(word):
        ring.add(F, i + 1 - K, a, 1)
        a += e
    return (ring, F)


def summary(row):
    return {k: v for k, v in row.items() if k not in {'value', 'low'}}


def cycle(seed, m, d):
    xs = []
    es = []
    x = seed
    while x not in xs:
        xs.append(x)
        y = m * x + d
        e = val(y, 2)
        need(e > 0, 'e > 0')
        es.append(e)
        x = y >> e
    need(x == seed, 'x == seed')
    return (es, xs)


def polyword(words, weights=None):
    if weights is None:
        weights = [1] * len(words)
    K, A = (len(words[0]), sum(words[0]))
    cc = [Fraction(0) for _ in range(K)]
    for w, weight in zip(words, weights):
        need(len(w) == K and sum(w) == A, 'len(w) == K and sum(w) == A')
        P = 0
        for i, e in enumerate(w):
            q, r = divmod(A * i, K)
            h = P - q
            cc[r] += weight * Fraction(2) ** h
            P += e
    return (K, A, cc)


def run_expansion(r, words, weights):
    """Exact geometric carries for 1/2-runs; no nonunit division."""
    from itertools import groupby

    F = {}
    for word, weight in zip(words, weights):
        k = a = 0
        for e, group in groupby(word):
            n = len(list(group))
            k += n
            if e == 2:
                r.add(F, k - r.K, a + 2 * n, weight)
                r.add(F, k - n - r.K, a, -weight)
            elif e == 1:
                r.add(F, k - n - r.K, a, weight)
                r.add(F, k - r.K, a + n, -weight)
            else:
                r.add(F, k - r.K, a, weight * carry([e] * n))
            a += e * n
        need(k == r.K and a == r.A, 'k == r.K and a == r.A')
    return F


def four_terms(params):
    """Four monomials for each paired loop, and the exact wrapper.

    c(u,v,w)=-5*3^k+5*2^(a-1)
      +7*2^(2u+v+9)*3^(w+5)+2^(2u+5)*3^(v+w+8).
    """
    r, F, U, V = source(params)
    N = {}
    k = a = 0
    for u, v, w in params:
        kb, ab = (u + v + w + 8, 2 * u + v + w + 17)
        c = carry(pword(u, v, w)) + 4 * carry(qword(u, v, w))
        expanded = (
            -5 * 3**kb
            + 5 * 2 ** (ab - 1)
            + 7 * 2 ** (2 * u + v + 9) * 3 ** (w + 5)
            + 2 ** (2 * u + 5) * 3 ** (v + w + 8)
        )
        need(c == expanded, 'c == expanded')
        r.add(N, k - r.K, a, -5)
        r.add(N, k + kb - r.K, a + ab - 1, 5)
        r.add(N, k + u + v + 3 - r.K, a + 2 * u + v + 9, 7)
        r.add(N, k + u - r.K, a + 2 * u + 5, 1)
        k += kb
        a += ab
    r.add(N, 0, a, carry(Z) + 4 * carry(ZZ))
    return (r, N, U, V)


def primitive(word):
    n = len(word)
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j and word[i] != word[j]:
            j = pi[j - 1]
        if word[i] == word[j]:
            j += 1
        pi[i] = j
    period = n - pi[-1]
    return period == n or n % period != 0


def native(word, m=3):
    K, A = (len(word), sum(word))
    D = 2**A - m**K
    C = cm(word, m)
    g = gcd(abs(D), C)
    d = D // g
    x = C // g
    xs = []
    for a in word:
        xs.append(x)
        y = m * x + d
        need(y > 0 and val(y, 2) == a, 'y > 0 and val(y, 2) == a')
        x = y >> a
        need(x > 0 and x % 2 == 1, 'x > 0 and x % 2 == 1')
    need(x == xs[0], 'x == xs[0]')
    return (D, d, xs)


def raw_prefix(word, m=3):
    r = Ring(len(word), sum(word), m)
    F = {}
    P = [0]
    for i, a in enumerate(word):
        r.add(F, i, P[-1], 1)
        P.append(P[-1] + a)
    return (r, F, P)


def quotient(word, X, m=3, start=None, source_data=None):
    r, F, P = raw_prefix(word, m)
    D, d, xs = source_data if source_data is not None else native(word, m)
    need(r.D == D, 'r.D == D')
    ell, s = r.key(*X)
    N = r.diff(F, (ell, s))
    out = r.cleared(N, start=start)
    if not N:
        return dict(formal_zero=True, word_primitive=primitive(word), ell=ell, s=s)
    c = out['start']
    l = r.K - ell
    PP = P + [r.A + z for z in P[1:]]
    tail = r.A - (PP[c + l] - P[c])
    b = s - tail
    alpha = out['amin'] - P[c] - min(0, b)
    beta = r.K - 1 - (out['kmax'] - c)
    need(alpha >= 0 and beta >= 0, 'alpha >= 0 and beta >= 0')
    V = (xs[(c + l) % r.K] << max(b, 0)) - (xs[c] << max(-b, 0))
    units = (1 << alpha) * m**beta
    q, rem = divmod(V, units)
    need(rem == 0, 'rem == 0')
    predicted = D // d * q
    need(out['value'] == predicted, "out['value'] == predicted")
    if primitive(word) and (ell or s):
        need(predicted != 0, 'predicted != 0')
    out.update(
        formal_zero=False,
        K=r.K,
        A=r.A,
        ell=ell,
        s=s,
        b=b,
        clearing_2=alpha,
        clearing_m=beta,
        phase_difference_bits=abs(V).bit_length(),
        phase_quotient_bits=abs(q).bit_length(),
        D_bits=abs(D).bit_length(),
        d_bits=abs(d).bit_length(),
        word_primitive=primitive(word),
        quotient_identity=True,
    )
    return out


def shuffled_word(K, A, block, seed):
    """Shuffle each exact-count block with an explicit 64-bit generator."""
    state = seed
    mask = (1 << 64) - 1

    def draw():
        nonlocal state
        state = state + 11400714819323198485 & mask
        z = state
        z = (z ^ z >> 30) * 13787848793156543929 & mask
        z = (z ^ z >> 27) * 10723151780598845931 & mask
        return z ^ z >> 31

    w = []
    for a in range(0, K, block):
        b = min(K, a + block)
        part = [A * (i + 1) // K - A * i // K for i in range(a, b)]
        for i in range(len(part) - 1, 0, -1):
            j = draw() % (i + 1)
            part[i], part[j] = (part[j], part[i])
        w.extend(part)
    need(
        len(w) == K and sum(w) == A and (min(w) > 0),
        'len(w) == K and sum(w) == A and (min(w) > 0)',
    )
    return w


def all_bounds(word):
    """Exhaust all raw-carry binomials using cancellation groups, O(K^2).

    The exact upper gain uses floor(log2 B); if it is <= A-bit_length(D),
    every actual A2 upper bound is > D. Inverse translations have the same
    (L,tau,B), so lengths <= floor(K/2) suffice.
    """
    import numpy as np
    import time

    K, A = (len(word), sum(word))
    need(4 * K * A < 2**63, 'exact signed-64-bit geometry range')
    need(primitive(word) and A / K < 2, 'primitive(word) and A / K < 2')
    D = 2**A - 3**K
    need(D > 0, 'D > 0')
    P = np.concatenate(([0], np.cumsum(np.array(word, dtype=np.int64))))
    PP = np.concatenate((P, A + P[1:]))
    h = K * P[:-1] - A * np.arange(K, dtype=np.int64)
    stats = dict(
        K=K,
        A=A,
        D_bits=D.bit_length(),
        clock_lengths=K // 2,
        distinct_translations=0,
        max_gap=0,
        max_gain_numerator=None,
    )
    best = None
    start_time = time.monotonic()

    def two_min(a):
        j = int(np.argmin(a))
        b = a.copy()
        b[j] = np.iinfo(np.int64).max
        return (j, int(a[j]), int(b.min()))

    def two_max(a):
        j = int(np.argmax(a))
        b = a.copy()
        b[j] = np.iinfo(np.int64).min
        return (j, int(a[j]), int(b.max()))

    for ell in range(1, K // 2 + 1):
        S = PP[ell : ell + K] - P[:-1]
        smin, smax = (int(S.min()), int(S.max()))
        codes = S - smin
        n = smax - smin + 1
        counts = np.bincount(codes, minlength=n)
        breaks = np.flatnonzero(S != np.roll(S, 1))
        need(len(breaks) > 0, 'len(breaks) > 0')
        lengths = np.diff(np.concatenate((breaks, [breaks[0] + K])))
        run = np.zeros(n, dtype=np.int64)
        np.maximum.at(run, codes[breaks], lengths)
        orig = np.roll(h, -ell)
        mini = np.full(n, np.iinfo(np.int64).max, dtype=np.int64)
        maxi = np.full(n, np.iinfo(np.int64).min, dtype=np.int64)
        mino = mini.copy()
        maxo = maxi.copy()
        np.minimum.at(mini, codes, h)
        np.maximum.at(maxi, codes, h)
        np.minimum.at(mino, codes, orig)
        np.maximum.at(maxo, codes, orig)
        mi = two_min(mini)
        ma = two_max(maxi)
        oi = two_min(mino)
        oa = two_max(maxo)
        for group in np.flatnonzero(counts):
            group = int(group)
            s = smin + group
            low_i = mi[2] if group == mi[0] else mi[1]
            high_i = ma[2] if group == ma[0] else ma[1]
            low_o = oi[2] if group == oi[0] else oi[1]
            high_o = oa[2] if group == oa[0] else oa[1]
            shift = K * s - A * ell
            tau_num = max(high_o, high_i + shift) - min(low_o, low_i + shift)
            gap = int(run[group]) + 1
            B = 2 * (K - int(counts[group]))
            need(B > 0, 'B > 0')
            floor_log = B.bit_length() - 1
            gain = A * gap - tau_num - K * floor_log
            stats['distinct_translations'] += 1
            stats['max_gap'] = max(stats['max_gap'], gap)
            if best is None or gain > best['gain_numerator']:
                best = dict(
                    ell=ell,
                    s=s,
                    gap=gap,
                    tau_numerator=tau_num,
                    B=B,
                    gain_numerator=gain,
                    gain_upper=str(Fraction(gain, K)),
                )
        if ell % 2000 == 0:
            print(
                'lengths',
                ell,
                'of',
                K // 2,
                'seconds',
                round(time.monotonic() - start_time, 1),
                'best gain upper',
                best['gain_upper'],
                flush=True,
            )
    stats['max_gain_numerator'] = best['gain_numerator']
    stats['all_bounds_fail'] = best['gain_numerator'] <= K * (A - D.bit_length())
    stats['threshold'] = A - D.bit_length()
    stats['best'] = best
    stats['seconds'] = round(time.monotonic() - start_time, 3)
    return stats


def core6(n):
    n = abs(n)
    if not n:
        return 0
    n //= n & -n
    while n % 3 == 0:
        n //= 3
    return n


def core_pairs(word, stop_on_success=False):
    D, d, xs = native(word)
    best = None
    for i in range(len(xs)):
        for j in range(i):
            core = core6(xs[i] - xs[j])
            if best is None or core < best[0]:
                best = (core, i, j)
            if stop_on_success and core < d:
                return (D, d, xs, best)
    return (D, d, xs, best)


def phase_context(word, xs, i, j):
    K = len(word)
    f = p = R = 0
    while word[(i + f) % K] == word[(j + f) % K]:
        R += word[(i + f) % K]
        f += 1
        need(f < K, 'f < K')
    while word[(i - 1 - p) % K] == word[(j - 1 - p) % K]:
        p += 1
        need(p < K, 'p < K')
    delta = xs[i] - xs[j]
    need(
        val(delta, 2) == R + 1 and val(delta, 3) == p,
        'val(delta, 2) == R + 1 and val(delta, 3) == p',
    )
    return dict(future_letters=f, future_exponents=R, past_letters=p, v2=R + 1, v3=p)
