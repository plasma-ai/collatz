"""Exact focused tests of simultaneous returns and sparse min-plus comparisons.

Finite witnesses only; no arithmetic matching or unbounded-dimensional theorem
is certified by this script. Standard-library Python; normally a few seconds.
Every obligation fails explicitly, including under python -O.
"""

from __future__ import annotations

import json
from collections import Counter, deque
from fractions import Fraction
from itertools import product


def require(condition, message):
    if not condition:
        raise ValueError(message)


def identity(n):
    return tuple(tuple(0 if i == j else None for j in range(n)) for i in range(n))


def multiply(a, b, optimize=max):
    n = len(a)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            candidates = [
                a[i][k] + b[k][j]
                for k in range(n)
                if a[i][k] is not None and b[k][j] is not None
            ]
            row.append(optimize(candidates) if candidates else None)
        out.append(tuple(row))
    return tuple(out)


def word_matrix(word, matrices, optimize=max):
    out = identity(len(matrices['f']))
    for letter in word:
        out = multiply(out, matrices[letter], optimize)
    return out


def support(a):
    return tuple(sum(1 << j for j, x in enumerate(row) if x is not None) for row in a)


def boolean_product(a, b):
    rows = []
    for row in a:
        result = 0
        for j in range(len(b)):
            if row & (1 << j):
                result |= b[j]
        rows.append(result)
    return tuple(rows)


def next_control(state, letter):
    c, d, phase = state
    return (c ^ (letter == 't'), d ^ (letter == 'f'), (phase + 1) % 3)


def euler_word_after_f_cycle():
    states = list(product(range(2), range(2), range(3)))
    outgoing = {s: ['t', 'f'] for s in states}
    state = (0, 0, 0)
    for _ in range(6):
        outgoing[state].remove('f')
        state = next_control(state, 'f')
    require(state == (0, 0, 0), 'f^6 must return the phase')
    stack, letters, reversed_tour = [(0, 0, 0)], [], []
    while stack:
        state = stack[-1]
        if outgoing[state]:
            letter = outgoing[state].pop()
            stack.append(next_control(state, letter))
            letters.append(letter)
        else:
            stack.pop()
            if letters:
                reversed_tour.append(letters.pop())
    require(all(not out for out in outgoing.values()), 'remaining graph disconnected')
    return ''.join(reversed(reversed_tour))


def build_coupled_example():
    n = 11
    matrices = {letter: [[None] * n for _ in range(n)] for letter in 'ft'}
    potentials = ((0, 3, -2), (1, -4, 2))
    groups = ((0, 1), (2,))
    gains = ({'f': (2, -4), 't': (5, -3)}, {'f': (-3, 5), 't': (4, -6)})
    for component, offset in enumerate((0, 3)):
        h = potentials[component]
        for letter in 'ft':
            for cls in range(2):
                flip = letter == ('t' if component == 0 else 'f')
                target = cls ^ flip
                for i in groups[cls]:
                    for j in groups[target]:
                        matrices[letter][offset + i][offset + j] = (
                            gains[component][letter][cls] + h[j] - h[i]
                        )
    matrices['f'][0][3] = 17
    matrices['t'][2][5] = 19
    matrices['f'][6][6] = 9  # This SCC is killed by t.
    matrices['f'][6][0] = 11
    for letter in 'ft':
        matrices[letter][7][7] = 4  # Occupied, but has no final exit.
        for i in range(3):
            matrices[letter][8 + i][8 + (i + 1) % 3] = 0
    return {letter: tuple(map(tuple, a)) for letter, a in matrices.items()}


def finite_support_check(matrices, marker):
    generators = [support(matrices[a]) for a in 'ft']
    unit = support(identity(len(generators[0])))
    monoid, queue = {unit}, deque([unit])
    while queue:
        state = queue.popleft()
        for generator in generators:
            nxt = boolean_product(state, generator)
            if nxt not in monoid:
                monoid.add(nxt)
                queue.append(nxt)
                require(
                    len(monoid) <= 10000, 'support search exceeds declared finite cap'
                )
    e = support(word_matrix(marker, matrices))
    require(boolean_product(e, e) == e, 'marker support is not idempotent')
    forward, queue = {e}, deque([e])
    reverse = {state: [] for state in monoid}
    for state in monoid:
        for generator in generators:
            for nxt in (
                boolean_product(state, generator),
                boolean_product(generator, state),
            ):
                reverse[nxt].append(state)
    while queue:
        state = queue.popleft()
        for generator in generators:
            for nxt in (
                boolean_product(state, generator),
                boolean_product(generator, state),
            ):
                if nxt not in forward:
                    forward.add(nxt)
                    queue.append(nxt)
    backward, queue = {e}, deque([e])
    while queue:
        for prior in reverse[queue.popleft()]:
            if prior not in backward:
                backward.add(prior)
                queue.append(prior)
    require(forward <= backward, 'marker is outside the minimal ideal')
    return {'support_monoid_size': len(monoid), 'minimal_ideal_size': len(forward)}


