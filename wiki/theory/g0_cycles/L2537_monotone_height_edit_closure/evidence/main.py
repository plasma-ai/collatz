"""Finite height closure and exact ordinary-offset carry certificates."""

from itertools import product
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

from tools import Checker

CHECK = Checker(quiet=True)


def need(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ArithmeticError(label)


def carry(word):
    rho, power = 0, 1
    for a in word:
        rho = 3 * rho + power
        power <<= a
    return rho


def determinant(word):
    return (1 << sum(word)) - 3 ** len(word)


def period(word):
    return next(p for p in range(1, len(word) + 1)
                if len(word) % p == 0 and word == word[:p] * (len(word) // p))


def numbers(word):
    """All literal phase numerators over the common determinant D."""
    d = determinant(word)
    x = start = carry(word)
    result = []
    for a in word:
        result.append(x)
        x, remainder = divmod(3 * x + d, 1 << a)
        need(remainder == 0 and x % 2 == 1, 'literal odd carry at every edge')
    need(x == start, 'full return seam')
    return result


def source(ss):
    return sum(((1,) * s + (2, 2) for s in ss), ())


def target(ss, choices):
    return sum(((1,) * (s + 1 - c) + (3,) + (1,) * c
                for s, c in zip(ss, choices)), ())


def closure(ss, initial, limits):
    roof = max(numbers(source(ss)))
    choices = list(initial)
    history = []
    while True:
        values = numbers(target(ss, choices))
        cursor, forced = 0, []
        for i, s in enumerate(ss):
            peak = max(values[cursor:cursor + s + 2])
            if peak >= roof:
                if choices[i] == limits[i]:
                    return dict(feasible=False, choices=tuple(choices), history=history,
                                conflict=i, peak=peak, source_peak=roof)
                forced.append(i)
            cursor += s + 2
        if not forced:
            return dict(feasible=True, choices=tuple(choices), history=history)
        history.append(forced)
        for i in forced:
            choices[i] += 1


def small_complete_tests():
    tested = 0
    for n in range(1, 4):
        for ss in product(range(3), repeat=n):
            u = source(ss)
            if determinant(u) <= 0:
                continue
            roof = max(numbers(u))
            for full in (False, True):
                limits = tuple(s + 1 if full else 1 for s in ss)
                choices = tuple(product(*(range(limit + 1) for limit in limits)))
                feasible = [c for c in choices if max(numbers(target(ss, c))) < roof]
                for initial in choices:
                    above = [c for c in feasible if all(x >= y for x, y in zip(c, initial))]
                    result = closure(ss, initial, limits)
                    need(result['feasible'] == bool(above), 'complete height feasibility')
                    if above:
                        least = result['choices']
                        need(least in above and all(all(x <= y for x, y in zip(least, c))
                                                    for c in above),
                             'least feasible vector above every tested initial vector')
                tested += 1
    for s in range(12):
        for c in range(s + 1):
            left, right = target((s,), (c,)), target((s,), (c + 1,))
            need(carry(right) - carry(left) == 6 * 2 ** (s - c) * 3 ** c,
                 'strictly ordered local rotation numerators')
    return tested


def binary_weights(ss):
    k = sum(ss) + 2 * len(ss)
    a_prefix = k_prefix = 0
    out = []
    for s in ss:
        out.append((1 << (s + 1 + a_prefix)) * 3 ** (k - k_prefix - s - 2))
        a_prefix += s + 4
        k_prefix += s + 2
    return out


def binary_count(ss, g):
    weights = binary_weights(ss)
    counts = [0] * g
    counts[0] = 1
    for i, weight in enumerate(weights):
        new = counts.copy()
        for r, count in enumerate(counts):
            new[(r + 3 * weight) % g] += count
        counts = new
        need(sum(counts) == 1 << (i + 1), 'complete binary count recurrence')
    return counts[sum(weights) % g]


def proper_period_obstruction(ss):
    u = source(ss)
    need((len(u), sum(u), gcd(len(u), sum(u))) == (102, 162, 6),
         'all possible proper repetition factors')
    pairs, cursor = [], 0
    for s in ss:
        pairs.append((cursor + s, cursor + s + 1))
        cursor += s + 2
    available = {position for pair in pairs for position in pair}
    for p, unit, forbidden in ((17, 0, (36, 71)), (34, 0, (36, 71)),
                               (51, 10, (85, 86))):
        pair = pairs[unit]
        need(all(a % p == b % p and b not in available
                 for a, b in zip(pair, forbidden)), 'every proper period impossible')


def carries(ss, choices, g):
    u, v = source(ss), target(ss, choices)
    d = determinant(u)
    need((len(v), sum(v), determinant(v)) == (len(u), sum(u), d), 'same full cell')
    need(carry(v) % g == 0, 'all source prime powers retained')
    raw_source, raw_target = numbers(u), numbers(v)
    need(all(x % g == 0 for x in raw_source + raw_target), 'all conductor-scaled phases integral')
    xs, ys = [x // g for x in raw_source], [x // g for x in raw_target]
    q = d // g
    need(all(x % 2 and x > 0 for x in xs + ys), 'ordinary positive offset-q cycles')
    need(period(u) == len(u) and period(v) > 1, 'original primitive source and nontrivial target')
    need((period(v), max(ys)) < (len(u), max(xs)) and max(ys) < max(xs),
         'original primitive rank and strict maximum')
    quotient = (carry(v) - carry(u)) // g
    need(carry(v) - carry(u) == quotient * g and quotient == ys[0] - xs[0],
         'exact terminal integer quotient')
    least_rho = carry(target(ss, (0,) * len(ss)))
    largest_rho = carry(target(ss, tuple(s + 1 for s in ss)))
    lower = -((carry(u) - least_rho) // g)
    upper = (largest_rho - carry(u)) // g
    need(lower <= quotient <= upper and quotient % 2 == 0, 'finite even quotient interval')
    cursor = 0
    for s, choice in zip(ss, choices):
        nxt = (cursor + s + 2) % len(u)
        eta, eta_next = ys[cursor] - xs[cursor], ys[nxt] - xs[nxt]
        local_source = (1,) * s + (2, 2)
        local_target = (1,) * (s + 1 - choice) + (3,) + (1,) * choice
        need((1 << (s + 4)) * eta_next == 3 ** (s + 2) * eta
             + q * (carry(local_target) - carry(local_source)), 'source-coupled integer carry')
        for j in range(cursor, cursor + s + 2):
            difference = ys[j] - xs[j]
            need(-xs[j] < difference < max(xs) - xs[j], 'all internal finite height bounds')
        cursor += s + 2
    if max(choices) <= 1:
        weights = binary_weights(ss)
        total = sum(weights)
        need(7 * total == carry(u) + d, 'source controls exact quotient range')
        need(3 * sum(w for w, c in zip(weights, choices) if c) - total == quotient * g,
             'binary lifted integer equality')
        need(-(total // g) <= quotient <= (2 * total) // g, 'binary exact terminal range')
        cursor = 0
        for s, choice in zip(ss, choices):
            eta = ys[cursor] - xs[cursor]
            admissible = [c for c in (0, 1) if
                          (3 ** (s + 2) * eta + q * (1 << (s + 1)) * (3 * c - 1))
                          % (1 << (s + 5)) == 0]
            need(admissible == [choice], 'deterministic literal carry extension')
            cursor += s + 2


def controls():
    def native(word, multiplier, offset):
        rho, power = 0, 1
        for a in word:
            rho = multiplier * rho + power
            power <<= a
        x = start = F(offset * rho, power - multiplier ** len(word))
        out = []
        for a in word:
            out.append(x)
            z = multiplier * x + offset
            numerator = abs(z.numerator)
            need(numerator != 0 and (numerator & -numerator) == 1 << a,
                 'native control literal valuation')
            x = z / (1 << a)
        need(x == start, 'native control closed return')
        return out

    cases = ((3, -1, 5, (1, 2)), (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
             (3, 1, -1, (1,)), (3, 1, -5, (1, 2)),
             (3, 1, -17, (1, 1, 1, 2, 1, 1, 4)),
             (5, 1, 13, (1, 1, 5)), (5, 1, 17, (1, 3, 3)),
             (3, 59, 217, (1, 2, 1, 2, 1, 3)))
    for m, b, start, w in cases:
        xs = native(w, m, b)
        need(xs[0] == start and all(x.denominator == 1 for x in xs),
             'ordinary control with its native forcing')
    original = native((1, 3, 3), 5, 1)
    for target_word in ((1, 1, 5), (1, 5, 1), (5, 1, 1)):
        ys = native(target_word, 5, 1)
        need(max(ys) == 83 > max(original) == 43,
             'native five fold does not lower the fixed original rank')


def main():
    tested = small_complete_tests()
    assets = json.loads((Path(__file__).parent / 'assets/sources.json').read_text())
    for item in assets:
        ss = tuple(item['s'])
        u = source(ss)
        g = gcd(carry(u), determinant(u))
        need(g == item['G'] and g < determinant(u), 'retained rational source scope')
        need(binary_count(ss, g) == item['binary_count'], 'complete full-G binary count')
        binary = closure(ss, (0,) * len(ss), (1,) * len(ss))
        if g == 497:
            need(not binary['feasible'] and binary['conflict'] == 1,
                 'complete binary height obstruction')
            need(binary['history'] == [[0, 1, 2, 4, 15, 16, 17, 19, 25, 26, 27],
                                       [3, 5, 13, 18]], 'exact binary forcing certificate')
            need(binary['peak'] == 390169755414688494957147932186452033486284309251531
                 and binary['source_peak'] == 386740930859355998174853308696775112278624676390151,
                 'exact excess peak certificate')
            proper_period_obstruction(ss)
        limits = tuple(s + 1 if item['full_dictionary'] else 1 for s in ss)
        result = closure(ss, (0,) * len(ss), limits)
        need(result['feasible'], 'enlarged dictionary height feasibility')
        for index in item['seed_path']:
            choices = list(result['choices'])
            choices[index] += 1
            need(choices[index] <= limits[index], 'literal extension stays in dictionary')
            result = closure(ss, tuple(choices), limits)
            need(result['feasible'], 'forced edits preserve feasible extension')
        need(result['choices'] == tuple(item['choices']), 'exact constructed target')
        carries(ss, result['choices'], g)
    controls()
    print(json.dumps(dict(small_complete_dictionaries=tested, source_gcds=[91, 497],
                          original_rank_witnesses=2, exhaustive_binary_rank_failures=1)))
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
