"""Exact first tests for the odd-coset concentration interface.

Reconstruct literal words, full conductors and block quotients. Check the
named ternary gaps, the unit conversion, complete cousin repetitions, and
the one-block concentration bounds for the stated finite input range.
The infinite statements of L5460/L5461 rest on their companion proofs.
Run from the repository root with uv run --no-sync; no external files used.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import pairwise, product
from math import comb
from typing import Any

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition: object, label: str) -> None:
    """Record exact obligations without optimization-sensitive assertions."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def cycle(
    word: tuple[int, ...], m: int = 3, c: int = 1
) -> tuple[int, list[int], list[tuple[int, int, int, int]]]:
    """Reconstruct each rotation and each generalized block independently."""
    word = tuple(word)
    n = len(word)
    delta = 2 ** sum(word) - m**n
    require(delta != 0, 'nonzero full conductor')
    den = abs(delta)
    nums = []
    for start in range(n):
        rot = word[start:] + word[:start]
        pref = 0
        rho = 0
        for j, e in enumerate(rot):
            rho += m ** (n - 1 - j) * 2**pref
            pref += e
        nums.append(c * (1 if delta > 0 else -1) * rho)
    for j, e in enumerate(word):
        require(
            2**e * nums[(j + 1) % n] == m * nums[j] + c * den,
            'literal recurrence over full conductor',
        )
    require(all(v % 2 for v in nums), 'odd full rotation numerators')
    blocks = []
    for start in range(n):
        if word[(start - 1) % n] == 1:
            continue
        k = 1
        while word[(start + k - 1) % n] == 1:
            k += 1
        raw = (m - 2) * nums[start] + c * den
        require(raw % 2**k == 0, 'block quotient has full denominator')
        q = raw // 2**k
        ell = word[(start + k - 1) % n] - 1
        require(
            m**k * q == c * den + (m - 2) * 2**ell * nums[(start + k) % n],
            'literal generalized block identity',
        )
        require(q % 2 == 1, 'odd full block numerator')
        blocks.append((start, k, ell, q))
    return den, nums, blocks


def brute_gap(nums: list[int], den: int, parity: int) -> dict[str, Any]:
    """Exhaust signed distinct-index residuals with the specified parity."""
    best = None
    for h in product((-1, 0, 1), repeat=len(nums)):
        if sum(h) % 2 != parity:
            continue
        val = sum(a * b for a, b in zip(h, nums))
        if val and (best is None or abs(val) < best[0]):
            best = (abs(val), h, val)
    require(best is not None, 'finite signed box has a nonzero value')
    return {'gap': str(Fraction(best[0], den)), 'h': best[1], 'numerator': best[2]}


def subset_distribution(nums: list[int]) -> Counter[tuple[int, int]]:
    """Count subset sums with their cardinality parity."""
    dist = Counter({(0, 0): 1})
    for a in nums:
        nxt = dist.copy()
        for (s, p), count in dist.items():
            nxt[s + a, 1 - p] += count
        dist = nxt
    return dist


def stats(nums: list[int], den: int) -> dict[str, Any]:
    """Compute exact gaps, atom mass, collision mass and strict-window mass."""
    dist = subset_distribution(nums)
    by_parity = [sorted(s for s, p in dist if p == q) for q in (0, 1)]
    same_gap = min(b - a for seq in by_parity for a, b in pairwise(seq))
    merged = sorted((s, p) for s, p in dist)
    cross_gap = min(b[0] - a[0] for a, b in pairwise(merged) if a[1] != b[1])
    counts = Counter()
    for (s, _p), count in dist.items():
        counts[s] += count
    n = len(nums)
    near_pairs = 0
    for parity in (0, 1):
        seq = by_parity[parity]
        left = 0
        mass = 0
        for right, s in enumerate(seq):
            while left < right and s - seq[left] >= 2 * den:
                mass -= dist[seq[left], parity]
                left += 1
            near_pairs += 2 * dist[s, parity] * mass
            mass += dist[s, parity]
    seq = sorted(counts)
    left = mass = max_mass = 0
    for s in seq:
        mass += counts[s]
        while s - seq[left] >= den:
            mass -= counts[seq[left]]
            left += 1
        max_mass = max(max_mass, mass)
    return {
        'length': n,
        'distinct_subset_sums': len(counts),
        'max_point_probability': str(Fraction(max(counts.values()), 2**n)),
        'collision_probability': str(
            Fraction(sum(v * v for v in counts.values()), 4**n)
        ),
        'same_parity_nonzero_gap': str(Fraction(same_gap, den)),
        'opposite_parity_gap': str(Fraction(cross_gap, den)),
        'exact_opposite_parity_collisions': sum(
            dist.get((s, 0), 0) * dist.get((s, 1), 0) for s in counts
        ),
        'nonzero_even_sum_small_difference_probability': str(
            Fraction(near_pairs, 4**n)
        ),
        'signed_open_unit_ball_probability': str(Fraction(max_mass, 2**n)),
    }


