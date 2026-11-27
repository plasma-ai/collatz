"""Check source-closed arithmetic and delayed integral decoder certificates.

Run from the repository root:
    uv run --no-sync python wiki/research/models_computation/native_offset_descent/closed_decoders/evidence/main.py

Exact integers, Fraction and SymPy resultants; dependencies are the prepared
repository environment and tools.Checker/evidence_parser. Inputs are explicit
below, with no private paths, search caches or saved success output. Expected
runtime: under one minute. Default and --quick have identical full coverage.
All checks remain active under python -O. The symbolic proofs supply the
unbounded quantifiers; finite replay does not prove ordinary-source coverage.
"""

from fractions import Fraction as F
from itertools import accumulate
from math import gcd

import sympy

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
A, B = (1, 2), (1, 2, 4)
P, R, T = (3, 2, 1, 1, 1), (5, 2, 1, 1, 1), (3, 2)
V = (3, 2, 1, 1, 2, 1, 1, 3, 4, 1, 5)
H = (F(23, 24), F(-5, 24))


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def v2(value):
    value = F(value)
    if not value:
        raise ValueError("valuation of zero")
    n, d = abs(value.numerator), value.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def numerator(word, coefficient=3, modulus=None):
    result, power = 0, 1
    for exponent in word:
        result = coefficient * result + power
        power <<= exponent
        if modulus:
            result %= modulus
            power %= modulus
    return result


def affine(word):
    return F(3**len(word), 2**sum(word)), F(numerator(word), 2**sum(word))


def compose(left, right):
    return left[0] * right[0], left[0] * right[1] + left[1]


def at(row, value):
    return row[0] * value + row[1]


def charges(word, initial=(F(1), F(0))):
    rows = []
    slope, constant = initial
    for exponent in word:
        slope, constant = 3 * slope, 3 * constant + 1
        rows.append((slope, constant))
        slope, constant = slope / 2**exponent, constant / 2**exponent
    return rows


def dominates(big, small, floor):
    return big[0] >= small[0] and at(big, floor) >= at(small, floor)


def cycle(word, coefficient=3, offset=1):
    conductor = 2**sum(word) - coefficient**len(word)
    x = F(offset * numerator(word, coefficient), conductor)
    start, labels = x, []
    for exponent in word:
        require(x > 0 and v2(x) == 0, "positive odd rational cycle label")
        labels.append(x)
        raw = coefficient * x + offset
        require(raw > 0 and v2(raw) == exponent, "exact native cycle valuation")
        x = raw / 2**exponent
    require(x == start, "cycle closure")
    return labels


def height(word):
    return 3 * max(cycle(word)) + 1


def peel(value, length, total, coefficient=3):
    value = F(value)
    if value.denominator != 1:
        return None, (length, value, ())
    value, used, prefix = int(value), 0, []
    for remaining in range(length, 1, -1):
        difference = value - coefficient**(remaining - 1)
        if difference <= 0:
            return None, (remaining, value, tuple(prefix))
        exponent = v2(difference)
        if exponent < 1:
            return None, (remaining, value, tuple(prefix))
        prefix.append(exponent)
        used += exponent
        value = difference // 2**exponent
    if value != 1 or used >= total:
        return None, (1, value, tuple(prefix))
    return tuple(prefix + [total - used]), None


def transform(word, scale):
    d = 2**sum(word) - 3**len(word)
    value = F(scale, 48) * (numerator(word) + 5 * d) - 5 * d
    require(value.denominator == 1, "integral transformed block numerator")
    return peel(value, len(word), sum(word))[0]


def compositions(length, total):
    if length == 1:
        yield (total,)
    else:
        for first in range(1, total - length + 2):
            for tail in compositions(length - 1, total - first):
                yield (first,) + tail


def bezout(a, b):
    old_r, r, old_s, s, old_t, t = a, b, 1, 0, 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    require(old_r == 1, "primitive Bezout inputs")
    return old_s, old_t


