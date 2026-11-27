"""Binary/ternary refinement identities and exact finite path costs."""

from fractions import Fraction
from functools import lru_cache
from itertools import permutations

from . import cylinders as arithmetic
from .cylinders import require
from .matching import matching_modulus

rho = {2: Fraction(19, 64), 3: Fraction(1, 7)}


def controls():
    bands = [([1, 2, 5], [0, 2, 4]), ([8, 9], [8, 11])]
    edges = [(b, a, p) for b, (F, P) in enumerate(bands) for a in F for p in P]
    matching = [
        triple
        for triple in permutations(edges, 3)
        if len({e[1] for e in triple}) == len({e[2] for e in triple}) == 3
    ]
    rows = []
    for modulus in (1, 2, 3, 4, 6, 9, 12):
        triples = [
            triple
            for triple in matching
            if len({(e[1] - e[2]) % modulus for e in triple}) == 1
        ]
        require(
            matching_modulus(bands, modulus) == len(triples),
            "Exact obligation: matching_modulus(bands, modulus) == len(triples)",
        )
        binary = ternary_pair = ternary_sum = 0
        for triple in triples:
            q = []
            for _, a, p in triple:
                u, v = (a % modulus, p % modulus)
                digit = a // modulus - p // modulus - int(u < v)
                require(
                    digit == (a - p) // modulus,
                    "Exact obligation: digit == (a - p) // modulus",
                )
                q.append(digit)
            binary += 1 if (q[0] - q[1]) % 2 == 0 else -1
            ternary_pair += 3 * int((q[0] - q[1]) % 3 == 0) - 1
            ternary_sum += 3 * int(sum(q) % 3 == 0) - 1
        require(
            4 * matching_modulus(bands, 2 * modulus) == len(triples) + 3 * binary,
            "Exact obligation: 4 * matching_modulus(bands, 2 * modulus) == len(triples) + 3 * binary",
        )
        require(
            9 * matching_modulus(bands, 3 * modulus)
            == len(triples) + 3 * ternary_pair + ternary_sum,
            "Exact obligation: 9 * matching_modulus(bands, 3 * modulus) == len(triples) + 3 * ternary_pair + ternary_sum",
        )
        rows.append(
            {
                "modulus": modulus,
                "mu": len(triples),
                "W2": binary,
                "P3": ternary_pair,
                "Q3": ternary_sum,
            }
        )
    zeros = [([2**b + 1], [2**b + 1]) for b in range(4, 16)]
    expected = 12 * 11 * 10
    for modulus in (4, 12, 36, 72, 2**20, 3**15):
        require(
            matching_modulus(zeros, modulus) >= expected,
            "Exact obligation: matching_modulus(zeros, modulus) >= expected",
        )
    separated = []
    for j in range(1, 25):
        b = 12 + j
        p = 2**b + 4
        a = p + 96 * j
        require(
            2**b <= p < a < 2 ** (b + 1),
            "Exact obligation: 2 ** b <= p < a < 2 ** (b + 1)",
        )
        require(
            arithmetic.valuation(a) == arithmetic.valuation(p) == 2,
            "Exact obligation: arithmetic.valuation(a) == arithmetic.valuation(p) == 2",
        )
        separated.append(([a // 4], [p // 4]))
    for modulus in (4, 8, 12):
        require(
            matching_modulus(separated, modulus) == 24 * 23 * 22,
            "Exact obligation: matching_modulus(separated, modulus) == 24 * 23 * 22",
        )
    require(
        matching_modulus(separated, 2**40) == 0,
        "Exact obligation: matching_modulus(separated, 2 ** 40) == 0",
    )
    require(
        19**4 < 2**17 and 7**4 > 3**7,
        "Exact obligation: 19 ** 4 < 2 ** 17 and 7 ** 4 > 3 ** 7",
    )
    return rows


def test_prefix(B, bands):
    bound = 2 ** (B - 1)

    @lru_cache(None)
    def mu(k, ell):
        if k > 2 and mu(k - 1, ell) == 0:
            return 0
        if ell > 0 and mu(k, ell - 1) == 0:
            return 0
        return matching_modulus(bands, 2**k * 3**ell)

    @lru_cache(None)
    def path(k, ell):
        modulus = 2**k * 3**ell
        current = mu(k, ell)
        if current == 0 or modulus >= bound:
            return (Fraction(0), [])
        choices = []
        for prime, child in ((2, (k + 1, ell)), (3, (k, ell + 1))):
            nxt = mu(*child)
            toll = max(Fraction(0), (nxt - rho[prime] * current) / (B * B))
            future, route = path(*child)
            choices.append(
                (
                    max(toll, future),
                    [
                        {
                            "k": k,
                            "ell": ell,
                            "modulus": modulus,
                            "mu": current,
                            "prime": prime,
                            "next": nxt,
                            "toll": str(toll),
                        }
                    ]
                    + route,
                )
            )
        return min(choices, key=lambda row: (row[0], len(row[1])))

    needed, route = path(2, 0)
    cells = []
    for k in range(2, B):
        ell = 0
        while 2**k * 3**ell < bound:
            current = mu(k, ell)
            if current:
                two = max(Fraction(0), (mu(k + 1, ell) - rho[2] * current) / (B * B))
                three = max(Fraction(0), (mu(k, ell + 1) - rho[3] * current) / (B * B))
                cells.append(
                    {
                        "k": k,
                        "ell": ell,
                        "mu": current,
                        "two": str(two),
                        "three": str(three),
                        "best": str(min(two, three)),
                    }
                )
            ell += 1
    worst = max(cells, key=lambda row: Fraction(row["best"]), default={})
    binary = max(
        (Fraction(row["two"]) for row in cells if row["ell"] == 0), default=Fraction(0)
    )
    ternary_rescues = [
        row
        for row in cells
        if row["ell"] == 0 and Fraction(row["two"]) > 0 and (row["three"] == "0")
    ]
    result = {
        "B": B,
        "mass": sum((len(F) * len(P) for F, P in bands)),
        "path_toll": str(needed),
        "binary_toll": str(binary),
        "worst_cell": worst,
        "nonempty_cells": len(cells),
        "route": route,
        "binary_cells_rescued_by_three": ternary_rescues,
        "cells": cells,
    }
    return result


def run():
    calibration = controls()
    bands = []
    models = []
    for b in range(3, 47):
        F, _ = arithmetic.future_set(b)
        P, _, _ = arithmetic.past_set(b)
        bands.append((sorted(a // 4 for a in F), sorted(p // 4 for p in P)))
        models.append(test_prefix(b, bands))
    require(
        sum(row["nonempty_cells"] for row in models) == 2229,
        "complete mixed-modulus nonempty-cell coverage",
    )
    require(
        max(Fraction(row["worst_cell"].get("best", "0")) for row in models)
        == Fraction(132, 625),
        "maximum local allowance",
    )
    require(
        max(Fraction(row["path_toll"]) for row in models) == Fraction(906, 4375),
        "maximum path allowance",
    )
    return {"controls": calibration, "models": models}
