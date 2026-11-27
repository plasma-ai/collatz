"""Actual path graphs, exact clocked rewrites and disjoint original-source matches.

Every check raises explicitly under python -O. Finite caps preserve unresolved
prefixes; only recorded cycles absorb charge. No infinite success is assumed.
"""

from __future__ import annotations

from collections import Counter
from itertools import pairwise

from .packet import T, path, valuation as val


def clean(v):
    return Counter({r: w for r, w in v.items() if w})


def push(v, rw):
    out, J = (Counter(), 0)
    for r, w in v.items():
        s, h, d, kind = rw.advancing(r)
        if not (d > 0 or kind == 'unresolved_cap'):
            raise ValueError("d > 0 or kind == 'unresolved_cap'")
        J = max(J, h)
        if s:
            out[s] += w
    return (clean(out), J)


def exitlabel(n, H, q, c):
    seen = set()
    while n < H and n not in seen:
        seen.add(n)
        n = T(n, q, c)
        if len(seen) > 500000:
            raise RuntimeError('unresolved verification path')
    return n if n >= H else 0


class Rewrite:
    def __init__(self, q, c):
        self.q, self.c = (q, c)
        self.seeds = {}
        for n in range(1, 33):
            seen, a, v = (set(), [], n)
            while v not in seen and len(a) < 2000 and (v < 2**80):
                seen.add(v)
                a.append(v)
                v = T(v, q, c)
            if v in seen:
                self.seeds[n] = max(a)

    def step(self, n):
        q, c = (self.q, self.c)
        if n in self.seeds:
            return (0, self.seeds[n], 0, 'bounded_seed')
        if n % 2 == 0:
            return (n // 2, n, 1, 'halving')
        e = val(q * n + c)
        u = q * n + c >> e
        if u < n:
            return (u, max(n, (q * n + c) // 2), e, 'odd_descent')
        if q == 3 and n + c > 0 and (val(n + c) >= 2):
            k = val(n + c)
            Y = 3**k * (n + c >> k) - c
            if Y % 4 == 0:
                p = (3 * n - c) // 4
                if not 0 < p < n:
                    raise ValueError('0 < p < n')
                a, b = (path(n, k + 2, q, c), path(p, k, q, c))
                if not (a[-1] == b[-1] and max(a + b) == Y):
                    raise ValueError('a[-1] == b[-1] and max(a + b) == Y')
                return (p, Y, 2, 'switch')
        for e in range(1, q.bit_length()):
            if 2**e >= q:
                break
            if (2**e * n - c) % q == 0:
                p = (2**e * n - c) // q
                if 0 < p < n and p % 2:
                    a = path(p, e, q, c)
                    if not a[-1] == n:
                        raise ValueError('a[-1] == n')
                    return (p, max(a), -e, 'inverse_odd')
        if q == 3:
            for modulus, residue, mul, offset, den, ns, ps in [
                (9, 4, 8, 5, 9, 0, 3),
                (81, 10, 64, 73, 81, 0, 6),
                (1458, 273, 512, 537, 729, 1, 10),
            ]:
                if (n - residue * c) % modulus == 0:
                    p = (mul * n - offset * c) // den
                    if 0 < p < n:
                        a, b = (path(n, ns, q, c), path(p, ps, q, c))
                        if not a[-1] == b[-1]:
                            raise ValueError('a[-1] == b[-1]')
                        return (p, max(a + b), ns - ps, 'template')
        return (n, n, 0, 'root')

    def normalize(self, n):
        z, J, delta, count = (n, n, 0, 0)
        while True:
            p, h, d, _rule = self.step(z)
            J = max(J, h)
            delta += d
            count += 1
            if p == 0 or p == z:
                return (p, J, delta, count)
            if not p < z:
                raise ValueError('p < z')
            z = p

    def lifted(self, n):
        """Follow one whole odd run, then normalize, keeping exact clock."""
        u, a = (n, [n])
        while u % 2:
            u = T(u, self.q, self.c)
            a.append(u)
            if u > 2**160:
                return (n, n, 0, 'unresolved_cap')
        while u % 2 == 0:
            u = T(u, self.q, self.c)
            a.append(u)
        r, h, d, _ = self.normalize(u)
        return (r, max(h, max(a)), d + len(a) - 1, 'transport')

    def trace(self, n, rounds=16):
        seen, rows, clock = ({}, [], 0)
        r, J, _, _ = self.normalize(n)
        while r and len(rows) < rounds:
            if r in seen:
                i, oldclock = seen[r]
                return {
                    'n': n,
                    'rows': rows,
                    'J': J,
                    'repeat': r,
                    'repeat_clock': clock - oldclock,
                    'repeat_from': i,
                }
            seen[r] = (len(rows), clock)
            s, h, d, kind = self.lifted(r)
            rows.append([r, s, h, d, kind])
            clock += d
            J = max(J, h)
            r = s
        return {'n': n, 'rows': rows, 'J': J, 'final': r}

    def advancing(self, n):
        """Lift once; allow a decreasing rewrite only at positive net clock.

        The seed case is genuinely completed. A refused move keeps its source;
        it is not evidence of unboundedness or a new cycle.
        """
        u, a = (n, [n])
        while u % 2:
            u = T(u, self.q, self.c)
            a.append(u)
            if u > 2**160:
                return (n, n, 0, 'unresolved_cap')
        while u % 2 == 0:
            u = T(u, self.q, self.c)
            a.append(u)
        J, clock = (max(a), len(a) - 1)
        while True:
            p, h, d, _rule = self.step(u)
            if p == 0:
                return (0, max(J, h), clock, 'absorbed')
            if p == u or clock + d <= 0:
                if not clock > 0:
                    raise ValueError('clock > 0')
                return (u, J, clock, 'transport')
            if not p < u:
                raise ValueError('p < u')
            J = max(J, h)
            clock += d
            u = p


class FutureForest:
    def __init__(self):
        self.parent = {}
        self.pot = {}
        self.size = {}
        self.mass = {}
        self.front = {}
        self.bounded = {}
        self.J = 0
        self.events = Counter()
        self.cycles = []
        self.credit = Counter()

    def add(self, n, charge=0):
        if n not in self.parent:
            self.parent[n] = n
            self.pot[n] = 0
            self.size[n] = 1
            self.mass[n] = 0
            self.front[n] = n
            self.bounded[n] = False
        r, _ = self.find(n)
        self.mass[r] += charge

    def find(self, n):
        p = self.parent[n]
        if p == n:
            return (n, 0)
        r, d = self.find(p)
        self.pot[n] += d
        self.parent[n] = r
        return (r, self.pot[n])

    def positive(self, r):
        return 0 if self.bounded[r] else max(0, self.mass[r])

    def absorb(self, n, h, kind):
        self.J = max(self.J, h)
        r, _ = self.find(n)
        self.credit[kind] += self.positive(r)
        self.bounded[r] = True
        self.events[kind] += 1

    def join(self, u, v, d, h):
        self.add(u)
        self.add(v)
        self.J = max(self.J, h)
        ru, pu = self.find(u)
        rv, pv = self.find(v)
        if ru == rv:
            if not self.bounded[ru] and pv - pu != d:
                self.cycles.append([u, v, d, pv - pu, h])
                self.absorb(u, h, 'clock_cycle')
            else:
                self.events['redundant'] += 1
            return
        before = self.positive(ru) + self.positive(rv)
        old_bounded = self.bounded[ru] or self.bounded[rv]
        candidates = [self.front[ru], self.front[rv]]
        offset = d + pu - pv
        if self.size[ru] < self.size[rv]:
            ru, rv = (rv, ru)
            offset = -offset
        self.parent[rv] = ru
        self.pot[rv] = offset
        self.size[ru] += self.size[rv]
        self.mass[ru] += self.mass[rv]
        self.bounded[ru] = old_bounded
        self.front[ru] = max(candidates, key=lambda z: (self.find(z)[1], -z))
        self.credit['joined_bounded' if old_bounded else 'opposite_match'] += (
            before - self.positive(ru)
        )
        self.events['joins'] += 1

    def components(self):
        return [r for r, p in self.parent.items() if r == p]

    def vector(self):
        v = Counter()
        for r in self.components():
            if not self.bounded[r] and self.mass[r]:
                v[self.front[r]] += self.mass[r]
        return clean(v)

    def stats(self):
        v = self.vector()
        return {
            'positive': sum(max(0, w) for w in v.values()),
            'negative': sum(max(0, -w) for w in v.values()),
            'components': len(v),
            'nodes': len(self.parent),
            'J': self.J,
            'credit': dict(self.credit),
            'events': dict(self.events),
        }


def step_paths(rw, n):
    p, h, d, kind = rw.step(n)
    q, c = (rw.q, rw.c)
    if kind == 'root':
        return (p, h, d, kind, [])
    if kind == 'bounded_seed':
        a, seen, v = ([], set(), n)
        while v not in seen:
            seen.add(v)
            a.append(v)
            v = T(v, q, c)
        a.append(v)
        if not max(a) == h:
            raise ValueError('max(a) == h')
        return (p, h, d, kind, [a])
    if kind == 'halving':
        rows = [[n, p]]
    elif kind == 'odd_descent':
        rows = [path(n, d, q, c)]
    elif kind == 'switch':
        k = val(n + c)
        rows = [path(n, k + 2, q, c), path(p, k, q, c)]
    elif kind == 'inverse_odd':
        rows = [path(p, -d, q, c)]
    elif kind == 'template':
        ns, ps = {-3: (0, 3), -6: (0, 6), -9: (1, 10)}[d]
        rows = [path(n, ns, q, c), path(p, ps, q, c)]
    else:
        raise AssertionError(kind)
    if not max(max(a) for a in rows) == h:
        raise ValueError('max((max(a) for a in rows)) == h')
    if len(rows) == 2:
        if not rows[0][-1] == rows[1][-1]:
            raise ValueError('rows[0][-1] == rows[1][-1]')
    return (p, h, d, kind, rows)


class PathForest(FutureForest):
    def __init__(self, rw, cap_bits=160):
        super().__init__()
        self.rw = rw
        self.cap_bits = cap_bits
        self.edges = {}
        self.raw_steps = 0
        self.normalizer_steps = 0

    def add_path(self, a):
        self.J = max(self.J, max(a))
        for n in a:
            self.add(n)
        for u, v in pairwise(a):
            if not v == T(u, self.rw.q, self.rw.c):
                raise ValueError('v == T(u, self.rw.q, self.rw.c)')
            if u in self.edges:
                if not self.edges[u] == v:
                    raise ValueError('self.edges[u] == v')
                continue
            self.edges[u] = v
            self.join(u, v, 1, max(u, v))

    def normalize_paths(self, n):
        while True:
            p, _h, _d, _kind, rows = step_paths(self.rw, n)
            self.normalizer_steps += 1
            for a in rows:
                self.add_path(a)
            if p == 0 or p == n:
                return p
            if not p < n:
                raise ValueError('p < n')
            n = p

    def advance(self, n):
        if n in self.rw.seeds:
            self.normalize_paths(n)
            return
        a, u = ([n], n)
        while u % 2:
            u = T(u, self.rw.q, self.rw.c)
            a.append(u)
            if self.cap_bits is not None and u > 2**self.cap_bits:
                self.add_path(a)
                self.raw_steps += len(a) - 1
                self.events['unresolved_cap'] += 1
                return
        while u % 2 == 0:
            u //= 2
            a.append(u)
        self.add_path(a)
        self.raw_steps += len(a) - 1
        self.normalize_paths(u)

    def audit_sinks(self):
        sinks = Counter()
        for n in self.parent:
            r, _ = self.find(n)
            if not self.bounded[r] and n not in self.edges:
                sinks[r] += 1
                if not self.front[r] == n:
                    raise ValueError('self.front[r] == n')
        for r in self.components():
            if not self.bounded[r]:
                if not sinks[r] == 1:
                    raise ValueError((r, sinks[r]))


def matches(x, c):
    a, b = (x // 2, (3 * x + 1) // 2)
    out = []
    spent = set()
    for n in range(a + 1, x + 1):
        if n % 2 == 0 or n + c <= 0:
            continue
        k = val(n + c)
        Y = 3**k * (n + c >> k) - c
        if k < 2 or Y % 4 != 2:
            continue
        u, v = (Y // 2, T(n, 3, c))
        if not (x < v <= b and x < u <= b):
            continue
        if k not in (2, 3):
            raise ValueError('k in (2, 3)')
        if not len({n, u, v}) == 3:
            raise ValueError('len({n, u, v}) == 3')
        if spent.intersection((n, u, v)):
            raise ValueError('not spent.intersection((n, u, v))')
        spent.update((n, u, v))
        z = n
        path = [z]
        for _ in range(k + 1):
            z = T(z, 3, c)
            path.append(z)
        if not (z == u and max(path) == Y and (v in path)):
            raise ValueError('z == u and max(path) == Y and (v in path)')
        if not 2 * b >= Y:
            raise ValueError('Y <= 2 * b')
        out.append(
            {
                'n': n,
                'negative_odd_image': v,
                'negative_endpoint': u,
                'k': k,
                'path': path,
            }
        )
    return out
