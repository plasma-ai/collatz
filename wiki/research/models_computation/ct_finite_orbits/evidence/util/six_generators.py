"""Finite checks adapted from the working note on six class transpositions.

Use small T,d,J to exercise the five actual guarded translations and the
integer lift. This checks the graph construction separately from the
number-theoretic choice of parameters for an arbitrary source machine.
"""

from dataclasses import dataclass
from itertools import product
from math import gcd, prod


def check(condition, *context):
    if not condition:
        raise ArithmeticError(context)


@dataclass
class Row:
    name: str
    exact: dict
    lower: dict
    delta: tuple

    def allows(self, v):
        return all(v[i] == a for i, a in self.exact.items()) and all(
            v[i] >= a for i, a in self.lower.items()
        )

    def apply(self, v):
        return tuple(a + b for a, b in zip(v, self.delta))

    def predecessor(self, v):
        u = tuple(a - b for a, b in zip(v, self.delta))
        return u if min(u) >= 0 and self.allows(u) else None


X, Y, Z, V, Q, K, P, E = range(8)


class Graph:
    def __init__(self, T, d, J):
        self.T, self.d, self.J = T, d, J
        self.power = T**J
        self.r = (self.power - 1) // (T - 1)

        def row(name, exact, lower, dx, dy, dz, dv, dq):
            dk = dv + dx
            dp = dx + dz - dv
            de = self.r * (dx + dy + dz) - self.power * (dv + d * dq)
            delta = (dx, dy, dz, dv, dq, dk, dp, de)
            for i, change in enumerate(delta):
                if change < 0:
                    lower[i] = max(lower.get(i, 0), -change)
            return Row(name, exact, lower, delta)

        self.rows = (
            row('A', {Z: 0}, {}, -1, 1, 0, 0, 0),
            row('B', {X: 0}, {}, 0, -1, 1, 0, 0),
            row('C', {Y: 0, Q: 0}, {}, T, 0, -1, 1, 0),
            row('H', {}, {K: d + 1}, 0, 0, 0, -d, 1),
            row('G', {X: 0, Z: 0, V: 0, K: 0, P: d - 1}, {Y: 1}, 0, 1, 0, 0, -1),
        )

    def invariants(self, v):
        x, y, z, a, q, k, p, e = v
        return (
            k - a - x,
            p + a - x - z - self.d + 1,
            e - self.r * (x + y + z) + self.power * (a + self.d * q),
        )

    def project(self, v):
        x, y, z, a, q = v[:5]
        # Collapse the premature B path only on the isolated V=0 sheet.
        if x == a == 0 and q > 0:
            y, z = y + z, 0
        return x, y, z, a + self.d * q

    def fiber(self, label, slack):
        # Enumerate all representations, including every point of a
        # premature B path. Fix the three invariants at (0, 0, slack).
        x, y, z, w = label
        e = self.r * (x + y + z) - self.power * w + slack
        check(e >= 0, 'negative reserve', label)
        states = set()
        if x == 0 and w > 0 and w % self.d == 0 and z == 0:
            for i in range(y + 1):
                states.add((0, y - i, i, 0, w // self.d, 0, self.d - 1 + i, e))
        else:
            for a in range(w % self.d, min(w, self.d - 1 + x + z) + 1, self.d):
                if x == a == 0 and w > 0:
                    continue
                states.add(
                    (x, y, z, a, (w - a) // self.d, a + x, self.d - 1 - a + x + z, e)
                )
        check(states, 'empty fiber', label)
        return states

    def expected(self, label, e):
        # A second description of the quotient, independent of the row guards.
        x, y, z, w = label
        if x and not z:
            return x - 1, y + 1, 0, w
        if not x and y:
            if not z and w and w % self.d == 0:
                return 0, y + 1, 0, w - self.d
            return 0, y - 1, z + 1, w
        if not y and z and e and w <= self.d - 1 + x + z:
            return x + self.T, 0, z - 1, w + 1
        return None

    def neighbors(self, v):
        for row in self.rows:
            if row.allows(v):
                yield row.name, row.apply(v)
            u = row.predecessor(v)
            if u is not None:
                yield '-' + row.name, u


def quotient_test():
    # Check every fiber in a box, including every edge incident at its
    # boundary. No bounds are imposed on neighbor labels.
    count = 0
    for d in (2, 3, 5):
        graph = Graph(3, d, 2)
        for x, y, z, w, e in product(range(4), range(4), range(4), range(16), (0, 1)):
            label = x, y, z, w
            slack = e - graph.r * (x + y + z) + graph.power * w
            fiber = graph.fiber(label, slack)
            outgoing = set()
            seen = set()
            queue = [next(iter(fiber))]
            while queue:
                v = queue.pop()
                if v in seen:
                    continue
                seen.add(v)
                check(graph.invariants(v) == (0, 0, slack), 'fiber invariant', v)
                check(graph.project(v) == label, 'projection', v)
                for name, u in graph.neighbors(v):
                    check(
                        min(u) >= 0 and graph.invariants(u) == (0, 0, slack),
                        'edge',
                        v,
                        name,
                    )
                    target = graph.project(u)
                    if target == label:
                        check(
                            name.lstrip('-') in ('B', 'H'), 'unexpected contraction', v
                        )
                        queue.append(u)
                    elif name.startswith('-'):
                        check(
                            graph.expected(target, u[E]) == label,
                            'incoming edge',
                            v,
                            name,
                        )
                    else:
                        outgoing.add(target)
            check(seen == fiber, 'disconnected or incomplete fiber', label)
            expected = graph.expected(label, e)
            check(
                outgoing == (set() if expected is None else {expected}),
                'quotient',
                label,
                e,
            )
            count += 1
    print(
        f'Checked all incident edges, connectivity and determinism for {count} fibers.'
    )


def macro_test():
    # Compare a path of literal microsteps against the direct formula for
    # the first successful geometric sum. Use H in both directions.
    counts = {'return': 0, 'halt': 0, 'reverse H': 0}
    for T, d, J, n in product((2, 3), range(2, 9), (1, 2, 3), range(1, 9)):
        graph = Graph(T, d, J)
        A, B, C, H, G = graph.rows
        answer = None
        r = 0
        for j in range(1, J + 1):
            r += T ** (j - 1)
            if r * n % d == 0:
                answer = T**j * n + r * n // d
                break
        v = (0, 0, n, 0, 0, 0, d - 1 + n, graph.r * n)
        visited = set()
        while v not in visited:
            visited.add(v)
            check(graph.invariants(v) == (0, 0, 0) and min(v) >= 0, 'macro invariant')
            if G.allows(v):
                v = G.apply(v)
            elif not v[X] and v[Y]:
                check(B.allows(v), 'B unavailable', v)
                v = B.apply(v)
                if v[Y] == v[V] == v[Q] == 0:
                    check(v[Z] == answer, 'wrong return', T, d, J, n, v[Z], answer)
                    counts['return'] += 1
                    break
            elif not v[X] and not v[Y] and v[Q] > 0:
                v = H.predecessor(v)
                check(v is not None, 'reverse H unavailable', T, d, J, n)
                counts['reverse H'] += 1
            elif C.allows(v):
                v = C.apply(v)
            elif v[X] and not v[Z] and H.allows(v):
                v = H.apply(v)
            elif A.allows(v):
                v = A.apply(v)
            else:
                check(answer is None and not v[E], 'early halt', T, d, J, n, v)
                check(
                    graph.expected(graph.project(v), v[E]) is None, 'unexplored move', v
                )
                counts['halt'] += 1
                break
        else:
            raise ArithmeticError('cycle before the first return')
    check(all(counts.values()), 'incomplete exercise', counts)
    print('Geometric searches', counts)


def malformed_test():
    # Exhaust entire weak components, including edges entering the initial
    # sampling box from outside. No depth truncation is used.
    graph = Graph(2, 3, 2)
    seen = set()
    components = 0
    for start in product(
        range(2), range(2), range(2), range(4), range(2), range(3), range(4), (0, 3)
    ):
        inv = graph.invariants(start)
        if inv[:2] == (0, 0) or start in seen:
            continue
        components += 1
        mass = sum(start[:3]) - (graph.T - 1) * (start[V] + graph.d * start[Q])
        bound = graph.r * mass + inv[2]
        queue = [start]
        while queue:
            v = queue.pop()
            if v in seen:
                continue
            seen.add(v)
            w = v[V] + graph.d * v[Q]
            check(
                graph.invariants(v) == inv and v[E] + w == bound, 'malformed bound', v
            )
            for name, u in graph.neighbors(v):
                check(
                    name not in ('G', '-G') and min(u) >= 0, 'bad-sector edge', v, name
                )
                if u not in seen:
                    queue.append(u)
    print(
        f'Exhausted {components} malformed components containing {len(seen)} vertices.'
    )


def crt(rules):
    """Combine pairs (residue, modulus) for coprime moduli."""
    x, m = 0, 1
    for a, n in rules:
        x += m * ((a - x) * pow(m, -1, n) % n)
        m *= n
    return x, m


def make_bases(primes):
    # Small composite bases with disjoint prime supports and cross residues 1.
    bases = []
    for p in primes:
        b, m = crt([(int(q != p), q) for q in primes])
        while gcd(b, prod(bases)) > 1:
            b += m
        bases.append(b)
    return tuple(bases)


def compile_row(row, primes, bases):
    rules = []
    for i, (p, b) in enumerate(zip(primes, bases)):
        if i in row.exact:
            a = b ** row.exact[i]
            check(row.exact[i] >= row.lower.get(i, 0), 'contradictory test')
            rules.append((a, p * a))
        elif i in row.lower:
            rules.append((0, b ** row.lower[i]))
    r, m = crt(rules)
    top = prod(b**a for b, a in zip(bases, row.delta) if a > 0)
    bottom = prod(b ** (-a) for b, a in zip(bases, row.delta) if a < 0)
    check(r % bottom == m % bottom == 0, 'denominators')
    return 2 * r, 2 * m, 2 * (r // bottom) * top + 1, 2 * (m // bottom) * top


def act(ct, x):
    r, m, s, n = ct
    i, rem = divmod(x - r, m)
    if rem == 0:
        return s + i * n
    i, rem = divmod(x - s, n)
    return r + i * m if rem == 0 else x


def integer_test():
    graph = Graph(2, 3, 2)
    primes = (2, 3, 5, 7, 11, 13, 17, 19)
    bases = make_bases(primes)
    for i, (p, b) in enumerate(zip(primes, bases)):
        check(b % p == 0 and gcd(b, prod(bases[:i])) == 1, 'base', i)
        check(all(b % q == 1 for q in primes if q != p), 'cross residue', i)
    cts = [compile_row(row, primes, bases) for row in graph.rows]
    bridge = (0, 2, 1, 2)
    check(len(set(cts + [bridge])) == 6, 'distinct generators')
    for ct in cts + [bridge]:
        r, m, s, n = ct
        check(0 <= r < m and 0 <= s < n and (r - s) % gcd(m, n), 'classes')
        check({act(ct, 0), act(ct, 1)} == {0, 1}, 'zero pair')
    labels = (1, 1 - prod(primes), -1, primes[1])
    for u in labels:
        check(all(u % b for b in bases), 'residual label', u)
    hits = [0] * len(cts)
    count = 0
    for v in product(
        range(3), range(3), range(3), range(5), range(2), range(6), range(5), (0, 1)
    ):
        count += 1
        payload = prod(b**a for b, a in zip(bases, v))
        for i, (row, ct) in enumerate(zip(graph.rows, cts)):
            allowed = row.allows(v)
            check(
                (act(ct, 2 * payload) != 2 * payload) == allowed,
                'source class',
                v,
                row.name,
            )
            prev = row.predecessor(v)
            check(
                (act(ct, 2 * payload + 1) != 2 * payload + 1) == (prev is not None),
                'target class',
                v,
            )
            if not allowed:
                continue
            hits[i] += 1
            w = row.apply(v)
            target = prod(b**a for b, a in zip(bases, w))
            for u in labels:
                x, y = 2 * u * payload, 2 * u * target + 1
                present = all(u % primes[k] == 1 for k in row.exact)
                check(act(ct, x) == (y if present else x), 'forward', row.name)
                check(act(ct, y) == (x if present else y), 'reverse', row.name)
                check(act(bridge, x) == x + 1 and act(bridge, y) == y - 1, 'bridge')
    check(all(hits), 'missing row', hits)
    # Restrict the parity swap to one residue per new letter.
    for parts in (2, 3, 7):
        split = [(2 * i, 2 * parts, 2 * i + 1, 2 * parts) for i in range(parts)]
        check(len(set(cts + split)) == 5 + parts, 'split count', parts)
        for x in range(-4 * parts, 4 * parts):
            images = [act(swap, x) for swap in split]
            check([y for y in images if y != x] == [act(bridge, x)], 'split', x)
    print(
        f'Checked six class transpositions on {count} tuples, signed samples and the zero pair.'
    )


def main() -> None:
    """Check the five translations, their quotient and the six integer swaps."""
    quotient_test()
    macro_test()
    malformed_test()
    integer_test()
