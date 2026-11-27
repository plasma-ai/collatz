"""A binary-word return and exact tests of its integer-core size relaxation."""
from collections import deque
from fractions import Fraction

from .trace_and_binary import phases, require, v2


def valuation(q, p):
    def order(n):
        n, k = abs(n), 0
        while n % p == 0:
            n //= p
            k += 1
        return k
    return order(q.numerator) - order(q.denominator)


def core_test(word):
    source = phases(word)
    u = [(x - 1) / 2 for x in source]
    for i, (x, value, e) in enumerate(zip(source, u, word)):
        if e == 1:
            require(valuation(value, 2) == 0, "odd return branch")
            nxt = (3 * value + 1) / 2
        else:
            require(e == 2 and valuation(value, 2) >= 2, "divisible-four branch")
            nxt = 3 * value / 4
        require(nxt == u[(i + 1) % len(u)], "binary return identity")
    odd = [value for value in u if valuation(value, 2) == 0]
    core = []
    for i, value in enumerate(odd):
        depth = valuation(3 * value + 1, 2)
        require(depth > 0 and depth % 2 == 1, "odd valuation parity")
        a = (depth - 1) // 2
        nxt = Fraction(3 ** a, 2 ** (2 * a + 1)) * (3 * value + 1)
        require(nxt == odd[(i + 1) % len(odd)], "induced G closure")
        require(valuation(nxt, 3) == a, "ternary depth transport")
        c = value / (3 ** valuation(value, 3))
        require((c.numerator * pow(c.denominator, -1, 3)) % 3 == 2, "core residue")
        core.append(c)
    return {"K": len(word), "A": sum(word), "source_q": source[0].denominator,
            "source_min": str(min(source)), "u_min": str(min(u)),
            "odd_return_length": len(odd), "core_min": str(min(core)),
            "all_cores_above_5": min(core) > 5,
            "all_cores_integral": all(c.denominator == 1 for c in core)}


def binary_rank():
    forcing, bound = 59, 557
    vertices = set(range(1, bound + 1, 2))
    successor, reverse = {}, {n: [] for n in vertices}
    for n in vertices:
        raw = 3 * n + forcing
        e = v2(raw)
        nxt = raw >> e
        successor[n] = nxt if e <= 2 and nxt in vertices else None
        if successor[n] is not None:
            reverse[successor[n]].append(n)
    require(successor[59] == 59, "trivial binary point")
    rank = {59: 0}
    queue = deque([59])
    for n in vertices:
        if successor[n] is None:
            rank[n] = 1
            queue.append(n)
    while queue:
        n = queue.popleft()
        for prev in reverse[n]:
            if prev not in rank:
                rank[prev] = rank[n] + 1
                queue.append(prev)
    require(set(rank) == vertices, "nontrivial binary cycle or incomplete ranking")
    for n in vertices - {59}:
        require(rank[n] == (1 if successor[n] is None else rank[successor[n]] + 1),
                "ranking equation")
    return {"forcing": forcing, "bound": bound, "vertices": len(vertices),
            "max_rank": max(rank.values()), "ranks": [rank[n] for n in sorted(vertices)]}
