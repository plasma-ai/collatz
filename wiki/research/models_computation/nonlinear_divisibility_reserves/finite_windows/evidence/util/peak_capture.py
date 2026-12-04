"""Peak-capture and native-block first tests, with exact integer arithmetic."""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from .check import macro, orbit, parity, phi, rank, require, window

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
LANGUAGES = (
    ('GE', ('1101110', '1110110')),
    ('nine', ('110', '101')),
    ('eleven', ('11110111000', '11110110100')),
)


def constants(words):
    data = []
    for word in words:
        a, b, d = 1, 0, 1
        for j, bit in enumerate(word):
            # An actual native block begins at an odd integer >= 3.
            data.append((Fraction(3 * a + b, 3 * d), word, j, a, b, d))
            if bit == '1':
                a, b = 3 * a, 3 * b + d
            d *= 2
    C = max(row[0] for row in data)
    p, q = 3 ** words[0].count('1'), 2 ** len(words[0])
    s = 1
    while p**s * C.denominator < q**s * C.numerator:
        s += 1
    require(
        s == 1 or p ** (s - 1) * C.denominator < q ** (s - 1) * C.numerator,
        'least sufficient number of extra native blocks',
    )
    return p, q, C, s, data


def encode(bits):
    r = 0
    for j, bit in enumerate(bits):
        if parity(r, j + 1)[j] != bit:
            r += 1 << j
    require(parity(r, len(bits)) == bits, 'actual parity cylinder')
    return r


def native_source(name, bits):
    residue = encode(bits)
    modulus = 1 << len(bits)
    lift = 4
    while True:
        m = residue + lift * modulus
        if m % 3 and (name != 'GE' or m % 36 == 31):
            return m
        lift += 1


def block_test(name, words):
    ell = len(words[0])
    p, q, C, s, prefixes = constants(words)
    # A deliberately short constant horizon lets the overtaking certificate
    # be tested, without claiming a counterexample to N(m)=2*h(m)^2.
    N = 2 * ell
    count = N // ell + s
    labels = [j % 2 for j in range(count)]
    bits = [int(bit) for j in labels for bit in words[j]] + [1]
    m = native_source(name, bits)
    values = orbit(m, count * ell)
    require(len(values) == count * ell + 1 and min(values) > 1, 'no halted-prefix lift')
    require([x & 1 for x in values] == bits, 'all literal block guards')
    boundaries = values[::ell]
    for j, (x, y) in enumerate(zip(boundaries, boundaries[1:])):
        require(q * y > p * x and y > x, 'positive affine block growth')
        require(
            all(Fraction(v, x) <= C for v in values[j * ell : (j + 1) * ell]),
            'all literal within-block values satisfy the rational bound',
        )
        if name == 'GE':
            require(x % 36 == y % 36 == 31, 'original GE native source and quotient')
            tx, ty = (x + 5) // 36, (y + 5) // 36
            require(
                128 * ty == 243 * tx - (8 + labels[j]),
                'native incoming/outgoing GE equation',
            )
        elif name == 'nine':
            require(
                8 * (y + 6) == 9 * (x + 6) + (-1 if labels[j] == 0 else 1),
                'native 9/8 shifted equation',
            )
        else:
            require(
                2048 * (y + 17) == 2187 * (x + 17) + 128 * labels[j],
                'native eleven-step shifted equation',
            )
    source_max = window(m, N)[0]
    late_score = phi(boundaries[-1]) + count * ell
    require(
        boundaries[-1] >= max(values[: N + 1]),
        'later boundary dominates every earlier height',
    )
    require(late_score > source_max, 'strict overtaking of the entire short window')
    positions = [
        j for j, x in enumerate(values) if x & 1 and (j == 0 or values[j - 1] % 2 == 0)
    ]
    failures = []
    for i, j in zip(positions, positions[1:]):
        x, y = values[i], values[j]
        require(macro(x)[:2] == (y, j - i), 'actual complete core segment')
        margin = window(x, N)[0] - window(y, N)[0] - (j - i)
        if margin < 0:
            failures.append({'source': x, 'image': y, 'cost': j - i, 'margin': margin})
    require(
        failures, 'a constant-window payment failure on the same native integer path'
    )
    return {
        'name': name,
        'words': words,
        'p': p,
        'q': q,
        'ell': ell,
        'C': str(C),
        's': s,
        'prefix_affines': prefixes,
        'short_test_horizon': N,
        'literal_block_count': count,
        'source': m,
        'height': m.bit_length(),
        'last_boundary': boundaries[-1],
        'source_max': source_max,
        'late_score': late_score,
        'failed_constant_window_edges': failures,
        'conditional_F2_bound_additive_constant': s - 1,
    }


def run():
    out = {'blocks': [block_test(name, words) for name, words in LANGUAGES]}
    examples = []
    for m in (7, 31, 41, 109, 145, 541):
        values = orbit(m, 10000)
        require(values[-1] == 1, 'finite illustrative peak, not a termination premise')
        scores = [phi(x) + j for j, x in enumerate(values)]
        maximum = max(scores)
        first = scores.index(maximum)
        N = 2 * m.bit_length() ** 2
        require(
            first <= N and rank(m, Fraction(2)) == maximum,
            'retained complete peak capture',
        )
        examples.append(
            {
                'm': m,
                'stopping_time': len(values) - 1,
                'N': N,
                'first_global_max_time': first,
                'global_max': maximum,
                'maximizing_state': values[first],
            }
        )
    out['known_complete_orbits'] = examples
    rows = []
    for k in (3, 5, 7, 9, 13, 21, 33, 95, 127, 255, 511):
        m = (1 << k) - 1
        z, w, peak, odd, even = macro(m)
        require(
            (odd, even, w, peak, z) == (k, 1, k + 1, 3**k - 1, (3**k - 1) // 2),
            'literal all-odd creation family',
        )
        h = z.bit_length()
        L = 2 * k * k - k - 1
        common = window(z, L)[0]
        prefix = (h + 1) ** 2 - 1
        target = orbit(z, 2 * h * h)
        tail = max((phi(x) + j for j, x in enumerate(target) if j > L), default=None)
        require(
            rank(m, Fraction(2)) == k + 1 + max(prefix, common),
            'closed creation decomposition',
        )
        require(
            tail is None or tail <= max(prefix, common),
            'finite creation-family first test',
        )
        rows.append(
            {
                'k': k,
                'm': m,
                'z': z,
                'target_height': h,
                'common_horizon': L,
                'closed_prefix_ceiling': prefix,
                'common_max': common,
                'tail_max': tail,
            }
        )
    out['creation_family'] = rows
    (HERE / 'peak_results.json').write_text(
        json.dumps(out, default=str, indent=2) + '\n'
    )
    return {
        'peak_capture_examples': examples,
        'block_bounds': [
            {
                key: row[key]
                for key in ('name', 'ell', 'C', 's', 'source_max', 'late_score')
            }
            for row in out['blocks']
        ],
        'creation_inputs': len(rows),
    }
