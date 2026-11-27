"""Source-aligned support: exact kernels, paid evaluations, unchanged sources.

LLL is a witness finder. The HNF kernel is saturated; no assertion that LLL
finds any shortest vector or optimal escaping coefficient.
"""

import json
from pathlib import Path

from flint import fmpz_mat
from util import boundary
from util.boundary import require

from .nonlinear import digits, series_powers

EVID = Path(__file__).resolve().parent.parent
ROOT = boundary.ROOT
BASE = boundary.BASE
HERE = EVID / "output" / "auxiliaries"


def support(m, o, nu, ratio=(3, 5), band_factor=(5, 2)):
    I = (ratio[0] * m + ratio[1] - 1) // ratio[1]
    width = (band_factor[0] * nu + band_factor[1] - 1) // band_factor[1]
    low, high = (-width // 2, width - width // 2)
    K = (o * I + high) // nu
    mons = [
        (i, j)
        for i in range(I + 1)
        for j in range(K + 1)
        if low <= nu * j - o * i <= high
    ]
    return mons


def kernel(series, mons):
    m = len(series)
    fs = series_powers(series, max((j for i, j in mons)))
    rows = [[0] * i + fs[j][: m - i] for i, j in mons]
    mat = fmpz_mat(rows)
    H, U = mat.hnf(transform=True)
    require(H == U * mat, "H == U * mat")
    require(abs(int(U.det())) == 1, "abs(int(U.det())) == 1")
    ker = [
        [int(U[r, c]) for c in range(U.ncols())]
        for r in range(H.nrows())
        if all((H[r, c] == 0 for c in range(H.ncols())))
    ]
    if not ker:
        return []
    reduced = fmpz_mat(ker).lll()
    require(
        reduced * mat == fmpz_mat(reduced.nrows(), m),
        "reduced * mat == fmpz_mat(reduced.nrows(), m)",
    )
    return [
        [int(reduced[r, c]) for c in range(reduced.ncols())]
        for r in range(reduced.nrows())
    ]


def study(name, code, o, t, nu, c0, D=0, E=1):
    a, b = (3**o, 2**t)
    m = len(code)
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
    Lmin = min((nu * j - o * i for i, j in mons))
    vals = [(-c0) ** j * b**i * 3 ** (nu * j - o * i - Lmin) for i, j in mons]
    answer = []
    for row in rows:
        J = sum((c * v for c, v in zip(row, vals)))
        paid = sum((abs(c * v) for c, v in zip(row, vals)))
        require(J % mod == 0, "J % mod == 0")
        require(abs(J) <= paid, "abs(J) <= paid")
        if J:
            require(paid >= mod, "paid >= mod")
        answer.append(
            {
                "coefficients": row,
                "l1": sum(map(abs, row)),
                "paid": paid,
                "J": J,
                "below_threshold": paid < mod,
            }
        )
    answer.sort(key=lambda r: r["l1"])
    rec = {
        "name": name,
        "m": m,
        "o": o,
        "t": t,
        "nu": nu,
        "c0": c0,
        "D": D,
        "E": E,
        "code": code,
        "monomials": mons,
        "Lmin": Lmin,
        "rows": answer,
        "dimension": len(answer),
        "zero_rows": sum((r["J"] == 0 for r in answer)),
        "short_rows": sum((r["below_threshold"] for r in answer)),
        "first_escaping_l1": next((r["l1"] for r in answer if r["J"]), None),
        "min_paid_bits": min((r["paid"].bit_length() for r in answer), default=None),
        "max_l1_bits": max((r["l1"].bit_length() for r in answer), default=None),
    }
    return rec


def main():
    out = []
    for nu in (5, 11, 23):
        code, states, full = digits(3 ** (nu - 1), 3, 2, 160)
        require(full, "full")
        for m in (40, 80, 120):
            out.append(study("T1_exact_power", code[:m], 1, 1, nu, 1))
    code, states, full = digits(9264, 9, 4, 20)
    require(len(code) == 19 and (not full), "len(code) == 19 and (not full)")
    out.append(study("sparse_original_source", code, 2, 2, 2, 9264))
    (HERE / "diagonal_support.json").write_text(json.dumps(out, indent=2) + "\n")
