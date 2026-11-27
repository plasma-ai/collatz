"""Exact evidence for balanced modules, mechanical pairs and bounded cuts.

From the repository root:
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/evidence/main.py

Checks the exposed module counterexample, a deterministic 3000-draw module
census, all eligible mechanical cells with K<=150, the 3073 pair failure
and distinct-support quartet repair, five sparse Bezout repairs, seven
bounded coefficient repairs, and eight literal controls. Inputs are the
seed/length pairs below and the existing adaptive-arity word.json. All
decisions use integers or Fraction; no floating-point estimate is consumed.
Expected runtime is below one minute with memory below 1 GiB. This is finite
author evidence, not a proof of universal strictness or an independent
review. It does not repeat L2185's separate exhaustive absence checker.
"""

from __future__ import annotations

import json
import random
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path

from util.arithmetic import core, cycle, module_check, need, ordinary, two_generator
from util.reduction import reduce_word

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
SHARED = HERE.parents[2]
NEAR = ((573, 29), (903, 29), (3073, 29), (2043, 46))
CONTROLS = (
    ('trivial', 3, 1, 1, 1),
    ('minus5', 3, -1, 5, 2),
    ('minus17', 3, -1, 17, 7),
    ('five13', 5, 1, 13, 3),
    ('five17', 5, 1, 17, 3),
    ('offset5_19', 3, 5, 19, 3),
    ('offset5_187', 3, 5, 187, 17),
    ('offset59', 3, 59, 217, 6),
)


def modules(check: Checker) -> None:
    """Check the exact counterexample and the specified finite census."""
    n, D, g, q, b, _ = module_check([1, 1, 1, 4])
    need((n, D, g, q, b) == ([65, 121, 205, 331], 47, 1, 47, 14), 'module witness')
    need(core(b) == 7 and core(2 * n[2] - n[0] - n[1]) == 7, 'ordered cut')
    check.check('balanced minimum 7/47 differs from unrestricted 1/47', True)

    rnd = random.Random(526)
    tested = above = 0
    largest = Fraction(0)
    for _ in range(3000):
        K = rnd.randrange(3, 61)
        delta = rnd.randrange(1, 8)
        word = [1 + delta * rnd.choice([0, 0, 0, 1, 2]) for _ in range(K)]
        if len(set(word)) == 1 or 1 not in word:
            continue
        n, D = cycle(word)
        if D <= 0:
            continue
        n, D, _, q, b, _ = module_check(word)
        tested += 1
        if min(n) > D:
            above += 1
            largest = max(largest, Fraction(core(b), q))
    need((tested, above, largest) == (2734, 117, Fraction(1, 5)), 'census coverage')
    check.check('2734 module checks, including 117 sources wholly above one', True)