def level_relation(word):
    n, total = len(word), sum(word)
    d, conductor = gcd(n, total), 2**total - 3**n
    m, e = n // d, total // d
    alpha, beta = bezout(m, e)
    z = pow(2, e, conductor) * pow(3, -m, conductor) % conductor
    t = pow(2, alpha, conductor) * pow(3, beta, conductor) % conductor
    require(pow(z, d, conductor) == 1, "two-generator torsion")
    require(pow(t, m, conductor) == 2 * pow(z, -beta, conductor) % conductor,
            "two-generator binary power")
    require(pow(t, e, conductor) == 3 * pow(z, alpha, conductor) % conductor,
            "two-generator ternary power")
    prefixes = (0,) + tuple(accumulate(word))
    cut = min(range(n), key=lambda j: m * prefixes[j] - e * j)
    word = word[cut:] + word[:cut]
    prefix, q, levels = 0, 0, {}
    for j, exponent in enumerate(word):
        discrepancy = m * prefix - e * j
        rho, k = discrepancy % m, discrepancy // m
        require(k >= 0 and (j + beta * rho) % m == 0,
                "valid nonprimitive level and track")
        eta = (j + beta * rho) // m
        q += pow(2, k, conductor) * pow(t, rho, conductor) * pow(z, eta, conductor)
        levels[rho] = k
        prefix += exponent
    factor = (pow(t, e * (n - 1), conductor) *
              pow(z, -alpha * (n - 1), conductor))
    require((numerator(word) - factor * q) % conductor == 0, "exact word relation")
    if d == 1:
        levels = [levels[i] for i in range(n)]
        coefficients = [2**(levels[-1] + 1) - 1] + [
            2**levels[i - 1] - 2**levels[i] for i in range(1, n)]
        require(gcd(t - 1, conductor) == 1, "primitive relation multiplier unit")
        relation = sum(c * pow(t, i, conductor) for i, c in enumerate(coefficients))
        require((relation - (t - 1) * q) % conductor == 0, "reduced level relation")
        changes = sum(c != 0 for c in coefficients)
        require(changes != 2 and ((changes == 1) == (max(levels) == 0)),
                "primitive one-change and two-change classification")
        return levels
    return None


