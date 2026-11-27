"""Rational first tests for the harmonic projection and symmetric marking.

Certifies every projected coefficient and marked-mean comparison at n<=16;
refutes a height-tail shortcut at n=19 without evaluating 2^19 orbits;
tests the fixed original sources and the required translated family.
No all-depth assertion or independent tier is made.
"""

from fractions import Fraction as F
from math import comb

SCALE = 2**96
TERMS = 16


def ceildiv(x, y):
    return -(-x // y)


def log_interval(x, terms=48):
    z = (x - 1) / (x + 1)
    total = 2 * sum((z ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), F(0))
    rem = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return (total, total + rem)


LOG3 = log_interval(F(3))
LOG_LO = (LOG3[0] * SCALE).__floor__()
LOG_HI = (LOG3[1] * SCALE).__ceil__()


def states(n, root=(2, 3), sign=1, min_odd=0):
    stack = [(root[0], root[1], 0, 0)]
    while stack:
        r, q, o, d = stack.pop()
        if o + n - d < min_odd:
            continue
        if d == n:
            yield (r, q, o)
            continue
        er = (r + q * (r % 2)) // 2
        v = 3 * r + sign
        oq = 3 * q
        or_ = (v + oq * (v % 2)) // 2
        if not (0 < er < q and 0 < or_ < oq):
            raise AssertionError("nonzero canonical state")
        stack.append((er, q, o, d + 1))
        stack.append((or_, oq, o + 1, d + 1))


def phi_interval(r, q, o):
    ulo = uhi = 0
    for k in range(1, TERMS + 1):
        num = SCALE * r
        den = k * (k * q + r)
        ulo += num // den
        uhi += ceildiv(num, den)
    uhi += ceildiv(SCALE * r, TERMS * q)
    lo = SCALE * q // r - (o + 1) * LOG_HI - uhi
    hi = ceildiv(SCALE * q, r) - (o + 1) * LOG_LO - ulo
    return (lo, hi)


def loss_interval(r, q):
    """Exact positive digamma decrement, with its infinite tail paid."""
    y = r if r % 2 else r + q
    lo = hi = 0
    for k in range(TERMS):
        z = y + 2 * q * k
        den = z * (3 * z + 1)
        lo += SCALE * 2 * q // den
        hi += ceildiv(SCALE * 2 * q, den)
    hi += ceildiv(SCALE, 6 * q * (TERMS - 1))
    return (lo, hi)


def prefix(m, n, a=3, sign=1):
    x, o = (m, 0)
    bits = []
    for _ in range(n):
        bits.append(x % 2)
        if x % 2:
            x = (a * x + sign) // 2
            o += 1
        else:
            x //= 2
    return (x, o, bits)


def main():
    if not LOG3[1] < F(11, 10):
        raise AssertionError("log3 upper bound")
    rows = []
    losses = []
    for n in range(18):
        lo = [0] * (n + 1)
        hi = [0] * (n + 1)
        count = 0
        loss_lo = loss_hi = 0
        for r, q, o in states(n):
            dl, du = loss_interval(r, q)
            loss_lo += dl
            loss_hi += du
            if n == 17:
                count += 1
                continue
            l, u = phi_interval(r, q, o)
            lo[o] += l
            hi[o] += u
            count += 1
        if count != 2**n:
            raise AssertionError(("word count", n))
        losses.append(dict(n=n, lower=loss_lo, upper=loss_hi, denominator=SCALE * 2**n))
        if n == 17:
            continue
        cl = [sum((comb(o, k) * lo[o] for o in range(k, n + 1))) for k in range(n + 1)]
        cu = [sum((comb(o, k) * hi[o] for o in range(k, n + 1))) for k in range(n + 1)]
        if not max(cu) < 0:
            raise AssertionError(("projected cone", n))
        md = [2 * (k + 1) * cu[k + 1] - (n - k) * cl[k] for k in range(n)]
        if md and (not max(md) < 0):
            raise AssertionError(("symmetric marked means", n))
        rows.append(
            dict(
                n=n,
                upper_coefficients=cu,
                lower_coefficients=cl,
                marked_mean_upper_differences=md,
            )
        )
    log43 = log_interval(F(4, 3))
    for n in range(17):
        a, b = losses[n : n + 2]
        if (
            F(a["lower"], a["denominator"]) + F(b["lower"], b["denominator"])
            <= 2 * log43[1]
        ):
            raise AssertionError(("root two-step loss", n))
    n = 19
    threshold = 14
    tl = tu = count = 0
    for r, q, o in states(n, min_odd=threshold):
        l, u = phi_interval(r, q, o)
        tl += l
        tu += u
        count += 1
    if count != sum((comb(n, o) for o in range(threshold, n + 1))) or tl <= 0:
        raise AssertionError("height-tail counterexample")
    forced_lower = F(3**9, 2) - 256 * (17 * LOG3[1] + 1)
    if forced_lower <= 0:
        raise AssertionError("forced marking counterexample")
    fixed = []
    for source in (27, 31):
        anchor = (3 * source + 1) // 2
        if anchor % 3 != 2:
            raise AssertionError("fixed suffix anchor")
        for H in (22, 55, 120, 400, 2000):
            x, o, bits = prefix(anchor, H - 1)
            r, q = (2, 3)
            for bit in bits:
                if bit:
                    v = 3 * r + 1
                    q *= 3
                    r = (v + q * (v % 2)) // 2
                else:
                    r = (r + q * (r % 2)) // 2
            if not (r == x and q == 3 ** (o + 1) and (anchor < 3 * 2 ** (H - 1))):
                raise AssertionError(("same-source terminal phase", source, H))
            fixed.append(dict(source=source, anchor=anchor, H=H, x=x, o=o))
    moving = []
    for H in (10, 22, 55, 120):
        source = 2**H - 1
        x, o, _ = prefix(source, H)
        if x != 3**H - 1 or o != H:
            raise AssertionError("moving all-odd source")
        anchor = (3 * source + 1) // 2
        r, q = (2, 3)
        for _ in range(H - 1):
            v = 3 * r + 1
            q *= 3
            r = (v + q * (v % 2)) // 2
        if r != q - 1 or r != x:
            raise AssertionError("moving negative-center phase")
        moving.append(dict(H=H, source=source, anchor=anchor, r=r, q=q))
    x, o, _ = prefix(5, 60, sign=-1)
    if x != 5 or o != 40:
        raise AssertionError("minus cycle")
    return dict(
        scale=SCALE,
        coefficient_rows=rows,
        root_loss_rows=losses,
        height_tail_counterexample=dict(
            n=n,
            h=threshold,
            count=count,
            lower=tl,
            upper=tu,
            lower_value=str(F(tl, SCALE)),
        ),
        forced_marking_lower=str(forced_lower),
        fixed_sources=fixed,
        moving_sources=moving,
    )
