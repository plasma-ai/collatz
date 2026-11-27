"""Exact coverage controls for source-first filters, with the full image guard."""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path

from util.temporal_filter_graph import value
from util.temporal_filter_sources import DEG, H, branch_paths, source_test

EVIDENCE = Path(__file__).resolve().parents[1]

P, Q, D = 243, 128, 115


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def path(y, n):
    ys, ss = [y], []
    for j in range(n):
        a, bit = divmod(ys[-1], Q)
        need(bit in (0, 1), 'literal input legality')
        ss.append(bit)
        ys.append(P * a + bit)
    return ys, ss


def original_minima():
    # Reuse the retained exact minima; no enlargement of their census.
    data = json.loads((EVIDENCE / 'assets/binary_two_ended.json').read_text())['minima']
    rows = []
    for entry in data:
        if entry['target'] != 107 or 2 * entry['n'] < len(H):
            continue
        y, n = int(entry['source']), 2 * entry['n']
        ys, ss = path(y, n)
        need(ys[entry['n']] == int(entry['mu']), 'retained midpoint replay')
        outs = [
            sum(h * s for h, s in zip(H, ss[j : j + len(H)])) for j in range(n - DEG)
        ]
        yp = sum(h * ys[i] for i, h in enumerate(H))
        need(yp % D == 107, 'automatic original class on every actual minimum')
        bad = next((i for i, t in enumerate(outs) if t not in (0, 1)), None)
        rows.append(
            {
                'input_length': n,
                'source': y,
                'word': ''.join(map(str, ss)),
                'output_source': yp,
                'output_positive_smaller': 107 <= yp < y,
                'first_bad_digit': bad,
                'bad_value': outs[bad] if bad is not None else None,
            }
        )
    return rows


def native_content_table():
    component, paths = branch_paths()
    rows = []
    A = sum(h * P**i * Q ** (DEG - i) for i, h in enumerate(H))
    for state in component['states']:
        word = f'{state:08b}'
        E = [0]
        for i, s in enumerate(word):
            E.append(P * E[-1] + (172 - 36 * int(s)) * Q**i)
        B = sum(h * E[i] * Q ** (DEG - i) for i, h in enumerate(H))
        rows.append(
            {'state': state, 'word': word, 'A': A, 'B': B, 'content': gcd(A, B)}
        )
    return rows


