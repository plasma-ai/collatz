"""Exact ordinary-integer tests for the power-family continuation map."""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(parents=True, exist_ok=True)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def v2(n):
    require(n > 0, 'positive valuation input')
    return (n & -n).bit_length() - 1


def step(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def macro(m):
    require(m > 1 and m & 1, 'nonterminal odd source')
    k = v2(m + 1)
    e = 3**k * ((m + 1) >> k) - 1
    a = v2(e)
    return e >> a, k, a


def parity_residue(word):
    """Unique residue modulo 2^len(word), via actual integer parity lifts."""
    residue = 0
    for j, bit in enumerate(word):
        value = residue
        for previous in word[:j]:
            require(value & 1 == previous, 'coherent parity prefix')
            value = step(value)
        if value & 1 != bit:
            residue += 1 << j
    value = residue
    for bit in word:
        require(value & 1 == bit, 'parity cylinder replay')
        value = step(value)
    return residue


def exponent_residue(residue, length):
    """Unique s mod 2^length with (9^s-1)/8 == residue mod 2^length."""
    s = 0
    for j in range(length):
        modulus = 1 << (j + 4)
        if ((pow(9, s, modulus) - 1) // 8 - residue) % (1 << (j + 1)):
            s += 1 << j
        require(
            (pow(9, s, modulus) - 1 - 8 * residue) % modulus == 0,
            'coherent exponential lift',
        )
    return s


def literal_lift(word, minimum_s=2):
    length = len(word)
    residue = parity_residue(word)
    s = exponent_residue(residue, length)
    while s < minimum_s:
        s += 1 << length
    require(s & 1 == word[0], 'odd-source parity transfer')
    v = (9**s - 1) // 8
    current = v
    o, d = 0, -1
    values = [current]
    for j, bit in enumerate(word):
        require(current > 1, 'halt guard in native finite prefix')
        require(current & 1 == bit, 'native finite prefix')
        if bit:
            o += 1
            d = 3 * d + (1 << (j + 3))
        current = step(current)
        require(
            (current << (j + 4)) == 3**o * 9**s + d,
            'joint original-exponent affine identity',
        )
        values.append(current)
    return s, values


def score_window(n, limit):
    score, at, x = 0, 0, n
    maximum_h = x.bit_length()
    for j in range(limit + 1):
        h = x.bit_length()
        candidate = (h * h if x > 1 else 0) + j
        if candidate > score:
            score, at = candidate, j
        maximum_h = max(maximum_h, h)
        if x == 1:
            return {
                'score': score,
                'at': at,
                'stop': j,
                'maximum_h': maximum_h,
                'steps': j,
            }
        if j < limit:
            x = step(x)
    return {
        'score': score,
        'at': at,
        'stop': None,
        'maximum_h': maximum_h,
        'steps': limit,
    }


def run():
    # Entire residue bijections, not independently selected endpoints.
    for length in range(1, 10):
        modulus = 1 << length
        residues = {(pow(9, s, modulus * 8) - 1) // 8 for s in range(modulus)}
        require(residues == set(range(modulus)), 'full finite exponential permutation')
        for residue in range(modulus):
            s = exponent_residue(residue, length)
            require(
                (pow(9, s, modulus * 8) - 1) // 8 == residue,
                'inverse finite exponential permutation',
            )
    # v2 of a difference proves exact isometry on actual positive exponents.
    for a in range(1, 34):
        for b in range(a + 1, 40):
            require(v2((9**b - 9**a) // 8) == v2(b - a), 'LTE isometry')

    repeats = []
    for count in range(1, 5):
        word = [1, 1, 0] * count + [1]
        s, values = literal_lift(word)
        k = 2 * s - 1
        m = (1 << k) - 1
        z = (3**k - 1) // 2
        v = values[0]
        require(macro(m) == (z, k, 1), 'first native core')
        require(macro(z) == (v, 1, 1), 'second native core')
        for b in range(count):
            require(
                macro(values[3 * b]) == (values[3 * b + 3], 2, 1),
                'exact growing macro continuation',
            )
        end = values[3 * count]
        require(
            (8**count) * (end + 5) == (9**count) * (v + 5),
            'closed form of repeated growing core',
        )
        repeats.append(
            {
                'B': count,
                's': s,
                'k': k,
                'h_z': z.bit_length(),
                'h_v': v.bit_length(),
                'h_end': end.bit_length(),
                'end_gt_z': end > z,
                'excess_numerator_over_z': 3 * 9**count - 4 * 8**count,
                'small_v': v if v.bit_length() < 200 else None,
            }
        )

    pairs = []
    for K, A in [(2, 1), (3, 1), (4, 1), (6, 1), (3, 5), (6, 5)]:
        word = [1] * K + [0] * A + [1]
        s, values = literal_lift(word)
        z = (3 ** (2 * s - 1) - 1) // 2
        target, k, a = macro(values[0])
        require((k, a) == (K, A), 'joint exact creation and even exit')
        require(target == values[K + A], 'native quotient')
        pairs.append(
            {
                'K': K,
                'A': A,
                's': s,
                'source_k': 2 * s - 1,
                'h_v': values[0].bit_length(),
                'h_next': target.bit_length(),
                'next_gt_z': target > z,
            }
        )

    # Targeted score tests: known regenerated runs and the first 3 growing
    # cores.  These are first tests of the claimed mechanism, not a census.
    test_s = sorted({3, 7, 15, 23, 55, 87, repeats[2]['s']})
    windows = []
    for s in test_s:
        k = 2 * s - 1
        m = (1 << k) - 1
        z = (3**k - 1) // 2
        first = score_window(m, 2 * k * k)
        second = score_window(z, 2 * z.bit_length() ** 2)
        margin = first['score'] - second['score'] - k - 1
        windows.append({'s': s, 'k': k, 'm': first, 'z': second, 'F2_margin': margin})

    result = {
        'permutation_lengths': list(range(1, 10)),
        'repeats': repeats,
        'joint_pairs': pairs,
        'targeted_windows': windows,
    }
    (OUT / 'power_transport.json').write_text(json.dumps(result, indent=2) + '\n')
    return result
