"""Actual quotient centers, normalization, and a bounded selector panel."""

import time
from .common import CNUM, D, SIGMA, Rmod, need


def v2(n):
    need("quotient.py: n", n)
    return (abs(n) & -abs(n)).bit_length() - 1


def center(num, k, powers3, horizon=2000):
    """Return the invariant if the rational reaches the source's -5 cycle."""
    a, w, s, o = (num, k + 23, 0, 0)
    integers = set()
    while s <= horizon:
        if a >= 0:
            return dict(status="nonnegative", clock=s)
        if w == 0:
            if a in SIGMA:
                return dict(
                    status="cycle5",
                    clock=s,
                    odds=o,
                    value=a,
                    defect=3 * o - 2 * s - SIGMA[a],
                )
            if a in integers:
                return dict(status="other_cycle", clock=s, value=a)
            integers.add(a)
        if a & 1:
            if w:
                a = (a + powers3[w - 1]) // 2
                w -= 1
            else:
                a = (3 * a + 1) // 2
            o += 1
        else:
            a //= 2
        s += 1
    return dict(status="incomplete", clock=s, denominator_power=w)


def canonical(j, k, u, v, remainder, num):
    q = v2(num)
    precision = 4
    while True:
        p3 = 3**precision
        nmod = (Rmod(j, k + precision) - 1) % 3 ** (k + precision)
        raw = (2**u * nmod - remainder) // 3**k + v
        oddpart = raw * pow(2**q, -1, p3) % p3
        z = (oddpart + 1) % p3
        if z:
            r = 0
            while z % 3 == 0:
                z //= 3
                r += 1
            return (q, r)
        precision *= 2
        need("quotient.py: precision <= 2048", precision <= 2048)


def scan(j, maxk=80, offsets=range(-4, 2)):
    t0 = time.monotonic()
    powers3 = [3**k for k in range(maxk + 24)]
    nres = (Rmod(j, maxk) - 1) % powers3[maxk]
    counts = {}
    found = []
    nearest = []
    for k in range(1, maxk + 1):
        d3 = powers3[k]
        u = 0
        while 2**u < d3:
            rem = 2**u * nres % d3
            for v in offsets:
                num = 2**u * CNUM + (v * d3 - rem) * D
                result = center(num, k, powers3)
                status = result["status"]
                counts[status] = counts.get(status, 0) + 1
                if status == "cycle5":
                    error = result["defect"] - (3 * k - 2 * u)
                    if abs(error) <= 1:
                        nearest.append(dict(k=k, u=u, v=v, error=error, **result))
                    if error == 0:
                        q, r = canonical(j, k, u, v, rem, num)
                        s = result["clock"]
                        while s < max(u + 34, q):
                            s += 3
                        found.append(
                            dict(
                                k=k,
                                u=u,
                                v=v,
                                remainder=rem,
                                raw_center_numerator=num,
                                q=q,
                                r=r,
                                source_clock=s - u,
                                raw_donor_clock=s,
                                head_clock=s - q + r,
                                landing=result,
                            )
                        )
            u += 1
    return dict(
        j=j,
        maxk=maxk,
        offsets=list(offsets),
        counts=counts,
        found=found,
        near=nearest,
        seconds=time.monotonic() - t0,
    )
