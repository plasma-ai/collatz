"""Reconstruct all marked small folds and their periodic odd-denominator tests."""

from fractions import Fraction
from math import lcm

from words import (carry, compositions, cycle, odd_part, primitive_period,
                   require)


def order_two(modulus):
    if modulus == 1:
        return 1
    residue, order = 2 % modulus, 1
    while residue != 1:
        residue = residue * 2 % modulus
        order += 1
        require(order <= 1000000, "finite multiplicative order bound")
    return order


def reflected_checks(sources):
    quotient_examples = {}
    repaired = []
    for src in sources:
        b, word, xs = src["b"], src["e"], src["x"]
        require(len(word) % 2 == sum(word) % 2 == 0, "even split")
        k, a = len(word) // 2, sum(word) // 2
        small_d, big_e = 2**a - 3**k, 2**a + 3**k
        ds = [sum(word[(i + j) % (2 * k)] for j in range(k)) - a for i in range(2 * k)]
        z = [Fraction(2)**ds[i] * xs[(i + k) % (2 * k)] for i in range(2 * k)]
        ns = [xs[i] + z[i] for i in range(2 * k)]
        ms = [z[i] - xs[i] for i in range(2 * k)]
        nu, mu = [n / b for n in ns], [m / b for m in ms]
        for i in range(2 * k):
            first = [word[(i + j) % (2 * k)] for j in range(k)]
            second = [word[(i + k + j) % (2 * k)] for j in range(k)]
            require(small_d * nu[i] == carry(first) + Fraction(2)**ds[i] * carry(second),
                    "sum quotient identity")
            require(big_e * mu[i] == carry(first) - Fraction(2)**ds[i] * carry(second),
                    "difference quotient identity")
            j = (i + 1) % (2 * k)
            require(2**word[i] * nu[j] == 3 * nu[i] + 1 + Fraction(2)**ds[i], "sum row")
            require(2**word[i] * mu[j] == 3 * mu[i] + Fraction(2)**ds[i] - 1, "difference row")
        quotient_examples[(b, xs[0])] = (nu[0], mu[0])
        if k > 8:
            continue
        targets = []
        for f in compositions(k, a):
            if b * carry(f) % small_d == 0:
                targets.append(f)
        moduli = [odd_part(m.numerator) for m in ms[:k]]
        modulus = lcm(*moduli)
        order = order_two(modulus)
        successes, unscaled = [], 0
        for f in targets:
            ys = cycle(f, b)
            require(all(y.denominator == 1 for y in ys), "every target rotation is integral")
            heights, height = [], 0
            for i in range(2 * k):
                heights.append(height)
                height += f[i % k] - word[i]
            require(height == 0, "full exponent seam")
            floor = min(heights)
            heights = [h - floor for h in heights]
            rs = [ys[i % k] * 2**heights[i] for i in range(2 * k)]
            require(rs[k] == Fraction(2)**(-ds[0]) * rs[0], "reflected seam")
            for i in range(2 * k):
                require(3 * rs[i] + b * 2**heights[i] ==
                        2**word[i] * rs[(i + 1) % (2 * k)], "lifted clock row")
            congruences = []
            for r, n, m in zip(rs[:k], ns[:k], ms[:k]):
                den = lcm(n.denominator, m.denominator)
                numerator_m = int(m * den)
                congruences.append((int(2 * r * den), int(n * den), odd_part(numerator_m)))
            scales = []
            residue = 1
            for t in range(order):
                if all((coefficient * residue - constant) % mod == 0
                       for coefficient, constant, mod in congruences):
                    scales.append(t)
                residue = 2 * residue % modulus
            lambdas = [(2 * rs[i] - ns[i]) / ms[i] for i in range(k)]
            require((0 in scales) == all(odd_part(v.denominator) == 1 for v in lambdas),
                    "unscaled odd-denominator equivalence")
            unscaled += int(0 in scales)
            if scales:
                successes.append(f)
                if b == 233 and xs[0] == 1015:
                    require(scales[0] == 22, "retained repairing scale")
                    scaled = [(2 * 2**22 * rs[i] - ns[i]) / ms[i] for i in range(k)]
                    require(all(v.denominator == 1 for v in scaled), "integer repaired coefficients")
                    require(f == [1, 1, 1, 1, 5, 2, 1, 1], "retained target word")
                    require(ys == [2935, 4519, 6895, 10459, 15805, 1489, 1175, 1879],
                            "retained repaired target")
                    require(scaled == [845341199, -650783113, -330983961, -251034173,
                                       -227608477, -214431523, -338424499, -541191179],
                            "retained integer coefficients")
                    for i in range(k):
                        next_lambda = scaled[i + 1] if i + 1 < k else -scaled[0]
                        require(2**word[i] * mu[i + 1] * next_lambda ==
                                2**(heights[i] + 23) - 1 - Fraction(2)**ds[i] +
                                3 * scaled[i] * mu[i], "repaired recurrence and seam")
                    repaired.append((primitive_period(word), primitive_period(f), max(xs), max(ys)))
        if "scale_expectation" in src:
            expected = src["scale_expectation"]
            require((modulus, order, len(targets), len(successes)) ==
                    (expected["modulus"], expected["order"], expected["marked_words"],
                     expected["successful_words"]), "complete all-scale native result")
        else:
            require(not targets, "empty small reduced class")
        require(unscaled == 0, "no unscaled dyadic coefficient fold on these sources")
    require(quotient_examples[(233, 647)] == (Fraction(11051, 1864), Fraction(3, 8)),
            "negative height gives dyadic, not unscaled integer, quotient")
    require(quotient_examples[(59, 217)] == (Fraction(15, 2), Fraction(17, 118)),
            "opposite one-sided admission control")
    require(repaired == [(16, 8, 11005, 15805)], "original rank falls while maximum rises")
