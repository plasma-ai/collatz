"""Replay the exact return-cell witnesses and the stated finite controls.

Run from the repository root with uv run --no-sync python and this path.
All mathematical decisions use integers or Fractions. Expected runtime is
under a minute. The infinite statements are proved in the linked claim
pages; finite examples neither establish a universal exclusion nor give
independent verification standing.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path

from util import algebra, language, replay, w_language
from util.cells import test_word
from util.checks import CHECK, require
from util.exact import (
    affine,
    check_crt_paths,
    guarded_interval,
    in_interval_count,
    middle_residue,
    orbit,
    quotient_fold_tests,
    shifted_run_core,
    test_controls_and_packing,
)

from tools import evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'


def finite_constants():
    """Check the exposed rational comparisons in the packing and W bounds."""
    require(3**200 < 2**317, 'upper rational bound for log_2(3)')
    require(
        2**200 * 317**317 * 125**200 < 400**317 * 173**200,
        'packing constant below 173/125',
    )
    require(
        2**200 * 317**317 * 3**117 * 1000**200 < 400**317 * 2631**200,
        'W packing coefficient below 2631/1000',
    )
    require(F(16, 15) ** 8 * F(9, 2) ** 3 < 3**5, 'W height constant')
    d = 512
    q = 60 + 3 * (d + 1)
    require(2**310 * q**30 < 2 ** (2 * d), 'small-defect W base')
    require((q + 3) ** 30 < 4 * q**30, 'small-defect W propagation')
    require(2**45 * (8 + 2 * d) ** 15 < 2**d, 'large-defect W base')
    require((10 + 2 * d) ** 15 < 2 * (8 + 2 * d) ** 15, 'large-defect propagation')
    require((3 * (2**32 + 2) * q) ** 4 < 16 * 2**d, 'W phase separation base')
    require((q + 3) ** 4 < 2 * q**4, 'W phase separation propagation')
    require(F(2, 3) / (2**32 + 2) > F(1, 2**33), 'CF lower constant')
    require(3 * 2**18 - 3 > 31 * (18438 + 6 * 21), 'rank-break base')


def offset_witness(words):
    """Retest a frozen source where offsets and guards improve scalar spacing."""
    word = words['offset_separation']
    states, _, _ = orbit(word)
    k = len(word)
    lo, hi = min(states), max(states)
    length = 11
    require((k, sum(word)) == (41, 65), 'offset witness period and sum')
    require(265 < lo < 266 and 142831 < hi < 142832, 'offset witness physical band')
    contexts = {tuple(word[(j + t) % k] for t in range(length)) for j in range(k)}
    require(len(contexts) == k and 3**length > hi - lo, 'scalar consumer equals K')
    table = []
    for past_length in range(length + 1):
        future_length = length - past_length
        unguarded = guarded = 0
        for j in range(k):
            past = [word[(j + t) % k] for t in range(-past_length, 0)]
            future = [word[(j + t) % k] for t in range(future_length)]
            residue, modulus = middle_residue(past, future)
            unguarded += in_interval_count(residue, modulus, lo, hi)
            left, right = guarded_interval(past, future, lo, hi)
            require(left <= states[j] <= right, 'all actual intermediate guards')
            guarded += in_interval_count(residue, modulus, left, right)
        table.append((unguarded, guarded))
    require(table[-1][0] == 18, 'exact past occupancy is eighteen')
    require(
        all(g == 11 for _, g in table), 'all fully guarded cuts have capacity eleven'
    )
    top = test_word(words['top_layer_separation'], words['top_layer_length'])
    require(
        top['maximum_layer_pass'] and not top['individual_pass'],
        'top alone misses deficit',
    )
    require(top['counts'][7] == 7 and top['capacities'][7] == 4, 'lower clock deficit')


def dictionary_obstruction():
    """Enumerate the exact finite dictionary class, preserving K and A per word."""
    sources = {
        'P': (1, 2),
        'Q': (1, 1, 3),
        'D': (1, 2, 2),
        'R': (1, 3, 1),
        'V': (1, 3, 1, 1),
    }

    def descents(word):
        return sum(a > 1 for a in word)

    options = {}
    for label, word in sources.items():
        k, total, _ = affine(word)
        choices = {}
        for cuts in combinations(range(1, total), k - 1):
            points = (0, *cuts, total)
            target = tuple(b - a for a, b in zip(points, points[1:]))
            if descents(target) <= descents(word):
                choices[affine(target)[2]] = target
        options[label] = choices
    solutions = []
    for cp in options['P']:
        for cq in options['Q']:
            slope = F(cq + 5 * cp, 44)
            offset = 5 * slope - cp
            mapped = {}
            for label, word in sources.items():
                k, total, carry = affine(word)
                target_carry = slope * carry + offset * (2**total - 3**k)
                if target_carry not in options[label]:
                    break
                mapped[label] = options[label][target_carry]
            else:
                solutions.append((slope, offset, mapped))
    require(
        {(u, v) for u, v, _ in solutions} == {(F(1), F(0)), (F(3, 2), F(1, 2))},
        'only identity and one odd step give such dictionaries',
    )
    require(
        all(
            descents(m[label]) == descents(w)
            for _, _, m in solutions
            for label, w in sources.items()
        ),
        'neither dictionary strictly reduces descents',
    )


def core_size_witness():
    """Check the fixed switched-run obstruction without a discovery search."""
    runs = json.loads((ASSETS / 'runs.json').read_text())['runs']
    word = [a for r in runs for a in [1, 2] * r + [2]]
    states, delta, carry = orbit(word)
    require((len(word), sum(word)) == (800, 1268), 'switched-run period and sum')
    require(9235 < min(states) < 9236, 'switched-run rational minimum')
    require(gcd(delta, carry) == 12965, 'carry conductor gcd')
    require(gcd(delta, 256**76 - 243**76) == 65, 'count-only gcd differs')
    require((256**76 - 243**76) % 2593 == 726, 'count-only residue witness')
    _, states, delta, _, core, _ = shifted_run_core(runs)
    require(3 * delta < core < 4 * delta, 'whole carry core is not below conductor')
    require(
        core % delta != 0 and all(x.denominator > 1 for x in states),
        'rational core witness is not an ordinary countercycle',
    )


def main():
    """Run all retained finite obligations and report their exact scope."""
    evidence_parser(__doc__).parse_args()
    words = json.loads((ASSETS / 'words.json').read_text())
    finite_constants()
    block_count, endpoint_count, _ = test_controls_and_packing()
    path_count = check_crt_paths()
    quotient = quotient_fold_tests()
    offset_witness(words)
    dictionary_obstruction()
    core_size_witness()
    algebra.run()
    factors, approximants = language.mask_factor_test()
    rational_sources = language.source_test()
    perturbations = language.perturbation_test()
    w_language.run()
    closed = replay.main()
    print(
        json.dumps(
            {
                'rational_block_identity_cases': block_count,
                'distinct_ordinary_endpoint_controls': endpoint_count,
                'ordinary_two_sided_contexts': path_count,
                'ordinary_incident_quotient_rows': quotient['ordinary_incident_rows'],
                'bounded_depth_joint_factors': factors,
                'discrepancy_approximants': approximants,
                'bounded_depth_rational_sources': len(rational_sources),
                'perturbation_profiles': perturbations,
                'closure_and_tail_checks': closed,
            },
            indent=2,
        )
    )
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
