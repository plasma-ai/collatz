"""Exact checks for permutation carries and combinations of normalized differences.

The owning main.py is the evidence entry point. Every arithmetic operation is
integral, except modular inverses at moduli prime to six. The complete set of
136 pairs in one retained word refutes a universal one-pair size bound. The
other retained words check sufficient certificates, not uniform extraction.
"""

from __future__ import annotations

from collections.abc import Sequence
from itertools import combinations
from math import gcd
from typing import Any

from util.repeated_factors import original_data
from util.structural_selectors import factors, need, orders, rho, valuation

from tools import Checker


def smooth_part(value: int) -> tuple[int, int, int]:
    """Return the positive prime-to-six part and both removed valuations."""
    need(value != 0, 'a zero difference is not a size certificate')
    a, b = int(valuation(value, 2)), int(valuation(value, 3))
    return abs(value) // (2**a * 3**b), a, b


def normalized_pairs(data: dict[str, Any]) -> dict[tuple[int, int], dict[str, int]]:
    """Keep the actual original-quotient multiplier for every nonzero pair."""
    d, k, word = data['D'], data['K'], data['word']
    need(d > 1, 'nontrivial conductor quotient')
    prefixes = [0]
    for exponent in word:
        prefixes.append(prefixes[-1] + exponent)
    units = [pow(3, i, d) * pow(2, -prefixes[i], d) % d for i in range(k)]
    result = {}
    for i, j in combinations(range(k), 2):
        difference = data['rotated'][i] - data['rotated'][j]
        if not difference:
            continue
        n, a, b = smooth_part(difference)
        sign = 1 if difference > 0 else -1
        mu = sign * (units[i] - units[j]) * pow(2, -a, d) * pow(3, -b, d) % d
        need(n % data['g'] == 0, 'pair retains the original whole gcd')
        need((mu * data['rho'] - n) % d == 0, 'exact pair multiplier')
        need(gcd(n, 6) == 1, 'complete smooth normalization')
        result[i, j] = {'N': n, 'mu': mu, 'v2': a, 'v3': b, 'sign': sign}
    return result


def combine(
    data: dict[str, Any],
    pairs: dict[tuple[int, int], dict[str, int]],
    terms: Sequence[Sequence[int]],
) -> dict[str, int]:
    """Form a prescribed signed combination; remove its smooth part as well."""
    raw = sum(coefficient * pairs[i, j]['N'] for coefficient, i, j in terms)
    raw_mu = sum(coefficient * pairs[i, j]['mu'] for coefficient, i, j in terms)
    n, a, b = smooth_part(raw)
    sign = 1 if raw > 0 else -1
    mu = sign * raw_mu * pow(2, -a, data['D']) * pow(3, -b, data['D']) % data['D']
    need((mu * data['rho'] - n) % data['D'] == 0, 'combined original multiplier')
    need(n % data['g'] == 0, 'combined whole-gcd divisibility')
    upper = gcd(data['D'], n)
    need(
        upper == data['g'] * gcd(data['q'], mu),
        'every conductor component and every multiplier loss retained',
    )
    return {'raw': raw, 'N': n, 'mu': mu, 'v2': a, 'v3': b, 'upper': upper}


def selected_orders(
    data: dict[str, Any], terms: Sequence[Sequence[int]], prime: int, exponent: int
) -> list[int]:
    """Orders of 2, 3 and the actual forward gap ratios of the chosen pairs."""
    modulus = prime**exponent
    need(data['D'] % modulus == 0, 'order modulus is an original prime power')
    need(
        pow(2, data['A'], modulus) == pow(3, data['K'], modulus),
        'the completed relation holds in the tested quotient',
    )
    bases = [2, 3]
    for _, i, j in terms:
        bases.append(
            pow(3, j - i, modulus) * pow(2, -sum(data['word'][i:j]), modulus) % modulus
        )
    return orders(prime, exponent, bases)


def permutation_mismatch(case: dict[str, Any]) -> dict[str, int]:
    """Expand actual adjacent swaps; compare their sum with direct evaluation."""
    blocks = [tuple(block) for block in case['blocks']]
    labels = list(case['labels'])
    shift = case['shift']
    target = labels[shift:] + labels[:shift]

    def flatten(sequence: Sequence[int]) -> tuple[int, ...]:
        return tuple(e for label in sequence for e in blocks[label])

    word = flatten(labels)
    data = original_data(word)
    total = 0
    count = 0
    for i, wanted in enumerate(target):
        if labels[i] == wanted:
            continue
        j = next(j for j in range(i + 1, len(labels)) if labels[j] == wanted)
        while j > i:
            u, v = blocks[labels[j - 1]], blocks[labels[j]]
            prefix, suffix = flatten(labels[: j - 1]), flatten(labels[j + 1 :])
            commutator = (2 ** sum(u) - 3 ** len(u)) * rho(v) - (
                2 ** sum(v) - 3 ** len(v)
            ) * rho(u)
            total += 2 ** sum(prefix) * 3 ** len(suffix) * commutator
            labels[j - 1], labels[j] = labels[j], labels[j - 1]
            j -= 1
            count += 1
    need(labels == target, 'the permutation reaches the actual rotated word')
    need(total == rho(word) - rho(flatten(target)), 'complete weighted commutator sum')
    n, _, _ = smooth_part(total)
    need(n % data['g'] == 0, 'permutation cancellation retains the full gcd')
    return {
        'delta': data['delta'],
        'rho': data['rho'],
        'g': data['g'],
        'difference': total,
        'N': n,
        'swaps': count,
    }


