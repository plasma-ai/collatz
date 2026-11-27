"""Exact image ideals separate value nonvanishing from coefficient lift cost."""

import json
from itertools import combinations
from math import gcd
from pathlib import Path

from flint import fmpz_mat
from util import boundary
from util.boundary import require

EVID = Path(__file__).resolve().parent.parent
ROOT = boundary.ROOT
BASE = boundary.BASE
HERE = EVID / "output" / "auxiliaries"


def gcd_many(values):
    g = 0
    for x in values:
        g = gcd(g, x)
    return g


def reduce_coset(row, zeros):
    """Finite greedy reduction, with no shortest-vector claim."""
    row = list(row)
    if not zeros:
        return row
    L = fmpz_mat(zeros).lll()
    basis = [[int(L[i, j]) for j in range(L.ncols())] for i in range(L.nrows())]
    for _ in range(20):
        changed = False
        for v in basis:
            vv = sum((c * c for c in v))
            rv = sum((c * d for c, d in zip(row, v)))
            k = (2 * rv + vv) // (2 * vv)
            cand = [c - k * d for c, d in zip(row, v)]
            if sum((c * c for c in cand)) < sum((c * c for c in row)):
                row = cand
                changed = True
        if not changed:
            break
    return row


def controls():
    data = json.loads((HERE / "diagonal_support.json").read_text())
    out = []
    for obj in data:
        if obj["name"] != "T1_exact_power":
            continue
        rows = [r["coefficients"] for r in obj["rows"]]
        js = [r["J"] for r in obj["rows"]]
        H, U = fmpz_mat([[j] for j in js]).hnf(transform=True)
        require(
            H == U * fmpz_mat([[j] for j in js]), "H == U * fmpz_mat([[j] for j in js])"
        )
        lifted = U * fmpz_mat(rows)
        g = int(H[0, 0])
        require(g == gcd_many(js) > 0, "g == gcd_many(js) > 0")
        first = [int(lifted[0, j]) for j in range(lifted.ncols())]
        zeros = [
            [int(lifted[i, j]) for j in range(lifted.ncols())]
            for i in range(1, lifted.nrows())
        ]
        reduced = reduce_coset(first, zeros)
        b = 2 ** obj["t"]
        nu = obj["nu"]
        o = obj["o"]
        c0 = obj["c0"]
        vals = [
            (-c0) ** j * b**i * 3 ** (nu * j - o * i - obj["Lmin"])
            for i, j in obj["monomials"]
        ]
        require(
            sum((c * v for c, v in zip(reduced, vals))) == g,
            "sum((c * v for c, v in zip(reduced, vals))) == g",
        )
        paid = sum((abs(c * v) for c, v in zip(reduced, vals)))
        require(paid >= g >= b ** obj["m"], "paid >= g >= b ** obj['m']")
        rec = {
            "nu": nu,
            "m": obj["m"],
            "image_g": g,
            "g_over_bm": g // b ** obj["m"],
            "bezout_l1": sum(map(abs, first)),
            "reduced_l1": sum(map(abs, reduced)),
            "paid_bits": paid.bit_length(),
            "reduced_row": reduced,
        }
        out.append(rec)
    return out


def actual():
    sources = json.loads((EVID / "assets/positive_pairs.json").read_text())[
        "fixed_sources"
    ]
    out = []
    for src in sources:
        if src["name"] not in ("lcg_1", "Thue_Morse"):
            continue
        u, v = (tuple(src["alphabet"][0]), tuple(src["alphabet"][1]))
        N = src["fixed_N"]
        code = tuple(map(int, src["code"]))
        t, o, Eu = boundary.data(u)
        _, _, Ev = boundary.data(v)
        a, b = (3**o, 2**t)
        Q = a - b
        M = Q * (Eu - Ev)
        for m in (32, 64):
            d = (55 * m + 99) // 100
            K = boundary.kernel(code[:m], d)
            V = [boundary.evaluated(row, d, a, b) for row in K]
            pair = next(
                (
                    (i, j, p * q1 - p1 * q)
                    for (i, (p, q)), (j, (p1, q1)) in combinations(enumerate(V), 2)
                    if p * q1 - p1 * q
                )
            )
            D = M * abs(pair[2])
            A0mod = a * (Q * boundary.source_mod(N, 0, 0, 0, D) + Ev) % D
            residues = [(A0mod * q + M * p) % D for p, q in V]
            g = gcd_many([D] + residues)
            require(g % b**m == 0 and g > 0, "g % b ** m == 0 and g > 0")
            image = fmpz_mat(V).hnf()
            nonzero = [
                [int(image[i, j]) for j in range(2)]
                for i in range(image.nrows())
                if any((image[i, j] for j in range(2)))
            ]
            require(len(nonzero) == 2, "len(nonzero) == 2")
            index = abs(nonzero[0][0] * nonzero[1][1] - nonzero[0][1] * nonzero[1][0])
            rec = {
                "name": src["name"],
                "alphabet": [u, v],
                "fixed_N": N,
                "m": m,
                "d": d,
                "M": M,
                "image_generator": g,
                "g_over_bm": g // b**m,
                "evaluation_index_over_bm": index // b**m,
                "D": D,
                "source_A0_mod_D": A0mod,
                "pair": pair,
                "basis": K,
                "evaluations": V,
            }
            out.append(rec)
    return out


def main():
    out = {"complete_digit": controls(), "actual": actual()}
    (HERE / "value_ideal.json").write_text(json.dumps(out, indent=2) + "\n")
