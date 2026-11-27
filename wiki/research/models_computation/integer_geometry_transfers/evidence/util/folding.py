"""Exact exploratory tests; all source statements are separate from checks."""

from fractions import Fraction as F
from itertools import product


def parity(x):
    x = F(x)
    if not x.denominator % 2:
        raise AssertionError("Exact check failed: x.denominator % 2")
    return x.numerator % 2


def step(x, m=3, c=1):
    x = F(x)
    return (m * x + c) / 2 if parity(x) else x / 2


def orbit(start, m=3, c=1, cap=10000):
    seen, path = ({}, [])
    x = F(start)
    while x not in seen:
        if not len(path) < cap:
            raise AssertionError("Exact check failed: len(path) < cap")
        seen[x] = len(path)
        path.append(x)
        x = step(x, m, c)
    return (path[: seen[x]], path[seen[x] :])


def decode_cycle(bits, m=3, c=1):
    b, r = (0, 0)
    for i, bit in enumerate(bits):
        if bit:
            b = m * b + (1 << i)
            r += 1
    x = F(c * b, (1 << len(bits)) - m**r)
    start = x
    for bit in bits:
        if not parity(x) == bit:
            raise AssertionError("Exact check failed: parity(x) == bit")
        x = step(x, m, c)
    if not x == start:
        raise AssertionError("Exact check failed: x == start")
    return start


def block_index(bits):
    return sum((bit << i for i, bit in enumerate(bits)))


def rule_bit(rule, bits):
    return rule >> block_index(bits) & 1


def block_periodic(rule, k, bits):
    return [
        rule_bit(rule, [bits[(i + j) % len(bits)] for j in range(k)])
        for i in range(len(bits))
    ]


def mask(k, function):
    result = 0
    for word in product((0, 1), repeat=k):
        result |= function(word) << block_index(word)
    return result


def transform(rule, k, start, m=3, c=1):
    prefix, cycle = orbit(start, m, c)
    p = [parity(x) for x in prefix]
    b = [parity(x) for x in cycle]
    transformed = block_periodic(rule, k, b)
    y = decode_cycle(transformed, m, c)

    def at(i):
        return p[i] if i < len(p) else b[(i - len(p)) % len(b)]

    for i in range(len(p) - 1, -1, -1):
        bit = rule_bit(rule, [at(i + j) for j in range(k)])
        y = (2 * y - c) / m if bit else 2 * y
    return y


def terminal_indices(start, k):
    """Block addresses until first entry into {1,2}, plus its first phase."""
    path = []
    n = start
    while n not in (1, 2):
        path.append(n % 2)
        n = int(step(n))
        if not len(path) < 10000:
            raise AssertionError("Exact check failed: len(path) < 10000")
    tail = [n % 2, (3 - n) % 2]

    def at(i):
        return path[i] if i < len(path) else tail[(i - len(path)) % 2]

    indices = [block_index([at(i + j) for j in range(k)]) for i in range(len(path))]
    tail_indices = [block_index([tail[(i + j) % 2] for j in range(k)]) for i in (0, 1)]
    return (indices, tail_indices)


def eval_on_integer(rule, indices, tail_indices):
    tail = [rule >> i & 1 for i in tail_indices]
    y = decode_cycle(tail)
    num, den = (y.numerator, y.denominator)
    for i in reversed(indices):
        if rule >> i & 1:
            num, den = (2 * num - den, 3 * den)
        else:
            num *= 2
    return F(num, den)


def classify(k, limit=1000):
    survivors = list(range(1 << (1 << k)))
    exclusions = []
    for n in range(1, limit + 1):
        indices, tail_indices = terminal_indices(n, k)
        remaining = []
        for rule in survivors:
            y = eval_on_integer(rule, indices, tail_indices)
            if y > 0 and y.denominator == 1:
                remaining.append(rule)
        if len(remaining) != len(survivors):
            exclusions.append([n, len(survivors), len(remaining)])
        survivors = remaining
        projections = [mask(k, lambda w, j=j: w[j]) for j in range(k)]
        if survivors == sorted(projections):
            return {
                "width": k,
                "last_test": n,
                "survivors": survivors,
                "projection_masks": projections,
                "elimination_steps": exclusions,
            }
    return {
        "width": k,
        "last_test": limit,
        "survivors": survivors,
        "projection_masks": projections,
        "elimination_steps": exclusions,
    }


