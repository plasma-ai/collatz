#!/usr/bin/env python3
"""Transcendental comparisons of L13496 in exact rational interval arithmetic.

Route (differs from the evidence's arb balls): every logarithm is bracketed
by fixed-point partial sums of ln y = e ln 2 + 2 artanh((m-1)/(m+1)),
y = 2^e m with 1 <= m < 2, with floor rounding for the lower end, ceiling
rounding plus an explicit geometric remainder for the upper end. All other
operations are exact Fractions. A comparison is reported true only when the
whole interval lies on one side.

Checks: 56/81 < ln 2; 81 < 50 10^(1/19)/ln 2 < 82; 6 < (50/ln 2) 2^(-68/20)
< 7; B(K) against 1/4 at K = 10^958, 4*10^958, 4807*10^955, 4808*10^955,
5*10^958, 10^959; the real constant of Lemma 3.1, (27/10)(17/10)^(-log_3 2)
< 2^(19/20), and its margin; B(1) = B(2) and B decreasing on a sample;
the continued fraction of theta = log2 3 (certified prefix), the side of
each convergent (2^p against 3^q exactly while q < 20000, and by the theta
interval for all), q_3 = 5, q_4 = 12,
and 0 < p_k - q_k theta < 1/q_(k+1) for odd k >= 3 in the certified range.
"""

import sys
from fractions import Fraction

P = 640
ONE = 1 << P
TERMS = 320
FAILURES = []


def check(label, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}", flush=True)
    if not ok:
        FAILURES.append(label)


def ceil_shift(a):
    return -((-a) >> P)