def check_unit_conversion(nums: list[int], den: int) -> None:
    """Both directions, with the documented coefficient cost, on small boxes."""
    u = [-3, 2] + [0] * (len(nums) - 2)
    require(sum(a * b for a, b in zip(u, nums)) == den, 'literal unit vector')
    forward = reverse = 0
    for v in product((-1, 0, 1), repeat=len(nums)):
        e = sum(a * b for a, b in zip(v, nums))
        if sum(v) % 2 == 0 and 0 < abs(e) < 2 * den:
            sign = 1 if e > 0 else -1
            h = [sign * a - b for a, b in zip(u, v)]
            r = sum(a * b for a, b in zip(h, nums))
            require(
                sum(h) % 2 == 1 and r % 2 == 1 and 0 < abs(r) < den,
                'unit conversion retains odd nonzero numerator',
            )
            require(
                max(map(abs, h)) <= max(map(abs, v)) + 3, 'maximum coefficient cost'
            )
            require(sum(map(abs, h)) <= sum(map(abs, v)) + 5, 'coefficient mass cost')
            forward += 1
    for h in product(range(-2, 3), repeat=len(nums)):
        r = sum(a * b for a, b in zip(h, nums))
        if sum(h) % 2 and 0 < abs(r) < den:
            v = [a - b for a, b in zip(u, h)]
            e = sum(a * b for a, b in zip(v, nums))
            require(sum(v) % 2 == 0 and 0 < e < 2 * den, 'reverse unit conversion')
            reverse += 1
    require(forward > 0 and reverse > 0, 'both conversion directions exercised')


def check_lazy(nums: list[int], mu: Fraction) -> Fraction:
    """Exact lazy convolution; the common denominator is irrelevant to atoms."""
    law = {0: Fraction(1)}
    for num in nums:
        nxt = Counter()
        for val, mass in law.items():
            for step, probability in ((-num, mu / 2), (0, 1 - mu), (num, mu / 2)):
                nxt[val + step] += mass * probability
        law = nxt
    require(sum(law.values()) == 1, 'lazy law has total mass one')
    return max(law.values())