def mod(x, p):
    x = F(x)
    if not x.denominator % p:
        raise AssertionError("Exact check failed: x.denominator % p")
    return x.numerator * pow(x.denominator, -1, p) % p


def conflicts(cycle, p=3):
    result = []
    for i, x in enumerate(cycle):
        for j in range(i + 1, len(cycle)):
            y = cycle[j]
            if mod(x, p) == mod(y, p) and mod(cycle[(i + 1) % len(cycle)], p) != mod(
                cycle[(j + 1) % len(cycle)], p
            ):
                result.append(
                    [
                        str(x),
                        str(y),
                        str(cycle[(i + 1) % len(cycle)]),
                        str(cycle[(j + 1) % len(cycle)]),
                    ]
                )
    return result


def collect():
    output = {"controls": [], "folds": [], "classifications": []}
    cases = [
        (3, -1, F(5)),
        (3, -1, F(17)),
        (5, 1, F(13)),
        (5, 1, F(17)),
        (3, 1, F(1)),
        (3, 1, F(19, 5)),
        (3, 1, F(5, 7)),
    ]
    for m, c, x in cases:
        prefix, cyc = orbit(x, m, c)
        if not not prefix:
            raise AssertionError("Exact check failed: not prefix")
        bits = [parity(z) for z in cyc]
        if not decode_cycle(bits, m, c) == x:
            raise AssertionError("Exact check failed: decode_cycle(bits, m, c) == x")
        output["controls"].append(
            {
                "m": m,
                "c": c,
                "start": str(x),
                "cycle": list(map(str, cyc)),
                "bits": bits,
                "mod3_conflicts": conflicts(cyc),
            }
        )
        for k in (2, 3):
            rule = mask(k, lambda w: sum(w) % 2)
            image = transform(rule, k, x, m, c)
            images = [transform(rule, k, z, m, c) for z in cyc]
            if not all(
                (
                    step(images[i], m, c) == images[(i + 1) % len(cyc)]
                    for i in range(len(cyc))
                )
            ):
                raise AssertionError(
                    "Exact check failed: all((step(images[i], m, c) == images[(i + 1) % len(cyc)] for i in range(len(cyc))))"
                )
            output["folds"].append(
                {
                    "m": m,
                    "c": c,
                    "start": str(x),
                    "k": k,
                    "image": str(image),
                    "image_cycle": list(map(str, orbit(image, m, c)[1])),
                    "successor_consistent": True,
                }
            )
    for k in (2, 3, 4):
        result = classify(k)
        output["classifications"].append(result)
    rule3 = mask(3, lambda w: sum(w) % 2)
    output["M3_actual_prefix"] = [
        [n, str(transform(rule3, 3, n))] for n in range(1, 17)
    ]
    output["terminal_fiber_M3"] = []
    for bits in product((0, 1), repeat=6):
        if block_periodic(rule3, 3, bits) == [1, 0, 1, 0, 1, 0]:
            x = decode_cycle(bits)
            if not transform(rule3, 3, x) == 1:
                raise AssertionError("Exact check failed: transform(rule3, 3, x) == 1")
            output["terminal_fiber_M3"].append(
                {"bits": bits, "start": str(x), "cycle": list(map(str, orbit(x)[1]))}
            )
    output["small_period_integral_words"] = []
    for length in (1, 2, 3, 4, 6, 9):
        found = []
        for bits in product((0, 1), repeat=length):
            x = decode_cycle(bits)
            if x > 0 and x.denominator == 1:
                found.append(
                    {"bits": bits, "start": str(x), "least_period": len(orbit(x)[1])}
                )
        output["small_period_integral_words"].append({"length": length, "found": found})
    return output
