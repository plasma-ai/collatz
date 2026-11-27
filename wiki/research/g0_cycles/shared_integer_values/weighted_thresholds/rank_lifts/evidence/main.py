"""Exact evidence for ordered residue lifts and commuting carry refinements.

From the repository root:
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/evidence/main.py

Reconstructs every source from the stated ordinary prefix or the retained
adaptive-arity word. Checks the local-floor and depth counterexamples,
the large-source depth table, every phase of the two-sided residue formulas,
and shared-row refinements on eight nonintegral sources and eight integer
controls. No cached result is an input. Every decision uses integer arithmetic
and remains active under python -O. The complete finite check normally takes
less than one minute and uses less than 1 GiB. It neither proves uniform
zero exclusion nor independently verifies a universal mathematical claim.
"""

from __future__ import annotations

import json
import random
from itertools import pairwise
from math import gcd
from pathlib import Path

from util.arithmetic import (
    apply_A,
    brute_failure,
    ceil_log2_ratio,
    certificate,
    cycle,
    direct_lift,
    first_depth,
    need,
    ordinary,
    reduced,
    refine,
    residues,
    truncated_residue,
)

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
SHARED = HERE.parents[2]
NEAR = ((573, 29), (903, 29), (3073, 29), (2043, 46), (899, 29))
CONTROLS = (
    ('trivial', 3, 1, 1, 1, 0),
    ('minus5', 3, -1, 5, 2, 1),
    ('minus17', 3, -1, 17, 7, 4),
    ('five13', 5, 1, 13, 3, 4),
    ('five17', 5, 1, 17, 3, 2),
    ('offset5_19', 3, 5, 19, 3, 3),
    ('offset5_187', 3, 5, 187, 17, 6),
    ('offset59', 3, 59, 217, 6, 6),
)


def sources() -> dict[str, list[int]]:
    """Reconstruct the fixed exact inputs without using cached success data."""
    words = {str(seed): ordinary(seed, K)[0] for seed, K in NEAR}
    words['offset13'] = [1, 1, 1, 1, 4]
    words['L2185'] = json.loads(
        (SHARED / 'adaptive_arity/evidence/assets/word.json').read_text()
    )
    need(len(words['L2185']) == 15601 and sum(words['L2185']) == 24727, 'large input')
    prefix = ordinary(31, 37)[0]
    for count, final in ((9482, 5549), (8817, 5160)):
        words[f'shadow{38 + count}'] = prefix + [1] * count + [final]
    return words


