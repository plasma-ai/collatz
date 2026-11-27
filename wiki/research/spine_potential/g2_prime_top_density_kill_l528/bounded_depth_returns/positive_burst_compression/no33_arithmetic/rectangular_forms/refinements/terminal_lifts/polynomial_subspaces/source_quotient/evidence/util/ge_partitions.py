import json
import math
from itertools import product

from common import require

"""Test all set partitions, with arbitrary non-contiguous positive groups."""


def partitions(n):
    groups = []

    def rec(j):
        if j == n:
            yield tuple((tuple(g) for g in groups))
            return
        for g in groups:
            g.append(j)
            yield from rec(j + 1)
            g.pop()
        groups.append([j])
        yield from rec(j + 1)
        groups.pop()

    yield from rec(0)


def core(x):
    while x % 2 == 0:
        x //= 2
    while x % 3 == 0:
        x //= 3
    return x


total = 0
noncontiguous = 0
for N in range(1, 5):
    cases = 0
    for bits in product((0, 1), repeat=N):
        ds = [d for bit in bits for d in ((2, 3) if bit else (3, 2))]
        m = [0]
        D = [0]
        for d in ds:
            m.append(m[-1] + d)
            D.append(D[-1] + d + 1)
        U = [
            (3 ** ds[j] - 2 ** ds[j]) * 2 ** D[j] * 3 ** (m[-1] - m[j + 1])
            for j in range(2 * N)
        ]
        total_offset = sum(U)
        modulus = 128**N
        source = -total_offset * pow(243**N, -1, modulus) % modulus
        endpoint = (243**N * source + total_offset) // modulus
        if endpoint % 2 == 0:
            source += modulus
            endpoint += 243**N
        X = 243**N * source
        source_core = core(source)
        require(
            source % 2 == endpoint % 2 == 1 and X + total_offset == modulus * endpoint,
            "one positive complete-tail realizer of this motif word",
        )
        cached = {}
        for mask in range(1, 1 << 2 * N):
            I = tuple((j for j in range(2 * N) if mask >> j & 1))
            a = I[0]
            b = I[-1] + 1
            C = sum(
                (
                    (3 ** ds[j] - 2 ** ds[j])
                    * 2 ** (D[j] - D[a])
                    * 3 ** (m[b] - m[j + 1])
                    for j in I
                )
            )
            G = sum((U[j] for j in I))
            require(
                C == core(G) and G == 2 ** D[a] * 3 ** (m[-1] - m[b]) * C,
                "C == core(G) and G == 2 ** D[a] * 3 ** (m[-1] - m[b]) * C",
            )
            require(9 * C >= 5 * 3 ** (m[b] - m[a]), "9 * C >= 5 * 3 ** (m[b] - m[a])")
            cached[I] = (C, m[b] - m[a])
        for groups in partitions(2 * N):
            k = len(groups)
            Cp = math.prod((cached[I][0] for I in groups))
            span = sum((cached[I][1] for I in groups))
            require(span >= 5 * N, "span >= 5 * N")
            require(
                9**k * Cp >= 5**k * 3**span >= 5**k * 243**N,
                "9 ** k * Cp >= 5 ** k * 3 ** span >= 5 ** k * 243 ** N",
            )
            grouped = [sum(U[j] for j in I) for I in groups]
            common = math.gcd(X, *grouped)
            require(
                math.gcd(common, 6) == 1 and source_core % common == 0,
                "full projective gcd retains the original source factor",
            )
            require(
                source_core ** (k + 1) * Cp * 9**k >= 5**k * 243**N * common ** (k + 1),
                "complete primitive finite-place product lower bound",
            )
            if any((len(I) != I[-1] + 1 - I[0] for I in groups)):
                noncontiguous += 1
            cases += 1
    total += cases
    print(json.dumps(dict(blocks=N, cases=cases)), flush=True)
print(
    json.dumps(dict(total=total, noncontiguous=noncontiguous, all_pass=True)),
    flush=True,
)
