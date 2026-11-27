"""Binary-split exact logs and a finite CF exclusion; integers only."""

from __future__ import annotations

from gmpy2 import mpz as Integer

CHECK = None


def require(ok, message):
    if CHECK is not None:
        CHECK.check(message, bool(ok))
    if not ok:
        raise RuntimeError(message)


def split(base, start, end):
    if end - start == 1:
        return Integer(base * base), Integer(2 * start + 1), Integer(1)
    middle = (start + end) // 2
    p1, q1, t1 = split(base, start, middle)
    p2, q2, t2 = split(base, middle, end)
    return p1 * p2, q1 * q2, t1 * q2 * p2 + t2 * q1


def log_interval(base, bits):
    scale = Integer(1) << bits
    terms = bits // 2 + 32
    p, q, t = split(base, 0, terms)
    lo = (2 * base * scale * t) // (q * p)
    # Tail 2*base/((2R+1)(base^2-1)*base^(2R)).
    tail_den = (2 * terms + 1) * (base * base - 1) * p
    tail_num = 2 * base * scale
    return lo, lo + 1 + (tail_num + tail_den - 1) // tail_den, scale


def first_test():
    from fractions import Fraction

    for base in (2, 3):
        for terms in (1, 2, 3, 7, 13, 64):
            p, q, t = split(base, 0, terms)
            actual = Fraction(2 * base * int(t), int(q * p))
            expected = 2 * sum(
                Fraction(1, (2 * j + 1) * base ** (2 * j + 1)) for j in range(terms)
            )
            require(actual == expected, 'binary split matches exact rational sum')


def check_cf(check):
    global CHECK
    CHECK = check
    bits, cap_bits = 1048576, 327680
    first_test()
    lo2, hi2, scale = log_interval(3, bits)
    lo3, hi3, _ = log_interval(2, bits)
    require(3 * lo2 > 2 * scale, 'log2>2/3')
    n0 = Integer(25000) ** 50
    cap = (Integer(5) * (Integer(1) << cap_bits)) // 2
    left_n, left_d = lo3, hi2
    right_n, right_d = hi3, lo2
    pm2, pm1, qm2, qm1 = map(Integer, (0, 1, 1, 0))
    index = 0
    max_digit = 0
    max_index = 0
    large = 0
    small = 0
    minimum_margin = None
    first_rows = []
    previous_large = False
    previous_q = Integer(0)
    while True:
        digit, left_r = divmod(left_n, left_d)
        right_digit, right_r = divmod(right_n, right_d)
        require(digit == right_digit, 'interval certifies next CF digit')
        require(left_r > 0 and right_r > 0, 'both reciprocal intervals remain positive')
        require(digit < (1 << 32), 'all next partial quotients below2^32')
        if digit > max_digit:
            max_digit = int(digit)
            max_index = index
        if previous_large:
            large += 1
        p, q = digit * pm1 + pm2, digit * qm1 + qm2
        if q > cap:
            break
        n, c = 2 * q - p, 2 * p - 3 * q
        upper = index % 2 == 1
        previous_large = upper and n >= n0
        previous_q = q
        if upper and 30 <= n < n0 and 9 * n < 22 * c and 2 * c < n:
            small += 1
            # Largest l for the proven p(l)<(16/5)(l+1)25000^(l/22).
            l = 0
            while (16 * (l + 2)) ** 22 * Integer(25000) ** (l + 1) < (5 * n) ** 22:
                l += 1
            # Optional exact small-language bound; every bound is independently proved.
            for ell, bound in ((3, 29), (4, 56), (5, 104)):
                if n > bound:
                    l = max(l, ell)
            require(l > 0, 'nonempty context length')
            j = 2 * l + (9 * l) // 22
            defect = p * lo2 - q * hi3
            require(defect > 0, 'upper candidate orientation')
            margin_num = 81 * Integer(3) ** j * defect
            margin_den = 2 * q * scale
            require(
                margin_num > margin_den, 'context spacing excludes finite convergent'
            )
            margin = int(margin_num // margin_den)
            if minimum_margin is None or margin < minimum_margin:
                minimum_margin = margin
            if len(first_rows) < 8:
                first_rows.append(
                    {
                        'A': str(p),
                        'K': str(q),
                        'n': str(n),
                        'c': str(c),
                        'l': l,
                        'J': j,
                        'margin_lower': margin,
                    }
                )
        left_n, left_d, right_n, right_d = right_d, right_r, left_d, left_r
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
        index += 1
    # CF lower error >1/((a_next+2)q^2), Lambda>log2/((a_next+2)q).
    # Hence m<(25/8)(2^32+2)n^2<2^34 n^2. For n>=n0,
    # n^(11/2)>2^34 n^2 follows from n^7>2^68.
    require(
        25 * ((1 << 32) + 2) < 8 * (1 << 34), 'large-candidate quadratic coefficient'
    )
    require(n0**7 > Integer(1) << 68, 'large spacing dominates quadratic ceiling')
    require(
        previous_q <= cap < q, 'last digit covers successor of every admitted candidate'
    )
    return {
        'bits': bits,
        'cap_bits': cap_bits,
        'common_cf_digits': index + 1,
        'first_beyond_cap_denominator_bits': int(q.bit_length()),
        'max_partial_quotient': max_digit,
        'max_partial_quotient_index': max_index,
        'small_candidates': small,
        'large_upper_candidates': large,
        'minimum_small_margin_lower': minimum_margin,
        'first_candidates': first_rows,
    }