def run(checker: Checker, controls: dict[str, Any]) -> None:
    """Check the retained domain, local powers and the exact obstruction."""
    for case in controls['permutations']:
        result = permutation_mismatch(case)
        need(result == case['expected'], 'retained full permutation carries')
    checker.check(
        'permutation carries: complete weights on all five retained orderings', True
    )

    for case in controls['cases']:
        data = original_data(case['word'])
        need(data['period'] == data['K'], 'the retained exponent word is primitive')
        for key in ('K', 'A', 'delta', 'rho', 'g'):
            need(data[key] == case[key], f'original carry control {key}')
        word = tuple(case['word'])
        need(
            data['rotated'] == [rho(word[i:] + word[:i]) for i in range(len(word))],
            'every rotated numerator is independently evaluated from its word',
        )
        pairs = normalized_pairs(data)
        need(len(pairs) == case['pair_count'], 'all unordered pairs enumerated')
        need(
            len({row['N'] for row in pairs.values()}) == case['distinct_count'],
            'equal normalized values are not distinct certificates',
        )
        need(
            min(row['N'] for row in pairs.values()) == case['minimum'],
            'exact pair minimum',
        )
        h = gcd(*(row['N'] for row in pairs.values()))
        d = gcd(*(abs(exponent - word[0]) for exponent in word))
        need(d > 0, 'nonconstant exponent word in the closure comparison')
        extra, _, _ = smooth_part(2**d - 1)
        need(h % data['g'] == 0 and extra % (h // data['g']) == 0, 'closure gcd bound')
        if d in (1, 2):
            need(h == data['g'], 'unrestricted closure computes the original gcd')
        certificate = combine(data, pairs, case['terms'])
        need(certificate == case['certificate'], 'retained prescribed combination')
        p = case['p']
        need(factors(p) == {p: 1}, 'selected valuation base is prime')
        e, actual = valuation(data['D'], p), valuation(data['rho'], p)
        t, f = valuation(certificate['N'], p), valuation(certificate['mu'], p)
        need(
            [e, actual, t, f] == case['valuations'], 'exact local multiplier valuations'
        )
        if t < e:
            need(t >= f and actual == t - f, 'deficient numerator valuation recovered')
            selected = p ** (int(actual) + 1)
            need(
                data['D'] % selected == 0 and data['rho'] % selected != 0,
                'original omission',
            )
        for exponent, expected in case['orders']:
            need(
                selected_orders(data, case['terms'], p, exponent) == expected,
                'minimal orders',
            )
        if case['name'] == 'pair_size_failure':
            need(
                all(row['N'] > data['D'] for row in pairs.values())
                and 0 < certificate['N'] < data['D'],
                'one pair never supplies the strict size bound; two different pairs do',
            )
            need(pairs[0, 1]['N'] == pairs[13, 14]['N'], 'duplicate carries retained')
            try:
                combine(data, pairs, [[1, 0, 1], [-1, 13, 14]])
            except ValueError as error:
                need(
                    str(error) == 'a zero difference is not a size certificate',
                    'zero rejection',
                )
            else:
                raise ValueError('a zero combination was incorrectly accepted')
        elif case['name'] == 'attained_twin':
            need(
                certificate['N'] == data['D'] == data['g'],
                'strict sign boundary attained',
            )
        else:
            need(
                0 < certificate['N'] < data['D'],
                'retained strict whole-gcd certificate',
            )
    checker.check(
        'carry combinations: 136-pair size obstruction and its exact replacement', True
    )
    checker.check(
        'carry combinations: same-cell selections, nonunit lift, torsion and twin', True
    )
    data = original_data([1, 1, 1, 4])
    pairs = normalized_pairs(data)
    h = gcd(*(row['N'] for row in pairs.values()))
    need(
        data['rotated'] == [65, 121, 205, 331]
        and data['D'] == 47
        and data['g'] == 1
        and h == 7,
        'a nontrivial exponent-difference gcd leaves a real extra factor',
    )
    checker.check(
        'carry closure: original gcd and the exact extra-factor boundary', True
    )
