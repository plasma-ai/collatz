"""Exact exploratory tests. No claim of exhaustive cycle exclusion."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd


from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ArithmeticError(message)


def compositions(total, length):
    for cuts in combinations(range(1, total), length - 1):
        yield tuple(b - a for a, b in zip((0,) + cuts, cuts + (total,)))


def numerator(word, multiplier=3):
    value, power = 0, 1
    for exponent in word:
        value = multiplier * value + power
        power <<= exponent
    return value


def phases(word, multiplier=3, forcing=1):
    delta = (1 << sum(word)) - multiplier ** len(word)
    start = Fraction(forcing * numerator(word, multiplier), delta)
    values = [start]
    for exponent in word:
        values.append((multiplier * values[-1] + forcing) / (1 << exponent))
    require(values[-1] == start, "word failed closure")
    return values[:-1]


def period(word):
    return next(p for p in range(1, len(word) + 1)
                if len(word) % p == 0 and word == word[:p] * (len(word) // p))


def v2(value):
    return (value & -value).bit_length() - 1


def trace(word, order, multiplier=3, forcing=1, full=True):
    k, total = len(word), sum(word)
    require(k % order == total % order == 0, "ineligible trace")
    t, a = k // order, total // order
    rows, minima, masses = [], [], []
    for i in range(k):
        offsets = [sum(word[(i + j) % k] for j in range(h * t)) - h * a
                   for h in range(order)]
        low = min(offsets)
        row = tuple(b - low for b in offsets)
        rows.append(row)
        minima.append(low)
        masses.append(sum(1 << r for r in row))
    alpha = tuple(word[i] + minima[(i + 1) % k] - minima[i] for i in range(t))
    require(min(alpha) >= 1 and sum(alpha) == a, "normalized clock")
    require(masses[t:] == (masses[:t] * (order - 1)), "trace mass return")
    for i in range(k):
        require(rows[(i + t) % k] == rows[i][1:] + rows[i][:1], "strand return")
    odd_mass = tuple(q >> v2(q) for q in masses[:t])
    result = {"order": order, "t": t, "a": a, "word": word,
              "primitive": period(word) == k, "Q": masses[:t],
              "odd_Q": odd_mass, "alpha": alpha}
    if len(set(odd_mass)) != 1:
        return result
    c = odd_mass[0]
    beta = tuple(v2(q) for q in masses[:t])
    target = tuple(alpha[i] + beta[(i + 1) % t] - beta[i] for i in range(t))
    require(min(target) >= 1 and sum(target) == a, "literal target clock")
    result.update(c=c, target=target, D=(1 << a) - multiplier ** t,
                  gcd=gcd(c, (1 << a) - multiplier ** t))
    if full:
        source = phases(word, multiplier, forcing)
        sums = [sum((1 << r) * source[(i + j * t) % k]
                    for j, r in enumerate(rows[i])) for i in range(k)]
        averages = [s / q for s, q in zip(sums, masses)]
        target_values = phases(target, multiplier, forcing)
        require(averages[:t] == target_values, "trace target values")
        require(averages == target_values * order, "trace period")
        for i in range(k):
            require((1 << alpha[i % t]) * sums[(i + 1) % k]
                    == multiplier * sums[i] + forcing * masses[i], "trace recurrence")
        if result["primitive"] and order > 1:
            require(max(averages) < max(source), "strict maximum")
        if all(x.denominator == 1 for x in source):
            require(all(result["gcd"] % z.denominator == 0 for z in averages),
                    "integer-source denominator intersection")
        result.update(source_q=source[0].denominator, target_q=target_values[0].denominator,
                      source_min=str(min(source)), source_max=str(max(source)),
                      target_min=str(min(target_values)), target_max=str(max(target_values)))
    return result


def trace_census(k, total, order):
    counts = Counter()
    examples = {}
    for word in compositions(total, k):
        r = trace(word, order, full=False)
        counts["all"] += 1
        if "c" not in r:
            continue
        constant = len(set(r["Q"])) == 1
        key = ("constant" if constant else "changing") + ("_primitive" if r["primitive"] else "_repeat")
        counts[key] += 1
        counts[key + ("_coprime" if r["gcd"] == 1 else "_noncoprime")] += 1
        examples.setdefault(key + "_gcd_" + str(r["gcd"]), trace(word, order))
    return {"cell": [k, total, order], "counts": dict(counts), "examples": examples}


def structured_trace(alpha, row=(0, 1, 2)):
    # Keep the row, then rotate it at the final clock tick.
    next_row = row[1:] + row[:1]
    blocks = [tuple(alpha[:-1]) + (alpha[-1] + next_row[j] - row[j],)
              for j in range(len(row))]
    word = tuple(e for block in blocks for e in block)
    require(min(word) > 0, "invalid structured source")
    return trace(word, len(row))


def controls():
    tests = []
    for multiplier, forcing, start in [(3, 1, 1), (3, -1, 5), (3, -1, 17),
                                      (3, 1, -1), (3, 1, -5), (3, 1, -17),
                                      (5, 1, 13), (5, 1, 17)]:
        x, word, seen = start, [], set()
        while x not in seen:
            seen.add(x)
            n = multiplier * x + forcing
            e = v2(n)
            require(e > 0, "control parity")
            word.append(e)
            x = n // (1 << e)
        require(x == start, "control not periodic at named start")
        r = trace(tuple(word) * 3, 3, multiplier, forcing)
        require(r["source_q"] == r["target_q"] == 1, "lost integer control")
        require(not r["primitive"], "repetition must not count as primitive descent")
        tests.append({"multiplier": multiplier, "forcing": forcing, "start": start,
                      "word": word, "trace": r})
    return tests
