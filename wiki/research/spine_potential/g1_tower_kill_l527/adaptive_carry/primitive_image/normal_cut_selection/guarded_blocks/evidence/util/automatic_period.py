"""Automatic period: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from math import gcd, log2
import json

HERE = OUT
from period_products import word_data, tm, cs, v2
from flint import fmpz_poly as Poly


def certificate(k):
    word, anc = word_data(10000)
    I = L = 1 << k
    O, E, d, _ = anc[I]
    T = O + E
    V = [b for i in range(I, I + L) for b in [1] * d + [0] * (1 + tm(i))]
    prefix = word[:T]
    ideal = prefix + V * 20
    agreement = next((t for t, (a, b) in enumerate(zip(word, ideal)) if a != b))
    p = sum(V)
    e = len(V) - p
    P = Poly([1] + [0] * (p - 1) + [-(1 << e)])
    n0 = O + p
    f = cs.word_coefficients(ideal, n0 + 1)
    FP = P * Poly([f.get(j, 0) for j in range(n0 + 1)])
    B = Poly([int(FP[j]) for j in range(n0 + 1)])
    R = P.gcd(B)
    P = P // R
    B = B // R
    _require(
        P * R == Poly([1] + [0] * (p - 1) + [-(1 << e)]),
        "P * R == Poly([1] + [0] * (p - 1) + [-(1 << e)])",
    )
    n = max(P.degree(), B.degree())
    w = [(1 << j) * 3 ** (n - j) for j in range(n + 1)]
    a = sum((int(P[j]) * w[j] for j in range(n + 1)))
    b = a + sum((int(B[j]) * w[j] for j in range(n + 1)))
    cost = sum((abs(int(P[j])) * w[j] for j in range(n + 1)))
    content = gcd(a, b)
    _require(
        a & 1 and content & 1 and (a * b > 0), "a & 1 and content & 1 and (a * b > 0)"
    )
    a //= content
    b //= content
    prec = 4 * n + 1024
    _require(len(word) > prec, "len(word) > prec")
    rho = cs.word_source(word, prec)
    value = (a * rho + b) % (1 << prec)
    _require(value and v2(value) >= agreement, "value and v2(value) >= agreement")
    return dict(
        k=k,
        anchor=I,
        runs=L,
        depth=d,
        prefix_odd=O,
        prefix_even=E,
        unreduced_degree=p,
        cancelled_degree=R.degree(),
        P_degree=P.degree(),
        n=n,
        agreement=agreement,
        valuation=v2(value),
        pair=[hex(a), hex(b)],
        content=hex(content),
        cost=[hex(cost), hex(content)],
        gain_bits=v2(value) - log2(cost) + log2(content),
        P=[int(v) for v in P.coeffs()],
        B=[hex(int(v)) for v in B.coeffs()],
    )


def run():
    rows = []
    for k in (3, 4, 5, 6, 7):
        r = certificate(k)
        rows.append(r)
        print(
            {
                v: r[v]
                for v in (
                    "k",
                    "prefix_odd",
                    "cancelled_degree",
                    "P_degree",
                    "n",
                    "agreement",
                    "valuation",
                    "gain_bits",
                )
            },
            flush=True,
        )
    (HERE / "automatic_period.json").write_text(json.dumps(rows, indent=2) + "\n")
