"""A nonbinary obstruction to every shorter positive synchronous mixture."""

from fractions import Fraction as F
from math import gcd

from .trace_and_binary import phases, period, require, numerator


def blocks(t, a):
    b = a - t
    return [tuple(1 + ((i + 1) * 3 * b + r * t) // (3 * t)
                  - (i * 3 * b + r * t) // (3 * t) for i in range(t))
            for r in range(3)]


def mechanical(t, a):
    return tuple(((i + 1) * a) // t - (i * a) // t for i in range(t))


def affine_repair(word, target):
    source, output = phases(word), phases(target)
    q, d = source[0].denominator, output[0].denominator
    require(q % d == 0, "target denominator not available")
    coefficient = ((q // d) * output[0].numerator
                   * pow(source[0].numerator, -1, q)) % q
    source_prefix, target_prefix = 0, 0
    coefficients, offsets = [], []
    for i in range(len(word) + 1):
        exponent = source_prefix - target_prefix
        scale = F(1 << exponent) if exponent >= 0 else F(1, 1 << -exponent)
        weight = coefficient * scale
        offset = output[i % len(target)] - weight * source[i % len(word)]
        require(offset.denominator & (offset.denominator - 1) == 0,
                "affine offset is not dyadic")
        coefficients.append(weight)
        offsets.append(offset)
        if i < len(word):
            source_prefix += word[i]
            target_prefix += target[i % len(target)]
    require(coefficients[-1] == coefficients[0] and offsets[-1] == offsets[0],
            "affine return")
    for i in range(len(word)):
        literal = 1 << target[i % len(target)]
        require(literal * coefficients[i + 1] == (1 << word[i]) * coefficients[i],
                "homogeneous affine transport")
        require(literal * offsets[i + 1] == 3 * offsets[i] + 1 - coefficients[i],
                "inhomogeneous affine transport")
    require(max(output) < max(source) and min(output) > 3, "actual target decrease")
    require(min(offsets) < 0, "repair did not leave the positive-mixture class")
    return {"initial_coefficient": coefficient, "initial_offset": str(offsets[0]),
            "largest_coefficient_denominator": max(x.denominator for x in coefficients),
            "largest_offset_denominator": max(x.denominator for x in offsets),
            "literal_rows_checked": len(word), "target_denominator": d,
            "source_denominator_multiple": q // d}


def direct_fixture(t=306, a=485):
    require(gcd(t, a) == 1 and 3 ** t < 2 ** a and a < 2 * t, "critical cell")
    rows = blocks(t, a)
    require(all(sum(row) == a for row in rows), "block totals")
    require(all(any(rows[r][i] > 1 for r in range(3)) for i in range(t)),
            "base support cover")
    removed = [i for i in range(1, t) if rows[0][i] == 2
               and (rows[1][i] == 2 or rows[2][i] == 2)][:4]
    require(len(removed) == 4 and rows[0][0] == 1, "local perturbation")
    modified = list(rows[0])
    modified[0] += 4
    for i in removed:
        modified[i] -= 1
    word = tuple(modified) + rows[1] + rows[2]
    require(sum(word) == 3 * a and period(word) == len(word), "primitive totals")
    cover = [max(word[i + r * t] for r in range(3)) for i in range(t)]
    require(min(cover) >= 2 and word.count(5) == 1, "nonbinary full support cover")
    # Every cyclic prefix deviation is the difference of two errors below.
    error = [0]
    running = 0
    for i, e in enumerate(word, 1):
        running += e
        error.append(t * running - a * i)
    require(max(error) - min(error) <= 6 * t, "uniform prefix-error bound")
    values = phases(word)
    lower = F(t * 3 ** t, 192 * ((1 << a) - 3 ** t))
    require(min(values) > lower > 1500 and min(values) > 8000, "large-minimum guard")
    shift_maxima = {}
    for shift in (t, 2 * t):
        expected = shift * a // t
        total = sum(word[:shift])
        largest = abs(total - expected)
        for i in range(len(word) - 1):
            total += word[(i + shift) % len(word)] - word[i]
            largest = max(largest, abs(total - expected))
        shift_maxima[shift] = largest
    require(min(shift_maxima.values()) > 2, "older max-two exclusion applies")
    direct_d = (1 << a) - 3 ** t
    target = mechanical(t, a)
    require(gcd(direct_d, numerator(target)) == 1, "mechanical gcd control")
    # The finite perturbation is unchanged throughout this exact slope interval.
    low, high = F(5849, 10000), F(5850, 10000)
    for i in range(max(removed) + 2):
        for r in range(3):
            for j in (i, i + 1):
                require((j * low + F(r, 3)).__floor__()
                        == (j * high + F(r, 3)).__floor__(), "unstable local pattern")
    require(2 ** 15849 < 3 ** 10000 < 2 ** 15850, "critical slope interval")
    return {"K": len(word), "A": sum(word), "t": t, "a": a,
            "word": word, "removed_positions": removed,
            "support_cover_minimum": min(cover), "eligible_shift_maxima": shift_maxima,
            "scaled_prefix_error_span": max(error) - min(error),
            "q": values[0].denominator, "minimum": str(min(values)),
            "maximum": str(max(values)), "uniform_minimum_lower_bound": str(lower),
            "source_gcd_with_target_conductor": gcd(direct_d, numerator(word)),
            "mechanical_target_minimum": str(min(phases(target))),
            "mechanical_target_maximum": str(max(phases(target))),
            "affine_repair": affine_repair(word, target)}