def main() -> int:
    """Run the complete finite domain; infinite scope rests on the proofs."""
    evidence_parser('Exact odd-coset first tests.', quick=False).parse_args()
    den, nums, blocks = cycle((1, 2, 2))
    extended = nums + [b[3] for b in blocks]
    out = {
        'base': {
            'conductor': den,
            'numerators': nums,
            'blocks': blocks,
            'rotation_odd': brute_gap(nums, den, 1),
            'extended_odd': brute_gap(extended, den, 1),
            'rotation_even': brute_gap(nums, den, 0),
            'rotation_statistics': stats(nums, den),
            'extended_statistics': stats(extended, den),
            'unit_shift_h': [-2, 2, -1],
            'unit_shift_residual': str(
                Fraction(-2 * nums[0] + 2 * nums[1] - nums[2], den)
            ),
        }
    }
    require(den == 5 and nums == [23, 37, 29], 'named rotation reconstruction')
    require(blocks == [(0, 2, 1, 7), (2, 1, 1, 17)], 'named block reconstruction')
    require(out['base']['rotation_odd']['gap'] == '3', 'rotation-only odd minimum')
    require(out['base']['extended_odd']['gap'] == '1/5', 'extended odd minimum')
    require(out['base']['rotation_even']['gap'] == '6/5', 'rotation even-sum minimum')
    require(out['base']['unit_shift_residual'] == '-1/5', 'bounded-coefficient repair')
    require(
        out['base']['rotation_statistics'][
            'nonzero_even_sum_small_difference_probability'
        ]
        == '1/8',
        'rotation nonzero same-parity event',
    )
    require(
        out['base']['extended_statistics'][
            'nonzero_even_sum_small_difference_probability'
        ]
        == '17/256',
        'extended nonzero same-parity event',
    )
    check_unit_conversion(nums, den)
    check_unit_conversion(extended, den)
    other_den, other_nums, other_blocks = cycle((1, 1, 3))
    require(other_den == 5 and other_nums == [19, 31, 49], 'second named word')
    require(
        brute_gap(other_nums, other_den, 1)['gap'] == '1/5',
        'small odd residual need not have a ternary even-sum converse',
    )
    require(
        brute_gap(other_nums, other_den, 0)['gap'] == '12/5',
        'second word has no ternary even-sum residual below two',
    )
    require(
        Fraction(-4 * other_nums[0] + other_nums[1] + other_nums[2], other_den)
        == Fraction(4, 5),
        'second word reverse conversion pays coefficient four',
    )
    require(other_blocks == [(0, 3, 2, 3)], 'second word extended-list repair')
    rows = []
    for m, c, word in [(3, -1, (1, 2)), (5, 1, (1, 1, 5))]:
        for repeat in (1, 2, 3, 5, 8, 20):
            den, nums, blocks = cycle(word * repeat, m, c)
            for mode, vals in [
                ('rotations', nums),
                ('extended', nums + [b[3] for b in blocks]),
            ]:
                record = {
                    'm': m,
                    'c': c,
                    'word': word,
                    'repeat': repeat,
                    'mode': mode,
                    'conductor': den,
                    'first_values': [str(Fraction(v, den)) for v in vals[:5]],
                }
                record.update(stats(vals, den))
                require(
                    all(v % den == 0 and (v // den) % 2 == 1 for v in vals),
                    'control list is odd integral',
                )
                require(
                    Fraction(record['opposite_parity_gap']) >= 1
                    and Fraction(record['same_parity_nonzero_gap']) >= 2,
                    'control parity gaps retained',
                )
                require(
                    record['nonzero_even_sum_small_difference_probability'] == '0',
                    'control has no nonzero even-sum residual below two',
                )
                lower = Fraction(1, sum(v // den for v in vals) + 1)
                require(
                    Fraction(record['max_point_probability']) >= lower
                    and Fraction(record['collision_probability']) >= lower,
                    'control point and collision concentration lower bounds',
                )
                rows.append(record)
    require(
        len(rows) == 24, 'two complete cycles, six repetitions, two coordinate lists'
    )
    out['controls'] = rows
    out['unit_list'] = stats([1] * 20, 1)
    require(
        Fraction(out['unit_list']['max_point_probability'])
        == Fraction(comb(20, 10), 2**20),
        'sharp repeated-unit point mass',
    )
    require(
        out['unit_list']['opposite_parity_gap'] == '1'
        and out['unit_list']['same_parity_nonzero_gap'] == '2',
        'unit boundary gaps',
    )
    one_block = []
    for k in range(2, 15):
        a = (3**k).bit_length()
        if 2 * 2**a >= 3 * 3**k:
            continue
        word = (1,) * (k - 1) + (a - k + 1,)
        den, nums, blocks = cycle(word)
        require(min(nums) > den and len(blocks) == 1, 'positive one-block family')
        require(nums[0] == 3**k - 2**k, 'one-block closed numerator')
        for j, num in enumerate(nums):
            require(
                Fraction(num, den) + 1
                == Fraction(nums[0] + den, den) * Fraction(3, 2) ** j,
                'one-block affine geometric coordinates',
            )
        seen = set()
        subset_data = [(0, 0)]
        for num in nums:
            subset_data += [(s + num, size + 1) for s, size in subset_data]
        for pair in subset_data:
            require(pair not in seen, 'fixed-cardinality subset sums distinct')
            seen.add(pair)
        for mode, vals in [
            ('rotations', nums),
            ('extended', nums + [b[3] for b in blocks]),
        ]:
            record = {
                'K': k,
                'A': a,
                'word': word,
                'mode': mode,
                'minimum': str(Fraction(min(nums), den)),
            }
            record.update(stats(vals, den))
            require(
                Fraction(record['max_point_probability']) <= Fraction(k + 1, 2**k),
                'one-block point-concentration bound',
            )
            require(
                Fraction(record['signed_open_unit_ball_probability'])
                <= Fraction(1, 2 ** ((k + 1) // 2)),
                'one-block physical small-ball bound',
            )
            if k <= 8:
                for mu in (Fraction(1, 3), Fraction(1, 2), Fraction(1)):
                    require(
                        check_lazy(vals, mu) <= (2 * k + 1) * max(1 - mu, mu / 2) ** k,
                        'lazy point-concentration bound',
                    )
            one_block.append(record)
    require(
        [r['K'] for r in one_block[::2]] == [3, 5, 6, 8, 10, 11, 13],
        'complete selected one-block domain',
    )
    out['one_block'] = one_block
    out['even_subset_kleitman_test'] = {
        'n': 3,
        'T': [0, 1],
        'family': [[], [0, 1], [0, 2], [1, 2]],
        'size': 4,
        'central_binomial': 3,
    }
    family = [frozenset(s) for s in out['even_subset_kleitman_test']['family']]
    t = frozenset((0, 1))
    require(len(family) > comb(3, 1), 'even family exceeds middle level')
    require(all(len(s) % 2 == 0 for s in family), 'no opposite-parity pair in family')
    require(
        any(a > b and a - b <= t for a in family for b in family),
        'Kleitman contrapositive can return an even rank difference',
    )
    print('Checked (1,2,2), both unit conversions, complete cousin repetitions,')
    print(
        'one-block concentration tests through K=14, and the Kleitman parity distinction.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
