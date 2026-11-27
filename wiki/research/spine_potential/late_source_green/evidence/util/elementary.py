"""Finite algebra, size-window, and lifting checks; no global tail claim."""

import json
import math
from fractions import Fraction
from arithmetic import renewal, step, v3

def windows_only():
    # This is deliberately NOT Collatz. It satisfies the displayed size
    # windows and carry bounds, but discards the exact parity-word guard.
    x = 3
    rows = []
    for n in range(5):
        k = x.bit_length() - 1
        num = 3**k * x
        y = (num + 2**k - 1) // 2**k
        beta = 2**k * y - num
        if not (0 <= beta <= 3**k - 2**k):
            raise AssertionError('Failed obligation: 0 <= beta <= 3 ** k - 2 ** k')
        if not (3**k <= y < 3 ** (k + 1)):
            raise AssertionError('Failed obligation: 3 ** k <= y < 3 ** (k + 1)')
        rows.append(dict(x=x, k=k, o=k, y=y, beta=beta))
        x = y
    if not (rows[1]["y"] != renewal(5)[0]):
        raise AssertionError("Failed obligation: rows[1]['y'] != renewal(5)[0]")
    print(json.dumps(dict(test="size_window_countermodel", rows=rows,
                          native_collatz=False)))


def two_renewal_bound():
    # Exact comparisons used to certify the analytic geometric base.
    if not (3**5 < 2**8):
        raise AssertionError('Failed obligation: 3 ** 5 < 2 ** 8')
    if not (3**39 < 2**64):
        raise AssertionError('Failed obligation: 3 ** 39 < 2 ** 64')
    if not (25**7 < 32 * 24**6):
        raise AssertionError('Failed obligation: 25 ** 7 < 32 * 24 ** 6')
    if not (Fraction(3, 2) ** 2 < Fraction(6, 5) ** 5):
        raise AssertionError('Failed obligation: Fraction(3, 2) ** 2 < Fraction(6, 5) ** 5')
    d = math.log2(3)
    q = 3**.25 * 1.5 ** (.25*d)
    base = 2 ** (2/3) * (1+q**3) ** (1/3) / 2**1.5
    print(json.dumps(dict(test="two_renewal_constants", q=q, diagnostic_base=base,
                          certified_upper_base="24/25")))


def lifting_test():
    # Full infinite progression is bounded analytically in attack.md.
    # These finite values only check the matching coefficient identity.
    for m in (13, 20, 27, 31, 63728127):
        for t in (max(1, m.bit_length()), max(1, 2*m.bit_length())):
            y, o = m, 0
            for _ in range(t):
                o += y & 1
                y = step(y)
            total = 0.0
            for q in range(1, 257):
                z = m + q * 2**t
                yy, oo = z, 0
                for _ in range(t):
                    oo += yy & 1
                    yy = step(yy)
                if not (oo == o and yy == y + q * 3**o):
                    raise AssertionError('Failed obligation: oo == o and yy == y + q * 3 ** o')
                total += 2**v3(z+1)/(z+1)**1.25
            vm = 2**v3(m+1)/(m+1)**1.25
            print(json.dumps(dict(test="lifting_identity", m=m, t=t,
                                  lifts=256, truncated_source_ratio=total/vm)))
