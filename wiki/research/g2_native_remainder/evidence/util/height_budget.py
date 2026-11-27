"""Exhaustive first test of a proposed original-height zero-clock budget.

One least positive native source is tested for each binary prefix. All larger
ordinary lifts have the same tested output bits and a larger allowed budget.
This is a finite test of an unproved inequality, never a supplier proof.
"""

import math
from fractions import Fraction as Q

from .native import MAC, step, word_data
from .obligations import require


def test_bank(max_depth):
    by_depth = [dict(depth=i, tested=0, failed=0) for i in range(max_depth + 1)]
    worst = None
    first_failure = None
    stack = [(0, 0, (), 1, 1)]
    while stack:
        z, end, bits, modulus, mult_mod = stack.pop()
        depth = len(bits)
        if depth >= 2:
            by_depth[depth]['tested'] += 1
            R = (13 * z - (172 - 36 * bits[0])) // 128
            require(2 <= R < z, '2 <= R < z')
            precision = 7 * (depth - 1)
            input_word = ''.join((MAC[b] for b in bits))[:precision]
            U = [j for j, e in enumerate(input_word) if e == '0']
            V, state = ([], R)
            for t in range(precision):
                if state % 2:
                    V.append(t)
                state = step(state)
            common = min(len(U), len(V))
            if common:
                worst_k = max(range(common), key=lambda k: abs(7 * V[k] - 6 * U[k]))
                debt_numerator = abs(7 * V[worst_k] - 6 * U[worst_k])
                ratio = Q(2 ** (2 * debt_numerator), z**7)
                record = dict(
                    depth=depth,
                    bits=''.join(map(str, bits)),
                    z=z,
                    R=R,
                    event=worst_k,
                    source_zero=U[worst_k],
                    output_zero=V[worst_k],
                    debt_numerator=debt_numerator,
                    debt=str(Q(debt_numerator, 7)),
                    proposed_budget=math.log2(z) / 2,
                    debt_to_log2_height=float(Q(debt_numerator, 7)) / math.log2(z),
                    exact_ratio=str(ratio),
                )
                if worst is None or ratio > worst[0]:
                    worst = (ratio, record)
                if ratio > 1:
                    by_depth[depth]['failed'] += 1
                    if first_failure is None:
                        first_failure = record
        if depth == max_depth:
            continue
        inv = pow(mult_mod, -1, 128)
        for b, rword, deposit in ((1, 40, 136), (0, 92, 172)):
            h = (rword - end) * inv % 128
            new_z = z + modulus * h
            new_end = (243 * (end + 3 ** (5 * depth) * h) + deposit) // 128
            require(
                128 * new_end == 243 * (end + 3 ** (5 * depth) * h) + deposit,
                '128 * new_end == 243 * (end + 3 ** (5 * depth) * h) + deposit',
            )
            if depth < 3:
                got, w, _, _ = word_data(new_z, 7 * (depth + 1))
                require(
                    got == new_end and w == ''.join((MAC[c] for c in bits + (b,))),
                    "got == new_end and w == ''.join((MAC[c] for c in bits + (b,)))",
                )
            stack.append(
                (new_z, new_end, bits + (b,), modulus * 128, mult_mod * 243 % 128)
            )
    return dict(
        max_depth=max_depth,
        by_depth=by_depth[2:],
        worst=worst[1],
        first_failure=first_failure,
        scope='all prefix cylinders through max_depth; no infinite-source assertion',
    )
