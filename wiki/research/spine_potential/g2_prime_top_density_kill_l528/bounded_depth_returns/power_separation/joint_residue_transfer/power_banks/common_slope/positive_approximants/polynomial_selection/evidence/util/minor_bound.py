"""Cramer's explicit two-row supplier and its fully paid limitation."""

import json
from itertools import combinations
from pathlib import Path

from flint import fmpz_mat
from util import boundary, module
from util.boundary import require

from .nonlinear import digits, ev

EVID = Path(__file__).resolve().parent.parent
ROOT = boundary.ROOT
BASE = boundary.BASE
HERE = EVID / "output" / "auxiliaries"


def check(name, code, m):
    h = m // 2
    _, degrees, _, _ = module.build(tuple(code[:m]))
    if degrees != [h, h]:
        return None
    matrix = [[code[k - j] for j in range(h + 1)] for k in range(h + 1, m)]
    piv = None
    for cols in combinations(range(h + 1), h - 1):
        small = [[row[j] for j in cols] for row in matrix]
        det = int(fmpz_mat(small).det())
        if det:
            piv = cols
            break
    require(piv is not None, "piv is not None")
    rows = []
    minor_values = [det]
    for free in (j for j in range(h + 1) if j not in piv):
        B = [0] * (h + 1)
        B[free] = det
        for i, col in enumerate(piv):
            repl = [row[:] for row in small]
            for r in range(h - 1):
                repl[r][i] = matrix[r][free]
            minor = int(fmpz_mat(repl).det())
            minor_values.append(minor)
            B[col] = -minor
        A = [sum((B[j] * code[k - j] for j in range(k + 1))) for k in range(h + 1)]
        for k in range(m):
            require(
                sum((B[j] * code[k - j] for j in range(min(k, h) + 1)))
                == (A[k] if k <= h else 0),
                "sum((B[j] * code[k - j] for j in range(min(k, h) + 1))) == (A[k] if k <= h else 0)",
            )
        rows.append([A, B])
    require(
        all((v * v * 2 ** (2 * h - 2) <= h**h for v in minor_values)),
        "all((v * v * 2 ** (2 * h - 2) <= h ** h for v in minor_values))",
    )
    C = max((sum(map(abs, p)) for row in rows for p in row))
    require(
        C * C * 2 ** (2 * h - 2) <= (h + 1) ** 4 * h**h,
        "C * C * 2 ** (2 * h - 2) <= (h + 1) ** 4 * h ** h",
    )
    for a, b in ((3, 2), (243, 128), (3125, 128)):
        vals = [(ev(A, a, b, h), ev(B, a, b, h)) for A, B in rows]
        require(int(fmpz_mat(vals).rank()) == 2, "int(fmpz_mat(vals).rank()) == 2")
    return {
        "name": name,
        "m": m,
        "h": h,
        "pivot_columns": piv,
        "det": det,
        "rows": rows,
        "C": C,
        "C_bits": C.bit_length(),
        "minor_values": minor_values,
    }


def main():
    t1, _, _ = digits(3**4, 3, 2, 32)
    data = json.loads((EVID / "assets/positive_pairs.json").read_text())[
        "fixed_sources"
    ]
    codes = [("T1_power_5", t1)] + [
        (r["name"], list(map(int, r["code"])))
        for r in data
        if r["alphabet"] == [[2, 3], [3, 2]] and r["name"] in ("Thue_Morse", "lcg_1")
    ]
    checks = [
        r
        for name, code in codes
        for m in (8, 16, 24, 32)
        if (r := check(name, code, m)) is not None
    ]
    band = {
        str(h): (h + 1) ** 4 * h**h <= 2 ** (14 * h - 2) for h in (8192, 16384, 32768)
    }
    require(
        band == {"8192": True, "16384": False, "32768": False},
        "band == {'8192': True, '16384': False, '32768': False}",
    )
    require(2**29 * 810 < 5000 * 1512 * 59049, "2 ** 29 * 810 < 5000 * 1512 * 59049")
    out = {
        "cramer_tests": checks,
        "hadamard_bound_le_8m": band,
        "strict_5000_gain_bound_integer_check": [2**29 * 810, 5000 * 1512 * 59049],
    }
    (HERE / "minor_bound.json").write_text(json.dumps(out, indent=2) + "\n")