def recurrence_test():
    matrices = build_coupled_example()
    marker = 'f' * 6 + euler_word_after_f_cycle()
    w1, w2 = 'f' * 6 + marker, euler_word_after_f_cycle() + marker
    period = w1 + w2
    data = finite_support_check(matrices, marker)
    try:
        finite_support_check(matrices, 'ft' * 6)
    except ValueError as error:
        require(
            str(error) == 'marker is outside the minimal ideal',
            'unexpected marker failure',
        )
    else:
        raise ValueError('the negative marker control must fail global minimality')
    gains = []
    for word in (w1, w2, period):
        a = word_matrix(word, matrices)
        state = (0, 0, 0)
        for letter in word:
            state = next_control(state, letter)
        require(state == (0, 0, 0), 'word does not return the complete phase')
        gain = [a[i][i] for i in (0, 2, 3, 5)]
        gains.append(gain)
    require(gains[0] == [12, -24, 6, 6], 'first control-return vector')
    require(gains[1] == [-12, 24, -6, -6], 'second control-return vector')
    require(gains[2] == [0, 0, 0, 0], 'integer balancing failed')
    blocks = [period[i : i + len(marker)] for i in range(0, len(period), len(marker))]
    require(
        blocks[-1] == marker and marker not in blocks[:-1],
        'the balanced period must be a supported aligned-marker excursion',
    )
    require(
        any(x > 0 for x in gains[0]) and any(x > 0 for x in gains[1]),
        'test must require simultaneous balancing',
    )
    visits, state = Counter(), (0, 0, 0)
    unmarked = 'f' * 6 + euler_word_after_f_cycle()
    for letter in unmarked:
        visits[state, letter] += 1
        state = next_control(state, letter)
    require(len(visits) == 24 and set(visits.values()) == {1}, 'Euler edge census')
    p = word_matrix(period, matrices)
    a = word_matrix(marker, matrices)
    values = []
    # Initial support includes an unobservable positive-rate SCC (state 7).
    starts, ends = (0, 6, 7, 8), (3, 4, 5, 8, 9, 10)
    occupied = 0
    for i in starts:
        occupied |= support(a)[i]
    for word in (w1, w2):
        after = boolean_product(
            (occupied,) * len(a), support(word_matrix(word, matrices))
        )[0]
        require(after == occupied, 'the occupied final-exit phase must return')
    for _power in range(101):
        values.append(max(a[i][j] for i in starts for j in ends if a[i][j] is not None))
        a = multiply(a, p)
    require(values == [80] + [86] * 100, 'tested scalar powers')
    require(p[7][7] == 4 * len(period), 'positive unobservable component missing')
    # Internal exact bounds: each complete period has zero displacement and
    # entries h(j)-h(i), while every arbitrary sojourn loses at most two ends.
    for offset, h in ((0, (0, 3, -2)), (3, (1, -4, 2))):
        for i, j in product(range(3), repeat=2):
            x = p[offset + i][offset + j]
            if x is not None:
                require(x == h[j] - h[i], 'period has nonzero internal growth')
    data.update(
        marker=marker,
        return_words=[w1, w2],
        displacement_vectors=gains,
        period=period,
        period_length=len(period),
        scalar_first_ten=values[:10],
        scalar_max=max(values),
        powers_checked=len(values),
        phase_states=12,
        euler_edges=24,
        alternating_marker_rejected=True,
        occupied_after_marker=[i for i in range(len(a)) if occupied & (1 << i)],
    )
    return data


