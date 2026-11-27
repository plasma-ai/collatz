"""All original-address local periodic forms, with full odd normalization."""
from fractions import Fraction
from math import gcd
from .windows import H
from .checks import require

def floor_log(q):
    return H(q, 1)

def center(word, mult=3, add=1):
    A = C = 0
    for a in word:
        C = mult * C + add * (1 << A)
        A += a
    D = (1 << A) - mult ** len(word)
    g = gcd(C, D)
    b, d = (C // g, D // g)
    if d < 0:
        b, d = (-b, -d)
    return (b, d, A)

def root_floor(q, power, root):
    q = Fraction(q) ** power
    lo, hi = (0, 1 << (floor_log(q) + root) // root)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** root * q.denominator <= q.numerator:
            lo = mid
        else:
            hi = mid
    return lo

def periods(word):
    return [p for p in range(1, len(word) + 1) if all((word[i] == word[i - p] for i in range(p, len(word))))]

def sieve(word, k):
    A = sum(word)
    lo, hi = ((1 << k) + 1, (1 << k + 1) - 1)
    out = []
    for p in periods(word):
        b, d, B = center(word[:p])
        max_abs = max(abs(d * lo - b), abs(d * hi - b))
        center_exception = d == 1 and lo <= b <= hi and (b % 2 == 1)
        excludes = max_abs < 1 << A + 1 and (not center_exception)
        out.append(dict(period=p, period_A=B, denominator_bits=d.bit_length(), max_displacement_bits=max_abs.bit_length(), required_divisibility_bits=A + 1, integer_center_exception=center_exception, excludes_annulus=excludes))
    return out

def anchored_sieve(word, k, mult=3, add=1, point=None):
    """Try every local periodic block, pulled back to the original address.

    Only the longest match at each (start, period) needs testing. Exact odd
    common factors of the pulled-back linear form are removed before height
    comparison. This includes unbounded periods and original-prefix carries.
    """
    L = len(word)
    As = [0]
    Cs = [0]
    powers = [1]
    for a in word:
        Cs.append(mult * Cs[-1] + add * (1 << As[-1]))
        As.append(As[-1] + a)
        powers.append(mult * powers[-1])
    lo, hi = ((1 << k) + 1, (1 << k + 1) - 1)
    best = None
    found = []
    tests = 0
    point_small = 0
    point_best = None
    if point is not None:
        point = Fraction(point)
    for t in range(L):
        C = B = 0
        power = 1
        for p in range(1, L - t + 1):
            C = mult * C + add * (1 << B)
            B += word[t + p - 1]
            power *= mult
            D = (1 << B) - power
            g = gcd(C, D)
            b, d = (C // g, D // g)
            if d < 0:
                b, d = (-b, -d)
            e = t + p
            while e < L and word[e] == word[t + (e - t) % p]:
                e += 1
            alpha = d * powers[t]
            beta = d * Cs[t] - b * (1 << As[t])
            common = gcd(alpha, beta)
            alpha //= common
            beta //= common
            require(alpha % 2 and common % 2, 'alpha % 2 and common % 2')
            max_abs = max(abs(alpha * lo + beta), abs(alpha * hi + beta))
            root_exception = -beta % alpha == 0 and lo <= -beta // alpha <= hi and (-beta // alpha % 2 == 1)
            excludes = max_abs < 1 << As[e] + 1 and (not root_exception)
            row = dict(start=t, period=p, end=e, required_divisibility_bits=As[e] + 1, max_displacement_bits=max_abs.bit_length(), bit_margin=As[e] + 1 - max_abs.bit_length(), original_prefix_A=As[t], local_A=B, removed_odd_factor_bits=common.bit_length(), integer_root_exception=root_exception, excludes_annulus=excludes)
            tests += 1
            if point is not None:
                magnitude = abs(alpha * point.numerator + beta * point.denominator)
                threshold = point.denominator << As[e] + 1
                point_small += magnitude < threshold
                surplus = magnitude.bit_length() - threshold.bit_length()
                if surplus >= 0:
                    if magnitude < threshold << surplus:
                        surplus -= 1
                elif magnitude << -surplus < threshold:
                    surplus -= 1
                if point_best is None or surplus < point_best['surplus_bits_floor']:
                    point_best = dict(start=t, period=p, end=e, surplus_bits_floor=surplus)
            if best is None or row['bit_margin'] > best['bit_margin']:
                best = row
            if excludes:
                found.append(row)
    result = dict(tested_forms=tests, best=best, exclusion_count=len(found), first_exclusion=found[0] if found else None)
    if point is not None:
        result.update(point_height_below_threshold_count=point_small, point_best=point_best)
    return result
