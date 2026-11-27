"""Guarded matrix-row cones indexed by the exact binary suffix action mod 3.

No row is claimed to exist unless synthesized and separately checked. The
label retains both 2^length and the suffix value, not only a residue of the
current endpoint. Six labels suffice for the ternary carries.
"""

import time

import z3

from .rewrites import rules, need


def child(d, bound, offset=1, partial=0, rays=1, focused=0, calibration=0):
    maximum = max(
        (d + 1) ** 3 * bound**4, (d + 1) * bound**2, rays * max(2, bound) * bound
    )
    width = maximum.bit_length()
    need(maximum < 2**width, 'exact no-overflow bound')
    solver = z3.SolverFor('QF_BV')
    solver.set(timeout=45000 if focused else 15000, random_seed=0)

    def variable(name):
        return z3.BitVec(name, width)

    zero, one = z3.BitVecVal(0, width), z3.BitVecVal(1, width)
    matrices = {
        s: [[variable(f'M_{s}_{i}_{j}') for j in range(d + 1)] for i in range(d)]
        + [[zero] * d + [one]]
        for s in 'ft012'
    }
    labels = [(a, b) for a in (1, 2) for b in range(3)]
    rows = {
        (g, h): [variable(f'r_{g[0]}_{g[1]}_{h}_{i}') for i in range(d + 1)]
        for g in labels
        for h in range(rays)
    }
    scale = {
        (g, h, s, t): variable(f'k_{g[0]}_{g[1]}_{h}_{s}_{t}')
        for g in labels
        for h in range(rays)
        for s in 'ft'
        for t in range(rays)
    }
    seed = [variable(f'a_{i}') for i in range(d)] + [one]
    variables = (
        [x for M in matrices.values() for row in M[:d] for x in row]
        + [x for row in rows.values() for x in row]
        + seed[:d]
    )
    solver.add(*(z3.ULE(x, bound) for x in variables))
    solver.add(
        *(
            z3.And(z3.UGE(x, 1 if rays == 1 else 0), z3.ULE(x, max(2, bound)))
            for x in scale.values()
        )
    )
    solver.add(z3.Or([x != 0 for x in rows[(1, 0), 0][:d]]))
    if focused:
        # Permuting the ordinary coordinates preserves the whole template.
        # The distinguished terminal row may therefore be sorted.
        for i in range(d - 1):
            solver.add(z3.UGE(rows[(1, 0), 0][i], rows[(1, 0), 0][i + 1]))
        # At other labels the two cone generators may be exchanged freely.
        if rays == 2:
            for g in labels:
                if g == (1, 0):
                    continue
                first, second = rows[g, 0], rows[g, 1]
                solver.add(
                    z3.Or(
                        [
                            z3.And(
                                *[first[j] == second[j] for j in range(i)],
                                z3.UGT(first[i], second[i]),
                            )
                            for i in range(d + 1)
                        ]
                        + [z3.And(*[first[j] == second[j] for j in range(d + 1)])]
                    )
                )

    def add(xs):
        return sum(xs, zero)

    def mul(A, B):
        return [
            [add(A[i][k] * B[k][j] for k in range(d + 1)) for j in range(d + 1)]
            for i in range(d + 1)
        ]

    def rowmul(r, A):
        return [add(r[i] * A[i][j] for i in range(d + 1)) for j in range(d + 1)]

    def scan(word):
        A = [[one if i == j else zero for j in range(d + 1)] for i in range(d + 1)]
        for s in word:
            A = mul(matrices[s], A)
        return A

    for g in labels:
        a, b = g
        for e, s in enumerate('ft'):
            next_label = (2 * a % 3, (a * e + b) % 3)
            for h in range(rays):
                image = rowmul(rows[g, h], matrices[s])
                solver.add(
                    *(
                        image[i]
                        == add(
                            scale[g, h, s, t] * rows[next_label, t][i]
                            for t in range(rays)
                        )
                        for i in range(d + 1)
                    )
                )
    strict = {s: z3.Bool('strict_' + s) for s in 'ft'}
    solver.add(z3.Or(list(strict.values())))
    known_record = None
    if calibration:
        from .cones import known, verify

        known_record = known('odd' if calibration == 1 else 'even')
        verify(known_record)
        for x in variables + list(scale.values()):
            solver.add(x == known_record['model'][str(x)])
        solver.add(*(strict[s] == known_record['strict'][s] for s in 'ft'))
    _, all_rules = rules(3, offset)
    if partial:
        all_rules[9] = ('D', 'ttf', 'tt')
    required = (3 + offset) // 2
    for kind, lhs, rhs in all_rules:
        if kind == 'D' and calibration and ((lhs == 't') != (calibration == 1)):
            continue
        A, B = scan(lhs), scan(rhs)
        allowed = (
            [(1, 0)]
            if kind == 'D'
            else [g for g in labels if (g[0] * int(lhs[-1]) + g[1]) % 3 == required]
        )
        for g in allowed:
            for h in (0,) if kind == 'D' else range(rays):
                left, right = rowmul(rows[g, h], A), rowmul(rows[g, h], B)
                if kind == 'B':
                    solver.add(
                        z3.UGE(
                            add(left[i] * seed[i] for i in range(d + 1)),
                            add(right[i] * seed[i] for i in range(d + 1)),
                        )
                    )
                else:
                    solver.add(*(z3.UGE(left[i], right[i]) for i in range(d + 1)))
                    if kind == 'D':
                        flag = strict['t' if lhs == 't' else 'f']
                        solver.add(z3.Implies(flag, z3.UGT(left[-1], right[-1])))
    started = time.monotonic()
    status = solver.check()
    result = {
        'dimension': d,
        'coefficient_bound': bound,
        'offset': offset,
        'partial_O_Q': bool(partial),
        'rays': rays,
        'bit_width': width,
        'focused': bool(focused),
        'calibration': calibration,
        'status': str(status),
        'seconds': time.monotonic() - started,
    }
    if status == z3.unknown:
        result['reason'] = solver.reason_unknown()
    if status == z3.sat:
        model = solver.model()
        result['model'] = {
            str(x): model.eval(x, model_completion=True).as_long()
            for x in variables + list(scale.values())
        }
        result['strict'] = {
            s: z3.is_true(model.eval(f, model_completion=True))
            for s, f in strict.items()
        }
        result['standing'] = 'candidate_pending_exact_check'
        from .cones import verify

        if calibration:
            result['only_dynamic'] = 'odd' if calibration == 1 else 'even'
        verify(result)
        result['standing'] = 'natural_arithmetic_checked_candidate'
    return result
