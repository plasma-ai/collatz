"""Exact first tests and constructive checks of the structural arguments."""

from collections import deque
from fractions import Fraction
from itertools import product
import json
import random

from .relations import (
    accepts,
    affine_dfa,
    bounded_offset_key,
    center_key,
    centers_dfa,
    diagonal_middle_dfa,
    require,
    shortcut,
    v2,
)


def run_dfa(delta, word, start=0):
    for b in word:
        start = delta[start][int(b)]
    return start


def word_between(delta, start, target):
    todo = deque([(start, '')])
    seen = {start}
    while todo:
        q, w = todo.popleft()
        if q == target:
            return w
        for b in (0, 1):
            r = delta[q][b]
            if r not in seen:
                seen.add(r)
                todo.append((r, w + str(b)))
    raise ValueError('not mutually reachable')


def bottom(delta):
    def reachable(start):
        seen, work = {start}, [start]
        for q in work:
            for r in delta[q]:
                if r not in seen:
                    seen.add(r)
                    work.append(r)
        return seen

    reach = [reachable(q) for q in range(len(delta))]
    for q in sorted(reach[0]):
        component = {r for r in reach[q] if q in reach[r]}
        if all(r in component for s in component for r in delta[s]):
            return component, word_between(delta, 0, q)
    raise ValueError('finite complete DFA has no reachable bottom component')


def periodic(word, a=3, b=1):
    A, C = 1, 0
    for i, bit in enumerate(word):
        if bit:
            A, C = a * A, a * C + b * (1 << i)
    return Fraction(C, (1 << len(word)) - A), Fraction(A, 1 << len(word))


def expanding_from_prefix(prefix, a=3, b=1):
    n = sum(int(bit) << i for i, bit in enumerate(prefix))
    word = []
    for _ in prefix:
        word.append(n % 2)
        n = shortcut(n, a, b)
    while a ** sum(word) <= 2 ** len(word):
        word.append(1)
    rho, factor = periodic(word, a, b)
    modulus = 1 << len(prefix)
    require(
        rho.numerator * pow(rho.denominator, -1, modulus) % modulus
        == sum((int(bit) << i for i, bit in enumerate(prefix))),
        'rho.numerator * pow(rho.denominator, -1, modulus) % modulus == sum((int(bit) << i for i, bit in enumerate(prefix)))',
    )
    return word, rho, factor


def digits(n):
    return bin(n)[2:][::-1]


def window(s, i, c):
    return ''.join(
        '<' if p < 0 else s[p] if p < len(s) else '_' for p in range(i - c, i + c + 1)
    )


def window_data(x, y, c, delta):
    sx, sy = digits(x), digits(y)
    width = max(len(sx), len(sy))
    unequal = [
        p
        for p, (a, b) in enumerate(zip(sx.ljust(width, '_'), sy.ljust(width, '_')))
        if a != b
    ]
    i, j = unequal[0], unequal[-1]
    return (
        run_dfa(delta, sx[: max(0, i - c)]),
        window(sx, i, c),
        window(sy, i, c),
        window(sx, j, c),
        window(sy, j, c),
    )


def window_chain(delta, c, a=3, b=1, steps=6):
    component, prefix = bottom(delta)
    word, rho, factor = expanding_from_prefix(prefix, a, b)
    J = 1
    while factor**J < 2 ** (c + 2) or J * len(word) <= c + 1:
        J += 1
    m = J * len(word)
    M = m + len(prefix) + 2 * c + 8
    modulus = 1 << M
    residue = (rho.numerator * pow(rho.denominator, -1, modulus)) % modulus
    x = residue + modulus
    if v2(rho.denominator * x - rho.numerator) != M:
        x += modulus
    require(
        v2(rho.denominator * x - rho.numerator) == M,
        'v2(rho.denominator * x - rho.numerator) == M',
    )
    y = x
    for j in range(m):
        require(
            y > 1 and y % 2 == word[j % len(word)],
            'y > 1 and y % 2 == word[j % len(word)]',
        )
        y = shortcut(y, a, b)
    require(
        Fraction(y) - rho == factor**J * (Fraction(x) - rho),
        'Fraction(y) - rho == factor ** J * (Fraction(x) - rho)',
    )
    # For the minus control rho can be positive; a larger J or x gives this
    # gap. The tested x is already exponentially larger than |rho|.
    require(y >= 2 ** (c + 1) * x, 'y >= 2 ** (c + 1) * x')
    i = M - m
    require(v2(x ^ y) == i, 'v2(x ^ y) == i')
    sx, sy = digits(x), digits(y)
    A, B = sx[i - c : i + c + 1], sy[i - c : i + c + 1]
    H = sy[-c - 1 :]
    q = run_dfa(delta, sx[: i - c])
    require(
        q in component and A[:c] == B[:c] and (A[c] != B[c]),
        'q in component and A[:c] == B[:c] and (A[c] != B[c])',
    )
    original = window_data(x, y, c, delta)
    z, index = x, i
    for _ in range(steps):
        s = list(digits(z))
        require(
            ''.join(s[index - c : index + c + 1]) == A,
            "''.join(s[index - c:index + c + 1]) == A",
        )
        require(
            run_dfa(delta, s[: index - c]) == q, 'run_dfa(delta, s[:index - c]) == q'
        )
        s[index - c : index + c + 1] = B
        state = run_dfa(delta, s)
        require(state in component, 'state in component')
        steering = word_between(delta, state, q)
        next_index = len(s) + len(steering) + c
        s = ''.join(s) + steering + A + '0' * (c + 1) + H
        next_z = int(s[::-1], 2)
        require(
            window_data(z, next_z, c, delta) == original,
            'window_data(z, next_z, c, delta) == original',
        )
        require(next_z > z, 'next_z > z')
        z, index = next_z, next_index
    return M, len(prefix), J


