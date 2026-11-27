"""Exact replay of the composite-edge dominance witnesses (no optimizer).

For each witness: rebuild the literal path n -> ... -> m from (u, k, halvings),
recompute the matched local data, every complete-window count for widths
1..W at every height, the explicit symmetric-hull weights for the signed
height peaks, and the exact Gram differences. Any failure raises.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
MODEL = (
    ROOT
    / "wiki/theory/models_computation/L9883_local_feature_circulation/evidence/util/model.py"
)
spec = importlib.util.spec_from_file_location("reserve_model", MODEL)
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)
require = model.require


def v3(x: int) -> int:
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c


def local(x: int) -> tuple:
    q, _, b0, b1, b10 = model.observations(x)[0]
    return (q, b0, b1, b10, model.valuation(x + 2), v3(x + 1), x % 3)


def table(x: int, w: int) -> list[list[int]]:
    """N^w_(h,s)(x): complete windows of floor(x/3^b), height h from the top (h>=1)."""
    rows = [[0] * (2**w) for _ in range(x.bit_length() + 1)]
    while x:
        word = bin(x)[2:]
        for h in range(1, len(word) - w + 2):
            rows[h][int(word[h - 1 : h - 1 + w], 2)] += 1
        x //= 3
    return rows


def literal_path(u: int, k: int, halvings: int) -> tuple[int, int]:
    n = (u << (k + 1)) - 2
    x = n
    require(x > 1 and x % 3 and x % 2 == 0, "even source")
    x //= 2
    for _ in range(k):
        require(x > 1 and x % 3 and x % 2 == 1, "odd interior guard")
        x = (3 * x + 1) // 2
    require(x == 3**k * u - 1, "odd-run exit identity")
    for _ in range(halvings):
        require(x > 1 and x % 3 and x % 2 == 0, "even interior guard")
        x //= 2
    require(x > 1 and x % 3 and x % 2 == 0, "even target")
    return n, x


def psd(matrix: list[list[int]]) -> bool:
    a = [[Fraction(v) for v in row] for row in matrix]
    size = len(a)
    for i in range(size):
        if a[i][i] < 0:
            return False
        if a[i][i] == 0:
            if any(a[i][j] != 0 for j in range(i + 1, size)):
                return False
            continue
        for r in range(i + 1, size):
            f = a[r][i] / a[i][i]
            for c in range(i, size):
                a[r][c] -= f * a[i][c]
    return True


def gram(t: list[list[int]], w: int, p: int) -> list[list[int]]:
    d = 2**w
    g = [[0] * d for _ in range(d)]
    for h in range(2, len(t)):
        for a in range(d):
            if t[h][a]:
                for b in range(d):
                    g[a][b] += h**p * t[h][a] * t[h][b]
    return g


def band_gram(t: list[list[int]], band: int, p: int) -> list[list[int]]:
    """Gram of width-one count bands (N_h,...,N_(h+band-1)), h>=2, weight h^p."""
    d = 2 * band
    g = [[0] * d for _ in range(d)]
    for h in range(2, len(t)):
        vec = []
        for j in range(band):
            vec += t[h + j] if h + j < len(t) else [0, 0]
        for a in range(d):
            if vec[a]:
                for b in range(d):
                    g[a][b] += h**p * vec[a] * vec[b]
    return g


def check(w_: dict) -> dict:
    n, m = literal_path(w_["u"], w_["k"], w_["halvings"])
    require(
        local(n)[: len(w_["matched"])] == local(m)[: len(w_["matched"])],
        "matched local data",
    )
    require(m.bit_length() > n.bit_length(), "binary length increases")
    if w_.get("depth"):
        require((m - n) % 2 ** w_["depth"] == 0, "equal residues modulo 2^depth")
    report = {
        "k": w_["k"],
        "Hn": n.bit_length(),
        "Hm": m.bit_length(),
        "steps": w_["k"] + 1 + w_["halvings"],
        "local": local(n)[: len(w_["matched"])],
        "depth": w_.get("depth", 0),
    }
    for w in range(1, w_["W"] + 1):
        tn, tm = table(n, w), table(m, w)
        for h in range(len(tn)):
            for s in range(2**w):
                require(
                    tn[h][s] <= (tm[h][s] if h < len(tm) else 0),
                    f"count dominance w={w} h={h} s={s}",
                )
        for p in (0, 1, 2):
            gn, gm = gram(tn, w, p), gram(tm, w, p)
            require(
                psd([[gm[a][b] - gn[a][b] for b in range(2**w)] for a in range(2**w)]),
                f"Gram w={w} p={p}",
            )
    if w_.get("band1"):
        tn, tm = table(n, 1), table(m, 1)
        for band in range(2, w_["band1"] + 1):
            for p in (0, 1):
                gn, gm = band_gram(tn, band, p), band_gram(tm, band, p)
                size = len(gm)
                require(
                    psd(
                        [
                            [gm[a][b] - gn[a][b] for b in range(size)]
                            for a in range(size)
                        ]
                    ),
                    f"band Gram {band} p={p}",
                )
        report["band1"] = w_["band1"]
    for key, certs in w_.get("hull", {}).items():
        w, p = map(int, key.split(","))
        tn, tm = table(n, w), table(m, w)
        heights = {h for h in range(2, len(tn)) if any(tn[h])}
        require(
            {c[0] for c in certs} == heights,
            f"hull certificate covers every height w={w} p={p}",
        )
        for h, terms in certs:
            total = [Fraction(0)] * (2**w)
            mass = Fraction(0)
            for hp, sign, rho, lam in terms:
                rho, lam = Fraction(rho), Fraction(lam)
                require(
                    lam >= 0 and rho >= 0 and 2 <= hp < len(tm) and sign in (1, -1),
                    "hull term",
                )
                require(rho == 1 if p == 0 else rho * rho * h <= hp, "height weight")
                mass += lam
                for c in range(2**w):
                    total[c] += sign * lam * rho * tm[hp][c]
            require(
                mass <= 1 and total == [Fraction(v) for v in tn[h]],
                f"hull combination w={w} p={p} h={h}",
            )
        report[f"hull{w}{p}"] = len(certs)
    return report
