"""Exact finite tests for the selected-leaf injection and two-band identity."""

from collections import Counter
from fractions import Fraction

from .graph import boundary_graph, step


def require(condition, description):
    if not condition:
        raise ValueError(description)


def child(u):
    for s in range(3, 9):
        z = (1 << s) * u
        if z % 3 == 1 and z % 9 != 1:
            v = (z - 1) // 3
            require(v % 2 == 1 and v % 3 != 0 and v >= 5, "fertile odd child")
            return v, s
    raise ValueError("no fertile child in the specified window")


def mantissa(n, denominator=1):
    value = Fraction(n, denominator)
    while value < 1:
        value *= 2
    while value >= 2:
        value /= 2
    return value


def construction_checks():
    intervals = [
        (Fraction(1), Fraction(2511, 2048)),
        (Fraction(75, 64), Fraction(93, 64)),
        (Fraction(675, 512), Fraction(837, 512)),
        (Fraction(25, 16), Fraction(31, 16)),
        (Fraction(225, 128), Fraction(2)),
    ]
    endpoint = Fraction(1)
    for lo, hi in intervals:
        require(lo <= endpoint, "mantissa covering has a gap")
        endpoint = max(endpoint, hi)
    require(endpoint == 2, "mantissa covering endpoint")
    require(sum(6**i for i in range(1, 6)) == 9330, "finite code count")

    inputs = list(range(1, 20001)) + [
        (1 << k) + d for k in range(20, 241, 11) for d in [-1, 1, 17, 729]
    ]
    require(len(inputs) == 20084, "construction test domain")
    for n in inputs:
        w = n
        prefix_peak = n
        if w % 3 == 0:
            while w % 2 == 0:
                w //= 2
            w = step(w, 3, 1)
            prefix_peak = max(prefix_peak, w)
        u, s = child(w)
        chain = [(w, u, s)]
        choices = [
            j
            for j in range(5)
            if Fraction(25, 16) <= mantissa(u, 3**j) <= Fraction(31, 16)
        ]
        require(bool(choices), "no mantissa choice")
        v = u
        for _ in range(choices[0]):
            next_v, s = child(v)
            chain.append((v, next_v, s))
            v = next_v
        require(Fraction(3, 2) <= mantissa(v) < 2, "output mantissa")
        peak = prefix_peak
        for root, descendant, s in chain:
            path = [descendant]
            for _ in range(s):
                path.append(step(path[-1], 3, 1))
            require(path[-1] == root, "inverse code does not return to its root")
            require(max(path) <= 256 * root, "single-code box overflow")
            peak = max(peak, max(path))
        require(peak <= 2**40 * prefix_peak, "composite box overflow")
        height = 1 << peak.bit_length()
        top = v
        while 2 * top < height:
            top *= 2
        require(3 * height <= 4 * top < 4 * height, "top interval")
        eligible = [(height, top), (2 * height, 2 * top)]
        chosen = [(h, m) for h, m in eligible if m % 3 == 1]
        require(len(chosen) == 1, "two-height residue selection")
        h, m = chosen[0]
        require(3 * h + 1 <= 4 * m and m < h, "exact selected-leaf endpoint")
        new_start = (4 * m - 1) // 3
        require(h <= new_start < 2 * h and new_start % 2 == 1, "new odd start")
        first = step(new_start, 3, 1)
        require(first < 2 * h and step(first, 3, 1) == m, "two-step return")
    return len(inputs)


def two_band_check(height):
    low, _ = boundary_graph(1, height, 3, 1)
    high, _ = boundary_graph(1, 2 * height, 3, 1)
    leaves = [m for m in range(1, height) if 4 * m >= 3 * height + 1 and m % 3 == 1]
    selected = Counter(high[m] for m in leaves if high[m] >= 2 * height)
    low_band = [
        u for u in range(1, height, 2) if 4 * u >= height - 1 and 3 * u < height - 1
    ]
    high_band = [m for m in leaves if m % 2 == 1]
    require(len(set(low_band + high_band)) == len(leaves), "two-band cardinality")
    rewritten = Counter(high[n] for n in low_band + high_band if high[n] >= 2 * height)
    require(rewritten == selected, "two-band output counts")
    eta = Counter(low[m] for m in leaves if low[m] >= height)
    transported = Counter()
    for label, count in eta.items():
        if high[label] >= 2 * height:
            transported[high[label]] += count
    require(transported == selected, "exact selected-leaf transport mask")
    return sum(count**2 for count in selected.values())
