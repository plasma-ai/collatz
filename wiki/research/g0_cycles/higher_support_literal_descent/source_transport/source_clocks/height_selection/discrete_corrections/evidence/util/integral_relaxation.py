"""Exact forcing-cube and fractional-rounding first tests.

The full binary census is only for the single base stated in each record.
The fractional records deliberately fail the power-of-two forcing condition;
all their linear rank, integer clock, and determinant conditions are checked.
"""

import json
from fractions import Fraction
from itertools import product
from math import gcd

from check_arithmetic import canonical, cycle, need
from lattice_envelope import actual_word, heights, primitive_root
from replay_binary import clock_states

from output_paths import OUTPUT_DIR as OUT


def weights(e, m):
    out, s = [], 0
    for i, a in enumerate(e):
        out.append(m ** (len(e) - 1 - i) * 2**s)
        s += a
    return out


def binary_corners(e, m, b, p, Q=1):
    k = len(e)
    d = abs(2 ** sum(e) - m**k)
    modulus = d // gcd(d, abs(b * Q))
    W = weights(e, m)
    q = [2**t for t in p]
    cp = sum(w * t for w, t in zip(W, q))
    v0 = [e[i] + p[(i + 1) % k] - p[i] for i in range(k)]
    source = cycle(e, m, b)
    M = max(source)
    counts = {'all': 0, 'edge': 0, 'admitted': 0, 'strict_rank': 0}
    hits = []
    for z in product((0, 1), repeat=k):
        counts['all'] += 1
        v = tuple(v0[i] + z[i] - z[(i + 1) % k] for i in range(k))
        if min(v) < 1:
            continue
        counts['edge'] += 1
        if (2 * cp - sum(w * t * a for w, t, a in zip(W, q, z))) % modulus:
            continue
        counts['admitted'] += 1
        h = [p[i] - z[i] for i in range(k)]
        qh = [Fraction(2) ** t for t in h]
        R = clock_states(e, qh, m, b)
        y = [r / qq for r, qq in zip(R, qh)]
        need(all(Q % a.denominator == 0 for a in y), 'binary admission')
        for i in range(k):
            need(m * y[i] + b == 2 ** v[i] * y[(i + 1) % k], 'binary rows and seam')
        strict = max(y) < M
        short = primitive_root(v)
        if strict and len(short) > 1:
            counts['strict_rank'] += 1
        hits.append(
            {
                'drop': z,
                'word': v,
                'primitive_word': short,
                'same_source': canonical(short) == canonical(e),
                'maximum': str(max(y)),
                'strict_maximum': strict,
                'values': list(map(str, y)),
            }
        )
    return {
        'source': e,
        'm': m,
        'b': b,
        'Q': Q,
        'base': p,
        'source_values': list(map(str, source)),
        'modulus': modulus,
        'counts': counts,
        'admitted_corners': hits,
    }


def relaxed(e, v, m, b):
    k = len(e)
    v = v * (k // len(v))
    x, y = cycle(e, m, b), cycle(v, m, b)
    need(max(y) < max(x), 'strict rational rank')
    odd_factor = y[0].denominator
    need(odd_factor > 1 and odd_factor % 2 == 1, 'nontrivial odd conductor')
    need(all(a.denominator == odd_factor for a in y), 'common conductor')
    h = heights(e, v)
    s = odd_factor.bit_length()
    p = [a + s for a in h]
    q = [2**a for a in p]
    z = Fraction(2) * (1 - Fraction(odd_factor, 2**s))
    need(0 < z < 1, 'fractional uniform bit')
    qh = [a * (1 - z / 2) for a in q]
    R = clock_states(e, qh, m, b)
    need(all(a.denominator == 1 for a in qh + R), 'integral forcing and clock')
    need(all(R[i] < max(x) * qh[i] for i in range(k)), 'all strict rank inequalities')
    need([R[i] / qh[i] for i in range(k)] == y, 'rational decoded return')
    for i in range(k):
        need(2 ** e[i] * R[(i + 1) % k] - m * R[i] == b * qh[i], 'clock seam')
        need(e[i] + p[(i + 1) % k] - p[i] == v[i], 'literal exponent ratios')
    W = weights(e, m)
    D = 2 ** sum(e) - m**k
    cp = sum(W[i] * q[i] for i in range(k))
    cq = sum(W[i] * qh[i] for i in range(k))
    need(cq.denominator == 1 and (b * cq) % D == 0, 'full determinant')
    # Exact continuous admission equation, including the integer lift.
    modulus = abs(D) // gcd(abs(D), abs(b))
    need(((2 - z) * cp / modulus).denominator == 1, 'integral residue lift')
    corners = binary_corners(e, m, b, p)
    return {
        'source': e,
        'target': v,
        'm': m,
        'b': b,
        'source_maximum': str(max(x)),
        'target_maximum': str(max(y)),
        'base_height': p,
        'fractional_drop': str(z),
        'forcing': list(map(str, qh)),
        'integer_clock': list(map(str, R)),
        'target_values': list(map(str, y)),
        'forcing_odd_gcd': odd_factor,
        'carry': str(cq),
        'determinant': D,
        'integer_residue_lift': str((2 - z) * cp / modulus),
        'binary_corners': corners,
    }


def main():
    cases = [
        ('unit_trivial', (2,), 3, 1),
        ('minus5', (1, 2), 3, -1),
        ('minus17', actual_word(17, 3, -1), 3, -1),
        ('five13', actual_word(13, 5, 1), 5, 1),
        ('five17', actual_word(17, 5, 1), 5, 1),
        ('offset59least', (1, 2, 1, 2, 1, 3), 3, 59),
        ('native347', actual_word(347, 3, 5), 3, 5),
    ]
    out = {'source_forcing_cube': [], 'integral_clock_relaxations': []}
    for name, e, m, b in cases:
        r = binary_corners(e, m, b, [1] * len(e))
        r['name'] = name
        out['source_forcing_cube'].append(r)
        print('cube', name, r['counts'], flush=True)
    for name, e, v, m, b in [
        ('five17', (1, 3, 3), (2, 2, 3), 5, 1),
        ('five13', (1, 1, 5), (2, 2, 3), 5, 1),
        ('offset59least', (1, 2, 1, 2, 1, 3), (2, 1, 2), 3, 59),
        ('retainedQ1', (1,) * 12 + (2, 3, 7), (2, 1, 2, 2, 1), 3, 1),
    ]:
        r = relaxed(e, v, m, b)
        r['name'] = name
        out['integral_clock_relaxations'].append(r)
        print(
            'relaxed',
            name,
            'rank',
            r['target_maximum'],
            'corners',
            r['binary_corners']['counts'],
            flush=True,
        )
    least = out['integral_clock_relaxations'][0]
    need(least['fractional_drop'] == '1/2', 'least multiplier-five fraction')
    need(least['integer_clock'] == ['61', '154', '97'], 'least exact clock')
    need(
        least['binary_corners']['counts']['admitted'] == 2, 'exact two admitted corners'
    )
    need(
        all(r['same_source'] for r in least['binary_corners']['admitted_corners']),
        'rounding only old class',
    )
    (OUT / 'integral_relaxation.json').write_text(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    main()