def run_structural():
    summary = {}
    rng = random.Random(7600)
    stats = []
    for size in range(1, 7):
        for _ in range(10):
            delta = [tuple(rng.randrange(size) for _ in range(2)) for _ in range(size)]
            for c in range(4):
                stats.append(window_chain(delta, c))
    # A nontrivial prefix DFA: tracking whether an initial zero has occurred.
    # The finite-word chain is checked for both cousin maps as well.
    for a, b in ((3, -1), (5, 1)):
        for c in range(3):
            stats.append(window_chain([(1, 0), (1, 1)], c, a, b))
    summary['W_chain_instances'] = len(stats)
    summary['W_max_agreement_depth'] = max(row[0] for row in stats)

    # Exact collision family disproving R_d in W_c^D, for every d >= 1.
    # The proof uses arbitrary c,D; the loop exercises several values.
    collisions = []
    for c in range(8):
        b = c + 3
        N = 2 * b + c + 10
        y = (1 << N) + (1 << b) - 1
        small, large = 2 * ((1 << (b - 1)) - 1), 2 * ((1 << (b + 1)) - 1)
        delta = [(1, 2), (2, 0), (0, 1)]
        require(
            window_data(small, y, c, delta) == window_data(large, y, c, delta),
            'window_data(small, y, c, delta) == window_data(large, y, c, delta)',
        )
        for d in range(1, 5):
            require(
                bounded_offset_key(small, d) == b - 1,
                'bounded_offset_key(small, d) == b - 1',
            )
            require(
                bounded_offset_key(large, d) == b + 1,
                'bounded_offset_key(large, d) == b + 1',
            )
            require(bounded_offset_key(y, d) == b, 'bounded_offset_key(y, d) == b')
            require(
                not (bounded_offset_key(small, d), small)
                > (bounded_offset_key(y, d), y),
                'not (bounded_offset_key(small, d), small) > (bounded_offset_key(y, d), y)',
            )
            require(
                (bounded_offset_key(large, d), large) > (bounded_offset_key(y, d), y),
                '(bounded_offset_key(large, d), large) > (bounded_offset_key(y, d), y)',
            )
        collisions.append((c, small, large, y))
    summary['W_Rd_inclusion_counterexamples'] = collisions

    # The two-point test requested in M1, including all edges in the stated
    # finite window; the DFA BFS in relations.py checks without this bound.
    dfa = centers_dfa()
    failures = [n for n in range(2, 2**16 + 1) if not accepts(dfa, n, shortcut(n))]
    summary['M1_finite_window'] = {
        'max_source': 2**16,
        'failures': len(failures),
        'first': failures[:12],
    }
    forced = []
    for M in range(6, 31):
        x = (1 << M) - 5
        y = x
        for _ in range(3):
            y = shortcut(y)
        require(y == 9 * (1 << M - 3) - 5 > x, 'y == 9 * (1 << M - 3) - 5 > x')
        require(
            center_key(x) == center_key(y) == 2, 'center_key(x) == center_key(y) == 2'
        )
        require(not accepts(dfa, x, y), 'not accepts(dfa, x, y)')
        forced.append((M, x, y))
    summary['M1_Theorem_A_first_pair'] = forced[0]

    # Affine middle constraints are NOT freely steerable. The exact finite
    # chains last k blocks, and their budget is exhausted at that point.
    tight = affine_dfa(9, -8, 10)
    for k in range(2, 31):
        chain = [9**j * 8 ** (k - j) - 10 for j in range(k + 1)]
        require(
            all((accepts(tight, x, y) for x, y in zip(chain, chain[1:]))),
            'all((accepts(tight, x, y) for x, y in zip(chain, chain[1:])))',
        )
        require(v2(chain[-1] + 10) == 0, 'v2(chain[-1] + 10) == 0')
    summary['M2_first_affine_chain'] = (54, 62, 71)
    minus = affine_dfa(9, -8, -10)
    require(accepts(minus, 10, 10), 'accepts(minus, 10, 10)')
    summary['M2_minus_control_reflexive'] = (10, 10)

    # Taking closure cannot fix a directed cycle, already inside [1,2^14].
    dfa = diagonal_middle_dfa()
    cycle = (6, 4, 3)
    require(max(cycle) <= 2**14, 'max(cycle) <= 2 ** 14')
    require(
        all((accepts(dfa, x, y) for x, y in zip(cycle, cycle[1:] + cycle[:1]))),
        'all((accepts(dfa, x, y) for x, y in zip(cycle, cycle[1:] + cycle[:1])))',
    )
    reach = [[accepts(dfa, x, y) for y in cycle] for x in cycle]
    for k in range(3):
        for i in range(3):
            for j in range(3):
                reach[i][j] |= reach[i][k] and reach[k][j]
    require(
        all((reach[i][i] for i in range(3))), 'all((reach[i][i] for i in range(3)))'
    )
    summary['M3_closure_cycle'] = cycle

    # Uniform density interface: an expanding periodic point with each
    # prescribed binary prefix, for target and controls.
    count = 0
    for a, b in ((3, 1), (3, -1), (5, 1)):
        for length in range(8):
            for prefix in product('01', repeat=length):
                expanding_from_prefix(''.join(prefix), a, b)
                count += 1
    summary['A_density_cases'] = count
    print(json.dumps(summary, indent=2))
    return summary
