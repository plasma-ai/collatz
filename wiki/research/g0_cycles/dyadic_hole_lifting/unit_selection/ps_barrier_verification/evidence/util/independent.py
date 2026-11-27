"""Structurally disjoint exact attacks on the frozen L2320 proof.

No author module is imported. Inputs are the retained 306-row exponent word
and finite grids defined below. Fractions and integers carry every decision.
The subject, read boundary and mathematical limits are in ../../report.md.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json
import sys

from tools import Checker

CHECK = Checker(quiet=True)
UP = ((3, 1, 1, 1), (1, 3, 1, 1), (1, 1, 3, 1), (1, 1, 1, 3))
DOWN = ((2, 4), (4, 2))


def need(ok, label):
    CHECK.check(label, bool(ok))
    if not ok:
        raise ArithmeticError(label)


def vp(value, prime):
    value = F(value)
    need(value != 0, "valuation is used only on nonzero rationals")
    answer = 0
    numerator, denominator = abs(value.numerator), value.denominator
    while numerator % prime == 0:
        numerator //= prime
        answer += 1
    while denominator % prime == 0:
        denominator //= prime
        answer -= 1
    return answer


def logarithm_interval(integer, terms=96):
    """The atanh series with a rational geometric bound on its positive tail."""
    t = F(integer - 1, integer + 1)
    lower = 2 * sum((t ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0))
    remainder = 2 * t ** (2 * terms + 1) / ((2 * terms + 1) * (1 - t * t))
    return lower, lower + remainder


def phases():
    l2, u2 = logarithm_interval(2)
    l3, u3 = logarithm_interval(3)
    lower, upper = l3 / u2, u3 / l2
    rows = []
    for period, exponent, previous, expected_r in (
        (306, 485, 53, None),
        (15601, 24727, 665, 15),
        (190537, 301994, 111202, 18),
    ):
        minimum, arg = F(1), None
        for q in range(1, period):
            a, b = q * lower, q * upper
            floor = a.numerator // a.denominator
            need(floor == b.numerator // b.denominator, "nearest-integer cell is certified")
            distance = min(a - floor, floor + 1 - b)
            if distance < minimum:
                minimum, arg = distance, q
        need(arg == previous, "minimum occurs at the previous convergent denominator")
        gap = minimum - (exponent - period * lower)
        need(gap > 0, "previous-error minus upper-convergent error is positive")
        r = 1
        while F(1, 2**r) >= gap:
            r += 1
            need(r < 256, "phase certificate search has not exhausted its cap")
        if expected_r is not None:
            need(r == expected_r, "independent rational enclosure reproduces phase exponent")
        rows.append({"K": period, "previous": arg, "r": r})
    return rows


def inverse_cycle(word):
    """Solve the return through x_i=(2^a_i*x_(i+1)-1)/3, then run backwards."""
    slope, offset = F(1), F(0)
    for a in reversed(word):
        slope *= F(2**a, 3)
        offset = (2**a * offset - 1) / 3
    need(slope > 1, "positive inverse-return multiplier")
    start = offset / (1 - slope)
    states = [F(0)] * len(word)
    state = start
    for j in reversed(range(len(word))):
        state = (2 ** word[j] * state - 1) / 3
        states[j] = state
    need(state == start, "inverse construction closes exactly")
    denominator = states[0].denominator
    for j, state in enumerate(states):
        need(state > 0 and state.numerator % 2 == 1, "positive odd rational state")
        need(state.denominator == denominator and gcd(denominator, 6) == 1,
             "common reduced denominator is prime to six")
        need(3 * state + 1 == 2 ** word[j] * states[(j + 1) % len(word)],
             "inverse-generated states satisfy literal forward rows")
    return states


def floor_height(value):
    h = value.numerator.bit_length() - value.denominator.bit_length()
    scale = F(2**h) if h >= 0 else F(1, 2 ** (-h))
    return h - int(value < scale)


def block_offset(word):
    # Sum the independent contribution of each constant at the block's end.
    return sum((F(3 ** (len(word) - j - 1), 2 ** sum(word[j:]))
                for j in range(len(word))), F(0))


def content_and_tails():
    # New vectors include a zero component, a nonzero formal constant,
    # a full 2*3 scaling, and the zero vector, in addition to mixed unit choices.
    vectors = (
        (1, -2, 3, -2), (3, -2, 1, -2), (1, -9, 3, 5),
        (9, -8, -3, 2), (81, -64, -81, 64),
        (81, -64, 1, -18), (81, -64, 0, 0),
        (6, -12, 18, -12), (0, 0, 0, 0),
    )
    multiplier = F(81, 64)
    groups = defaultdict(Counter)
    coverage = Counter()
    for choices in product(range(4), range(4), range(4), range(4),
                           range(2), range(2), range(2)):
        word = tuple(a for c in choices[:4] for a in UP[c])
        word += tuple(a for c in choices[4:] for a in DOWN[c]) + (1, 4)
        states = inverse_cycle(word)
        beta0, beta1 = block_offset(UP[choices[0]]), block_offset(UP[choices[3]])
        for number, (a, b, c, d) in enumerate(vectors):
            left = (a + b * multiplier, c + d * multiplier)
            right = (a / multiplier + b, c / multiplier + d)
            constant_left = b * beta0 + d * beta1
            constant_right = -a * beta0 / multiplier - c * beta1 / multiplier
            value = a * states[0] + b * states[4] + c * states[12] + d * states[16]
            need(value == left[0] * states[0] + left[1] * states[12] + constant_left,
                 "closed-form left elimination")
            need(value == right[0] * states[4] + right[1] * states[16] + constant_right,
                 "closed-form right elimination")
            coverage["evaluations"] += 1
            if not any((*left, constant_left)):
                need(value == 0 and not any((*right, constant_right)), "formal zero in both views")
                coverage["formal_zero"] += 1
                continue
            s2 = min(vp(z, 2) for z in (*right, constant_right) if z)
            s3 = min(vp(z, 3) for z in (*left, constant_left) if z)
            need(min(s2, s3) >= 0, "whole-partition contents are nonnegative")
            gamma = 2**s2 * 3**s3
            for lead in left:
                if lead:
                    need((lead * 64 / gamma).denominator == 1,
                         "full common content divides each integer leading numerator")
            if not any(left):
                need(value.denominator == 1, "vanishing components leave an integer constant")
                coverage["nonzero_formal_constant"] += bool(value)
            if bool(left[0]) != bool(left[1]):
                coverage["one_zero_component"] += 1
            group = groups[number, choices[0], choices[3]]
            group["count"] += 1
            group["tail2"] += value == 0 or vp(value, 2) - s2 >= 12
            group["tail3"] += value == 0 or vp(value, 3) - s3 >= 4
            unit2 = [i for i, z in enumerate(right) if z and vp(z, 2) == s2]
            unit3 = [i for i, z in enumerate(left) if z and vp(z, 3) == s3]
            group["den2"] = 16 if 0 in unit2 else 4 if 1 in unit2 else 0
            group["den3"] = 4 if 1 in unit3 else 2 if 0 in unit3 else 0
    for group in groups.values():
        for p in (2, 3):
            denominator = group[f"den{p}"]
            need(group[f"tail{p}"] * denominator <= group["count"]
                 if denominator else group[f"tail{p}"] == 0,
                 "conditional tail respects the selected disjoint cylinder atom")
    coverage["contexts"] = len(groups)
    need(coverage["evaluations"] == 2048 * len(vectors), "complete independent grid")
    need(coverage["formal_zero"] > 0 and coverage["nonzero_formal_constant"] > 0
         and coverage["one_zero_component"] > 0, "degenerate cases were exercised")
    return dict(coverage)


def primitive(coefficients):
    divisor = gcd(*coefficients)
    return tuple(c // divisor for c in coefficients) if divisor else tuple(coefficients)


def triangle(states, labels):
    """Solve the two linear kernel equations over Q, then clear denominators."""
    hs = [floor_height(x) for x in states]
    top = max(hs[j] for j in labels)
    labels = sorted(labels, key=lambda j: states[j] * 2 ** (top - hs[j]))
    weights = [2 ** (top - hs[j]) for j in labels]
    if len(set(weights)) == 1:
        small = (1, -2, 1)
    else:
        pivot = next(j for j in range(3) if weights[(j + 1) % 3] != weights[(j + 2) % 3])
        second, third = (pivot + 1) % 3, (pivot + 2) % 3
        rational = [F(0)] * 3
        rational[pivot] = 1
        rational[second] = F(weights[third] - weights[pivot], weights[second] - weights[third])
        rational[third] = -1 - rational[second]
        denominator = lcm(*(x.denominator for x in rational))
        small = primitive([int(denominator * x) for x in rational])
        need(sum(small) == sum(c * w for c, w in zip(small, weights)) == 0,
             "rational kernel solves both canonical equations")
    result = [0] * len(states)
    for label, coefficient in zip(labels, small):
        result[label] = coefficient
    return tuple(result)


def presentations():
    multipliers = [(p, q) for p in range(-3, 4) for q in range(1, 4)
                   if p and gcd(p, q) == 1]
    reference = None
    coverage = Counter()
    for high in (8, 64, 1024):
        states = [F(17 + 2 * i, 16) for i in range(5)] + [F(31, 16) * 2**high]
        heights = [floor_height(x) for x in states]
        low_forms = set()
        for labels in combinations(range(6), 3):
            tri = triangle(states, labels)
            for t in labels:
                for s in range(6):
                    if s == t or heights[s] != heights[t]:
                        continue
                    for p, q in multipliers:
                        actual = [q * c for c in tri]
                        actual[s] += p
                        actual[t] -= p
                        divisor = gcd(*actual)
                        actual = primitive(actual)
                        coverage["presentations"] += 1
                        coverage["nontrivial_gcd"] += divisor > 1
                        coverage["zero_vector"] += not any(actual)
                        if actual[5] == 0:
                            low_forms.add(actual[:5])
                        need(sum(actual) == 0, "primitive combined form retains coefficient sum zero")
            if 5 in labels:
                need(tri[5] == 0, "unequal-height presentation label is inactive")
        if reference is None:
            reference = low_forms
        need(low_forms == reference, "high inactive presentations introduce no new low coefficient recipes")
    need(coverage["nontrivial_gcd"] > 0 and coverage["zero_vector"] > 0,
         "gcd removal and zero-vector cases were exercised")
    # Attaching at an inactive label makes its same-height pair active.
    states = [F(17, 16), F(19, 16), F(21, 16) * 2**64, F(23, 16) * 2**64]
    tri = triangle(states, (0, 1, 2))
    need(tri[2] == 0, "attachment fixture starts with a zero coefficient")
    for p, q in multipliers:
        actual = [q * c for c in tri]
        actual[3] += p
        actual[2] -= p
        actual = primitive(actual)
        need(actual[2] and actual[3], "attachment charges both previously high presentation labels")
    return dict(coverage, distinct_low_forms=len(reference))


def literal_peak_and_vanishing(assets):
    word = json.loads((assets / "word_306_1.json").read_text())
    states = inverse_cycle(word)
    need(min(map(floor_height, states)) == 11 and max(map(floor_height, states)) == 38,
         "inverse-derived 306-row height range")
    need(len(set(states)) == 306 and states[0].denominator > 1,
         "literal source is proper and has primitive state period")
    slopes, offsets = [F(1)], [F(0)]
    for a in word:
        slopes.append(slopes[-1] * F(3, 2**a))
        offsets.append((3 * offsets[-1] + 1) / 2**a)
    count = 0
    for i in range(288):
        for j in range(288, 304):
            ratio = slopes[j] / slopes[i]
            offset = offsets[j] - ratio * offsets[i]
            need(states[j] == ratio * states[i] + offset, "peak transfer matches inverse source")
            need(0 <= offset <= 35 * ratio + 1 <= 512 * (1 + ratio),
                 "every sampled peak arc satisfies the affine bound")
            count += 1
    ratio = slopes[300] / slopes[4]
    q = 296
    need(vp(ratio, 3) == q, "exact logarithm vanishing has the forbidden large valuation")
    need(states[300] - ratio * states[4] > 0,
         "exact homogeneous cancellation still leaves a positive affine offset")
    for a, b in product(range(1, 25), repeat=2):
        small_ratio = F(a, b)
        if q > abs(vp(small_ratio, 3)):
            need(ratio != small_ratio, "valuation guard excludes exact vanishing for small ratios")
    return {"peak_arcs": count, "vanishing_guard_ratios": 24**2}


def main():
    assets = Path(sys.argv[1])
    results = {}
    for name, action in (
        ("phases", phases),
        ("content_tails", content_and_tails),
        ("presentations", presentations),
        ("literal_peak", lambda: literal_peak_and_vanishing(assets)),
    ):
        results[name] = action()
        print(json.dumps({name: results[name]}, sort_keys=True), flush=True)
    return CHECK.finish()


if __name__ == "__main__":
    raise SystemExit(main())
