"""Exact witness replay with a lower bound for the entire infinite tail."""

from fractions import Fraction as Q
from pathlib import Path
import itertools
import json


def valuation(n):
    if n == 0:
        raise ValueError('zero has no finite valuation')
    n = abs(n)
    result = 0
    while n % 3 == 0:
        n //= 3
        result += 1
    return result


def compressed(n, lam):
    return Q(0) if n == 0 else abs(n) * (lam / 3) ** valuation(n)


def exact_target(k, lam, discount, offsets, require):
    require(1 < lam <= 2 and discount > Q(1, 2), 'target parameter domain')
    require(k >= 2, 'target exponent domain')
    for offset in offsets:
        require(
            offset != 0 and abs(offset) & (abs(offset) - 1) == 0, 'signed dyadic offset'
        )
        require(abs(offset) <= 2 ** (k - 1), 'target offset size')
    rate = 2 * discount
    best, minimizer = None, None
    for j in range(100000):
        # LTE bounds every offset valuation by 1+log_3(k+j).
        # This rational bound is nondecreasing beyond the checked threshold.
        tail = Q(2 ** (k - 1), 3 * (k + j)) * rate**j
        if best is not None and (rate - 1) * (k + j) >= 1 and tail >= best:
            return best, minimizer, j
        for offset in offsets:
            val = discount**j * compressed(2 ** (k + j) + offset, lam)
            if best is None or val < best:
                best, minimizer = val, (j, offset)
    raise ValueError('tail certificate not reached within implementation limit')


def run(require):
    path = Path(__file__).resolve().parents[1] / 'assets/dyadic_witnesses.json'
    records = json.loads(path.read_text())
    expected = {
        (a, b, q)
        for a, b, q in itertools.product(
            ['5/4', '3/2', '7/4', '2'],
            ['3/5', '2/3', '3/4', '1'],
            [(1,), (-1, 1), (-4, -2, -1, 1, 2, 4)],
        )
    }
    expected.update(('3/2', '2/3', q) for q in [(-4,), (2, -8), (-16, 4, 32)])
    actual = [(r['lambda'], r['delta'], tuple(r['offsets'])) for r in records]
    require(len(records) == 51 and set(actual) == expected, 'exact 51-case domain')
    for rec in records:
        lam, discount = Q(rec['lambda']), Q(rec['delta'])
        k, j, offset = rec['k'], rec['source_j'], rec['source_offset']
        require(k % 2 == 1 and j >= 0 and offset in rec['offsets'], 'source domain')
        x, remainder = divmod(2 ** (k + 1) - 1, 3)
        y = 2**k
        require(
            remainder == 0 and x > 1 and x % 2 and (3 * x + 1) // 2 == y,
            'actual positive odd edge',
        )
        arg = 2**j * x + offset
        require(valuation(arg) == rec['source_valuation'], 'source valuation')
        upper = discount**j * compressed(arg, lam)
        minimum, argmin, cutoff = exact_target(
            k, lam, discount, rec['offsets'], require
        )
        require(minimum > upper, 'strict separation of the infinite target infimum')
        wanted = rec['target_minimizer']
        require(argmin == (wanted['j'], wanted['offset']), 'exact minimizing term')
    # These named values distinguish both signs and the larger offset set.
    upper = Q(2, 3) ** 3 * compressed(8 * 349525 + 1, Q(3, 2))
    require(upper == Q(103563, 4), 'named source upper bound')
    for offsets, expected_value, expected_cutoff in [
        ([-1, 1], Q(233017), 16),
        ([-4, -2, -1, 1, 2, 4], Q(262143, 4), 11),
    ]:
        value, _, cutoff = exact_target(19, Q(3, 2), Q(2, 3), offsets, require)
        require(
            value == expected_value and cutoff == expected_cutoff,
            'named exact infinite infimum',
        )
    for exponent in range(1, 500):
        require(
            valuation(2**exponent + 1)
            == (1 + valuation(exponent) if exponent % 2 else 0),
            'plus LTE interface',
        )
        require(
            valuation(2**exponent - 1)
            == (0 if exponent % 2 else 1 + valuation(exponent)),
            'minus LTE interface',
        )
