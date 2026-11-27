"""Exact checks of unchanged-source affine-window transport.

Small finite prefixes verify the identities in the proof. Every path below
uses one original source constructed once, and retains it across the window.
No finite panel is used as a proof of the infinite exclusions.
"""

from fractions import Fraction as F
from math import gcd

from .common import require as check
from .structured import gaussian, literal, valuation, wy

C = 16679
LAMBDA = F(127, 80)


def wx(k):
    return "EOEEE" + "E" + "O" * (k - 6) + "E" + "EEOEOEO" + "EOO"


def source(code):
    """One positive source, including the original ternary entry condition."""
    A, B, D = 1, 0, 1
    for k in code:
        A, B, D = 3**k * A, 3**k * B + C * 2**k * D, 2 ** (k + 11) * D
    z2 = (-B * pow(A, -1, D)) % D
    m3 = 3**15
    z3 = 3**14 + 7
    z = z2 + D * ((z3 - z2) * pow(D, -1, m3) % m3)
    if z <= 7:
        z += D * m3
    v = (z - 7) // 3**14
    check(
        v > 0 and gcd(v, 6) == 1 and z == 3**14 * v + 7, "original source factorization"
    )
    return z, 2**15 * v


def run_path(code, full_words=True):
    z0, R = source(code)
    v = R // 2**15
    check(literal(R - 1, "O" * 15)[0] == 3 * (z0 - 8) + 2, "original upper entry")
    check(literal(2**14 * v - 1, "O" * 14)[0] == z0 - 8, "original lower entry")
    check(z0 + 100 < 256 * R, "unchanged original rank conversion")
    zs = [z0]
    K = 0
    for i, k in enumerate(code):
        z = zs[-1]
        num = 3**k * z + C * 2**k
        check(num % 2 ** (k + 11) == 0, "exact binary divisibility")
        zn = num // 2 ** (k + 11)
        check(valuation(z) == k, "center is actual binary valuation")
        check((3 ** (k - 6) * (z // 2**k) - 1025) % 2048 == 0, "literal word guard")
        check(
            valuation(2**11 * zn - C, 3) == k + valuation(z, 3),
            "coupled ternary condition",
        )
        check(z % 3 != 0 and zn % 3 != 0, "ternary unit retained")
        check(zn > z > 8, "positive expanding phase")
        if full_words:
            check(literal(z - 8, wy(k))[0] == zn - 8, "literal lower word")
            check(
                literal(3 * (z - 8) + 2, wx(k))[0] == 3 * (zn - 8) + 2,
                "literal upper word",
            )
        K += k
        # Exact integer form of Z_i+1 < A_i (Z_0+100).
        check(
            (zn + 1) * 2 ** (K + 11 * (i + 1)) < 3**K * (z0 + 100),
            "same-source growth envelope",
        )
        zs.append(zn)
    return z0, R, zs


def delta(b, d, r):
    D = (13 * r * r - r) // 2
    V = d * (21 * r * r + 3 * r) // 2 + (b + 11) * (5 * r + 1)
    return F(V) - LAMBDA * (d * D + 3 * b * r)


def exact_height_check(z, exponent):
    exponent = F(exponent)
    if exponent <= 0:
        return z > 0
    return z**exponent.denominator > 2**exponent.numerator


def check_window(code, t, b, d, r, full_words=True, forms=True):
    L = 5 * r + 1
    check(code[t : t + L] == [b + d * i for i in range(L)], "specified affine window")
    z0, R, zs = run_path(code, full_words)
    K = sum(code[:t])
    margin = delta(b, d, r)
    source_lower = margin - 30 - (LAMBDA - 1) * K + 11 * t
    check(
        exact_height_check(z0 + 100, source_lower),
        "same-source window height lower bound",
    )
    check(
        exact_height_check(R, source_lower - 8), "same-original-rank height lower bound"
    )
    if forms:
        m, n = 3 * r, 2 * r
        q, u = F(2, 3) ** d, 2**11 * F(2, 3) ** b
        gb = gaussian(n, q)
        Q = [(-1) ** j * gb[j] * q ** (j * m) for j in range(n + 1)]
        coeff = [
            sum(
                (
                    Q[j] * q ** ((i - j) * (i - j - 1) // 2)
                    for j in range(min(n, i) + 1)
                ),
                F(0),
            )
            for i in range(m + 1)
        ]
        qv = sum((Q[j] * u**j for j in range(n + 1)), F(0))
        pv = sum((coeff[i] * u**i for i in range(m + 1)), F(0))
        D = (13 * r * r - r) // 2
        V = d * (21 * r * r + 3 * r) // 2 + (b + 11) * (5 * r + 1)
        clearing = 3 ** (d * D + b * m)
        J = clearing * ((C - 2048 * zs[t]) * qv - C * pv)
        check(J.denominator == 1 and J != 0, "integer form at the actual later entry")
        check(valuation(J) == V, "exact valuation at the later entry")
        check(abs(J) < 2**30 * (zs[t] + 1) * clearing, "form real height bound")
    return {
        "t": t,
        "b": b,
        "d": d,
        "r": r,
        "L": L,
        "source_R_bits": R.bit_length(),
        "entry_Z_bits": zs[t].bit_length(),
        "previous_K": K,
        "source_log2_lower": str(source_lower),
        "rank_log2_lower": str(source_lower - 8),
    }


def run_suite():
    check(3**80 < 2**127, "certified logarithm bound")
    a19 = F(3**19, 2**30)
    check(a19 > 1 and F(C, 2048) / (a19 - 1) < 99, "uniform positive growth intercept")
    # The common-even-denominator leading degree ratio is <4/3 for all m,s>0.
    for s in range(1, 25):
        for m in range(2 * s, 7 * s + 1):
            check(
                4 * (m * m + 2 * s * s) - 3 * (m * m + 2 * m * s - s * s)
                == (m - 3 * s) ** 2 + 2 * s * s,
                "common even degree ratio identity",
            )
    # Independent parameter checks of the formal phase-preserving operator.
    for d in [1, 2]:
        q = F(2, 3) ** d
        c = F(2, 3)
        for s in range(1, 6):
            for m in [2 * s, 2 * s + 1, 3 * s, 4 * s]:
                gb = gaussian(s, q * q)
                Q = [(-1) ** j * gb[j] * q ** (j * (2 * m - j)) for j in range(s + 1)]
                D = (m * m - m + 2 * s * s + 2 * s) // 2
                for t in range(m + 2 * s + 5):
                    actual = sum(
                        (
                            Q[j] * q ** ((t - 2 * j) * (t - 2 * j - 1) // 2)
                            for j in range(min(s, t // 2) + 1)
                        ),
                        F(0),
                    )
                    if t >= 2 * s:
                        expected = q ** (t * (t - 1) // 2)
                        for j in range(s):
                            expected *= 1 - q ** (2 * (m + 1 - t + j))
                        check(actual == expected, "common even product identity")
                    if t <= m:
                        for j in range(min(s, t // 2) + 1):
                            degree = (
                                j * (2 * m - j)
                                + 2 * j * (s - j)
                                + (t - 2 * j) * (t - 2 * j - 1) // 2
                            )
                            check(degree <= D, "common even denominator degree")
                    if t >= m + s + 1:
                        E = t * (t - 1) // 2 + 2 * s * (m + 1 - t) + s * (s - 1)
                        actual *= c if t % 2 else 1
                        check(
                            valuation(actual) == d * E + (1 if t % 2 else 0),
                            "common even exact tail valuation",
                        )
    # Polynomial identity for a clean window of length 5t+1 after t macros.
    for b in [19, 20, 50, 300]:
        for d in [1, 2, 7]:
            for e in [0, 1, 9]:
                for t in [1, 2, 7, 49]:
                    prior_upper = (b + e) * t + d * t * (t - 1) // 2
                    rhs = (
                        delta(b + d * t, d, t)
                        - 30
                        - (LAMBDA - 1) * prior_upper
                        + 11 * t
                    )
                    poly = (
                        F(d * t * t, 8)
                        + (F(287 * d - 28 * b - 47 * e, 80) + 66) * t
                        + b
                        - 19
                    )
                    check(rhs == poly, "sparse-defect quadratic bound")
    records = []
    prefix = [20, 45, 19, 32, 21, 29, 28, 44]
    for r in range(1, 5):
        code = prefix + [50 + 3 * i for i in range(5 * r + 1)]
        records.append(check_window(code, len(prefix), 50, 3, r))
    # The specified periodically perturbed code does not acquire a long clean
    # affine phase merely by moving its starting point.
    periodic = [20 + i + (-1) ** i for i in range(100)]
    check(
        all(
            periodic[t : t + 6] != [periodic[t] + d * i for i in range(6)]
            for t in range(94)
            for d in range(1, 8)
        ),
        "period-two perturbation survives affine-window supplier",
    )
    # Sparse defects at 7^j: one source per entire finite code, no window reset.
    for t in [7, 49]:
        L = 5 * t + 1
        powers = set()
        power = 1
        while power <= t + L:
            powers.add(power)
            power *= 7
        code = [20 + i + (1 if i + 1 in powers else 0) for i in range(t + L)]
        rec = check_window(code, t, 20 + t, 1, t, full_words=t == 7, forms=t == 7)
        coarse = F(t * t, 8) + 62 * t + 1
        check(
            exact_height_check(source(code)[0] + 100, coarse),
            "sparse defect simplified bound",
        )
        rec["sparse_defect_log2_lower"] = str(coarse)
        records.append(rec)
    return {"windows": records}
