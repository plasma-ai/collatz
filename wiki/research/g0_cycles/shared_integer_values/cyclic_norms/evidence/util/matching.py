"""Exact adaptive-zero slopes and positive-height component selection."""

from itertools import product
from math import gcd, prod

from .algebra import numerator, prefixes, require, source


def adaptive_zeros(principal):
    for row, expected_length, expected_q in zip(principal[:3], (6, 10, 13), (47, 499, 5)):
        word = row['word']
        _, values = source(word)
        q = values[0].denominator
        require(q == expected_q, 'adaptive source denominator')
        integers = [int(q * value) for value in values]
        k = len(word)
        for phase in range(k):
            rotated = word[phase:] + word[:phase]
            numerators = integers[phase:] + integers[:phase]
            length = 1
            while sum(numerators[j % k] for j in range(length)) >= q * 2 ** (length - 1):
                length += 1
                require(length <= 64, 'adaptive window bound exhausted')
            require(length == expected_length, 'specified shortest adaptive prefix')
            sums = prefixes([rotated[j % k] for j in range(length - 1)])
            slopes = [3**j * 2 ** (sums[-1] - sums[j]) for j in range(length)]
            states, common = {0: 0}, 0
            for j in range(length):
                additions = [(value + numerators[j % k], slope + slopes[j])
                             for value, slope in states.items()]
                for value, slope in additions:
                    if value in states:
                        common = gcd(common, slope - states[value])
                    else:
                        states[value] = slope
            require(common == q, 'complete zero-slope gcd at this phase')


def ceiling_word(k, total):
    sums = [(j * total + k - 1) // k for j in range(k + 1)]
    return [sums[j + 1] - sums[j] for j in range(k)]


def component_options(k, total):
    base = ceiling_word(k, total)
    sums = prefixes(base)
    weights = [3 ** (k - 1 - j) * 2**sums[j] for j in range(k)] + [0]
    groups, start = [], 0
    for j in range(k + 1):
        if j < k and base[j] == 1:
            continue
        indices = list(range(start, j + 1))
        choices = []
        for cut in range(len(indices) + 1):
            raised = indices[cut:]
            if 0 in raised or k in raised:
                continue
            choices.append((sum(weights[v] for v in raised), sum(1 << v for v in raised)))
        if len(choices) > 1:
            groups.append(choices)
        else:
            require(choices == [(0, 0)], 'fixed endpoint component')
        start = j + 1
    return base, sum(weights), groups


def enumerate_components(groups, modulus):
    data = [(0, 0)]
    for options in groups:
        data = [((a + b) % modulus, mask_a | mask_b)
                for a, mask_a in data for b, mask_b in options]
    return data


def selector_checks():
    cells = words = 0
    for k in range(2, 11):
        for total in range(k + 1, 2 * k):
            denominator = 2**total - 3**k
            if denominator <= 0 or gcd(k, total) != 1:
                continue
            base, n0, groups = component_options(k, total)
            independent = set()
            for bits in product((0, 1), repeat=k - 1):
                heights = [0, *bits, 0]
                word = [base[j] + heights[j + 1] - heights[j] for j in range(k)]
                if min(word) >= 1:
                    independent.add((int(numerator(word)) % denominator,
                                     sum(heights[j] << j for j in range(k))))
            generated = {((n0 + value) % denominator, mask)
                         for value, mask in enumerate_components(groups, denominator)}
            require(independent == generated, 'component selector versus all heights')
            require(len(generated) == prod(map(len, groups)), 'component count')
            cells += 1
            words += len(generated)
    require((cells, words) == (13, 816), 'complete component comparison domain')
    k, total = 41, 65
    denominator = 2**total - 3**k
    _, n0, groups = component_options(k, total)
    require(prod(map(len, groups)) == 5509980288, 'large admissible word count')
    left, right, sizes = [], [], [1, 1]
    for group in sorted(groups, key=len, reverse=True):
        side = int(sizes[0] > sizes[1])
        (left if side == 0 else right).append(group)
        sizes[side] *= len(group)
    require(sizes == [104976, 52488], 'balanced selector domain')
    residues = {value for value, _ in enumerate_components(left, denominator)}
    for value, _ in enumerate_components(right, denominator):
        require((-n0 - value) % denominator not in residues, 'full-denominator finite avoidance')
    for k, total, start, end, expected_gcd in ((41, 65, 1, 15, 19), (306, 485, 8, 102, 929)):
        base = ceiling_word(k, total)
        heights = [int(start <= j <= end) for j in range(k)] + [0]
        word = [base[j] + heights[j + 1] - heights[j] for j in range(k)]
        require(min(word) >= 1, 'admissible Farey excursion')
        common = gcd(int(numerator(word)), 2**total - 3**k)
        require(common == expected_gcd, 'excursion cancels specified factor')
        k1 = (-pow(total, -1, k)) % k
        e1 = (1 + k1 * total) // k
        parent_product = (2**e1 - 3**k1) * (2 ** (total - e1) - 3 ** (k - k1))
        require(gcd(common, parent_product) == 1, 'source factor absent from parent denominators')