def atanh_bounds(u):
    """Return (lo, hi) Fractions bracketing artanh(u) for 0 <= u <= 1/3."""
    if not (0 <= u <= Fraction(1, 3)):
        raise ValueError("u out of range")
    big_u = (u.numerator << P) // u.denominator
    square = (big_u * big_u) >> P
    power, lo, k = big_u, 0, 0
    while power > 0:
        lo += power // (2 * k + 1)
        power = (power * square) >> P
        k += 1
    big_u = -((-(u.numerator << P)) // u.denominator)
    square = ceil_shift(big_u * big_u)
    power, hi = big_u, 0
    for k in range(TERMS):
        hi += -(-power // (2 * k + 1))
        power = ceil_shift(power * square)
    # remainder <= u^(2N+1) / ((2N+1)(1 - u^2)) <= power * 9 / (8 (2N+1))
    hi += -(-(power * 9) // (8 * (2 * TERMS + 1))) + 1
    return Fraction(lo, ONE), Fraction(hi, ONE)


LN2 = tuple(2 * v for v in atanh_bounds(Fraction(1, 3)))


def ln(y):
    """Return (lo, hi) bracketing ln y for a positive Fraction or int y."""
    y = Fraction(y)
    if y <= 0:
        raise ValueError("ln of a nonpositive number")
    e = y.numerator.bit_length() - y.denominator.bit_length()
    m = y / Fraction(2) ** e
    while m >= 2:
        m /= 2
        e += 1
    while m < 1:
        m *= 2
        e -= 1
    a_lo, a_hi = atanh_bounds((m - 1) / (m + 1))
    if e >= 0:
        return e * LN2[0] + 2 * a_lo, e * LN2[1] + 2 * a_hi
    return e * LN2[1] + 2 * a_lo, e * LN2[0] + 2 * a_hi


def ln_interval(iv):
    return ln(iv[0])[0], ln(iv[1])[1]


def add(*ivs):
    return sum(iv[0] for iv in ivs), sum(iv[1] for iv in ivs)


def neg(iv):
    return -iv[1], -iv[0]


def scale(iv, c):
    c = Fraction(c)
    return (iv[0] * c, iv[1] * c) if c >= 0 else (iv[1] * c, iv[0] * c)


def less(a, b):
    """True when every point of interval a is below every point of b."""
    return a[1] < b[0]


def point(v):
    v = Fraction(v)
    return v, v


def ln_flat_bound(k):
    """Interval for ln B(K)."""
    ln_c = add(ln(50), scale(ln(10), Fraction(1, 19)), neg(ln_interval(LN2)))
    inner = add(LN2, ln_interval(ln(2 * k)), neg(ln_interval(LN2)), neg(ln(k)))
    return add(ln_c, scale(inner, Fraction(1, 380)))


def cf(x, n):
    out = []
    for _ in range(n):
        a = x.numerator // x.denominator
        out.append(a)
        x -= a
        if x == 0:
            break
        x = 1 / x
    return out


def main():
    print("ln 2 and the constants")
    print(f"  ln 2 in [{float(LN2[0])!r}, {float(LN2[1])!r}], width {float(LN2[1] - LN2[0]):.1e}")
    check("56/81 < ln 2", less(point(Fraction(56, 81)), LN2))
    ln_c = add(ln(50), scale(ln(10), Fraction(1, 19)), neg(ln_interval(LN2)))
    check("81 < 50 10^(1/19) / ln 2", less(ln(81), ln_c))
    check("50 10^(1/19) / ln 2 < 82", less(ln_c, ln(82)))
    check("50 10^(1/19) / ln 2 > 81.42", less(ln(Fraction(8142, 100)), ln_c))
    check("50 10^(1/19) / ln 2 < 81.43", less(ln_c, ln(Fraction(8143, 100))))
    first = add(ln(50), neg(ln_interval(LN2)), scale(LN2, Fraction(-68, 20)))
    check("6 < (50 / ln 2) 2^(-68/20)", less(ln(6), first))
    check("(50 / ln 2) 2^(-68/20) < 7", less(first, ln(7)))
    check("(50 / ln 2) 2^(-68/20) in (6.83, 6.84)",
          less(ln(Fraction(683, 100)), first) and less(first, ln(Fraction(684, 100))))

    print("B(K) against 1/4 (ln B against -2 ln 2)")
    quarter = scale(LN2, -2)
    for label, k, above in [
        ("10^958", 10**958, True),
        ("4 * 10^958", 4 * 10**958, True),
        ("4807 * 10^955", 4807 * 10**955, True),
        ("4808 * 10^955", 4808 * 10**955, False),
        ("5 * 10^958", 5 * 10**958, False),
        ("10^959", 10**959, False),
    ]:
        value = ln_flat_bound(k)
        if above:
            check(f"B({label}) > 1/4", less(quarter, value))
        else:
            check(f"B({label}) < 1/4", less(value, quarter))

    print("B(1) = B(2), and B decreasing on a sample")
    # B(1) and B(2): 2 log2(2K)/K equals 2 at K = 1 and at K = 2, so the
    # two enclosures of ln B must overlap
    b1, b2 = ln_flat_bound(1), ln_flat_bound(2)
    check("the enclosures of ln B(1) and ln B(2) overlap (B(1) = B(2))",
          not less(b1, b2) and not less(b2, b1))
    sample = [2, 3, 4, 5, 10, 100, 10**6, 10**30, 10**300]
    values = [ln_flat_bound(k) for k in sample]
    check("ln B strictly decreasing along K = 2, 3, 4, 5, 10, 100, 10^6, 10^30, 10^300",
          all(less(values[i + 1], values[i]) for i in range(len(values) - 1)))
    check("B(2) in (81, 82)", less(ln(81), b2) and less(b2, ln(82)))

    print("Lemma 3.1 real constant")
    ln3 = ln(3)
    alpha = (LN2[0] / ln3[1], LN2[1] / ln3[0])
    lhs = add(ln(Fraction(27, 10)), neg((alpha[0] * ln(Fraction(17, 10))[0],
                                         alpha[1] * ln(Fraction(17, 10))[1])))
    rhs = scale(LN2, Fraction(19, 20))
    check("(27/10)(17/10)^(-log_3 2) < 2^(19/20)", less(lhs, rhs))
    print(f"  log2 margin of the real constant: {float((rhs[0] - lhs[1]) / LN2[1]):.3e} bits")
    rational = add(ln(Fraction(27, 10)), scale(ln(Fraction(17, 10)), Fraction(-6309, 10000)))
    check("(27/10)(17/10)^(-6309/10000) < 2^(19/20)", less(rational, rhs))
    print(f"  log2 margin with 6309/10000: {float((rhs[0] - rational[1]) / LN2[1]):.3e} bits")
    check("log_3 2 > 6309/10000", less(point(Fraction(6309, 10000)), alpha))

    print("Continued fraction of theta = log2 3")
    theta = (ln3[0] / LN2[1], ln3[1] / LN2[0])
    a, b = cf(theta[0], 40), cf(theta[1], 40)
    prefix = []
    for x, y in zip(a, b):
        if x != y:
            break
        prefix.append(x)
    prefix = prefix[:-1]
    print(f"  certified partial quotients ({len(prefix)}): {prefix[:20]} ...")
    p, q = [prefix[0], prefix[0] * prefix[1] + 1], [1, prefix[1]]
    for i in range(2, len(prefix)):
        p.append(prefix[i] * p[-1] + p[-2])
        q.append(prefix[i] * q[-1] + q[-2])
    print(f"  q_0..q_8 = {q[:9]}, p_0..p_8 = {p[:9]}")
    check("q_3 = 5 and q_4 = 12", q[3] == 5 and q[4] == 12)
    small = [k for k in range(len(p)) if q[k] < 20000]
    check(f"odd convergents exceed theta, even ones are below, exactly (2^p against 3^q),"
          f" k = 0..{small[-1]}",
          all((2 ** p[k] > 3 ** q[k]) == (k % 2 == 1) for k in small))
    check(f"the same by the theta interval for every k = 0..{len(p) - 1}",
          all((Fraction(p[k], q[k]) > theta[1]) if k % 2 else (Fraction(p[k], q[k]) < theta[0])
              for k in range(len(p))))
    ok = True
    for k in range(3, len(p) - 1, 2):
        gap = (p[k] - q[k] * theta[1], p[k] - q[k] * theta[0])
        ok &= gap[0] > 0 and gap[1] < Fraction(1, q[k + 1]) and gap[1] < Fraction(1, 4)
    check(f"0 < p_k - q_k theta < min(1/4, 1/q_(k+1)) for odd k = 3..{len(p) - 2}", ok)

    print(f"{'ALL PASS' if not FAILURES else 'FAILURES: ' + str(FAILURES)}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
