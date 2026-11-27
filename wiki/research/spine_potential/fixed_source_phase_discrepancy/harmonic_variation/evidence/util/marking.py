"""Exact streamed fixed-point certificate of the symmetric-marking failure.

No floating arithmetic is used in any certificate. Integer bounds enclose the
harmonic tail and log(3). Intermediate signed-int64 products/sums have explicit
bounds; aggregate totals and binomial transforms use Python integers.
"""

from fractions import Fraction as F
from math import comb
import numpy as np
from .projected import states, log_interval

SCALE = 2**16
TERMS = 32


def certify(n, chunk=17):
    qmax = 3 ** (n + 1)
    if not (SCALE + TERMS * (TERMS + 1)) * qmax < 2**63:
        raise ValueError(
            "Failed exact obligation: (SCALE + TERMS * (TERMS + 1)) * qmax < 2 ** 63"
        )
    if not 2**chunk * SCALE * (3 * 2 ** (n - 1) + 2 * (n + 1) + 2) < 2**63:
        raise ValueError(
            "Failed exact obligation: 2 ** chunk * SCALE * (3 * 2 ** (n - 1) + 2 * (n + 1) + 2) < 2 ** 63"
        )
    logs = log_interval(F(3))
    llo = (SCALE * logs[0]).__floor__()
    lhi = (SCALE * logs[1]).__ceil__()
    lower = [0] * (n + 1)
    upper = [0] * (n + 1)
    count = 0
    for r0, q0, o0 in states(n - chunk):
        r = np.array([r0], dtype=np.int64)
        q = np.array([q0], dtype=np.int64)
        o = np.array([o0], dtype=np.int16)
        for _ in range(chunk):
            er = (r + q * (r % 2)) // 2
            oq = 3 * q
            v = 3 * r + 1
            rr = (v + oq * (v % 2)) // 2
            r = np.concatenate((er, rr))
            q = np.concatenate((q, oq))
            o = np.concatenate((o, o + 1))
        ul = np.zeros(len(r), dtype=np.int64)
        uu = np.zeros(len(r), dtype=np.int64)
        for j in range(1, TERMS + 1):
            num = SCALE * r
            den = j * (j * q + r)
            ul += num // den
            uu += (num + den - 1) // den
        num = SCALE * r
        den = TERMS * q
        uu += (num + den - 1) // den
        lo = SCALE * q // r - (o.astype(np.int64) + 1) * lhi - uu
        hi = (SCALE * q + r - 1) // r - (o.astype(np.int64) + 1) * llo - ul
        if not np.all(SCALE * q // r <= SCALE * 3 * 2 ** (n - 1)):
            raise ValueError(
                "Failed exact obligation: np.all(SCALE * q // r <= SCALE * 3 * 2 ** (n - 1))"
            )
        for j in range(n + 1):
            mask = o == j
            lower[j] += int(lo[mask].sum(dtype=np.int64))
            upper[j] += int(hi[mask].sum(dtype=np.int64))
        count += len(r)
    if not count == 2**n:
        raise ValueError("Failed exact obligation: count == 2 ** n")
    al = [sum((comb(o, k) * lower[o] for o in range(k, n + 1))) for k in range(n + 1)]
    au = [sum((comb(o, k) * upper[o] for o in range(k, n + 1))) for k in range(n + 1)]
    ml = [2 * (k + 1) * al[k + 1] - (n - k) * au[k] for k in range(n)]
    mu = [2 * (k + 1) * au[k + 1] - (n - k) * al[k] for k in range(n)]
    if not max(au) < 0:
        raise ValueError("Failed exact obligation: max(au) < 0")
    if not (ml[5] > 0 and ml[6] > 0):
        raise ValueError("Failed exact obligation: ml[5] > 0 and ml[6] > 0")
    normalized = [
        dict(
            k=k,
            lower=str(F(ml[k], SCALE * (n - k) * comb(n, k) * 2 ** (n - k))),
            upper=str(F(mu[k], SCALE * (n - k) * comb(n, k) * 2 ** (n - k))),
        )
        for k in range(n)
    ]
    return dict(
        n=n,
        scale=SCALE,
        terms=TERMS,
        count=count,
        log_lower=llo,
        log_upper=lhi,
        layer_lower=lower,
        layer_upper=upper,
        coefficient_lower=al,
        coefficient_upper=au,
        marking_lower=ml,
        marking_upper=mu,
        normalized_marking=normalized,
    )