def arithmetic_checks():
    count = 0
    for n in range(3, 9):
        for total in range(n, 2 * n):
            if 2**total <= 3**n:
                continue
            for word in compositions(n, total):
                level_relation(word)
                count += 1
    require(count == 7835, "complete declared all-word relation window")
    word = (2, 2, 1) * 2
    require(numerator(word) == 2183 and gcd(2183, 295) == 59,
            "repeated mechanical full-conductor correction")
    require(cycle(word)[0] == F(37, 5), "primitive reduced mechanical denominator")

    n, total = 7621, 12079
    conductor = 2**total - 3**n
    require(gcd(n, total) == 1 and conductor % 95 == 0 and
            3**n - 2**n > 100 * conductor > 0, "high-root exact type and common floor")
    prefixes = [(j * total + n - 1) // n for j in range(n + 1)]
    mechanical = tuple(prefixes[j + 1] - prefixes[j] for j in range(n))
    indices = (2, 4, 7, 9)
    require(all(mechanical[i:i + 2] == (1, 2) for i in indices),
            "four disjoint mechanical switches")
    increments = [pow(3, n - 2 - i, 5) * pow(2, prefixes[i + 1], 5) % 5
                  for i in indices]
    require(increments == [1, 2, 2, 4] and numerator(mechanical, modulus=5) == 1,
            "independent switch increments")
    altered = list(mechanical)
    for i in (4, 7):
        altered[i:i + 2] = (2, 1)
    require(sum(altered) == total and numerator(altered, modulus=5) == 0,
            "explicit nonempty divisor class")

    word = (3, 2, 1, 3, 1, 1, 1)
    bound = max(cycle(word))
    require(numerator(word) % 23 == 0, "norm witness belongs to divisor class")
    for candidate in compositions(7, 12):
        if numerator(candidate) % 23 == 0:
            require(max(cycle(candidate)) >= bound, "norm witness is a class minimum")
    levels = level_relation(word)
    require(levels == [0, 2, 1, 1, 1, 0, 0], "norm witness level vector")
    x = sympy.Symbol("x")
    relation = sympy.rem((x - 1) * sum(2**k * x**i for i, k in enumerate(levels)),
                        x**7 - 2, x)
    require(relation == 1 - 3 * x + 2 * x**2 + x**5, "exact failed-norm polynomial")
    require(abs(int(sympy.resultant(x**7 - 2, relation, x))) == 9821 > 1909,
            "uniform norm bound counterexample")

    source, target = (1, 1, 3) * 2, (1, 2, 2, 2, 1, 2)
    xs, ys = cycle(source), cycle(target)
    require(xs[0] == F(19, 5) and ys[0] == F(1549, 295) == (xs[0] + 306) / 59,
            "resonant affine countermodel")
    require(min(xs) > 1 and height(target) == F(7708, 295) <
            height(source) == F(152, 5) < 59, "resonance prime exceeds entire source height")
    require(xs[0].numerator * pow(xs[0].denominator, -1, 59) % 59 == 51 and
            -306 % 59 == 48 and ys[0].denominator % 59 == 0,
            "actual quotient residue failure")


def construction_checks():
    intermediate = compose(affine(P), H)
    require(intermediate == (F(1863, 2048), F(6835, 2048)), "induction intermediate map")
    require(compose(affine(A), H) == compose(H, affine(A)), "A identity")
    require(compose(affine(R), intermediate) == compose(intermediate, affine(B + A)),
            "all-k induction transition")
    require(compose(affine(T), intermediate) == compose(H, affine(B + A * 2)),
            "all-k induction exit")
    require(compose(affine(V), H) == compose(H, affine(B * 2 + A + B)),
            "compatible adjacent-B identity")
    fixed = F(3377, 781)
    require(affine(R) == (F(243, 1024), F(3377, 1024)) and
            at(affine(R), fixed) == fixed, "contracting R fixed point")
    iw = (F(5589, 128), F(-155, 128))
    require(at(iw, 1) > fixed, "all R inputs above fixed point")
    require(all(dominates((F(138), F(-14)), row, 1)
                for row in charges(P, (F(46), F(-5)))), "complete P production envelope")
    require(all(dominates((F(3), F(1)), row, fixed)
                for row in charges(R) + charges(T)), "complete R and T envelopes")
    require(dominates((F(138), F(-14)), (3 * iw[0], 3 * iw[1] + 1), 2),
            "uniform all-k envelope at ordinary B floor")
    require(all(dominates((F(207), F(-20)), row, 1)
                for row in charges(A, (F(46), F(-5)))), "complete A target envelope")
    peak = (F(150903, 1024), F(679, 1024))
    require(all(dominates(peak, row, 1) for row in charges(V, (F(46), F(-5)))),
            "complete adjacent-B target envelope")
    require(peak in charges(V, (F(46), F(-5))) and
            peak[0] < 216 and at(peak, 1) < 196, "strict adjacent-B block descent")
    for block in (A, B):
        require((F(216), F(-20)) in charges(block, (F(48), F(-5))) and
                all(dominates((F(216), F(-20)), row, 1)
                    for row in charges(block, (F(48), F(-5)))), "source block whole charge")
    require(138 < 216 and 138 * 2 - 14 < 216 * 2 - 20,
            "strict uniform short-gap block descent")
    for k in range(21):
        require(transform((B + A) * k + B + A * 2, 46) == P + R * k + T,
                "finite replay of unbounded dictionary")
    h11 = (F(89, 88), F(5, 88))
    require(compose(affine(A), h11) == compose(h11, affine(A)) and
            compose(affine((2, 1, 4)), h11) == compose(h11, affine(B)),
            "alternate prime-eleven word identities")
    require(all(dominates((F(4), F(0)), row, F(29, 5))
                for row in charges((2, 1, 4))),
            "prime-eleven B target height bound")
    require(all(dominates((F(27, 8), F(29, 8)), row, 0)
                for row in charges((2, 1, 4))),
            "exact prime-eleven B target maximum")
    require((F(9, 2) - 4 * h11[0], F(5, 2) - 4 * h11[1]) ==
            (F(5, 11), F(25, 11)), "strict prime-eleven global bound")
    require(19 * 9**10 < 64 * 8**10, "ordinary macro count inequality")
    source, target = B + A * 11, P + T + A * 9
    xs, ys = cycle(source), cycle(target)
    d = 22929365303
    require(xs[0] == F(1391644034717, d) and ys[0] == F(1328881915499, d) ==
            at(H, xs[0]), "resonant rational cut calibration")
    require(height(source) == F(6319721569484, d) >
            height(target) == F(5315527661996, d), "resonant complete height descent")
    w = (xs[0] + 5) / 48
    require(w.numerator % 11 and w.denominator % 11 and
            at(h11, xs[0]).denominator % 11 == 0, "prime-eleven distinction")
    for u, v in ((66, 5), (5853, 443)):
        n, total = 2 * u + 3 * v, 3 * u + 7 * v
        d = 2**total - 3**n
        require(3**n - 2**n > 100 * d > 0, "explicit high A/B common label floor")
        if u == 5853:
            w = F(11 * 8**u * (128**v - 27**v), 101 * d)
            require(d % 11 == 0 and w.numerator % 11 and w.denominator % 11,
                    "high resonant quotient remains an eleven-adic unit")


def shadow(word, scale, cap=1000):
    length, total = len(word), sum(word)
    d = 2**total - 3**length
    value = numerator(word) + 5 * d
    require(value % 48 == 0, "signed preimage K integral")
    start = z = F(5) + F(scale * (value // 48), 3**length)
    seen, path, exponents, thresholds = {}, [], [], []
    for _ in range(cap):
        if z == 5 and (len(exponents) - length) % 2 == 0:
            j = (len(exponents) - length) // 2
            if sum(exponents) == total + 3 * j:
                thresholds.append(max(0, j))
        if z in seen:
            return start, path, exponents, seen[z], min(thresholds, default=None)
        if z <= 0 or 3 * z - 1 <= 0:
            return start, path + [z], exponents, None, min(thresholds, default=None)
        require(v2(z) == 0, "signed preimage path has odd phases")
        seen[z] = len(path)
        path.append(z)
        a = v2(3 * z - 1)
        require(a >= 1, "signed preimage positive native exponent")
        exponents.append(a)
        z = (3 * z - 1) / 2**a
    raise ValueError("unresolved signed preimage cap; no all-tail conclusion")


def delayed_tests():
    start, path, word, _, threshold = shadow(B, 46)
    require(start == F(641, 27) and threshold == 2 and
            tuple(word[:7]) == P + T and path[:8] ==
            [F(641, 27), F(79, 9), F(19, 3), F(9), F(13), F(19), F(7), F(5)],
            "first successful signed preimage and counts")
    start, path, _, cut, threshold = shadow(B * 2, 46)
    require(start == F(82075, 729) and threshold is None and path[cut:] == [F(1)],
            "BB all-tail failure enters signed fixed point one")
    start, _, word, _, threshold = shadow(B * 2 + A + B, 46)
    require(start == F(86266657, 177147) and threshold == 0 and
            tuple(word[:11]) == V, "BBAB signed preimage supplies compatible row")
    successes = []
    for scale in range(2, 54, 2):
        _, _, _, _, threshold = shadow(B * 2, scale)
        if threshold is not None:
            successes.append((scale, threshold))
        for j in range(25):
            require((transform(B * 2 + A * j, scale) is not None) ==
                    (threshold is not None and j >= threshold),
                    "independent BB tail peeling agrees with signed criterion")
    require(successes == [(44, 1), (48, 0), (52, 0)], "complete BB scale classification")
    for scale, j, production in (
        (44, 1, (F(891, 2), F(-85, 2))), (52, 0, (F(351), F(-29)))
    ):
        out = transform(B * 2 + A * j, scale)
        require(production in charges(out, (F(scale), F(-5))) and
                production[0] > 216 and at(production, 1) > 196,
                "successful BB scales increase a complete charged production")
    for h in range(1, 7):
        _, _, _, _, threshold = shadow(B * h, 46)
        for j in range(25):
            require((transform(B * h + A * j, 46) is not None) ==
                    (threshold is not None and j >= threshold), "fixed B-cluster all-tail check")
    coupled = []
    for j in range(1, 13):
        source = B * 2 + A * j + B
        _, _, _, _, threshold = shadow(source, 46)
        if threshold is not None:
            out = transform(source + A * threshold, 46)
            require(out is not None, "coupled shadow supplies positive decoder")
            good = all(row[0] < 216 and at(row, 1) < 196
                       for row in charges(out, (F(46), F(-5))))
            coupled.append((j, threshold, good))
    require(coupled == [(1, 0, True), (8, 2, False), (9, 2, False)],
            "declared finite middle-gap classification")
    require([scale for scale in range(2, 54, 2) if transform(B, scale)] == [48] and
            transform(B, 54) == (4, 1, 2), "single B integral scales")
    coupled = []
    for scale in range(6, 54, 2):
        base = transform(B, scale)
        for j in range(1, 25):
            require((transform(A * j + B, scale) is not None) == (base is not None),
                    "finite replay of forced prepended-A recurrence")
        if scale == 48:
            continue
        for j in range(81):
            if transform(B + A * j + B, scale):
                coupled.append((scale, j))
    require(coupled == [(40, 6), (52, 0)], "declared finite two-B coupling window")
    for scale, j, tail, peak in (
        (40, 6, 20, (F(645700815, 1048576), F(-22149377, 1048576))),
        (52, 0, 26, (F(351), F(-29))),
    ):
        block = B + A * j + B
        out = transform(block, scale)
        require(peak in charges(out, (F(scale), F(-5))) and
                all(dominates((F(216), F(-20)), row, 1)
                    for row in charges(block, (F(48), F(-5)))) and
                peak[0] > 216 and at(peak, 1) > 196, "failed coupled height envelope")
        source, target = block + A * tail, out + A * tail
        require((len(source), sum(source)) == (58, 92) and min(cycle(source)) > 1 and
                height(target) > height(source), "closed rational height-increase witness")
    for offset in (-1, 3):
        for j in range(81):
            word = A * j + B
            d = 2**sum(word) - 3**len(word)
            require(peel(F(numerator(word) + offset * d, 2), len(word), sum(word))[0]
                    is None, "declared fixed-offset failure window")


def residue_state_tests():
    representatives = {
        s: next(r for r in range(-20, 0, 2) if (r + 6 * s) % 11 == 0)
        for s in range(1, 11)
    }
    accepted = []
    for s, r in representatives.items():
        na = 5 + F(8 * representatives[8 * s % 11] - 9 * r, 11)
        nb = 29 + F(128 * representatives[7 * s % 11] - 27 * r, 11)
        nten = F(55 - r, 11) * (9**10 - 8**10)
        if peel(na, 2, 3)[0]:
            accepted.append(s)
        require(peel(nb, 3, 7)[0] is None and peel(nten, 20, 30)[0] is None,
                "natural rounding B and ten-A failures")
    require(accepted == [1, 10], "natural rounding A transition classification")
    require(F(184, 65)**2 > 8, "signed ratio minimum bound")
    candidates = [u for u in range(5, 64, 2) if gcd(u, 33) == 1]
    require(len(candidates) == 18, "complete signed minimum candidate set")
    for start in candidates:
        x, seen, path, word = start, {}, [], []
        for _ in range(1000):
            if x < start:
                break
            if x in seen:
                cut = seen[x]
                require(path[cut:] == [19, 23, 29] and
                        (len(path) - cut, sum(word[cut:])) == (3, 4),
                        "retained signed denominator-eleven cycle has different ratio")
                break
            seen[x] = len(path)
            path.append(x)
            raw = 3 * x - 11
            require(raw > 0, "signed minimum path remains positive until resolved")
            exponent = v2(raw)
            word.append(exponent)
            x = raw // 2**exponent
        else:
            raise ValueError("unresolved signed minimum: no all-period conclusion")


def prefix_and_predecessor_tests():
    xs, source = cycle(A * 13 + B), A * 13 + B
    for i, x in enumerate(xs):
        a, a0 = source[i - 1], source[i - 2]
        y = (x + 1) / 2**v2(x + 1)
        if a % 2:
            require(y.numerator % 3 == 0, "odd incoming neighbor obstruction")
        else:
            p = xs[i - 1]
            q = (p + F(2**a - 1, 3)) / 2
            b = a + v2(x + 1) - 1
            require(3 * q + 1 == 2**b * y and v2(3 * q + 1) == b and
                    q < p and y < x, "forced predecessor identity and complete edge descent")
            require(q.numerator % 3 == 0 and
                    ((a % 6 == 2 and a0 % 2) or (a % 6 == 4 and a0 % 2 == 0)),
                    "even incoming predecessor obstruction")
    for length, k in ((1, 5), (10, 20), (50, 88), (100, 173)):
        y, exponents = 5, []
        for _ in range(length):
            exponent = v2(3 * y + 1)
            exponents.append(exponent)
            y = (3 * y + 1) // 2**exponent
        value = (2**(5 * k - 1) - 3**(3 * k)) * 5
        residual = value
        for j, exponent in enumerate(exponents):
            difference = residual - 3**(3 * k - j - 1)
            require(difference > 0 and v2(difference) == exponent,
                    "specified repeated-type finite prefix passes")
            residual = difference // 2**exponent
        require(peel(value, 3 * k, 5 * k - 1)[0] is None,
                "long finite prefix does not close")


def word_from_labels(labels, offset):
    word = []
    for i, x in enumerate(labels):
        raw = 3 * x + offset
        exponent = v2(raw)
        require(raw // 2**exponent == labels[(i + 1) % len(labels)],
                "retained additive-cycle labels and exact valuations")
        word.append(exponent)
    return tuple(word)


def cross_type_tests():
    labels31 = (17, 41, 77, 131, 53, 95, 79, 67, 29, 59, 13, 35)
    labels23 = (55, 47, 41, 73, 121, 193, 301, 463, 353, 541, 823, 623, 473,
                721, 1093, 1651, 311, 239, 185, 289, 445, 679, 515, 49, 85, 139)
    w31, w23 = word_from_labels(labels31, 31), word_from_labels(labels23, 23)
    cases = (((1, 2, 2) * 17, 4, F(23, 5), F(7, 5), 0),
             ((w31[10:] + w31[:10]) * 2, 5, F(13, 31), F(11, 31), 1),
             ((w23[2:] + w23[:2]) * 7, 11, F(41, 23), F(1, 23), -3))
    for word, r, x, y, incoming in cases:
        xs = cycle(word)
        d = 2**sum(word) - 3**len(word)
        dp = 2**(sum(word) - r) - 3**len(word)
        v = v2(x + 1)
        require(xs[0] == x and (x + 1) / 2**v == y and
                y.denominator == x.denominator and dp > 0 and
                (dp * y).denominator == 1 and gcd(d, dp) == gcd(d, 2**r - 1),
                "cross-type exact denominator filter")
        require(word[-1] + v - r == incoming, "cross-type width qualification")
        out, failure = peel(dp * y, len(word), sum(word) - r)
        require(out is None, "integral cross-type numerator fails positive decoder")
        if r == 5:
            require(failure == (23, 9155288491, (6,)) and min(xs) < 1,
                    "matched-width residual failure and failed label floor")
        if r == 11:
            require(min(xs) > 1, "high-label cross-type witness retains width failure")


def controls():
    for coefficient, offset, word, start, maximum in (
        (3, -1, (1, 2), 5, 20),
        (3, -1, (1, 1, 1, 2, 1, 1, 4), 17, 272),
        (5, 1, (1, 1, 5), 13, 416),
        (5, 1, (1, 3, 3), 17, 216),
        (5, 1, (1, 5, 1), 33, 416),
    ):
        xs = cycle(word, coefficient, offset)
        require(xs[0] == start and all(x.denominator == 1 for x in xs) and
                max(coefficient * x + offset for x in xs) == maximum,
                "ordinary signed or coefficient-five whole control")
    least5 = (1, 3, 3)
    for x in cycle(least5, 5):
        y = (x + 1) / 2**v2(x + 1)
        require(peel((2**7 - 5**3) * y, 3, 7, 5)[0] is None,
                "least coefficient-five cycle has no same-type neighbor decoder")
    require(peel((2**7 - 5**3) * 17, 3, 7, 5)[0] == least5,
            "native coefficient-five 33-to-17 descent")
    for n in (1, 2, 7):
        require(cycle((2,) * n) == [F(1)] * n and height((2,) * n) == 4,
                "terminal repetitions retain equal height")
        require(peel(2**(2 * n - 1) - 3**n, n, 2 * n - 1)[0] is None,
                "terminal repetition has no one-decrement return")
    for source, target, d, first, second in (
        ((1, 2, 1, 2, 3, 2), (1, 1, 1, 1, 2, 5), 1319, 14444, 27980),
        ((1, 2, 1, 1, 1, 5, 2), (1, 1, 2, 1, 1, 2, 5), 6005, 141728, 107492),
    ):
        xs, ys = cycle(source), cycle(target)
        y, total, length = ys[0], sum(target), len(target)
        require(y == (xs[0] + 1) / 2**v2(xs[0] + 1) and
                height(source) == F(first, d) and height(target) == F(second, d),
                "matched-width opposite height directions")
        residual, used, envelope = d * y, 0, []
        for j, exponent in enumerate(target):
            phase = (2**(total - used) * y - residual) / 3**(length - j)
            require(phase == ys[j], "exact phase from peeling residual")
            envelope.append(residual > 2**(total - used) * y -
                            3**(length - j) * max(xs))
            if j < length - 1:
                residual = (residual - 3**(length - j - 1)) / 2**exponent
                used += exponent
        require(all(envelope) == (second < first), "complete residual descent criterion")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    arithmetic_checks()
    construction_checks()
    delayed_tests()
    residue_state_tests()
    prefix_and_predecessor_tests()
    cross_type_tests()
    controls()
    return CHECK.finish()


if __name__ == "__main__":
    raise SystemExit(main())
