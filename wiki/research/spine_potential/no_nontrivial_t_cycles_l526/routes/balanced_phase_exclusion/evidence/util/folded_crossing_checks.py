"""Direct finite checks of the actual folded crossing-root norm bound."""

from collections import Counter, defaultdict
from itertools import combinations
from math import comb


def _words(length, weight):
    for positions in combinations(range(length), weight):
        yield sum(1 << i for i in positions)


def _carry(word, length):
    value = 0
    for i in range(length):
        if word >> i & 1:
            value = 3 * value + (1 << i)
    return value


def folded_crossing_checks() -> dict[str, bool]:
    counts_ok = norms_ok = addresses_ok = True
    closing_seen = False
    for length, weight in ((8, 4), (22, 13), (24, 14)):
        m, a, j = length // 2, length // 2 - 1, weight // 2 - 1
        k2, d = weight - j, 2**length - 3**weight
        alpha, beta, offset = 3**k2, 2**a, 2**(a - 1) * 3**(k2 - 1)
        smax = 2**(length - weight) * (3**weight - 2**weight)
        limit, circle = smax // (2 * d) + 1, 1 << (d.bit_length() + 1)
        left = list(_words(m - 2, j))
        right = [(-beta * _carry(v, m)) % d for v in _words(m, k2 - 1)]
        differences = Counter()
        for width in (2, 8, 16):
            bins, left_bins = defaultdict(Counter), defaultdict(Counter)
            grid = circle // width
            for u in left:
                f = (alpha * _carry(u, m - 2) + offset) % d
                groups = ['full', f'prefix_{u & 3}']
                if u == left[0]:
                    groups.append('singleton')
                for group in groups:
                    left_bins[group][f // width] += 1
                for g in right:
                    y = (-g) % circle
                    z = (f // width + y // width) % grid
                    remainder = f % width + y % width
                    actual = f == g
                    addresses_ok &= actual == ((z, remainder) in ((0, 0), (grid - 1, width)))
                    closing_seen |= actual
                    if width == 2:
                        differences[f - g] += 1
                    for group in groups:
                        bins[group][z] += 1
            for group, output in bins.items():
                counts_ok &= max(output.values()) <= 2 * width * limit
                norms_ok &= sum(n * n for n in output.values()) <= (
                    2 * width * limit * len(right)
                    * sum(n * n for n in left_bins[group].values()))
        counts_ok &= max(differences.values()) <= limit

    constants_ok = 3**5 < 2**8 and 3**19 > 2**30 and 3**30 > 2**47
    for length in range(32, 257, 2):
        for weight in range(4 * length // 7 + 1, length):
            if 3**weight >= 2**length:
                break
            m, right_weight = length // 2, (weight + 1) // 2
            count = comb(m, right_weight)
            smax = 2**(length - weight) * (3**weight - 2**weight)
            constants_ok &= m <= 2 * right_weight and 3 * right_weight <= 2 * m
            constants_ok &= ((m + 1) * count)**20 >= 2**(9 * length)
            constants_ok &= smax**8 < 2**(11 * length)
    constants_ok &= all((4 * length * length)**40 <= 2**length
                        for length in range(1024, 4097))
    return {
        'folded crossing differences and coarse outputs obey the labelled preimage bound': counts_ok,
        'folded root square-norm gain includes prefix and singleton left restrictions': norms_ok,
        'folded root retains exactly the two literal closing addresses': addresses_ok and closing_seen,
        'folded crossing entropy and polynomial thresholds satisfy exact finite controls': constants_ok,
    }
