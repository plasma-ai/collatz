"""Quadratic first tests at the actual macro slopes and unchanged power roots."""

import json
from pathlib import Path

from flint import fmpz_mat
from util import boundary, pairs
from util.boundary import require

from .nonlinear import basis, ev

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
        rows_out = []
        for m in (32, 64):
            d = (2 * m + 4) // 5
            polys = basis(full[:m], d, 2)
            vals = []
            norms = []
            modulus = b**m
            zmod = boundary.source_mod(N, 0, 0, 0, modulus)
            A0mod = a * (Q * zmod + Ev) % modulus
            for ps in polys:
                val = [ev(p, a, b, d) for p in ps]
                Jmod = (
                    sum((val[j] * (-A0mod) ** j * M ** (2 - j) for j in range(3)))
                    % modulus
                )
                require(Jmod == 0, "Jmod == 0")
                C = max((sum(map(abs, p)) for p in ps))
                if any(val):
                    require(
                        N > (M * (1 + a**d * C)).bit_length(),
                        "N > (M * (1 + a ** d * C)).bit_length()",
                    )
                vals.append(val)
                norms.append(C)
            rank = int(fmpz_mat(vals).rank())
            require(rank == 3, "rank == 3")
            rows_out.append(
                {
                    "m": m,
                    "d": d,
                    "rows": len(polys),
                    "evaluation_rank": rank,
                    "min_norm": min(norms),
                    "max_norm": max(norms),
                    "precision": t * m,
                    "source_price_lower_bits": N,
                    "rows_data": [
                        {"polynomials": ps, "evaluations": vs, "norm": c}
                        for ps, vs, c in zip(polys, vals, norms)
                    ],
                }
            )
        out.append(
            {
                "name": src["name"],
                "alphabet": [u, v],
                "fixed_N": N,
                "t": t,
                "o": o,
                "rows": rows_out,
            }
        )
    require(len(out) == 6, "len(out) == 6")
    (HERE / "nonlinear_sources.json").write_text(json.dumps(out, indent=2) + "\n")