def finite_image_and_zero():
    component, paths = branch_paths()
    row = source_test(paths, [0, 1, 1, 0])
    y = row['source']
    ys, ss = path(y, len(row['input']))
    # Every integral temporal filter has the ordinary output-prefix guard.
    tests = []
    for hh in (H, [2, -1], [243, -371, 128], [137, -135, -1], [1, 0, 0]):
        d = len(hh) - 1
        out0 = sum(h * ys[i] for i, h in enumerate(hh))
        for k in (1, 4, 12):
            digits = [
                sum(h * s for h, s in zip(hh, ss[j : j + d + 1])) for j in range(k)
            ]
            E = D * sum(t * P ** (k - 1 - j) * Q**j for j, t in enumerate(digits))
            end = sum(h * ys[k + i] for i, h in enumerate(hh))
            need(P**k * out0 - E == Q**k * end, 'entire output-prefix congruence')
            tests.append(
                {
                    'filter': hh,
                    'length': k,
                    'binary_output': all(t in (0, 1) for t in digits),
                    'guard_quotient_is_actual_filtered_endpoint': True,
                }
            )
    A, B = row['raw_z_pair']
    z, zp = row['z_source'], row['z_companion']
    k = (zp.bit_length() + 6) // 7
    residue = zp % Q**k
    bb = B - Q**DEG * residue
    g = gcd(A, bb)
    need(residue == zp and A * z + bb == 0, 'ordinary reconstruction eventually zero')
    need([A // g, bb // g] == [1, -z], 'full primitive fixed-seed zero line')
    # Source-annihilator tuning can hit any original target, while preserving alpha.
    # Z(X)=(QX-P)(X-1), and Z(S)y_j=D(s_j-s_(j+1)).
    j = next(i for i in range(len(ss) - 1) if ss[i] != ss[i + 1])
    base = [2, -1]
    old = 2 * ys[0] - ys[1]
    target = 107
    step = D * (ss[j] - ss[j + 1])
    need((target - old) % step == 0, 'exact original-lattice annihilator tuning')
    multiplier = (target - old) // step
    tuned = base + [0] * (j + 3 - len(base))
    for i, a in enumerate([P, -(P + Q), Q]):
        tuned[j + i] += multiplier * a
    new = sum(h * ys[i] for i, h in enumerate(tuned))
    t0 = sum(h * ss[i] for i, h in enumerate(tuned))
    need(
        new == target and sum(tuned) == 1 and value(tuned) == F(13, 128),
        'seed/ratio/conductor source-first tuning',
    )
    need(
        t0 % Q == target % Q and t0 not in (0, 1),
        'tuning cannot repair a bad actual target residue',
    )
    return {
        'image_tests': tests,
        'eventual_zero': {
            'output_macros': k,
            'full_content': g,
            'primitive': [A // g, bb // g],
            'evaluation': 0,
            'source_z': z,
        },
        'annihilator_tuning_failure': {
            'first_switch': j,
            'target': target,
            'multiplier': multiplier,
            'filter': tuned,
            'unchanged_alpha': str(value(tuned)),
            'first_output_digit': t0,
            'first_output_residue': t0 % Q,
        },
    }


def arc_control():
    e = [F(2 * P - Q, P + Q), F(2 * Q - P, P + Q)]
    need(all(0 <= x <= 1 for x in e), 'signed periodic errors in unit interval')
    need(
        all(P * e[i] - Q * e[1 - i] == D * [2, -1][i] for i in (0, 1)),
        'signed periodic recurrence',
    )
    rows = []
    for n in (2, 6, 20, 50):
        digits = [2 if i % 2 == 0 else -1 for i in range(n)]
        modulus = Q**n
        r = (
            D
            * sum(s * Q**i * pow(P, -i - 1, modulus) for i, s in enumerate(digits))
            % modulus
        )
        y = r + modulus * ((107 - r) * pow(modulus, -1, D) % D)
        need(y >= 107, 'positive original signed-prefix lift')
        beta = (F(y) - e[0]) / D
        state = y
        for i, s in enumerate(digits):
            u = beta * F(P, Q) ** i
            frac = u - (u.numerator // u.denominator)
            need(
                frac == (107 - e[i % 2]) / D and F(106, 115) <= frac <= F(107, 115),
                'literal positive original arc itinerary',
            )
            need(state % Q == s % Q and state % D == 107, 'four-residue integral map')
            state = (P * state - D * s) // Q
        need(y % Q == 2, 'arc is not a binary source')
        rows.append(
            {'length': n, 'source': y, 'bits': y.bit_length(), 'initial_residue': y % Q}
        )
    return {
        'real_errors': list(map(str, e)),
        'four_possible_digits': [-1, 0, 1, 2],
        'finite_original_arc_lifts': rows,
    }


def controls():
    out = {}
    for p, q in ((243, 128), (3125, 128), (3, 2)):
        alpha = sum(F(h) * F(p, q) ** i for i, h in enumerate(H))
        out[f'{p}/{q}'] = str(alpha)
    # The Q=2 map is defined on every integer; this source must not be excluded.
    y, ss = 2, []
    for _ in range(60):
        a, s = divmod(y, 2)
        ss.append(s)
        y = 3 * a + s
    bad = next(
        i
        for i in range(len(ss) - DEG)
        if sum(h * s for h, s in zip(H, ss[i : i + len(H)])) not in (0, 1)
    )
    out['q2_source_two'] = {
        'prefix': ''.join(map(str, ss)),
        'first_bad_index': bad,
        'bad_digit': sum(h * s for h, s in zip(H, ss[bad : bad + len(H)])),
    }
    # A word-complete finite input defeats every genuine contracting filter.
    witness = next(
        w
        for w in product((0, 1), repeat=len(H))
        if sum(h * s for h, s in zip(H, w)) not in (0, 1)
    )
    out['disjunctive_obstruction_word'] = ''.join(map(str, witness))
    out['disjunctive_obstruction_digit'] = sum(h * s for h, s in zip(H, witness))
    return out


def run():
    out = {
        'minima': original_minima(),
        'native_content': native_content_table(),
        'image_and_zero': finite_image_and_zero(),
        'arc': arc_control(),
        'controls': controls(),
    }
    return out