def minplus_tests():
    matrices = [
        tuple(tuple(raw[2 * i + j] for j in range(2)) for i in range(2))
        for raw in product((None, 1, 4), repeat=4)
    ]
    checked = incompatible = 0
    for a, b in product(matrices, repeat=2):
        af, bf = (
            [x for row in a for x in row if x is not None],
            [x for row in b for x in row if x is not None],
        )
        ab = multiply(a, b, min)
        cf = [x for row in ab for x in row if x is not None]
        if not cf:
            continue
        require(min(cf) >= min(af) + min(bf), 'sparse minimum inequality')
        require(max(cf) <= max(af) + max(bf), 'sparse maximum inequality')
        for i, j in product(range(2), repeat=2):
            costs = [
                a[i][k] + b[k][j]
                for k in range(2)
                if a[i][k] is not None and b[k][j] is not None
            ]
            require(
                ab[i][j] == (min(costs) if costs else None), 'surviving pair stitching'
            )
        incompatible += min(cf) > min(af) + min(bf)
        checked += 1
    require((checked, incompatible) == (6272, 930), 'exhaustive sparse pair coverage')
    a, b = ((1, None), (None, 9)), ((9, 9), (9, 1))
    require(
        multiply(a, b, min) == ((10, 10), (18, 10)), 'incompatible optimizers example'
    )
    # Every accepting path, with its own switching location, faces the same
    # partition; only the block containing the SCC crossing is discarded.
    w = 'ftfftftfftfftftfft'
    block_size = 3
    require(len(w) % block_size == 0, 'partition length')
    paths = [(0, 0, ())]
    for letter in w:
        new = []
        for state, weight, history in paths:
            component, local = divmod(state, 2)
            target = 2 * component + (local ^ (letter == 't'))
            internal = 2 if component == 0 else 5
            new.append(
                (
                    target,
                    weight + internal,
                    history + ((component, component, internal),),
                )
            )
            if state == 0:
                new.append((2, weight + 1, history + ((0, 1, 1),)))
        paths = new
    accepted = [(weight, hist) for state, weight, hist in paths if state >= 2]
    retained_lengths = []
    for weight, hist in accepted:
        retained, lower = 0, 0
        for begin in range(0, len(w), block_size):
            block = hist[begin : begin + block_size]
            if any(c != d for c, d, _ in block):
                continue
            require(all(c == block[0][0] for c, _, _ in block), 'mixed retained block')
            lower += 2 * len(block)
            retained += len(block)
        require(retained >= len(w) - block_size, 'more than one crossing block lost')
        require(weight >= lower, 'pathwise ending lower bound')
        retained_lengths.append(retained)
    require(
        len(accepted) == 10 and min(retained_lengths) == 15, 'partition path coverage'
    )
    return {
        'sparse_product_pairs': checked,
        'incompatible_minimum_pairs': incompatible,
        'incompatible_example_product': multiply(a, b, min),
        'fixed_partition_word': w,
        'accepting_paths_checked': len(accepted),
        'minimum_retained_length': min(retained_lengths),
        'word_length': len(w),
    }


def arithmetic_controls():
    rows = []
    for multiplier, sign in ((3, 1), (3, -1), (5, 1)):
        for word in ('10110110', '10110110110'):
            gamma = 0
            ones = 0
            for i, bit in enumerate(word):
                if bit == '1':
                    gamma = multiplier * gamma + sign * (1 << i)
                    ones += 1
            modulus = 1 << len(word)
            q = multiplier**ones
            r = (-gamma * pow(q, -1, modulus)) % modulus
            c = (q * r + gamma) // modulus
            start = r + modulus * modulus
            value = start
            for bit in word:
                require(value % 2 == int(bit), 'native parity word mismatch')
                value = value // 2 if bit == '0' else (multiplier * value + sign) // 2
            require(value == c + q * modulus, 'native integer endpoint mismatch')
            rows.append(
                {
                    'multiplier': multiplier,
                    'sign': sign,
                    'word': word,
                    'gamma': gamma,
                    'r': r,
                    'c': c,
                    'expansion_multiplier': str(Fraction(q, modulus)),
                }
            )
    cycles = ((3, -1, [5, 7, 10]), (5, 1, [1, 3, 8, 4, 2]))
    for multiplier, sign, cycle in cycles:
        for value, target in zip(cycle, cycle[1:] + cycle[:1], strict=True):
            actual = value // 2 if value % 2 == 0 else (multiplier * value + sign) // 2
            require(actual == target, 'native control cycle')
    return rows


if __name__ == '__main__':
    print(
        json.dumps(
            {
                'simultaneous_recurrence': recurrence_test(),
                'sparse_minplus': minplus_tests(),
                'native_arithmetic': arithmetic_controls(),
            },
            indent=2,
        )
    )
