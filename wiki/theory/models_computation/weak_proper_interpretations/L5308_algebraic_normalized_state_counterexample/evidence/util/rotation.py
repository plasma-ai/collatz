"""Exact Q(sqrt(2)) test of bounded but infinite tropical normalized states."""

import json


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def neg(a):
    return (-a[0], -a[1])


def sign(a):
    x, y = a
    if not x:
        return (y > 0) - (y < 0)
    if not y:
        return (x > 0) - (x < 0)
    if x * y > 0:
        return (x > 0) - (x < 0)
    z = x * x - 2 * y * y
    return ((z > 0) - (z < 0)) * ((x > 0) - (x < 0))


def maximum(a, b):
    return a if sign(add(a, neg(b))) >= 0 else b


def checks():
    f = [[(0, 0), (-4, 0)], [(-4, 0), (1, 0)]]
    t = [[(0, 0), (-4, 0)], [(-4, 0), (0, -1)]]
    row, gap, seen, marker_states, letters = (
        [(0, 0), (0, 0)],
        (0, 0),
        set(),
        set(),
        [],
    )
    for step in range(5000):
        letter = 'f' if sign(add(gap, (0, -1))) < 0 else 't'
        matrix = f if letter == 'f' else t
        row = [
            maximum(add(row[0], matrix[0][j]), add(row[1], matrix[1][j]))
            for j in range(2)
        ]
        gap = add(gap, (1, 0) if letter == 'f' else (0, -1))
        if not row == [(0, 0), gap]:
            raise ValueError('Exact obligation failed: row == [(0, 0), gap]')
        if not (sign(gap) >= 0 and sign(add((1, 1), neg(gap))) > 0):
            raise ValueError(
                'Exact obligation failed: sign(gap) >= 0 and sign(add((1, 1), neg(gap))) > 0'
            )
        normalized = (neg(gap), (0, 0))
        if not normalized not in seen:
            raise ValueError('Exact obligation failed: normalized not in seen')
        seen.add(normalized)
        if letter == 'f':
            marker_states.add(normalized)
        letters.append(letter)
    return {
        'field': 'Q(sqrt(2))',
        'exact_steps': len(seen),
        'distinct_states_after_full_support_f_marker': len(marker_states),
        'prefix': ''.join(letters[:80]),
        'bound': '0 <= gap < 1+sqrt(2)',
        'conclusion': 'bounded real normalized states need not form a finite set',
        'not_claimed': 'this example is neither proper nor a weak Collatz interpretation',
    }