def small_checks(check: Checker, words: dict[str, list[int]]) -> None:
    """Verify the small counterexamples and the all-pair reduction."""
    rng = random.Random(52606)
    for _ in range(100):
        D = rng.choice([5, 7, 11, 13, 17])
        n = rng.sample(range(3 * D, 500 * D), 12)
        for M in (2, 4, 6, 8, 12, 18, 24, 36):
            need(
                bool(certificate(n, D, M)) == brute_failure(n, D, M),
                'all-pair reduction',
            )
    check.check(
        '800 comparisons with direct enumeration of every single and pair floor', True
    )

    word = words['offset13']
    n, D = cycle(word)
    need((n, D) == ([211, 323, 491, 743, 1121], 13), 'offset13 source')
    local_r, local_M = [], []
    for i, e in enumerate(word):
        M2 = 1 << (e + 1)
        a = pow(3, -1, M2) * ((1 << e) - 1) % M2
        b = pow(2, -word[i - 1], 3)
        r = a + M2 * ((b - a) * pow(M2, -1, 3) % 3)
        M = 3 * M2
        need(n[i] >= D * (r if r >= 3 else r + M), 'local single survival')
        local_r.append(r)
        local_M.append(M)
    need(local_r == [7, 11, 11, 11, 5], 'local residues')
    need(local_M == [12, 12, 12, 12, 96], 'local moduli')
    for i in range(len(word)):
        for j in range(i):
            M = gcd(local_M[i], local_M[j])
            need(
                n[i] - n[j] >= D * ((local_r[i] - local_r[j]) % M or M),
                'local pair survival',
            )
    need(
        certificate(n, D, 12) is None and certificate(n, D, 24) is not None,
        'local repair',
    )
    check.check(
        'offset13 defeats local single/pair floors and is detected at modulus 24', True
    )

    near = words['899']
    need(
        near
        == [
            1,
            4,
            3,
            1,
            1,
            1,
            1,
            4,
            1,
            2,
            1,
            1,
            2,
            1,
            1,
            1,
            2,
            3,
            1,
            1,
            2,
            1,
            2,
            1,
            1,
            1,
            1,
            1,
            3,
        ],
        '899 word',
    )
    n, D = cycle(near)
    ordered = sorted(n)
    gap = min(b - a for a, b in pairwise(ordered))
    need((gap, D) == (11476067813812, 1738366812781), '899 minimum gap')
    need(ceil_log2_ratio(gap, D) == 3, '899 gap logarithm')
    need(
        first_depth(n, D, (3 * (1 << S) for S in range(1, 10))) == 8,
        'constant-four counterexample',
    )
    order = sorted(range(len(n)), key=n.__getitem__)
    h = direct_lift(n, D, order, 384)
    need(h[:27] == ordinary(899, 29)[1][:27], '899 protected ordinary prefix')
    need(
        [a - 1 for a in apply_A(near, h)] == [0] * 26 + [-384, -768, 1920],
        '899 three residuals',
    )
    need(certificate(n, D, 768) == ('gap', 0, 26, 564), '899 first failed pair')
    check.check('899 refutes depth <= ceil(log2 minimum gap)+4 for moduli 3*2^S', True)

    for word, m, c, M, expected_h, expected_k in (
        ([1, 1, 3], 3, 1, 2, [3, 5, 7], [0, -1, 1]),
        ([1, 1, 3], 3, 5, 2, [3, 5, 7], [-2, -3, -1]),
        ([1, 1, 5], 5, 1, 10, [3, 13, 23], [1, -2, -2]),
    ):
        n, D = reduced(*cycle(word, m, c))
        order = sorted(range(len(n)), key=n.__getitem__)
        h = direct_lift(n, D, order, M)
        need(h == expected_h, 'residual sign fixture lift')
        need(
            [a - c for a in apply_A(word, h, m)] == [M * x for x in expected_k],
            'residual signs',
        )
        need(certificate(n, D, M) is None, 'mixed signs allow floor survival')
    check.check('negative and mixed residuals do not imply a failed floor', True)


