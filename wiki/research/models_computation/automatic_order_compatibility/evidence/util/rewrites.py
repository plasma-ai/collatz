"""Exact canonical mixed-base rewriting and finite diagnostics."""

from collections import Counter
from itertools import product
import json


def need(test, message):
    if not test:
        raise ValueError(message)


def binary(n):
    need(n > 0, 'positive canonical input')
    return ''.join('t' if c == '1' else 'f' for c in bin(n)[3:])


def value(word, base=3):
    n = 1
    for c in word:
        n = 2 * n + (c == 't') if c in 'ft' else base * n + int(c)
    return n


def rules(base=3, offset=1):
    digits = ''.join(str(d) for d in range(base))
    result = []
    for e, bit in enumerate('ft'):
        for d in range(base):
            result.append(
                ('A', bit + str(d), str((base * e + d) // 2) + 'ft'[(base * e + d) % 2])
            )
    for d in range(base):
        result.append(('B', str(d), binary(base + d)))
    result.extend((('D', 'f', ''), ('D', 't', str((base + offset) // 2))))
    return digits, result


def auxiliary_rank(word):
    ternary = 0
    binary_seen = 0
    inversions = 0
    for c in word:
        if c in 'ft':
            binary_seen += 1
        else:
            ternary += 1
            inversions += binary_seen
    return ternary, inversions


def no_boundary_rank(word):
    n = 0
    for c in word:
        n = 2 * n + (c in 'ft')
    return n


def normalize(word, base=3):
    _, all_rules = rules(base)
    moves = []
    while any(c not in 'ft' for c in word):
        old = word
        if word[0] not in 'ft':
            word = binary(base + int(word[0])) + word[1:]
            kind = 'B'
        else:
            position = next(
                i
                for i in range(len(word) - 1)
                if word[i] in 'ft' and word[i + 1] not in 'ft'
            )
            lhs = word[position : position + 2]
            rhs = next(r for k, l, r in all_rules if k == 'A' and l == lhs)
            word = word[:position] + rhs + word[position + 2 :]
            kind = 'A'
        need(value(word, base) == value(old, base), 'normalization value')
        need(auxiliary_rank(old) > auxiliary_rank(word), 'auxiliary rank')
        moves.append((kind, old, word))
    return word, moves


def one_step(word, base=3, offset=1):
    word, moves = normalize(word, base)
    need(word, 'halted at one')
    old = word
    word = word[:-1] + ('' if word[-1] == 'f' else str((base + offset) // 2))
    n = value(old, base)
    need(
        value(word, base) == (n // 2 if n % 2 == 0 else (base * n + offset) // 2),
        'dynamic literal edge',
    )
    need(no_boundary_rank(old) > no_boundary_rank(word), 'no-boundary rank')
    return word, moves + [('D', old, word)]


def counts(word, k):
    word = '^' * (k - 1) + '<' + word + '>' + '$' * (k - 1)
    return Counter(word[i : i + k] for i in range(len(word) - k + 1))


def context_constraints(k, base=3, offset=1):
    digits, all_rules = rules(base, offset)
    alphabet = 'ft' + digits
    contexts = [
        ''.join(p) for length in range(k) for p in product(alphabet, repeat=length)
    ]
    result = []
    for rule_id, (kind, lhs, rhs) in enumerate(all_rules):
        lefts = [''] if kind == 'B' else contexts
        rights = [''] if kind == 'D' else contexts
        for left in lefts:
            for right in rights:
                difference = counts(left + lhs + right, k)
                difference.subtract(counts(left + rhs + right, k))
                difference = {s: c for s, c in difference.items() if c}
                result.append(
                    (rule_id, difference, (left + lhs + right, left + rhs + right))
                )
    return all_rules, result


def diagnostics():
    local = trajectories = 0
    for base, offset in ((3, 1), (3, -1), (5, 1)):
        digits, all_rules = rules(base, offset)
        alphabet = 'ft' + digits
        for length in range(5):
            for symbols in product(alphabet, repeat=length):
                word = ''.join(symbols)
                canonical, moves = normalize(word, base)
                need(
                    canonical == binary(value(word, base)), 'unique binary normal form'
                )
                local += len(moves)
                if word:
                    one_step(word, base, offset)
        # Every local rule in several actual contexts; identities are proved separately.
        for kind, lhs, rhs in all_rules:
            for left in ('', 'f', 't', '01') if kind != 'B' else ('',):
                for right in ('', 'f', 't', '10') if kind != 'D' else ('',):
                    old, new = left + lhs + right, left + rhs + right
                    if kind != 'D':
                        need(
                            value(old, base) == value(new, base),
                            'native auxiliary identity',
                        )
                        need(
                            auxiliary_rank(old) > auxiliary_rank(new),
                            'auxiliary strict rank',
                        )
                    if kind != 'B':
                        need(
                            no_boundary_rank(old) > no_boundary_rank(new),
                            'no-boundary strict rank',
                        )
        for n in range(2, 1001):
            one_step(binary(n), base, offset)
            trajectories += 1
    controls = []
    for base, offset, cycle in (
        (3, -1, (5, 7, 10)),
        (3, -1, (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)),
        (5, 1, (13, 33, 83, 208, 104, 52, 26)),
        (5, 1, (17, 43, 108, 54, 27, 68, 34)),
    ):
        word = binary(cycle[0])
        total = 0
        for n in cycle:
            need(value(word, base) == n, 'same integer on native control')
            word, moves = one_step(word, base, offset)
            total += len(moves)
        word, moves = normalize(word, base)
        need(word == binary(cycle[0]), 'literal rewrite cycle')
        controls.append(
            {
                'base': base,
                'offset': offset,
                'start': cycle[0],
                'rewrites': total + len(moves),
            }
        )
    # Two explicit replenishments; neither component can be put first lexicographically.
    need(auxiliary_rank('t') < auxiliary_rank('2'), 'dynamic raises auxiliary rank')
    need(
        no_boundary_rank('2') < no_boundary_rank('ft'),
        'left conversion raises second rank',
    )
    from . import calibration

    calibration_steps = 0
    for path in calibration.paths.values():
        word = binary(path[0])
        for expected in path[1:]:
            word, _ = one_step(word)
            need(value(word) == expected, 'literal L5266/L5267 integer path')
            calibration_steps += 1
    for start, expected in ((9, [14]), (5, [8, 4])):
        old = binary(start)
        word = old
        for n in expected:
            word, _ = one_step(word)
            need(value(word) == n, 'equal-budget witness')
        word, _ = normalize(word)
        need(
            auxiliary_rank(old) == auxiliary_rank(word)
            and no_boundary_rank(old) == no_boundary_rank(word),
            'separate subsystem ranks cannot supply a common rank',
        )
    reachable = 0
    phase_cases = 0
    for base, offset in ((3, 1), (3, -1), (5, 1)):
        required = (base + offset) // 2
        _, all_rules = rules(base, offset)
        lookup = {lhs: rhs for kind, lhs, rhs in all_rules if kind == 'A'}
        for prefix in range(1, 33):
            for digit in range(base):
                for j in range(6):
                    for suffix in range(1 << j):
                        tail = (
                            ''
                            if not j
                            else ''.join(
                                't' if b == '1' else 'f' for b in f'{suffix:0{j}b}'
                            )
                        )
                        word = binary(prefix) + str(digit) + tail
                        n = value(word, base)
                        phase_cases += 1
                        if n % base != required:
                            continue
                        u = (n - required) // base
                        need(
                            u >= 1 and u // (1 << j) == prefix, 'exact ancestor prefix'
                        )
                        moving = binary(u) + str(required)
                        for _ in range(j):
                            position = next(
                                i for i, c in enumerate(moving) if c not in 'ft'
                            )
                            need(position > 0, 'enough binary prefix for literal carry')
                            moving = (
                                moving[: position - 1]
                                + lookup[moving[position - 1 : position + 1]]
                                + moving[position + 1 :]
                            )
                        need(
                            moving == word,
                            'every guarded one-foreign-digit word is reachable',
                        )
                        need(
                            (base * (2 * u + 1) + offset) // 2 == n, 'native odd source'
                        )
                        reachable += 1
    print(
        json.dumps(
            {
                'normalization_rewrites': local,
                'edge_tests': trajectories,
                'control_cycles': controls,
                'calibration_paths': len(calibration.paths),
                'calibration_steps': calibration_steps,
                'one_foreign_digit_cases': phase_cases,
                'guarded_reachable_cases': reachable,
            },
            sort_keys=True,
        ),
        flush=True,
    )
