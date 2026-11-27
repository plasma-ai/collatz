"""Exact tests of the sparse circuit lift and geometric separation proof."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt
from pathlib import Path
import json
import random
import sys
import flint
from common import BASE, NATIVE, full_pair, realized, kernel, rows, rank2, require
from finite import ge


def circuit_bound(s):
    result = 1
    for t in range(2, s + 1):
        factor = 1 << t - 1
        bound = isqrt(t**t) // factor
        if (bound * factor) ** 2 < t**t:
            bound += 1
        result = max(result, t * bound)
    return result


@lru_cache(None)
def constants(p, q, s, height):
    a = 1
    while p**a < p * q**a:
        a += 1
    t = 0
    while p**t < 2 * height * q**t:
        t += 1
    G = t * sum((a**j for j in range(s - 1)))
    K = a * G + t
    return (a, t, G, K)


def separation_certificate(f, p, q):
    """Check the local gap certificate without materializing enormous p**G."""
    terms = [(i, c) for i, c in enumerate(f) if c][::-1]
    require(terms, "terms")
    value = sum((F(c) * F(p, q) ** i for i, c in terms))
    if not value:
        return None
    height = sum((abs(c) for _, c in terms))
    a, t, G, K = constants(p, q, len(terms), height)
    partial = F(0)
    last_zero = -1
    for j, (i, c) in enumerate(terms):
        partial += c * F(p, q) ** i
        if not partial:
            last_zero = j
    remaining = terms[last_zero + 1 :]
    degree = remaining[0][0]
    partial = F(0)
    cut = None
    offsets = []
    for j, (i, c) in enumerate(remaining):
        g = degree - i
        offsets.append(g)
        partial += c * F(q, p) ** g
        require(
            partial and abs(partial) * p**g >= 1,
            "partial and abs(partial) * p ** g >= 1",
        )
        if j + 1 < len(remaining):
            following = degree - remaining[j + 1][0]
            if following >= a * g + t:
                cut = j
                tail = sum(
                    (F(cc) * F(q, p) ** (degree - ii) for ii, cc in remaining[j + 1 :])
                )
                require(abs(tail) <= F(1, 2 * p**g), "abs(tail) <= F(1, 2 * p ** g)")
                break
    actual_g = offsets[-1]
    require(actual_g <= G, "actual_g <= G")
    require(
        abs(value) * 2 * p**actual_g >= F(p, q) ** degree,
        "abs(value) * 2 * p ** actual_g >= F(p, q) ** degree",
    )
    return dict(
        effective_degree=degree,
        removed_prefix=last_zero + 1,
        gap_cut=cut,
        actual_offset=actual_g,
        K=K,
        height=height,
    )


def polynomial_tests():
    counts = {}
    for p, q in ((9, 8), (243, 128), (2187, 2048), (3, 2)):
        count = zero = 0
        for support_size in range(1, 5):
            for support in combinations(range(7), support_size):
                for coefficients in product((-1, 1), repeat=support_size):
                    f = [0] * 7
                    for j, c in zip(support, coefficients):
                        f[j] = c
                    if separation_certificate(f, p, q) is None:
                        zero += 1
                    else:
                        count += 1
        special = []
        for D in (3, 9, 99):
            f = [0] * (D + 1)
            f[D], f[D - 1], f[0] = (q, -p, 1)
            cert = separation_certificate(f, p, q)
            require(
                cert["effective_degree"] == 0 and cert["removed_prefix"] == 2,
                "cert['effective_degree'] == 0 and cert['removed_prefix'] == 2",
            )
            special.append(dict(degree=D, certificate=cert))
        counts[str(p)] = dict(nonzero=count, zero=zero, leading_cancellations=special)
    return counts


def compress(matrix, functional):
    n = len(matrix)
    for size in range(1, n + 1):
        for support in combinations(range(n), size):
            small = [matrix[i] for i in support]
            for v in rows(kernel(small)):
                if not sum((v[j] * functional[i] for j, i in enumerate(support))):
                    continue
                require(
                    flint.fmpz_mat(small).rank() == size - 1,
                    "flint.fmpz_mat(small).rank() == size - 1",
                )
                divisor = 0
                for c in v:
                    divisor = gcd(divisor, abs(c))
                v = [c // divisor for c in v]
                require(
                    sum(map(abs, v)) <= circuit_bound(size),
                    "sum(map(abs, v)) <= circuit_bound(size)",
                )
                lifted = [0] * n
                for i, c in zip(support, v):
                    lifted[i] = c
                return lifted
    return None


def circuit_tests():
    rng = random.Random(1771)
    tests = []
    for n, k in ((6, 3), (8, 5), (9, 6), (10, 7)):
        for _ in range(4):
            H = [[rng.randrange(2) for _ in range(k)] for _ in range(n)]
            for p, q in ((9, 8), (3, 2)):
                ell = [p**j * q ** (n - 1 - j) for j in range(n)]
                v = compress(H, ell)
                require(v is not None, "v is not None")
                require(
                    all(
                        (sum((v[j] * H[j][i] for j in range(n))) == 0 for i in range(k))
                    ),
                    "all((sum((v[j] * H[j][i] for j in range(n))) == 0 for i in range(k)))",
                )
                tests.append(
                    dict(
                        n=n,
                        k=k,
                        p=p,
                        q=q,
                        support=sum((c != 0 for c in v)),
                        norm=sum(map(abs, v)),
                    )
                )
    w = list(map(int, "000001010000111000111111001"))
    support = [0, 1, 4, 6, 9]
    H = [[w[j + i] for i in range(9)] for j in support]
    ell = [2187**j * 2048 ** (9 - j) for j in support]
    v = compress(H, ell)
    require(
        v in ([1, 1, 1, -1, -1], [-1, -1, -1, 1, 1]),
        "v in ([1, 1, 1, -1, -1], [-1, -1, -1, 1, 1])",
    )
    tests.append(dict(fixture="positive rational zero", support=5, norm=5, circuit=v))
    return tests


def no_small_mod2_relation(vectors):
    """A complete no-weight-at-most-five certificate in an F_2 row code."""
    if 0 in vectors or len(set(vectors)) != len(vectors):
        return False
    singles = set(vectors)
    pairs = {}
    for i, j in combinations(range(len(vectors)), 2):
        value = vectors[i] ^ vectors[j]
        if not value or value in singles or value in pairs:
            return False
        pairs[value] = (i, j)
    for i, j, k in combinations(range(len(vectors)), 3):
        value = vectors[i] ^ vectors[j] ^ vectors[k]
        if not value or value in singles or value in pairs:
            return False
    return True


def acquisition_counterexample():
    data = json.loads((BASE / "assets/dense_direction.json").read_text())
    R, k = (data["R"], data["k"])
    w = list(map(int, data["word"]))
    require((R, k, len(w)) == (64, 32, 96), "(R, k, len(w)) == (64, 32, 96)")
    H = [[w[j + i] for i in range(k)] for j in range(R + 1)]
    vectors = [sum((bit << i for i, bit in enumerate(row))) for row in H]
    require(no_small_mod2_relation(vectors), "no_small_mod2_relation(vectors)")
    require(flint.fmpz_mat(H).rank() == k, "flint.fmpz_mat(H).rank() == k")
    records = []
    for p, q, chart in NATIVE:
        v = next((x["row"] for x in data["rows"] if (x["p"], x["q"]) == (p, q)))
        require(
            len(v) == R + 1 and sum((c != 0 for c in v)) == 24,
            "len(v) == R + 1 and sum((c != 0 for c in v)) == 24",
        )
        require(
            sum(map(abs, v)) == 26 and ge(v, p, q, k),
            "sum(map(abs, v)) == 26 and ge(v, p, q, k)",
        )
        states = realized(p, q, w, chart)
        paid = full_pair(states, w, v, p, q, chart, k)
        require(
            not paid["raw_price_less_than_floor"],
            "not paid['raw_price_less_than_floor']",
        )
        records.append(dict(p=p, q=q, full_pair=paid))
    return records


def convolution_rank_tests():
    total = 0
    for k in range(1, 6):
        R = 2 * k
        for polynomial in range(1, 1 << R + 1):
            matrix = [polynomial << i for i in range(k)]
            require(rank2(matrix) == k, "rank2(matrix) == k")
            total += 1
    require(9**4 < 2 * 8**4, "9 ** 4 < 2 * 8 ** 4")
    return dict(
        full_rank_tests=total, entropy_bound="2**(-k/8+1/4)", support_bound="floor(k/8)"
    )
