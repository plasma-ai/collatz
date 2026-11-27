"""Reconstruct retained sources and check exact rank-gap digit refinements."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

RANK = Path(__file__).resolve().parents[3]
SPEC = importlib.util.spec_from_file_location(
    'rank_rows', RANK / 'evidence/util/arithmetic.py'
)
if SPEC is None or SPEC.loader is None:
    raise ImportError('Cannot load retained rank-row arithmetic')
ROWS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ROWS)
apply_A = ROWS.apply_A
certificate = ROWS.certificate
cycle = ROWS.cycle
direct_lift = ROWS.direct_lift
need = ROWS.need
ordinary = ROWS.ordinary
reduced = ROWS.reduced
refine = ROWS.refine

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


def gap_numerators(n, denominator, order, lower):
    """Return B with threshold excess a=B/denominator."""
    twice = [n[order[0]] - lower * denominator]
    twice.extend(
        n[j] - n[i] - 2 * denominator for i, j in zip(order, order[1:])
    )
    need(all(x % 2 == 0 for x in twice), 'odd rational threshold data')
    return [x // 2 for x in twice]


def threshold(v, order):
    """Read the first value and adjacent rank differences."""
    return [v[order[0]]] + [v[j] - v[i] for i, j in zip(order, order[1:])]


def cumulative(v, order):
    """Apply the cumulative-rank matrix without materializing it."""
    result = [0] * len(v)
    total = 0
    for i, x in zip(order, v):
        total += x
        result[i] = total
    return result


def check_profile(word, expected, m=3, c=1, lower=3, stages=16):
    """Check the source, gap cone, digits and both actual refinement orders."""
    n, denominator = reduced(*cycle(word, m, c))
    need(min(n) > 0 and len(set(n)) == len(n), 'positive distinct closed source')
    need(
        apply_A(word, n, m) == [c * denominator] * len(n),
        'both incidences of exact source rows',
    )
    order = sorted(range(len(n)), key=n.__getitem__)
    B = gap_numerators(n, denominator, order, lower)
    M = 2
    h = direct_lift(n, denominator, order, M, lower)
    k = [(x - c) // M for x in apply_A(word, h, m)]
    first_fail = first_zero = None
    order_checks = 0
    for stage in range(stages):
        d = M // 2
        inverse = pow(denominator, -1, d) if d > 1 else 0
        residues = [x * inverse % d for x in B]
        lifted = cumulative(residues, order)
        expected_h = [0] * len(h)
        for j, i in enumerate(order):
            expected_h[i] = lower + 2 * j + 2 * lifted[i]
        need(h == expected_h, 'rank-gap radix formula')
        need(
            h == direct_lift(n, denominator, order, M, lower),
            'radix profile equals direct minimal profile',
        )
        need(
            apply_A(word, h, m) == [c + M * x for x in k],
            'current shared-row residual',
        )
        passes = certificate(n, denominator, M, lower) is None
        need(
            passes == all(x >= denominator * r for x, r in zip(B, residues)),
            'threshold cone equals every residue floor',
        )
        if not passes and first_fail is None:
            first_fail = stage
        if not any(k) and first_zero is None:
            first_zero = stage
        numerators = [x - denominator * r for x, r in zip(B, residues)]
        need(all(x % d == 0 for x in numerators), 'quotient threshold numerators')
        numerators = [x // d for x in numerators]
        for p in (2, m):
            kp, t = refine(word, order, k, p, m)
            hp = [a + M * b for a, b in zip(h, t)]
            need(
                threshold(t, order)
                == [x * pow(denominator, -1, p) % p for x in numerators],
                'row-selected digits equal rank-gap radix digits',
            )
            need(
                hp == direct_lift(n, denominator, order, p * M, lower),
                'one-step actual profile',
            )
            other = m if p == 2 else 2
            kpo, tpo = refine(word, order, kp, other, m)
            hpo = [a + p * M * b for a, b in zip(hp, tpo)]
            need(
                hpo == direct_lift(n, denominator, order, 2 * m * M, lower),
                'both refinement orders select the actual endpoint',
            )
            need(
                apply_A(word, hpo, m) == [c + 2 * m * M * x for x in kpo],
                'both incidences after both orders',
            )
            order_checks += 1
        p = 2 if stage % 2 == 0 else m
        k, t = refine(word, order, k, p, m)
        h = [a + M * b for a, b in zip(h, t)]
        M *= p
    need((first_fail, first_zero) == expected, 'stated first floor and zero stages')
    return stages, order_checks


def profile_checks():
    """Replay the twenty source/control fixtures, with exact finite coverage."""
    cases = []
    for seed, K, fail in ((573, 29, 4), (903, 29, 6), (3073, 29, 6),
                          (2043, 46, 2), (899, 29, 6)):
        cases.append((ordinary(seed, K)[0], (fail, None), 3, 1, 3, 16))
    large = json.loads(
        (RANK.parents[1] / 'adaptive_arity/evidence/assets/word.json').read_text()
    )
    need(len(large) == 15601 and sum(large) == 24727, 'retained large word')
    cases.append((large, (12, None), 3, 1, 3, 16))
    prefix = ordinary(31, 37)[0]
    for count, last in ((9482, 5549), (8817, 5160)):
        cases.append((prefix + [1] * count + [last], (0, None), 3, 1, 3, 8))
    normalized_failures = {'offset5_19': 1, 'offset5_187': 3, 'offset59': 0}
    for name, m, c, seed, K, zero in CONTROLS:
        word, actual = ordinary(seed, K, m, c)
        need(actual[-1] == seed, 'literal integer control closes')
        n, denominator = reduced(*cycle(word, m, c))
        need(denominator == 1 and n == actual[:-1], 'integer control values')
        lower = 1 if name == 'trivial' else 3
        cases.append((word, (None, zero), m, c, lower, 16))
        if name in normalized_failures:
            need(reduced(*cycle(word))[1] == c, 'unit normalization denominator')
            cases.append((word, (normalized_failures[name], None), 3, 1, 3, 16))
    cases.append(([1, 1, 1, 1, 4], (3, None), 3, 1, 3, 16))
    stages = orders = 0
    for word, expected, m, c, lower, steps in cases:
        count, order_count = check_profile(word, expected, m, c, lower, steps)
        stages += count
        orders += order_count
    need((len(cases), stages, orders) == (20, 304, 608), 'complete declared coverage')
