"""Replay a costed mismatch-flux certificate on the original complete source.

The retained vector is checked directly; its discovery lattice and cached
success output are not inputs. Every bound uses integer or rational arithmetic.
"""

import json

from gmpy2 import mpq

from . import literal
from .source import ASSETS, GUARDED, exact_profile, load, need, numerators


def source_affine(w, r, j):
    k = len(w)
    forward, backward = (j - r) % k, (r - j) % k
    a, b = mpq(1), mpq(0)
    if forward <= backward:
        for t in range(forward):
            e = w[(r + t) % k]
            a, b = 3 * a / (1 << e), (3 * b + 1) / (1 << e)
    else:
        for t in range(1, backward + 1):
            e = w[(r - t) % k]
            a, b = (1 << e) * a / 3, ((1 << e) * b - 1) / 3
    return a, b


def verify():
    witness = json.loads((ASSETS / 'mismatch_flux.json').read_text())
    w = load(GUARDED / 'evidence/assets/near_critical_word.json')
    k = len(w)
    need(
        k == witness['K'] == 15601 and sum(w) == witness['A'] == 24727,
        'complete original source domain',
    )
    d, rho = numerators(w)
    r = min(range(k), key=lambda i: rho[i])
    need(r == witness['minimum'] == 160, 'actual minimum of the full source')
    rows = dict(witness['row_coefficients'])
    need(sum(rows.values()) == 0, 'original recurrence-row combination is zero')
    original, form = {}, {}
    for i, c in rows.items():
        original[i] = original.get(i, 0) - 3 * c
        j = (i + 1) % k
        original[j] = original.get(j, 0) + (1 << w[i]) * c
        factor = (1 << w[i]) - (1 << w[j])
        literal.plus(form, ('x', (i + 2) % k), c * factor)
    original = {i: c for i, c in original.items() if c}
    need(original == dict(witness['original_zero']), 'original literal zero vector')
    need(sum(c * rho[i] for i, c in original.items()) == 0, 'exact original zero')
    need(
        sum(original.values()) == witness['original_sum'] == 6,
        'even but nonbalanced original coefficients',
    )
    need(
        sum(abs(c) for c in original.values()) == witness['original_mass'] == 288
        and len(original) == witness['original_support'] == 21,
        'original literal cost',
    )
    n = sum(c * rho[j] for (_, j), c in form.items())
    need(
        sum(c * rho[(i + 1) % k] for i, c in original.items()) == n,
        'source-row mismatch transport',
    )
    need(n % 4 == 2 and witness['levels'] == [1, 0], 'odd normalized flux')
    odd = literal.divide(w, form, 2, 1)
    need(
        sum(c * rho[j] for (_, j), c in odd.items()) * 2 == n
        and sum(odd.values()) % 2 == 1,
        'literal odd division',
    )
    even = {key: -c for key, c in odd.items()}
    literal.literal_constant(w, even, 1)
    need(even == {('x', j): c for j, c in witness['vector']}, 'retained even vector')
    need(
        sum(abs(c) for c in even.values()) == witness['mass'] == 210
        and max(abs(c) for c in even.values()) == witness['height'] == 34
        and len(even) == witness['support'] == 18,
        'literal mass, height and support',
    )
    need(
        sum(even.values()) % 2 == 0
        and sum(c * rho[j] for (_, j), c in even.items()) == d - n // 2
        and 0 < d - n // 2 < 2 * d,
        'nonzero strict even image',
    )
    a, b = mpq(0), mpq(0)
    for (_, j), c in form.items():
        aj, bj = source_affine(w, r, j)
        a, b = a + c * aj / 2, b + c * bj / 2
    need(
        [str(a), str(b)] == witness['normalized_affine'],
        'actual normalized affine form',
    )
    need(
        a == mpq(65, 509607936) and b == mpq(-4665007, 509607936),
        'explicit normalized source slope and offset',
    )
    _, _, lo, hi, _, _ = exact_profile(w[r:] + w[:r], 0)
    upper = mpq(*witness['endpoint_upper'])
    need(
        upper == mpq(3593, 1000000) and 0 < a * lo + b <= a * hi + b < upper < 1,
        'strict bound throughout the complete Sigma interval',
    )
