"""Exact first tests of nonlinear approximation; all sources stay fixed.

No assertion of LLL optimality or a general supplier.
"""

import json
from pathlib import Path

from flint import fmpz_mat
from util import boundary
from util.boundary import require

EVID = Path(__file__).resolve().parent.parent
ROOT = boundary.ROOT
BASE = boundary.BASE
HERE = EVID / "output" / "auxiliaries"


def digits(w0, a, b, cap, M=1):
    w, code, states = (w0, [], [w0])
    for _ in range(cap):
        choices = [e for e in (0, 1) if (a * w + M * e) % b == 0]
        if not choices:
            return (code, states, False)
        require(len(choices) == 1, "len(choices) == 1")
        e = choices[0]
        w = (a * w + M * e) // b
        code.append(e)
        states.append(w)
    return (code, states, True)


def conv(f, g, m):
    out = [0] * m
    for i, a in enumerate(f):
        for j, b in enumerate(g[: m - i]):
            out[i + j] += a * b
    return out


def series_powers(code, k):
    fs = [[1] + [0] * (len(code) - 1)]
    for _ in range(k):
        fs.append(conv(fs[-1], code, len(code)))
    return fs


def basis(code, d, k):
    m, width = (len(code), d + 1)
    fs = series_powers(code, k)
    scale = 10**100
    rows = []
    for j in range(1, k + 1):
        for i in range(width):
            low = [0] * width
            high = [0] * (m - width)
            for h in range(i, m):
                if h < width:
                    low[h] = -fs[j][h - i]
                else:
                    high[h - width] = fs[j][h - i]
            unit = [0] * (k * width)
            unit[(j - 1) * width + i] = 1
            rows.append(low + unit + [scale * h for h in high])
    mat = fmpz_mat(rows).lll()
    out = []
    for r in range(mat.nrows()):
        row = [int(mat[r, c]) for c in range(mat.ncols())]
        if not any(row[(k + 1) * width :]):
            ps = [row[j * width : (j + 1) * width] for j in range(k + 1)]
            coeffs = [
                sum(
                    (
                        ps[j][i] * fs[j][h - i]
                        for j in range(k + 1)
                        for i in range(width)
                        if 0 <= h - i < m
                    )
                )
                for h in range(m)
            ]
            require(not any(coeffs), "not any(coeffs)")
            out.append(ps)
    return out


def ev(poly, a, b, d):
    return sum((c * a ** (d - i) * b**i for i, c in enumerate(poly)))


def evaluate(ps, a, b, A0, M):
    d, k = (len(ps[0]) - 1, len(ps) - 1)
    return sum((ev(p, a, b, d) * (-A0) ** j * M ** (k - j) for j, p in enumerate(ps)))


def study(name, code, d, k, a, b, A0, M):
    m = len(code)
    rows = basis(code, d, k)
    residue = sum((e * b**j * pow(a, -j, b**m) for j, e in enumerate(code))) % b**m
    require((A0 + M * residue) % b**m == 0, "(A0 + M * residue) % b ** m == 0")
    checks = []
    for ps in rows:
        J = evaluate(ps, a, b, A0, M)
        require(J % b**m == 0, "J % b ** m == 0")
        C = max((sum((abs(c) for c in p)) for p in ps))
        upper = a**d * sum(
            (sum((abs(c) for c in p)) * A0**j * M ** (k - j) for j, p in enumerate(ps))
        )
        require(abs(J) <= upper, "abs(J) <= upper")
        if J:
            require(upper >= b**m, "upper >= b ** m")
        checks.append(
            {
                "C": C,
                "J": J,
                "upper": upper,
                "below_threshold": upper < b**m,
                "polynomials": ps,
            }
        )
    checks.sort(key=lambda r: r["C"])
    result = {
        "name": name,
        "m": m,
        "d": d,
        "k": k,
        "a": a,
        "b": b,
        "A0": A0,
        "M": M,
        "code": "".join(map(str, code)),
        "rows": checks,
        "short_rows": sum((r["below_threshold"] for r in checks)),
        "zero_rows": sum((r["J"] == 0 for r in checks)),
        "first_off_height": next((r["C"] for r in checks if r["J"]), None),
    }
    return result


def nonlinear_controls(code):
    m = len(code)
    require([e * e for e in code] == code, "[e * e for e in code] == code")
    square = conv(code, code, m)
    dilation = [code[j // 2] if j % 2 == 0 else 0 for j in range(m)]
    require(
        all(((square[j] - dilation[j]) % 2 == 0 for j in range(m))),
        "all(((square[j] - dilation[j]) % 2 == 0 for j in range(m)))",
    )
    return {
        "hadamard_identical": True,
        "frobenius_difference_first": next(
            (j for j in range(m) if square[j] != dilation[j]), None
        ),
        "frobenius_half": [(square[j] - dilation[j]) // 2 for j in range(min(m, 20))],
    }


def mixed_control(m):
    w = 1
    states = [w]
    slopes = []
    additions = []
    for j in range(m):
        a, b = (3, 2) if j % 2 == 0 else (9, 4)
        e = -a * w % b
        w = (a * w + e) // b
        states.append(w)
        slopes.append((a, b))
        additions.append(e)
    A = B = 1
    E = 0
    for (a, b), e in zip(slopes, additions):
        E = a * E + e * B
        A *= a
        B *= b
    require(B * states[-1] == A * states[0] + E, "B * states[-1] == A * states[0] + E")
    require(
        all((states[j + 1] > states[j] for j in range(m))),
        "all((states[j + 1] > states[j] for j in range(m)))",
    )
    return {
        "states": states,
        "slopes": slopes,
        "additions": additions,
        "A": A,
        "B": B,
        "E": E,
    }


def main():
    out = {"linear": [], "quadratic": []}
    code, states, full = digits(1, 3, 2, 160)
    require(
        full and states[:9] == [1, 2, 3, 5, 8, 12, 18, 27, 41],
        "full and states[:9] == [1, 2, 3, 5, 8, 12, 18, 27, 41]",
    )
    for m in (40, 80, 120):
        out["linear"].append(
            study("T1_shifted", code[:m], (55 * m + 99) // 100, 1, 3, 2, 3, 1)
        )
        out["quadratic"].append(
            study("T1_shifted", code[:m], (2 * m + 4) // 5, 2, 3, 2, 3, 1)
        )
    out["nonlinear_controls"] = nonlinear_controls(code)
    n, w0 = 19, 9264
    code4, states4, full = digits(w0, 9, 4, n + 1)
    require(len(code4) == n and (not full), "len(code4) == n and (not full)")
    out["sparse_source"] = {
        "w0": w0,
        "length": n,
        "states": states4,
        "code": code4,
        "first_forbidden_digit": -9 * states4[-1] % 4,
    }
    for m in sorted(set((max(4, n // 2), n))):
        out["quadratic"].append(
            study(
                "sparse_b4_fixed_source",
                code4[:m],
                (2 * m + 4) // 5,
                2,
                9,
                4,
                9 * w0,
                1,
            )
        )
    out["T1_at_4over9_first_failure"] = next(
        (
            m
            for m in range(1, 20)
            if (3 + sum((code[j] * 4**j * pow(9, -j, 4**m) for j in range(m)))) % 4**m
        )
    )
    out["mixed_complete"] = mixed_control(40)
    (HERE / "nonlinear.json").write_text(json.dumps(out, indent=2) + "\n")
