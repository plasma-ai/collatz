"""Exact cyclic laws and central convolution gaps for the paired operator."""

from fractions import Fraction
from functools import reduce
from math import gcd, comb


CHECKS = 0


def check(condition, detail):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise RuntimeError(detail)


def primitive(values, denominator):
    common = reduce(gcd, values, denominator)
    return [v // common for v in values], denominator // common


def geometric(values):
    """Push a distribution by multiplication with 2^-Geom(2)."""
    q = len(values)
    if q == 1:
        return values[:], 1
    remaining = set(range(q))
    cycles = []
    while remaining:
        start = min(remaining)
        cycle = [start]
        remaining.remove(start)
        r = 2 * start % q
        while r != start:
            cycle.append(r)
            remaining.remove(r)
            r = 2 * r % q
        cycles.append(cycle)
    full_period = max(map(len, cycles))
    denominator = 2**full_period - 1
    output = [0] * q
    for cycle in cycles:
        d = len(cycle)
        check(full_period % d == 0, "cycle period divisibility")
        first = sum(2 ** (d - a) * values[cycle[a % d]]
                    for a in range(1, d + 1))
        first *= denominator // (2**d - 1)
        output[cycle[0]] = first
        for e in range(1, d):
            output[cycle[e]] = 2 * output[cycle[e - 1]] - denominator * values[cycle[e]]
        check(2 * output[cycle[-1]] - denominator * values[cycle[0]] == first,
              "cyclic geometric recurrence")
    check(min(output) >= 0, "negative exact mass")
    check(sum(output) == denominator * sum(values), "geometric mass")
    return primitive(output, denominator)


def noise_law(n, cache):
    old, old_denominator = law(max(0, n - 2), cache)
    q = 3**n
    noise = [0] * q
    for s, mass in enumerate(old):
        for digit, weight in [(-1, 1), (0, 14), (1, 1)]:
            noise[(9 * s + digit) % q] += weight * mass
    return noise, 16 * old_denominator


def law(n, cache):
    if n in cache:
        return cache[n]
    noise, noise_denominator = noise_law(n, cache)
    q = 3**n
    first, d1 = geometric(noise)
    second, d2 = geometric(first)
    result = primitive(second, noise_denominator * d1 * d2)
    check(sum(result[0]) == result[1], "probability law")
    check(all(result[0][r] == result[0][-r % q] for r in range(q)), "negation")
    cache[n] = result
    return result


def convolve(a, b):
    """Kronecker convolution with a proved no-carry radix, then cyclic fold."""
    q = len(a)
    check(q == len(b), "convolution moduli")
    k = (sum(a) * sum(b)).bit_length() + 1
    packed_a = sum(value << (k * i) for i, value in enumerate(a))
    packed_b = sum(value << (k * i) for i, value in enumerate(b))
    product = packed_a * packed_b
    mask = (1 << k) - 1
    out = [0] * q
    for i in range(2 * q - 1):
        out[i % q] += product & mask
        product >>= k
    check(product == 0, "convolution radix overflow")
    check(sum(out) == sum(a) * sum(b), "convolution total mass")
    return out


def power(a, p):
    result = [1] + [0] * (len(a) - 1)
    base = a
    while p:
        if p & 1:
            result = convolve(result, base)
        p >>= 1
        if p:
            base = convolve(base, base)
    return result


def moment_of_law(a, denominator, p):
    values = power(a, p)
    q = len(a)
    # Sum over primitive frequencies, using the exact Ramanujan sum.
    out = Fraction((q // 3) * (2 * values[0] - values[q // 3] - values[2 * q // 3]),
                   denominator**p)
    check(out >= 0, "nonnegative primitive moment")
    return out


def primitive_moment(n, p, cache):
    return moment_of_law(*law(n, cache), p)


def root_lower(value, p, radix=10**8):
    lo, hi = 0, radix
    while Fraction(hi, radix)**p <= value:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if Fraction(mid, radix)**p <= value:
            lo = mid
        else:
            hi = mid
    return Fraction(lo, radix)


def branch_law(n, digits, cache):
    old, old_denominator = law(max(0, n - 2), cache)
    q = 3**n
    values = [0] * q
    for s, mass in enumerate(old):
        for digit in digits:
            values[(9 * s + digit) % q] += mass
    first, d1 = geometric(values)
    second, d2 = geometric(first)
    return primitive(second, len(digits) * old_denominator * d1 * d2)


def run():
    global CHECKS
    CHECKS = 0
    cache = {0: ([1], 1)}
    for n in range(1, 5):
        values, denominator = law(n, cache)
        if n > 1:
            small, small_denominator = law(n - 1, cache)
            q_small = 3 ** (n - 1)
            for r in range(q_small):
                projected = sum(values[r::q_small])
                check(projected * small_denominator == small[r] * denominator,
                      "consistent ternary projection")
    rows = []
    for p in [1, 2, 8, 32]:
        previous = None
        for n in [2, 4]:
            total = primitive_moment(n, p, cache)
            before = moment_of_law(*noise_law(n, cache), p)
            check(before >= total, "exact Jensen smoothing loss")
            if p == 1:
                check(total == 2 * 3 ** (n - 1) * Fraction(7, 8) ** (n // 2),
                      "exact mean")
            if p == 32 and previous is not None:
                check(total < previous, "actual 32nd moment contracts at n=4")
                check(3 * total < previous, "actual n=4 paid ratio below one third")
            rows.append({"n": n, "p": p, "total_primitive_moment": float(total),
                         "paid_ratio": float(total / previous) if previous else None,
                         "before_smoothing": float(before),
                         "pre_paid_ratio": float(before / previous) if previous else None,
                         "smoothing_loss": float(before - total),
                         "numerator_bits": total.numerator.bit_length(),
                         "denominator_bits": total.denominator.bit_length()})
            previous = total
    # The finite cyclic Pascal formula is independently summed by residues.
    for period in range(1, 21):
        denominator = (2**period - 1)**2
        weights = [2 ** (period - t) * ((t - 1) * (2**period - 1) + period)
                   for t in range(1, period + 1)]
        check(sum(weights) == denominator, "Pascal cyclic law total")
        for t, weight in enumerate(weights, 1):
            partial = sum(Fraction(t + k * period - 1, 2 ** (t + k * period))
                          for k in range(10))
            exact = Fraction(weight, denominator)
            check(partial <= exact, "Pascal partial sum")
    result = {"checks": CHECKS, "rows": rows,
              "scope": "Exact n=1..4 laws; p=1,2,8,32 moments at n=2,4 only."}
    p = 32
    old_total = primitive_moment(2, p, cache)
    total = primitive_moment(4, p, cache)
    zero_law = branch_law(4, [0], cache)
    unit_law = branch_law(4, [-1, 1], cache)
    zero_moment = moment_of_law(*zero_law, p)
    zero_contribution = Fraction(7, 8)**p * zero_moment
    check(zero_contribution <= 9 * Fraction(7, 8)**p * old_total,
          "all-zero branch Holder bound")
    unit_values, unit_denominator = unit_law
    zero_values, zero_denominator = zero_law
    check(all(v == 0 or r % 9 == 0 for r, v in enumerate(zero_values)),
          "zero branch support")
    check(all(v == 0 or r % 3 != 0 for r, v in enumerate(unit_values)),
          "unit branch support")
    check(9 * Fraction(7, 8)**16 > 1 and 9 * Fraction(7, 8)**17 < 1,
          "first integer moment beyond the Jensen obstruction")
    result["mixed_branch_test"] = {
        "p": p, "n": 4,
        "zero_contribution_ratio": float(zero_contribution / old_total),
        "zero_upper_ratio": float(9 * Fraction(7, 8)**p),
        "remaining_signed_ratio": float((total - zero_contribution) / old_total),
        "all_nonzero_branch_moment": float(moment_of_law(*unit_law, p)),
        "standing": "The unbounded-conductor mixed-branch estimate is open.",
    }
    def all_powers(values):
        out = [[1] + [0] * (len(values) - 1)]
        for _ in range(p):
            out.append(convolve(out[-1], values))
        return out
    a_powers, b_powers = all_powers(zero_values), all_powers(unit_values)
    terms = []
    total_expansion = Fraction(0)
    raw_two = None
    for k in range(p + 1):
        mixed = convolve(a_powers[p-k], b_powers[k])
        raw = Fraction(27 * (2 * mixed[0] - mixed[27] - mixed[54]),
                       zero_denominator**(p-k) * unit_denominator**k)
        weighted = comb(p, k) * Fraction(7, 8)**(p-k) * Fraction(1, 8)**k * raw
        if k == 1:
            check(raw == 0, "one unit branch cannot return to a multiple of three")
        if k == 2:
            raw_two = raw
        total_expansion += weighted
        terms.append({"unit_branches": k, "ratio": float(weighted / old_total),
                      "sign": (weighted > 0) - (weighted < 0)})
    check(total_expansion == total, "complete exact binomial branch expansion")
    result["mixed_branch_terms"] = terms
    a_low = root_lower(zero_moment / old_total, p)
    b_low = root_lower(moment_of_law(*unit_law, p) / old_total, p)
    x, y = Fraction(7, 8) * a_low, Fraction(1, 8) * b_low
    holder_lower = (x+y)**p - p*x**(p-1)*y
    check(holder_lower > 1, "separate Holder norms do not certify even this actual cell")
    result["mixed_branch_test"]["separate_holder_lower_bound"] = float(holder_lower)
    higher_weight = 1 - Fraction(7, 8)**p - p*Fraction(7, 8)**(p-1)*Fraction(1, 8)
    check(raw_two < Fraction(4, 5)*old_total,
          "actual n=4 quadratic supplier is below four fifths")
    quadratic_upper = 9*Fraction(7, 8)**p + higher_weight*raw_two/old_total
    check(quadratic_upper < 1, "joint quadratic repair contracts in the actual n=4 cell")
    result["mixed_branch_test"]["two_unit_ratio"] = float(raw_two / old_total)
    result["mixed_branch_test"]["joint_quadratic_upper_ratio"] = float(quadratic_upper)
    candidate_upper = 9*Fraction(7, 8)**p + higher_weight*Fraction(4, 5)
    check(candidate_upper < Fraction(7, 8), "four-fifths quadratic supplier gives a rate")
    check(zero_moment > 6*old_total,
          "discarding all coarse phases cannot certify this actual cell")
    result["mixed_branch_test"]["candidate_upper_ratio"] = float(candidate_upper)
    result["mixed_branch_test"]["phase_discarding_lower_ratio"] = float(zero_moment/(6*old_total))
    result["checks"] = CHECKS
    return result
