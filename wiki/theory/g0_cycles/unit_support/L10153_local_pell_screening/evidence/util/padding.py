"""Exact linked defects, event identities and small seed controls."""

from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import gcd
from pathlib import Path
import json

OUT = Path(__file__).resolve().parent.parent / 'output'


def check(c, msg):
    if not c:
        raise ArithmeticError(msg)


def numer(m, word):
    c = e = 0
    for a in word:
        c = m * c + 2**e
        e += a
    return c, 2**e - m ** len(word)


def phases(m, q, w):
    c, d = numer(m, w)
    x = Q(q * c, d)
    xs = []
    for a in w:
        xs.append(x)
        x = (m * x + q) / 2**a
    check(x == xs[0], 'closure')
    return xs


def orbit(m, q, n, lim=10000, height=10**80):
    seen = {}
    path = []
    for _ in range(lim):
        if n in seen:
            c = path[seen[n] :]
            j = c.index(min(c))
            c = c[j:] + c[:j]
            w = []
            for x in c:
                y = m * x + q
                a = 0
                while y % 2 == 0:
                    y //= 2
                    a += 1
                w.append(a)
            return {'start': path[0] if path else n, 'cycle': c, 'word': w}
        seen[n] = len(path)
        path.append(n)
        y = m * n + q
        if y <= 0:
            return None
        while y % 2 == 0:
            y //= 2
        n = y
        if n > height:
            return None
    return None


def words_multiset(ms):
    cnt = Counter(ms)
    w = []
    n = len(ms)

    def rec():
        if len(w) == n:
            yield tuple(w)
            return
        for a in sorted(cnt):
            if cnt[a]:
                cnt[a] -= 1
                w.append(a)
                yield from rec()
                w.pop()
                cnt[a] += 1

    yield from rec()


def seeded(m, q, w, s, bmax):
    out = []
    for b in range(1, bmax + 1):
        hits = []
        num = 0
        for wp in words_multiset(tuple(w) + (s,) * b):
            c, d = numer(m, wp)
            if q * d <= 0:
                continue
            num += 1
            if q * c % d == 0:
                cyc = phases(m, q, wp)
                check(
                    all(x.denominator == 1 and x > 0 and x.numerator % 2 for x in cyc),
                    'ordinary',
                )
                hits.append({'word': wp, 'states': [int(x) for x in cyc]})
        out.append({'b': b, 'tested': num, 'hits': hits})
    return out


def run():
    out = {}
    # Two-cut hand example on the required primitive offset47 source.
    w = (1, 1, 1, 4)
    q = 47
    ns = phases(3, q, w)
    b = (1, 0, 1, 0)
    wp = tuple(a for ai, bi in zip(w, b) for a in (ai,) + (2,) * bi)
    cp, dp = numer(3, wp)
    padded = phases(3, q, wp)
    terms = []
    for i, bi in enumerate(b):
        la = sum(1 + b[j] for j in range(i + 1, len(w)))
        fb = sum(w[j] + 2 * b[j] for j in range(i + 1)) - 2 * bi
        terms.append((ns[(i + 1) % len(w)] - q) * (4**bi - 3**bi) * 3**la * 2**fb)
    check(dp * (padded[0] - ns[0]) == -sum(terms), 'two-cut identity')
    out['two_cut'] = {
        'source_word': w,
        'source': list(map(str, ns)),
        'b': b,
        'padded_word': wp,
        'padded': list(map(str, padded)),
        'D': dp,
        'terms': list(map(str, terms)),
        'delta': str(padded[0] - ns[0]),
    }
    # Direct polynomial telescoping, for every word in a complete finite box.
    checks = 0
    for m, s, q in [(3, 2, 1), (3, 1, -1), (5, 3, 3), (7, 3, 1), (3, 2, 47)]:
        h = Q(q, 2**s - m)
        for k in range(1, 7):
            for w0 in product(range(1, 5), repeat=k):
                c, d = numer(m, w0)
                e = 0
                z = 0
                for i, a in enumerate(w0):
                    z += (2**s - 2**a) * m ** (k - 1 - i) * 2**e
                    e += a
                check(z == (2**s - m) * c - d, 'event polynomial')
                check(Q(q * c, d) - h == h * Q(z, d), 'event point')
                checks += 1
    out['event_checks'] = checks
    # Certify the known maximal/minimal mirrors at exact thresholds.
    # 3-minus: mean <=3/2 implies min <6 because (3-1/6)^2>8.
    check(Q(17, 6) ** 2 > 8, 'minus minimum bound')
    out['minus_minimum_bound'] = {
        'threshold': '3/2',
        'odd_minima': {n: orbit(3, -1, n) for n in (1, 3, 5)},
    }
    # 5-plus3: mean >=5/2 implies min <5 because (5+3/5)^2<32.
    check(Q(28, 5) ** 2 < 32, 'five minimum bound')
    out['five_maximum_bound'] = {
        'threshold': '5/2',
        'odd_minima': {n: orbit(5, 3, n) for n in (1, 3)},
    }
    # Explicit seed controls, with primitiveness recorded separately by their gcd.
    prim5 = {}
    for n in (39, 43, 51, 53, 61):
        r = orbit(5, 3, n)
        check(r is not None, 'known seed control')
        prim5[n] = {
            'cycle': r,
            'gcd': gcd(*r['cycle'], 3),
            'seeded': seeded(5, 3, r['word'], 3, 4),
        }
    out['five_seeded_controls'] = prim5
    (OUT / 'padding.json').write_text(json.dumps(out, indent=2) + '\n')
    return out
