"""Dyadic signed majorants escape the tested positive-cover obstruction.

Only rank is certified here. Such a majorant need not have power-of-two
forcing; the final target still needs a separate full-D branch construction.
"""

import json
from fractions import Fraction as F
from output_paths import OUTPUT_DIR

from sympy import Matrix, Rational

from rounding_graphs import cycle, need
from rotation_exchange import profiles


def test(row):
    e = tuple(row["source"])
    h = tuple(row["height"])
    m, b = row["m"], row["b"]
    k = len(e)
    pp = profiles(e)
    aa = [[F(2) ** pp[j][i] for j in range(k)] for i in range(k)]
    q = [F(2) ** t for t in h]
    xs = cycle(e, m, b)
    mat = Matrix([[Rational(t) for t in r] for r in aa])
    if mat.det() == 0:
        return {"name": row["name"], "stop": "singular"}
    ww = list(map(F, mat.inv() * Matrix(list(map(Rational, q)))))
    need(
        all(sum(a * w for a, w in zip(r, ww)) == t for r, t in zip(aa, q)),
        "exact source rotation span",
    )
    for precision in range(0, 33):
        scale = 2**precision
        rounded = [
            F(
                (w * scale + F(1, 2)).numerator // (w * scale + F(1, 2)).denominator,
                scale,
            )
            for w in ww
        ]
        fields = [sum(a * w for a, w in zip(r, rounded)) for r in aa]
        delta = max([F(0)] + [t - u for t, u in zip(q, fields)])
        rounded[0] += delta
        fields = [sum(a * w for a, w in zip(r, rounded)) for r in aa]
        need(all(u >= t for u, t in zip(fields, q)), "dyadic repaired majorant")
        values = [
            sum(rounded[j] * aa[i][j] * xs[(i + j) % k] for j in range(k))
            for i in range(k)
        ]
        for i in range(k):
            need(
                2 ** e[i] * values[(i + 1) % k] - m * values[i] == b * fields[i],
                "signed majorant both incident equations and seam",
            )
        if all(v / t < max(xs) for v, t in zip(values, q)):
            out = {
                "name": row["name"],
                "source": e,
                "target": row["target"],
                "m": m,
                "b": b,
                "height": h,
                "precision": precision,
                "delta": str(delta),
                "coefficients": list(map(str, rounded)),
                "forcing": list(map(str, fields)),
                "states": list(map(str, values)),
                "upper_bounds": list(map(str, [v / t for v, t in zip(values, q)])),
                "negative_coefficients": sum(w < 0 for w in rounded),
                "largest_bound": str(max(v / t for v, t in zip(values, q))),
            }
            print(
                row["name"],
                "precision",
                precision,
                "negative",
                out["negative_coefficients"],
                "largest_bound",
                out["largest_bound"],
                "M",
                max(xs),
                flush=True,
            )
            return out
    return {"name": row["name"], "stop": "precision_cap"}


def main():
    src = json.loads((OUTPUT_DIR / "positive_majorants.json").read_text())
    out = [test(r) for r in src]
    (OUTPUT_DIR / "signed_majorants.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
