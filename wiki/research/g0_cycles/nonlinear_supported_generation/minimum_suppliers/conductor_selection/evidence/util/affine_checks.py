"""Exact author tests for the variable-run supplier and repaired clocks."""

from storage import output_path
from fractions import Fraction as F
from itertools import combinations
from math import prod


def affine(w):
    s, b = (F(1), F(0))
    for e in w:
        s, b = (3 * s / 2**e, (3 * b + 1) / 2**e)
    return (s, b)


def compose(f, g):
    return (f[0] * g[0], f[0] * g[1] + f[1])


def inverse(f):
    return (1 / f[0], -f[1] / f[0])


def fixed(w):
    s, b = affine(w)
    return b / (1 - s)


def carry(w):
    return int(affine(w)[1] * 2 ** sum(w))


def decode(c, n, A):
    c = F(c)
    if c.denominator != 1 or c <= 0:
        return None
    c = int(c)
    out = []
    while n > 1:
        r = c - 3 ** (n - 1)
        if r <= 0:
            return None
        b = (r & -r).bit_length() - 1
        if b < 1:
            return None
        out.append(b)
        c, n, A = (r >> b, n - 1, A - b)
        if A < n:
            return None
    return tuple(out + [A]) if c == 1 and A >= 1 else None


def comps(A, n):
    for cuts in combinations(range(1, A), n - 1):
        p = (0,) + cuts + (A,)
        yield tuple((p[i + 1] - p[i] for i in range(n)))


def cover(lam, a, t, k=1):
    u = (2,) * a + (1,) * t
    q = lam * fixed(u) + 1 - lam
    return decode(q * (2 ** (k * sum(u)) - 3 ** (k * len(u))), k * len(u), k * sum(u))


def relative_states(lam, a, v):
    h = compose((lam, 1 - lam), inverse(affine((2,) * a)))
    rows = [h]
    for b in v[:-1]:
        h = compose(affine((b,)), h)
        rows.append(h)
    return rows


def cycle(w):
    x = fixed(w)
    states = []
    for b in w:
        states.append(x)
        x = (3 * x + 1) / 2**b
    if not x == states[0]:
        raise RuntimeError('Failed obligation: x == states[0]')
    return states


def six(q):
    d = q.denominator
    for p in (2, 3):
        while d % p == 0:
            d //= p
    return d == 1


def main():
    if not 100**5 < 256 * 33**5:
        raise RuntimeError('Failed obligation: 100 ** 5 < 256 * 33 ** 5')
    for start in range(1, 32, 2):
        x = start
        seen = set()
        while x != 1 and x not in seen:
            seen.add(x)
            x = 3 * x + 1
            while x % 2 == 0:
                x //= 2
        if not x == 1:
            raise RuntimeError('Failed obligation: x == 1')
    print('exact vacuity bound and odd starts through 31: PASS')
    lam = F(121, 256)
    H = (lam, 1 - lam)
    base = {t: cover(lam, 4, t) for t in range(1, 7)}
    print('base words', base, flush=True)
    for a in range(4, 41):
        for t in range(1, 7):
            u = (2,) * a + (1,) * t
            v = (2,) * (a - 4) + base[t]
            if not cover(lam, a, t) == v:
                raise RuntimeError('Failed obligation: cover(lam, a, t) == v')
            if not compose(affine(v), H) == compose(H, affine(u)):
                raise RuntimeError(
                    'Failed obligation: compose(affine(v), H) == compose(H, affine(u))'
                )
    print('extension: 222 exact affine identities; commutation proves all a>=4')
    print(
        'interior minima at a=5:',
        {t: min(relative_states(lam, 5, cover(lam, 5, t))) for t in range(1, 7)},
    )
    u = (2,) * 5 + (1,) * 4 + (2,) * 7 + (1,) * 4
    v = cover(lam, 5, 4) + cover(lam, 7, 4)
    xs, ys = (cycle(u), cycle(v))
    if not (min(xs) > 0 and min(ys) > min(xs)):
        raise RuntimeError('Failed obligation: min(xs) > 0 and min(ys) > min(xs)')
    if not H[0] * xs[0] + H[1] == ys[0]:
        raise RuntimeError('Failed obligation: H[0] * xs[0] + H[1] == ys[0]')
    print(
        'residual no-dip rational/native control:',
        'source',
        u,
        'target',
        v,
        'source_min',
        min(xs),
        'target_min',
        min(ys),
        'offset',
        fixed(u).denominator,
        flush=True,
    )
    U = (2,) * 5 + (1,) * 4
    D = 2 ** sum(U) - 3 ** len(U)
    candidates = set()
    for v in comps(sum(U), len(U)):
        l = F(carry(v) - D, carry(U) - D)
        if l > 0 and six(l):
            candidates.add(l)
    for ts in [(4, 5, 6), (1, 2, 3, 4, 5, 6)]:
        kept = [l for l in candidates if all((cover(l, 5, t) for t in ts))]
        good = [
            l
            for l in kept
            if all(
                (
                    any(
                        (
                            s <= 1 and 33 * s + b < 33
                            for s, b in relative_states(l, 5, cover(l, 5, t))
                        )
                    )
                    for t in ts
                )
            )
        ]
        print(
            'residual intersection',
            ts,
            'anchor_candidates',
            len(candidates),
            'kept',
            sorted(kept),
            'uniform_dips_m>=33',
            sorted(good),
            flush=True,
        )
    bad = None
    for a, t, b, s in (
        (a, t, b, s)
        for a in range(1, 7)
        for t in range(1, 7)
        for b in range(1, 7)
        for s in range(1, 7)
    ):
        u = (2,) * a + (1,) * t + (2,) * b + (1,) * s
        if 2 ** sum(u) <= 3 ** len(u):
            continue
        xs = cycle(u)
        idx = xs.index(min(xs))
        if (
            idx == a
            and 2 ** (2 * a + t) >= 3 ** (a + t)
            and (2 ** (2 * b + s) < 3 ** (b + s))
        ):
            bad = (a, t, b, s, min(xs), fixed(u).denominator)
            break
    print('minimum in contracting block control', bad, flush=True)
    w = (2,) * 6 + (1,) * 3 + (2,) * 4 + (1,) * 4
    xs = cycle(w)
    if not (xs.index(min(xs)) == 6 and min(xs) == F(380919347, 5077565) > 33):
        raise RuntimeError(
            'Failed obligation: xs.index(min(xs)) == 6 and min(xs) == F(380919347, 5077565) > 33'
        )
    if not (2**15 > 3**9 and 2**12 < 3**8):
        raise RuntimeError('Failed obligation: 2 ** 15 > 3 ** 9 and 2 ** 12 < 3 ** 8')
    print('above-33 minimum in contracting block:', w, min(xs))
    u = (2, 2, 2, 1)
    v = u * 2
    if not fixed(u) == fixed(v):
        raise RuntimeError('Failed obligation: fixed(u) == fixed(v)')
    if not affine(u) != affine(v):
        raise RuntimeError('Failed obligation: affine(u) != affine(v)')
    print('unequal-clock false bridge control: U=2221,V=U^2,H=identity')


if __name__ == '__main__':
    main()
