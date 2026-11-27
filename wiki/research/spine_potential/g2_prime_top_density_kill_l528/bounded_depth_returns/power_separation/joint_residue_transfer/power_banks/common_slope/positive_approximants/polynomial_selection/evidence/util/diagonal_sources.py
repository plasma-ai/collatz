"""Source-aligned auxiliaries on the unchanged literal sparse power fixtures."""

import json
from pathlib import Path

from flint import fmpz_mat
from util import boundary, pairs
from util.boundary import require

from .diagonal_support import kernel, support

EVID = Path(__file__).resolve().parent.parent
ROOT = boundary.ROOT
BASE = boundary.BASE
HERE = EVID / "output" / "auxiliaries"


def main():
    sources = json.loads((EVID / "assets/positive_pairs.json").read_text())[
        "fixed_sources"
    ]
    out = []
    for src in sources:
        if src["name"] not in ("lcg_1", "Thue_Morse"):
            continue
        u, v = (tuple(src["alphabet"][0]), tuple(src["alphabet"][1]))
        N = src["fixed_N"]
        full = tuple(map(int, src["code"]))
        word = sum((u if bit else v for bit in full), ())
        pairs.certify_source(N, word)
        t, o, Eu = boundary.data(u)
        _, _, Ev = boundary.data(v)
        a, b = (3**o, 2**t)
        Q = a - b
        M = Q * (Eu - Ev)
        D = a * (22 * Ev - 7 * Q)
        E = 22 * M
        c0 = 7 * Q
        nu = N + o
        v3 = min(boundary.vp(D, 3), boundary.vp(E, 3))
        D //= 3**v3
        E //= 3**v3
        nu -= v3
        rows_out = []
        for m in (32, 64):
            code = full[:m]
            mod = b**m
            fv = sum((e * b**j * pow(a, -j, mod) for j, e in enumerate(code))) % mod
            require(
                (D + E * fv + c0 * pow(3, nu, mod)) % mod == 0,
                "(D + E * fv + c0 * pow(3, nu, mod)) % mod == 0",
            )
            series = [E * e for e in code]
            series[0] += D
            mons = support(m, o, nu)
            rows = kernel(series, mons)
            I = max((i for i, j in mons))
            K = max((j for i, j in mons))
            Lmin = min((nu * j - o * i for i, j in mons))
            valmod = [
                pow(-c0, j, mod)
                * pow(b, i, mod)
                * pow(3, nu * j - o * i - Lmin, mod)
                % mod
                for i, j in mons
            ]
            records = []
            vecs = []
            for row in rows:
                require(
                    sum((c * v for c, v in zip(row, valmod))) % mod == 0,
                    "sum((c * v for c, v in zip(row, valmod))) % mod == 0",
                )
                vec = [
                    sum(
                        (
                            c * a ** (I - i) * b**i
                            for c, (i, j) in zip(row, mons)
                            if j == h
                        )
                    )
                    for h in range(K + 1)
                ]
                vecs.append(vec)
                bound = 1 + max(map(abs, vec))
                nonzero = any(vec)
                if nonzero:
                    require(nu > bound.bit_length(), "nu > bound.bit_length()")
                records.append(
                    {
                        "coefficients": row,
                        "evaluated_Y_coefficients": vec,
                        "l1": sum(map(abs, row)),
                        "J_nonzero_by_root_bound": nonzero,
                    }
                )
            rank = int(fmpz_mat(vecs).rank())
            rows_out.append(
                {
                    "m": m,
                    "I": I,
                    "K": K,
                    "monomials": mons,
                    "Lmin": Lmin,
                    "source_nu": nu,
                    "precision": t * m,
                    "rank": rank,
                    "rows": records,
                    "max_l1_bits": max((r["l1"].bit_length() for r in records)),
                }
            )
            require(K == 1 and rank == 2, "K == 1 and rank == 2")
        out.append(
            {
                "name": src["name"],
                "alphabet": [u, v],
                "fixed_N": N,
                "o": o,
                "t": t,
                "D": D,
                "E": E,
                "c0": c0,
                "nu": nu,
                "rows": rows_out,
            }
        )
    require(len(out) == 6, "len(out) == 6")
    (HERE / "diagonal_sources.json").write_text(json.dumps(out, indent=2) + "\n")
