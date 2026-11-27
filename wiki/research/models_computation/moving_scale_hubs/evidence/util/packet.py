"""Exact integer source rewrites and complete first-exit vectors.

No search result is treated as an unbounded orbit. A root left by the
rank-decreasing rewrite retains its full future. All checks raise explicitly,
including under python -O. No optimization package is needed.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction


def require(condition, message):
    if not condition:
        raise ValueError(message)


def T(n, q=3, c=1):
    return n // 2 if n % 2 == 0 else (q * n + c) // 2


def path(n, steps, q=3, c=1):
    out = [n]
    for _ in range(steps):
        out.append(T(out[-1], q, c))
    return out


def valuation(n):
    return (n & -n).bit_length() - 1


def switch(n, c):
    k = valuation(n + c)
    m = (n + c) >> k
    p = (3 * n - c) // 4
    Y = 3**k * m - c
    if k < 2 or 4 * p != 3 * n - c or not 0 < p < n:
        raise ValueError('invalid switch input')
    if Y % 4 == 0:
        a, b = path(n, k + 2, c=c), path(p, k, c=c)
        if a[-1] != Y // 4 or b[-1] != a[-1] or max(a + b) != Y:
            raise ValueError('two-halving switch failed')
        return {
            'case': 'joined',
            'n': n,
            'p': p,
            'k': k,
            'm': m,
            'Y': Y,
            'n_path': a,
            'p_path': b,
        }
    w = (3 ** (k - 1) * m - c) // 4
    a, b = path(n, k + 1, c=c), path(p, k, c=c)
    if a[-1] != 6 * w + c or b[-1] != w or w <= 0:
        raise ValueError('one-halving pair reduction failed')
    if (w + c) % 3:
        raise ValueError('wrong restricted affine-pair residue')
    return {
        'case': 'pair',
        'n': n,
        'p': p,
        'k': k,
        'm': m,
        'Y': Y,
        'w': w,
        'n_path': a,
        'p_path': b,
    }


def seed(n, q, c):
    p, seen = [], set()
    while n not in seen and n < 2**20 and len(p) < 50000:
        seen.add(n)
        p.append(n)
        n = T(n, q, c)
    if n not in seen:
        return {'resolved': False, 'exit_or_stop': n, 'steps': len(p)}
    return {'resolved': True, 'path': p, 'repeat': n, 'peak': max(p)}


def compress(B, q, c, expanded=False):
    seeds = {n: seed(n, q, c) for n in range(1, 33)}
    roots, heights, rules = {}, {}, Counter()

    def choose(n):
        if n in seeds and seeds[n]['resolved']:
            return 0, seeds[n]['peak'], 'bounded_seed'
        if n % 2 == 0:
            return n // 2, n, 'halving'
        z = q * n + c
        e = valuation(z)
        z //= 2**e
        if z < n:
            return z, max(n, (q * n + c) // 2), 'odd_descent'
        if q == 3 and n + c > 0 and valuation(n + c) >= 2:
            k = valuation(n + c)
            m = (n + c) >> k
            Y = 3**k * m - c
            if Y % 4 == 0:
                return (3 * n - c) // 4, Y, 'variable_switch'
        # Direct smaller odd predecessors are exact integer comparisons.
        a = 1
        while 2**a < q:
            if (2**a * n - c) % q == 0:
                p = (2**a * n - c) // q
                if 0 < p < n and p % 2:
                    return p, max(n, 2 ** (a - 1) * n), 'odd_predecessor'
            a += 1
        if expanded and q == 3:
            if (n + 5 * c) % 9 == 0:
                p = (8 * n - 5 * c) // 9
                a = path(p, 3, c=c)
                if a[-1] != n or not 0 < p < n:
                    raise ValueError('8/9 predecessor template')
                return p, max(a), 'inverse_8_9'
            if (n - 10 * c) % 81 == 0:
                p = (64 * n - 73 * c) // 81
                a = path(p, 6, c=c)
                if a[-1] != n or not 0 < p < n:
                    raise ValueError('64/81 predecessor template')
                return p, max(a), 'inverse_64_81'
            if (n - 273 * c) % 1458 == 0:
                p = (512 * n - 537 * c) // 729
                a, b = path(n, 1, c=c), path(p, 10, c=c)
                if a[-1] != b[-1] or not 0 < p < n:
                    raise ValueError('512/729 coalescence template')
                return p, max(a + b), 'coalescence_512_729'
        return n, n, 'unresolved_root'

    for n in range(1, B + 1):
        p, h, rule = choose(n)
        rules[rule] += 1
        if p == 0 or p == n:
            roots[n], heights[n] = p, h
        else:
            if p >= n:
                raise ValueError('rank did not decrease')
            roots[n], heights[n] = roots[p], max(h, heights[p])
    return roots, heights, rules, seeds


def packet_rows(q, c, expanded):
    xs = [
        27,
        31,
        39,
        47,
        63,
        86,
        127,
        255,
        288,
        511,
        1023,
        2047,
        4095,
        8191,
        16383,
        32767,
        65535,
    ]
    B = (q * max(xs) + 1) // 2
    roots, heights, rules, seeds = compress(B, q, c, expanded)
    out = []
    for x in xs:
        a, b = x // 2, (q * x + 1) // 2
        v = Counter()
        for n in range(1, b + 1):
            if roots[n]:
                v[roots[n]] += q - 1 if a < n <= x else -1
        v = {r: value for r, value in v.items() if value}
        out.append(
            {
                'x': x,
                'positive_units': sum(max(vv, 0) for vv in v.values()),
                'negative_units': sum(max(-vv, 0) for vv in v.values()),
                'height_certificate': max(heights[n] for n in range(1, b + 1)),
                'root_count': len(v),
                'vector': v if x <= 511 else None,
            }
        )
    # Retain the first unresolved positive packet, including all signs.
    first = None
    for x in range(2, 1000):
        v = Counter()
        for n in range(1, (q * x + 1) // 2 + 1):
            if roots[n]:
                v[roots[n]] += q - 1 if x // 2 < n <= x else -1
        if any(a > 0 for a in v.values()):
            first = {'x': x, 'vector': {r: a for r, a in v.items() if a}}
            break
    return {
        'q': q,
        'c': c,
        'expanded': expanded,
        'rows': out,
        'rule_counts': dict(rules),
        'bounded_seeds': seeds,
        'first_positive_packet': first,
        'first_unresolved_roots': [n for n in roots if roots[n] == n][:40],
    }


def symbolic_barrier():
    counts, bad = Counter(), []
    for t in range(1, 15):
        for word in range(2**t):
            a, B, D = 0, 0, 1
            for i in range(t):
                if (word >> i) & 1:
                    a += 1
                    B = 3 * B + D
                D *= 2
            for j in range(min(a, t)):
                alpha = Fraction(2**t * 3**j, 2**j * 3**a)
                if alpha >= 1:
                    continue
                beta = Fraction(2**t * (3**j - 2**j) - 2**j * B, 2**j * 3**a)
                counts['slope_contracting_words'] += 1
                if beta >= 0:
                    raise ValueError('wrong sign of contraction intercept')
                if beta.denominator == 1:
                    bad.append([t, word, j, str(alpha), str(beta)])
    if bad:
        raise ValueError(('pure-prefix barrier counterexample', bad[:5]))
    return dict(counts)


def vectors(B, H, q, c):
    """Compute all source profiles by disjoint prefix increments."""
    memo = {}

    def label(n):
        path, seen = [], set()
        z = n
        while z < H and z not in memo and z not in seen:
            path.append(z)
            seen.add(z)
            z = T(z, q, c)
        end = z if z >= H else memo.get(z)
        for v in path:
            memo[v] = end
        return end

    labels = [None] + [label(n) for n in range(1, (q * B + 1) // 2 + 1)]
    rows, v, old_b = {}, defaultdict(int), 0

    def add(n, k):
        z = labels[n]
        if z is not None:
            v[z] += k
            if not v[z]:
                del v[z]

    for x in range(1, B + 1):
        add(x, q)
        if x % 2 == 0:
            add(x // 2, -q)
        b = (q * x + 1) // 2
        for n in range(old_b + 1, b + 1):
            add(n, -1)
        old_b = b
        if x >= 2:
            rows[x] = dict(v)
    for x, got in rows.items():
        direct = defaultdict(int)
        for n in range(1, (q * x + 1) // 2 + 1):
            z = labels[n]
            if z is not None:
                direct[z] += q - 1 if x // 2 < n <= x else -1
        direct = {z: a for z, a in direct.items() if a}
        if got != direct:
            raise ValueError(('prefix versus source partition', x, H, q, c))
    return rows, labels


def S(n, q, c):
    z = q * n + c
    while z % 2 == 0:
        z //= 2
    return z


def exit_label(n, H, q, c):
    seen = set()
    while n < H and n not in seen:
        seen.add(n)
        n = T(n, q, c)
    return n if n >= H else None


def charge(x, H, q, c):
    a, b = x // 2, (q * x + 1) // 2
    pool = defaultdict(int)
    for n in range(1, b + 1):
        z = exit_label(n, H, q, c)
        if z is not None:
            pool[z] += q - 1 if a < n <= x else -1
    return {z: v for z, v in pool.items() if v}


def profile(x, q):
    b = (q * x + 1) // 2
    return {u: q * (u <= x) - (b // u).bit_length() for u in range(1, b + 1, 2)}


def push(v, q, c):
    out = defaultdict(int)
    for n, k in v.items():
        out[S(n, q, c)] += k
    return {n: k for n, k in out.items() if k}


def masses(v):
    return [
        sum(k for k in v.values() if k > 0),
        -sum(k for k in v.values() if k < 0),
        sum(v.values()),
    ]


def boundary_transport(q, c, x, sinks):
    raw = profile(x, q)
    killed = {n: k for n, k in raw.items() if n not in sinks}
    out = []
    for t in range(65):
        if t in (0, 1, 2, 4, 8, 16, 32, 64):
            out.append(
                {'t': t, 'conservative': masses(raw), 'absorbing': masses(killed)}
            )
        if sum(raw.values()) != sum(profile(x, q).values()):
            raise ValueError('conservative transport changed total charge')
        raw = push(raw, q, c)
        killed = {n: k for n, k in push(killed, q, c).items() if n not in sinks}
    return out
