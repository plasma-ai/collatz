"""Exact finite checks of the fixed-window rigidity identities."""
from core import need
from fractions import Fraction as Fr
from math import gcd, log2, log
import json, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
random.seed(2112)


def rho(word):
    m = len(word); s = 0; p = 0
    for j, e in enumerate(word):
        s += 3 ** (m - 1 - j) << p
        p += e
    return s


def comp(m, E):
    """random positive composition of E into m parts"""
    cuts = sorted(random.sample(range(1, E), m - 1))
    pts = [0] + cuts + [E]
    return [pts[i + 1] - pts[i] for i in range(m)]


def literal(alpha, revs, H, sgn0=1):
    t = len(alpha); e = list(alpha); f = list(alpha); s = sgn0
    for i in range(t):
        if i in revs:
            e[i] = alpha[i] + s * H; f[i] = alpha[i] - s * H; s = -s
    return e + f


def heights(w, t, a):
    return [sum(w[(i + j) % (2 * t)] for j in range(t)) - a for i in range(2 * t)]


def rand_source(tmin=10, tmax=26, Hs=(2, 3, 4, 5)):
    while True:
        t = random.randint(tmin, tmax); H = random.choice(Hs)
        a = int(t * log2(3)) + random.randint(1, 3)
        if a - t < 2 * H + 2:
            continue
        r = random.choice([1, 3, 5])
        try:
            alpha = comp(t, a)
        except ValueError:
            continue
        hi = [i for i in range(t) if alpha[i] > H]
        if len(hi) < r:
            # force r high letters by moving mass
            continue
        revs = set(random.sample(hi, r))
        for sg in (1, -1):
            w = literal(alpha, revs, H, sg)
            if min(w) < 1:
                continue
            h = heights(w, t, a)
            if all(abs(x) == H for x in h):
                return t, a, H, alpha, revs, w, h


def part1(trials=400):
    ok = 0; bad = []
    for _ in range(trials):
        t, a, H, alpha, revs, w, h = rand_source()
        B = 1 << H; D = 2 ** a - 3 ** t; M = 2 ** a + 3 ** t
        G = gcd(D, B + 1) * gcd(M, B - 1)
        rv = sorted(revs)
        # a run of normal letters: positions strictly between consecutive reversals
        k = random.randrange(len(rv))
        lo = rv[k] + 1; hi_ = rv[(k + 1) % len(rv)] if len(rv) > 1 else rv[k] + t
        normal = [p % t for p in range(lo, hi_ if hi_ > lo else hi_ + t)]
        normal = [p for p in normal if p not in revs]
        if len(normal) < 2:
            continue
        # contiguous window inside the normal stretch, not wrapping
        segs = []
        cur = [normal[0]]
        for p in normal[1:]:
            if p == cur[-1] + 1:
                cur.append(p)
            else:
                segs.append(cur); cur = [p]
        segs.append(cur)
        seg = max(segs, key=len)
        if len(seg) < 2:
            continue
        m = random.randint(2, len(seg)); j0 = random.randint(0, len(seg) - m)
        j = seg[j0]
        I = alpha[j:j + m]; EI = sum(I)
        if EI == m:
            continue
        new = comp(m, EI)
        if new == I:
            continue
        alpha2 = alpha[:j] + new + alpha[j + m:]
        w2 = literal(alpha2, revs, H, 1)
        if heights(w2, t, a)[0] != h[0]:
            w2 = literal(alpha2, revs, H, -1)
        need(all(abs(x) == H for x in heights(w2, t, a)), 'constant-height replacement')
        need(w2[:j] == w[:j] and w2[t:t + j] == w[t:t + j], 'unaltered heads')
        dR = rho(new) - rho(I)
        Ej = sum(w[:j])
        pred = dR * (1 << Ej) * 3 ** (t - j - m) * (3 ** t + 2 ** (a + h[j]))
        g = gcd(D * M, 3 ** t + 2 ** (a + h[j]))
        width_ok = 3 * abs(dR) < 2 * 3 ** EI
        if rho(w2) - rho(w) == pred and g == G and width_ok:
            ok += 1
        else:
            bad.append((t, a, H, j, m, I, new, g, G))
    return ok, bad


