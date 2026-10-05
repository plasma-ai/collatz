"""Certified log2 comparisons by directed-rounding binary exponentiation.

Verifier-owned primitive for the wallb verify harness (second independent
verification vehicle). Every bound is exact-integer arithmetic on
(mantissa, exponent) pairs value = mant * 2^exp with directed rounding:
lower bounds round mantissas down, upper bounds round up, so the final
comparison against a power of two is a certified strict inequality.

This route is structurally disjoint from the author's evidence legs,
which certify the same inequalities through one-sided rational lemmas
(log2(1+y) < 2y, > y/(1+y)) and an L_q enclosure ladder p/s < L_q <
(p+1)/s: a bug in lemma choice or adverse-side selection cannot be
shared with a bug in rounding-direction bookkeeping.

No floats anywhere. Failure to certify raises (fail-loud); callers
treat "cannot certify" as a check failure, never as success.
"""

PREC_MIN = 192  # mantissa-bit floor; per-op relative error ~2^-(prec-1)


def _norm_down(mant, exp, prec):
    """Round (mant, exp) down to prec mantissa bits."""
    extra = mant.bit_length() - prec
    if extra > 0:
        mant >>= extra
        exp += extra
    return mant, exp


def _norm_up(mant, exp, prec):
    """Round (mant, exp) up to prec mantissa bits."""
    extra = mant.bit_length() - prec
    if extra > 0:
        rem = mant & ((1 << extra) - 1)
        mant >>= extra
        if rem:
            mant += 1
        exp += extra
    return mant, exp


def _div_dir(a, den, upper):
    """Directed integer division a/den: ceil if upper else floor."""
    return -((-a) // den) if upper else a // den


def _pow_bound(num, den, b, upper):
    """Directed bound of (num/den)^b as (mant, exp): >= if upper else <=.

    num > den >= 1 integers, b >= 1 integer. Binary exponentiation with
    directed rounding at every multiply and at the base division. The
    working precision scales with den so a base 1 + y with y ~ 1/den
    never rounds to exactly 1 (which would silently void lower bounds).
    """
    assert num > den >= 1 and b >= 1
    prec = max(PREC_MIN, den.bit_length() + b.bit_length() + 64)
    # base bounds: den-division with directed rounding at prec bits
    shift = prec + den.bit_length()
    norm0 = _norm_up if upper else _norm_down
    base = norm0(_div_dir(num << shift, den, upper), -shift, prec)
    result = (1, 0)
    factor = base
    norm = _norm_up if upper else _norm_down
    e = b
    while e:
        if e & 1:
            result = norm(result[0] * factor[0], result[1] + factor[1],
                          prec)
        e >>= 1
        if e:
            factor = norm(factor[0] * factor[0], factor[1] * 2, prec)
    return result


def cert_log2_lt(num, den, a, b):
    """Certify log2(num/den) < a/b (num/den > 1; a, b positive ints).

    True iff the certified upper bound of (num/den)^b is < 2^a.
    A True return is a proof; False means not certified at PREC.
    """
    mant, exp = _pow_bound(num, den, b, upper=True)
    # mant * 2^exp < 2^a  <=>  mant < 2^(a - exp)
    return a - exp > 0 and mant < (1 << (a - exp))


def cert_log2_gt(num, den, a, b):
    """Certify log2(num/den) > a/b (num/den > 1; a >= 0, b positive)."""
    if a == 0:
        return num > den  # log2 > 0 exactly when the ratio exceeds 1
    mant, exp = _pow_bound(num, den, b, upper=False)
    # mant * 2^exp > 2^a  <=>  mant > 2^(a - exp) (exp <= a needed)
    return a - exp < 0 or mant > (1 << (a - exp))


def _cmp_bound(mant, exp, num, den):
    """Exact sign of (mant * 2^exp) - num/den by integer cross-multiply."""
    lhs, rhs = mant * den, num
    if exp >= 0:
        lhs <<= exp
    else:
        rhs <<= -exp
    return (lhs > rhs) - (lhs < rhs)


def _sidedness():
    """Exact-rational sidedness cross-check on _pow_bound itself.

    On these instances rounding provably occurs (num^b is odd and far
    wider than the working precision, resp. num/den is dyadically
    inexact), so a correctly directed bound sits STRICTLY on its own
    side of the true value and a direction flip — in the loop's norm
    selection or in the base division's floor/ceil — lands the bound
    strictly on the WRONG side, failing the exact integer comparison.
    """
    ok = True
    # loop roundings: den = 1, num^b odd and wider than prec, so the
    # prec-bit result cannot be exact — strict sides are forced
    for num, b in ((3, 200), (5, 150), (7, 120)):
        true_pow = num ** b
        ok &= _cmp_bound(*_pow_bound(num, 1, b, upper=False),
                         true_pow, 1) < 0
        ok &= _cmp_bound(*_pow_bound(num, 1, b, upper=True),
                         true_pow, 1) > 0
    # dyadically inexact base at large b: the prec-bit result cannot be
    # exact, so both directed power bounds must again be STRICT
    for num, den in ((5, 3), (7, 5), (9, 7)):
        b = 1024
        true_num, true_den = num ** b, den ** b
        ok &= _cmp_bound(*_pow_bound(num, den, b, upper=False),
                         true_num, true_den) < 0
        ok &= _cmp_bound(*_pow_bound(num, den, b, upper=True),
                         true_num, true_den) > 0
    # the directed base division itself, white-box: a flipped floor/ceil
    # inside _div_dir is masked in _pow_bound on almost every input (the
    # following norm's granularity 2^-(prec-1) exceeds the division's
    # dropped remainder ~2^-(prec+2) — a thin-set bug class), so the
    # direction site is tested directly where nonzero remainders force
    # strict sides
    for num, den in ((5, 3), (7, 5), (9, 7)):
        a = num << 8
        assert a % den  # remainder nonzero: strictness is forced
        ok &= _div_dir(a, den, upper=False) * den < a
        ok &= _div_dir(a, den, upper=True) * den > a
    return ok


def selftest():
    """Sanity battery with hand-checkable integer instances."""
    ok = True
    # log2(3) in (84/53, 85/53): the corpus enclosure, re-derived here
    ok &= cert_log2_gt(3, 1, 84, 53)
    ok &= cert_log2_lt(3, 1, 85, 53)
    # log2(3/2) in (0.584, 0.586)
    ok &= cert_log2_gt(3, 2, 584, 1000)
    ok &= cert_log2_lt(3, 2, 586, 1000)
    # tight pair around log2(1 + 2^-30) = 1.0381e-9*2^30-ish
    y_num, y_den = (1 << 30) + 1, 1 << 30
    # log2(1+y) ~ y/ln2 ~ 1.4427 * 2^-30; brackets at 1.44/1.45 * 2^-30
    ok &= cert_log2_gt(y_num, y_den, 144, 100 << 30)
    ok &= cert_log2_lt(y_num, y_den, 145, 100 << 30)
    # adversarial: claims that must NOT certify (both sides of truth)
    ok &= not cert_log2_lt(3, 1, 84, 53)   # log2 3 > 84/53, so lt fails
    ok &= not cert_log2_gt(3, 1, 85, 53)   # log2 3 < 85/53, so gt fails
    # rounding-direction sidedness (catches direction flips exactly)
    ok &= _sidedness()
    return ok


if __name__ == "__main__":
    import sys
    ok = selftest()
    print(f"exactlog2 selftest: {'PASS' if ok else 'FAIL'}")
    sys.exit(0 if ok else 1)
