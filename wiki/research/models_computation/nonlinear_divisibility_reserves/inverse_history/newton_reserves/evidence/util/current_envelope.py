"""Current-size max-envelope repair: proved floor, tested payment.

The nine-step ratio here means the 9/8 ratio, not a nine-bit word.
Its native payment counterexample is retained, not averaged away.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from util.newton import differences
from util.normal_form import (
    SPECS,
    arc_cylinder,
    block,
    original,
    replay,
    require,
)
from util.root_reserve import J, extend

POWERS = {'ge': (7, 2), 'nine': (12, 5), 'eleven': (106, 2)}
THRESHOLDS = {'ge': 4, 'nine': 8, 'eleven': 4}


def analytic_checks(kind):
    p, q, _ = SPECS[kind]
    m, C = POWERS[kind]
    h, D = p - q, 3 * q - p
    require(C * (p - 1) ** m > p**m, 'unconditional initial floor')
    require(2 * p**m > q ** (m + 1), 'unconditional forward floor')
    L = F(p + 1, q) ** m
    S = THRESHOLDS[kind]
    good_contraction = max(L * F(S * h + D, S * q * q), L * F(2, S * q))
    require(good_contraction < F(7, 8), 'whole high-amplitude domain payment')
    return {
        'degree': m,
        'C': C,
        'high_amplitude_threshold': S,
        'contraction_upper': str(good_contraction),
    }


def evaluate(kind, path, detailed=False):
    p, q, _ = SPECS[kind]
    m, C = POWERS[kind]
    D = 3 * q - p
    Ks, es = zip(*path)
    As = differences(Ks)
    Ms = [max(D * abs(a), 2**b) for b, a in enumerate(As)]
    vals = [F(C * K**m * M, q**b) for b, (K, M) in enumerate(zip(Ks, Ms))]
    signals = [F(M, 2**b) for b, M in enumerate(Ms)]
    failures = []
    for b, value in enumerate(vals):
        require(value > 1, 'proved all-input floor')
        if b < len(path) - 1:
            require(
                replay(original(kind, *path[b]), block(kind, es[b]))
                == original(kind, *path[b + 1]),
                'literal native replay',
            )
            if signals[b] >= THRESHOLDS[kind]:
                require(vals[b + 1] < F(7, 8) * value, 'high-amplitude payment')
            if vals[b + 1] > F(7, 8) * value:
                failures.append(b)
    result = {
        'root': path[0],
        'edges': len(path) - 1,
        'min_nonterminal_signal': str(min(signals[:-1], default=F(10**100))),
        'insufficient_contraction_edges': failures,
    }
    if detailed:
        result.update(
            {
                'path': path,
                'originals': [original(kind, *state) for state in path],
                'As': As,
                'M': Ms,
                'signals': [str(x) for x in signals],
                'values': [str(x) for x in vals],
                'ranks': [J(x, F(7, 8)) for x in vals],
                'value_ratios': [str(b / a) for a, b in zip(vals, vals[1:])],
            }
        )
    return result


def first_tests(kind):
    p, q, coset = SPECS[kind]
    seen, rows = set(), []
    min_signal = None
    failures = []
    for size in range(2, 9):
        for es in product((0, 1), repeat=size):
            k = arc_cylinder(p, q, es, coset)[0]
            path = extend(p, q, k, es[0], 256)
            if path[0] in seen:
                continue
            seen.add(path[0])
            row = evaluate(kind, path)
            sig = F(row['min_nonterminal_signal'])
            min_signal = sig if min_signal is None else min(sig, min_signal)
            if row['insufficient_contraction_edges']:
                failures.append(row)
    for name, es in (
        ('alternating', tuple(j % 2 for j in range(65))),
        ('thue_morse', tuple(j.bit_count() % 2 for j in range(65))),
        ('two_long_runs', (0,) * 33 + (1,) * 33 + (0,) * 33),
    ):
        k = arc_cylinder(p, q, es, coset)[0]
        path = extend(p, q, k, es[0], 256)
        row = evaluate(kind, path)
        row['word'] = name
        rows.append(row)
        if row['insufficient_contraction_edges']:
            failures.append(row)
    if kind in ('ge', 'eleven'):
        require(not failures, 'retained finite native payment test')
        require(min_signal >= 4, 'retained native high-amplitude first test')
    return {
        'distinct_short_roots': len(seen),
        'min_short_nonterminal_signal': str(min_signal),
        'insufficient_contraction_count': len(failures),
        'first_failure': failures[:1],
        'long_prefixes': rows,
    }


def run():
    out = {}
    for kind in SPECS:
        out[kind] = {
            'analytic': analytic_checks(kind),
            'first_tests': first_tests(kind),
        }
    path = extend(9, 8, 236860864, 0, 256)
    row = evaluate('nine', path, True)
    require(row['As'][9:11] == [0, 2], 'retained carry cancellation')
    require(
        row['originals'][9:11] == [10939210859, 12306612217],
        'retained native source and image',
    )
    require(F(row['value_ratios'][9]) > 1, 'current max-envelope increases')
    require(row['ranks'][10] >= row['ranks'][9], 'strict natural payment fails')
    out['nine_native_counterexample'] = row
    require(115**7 < 2**48, 'GE high-amplitude conditional clock bridge')
    high_coeff = [100 - F(325, 3) * F(7, 8), 105, -205 - F(325, 3) * F(7, 8) * 6]
    require(
        high_coeff == [F(125, 24), 105, -F(3095, 4)], 'high-amplitude bridge algebra'
    )
    out['conditional_ge_high_amplitude_clock_floor'] = {
        'coefficients': [str(x) for x in high_coeff],
        'nonterminal_floor': -774,
        'all_native_floor': -1174,
        'premise': 'M_B >= 4*2**B at all nonterminal native GE states',
    }
    generic = extend(13, 8, 3, 0, 256)
    require(
        generic == [(3, 0), (5, 1), (8, 0), (13, 0)], 'generic actual-history control'
    )
    generic_As = differences([K for K, e in generic])
    generic_signal = F(max(11 * abs(generic_As[2]), 4), 4)
    require(generic_signal == F(11, 4) < 4, 'h>4 is not a high-amplitude theorem')
    out['generic_high_amplitude_counterexample'] = {
        'ratio': '13/8',
        'root_history': generic,
        'As': generic_As,
        'nonterminal_depth': 2,
        'signal': str(generic_signal),
        'scope': 'refutes h>4 alone, not either native high-amplitude statement',
    }
    out['scope'] = (
        'Floor unconditional for all three; payment false on 9/8; GE and eleven-step global payment and high-amplitude conditions open.'
    )
    return out
