"""First test of the shifted-source repair, charging the exact change of basis."""

import json
from math import comb
from pathlib import Path

from util import boundary
from util.boundary import require

from .nonlinear import ev, evaluate

EVID = Path(__file__).resolve().parent.parent
ROOT = boundary.ROOT
BASE = boundary.BASE
HERE = EVID / "output" / "auxiliaries"


def main():
    obj = json.loads((HERE / "nonlinear.json").read_text())
    out = []
    for rec in obj["quadratic"]:
        a, b, A0, M = (rec["a"], rec["b"], rec["A0"], rec["M"])
        for source_row in rec["rows"]:
            if source_row["J"]:
                ps = source_row["polynomials"]
                break
        else:
            continue
        k, d = (len(ps) - 1, len(ps[0]) - 1)
        shifted = [
            [
                sum(
                    (
                        comb(l, j) * ps[l][i] * M ** (k - l) * (-A0) ** (l - j)
                        for l in range(j, k + 1)
                    )
                )
                for i in range(d + 1)
            ]
            for j in range(k + 1)
        ]
        J = evaluate(ps, a, b, A0, M)
        require(ev(shifted[0], a, b, d) == J, "ev(shifted[0], a, b, d) == J")
        require(J % b ** rec["m"] == 0, "J % b ** rec['m'] == 0")
        old = max((sum(map(abs, p)) for p in ps))
        new = max((sum(map(abs, p)) for p in shifted))
        require(
            abs(J) <= a**d * sum(map(abs, shifted[0])),
            "abs(J) <= a ** d * sum(map(abs, shifted[0]))",
        )
        out.append(
            {
                "name": rec["name"],
                "m": rec["m"],
                "d": d,
                "A0": A0,
                "M": M,
                "original_norm": old,
                "shifted_norm": new,
                "J_unchanged": J,
                "original_polynomials": ps,
                "shifted_polynomials": shifted,
            }
        )
    (HERE / "shift_cost.json").write_text(json.dumps(out, indent=2) + "\n")
