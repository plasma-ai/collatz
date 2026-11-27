"""Exact ordered-gap rows, rounding cuts, and finite matching diagnostics."""

from fractions import Fraction as F
from math import lcm


def phases(word, m=3, c=1):
    """Construct the rational fixture, then check every literal row separately."""
    numerator, power = 0, 1
    for e in word:
        numerator = m * numerator + power
        power <<= e
    start = F(c * numerator, power - m ** len(word))
    values, x = [], start
    for e in word:
        values.append(x)
        x = (m * x + c) / (1 << e)
    if x != start:
        raise ArithmeticError('fixture failed closure')
    return values


def ordered_system(values, word, m=3, c=1):
    """y_i = 2*x_0 + 2*i + 1 + 2*sum(x_1,...,x_i), zero-based i."""
    k = len(values)
    order = sorted(range(k), key=values.__getitem__)
    ranks = {old: new for new, old in enumerate(order)}
    ys = [values[i] for i in order]
    es = [word[i] for i in order]
    pi = [ranks[(i + 1) % k] for i in order]
    gaps = [b - a for a, b in zip(ys, ys[1:])]
    x = [(ys[0] - 1) / 2] + [g / 2 - 1 for g in gaps]
    matrix, rhs = [], []
    for i, (e, j) in enumerate(zip(es, pi)):
        row = [(1 << e) - m] + [
            (1 << e) * (h <= j) - m * (h <= i) for h in range(1, k)
        ]
        b = F(m + c - (1 << e), 2) - sum(row[1:])
        if b.denominator != 1 or sum(a * z for a, z in zip(row, x)) != b:
            raise ArithmeticError('ordered row mismatch')
        matrix.append(row)
        rhs.append(int(b))
    return ys, es, pi, x, matrix, rhs


def aggregate(matrix, rhs, weights):
    return (
        [sum(w * a for w, a in zip(weights, col)) for col in zip(*matrix)],
        sum(w * b for w, b in zip(weights, rhs)),
    )


def cut_slack(row, rhs, x, modulus):
    """Unnormalized fractional cut: sum((a_j mod d)*x_j) >= b mod d."""
    denominator = lcm(*(z.denominator for z in x))
    numerators = [int(z * denominator) for z in x]
    return F(
        sum((a % modulus) * z for a, z in zip(row, numerators))
        - (rhs % modulus) * denominator,
        denominator,
    )


def residue(y, modulus):
    return y.numerator * pow(y.denominator, -1, modulus) % modulus


def lifted_edges(ys, es, pi, modulus, m=3, c=1):
    """Smallest edge parameter in the required residue class above its center."""
    edges = []
    for i, (e, j) in enumerate(zip(es, pi)):
        v0 = next(v for v in range(1, 2 * m, 2) if ((1 << e) * v - c) % m == 0)
        u0 = ((1 << e) * v0 - c) // m
        t = (ys[j] - v0) / (2 * m)
        if u0 + (1 << (e + 1)) * t != ys[i]:
            raise ArithmeticError('edge parameter mismatch')
        r = residue(t, modulus)
        integer_t = r + modulus * ((t - r) / modulus).__ceil__()
        edges.append((u0 + (1 << (e + 1)) * integer_t, v0 + 2 * m * integer_t))
    return edges


def rank_domains(ys, width, modulus):
    domains = []
    for y in ys:
        r = residue(y, modulus)
        domains.append({
            u for u in range(y.__ceil__(), (y + width).__floor__() + 1)
            if u > 0 and u % 2 == 1 and u % modulus == r
        })
    return domains


def successor(u, m=3, c=1):
    n = m * u + c
    if n <= 0:
        return None
    e = (n & -n).bit_length() - 1
    return e, n >> e


def domain_graph(domains, m=3, c=1):
    owners = {}
    for i, domain in enumerate(domains):
        for u in domain:
            owners.setdefault(u, set()).add(i)
    graph = []
    for domain in domains:
        neighbors = set()
        for u in domain:
            result = successor(u, m, c)
            if result is not None:
                neighbors.update(owners.get(result[1], set()))
        graph.append(sorted(neighbors))
    return graph


def maximum_matching(graph):
    """Finite augmenting paths; the order is deterministic."""
    matched = {}

    def augment(i, seen):
        for j in graph[i]:
            if j in seen:
                continue
            seen.add(j)
            if j not in matched or augment(matched[j], seen):
                matched[j] = i
                return True
        return False

    for i in range(len(graph)):
        augment(i, set())
    return len(matched)


def prune(domains, es, pi, m=3, c=1, fixed=True):
    """Delete values with no incoming or outgoing support, synchronously."""
    current, rounds = [set(s) for s in domains], 0
    while True:
        owners = {}
        for i, domain in enumerate(current):
            for u in domain:
                owners.setdefault(u, set()).add(i)
        incoming = [set() for _ in current]
        outgoing = [set() for _ in current]
        for i, domain in enumerate(current):
            for u in domain:
                result = successor(u, m, c)
                if result is None:
                    continue
                e, v = result
                targets = owners.get(v, set())
                if fixed:
                    targets = {pi[i]} if e == es[i] and pi[i] in targets else set()
                if targets:
                    outgoing[i].add(u)
                for j in targets:
                    incoming[j].add(v)
        following = [s & a & b for s, a, b in zip(current, incoming, outgoing)]
        if following == current:
            return rounds, current
        current = following
        rounds += 1
