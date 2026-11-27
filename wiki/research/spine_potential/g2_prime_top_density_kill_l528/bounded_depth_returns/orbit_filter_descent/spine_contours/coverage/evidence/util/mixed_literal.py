"""Independent ordinary-integer checks for the mixed affine certificates.

Use CRT representatives not restricted to powers of two, and normalize
literal endpoints afresh.  Recompute source joining clocks from each edge.
No bounded search miss is promoted to a theorem.
"""

from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def valuation(x, p):
    if not x:
        raise RuntimeError("x")
    z = 0
    while x % p == 0:
        x //= p
        z += 1
    return z


def T(x, q=3, c=1):
    return (q * x + c) // 2 if x % 2 else x // 2


def psi(x):
    if not x > 0:
        raise RuntimeError("x > 0")
    y = x + 1
    a, b = (valuation(y, 2), valuation(y, 3))
    return (y // (2**a * 3**b), a + b)


def advance(x, t, q=3, c=1):
    for _ in range(t):
        x = T(x, q, c)
    return x


def check_certificate(row, B):
    n = 4 * B - 5
    U, D = (B - 1, 2)
    if not psi(n) == (U, D):
        raise RuntimeError("psi(n) == (U, D)")
    W, E = (U, D)
    alpha = beta = 0
    peak = U
    route = []
    for kind, h, v in row["path"]:
        original = 2**E * W - 1
        if kind == "I":
            port = advance(original, h)
            new = psi(2 * port)
            a, b = (new[1] + 1, h)
            actual_v = new[1]
        else:
            port = advance(original, E + 1)
            new = psi(port)
            a, b = (valuation(port + 1, 3), E + 1)
            if not valuation(port + 1, 2) == h:
                raise RuntimeError("valuation(port + 1, 2) == h")
            actual_v = a
        if not (actual_v == v if v >= 0 else actual_v >= -v - 1):
            raise RuntimeError("actual_v == v if v >= 0 else actual_v >= -v - 1")
        z = 2 ** new[1] * new[0] - 1
        if not advance(z, a) == advance(original, b):
            raise RuntimeError("advance(z, a) == advance(original, b)")
        alpha, beta = (a + max(alpha - b, 0), beta + max(b - alpha, 0))
        W, E = new
        peak = max(peak, W)
        route.append((W, E))
    m = 2**E * W - 1
    if not (W < U and m > 0):
        raise RuntimeError("W < U and m > 0")
    if not advance(m, alpha) == advance(n, beta):
        raise RuntimeError("advance(m, alpha) == advance(n, beta)")
    F(W, B)
    if row["exact_terminal_valuation"]:
        if not W == F(row["leading"]) * B - F(row["negative_center"]):
            raise RuntimeError("W == F(row['leading']) * B - F(row['negative_center'])")
    elif not W <= F(row["leading"]) * B - F(row["negative_center"]):
        raise RuntimeError("W <= F(row['leading']) * B - F(row['negative_center'])")
    return {
        "n": n,
        "m": m,
        "core": W,
        "depth": E,
        "source_steps": alpha,
        "attachment": beta,
        "peak": peak,
        "native_signed_join": advance(m, alpha, 3, -1) == advance(n, beta, 3, -1),
        "native_quinary_join": advance(m, alpha, 5, 1) == advance(n, beta, 5, 1),
    }


def literal_shadow_accounting(N):
    B = 2 ** (3 * N - 2)
    U = B - 1
    n = 4 * B - 5
    x = n
    rows = []
    for j in range(N):
        W = 2 ** (3 * (N - j) - 2) * 9**j - 1
        if not psi(x) == (W, 2):
            raise RuntimeError("psi(x) == (W, 2)")
        if not W + 1 == F(9, 8) ** j * B:
            raise RuntimeError("W + 1 == F(9, 8) ** j * B")
        if j:
            top = 8 * W - 1
            if not valuation(top, 3) == 2:
                raise RuntimeError("valuation(top, 3) == 2")
            if not top // 9 == rows[-1]["core"]:
                raise RuntimeError("top // 9 == rows[-1]['core']")
        rows.append({"j": j, "core": W, "first_side": 12 * W - 1})
        x = advance(x, 3)
    if not x == 9**N - 5:
        raise RuntimeError("x == 9 ** N - 5")
    return {
        "N": N,
        "returns": N - 1,
        "last_core": rows[-1]["core"],
        "credit": str(F(9, 8) ** (N - 1)),
        "first_side": 12 * U - 1,
    }
