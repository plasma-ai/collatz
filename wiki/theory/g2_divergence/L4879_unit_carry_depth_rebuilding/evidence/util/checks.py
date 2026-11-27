"""Replay fixed ordinary sources; the witness discovery search is not an input."""

import json
import runpy
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
AREA = Path(__file__).resolve().parents[3]
LIB = runpy.run_path(str(AREA / 'L4874_half_source_normalized_price/evidence/util/checks.py'))
require, step, v2 = LIB['require'], LIB['step'], LIB['v2']


def move(state, e):
    a, c = state
    b = c - 3**max(-a, 0) + 3**max(a, 0)
    aa, bb, f = LIB['pair_step'](a, b, e)
    return (aa, bb + 3**max(-aa, 0) - 3**max(aa, 0)), f


def path(state, word):
    inputs = []
    for e in map(int, word):
        state, f = move(state, e)
        require(0 <= state[0] <= 2, 'complete connector lag strip')
        inputs.append(str(f))
    return state, ''.join(inputs)


def inverse_minimum(x):
    odd_part, depth = x + 1, 0
    while odd_part % 3 == 0:
        odd_part //= 3
        depth += 1
    return 2**depth * odd_part - 1


def unit_rebuilding():
    witness = json.loads((HERE / 'assets/witness.json').read_text())
    n, word = witness['n'], witness['word']
    require(n == 269082880852794390897586022395, 'frozen ordinary source')
    require(len(word) == 96 and set(word) == {'0', '1'}, 'whole output word')
    require(n % 4 == 3 and n % 3 != 2 and v2(n + 1) == 2,
            'original congruences and depth')
    require(path((1, 0), '0011')[0] == (1, -4), 'initial unit entry')
    rebuilt = '1' + '0011'
    depth = 2
    for row in witness['connectors']:
        require(row['depth'] == depth, 'connected entry depths')
        after, inputs = path((1, -2**depth), '1' * (depth + 1))
        require(after == (0, (1 - 3**depth) // 2) and inputs == '1' * depth + '0',
                'forced interior exit')
        nxt, inputs = path(after, row['connector'])
        depth = row['next_depth']
        require(nxt == (1, -2**depth) and inputs == row['input_connector'],
                'exact connector and rebuilt depth')
        rebuilt += '1' * (row['depth'] + 1) + row['connector']
    require(depth == 12 and rebuilt + '1' * 13 == word, 'complete frozen word')
    require(LIB['original'](word) + 2**97 == n, 'one original residue realization')

    x, y, a = step(n), (n - 1) // 2, 1
    P, Q = 3, 1
    entries = {row['t']: row for row in witness['entries']}
    require(list(entries) == [5, 18, 41, 83], 'four specified entry clocks')
    require([entries[t]['j'] for t in entries] == [2, 4, 8, 12],
            'four specified depths')
    for t in range(len(word) + 1):
        q, p = 3**max(-a, 0), 3**max(a, 0)
        c = q * (x + 1) - p * (y + 1)
        require(Fraction(P, Q) == Fraction(p, q), 'full original multiplier ratio')
        require(x >= n and 0 <= a <= 2, 'full original floor and lag strip')
        if t in entries:
            row = dict(t=t, a=a, c=c, j=v2(c), X=x, Y=y, P=P, Q=Q,
                       input_run=v2(x + 1), output_run=v2(y + 1),
                       source_residue=n % 2**(t + 1))
            require(row == entries[t], 'exact full entry witness')
            require(a == 1 and c == -2**row['j'] and
                    row['input_run'] == row['j'] < row['output_run'],
                    'actual interior unit-minus-one entry')
        if t < len(word):
            f, e = x % 2, y % 2
            require(e == int(word[t]), 'actual fixed-source output parity')
            P, Q = P * 3**f, Q * 3**e
            a += f - e
            x, y = step(x), step(y)

    x = n
    for _ in range(98):
        require(inverse_minimum(x) >= n, 'consecutive odd inverse original floor')
        x = step(x)
    states, tail = LIB['complete_pair'](n, cap=20000)
    require((len(states), tail) == (743, 741), 'certified complete pair domain')
    require(all(x in (1, 2) and y in (1, 2) for x, y, _ in states[tail:]),
            'both coordinates reach the positive usual cycle')
    maximum = max(Fraction(abs(3**max(-a, 0) * x - 3**max(a, 0) * y),
                           n * 3**abs(a)) for x, y, a in states)
    require(maximum == Fraction(119574, 53816576170558878179517204479) < 1,
            'complete normalized price of the convergent control')
    return dict(n=n, word_length=len(word), entry_clocks=list(entries),
                states=len(states), tail=tail, maximum_price=str(maximum))


def zero_lift_entry():
    n, entry = 5535, 16
    states, tail = LIB['complete_pair'](n, cap=20000)
    x, y, a = states[entry]
    c = 3**max(-a, 0) * (x + 1) - 3**max(a, 0) * (y + 1)
    require((x, y, a, c) == (22447, 2495, 2, -16), 'zero-lift entry')
    require((v2(x + 1), v2(y + 1)) == (4, 6), 'interior remaining runs')
    require(n.bit_length() == 13 and n < 2**entry, 'all original bits fixed')
    require(max(abs(a) for _, _, a in states[:entry + 1]) == 3,
            'preceding lag bound')
    require(min([n] + [x for x, _, _ in states[:23]]) == n,
            'entire original floor through the output run')
    x = n
    for _ in range(24):
        require(inverse_minimum(x) >= n, 'zero-lift odd inverse original floor')
        x = step(x)
    # Replay the actual binary cylinder, with both whole powers retained.
    r, x, y, a, P, Q = 1, 2, 0, 1, 3, 1
    for t in range(entry):
        digit = (n >> (t + 1)) & 1
        if t + 1 >= n.bit_length():
            require(digit == 0, 'zero original lift beyond the last nonzero bit')
        r += digit * 2**(t + 1)
        x, y = x + digit * P, y + digit * Q
        f, e = x % 2, y % 2
        P, Q = P * 3**f, Q * 3**e
        a += f - e
        x, y = step(x), step(y)
        require(r == n % 2**(t + 2), 'least original cylinder residue')
    require((r, x, y, a) == (n, 22447, 2495, 2), 'whole zero-lift provenance')
    require(len(states) - tail == 2 and
            all(x in (1, 2) and y in (1, 2) for x, y, _ in states[tail:]),
            'certified usual cycle for the zero-lift control')
    return dict(n=n, clock=entry, source_bits=n.bit_length(), states=len(states))
