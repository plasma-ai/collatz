"""Local context certificates and ordinary lifts for the finite context witnesses.

The modular bounds use only affine contexts. A rational cycle is evaluated
after those certificates have been computed. Real height is explicitly
conditional on the minimum lying in a stated interval.
"""

from fractions import Fraction as F
from math import gcd, lcm
from itertools import combinations
from collections import Counter
import json
from arithmetic import cycle, det, N, v
from minor_windows import L2171, bareiss
from directional_series import past, future
from context_cofactors import block_data, primitive_cofactor
from unequal_cofactors import minimum_affine


def certificate(rows, coeff, b, ell, cap, name, h, lag, future_parity=False):
    w = L2171
    K = len(w)
    D, S, x = cycle(w)
    q = x[0].denominator
    imin, ab = minimum_affine(w, x)
    positions = [(i - imin) % K for i in rows]
    positions = [i - K if i > K // 2 else i for i in positions]
    p3 = [past(w, i, ell) for i in rows]
    prefix3 = sum((a * t[0] for a, t in zip(coeff, p3)))
    if v(prefix3.numerator, 3) < ell:
        raise RuntimeError("3-adic prefix certificate failed")
    lengths2 = []
    p2 = []
    for i, a in zip(rows, coeff):
        length = weight = 0
        while weight + v(a, 2) < b - int(future_parity):
            weight += w[(i + length) % K]
            length += 1
        lengths2.append(length)
        p2.append(future(w, i, length, offset=1))
    prefix2 = sum((a * t[0] for a, t in zip(coeff, p2)))
    if future_parity:
        prefix2 += sum((a * t[1] for a, t in zip(coeff, p2)))
    if v(prefix2.numerator, 2) < b:
        raise RuntimeError("2-adic prefix certificate failed")
    for a, t in zip(coeff, p2):
        if v((a * t[1]).numerator, 2) - v((a * t[1]).denominator, 2) < b - int(
            future_parity
        ):
            raise RuntimeError("2-adic tail certificate failed")
    alpha = sum((a * ab[i][0] for a, i in zip(coeff, rows)))
    beta = sum((a * ab[i][1] for a, i in zip(coeff, rows)))
    root = -beta / alpha if alpha else None
    if root is None or root.denominator == 1:
        raise RuntimeError("ordinary nonvanishing not certified")
    modulus = (1 << b) * 3**ell
    span_bound = max(
        (
            max((ab[i][0] * m + ab[i][1] for i in rows))
            - min((ab[i][0] * m + ab[i][1] for i in rows))
            for m in (F(1), F(cap))
        )
    )
    cp = sum((a for a in coeff if a > 0))
    span_upper = span_bound * cp / modulus
    affine_upper = max((abs(alpha * m + beta) for m in (F(1), F(cap)))) / modulus
    theta = sum((a * x[i] for a, i in zip(coeff, rows)))
    if theta != alpha * x[imin] + beta:
        raise RuntimeError("affine evaluation failed")
    if N(theta) > abs(theta) / modulus:
        raise RuntimeError("valuation certificate failed")
    if min(span_upper, affine_upper) >= 1:
        raise RuntimeError("conditional height certificate failed")
    lo = min(min((p - ell for p in positions)), 0)
    hi = max(max((p + t for p, t in zip(positions, lengths2))), 0)
    word = [w[(imin + j) % K] for j in range(lo, hi)]
    C, A = block_data(word, 0, len(word))
    M = 1 << A + 1
    u = ((1 << A) - C) * pow(3 ** len(word), -1, M) % M
    if not u:
        u = M
    orbit = [u]
    for exp in word:
        yy = 3 * orbit[-1] + 1
        if v(yy, 2) != exp:
            raise RuntimeError("ordinary lift wrong valuation")
        orbit.append(yy >> exp)
    m0 = orbit[-lo]
    if min(orbit) != m0:
        raise RuntimeError("lift is not a local minimum")
    lift_theta = sum((a * orbit[p - lo] for a, p in zip(coeff, positions)))
    if lift_theta != alpha * m0 + beta:
        raise RuntimeError("lift affine formula failed")
    if N(lift_theta) < 1 or m0 <= cap:
        raise RuntimeError("lift counterexample failed")
    for j in range(lo, hi + 1):
        if ab[(imin + j) % K][0] < 1:
            raise RuntimeError("large-lift minimum slope failed")
    report = dict(
        name=name,
        rows=rows,
        coeff=coeff,
        h=h,
        lag=lag,
        minimum_phase=imin,
        relative_rows=positions,
        certified_v2=b,
        certified_v3=ell,
        prefix2=str(prefix2),
        prefix3=str(prefix3),
        future_lengths=lengths2,
        future_tail_parity=future_parity,
        alpha=str(alpha),
        beta=str(beta),
        noninteger_zero=str(root),
        minimum_cap=cap,
        span_upper=str(span_upper),
        span_upper_float=float(span_upper),
        affine_upper=str(affine_upper),
        affine_upper_float=float(affine_upper),
        rational_norm=str(N(theta)),
        rational_norm_float=float(N(theta)),
        clearing_norm=str(N(q * theta)),
        local_window=[lo, hi],
        local_word=word,
        local_start=u,
        local_start_modulus=M,
        local_minimum=m0,
        local_minimum_increment=F(M * 3 ** (-lo), 1 << sum(word[:-lo])),
        local_lift_norm=str(N(lift_theta)),
        local_first_last=[orbit[0], orbit[-1]],
    )
    print(json.dumps(report, default=str), flush=True)


def slope_elimination():
    w = L2171
    _, _, x = cycle(w)
    K = len(w)
    q = x[0].denominator
    imin, ab = minimum_affine(w, x)
    small = sorted(range(K), key=lambda i: x[i])[:12]
    denom = lcm(*(ab[i][0].denominator for i in small))
    AA = {i: int(ab[i][0] * denom) for i in small}
    stats = Counter()
    best = None
    for h, lag in ((3, 8), (9, 9), (17, 9), (3, 16)):
        p = [block_data(w, i - h, h) for i in range(K)]
        FM = max((f for b, f in p))
        B = [b << FM - f for b, f in p]
        C = [block_data(w, i, lag)[0] for i in range(K)]
        for rows in combinations(sorted(small), 5):
            stats["tested"] += 1
            coeff, g = primitive_cofactor([[1, B[i], C[i], AA[i]] for i in rows])
            if coeff is None:
                stats["rank_low"] += 1
                continue
            alpha = sum((a * ab[i][0] for a, i in zip(coeff, rows)))
            if alpha:
                raise RuntimeError("slope did not cancel")
            beta = sum((a * ab[i][1] for a, i in zip(coeff, rows)))
            if beta != sum((a * x[i] for a, i in zip(coeff, rows))):
                raise RuntimeError("constant did not match")
            if not beta:
                stats["zero"] += 1
                continue
            stats["nonzero"] += 1
            if N(beta) < 1:
                raise RuntimeError("S-integer floor failed")
            if best is None or N(beta) < F(best["norm"]):
                best = dict(
                    h=h,
                    lag=lag,
                    rows=rows,
                    coeff=coeff,
                    beta=str(beta),
                    norm=str(N(beta)),
                )
    print(json.dumps(dict(slope_elimination=dict(stats), best=best)), flush=True)


if __name__ == "__main__":
    certificate(
        [25, 259, 265, 271], [-57, 20, -8, 45], 12, 17, 3000, "equal-weight", 3, 8
    )
    certificate(
        [252, 253, 255, 259],
        [-483985422, 598815343, -109667682, -5162239],
        11,
        9,
        5000,
        "unequal-weight",
        9,
        9,
        future_parity=True,
    )
    slope_elimination()