def signed_J(word, flags):
    J = 0; p = 0
    for j, e in enumerate(word):
        eps = -1 if j in flags else 1
        J = eps * (3 * J - (1 << p)); p += e
    return J


def small_primes(n, bound=10 ** 6):
    out = []; d = 5
    while d < bound and n > 1:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 2
    return out


def part2(trials=6000):
    ok = 0; sq_ok = 0; sq_tests = 0; bad = []
    for _ in range(trials):
        n = random.randint(4, 9); H = random.choice([1, 2, 3])
        b = int(n * log2(3)) + random.randint(1, 3)
        gamma = comp(n, b)
        hi = [i for i in range(n) if gamma[i] > H]
        if len(hi) < 2:
            continue
        word = gamma * 2; X = 1 << b; Y = 3 ** n; M = X * X + Y * Y
        # flags: odd set over both copies at high letters
        pos = hi + [i + n for i in hi]
        while True:
            fl = set(p for p in pos if random.random() < 0.5)
            if len(fl) % 2 == 1:
                break
        # interval of gamma containing >= 1 high letter; change flags inside it
        i0 = random.choice(hi); m = random.randint(1, min(4, n - i0))
        inside = [p for p in hi if i0 <= p < i0 + m]
        def flip(copy):
            off = copy * n; S = set(fl)
            cand = [p + off for p in inside]
            # flip an even number to keep the interval's sign parity
            if len(cand) >= 2 and random.random() < 0.7:
                c2 = random.sample(cand, 2)
            else:
                c2 = []
            for c in c2:
                S ^= {c}
            return S, c2
        fl1, c1 = flip(0)
        fl2 = set(fl1)
        off = n
        cand = [p + off for p in inside]
        c2 = random.sample(cand, 2) if len(cand) >= 2 else []
        for c in c2:
            fl2 ^= {c}
        if not c1 and not c2:
            continue
        K0 = signed_J(word, fl); K2 = signed_J(word, fl2)
        # interval contributions
        Ih = sum(word[:i0]); seg = word[i0:i0 + m]
        def Jseg(flags, off):
            return signed_J(seg, {p - off - i0 for p in flags if off + i0 <= p < off + i0 + m})
        def tail_sign(flags, start):
            s = 1
            for p in flags:
                if p >= start:
                    s = -s
            return s
        dJ1 = Jseg(fl2, 0) - Jseg(fl, 0)
        dJ2 = Jseg(fl2, n) - Jseg(fl, n)
        e1 = tail_sign(fl, i0 + m); e2 = tail_sign(fl, n + i0 + m)
        nt2 = 2 * n - (n + i0 + m)
        pred = (1 << Ih) * 3 ** nt2 * (e1 * Y * dJ1 + e2 * X * dJ2)
        if K2 - K0 == pred:
            ok += 1
        else:
            bad.append((gamma, sorted(fl), c1, c2))
            continue
        lin = e1 * Y * dJ1 + e2 * X * dJ2
        for p in small_primes(M, 3 * 10 ** 3):
            if lin % p == 0:
                sq_tests += 1
                sq_ok += (dJ1 * dJ1 + dJ2 * dJ2) % p == 0
    return ok, bad, sq_tests, sq_ok



def run():
    random.seed(2112)
    count, bad = part1()
    need(count == 305 and not bad, 'all mirrored-window identities, gcds and widths')
    signed, bad, tests, passed = part2()
    need(signed == 872 and not bad and tests == passed == 117,
         'all two-copy identities and tested norm divisibilities')
    return dict(mirrored=count, signed=signed, norm=passed)
