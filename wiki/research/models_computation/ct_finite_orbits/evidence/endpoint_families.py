"""Exact author checks for four CTs made from finite transfer chains.

This implements the endpoint family, not a universality claim. Run with Python
3.11+; failures remain failures with optimization enabled. The checks compare complete finite H-chains and
all permitted affine endpoint edges with literal class transpositions.

Command from the repository root (standard library only, takes seconds):
    python3 wiki/research/models_computation/ct_finite_orbits/evidence/endpoint_families.py
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from fractions import Fraction
from math import gcd


def require(condition, message):
    if not condition:
        raise AssertionError(message)


@dataclass(frozen=True)
class PartialAffine:
    r: int
    d: int
    s: int
    e: int

    def __post_init__(self):
        require(self.d > 0 and self.e > 0, 'self.d > 0 and self.e > 0')
        require(
            0 <= self.r < self.d and 0 <= self.s < self.e,
            '0 <= self.r < self.d and 0 <= self.s < self.e',
        )

    def forward(self, x):
        if (x - self.r) % self.d:
            return None
        return self.s + self.e * ((x - self.r) // self.d)

    def backward(self, y):
        if (y - self.s) % self.e:
            return None
        return self.r + self.d * ((y - self.s) // self.e)


@dataclass(frozen=True)
class CT:
    a: int
    m: int
    b: int
    n: int

    def __post_init__(self):
        require(
            0 <= self.a < self.m and 0 <= self.b < self.n,
            '0 <= self.a < self.m and 0 <= self.b < self.n',
        )
        require(
            (self.a - self.b) % gcd(self.m, self.n),
            '(self.a - self.b) % gcd(self.m, self.n)',
        )

    def apply(self, x):
        if (x - self.a) % self.m == 0:
            return self.b + self.n * ((x - self.a) // self.m)
        if (x - self.b) % self.n == 0:
            return self.a + self.m * ((x - self.b) // self.n)
        return x


def lift(edge):
    return CT(2 * edge.r, 2 * edge.d, 1 + 2 * edge.s, 2 * edge.e)


J = CT(0, 2, 1, 2)


def disjoint(a, m, b, n):
    return (a - b) % gcd(m, n) != 0


def check_parameters(q, gates):
    require(q > 1 and q % 2 and len(gates) == 2, 'q > 1 and q % 2 and len(gates) == 2')
    for gate in gates:
        require(
            gate.d % (2 * q) == gate.e % (2 * q) == 0,
            'gate.d % (2 * q) == gate.e % (2 * q) == 0',
        )
        require(gate.r % 2 and gate.r % q == 0, 'gate.r % 2 and gate.r % q == 0')
        require(
            gate.s % 2 == 0 and gate.s % q != 0, 'gate.s % 2 == 0 and gate.s % q != 0'
        )
    first, second = gates
    require(
        disjoint(first.r, first.d, second.r, second.d),
        'disjoint(first.r, first.d, second.r, second.d)',
    )


def generators(q, gates):
    check_parameters(q, gates)
    out = (J, lift(PartialAffine(0, 2, 0, q)), *(lift(g) for g in gates))
    require(len(set(out)) == 4, 'len(set(out)) == 4')
    return out


def chain(x, q):
    """Entire finite H-chain, ordered from q-free to odd endpoint."""
    require(x and gcd(2, q) == 1, 'x and gcd(2, q) == 1')
    a = b = 0
    while x % 2 == 0:
        a += 1
        x //= 2
    while x % q == 0:
        b += 1
        x //= q
    N = a + b
    return tuple(x * 2 ** (N - j) * q**j for j in range(N + 1))


def macro_step(left, q, gates):
    """The exact partial function after finite H-chains are contracted."""
    require(
        left and left % 2 == 0 and left % q != 0,
        'left and left % 2 == 0 and left % q != 0',
    )
    path = chain(left, q)
    require(path[0] == left, 'path[0] == left')
    right = path[-1]
    choices = [gate.forward(right) for gate in gates if gate.forward(right) is not None]
    require(len(choices) <= 1, 'len(choices) <= 1')
    if not choices:
        return None
    target = choices[0]
    require(
        target and target % 2 == 0 and target % q != 0,
        'target and target % 2 == 0 and target % q != 0',
    )
    return target


def macro_predecessors(left, q, gates):
    """All incoming macro edges; image progressions are allowed to overlap."""
    require(
        left and left % 2 == 0 and left % q != 0,
        'left and left % 2 == 0 and left % q != 0',
    )
    choices = [gate.backward(left) for gate in gates if gate.backward(left) is not None]
    out = []
    for right in choices:
        require(
            right and right % 2 and right % q == 0,
            'right and right % 2 and right % q == 0',
        )
        path = chain(right, q)
        require(path[-1] == right, 'path[-1] == right')
        out.append(path[0])
    require(len(set(out)) == len(out), 'len(set(out)) == len(out)')
    return tuple(out)


def growth_parameters(q, gates):
    """Exact sufficient bound for proper growth outside a finite interval."""
    check_parameters(q, gates)
    lam = min(Fraction(g.e, g.d) for g in gates) * Fraction(q, 2)
    offset = max(abs(Fraction(g.s) - Fraction(g.e * g.r, g.d)) for g in gates)
    if lam <= 1:
        return None
    ratio = offset / (lam - 1)
    radius = ratio.numerator // ratio.denominator + 1
    return lam, offset, radius


def check_family(q, gates, radius=200):
    letters = generators(q, gates)
    H = PartialAffine(0, 2, 0, q)
    sources = targets = chain_edges = macro_edges = 0
    for x in range(-radius, radius + 1):
        if not x:
            continue
        path = chain(x, q)
        require(
            x in path and len(set(path)) == len(path),
            'x in path and len(set(path)) == len(path)',
        )
        require(path[0] % q and path[-1] % 2, 'path[0] % q and path[-1] % 2')
        for a, b in zip(path, path[1:]):
            require(H.forward(a) == b, 'H.forward(a) == b')
            require(
                J.apply(letters[1].apply(2 * a)) == 2 * b,
                'J.apply(letters[1].apply(2 * a)) == 2 * b',
            )
            chain_edges += 1
        for i, vertex in enumerate(path):
            for gate, letter in zip(gates, letters[2:]):
                target = gate.forward(vertex)
                if target is not None:
                    require(
                        i == len(path) - 1 and len(path) >= 2,
                        'i == len(path) - 1 and len(path) >= 2',
                    )
                    require(
                        target % q and target % 2 == 0, 'target % q and target % 2 == 0'
                    )
                    require(
                        J.apply(letter.apply(2 * vertex)) == 2 * target,
                        'J.apply(letter.apply(2 * vertex)) == 2 * target',
                    )
                    require(
                        macro_step(path[0], q, gates) == target,
                        'macro_step(path[0], q, gates) == target',
                    )
                    require(
                        path[0] in macro_predecessors(target, q, gates),
                        'path[0] in macro_predecessors(target, q, gates)',
                    )
                    sources += 1
                source = gate.backward(vertex)
                if source is not None:
                    require(i == 0 and len(path) >= 2, 'i == 0 and len(path) >= 2')
                    require(
                        source % 2 and source % q == 0, 'source % 2 and source % q == 0'
                    )
                    require(
                        letter.apply(1 + 2 * vertex) == 2 * source,
                        'letter.apply(1 + 2 * vertex) == 2 * source',
                    )
                    targets += 1
        if x % 2 == 0 and x % q:
            nxt = macro_step(x, q, gates)
            if nxt is not None:
                require(
                    x in macro_predecessors(nxt, q, gates),
                    'x in macro_predecessors(nxt, q, gates)',
                )
                macro_edges += 1
    for z in (0, 1):
        require(
            all(letter.apply(z) == z for letter in letters[2:]),
            'all(letter.apply(z) == z for letter in letters[2:])',
        )
        require(
            letters[1].apply(z) == J.apply(z) == 1 - z,
            'letters[1].apply(z) == J.apply(z) == 1 - z',
        )
    return {
        'signed_payloads': 2 * radius,
        'checked_transfer_edges': chain_edges,
        'outgoing_endpoint_edges': sources,
        'incoming_endpoint_edges': targets,
        'macro_edges': macro_edges,
    }


def permutation_examples():
    """Check the displayed short cycles, without an eventual-orbit claim."""
    gates = (PartialAffine(3, 12, 2, 6), PartialAffine(9, 12, 4, 6))
    for cycle in ((2,), (4,), (8, 14, 10)):
        for x, target in zip(cycle, (*cycle[1:], cycle[0])):
            require(macro_step(x, 3, gates) == target, 'wrong displayed cycle')
            require(
                macro_predecessors(target, 3, gates) == (x,),
                'wrong displayed predecessor',
            )
    return [1, 1, 3]


def check_finite_predecessors():
    """Complete predecessor components of finite forward orbits with merging."""
    cases = (
        ((PartialAffine(3, 12, 2, 12), PartialAffine(9, 12, 2, 12)), (2, 14)),
        ((PartialAffine(3, 24, 8, 24), PartialAffine(9, 24, 8, 24)), (2, 4)),
    )
    reports = []
    for gates, starts in cases:
        lam, offset, radius = growth_parameters(3, gates)
        require(
            not disjoint(gates[0].s, gates[0].e, gates[1].s, gates[1].e),
            'not disjoint(gates[0].s, gates[0].e, gates[1].s, gates[1].e)',
        )
        for start in starts:
            orbit = []
            current = start
            while current is not None and current not in orbit:
                orbit.append(current)
                current = macro_step(current, 3, gates)
                require(len(orbit) < 1000, 'len(orbit) < 1000')
            bound = max(radius, *(abs(x) for x in orbit))
            seen = set(orbit)
            pending = list(orbit)
            while pending:
                x = pending.pop()
                for earlier in macro_predecessors(x, 3, gates):
                    require(abs(earlier) <= bound, 'abs(earlier) <= bound')
                    require(
                        macro_step(earlier, 3, gates) == x,
                        'macro_step(earlier, 3, gates) == x',
                    )
                    if earlier not in seen:
                        seen.add(earlier)
                        pending.append(earlier)
            for x in seen:
                target = macro_step(x, 3, gates)
                if target is not None:
                    require(
                        abs(target) >= lam * abs(x) - offset,
                        'abs(target) >= lam * abs(x) - offset',
                    )
                    require(target in seen, 'target in seen')
                    if abs(x) >= radius:
                        require(abs(target) > abs(x), 'abs(target) > abs(x)')
            reports.append(
                {
                    'start': start,
                    'forward_length': len(orbit),
                    'terminal_or_cycle': 'terminal' if current is None else 'cycle',
                    'component_size': len(seen),
                    'certified_norm_bound': bound,
                    'lambda': str(lam),
                    'offset_bound': str(offset),
                }
            )
    return reports


def main():
    families = (
        (3, (PartialAffine(3, 12, 2, 6), PartialAffine(9, 12, 4, 6))),
        (3, (PartialAffine(3, 24, 8, 24), PartialAffine(9, 24, 16, 24))),
        (5, (PartialAffine(5, 40, 8, 40), PartialAffine(15, 40, 24, 40))),
        (9, (PartialAffine(9, 72, 8, 72), PartialAffine(27, 72, 16, 72))),
        (3, (PartialAffine(3, 24, 8, 24), PartialAffine(9, 24, 8, 24))),
    )
    print(
        json.dumps(
            {
                'families': [check_family(q, gates) for q, gates in families],
                'q3_cycle_lengths': permutation_examples(),
                'proper_growth_predecessor_components': check_finite_predecessors(),
            },
            indent=2,
        )
    )


if __name__ == '__main__':
    main()
