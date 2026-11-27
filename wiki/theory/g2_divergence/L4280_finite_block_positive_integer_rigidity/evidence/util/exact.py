"""Exact affine reconstruction, complete small-rule census and map controls."""

from fractions import Fraction


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def step(x, multiplier=3, offset=1):
    require(x.denominator % 2 == 1, "rational parity domain")
    return (multiplier * x + offset) / 2 if x.numerator % 2 else x / 2


def orbit(n, multiplier=3, offset=1):
    values = []
    seen = {}
    x = n
    while x not in seen:
        require(len(values) < 10000, "finite orbit cap; no conclusion at cap")
        seen[x] = len(values)
        values.append(x)
        x = (multiplier * x + offset) // 2 if x % 2 else x // 2
    start = seen[x]
    return values[:start], values[start:]


def affine(bits, multiplier=3, offset=1):
    odd = 0
    carry = 0
    for j, bit in enumerate(bits):
        if bit:
            carry = multiplier * carry + offset * 2**j
            odd += 1
    return multiplier**odd, carry, 2 ** len(bits)


def rational_tape(prefix, period, multiplier=3, offset=1):
    a, b, d = affine(period, multiplier, offset)
    root = Fraction(b, d - a)
    ap, bp, dp = affine(prefix, multiplier, offset)
    return (dp * root - bp) / ap


def windows(n, width, multiplier=3, offset=1):
    pre, cyc = orbit(n, multiplier, offset)
    source = [v % 2 for v in pre]
    source += [cyc[i % len(cyc)] % 2 for i in range(len(cyc) + width - 1)]
    patterns = []
    for i in range(len(pre) + len(cyc)):
        pattern = 0
        for bit in source[i:i + width]:
            pattern = 2 * pattern + bit
        patterns.append(pattern)
    return len(pre), len(cyc), patterns


def image(code, data, multiplier=3, offset=1):
    pre, period, patterns = data
    bits = [(code >> p) & 1 for p in patterns]
    return rational_tape(bits[:pre], bits[pre:pre + period], multiplier, offset)


def projection(width, j):
    return sum(((p >> (width - 1 - j)) & 1) * 2**p for p in range(2**width))


def replay(code, data, value, multiplier=3, offset=1):
    pre, period, patterns = data
    bits = [(code >> p) & 1 for p in patterns]
    tail = None
    x = value
    for i, bit in enumerate(bits):
        if i == pre:
            tail = x
        require(x.numerator % 2 == bit, "full rational parity replay")
        x = step(x, multiplier, offset)
    require(x == tail, "complete period replay")


def check_census_and_controls():
    cases = []
    for width in range(1, 5):
        live = set(range(2 ** (2**width)))
        wanted = {projection(width, j) for j in range(width)}
        rejections = []
        stages = []
        for n in range(1, 28):
            data = windows(n, width)
            killed = []
            for code in sorted(live):
                value = image(code, data)
                if value.denominator != 1 or value <= 0:
                    replay(code, data, value)
                    killed.append(code)
                    rejections.append([code, n, value.numerator, value.denominator])
            live.difference_update(killed)
            if killed:
                stages.append({"source": n, "rejected": len(killed), "remaining": len(live)})
            require(wanted <= live, "projections survive")
            if live == wanted:
                break
        require(live == wanted, "complete classification through width four")
        require(len(rejections) + len(live) == 2 ** (2**width), "complete rule coverage")
        case = {"width": width, "rules": 2 ** (2**width), "last_source": n,
                "projections": [projection(width, j) for j in range(width)],
                "survivors": sorted(live), "stages": stages,
                "rejections": rejections, "classification_complete": True}
        cases.append(case)

    # Constant-one is a genuine nonprojection preserver for 3x-1, since 1 is
    # a fixed point. Its image is reconstructed on the entire 5,7,10 cycle.
    twin = []
    for n in (5, 7, 10):
        data = windows(n, 2, 3, -1)
        y = image(15, data, 3, -1)
        replay(15, data, y, 3, -1)
        require(y == 1, "twin constant-one control")
        twin.append([n, y.numerator, y.denominator])
        for j in range(2):
            expected = Fraction(n)
            for _ in range(j):
                expected = step(expected, 3, -1)
            require(image(projection(2, j), data, 3, -1) == expected, "twin projection")

    # Complete quinary cycles are distinguished from finite orbit histories.
    five_cycle = []
    for n in (1, 3, 8, 4, 2):
        data = windows(n, 4, 5, 1)
        expected = Fraction(n)
        for j in range(4):
            require(image(projection(4, j), data, 5, 1) == expected, "quinary complete cycle projection")
            expected = step(expected, 5, 1)
        five_cycle.append(n)
    histories = []
    for n in (1, 3, 5, 7, 13, 27):
        values = [n]
        for _ in range(135):
            x = values[-1]
            values.append((5 * x + 1) // 2 if x % 2 else x // 2)
        for width in range(1, 9):
            for j in range(width):
                code = projection(width, j)
                for t in range(128):
                    p = 0
                    for x in values[t:t + width]:
                        p = 2 * p + x % 2
                    require((code >> p) & 1 == values[t + j] % 2, "quinary finite projection history")
        histories.append({"seed": n, "steps": 135, "last": values[-1],
                          "maximum": max(values), "scope": "finite only"})
    report = {"cases": cases, "twin_constant_one": twin,
              "quinary_complete_cycle": five_cycle, "quinary_finite_histories": histories}
    return report