def mechanical(check: Checker) -> None:
    """Check the transposition locations and complete numerator identity."""
    count = 0
    for K in range(2, 151):
        for B in range(1, K):
            if gcd(B, K) != 1 or (1 << (K + B)) <= 3**K:
                continue
            word = [1 + ((i + 1) * B) // K - (i * B) // K for i in range(K)]
            n, D = cycle(word)
            s = pow(B, -1, K)
            t = K - s - 1
            changed = [i for i in range(K) if word[i] != word[(i + s) % K]]
            need(changed == [t, t + 1], 'transposition positions')
            expected = 3 ** (K - t - 2) * (1 << (sum(word[:t]) + 1))
            need(n[s] - n[0] == expected, 'mechanical numerator formula')
            need(core(expected) == 1 and D > 1 and gcd(n[0], D) == 1, 'strict pair')
            count += 1
    need(count == 2846, 'mechanical coverage')
    check.check('2846 mechanical cells: exact smooth pair formula', True)


def pair_failure(check: Checker) -> None:
    """Exhaust all pairs and distinct-support simple quartets of one word."""
    word, _ = ordinary(3073, 29)
    n, D = cycle(word)
    best_pair = min(core(a - b) for a, b in combinations(n, 2))
    need((D, best_pair) == (1738366812781, 1776337912429), 'pair failure')
    count = zeros = 0
    best = D
    for i, j, k, ell in combinations(range(len(word)), 4):
        for N in (
            n[i] + n[j] - n[k] - n[ell],
            n[i] + n[k] - n[j] - n[ell],
            n[i] + n[ell] - n[j] - n[k],
        ):
            value = core(N)
            zeros += value == 0
            if 0 < value < D:
                count += 1
                best = min(best, value)
    need((count, zeros, best) == (619, 0, 1), 'quartet coverage')
    check.check('3073: no strict pair, 619 strict quartets up to sign', True)


def repairs(check: Checker) -> None:
    """Reconstruct sparse and bounded certificates, then all literal controls."""
    words = {str(seed): ordinary(seed, K)[0] for seed, K in NEAR}
    large = json.loads(
        (SHARED / 'adaptive_arity/evidence/assets/word.json').read_text()
    )
    need(len(large) == 15601 and sum(large) == 24727, 'large word domain')
    words['L2185'] = large
    complexity = {
        r: len(
            {
                tuple(large[(i + j) % len(large)] for j in range(r))
                for i in range(len(large))
            }
        )
        for r in (1, 2, 4, 8, 12)
    }
    need(complexity == {1: 5, 2: 15, 4: 51, 8: 301, 12: 3722}, 'factor counts')
    expected_bits = {'573': 45, '903': 47, '3073': 46, '2043': 79, 'L2185': 24726}
    for name, word in words.items():
        cut = two_generator(word)
        need(cut['value'] == '2/q' and cut['strict'], 'sparse repair value')
        need(cut['weight_bits'] == expected_bits[name], 'sparse coefficient size')
    check.check('five positive sparse repairs, including the all-rank witness', True)

    for name, m, d, seed, K in CONTROLS:
        word, actual = ordinary(seed, K, m, d)
        need(actual[-1] == seed, f'{name}: closure')
        n, D = cycle(word, m)
        need(all(d * a == D * x for a, x in zip(n, actual)), f'{name}: scaling')
        for a, b in combinations(actual[:-1], 2):
            need(core(a - b, m) >= 1, f'{name}: integer pair floor')
        for i, j, k, ell in combinations(range(K), 4):
            F = actual[i] + actual[j] - actual[k] - actual[ell]
            need(F == 0 or core(F, m) >= 1, f'{name}: integer quartet floor')
        if m == 3 and d > 1:
            cut = two_generator(word)
            literal = sum(Fraction(c * n[i], D) for i, c in cut['support'].items())
            cleared = sum(c * actual[i] for i, c in cut['support'].items())
            need(cleared == d * literal == cut['smooth_numerator'], 'clearing boundary')
            need(core(cleared) == 1, 'cleared smooth boundary')
            if 2 in word:
                words[name] = word
    check.check('eight controls accepted; three offset clearings lose strictness', True)

    expected = {
        '573': (13, 96, 26),
        '903': (15, 192, 23),
        '3073': (8, 48, 21),
        '2043': (27, 384, 35),
        'L2185': (20, 192, 11157),
        'offset5_187': (14, 192, 15),
        'offset59': (6, 48, 6),
    }
    need(set(words) == set(expected), 'reduction coverage')
    for name, word in words.items():
        simple = reduce_word(word)
        grouped = reduce_word(word, grouped=True)
        need(simple['value'] == grouped['value'] == '2/q', 'reduction value')
        observed = grouped['max_weight'], grouped['bound'], grouped['support']
        need(observed == expected[name], f'{name}: grouped certificate')
        print(
            f'{name}: max coefficient {observed[0]}, bound {observed[1]}, support {observed[2]}'
        )
    check.check('seven exact bounded repairs: balance, value and rounding bounds', True)


def main() -> int:
    """Run the full finite check and propagate every failed obligation."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    try:
        modules(check)
        mechanical(check)
        pair_failure(check)
        repairs(check)
    except (
        ValueError,
        TypeError,
        KeyError,
        IndexError,
        OSError,
        ZeroDivisionError,
    ) as exc:
        check.check('exact evidence obligation', False, str(exc))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
