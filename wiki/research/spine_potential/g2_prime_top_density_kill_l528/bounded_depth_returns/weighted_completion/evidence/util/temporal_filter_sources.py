"""Literal fixed-source tests for the degree-eight guard-free contraction."""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1]
from util.binary_carry_controls import literal
from util.temporal_filter_graph import graph_for, recurrent_data, value

P, Q, D = 243, 128, 115
H = [-1, 0, -1, 0, 1, 1, 1, 1, -1]
DEG = len(H) - 1


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def branch_paths():
    component = next(x for x in recurrent_data(H) if x['branching'])
    states = set(component['states'])
    graph = graph_for(H)
    branches = [
        x for x in sorted(states) if sum(y in states for y, _, _ in graph[x]) > 1
    ]
    paths = {}
    for start in branches:
        paths[start] = []
        for edge in graph[start]:
            if edge[0] not in states:
                continue
            transitions = [(start, *edge)]
            end = edge[0]
            while end not in branches:
                options = [(end, *e) for e in graph[end] if e[0] in states]
                need(len(options) == 1, 'deterministic path between branch states')
                transitions.append(options[0])
                end = options[0][1]
                need(len(transitions) <= len(states), 'finite first branch return')
            paths[start].append(
                {
                    'end': end,
                    'input': ''.join(str(t[2]) for t in transitions),
                    'output': ''.join(str(t[3]) for t in transitions),
                    'states': [t[0] for t in transitions] + [end],
                }
            )
    return component, paths


def make_input(paths, choices):
    state = 42
    word = f'{state:08b}'
    output = ''
    for choice in choices:
        row = paths[state][choice]
        word += row['input']
        output += row['output']
        state = row['end']
    need(
        ''.join(
            str(sum(h * int(b) for h, b in zip(H, word[i : i + 9])))
            for i in range(len(word) - DEG)
        )
        == output,
        'sliding output',
    )
    return word, output


def lift(word):
    modulus = Q ** len(word)
    r = (
        D
        * sum(int(bit) * Q**i * pow(P, -i - 1, modulus) for i, bit in enumerate(word))
        % modulus
    )
    y = r + modulus * ((107 - r) * pow(modulus, -1, D) % D)
    need(y >= 107, 'positive original lift')
    return y


def future(y, word):
    ys = [y]
    for bit in word:
        a, s = divmod(ys[-1], Q)
        need(s == int(bit), 'fixed source input legality')
        ys.append(P * a + s)
    return ys


def source_test(paths, choices):
    word, output = make_input(paths, choices)
    y = lift(word)
    ys = future(y, word)
    yp = sum(h * ys[i] for i, h in enumerate(H))
    need(107 <= yp < y and yp % D == 107, 'automatic integer original descent')
    yps = future(yp, output)
    need(
        all(
            z == sum(h * ys[j + i] for i, h in enumerate(H)) for j, z in enumerate(yps)
        ),
        'same fixed output at every index',
    )
    source_native = literal(y, word)
    output_native = literal(yp, output)
    z0 = source_native['x_source'] + 1
    zp = output_native['x_source'] + 1
    E = [0]
    for i, bit in enumerate(word[:DEG]):
        E.append(P * E[-1] + (172 - 36 * int(bit)) * Q**i)
    aa = sum(h * P**i * Q ** (DEG - i) for i, h in enumerate(H))
    bb = sum(h * E[i] * Q ** (DEG - i) for i, h in enumerate(H))
    content = gcd(aa, bb)
    need(aa * z0 + bb == Q**DEG * zp > 0, 'complete nonzero native pullback')
    need(F(aa, Q**DEG) == value(H), 'geometric source coefficient')
    # A later output residue is charged as ordinary prefix reconstruction.
    charges = []
    for macros in (1, 4, 8, min(len(output), 24)):
        bits = 7 * macros
        residue = zp % (2**bits)
        raw_b = bb - Q**DEG * residue
        g = gcd(aa, raw_b)
        evaln = (aa * z0 + raw_b) // g
        primitive = [aa // g, raw_b // g]
        charges.append(
            {
                'output_macros': macros,
                'output_residue': residue,
                'primitive': primitive,
                'full_gcd': g,
                'evaluation': evaln,
                'guaranteed_precision': 7 * DEG + bits - (g & -g).bit_length() + 1,
            }
        )
        need(evaln != 0, 'same-index nonzero finite residue evaluation')
        need(
            evaln % (2 ** charges[-1]['guaranteed_precision']) == 0,
            'same-index primitive precision',
        )
        need(
            2 ** charges[-1]['guaranteed_precision']
            <= z0 * (abs(primitive[0]) + abs(primitive[1])),
            'full fixed-source charge',
        )
    return {
        'choices': choices,
        'input': word,
        'output': output,
        'source': y,
        'companion': yp,
        'source_bits': y.bit_length(),
        'companion_bits': yp.bit_length(),
        'alpha': str(value(H)),
        'raw_z_pair': [aa, bb],
        'full_z_content': content,
        'primitive_z_pair': [aa // content, bb // content],
        'z_source': z0,
        'z_companion': zp,
        'nonzero_z_evaluation': (aa * z0 + bb) // content,
        'source_native': source_native,
        'output_native': output_native,
        'charged_residue_pairs': charges,
    }


def output_words(length):
    component = next(x for x in recurrent_data(H) if x['branching'])
    allowed = set(component['states'])
    graph = graph_for(H)
    current = {(v, ()) for v in allowed}
    for _ in range(length):
        current = {
            (y, w + (out,))
            for x, w in current
            for y, _, out in graph[x]
            if y in allowed
        }
    return {w for _, w in current}


def run():
    component, paths = branch_paths()
    alpha = value(H)
    need(0 < alpha < F(1, 2) and sum(H) == 1, 'source contraction and conductor')
    rows = []
    for n in (4, 12, 32):
        choices = [(i.bit_count() & 1) for i in range(n)]
        rows.append(source_test(paths, choices))
    output_counts = [[n, len(output_words(n))] for n in range(1, 17)]
    # Test whether this very same contraction can act a second time uniformly.
    bad = next(
        w
        for w in sorted(output_words(len(H)))
        if sum(h * b for h, b in zip(H, w)) not in (0, 1)
    )
    out = {
        'filter': H,
        'alpha': str(alpha),
        'component': component,
        'branch_paths': paths,
        'fixed_source_tests': rows,
        'output_word_counts': output_counts,
        'same_filter_iteration_failure': {
            'word': ''.join(map(str, bad)),
            'filtered_digit': sum(h * b for h, b in zip(H, bad)),
        },
    }
    return out