def window_checks(check: Checker, words: dict[str, list[int]]) -> None:
    """Check the complete depth table and the two-sided residue formulas."""
    table = {
        '573': (3, 9, 5, 2),
        '903': (4, 8, 7, 4),
        '3073': (4, 8, 6, 3),
        '2043': (2, 3, 1, 1),
        'offset13': (4, 4, 3, 2),
        'L2185': (15, 15, 14, 6),
        'shadow9520': (0, 1, 1, 1),
        'shadow8855': (0, 1, 1, 1),
    }
    for name, expected in table.items():
        n, D = reduced(*cycle(words[name]))
        ordered = sorted(n)
        gap = min(b - a for a, b in pairwise(ordered))
        depths = (
            ceil_log2_ratio(gap, D),
            first_depth(n, D, (1 << S for S in range(1, 64))),
            first_depth(n, D, (3 * (1 << S) for S in range(1, 64))),
            first_depth(n, D, (6**S for S in range(1, 64))),
        )
        need(depths == expected, f'{name}: depth table')
        if name == 'L2185':
            need(D.bit_length() == 24712, 'large reduced denominator')
            need(19384 * D < gap < 19385 * D, 'large minimum gap interval')
            need(68919 * D < min(n) < 68920 * D, 'large minimum interval')
        # A dyadic modulus strictly above 3H+1, with no denominator factor.
        M = 1 << ((3 * max(n) + D) // D).bit_length()
        need(3 * max(n) + D < M * D, 'height modulus')
        need(
            any(r * D > x for r, x in zip(residues(n, D, M), n)),
            'height single failure',
        )
    check.check(
        'eight exact depth rows and denominator-free single-floor height tests', True
    )

    for name, expected in (('573', 40), ('2043', 43)):
        n, D = cycle(words[name])
        need(
            first_depth(n, D, (1 << S for S in range(1, 64)), record_only=True)
            == expected,
            'record dyadic depth',
        )
    n, D = cycle(words['2043'])
    need(
        first_depth(n, D, (6**S for S in range(1, 32)), record_only=True) == 19,
        'record two-sided depth',
    )
    check.check('record single floors can be much slower than full rank floors', True)

    count = 0
    S, T = 15, 6
    M = (1 << S) * 3**T
    for name in ('offset13', '899', 'L2185', 'shadow9520', 'shadow8855'):
        word = words[name]
        n, D = cycle(word)
        direct = residues(n, D, M)
        for i in range(len(word)):
            need(
                truncated_residue(word, i, S, T) == direct[i],
                'two-sided truncated formula',
            )
            count += 1
    need(count == 34010, 'two-sided phase coverage')
    check.check(
        '34010 phases agree with the truncated forward/backward residue formulas', True
    )


def carry_fixture(
    word: list[int],
    expected: tuple[int | None, int | None],
    m: int = 3,
    c: int = 1,
    lower: int = 3,
    steps: int = 24,
) -> None:
    """Check direct profiles, both incidences and commutation at every stage."""
    n, D = cycle(word, m, c)
    need(min(n) > 0 and len(set(n)) == len(n), 'positive distinct source')
    order = sorted(range(len(n)), key=n.__getitem__)
    M = 2
    h = direct_lift(n, D, order, M, lower)
    rows = apply_A(word, h, m)
    need(all((a - c) % M == 0 for a in rows), 'initial row divisibility')
    k = [(a - c) // M for a in rows]
    first_fail, first_zero = None, None
    for stage in range(steps):
        need(
            h == direct_lift(n, D, order, M, lower),
            'refinement equals direct minimal lift',
        )
        need(
            [a - c for a in apply_A(word, h, m)] == [M * x for x in k],
            'literal shared rows',
        )
        loss = [x - D * v for x, v in zip(n, h)]
        survives = loss[order[0]] >= 0 and all(
            loss[j] >= loss[i] for i, j in pairwise(order)
        )
        need(survives == (certificate(n, D, M, lower) is None), 'rank loss criterion')
        if not survives and first_fail is None:
            first_fail = stage
        if not any(k) and first_zero is None:
            first_zero = stage
        k2, t2 = refine(word, order, k, 2, m)
        km, tm = refine(word, order, k, m, m)
        k2m, t2m = refine(word, order, k2, m, m)
        km2, tm2 = refine(word, order, km, 2, m)
        need(k2m == km2, 'commuting carry vectors')
        need(
            [a + 2 * b for a, b in zip(t2, t2m)]
            == [a + m * b for a, b in zip(tm, tm2)],
            'commuting threshold selections',
        )
        p = 2 if stage % 2 == 0 else m
        new_k, t = refine(word, order, k, p, m)
        need(0 <= t[order[0]] < p, 'base coefficient')
        need(
            all(0 <= t[j] - t[i] < p for i, j in pairwise(order)),
            'threshold coefficients',
        )
        h = [a + M * b for a, b in zip(h, t)]
        M *= p
        k = new_k
    need((first_fail, first_zero) == expected, 'first failure/zero stages')


def carry_checks(check: Checker, words: dict[str, list[int]]) -> None:
    """Run the eight nonintegral fixtures and all eight integer controls."""
    expected = {
        '573': 4,
        '903': 6,
        '3073': 6,
        '2043': 2,
        '899': 6,
        'L2185': 12,
        'shadow9520': 0,
        'shadow8855': 0,
    }
    for name, stage in expected.items():
        carry_fixture(
            words[name], (stage, None), steps=8 if name.startswith('shadow') else 24
        )
    check.check(
        'eight nonintegral sources: direct rows and commuting lifts, no zero states',
        True,
    )

    for name, m, c, seed, K, zero_stage in CONTROLS:
        word, actual = ordinary(seed, K, m, c)
        need(actual[-1] == seed, f'{name}: control closure')
        n, D = cycle(word, m, c)
        need(n == [D * x for x in actual[:-1]], f'{name}: exact integer control')
        lower = 1 if name == 'trivial' else 3
        carry_fixture(word, (None, zero_stage), m, c, lower)
        if m == 3 and c > 1:
            un, uD = cycle(word)
            need(reduced(un, uD)[1] == c, 'unit normalization changes denominator')
            need(
                first_depth(un, uD, (6**S for S in range(1, 25))) is not None,
                'normalized offset is detected',
            )
    check.check(
        'eight integer controls reach zero without a failed floor; normalized offsets fail',
        True,
    )


def main() -> int:
    """Run the complete retained finite check and propagate any failure."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    try:
        words = sources()
        small_checks(check, words)
        window_checks(check, words)
        carry_checks(check, words)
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
