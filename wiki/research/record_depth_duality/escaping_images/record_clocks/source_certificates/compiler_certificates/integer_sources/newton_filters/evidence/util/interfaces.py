"""Exact coincidence transport, integer exceptions and control cycles."""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product

from .core import cylinder, need, state_path


def native(g, n):
    states = [g]
    digits = []
    for _ in range(n):
        e = (-g) % 8
        if e > 1:
            break
        digits.append(e)
        g = (9 * g + e) // 8
        states.append(g)
    return states, digits


def joint():
    checks = 0
    sources = 0
    for bits in product((0, 1), repeat=10):
        g = cylinder(bits)
        states, e = native(g, 10)
        need(tuple(e) == bits, 'one unchanged positive source for the complete word')
        sources += 1
        for v in range(1, 10):
            for u in range(v):
                a = 0
                while a < u and e[u - a - 1] == e[v - a - 1]:
                    a += 1
                b = 0
                while v + b < 10 and e[u + b] == e[v + b]:
                    b += 1
                later = states[v] - states[u]
                earlier = states[v - a] - states[u - a]
                need(
                    8**a * later == 9**a * earlier,
                    'two-sided exact difference transport',
                )
                need(later % (9**a * 8**b) == 0, 'two-sided divisibility')
                need(earlier % 8 ** (a + b) == 0, 'same divisibility at shifted start')
                need(
                    Q(9**a * 8**b, states[v]) <= Q(8 ** (a + b), states[v - a]),
                    'no larger endpoint-normalized joint margin',
                )
                checks += 1
    return dict(sources=sources, pairs=checks)


def closed_interval():
    allowed = [x for x in range(10) if x % 8 in (0, 1)]
    need(allowed == [0, 1, 8, 9], 'only guarded integers in the closed real interval')
    arrows = {x: 9 * (x - x % 8) // 8 for x in allowed}
    need(
        arrows == {0: 0, 1: 0, 8: 9, 9: 9}, 'four exceptional eventually constant codes'
    )
    periodic = 0
    for n in range(1, 9):
        for w in product((0, 1), repeat=n):
            x = Q(
                9 * sum(e * 8**i * 9 ** (n - 1 - i) for i, e in enumerate(w)),
                9**n - 8**n,
            )
            need(0 <= x <= 9, 'periodic code is in the closed real interval')
            if x.denominator == 1:
                need(x in (0, 9), 'only two periodic integer sources')
            periodic += 1
    return dict(
        arrows=arrows,
        periodic_words=periodic,
        nonconstant_integer_codes={'10...0': 1, '01...1': 8},
    )


def controls():
    out = []
    for a, b, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x = start
        vals = []
        while x not in vals:
            vals.append(x)
            x = (a * x + b) // 2 if x % 2 else x // 2
        need(x == start and all(v > 0 for v in vals), 'complete control cycle retained')
        out.append(dict(a=a, b=b, start=start, path=vals))
    return out


def avoiding_word(word):
    need(
        all(bad not in word for bad in ('000', '111', '01010')),
        'avoids both constructed factor families',
    )
    bits = list(map(int, word))
    g = cylinder(bits)
    states = state_path(g, bits)
    return dict(N=len(word), source_hex=hex(g), endpoint_hex=hex(states[-1]))


def avoidance():
    U = '0011' * 3
    V = '001011' * 2
    need(len(U) == len(V) == 12 and U != V, 'two distinct equal-length blocks')
    # Every forbidden factor has length at most five, so these pair checks
    # also prove avoidance on every finite or infinite concatenation.
    for left, right in product((U, V), repeat=2):
        avoiding_word(left + right)
    rows = []
    for n in range(1, 6):
        for choices in product((0, 1), repeat=n):
            word = ''.join((U, V)[e] for e in choices)
            rows.append(dict(choices=list(choices), **avoiding_word(word)))
    word = ''.join((U, V)[n.bit_count() % 2] for n in range(64))
    long = avoiding_word(word)
    out = dict(
        blocks=[U, V],
        finite_sources=rows,
        one_source_thue_morse=dict(choices='Thue-Morse prefix of length 64', **long),
        checked_sources=len(rows) + 5,
        assertion='Finite realizability and symbolic avoidance only; no infinite integer source asserted.',
    )
    return out
