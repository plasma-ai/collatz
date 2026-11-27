"""Independent finite endpoint and word enumerations, with exact guards."""

from collections import defaultdict
from fractions import Fraction
from itertools import product

from .native import affine, band_trace, least_endpoint, native_path, ratios, require


def harmonic_products(a, c, depth):
    out = [Fraction(1)]
    for k in range(1, depth + 1):
        if c == 1:
            factor = Fraction(a * (2 * k - 1) + 1, a * (2 * k - 1))
        else:
            factor = Fraction(a * (2 * k + 1), a * (2 * k + 1) - 1)
        out.append(out[-1] * factor)
    return out


def allowed(a, c, language, k, m, products):
    if language == 'L0':
        return a**k > 2**m
    if c == 1:
        return Fraction(a**k, 2**m) * products[k] > 1
    return Fraction(a**k, 2**m) > products[k]


def check_map(a, c, expected):
    depth, bound = 12, 512
    products = harmonic_products(a, c, 200)
    languages = ('lit', 'L0', 'LG')
    by_words = {key: [set() for _ in range(depth + 1)] for key in languages}
    word_histograms = {key: [defaultdict(int) for _ in range(depth + 1)]
                       for key in ('L0', 'LG')}
    tested = 0
    for m in range(1, depth + 1):
        for word in product((0, 1), repeat=m):
            tested += 1
            r, k = affine(word, a, c)
            modulus = a**k
            rho = least_endpoint(word, a, c)
            xs = native_path(word, rho, a, c)
            labels = {}
            suffix_ones = 0
            one_positions = []
            suffixes = []
            for s, bit in enumerate(reversed(word), 1):
                suffix_ones += bit
                suffixes.append((s, suffix_ones))
                if bit:
                    one_positions.append(s)
            for language in ('L0', 'LG'):
                labels[language] = all(allowed(a, c, language, kk, s, products)
                                       for s, kk in suffixes)
                if labels[language]:
                    word_histograms[language][m][k] += 1
            beatty = (a**k > 2**m and
                      all(2**(e - 1) <= a**i for i, e in enumerate(one_positions)))
            require(labels['L0'] == beatty, 'one-position characterization', a, c, word)
            literal = max(xs[:-1]) < rho
            if c == 1 and labels['L0']:
                require(literal, 'pure plus inclusion')
            if c == -1 and literal:
                require(labels['L0'], 'literal minus inclusion')
            if literal:
                require(len(set(xs)) == m + 1, 'literal injectivity')
                heights = ratios(word, a)
                if max(heights) < a * min(heights):
                    require(m <= 2 * (rho - 1).bit_length(), 'narrow depth')
                    for q in range(1, m + 1):
                        require(len({word[i:i+q] for i in range(m-q+1)}) <= q + 1,
                                'narrow factor complexity')
            for bit in (0, 1):
                new_r = 2 * r + c * bit * a**k
                new_mod = a**(k + bit)
                new_rho = new_r * pow(2, -m-1, new_mod) % new_mod or new_mod
                require(new_rho >= rho and (new_rho - rho) % modulus == 0,
                        'monotone residue lift')
                if bit == 0:
                    require(new_rho == rho, 'zero extension')
            for y in range(rho, bound + 1, modulus):
                values = native_path(word, y, a, c)
                labels['lit'] = max(values[:-1]) < y
                for key in languages:
                    if labels[key]:
                        by_words[key][m].add(y)
                if labels['L0'] or labels['lit']:
                    band_trace(word, y, a, c)
                if labels['lit'] and c == 1:
                    require(labels['LG'], 'harmonic outer inclusion')
    require(tested == 8190, 'complete word range')

    by_trees = {key: [set() for _ in range(depth + 1)] for key in languages}
    for y in range(1, bound + 1):
        for language in languages:
            stack = [(y, 0, 0)]
            while stack:
                x, k, m = stack.pop()
                if m == depth:
                    continue
                for bit in (0, 1):
                    numerator = 2*x - c*bit
                    denominator = a if bit else 1
                    if numerator <= 0 or numerator % denominator:
                        continue
                    predecessor = numerator // denominator
                    guard = (predecessor < y if language == 'lit' else
                             allowed(a, c, language, k+bit, m+1, products))
                    if guard:
                        by_trees[language][m+1].add(y)
                        stack.append((predecessor, k+bit, m+1))
    require(by_trees == by_words, 'native trees versus endpoint classes', a, c)
    actual_counts = {key: [len(row) for row in by_words[key][1:]] for key in languages}
    require(actual_counts == expected['counts'], 'declared census counts', a, c)

    for language in ('L0', 'LG'):
        current = {0: 1}
        for m in range(1, 201):
            following = defaultdict(int)
            for k, count in current.items():
                for bit in (0, 1):
                    if allowed(a, c, language, k+bit, m, products):
                        following[k+bit] += count
            current = following
            if m <= depth:
                require(dict(current) == dict(word_histograms[language][m]),
                        'DP versus complete words', a, c, language, m)
            if str(m) in expected[language]:
                row = expected[language][str(m)]
                numerator = sum(count * a**(m-k) for k, count in current.items())
                require(numerator == row['Z_numerator'] and a**m == row['Z_denominator'],
                        'exact weighted count', a, c, language, m)
                require(sum(current.values()) == row['word_count'], 'word count')
