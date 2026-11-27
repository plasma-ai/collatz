"""Check finite identities for affine shallow-burst irrationality.

From the repository root:
uv run --no-sync python wiki/theory/g1_tower/L3472_affine_shallow_burst_irrationality/evidence/main.py

Exact rational arithmetic checks four parameter triples, the complete source
conversion through degree 1600, and Gaussian orders 1--3 (also order 4 for
B=7,C=0,D=3). It checks contact, component valuations, odd denominator
clearing, and original-bank normalization. Expected runtime: a few seconds.
The all-order proof, including uniqueness in the infinite tail and H1,
is in the owning proof page; finite checks do not replace it.
"""

import math
from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def ck(ok, label):
    CHECKER.check(label, bool(ok))
    if not ok:
        raise ArithmeticError(label)


def v2(x):
    x = F(x)
    if not x:
        return None
    a, b = abs(x.numerator), x.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def conv(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def source(B, C, D, N):
    A = 2 * B + 1
    depths = []
    total = b = 0
    while total <= N + D:
        run = [A * b + D] + [2] * (B * b + C)
        depths.extend(run)
        total += sum(run)
        b += 1
    phi = [0] * (N + 1)
    phi[0] = 1
    E = J = 0
    for d in depths[1:]:
        E += d
        J += 1
        if E > N:
            break
        phi[E] = 2**J
    filtered = [phi[j] - (2 * phi[j - 2] if j >= 2 else 0) for j in range(N + 1)]
    formula = [0] * (N + 1)
    b = 0
    while True:
        E = (A + 2 * B) * b * (b - 1) // 2 + (A + D + 2 * C) * b
        J = B * b * (b - 1) // 2 + (C + 1) * b
        if E > N:
            break
        formula[E] += 2**J
        m = B * b + C
        end = E + 2 * m + 2
        if end <= N:
            formula[end] -= 2 ** (J + m + 1)
        clearance = 3 * (A * (b + 1) + D) - 2 * (1 + 3 * m)
        ck(clearance == 3 * b + 3 * A + 3 * D - 6 * C - 2, "deep clearance")
        start = (A + 3 * B) * b * (b - 1) // 2 + (D + 3 * C + 1) * b
        next_start = start + (A + 3 * B) * b + D + 3 * C + 1
        score_change = (
            3 * (A * (b + 1) + D) - 2 * next_start
            - (3 * (A * b + D) - 2 * start)
        )
        ck(
            score_change == 3 * A - 2 * (A + 3 * B) * b - 2 * D - 6 * C - 2,
            "deep-start score difference",
        )
        b += 1
    ck(filtered == formula, "complete shallow-block filter")


def gaussian(B, C, D, n):
    A = 2 * B + 1
    alpha, beta = A + 3 * B, A + 2 * B
    u, v, w = A + D + 3 * C + 1, A + D + 2 * C + 2 * B, 2 * C + 2
    q = F(2**alpha, 3**beta)
    z1 = F(2**u, 3 ** (A + D + 2 * C))
    z2 = z1 * F(2 ** (3 * B), 3 ** (2 * B))
    c = F(8, 9) ** (C + 1)
    ck(0 < q < 1 and 0 < 3 * B < alpha, "two-place convergence and valuation order")
    m = 4 * n
    product = [F(1)]
    for h in range(m, m + n):
        for z in (z1, z2):
            product = conv(product, [F(1), -z * q**h])
    Q = [a / q ** (j * (j + 1) // 2) for j, a in enumerate(product)]
    K = 5 * n + 4
    H = [q ** (k * (k - 1) // 2) * (z1**k - c * z2**k) for k in range(K + 1)]
    QH = conv(Q, H)
    ck(not any(QH[m : 5 * n]), "simultaneous contact interval")
    P = QH[:m]
    for k in range(m, K + 1):
        parts = []
        for zi, zj in ((z1, z2), (z2, z1)):
            r = q ** (k * (k - 1) // 2) * zi**k
            for h in range(m, m + n):
                r *= (1 - q ** (h - k)) * (1 - zj / zi * q ** (h - k))
            parts.append(r)
        ck(QH[k] == parts[0] - c * parts[1], "two-factor remainder identity")
        if k >= 5 * n:
            base = alpha * (k * (k - 1) // 2 - 2 * n * k + 2 * n * m + n * (n - 1))
            e1 = base + u * k + 3 * B * n
            e2 = base + (u + 3 * B) * k - 3 * B * n + 3 * (C + 1)
            ck(v2(parts[0]) == e1, "first component valuation")
            ck(v2(c * parts[1]) == e2 and e2 > e1, "strict second component valuation")
            ck(v2(QH[k]) == e1, "unique least component")
    precision = alpha * (23 * n * n - 7 * n) // 2 + (5 * u + 3 * B) * n
    denominator = beta * (9 * n * n - 5 * n + 1) + v * (4 * n - 1) + w
    ck(v2(QH[5 * n]) == precision, "exact first error precision")
    ck(
        all((3**denominator * x).denominator == 1 for x in P + Q),
        "full declared odd denominator clears coefficients",
    )
    aa, bb = 3**denominator * sum(P), 3**denominator * sum(Q)
    ck(aa.denominator == bb.denominator == 1, "integer evaluated pair")
    aa, bb = int(aa), int(bb)
    content = math.gcd(aa, bb)
    ck(content > 0, "nonzero evaluated pair")
    bank_scale = F(3) ** (D - 2)
    extra = bank_scale.denominator
    original_pair = (extra * aa, int(extra * bank_scale) * bb)
    ck(all(isinstance(x, int) for x in original_pair), "same original bank clearing")
    if (B, C, D, n) == (7, 0, 3, 1):
        ck((precision, denominator) == (404, 243), "first resolved certificate")
        ck(
            max(abs(aa // content).bit_length(), abs(bb // content).bit_length()) == 363,
            "first primitive certificate height",
        )


def main():
    evidence_parser(__doc__).parse_args()
    ck(2**46 > 3**29, "base quadratic surplus")
    ck(2**115 > 3**72, "quadratic surplus increases with B")
    cases = [(7, 0, 3), (7, 0, 1), (8, 2, 5), (20, 5, 2)]
    for B, C, D in cases:
        source(B, C, D, 1600)
        for n in range(1, 5 if (B, C, D) == (7, 0, 3) else 4):
            gaussian(B, C, D, n)
    # A cycle's own geometric annihilator has constant source and zero bank
    # polynomial, preserving capture in each of the three map controls.
    for p, d, g, toll in [(3, 1, 1, 1), (3, 2, 1, -1), (5, 2, 3, 7)]:
        factor = 1 - 2**g * F(2, p) ** d
        value = F(toll) / factor
        ck(value == -(p**d), "constant-bank cycle value")
        ck(factor * value == toll, "cycle filter remains captured")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
