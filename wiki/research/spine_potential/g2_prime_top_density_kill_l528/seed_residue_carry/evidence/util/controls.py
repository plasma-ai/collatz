"""Exact recurrence controls and retained finite counterexamples."""

from fractions import Fraction as F
from math import gcd, lcm, log2

import sympy as sp

from .checks import require
from .words import affine, depth_choices, evaluate, orbit_tape, prefix, stage, valuation


def check_tape(tape, a=3, b=1, seed=None, states=None):
    rows = prefix(tape, a, b)
    for L, bit in enumerate(tape):
        A, B, r, C = rows[L]
        An, Bn, rn, Cn = rows[L + 1]
        epsilon = (rn - r) // (1 << L)
        require(epsilon in (0, 1) and epsilon == (C + bit) % 2,
                'next source bit')
        require(2 * Cn == a**bit * (C + epsilon * A) + b * bit,
                'endpoint-carry recurrence')
        require(rn == (-Bn * pow(An, -1, 1 << (L + 1))) % (1 << (L + 1)),
                'direct source residue')
        if seed is not None and L + 1 >= abs(seed).bit_length():
            expected = seed if seed >= 0 else (1 << (L + 1)) + seed
            require(rn == expected, 'fixed ordinary source residue')
            expected_carry = states[L + 1] if seed >= 0 else states[L + 1] + An
            require(Cn == expected_carry, 'actual endpoint with correct sign')
            if a == 3 and b == 1 and seed >= 1:
                s, sn = F(B, A), F(Bn, An)
                if r == seed:
                    require(F(seed + sn, 1 + sn) <= F(seed + s, 1 + s),
                            'normalized positive plateau is nonincreasing')
    for k, ell in ((0, 8), (5, 13), (20, 21)):
        A, _, r, C = rows[k]
        Aw, Bw, qw = affine(tape[k:k + ell], a, b)
        rho = (-Bw * pow(Aw, -1, qw)) % qw
        beta = (pow(A, -1, qw) * (rho - C)) % qw
        require(rows[k + ell][2] == r + (1 << k) * beta, 'block carry law')
    return {'length': len(tape), 'residue_bits': rows[-1][2].bit_length()}


def carry_cases():
    results = {}
    for family in ('L4901_k1', 'L4901_k2', 'L4902'):
        tape = [v for j in range(24) for v in stage(j, family)]
        results[family] = check_tape(tape)
    cases = [(3, 1, n) for n in (1, 3, 27, 21845, 2**30)]
    cases += [(3, -1, 5), (3, -1, 17), (5, 1, 7), (5, 1, 13)]
    cases += [(3, 1, -1), (3, 1, -5), (3, 1, -17)]
    for a, b, seed in cases:
        tape, states = orbit_tape(seed, 400, a, b)
        if a == 3 and b == 1 and seed >= 1:
            require(1 in states, 'complete positive control reaches its cycle')
        results[f'{a},{b},{seed}'] = check_tape(tape, a, b, seed, states)
    tape, states = orbit_tape(27, 400)
    depths = [0] * (len(tape) + 1)
    for k in range(len(tape) - 1, -1, -1):
        depths[k] = depths[k + 1] + 1 if tape[k] else 0
    require(1 in states[:100], 'known periodic tail for complete pd check')
    for k in (27, 37):
        require(depths[k] <= 2 and all(3 * depths[s] - 2 * (s - k) <= 3 * depths[k]
                                     for s in range(k, len(tape))),
                'complete-history shallow pd anchor')
    require(states[37] > states[27], 'growing post-stabilization return')
    results['growing_return'] = {'times': [27, 37], 'states': [states[27], states[37]]}
    for m in (1, 2, 4, 8):
        A, B, q = affine([1, 0] * m)
        require(F(A, q) == F(3, 4)**m and F(B, A) == F(4, 3)**m - 1,
                'source-one unnormalized height counterexample')
    return results


def continuation_cases():
    support = {0, 1, 2, 3, 4, 7, 8, 9, 10, 11}
    bits = [int(j % 30 in support) for j in range(63)]
    r, p = 63, 37
    matrix = sp.Matrix([[bits[k - j] for j in range(p + 1)] for k in range(p + 1, r)])
    y = [0] * 25
    for shift in (0, 10, 20):
        for j in range(5):
            y[shift + j] = (-1)**j
    require(matrix.rank() == 25, 'period-30 dual uniqueness rank')
    require(matrix.T * sp.Matrix(y) == sp.ones(38, 1), 'exact signed dual witness')
    require(any(v < 0 for v in y), 'no nonnegative dual')

    bits = [0, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1]
    r, p = 11, 6
    qs, ps = [1, -1, 0, 0, -1], [0, 0, 0, 1, -1]
    matrix = sp.Matrix([[bits[k - j] for j in range(p + 1)] for k in range(p + 1, r)])
    require(matrix.rank() == 4, 'length-11 kernel dimension')
    multiples = []
    for shift in range(3):
        row = [0] * shift + qs + [0] * (2 - shift)
        require(matrix * sp.Matrix(row) == sp.zeros(4, 1), 'shifted witness in kernel')
        multiples.append(row)
    require(sp.Matrix(multiples).rank() == 3, 'witness spans full length-11 kernel')
    continuation = []
    for k in range(12):
        pk = ps[k] if k < len(ps) else 0
        continuation.append(pk - sum(qs[j] * continuation[k - j]
                                     for j in range(1, min(k, 4) + 1)))
    require(continuation[:11] == bits and continuation[11] == 2,
            'first nonbinary continuation coefficient')
    require(evaluate(ps, F(3, 4)) / evaluate(qs, F(3, 4)) == F(-27, 17),
            'negative rational continuation')
    return {'dual_rank': 25, 'negative_continuation': '-27/17', 'next_coefficient': 2}


def diagonal_cases():
    results, N, needed = [], 32, 128
    for name in ('L4901_k1', 'L4901_k2', 'L4902', 'depth23_random', 'actual_27', 'quinary7'):
        a, b = (5, 1) if name == 'quinary7' else (3, 1)
        if name.startswith('L49'):
            tape, j = [], 0
            while len(tape) < needed:
                tape.extend(stage(j, name))
                j += 1
        elif name.startswith('depth23'):
            tape = [v for bit in depth_choices(needed, 'random') for v in [1] * (2 + bit) + [0]]
        else:
            tape, _ = orbit_tape(7 if a == 5 else 27, needed, a, b)
        odd, cs = 0, []
        for bit in tape:
            odd += bit
            cs.append(F(bit, a**odd))
        denominator = lcm(*(c.denominator for c in cs[:2 * N]))
        ints = [int(c * denominator) for c in cs[:2 * N]]
        matrix = sp.polys.matrices.DomainMatrix.from_Matrix(
            sp.Matrix([[ints[k - j] for j in range(N + 1)] for k in range(N, 2 * N)]))
        basis = matrix.nullspace().to_Matrix().tolist()
        require(len(basis) == 1, 'one-dimensional diagonal kernel')
        row = list(map(int, basis[0]))
        content_q = gcd(*row)
        qs = [v // content_q for v in row]
        require(gcd(*qs) == 1, 'primitive unique diagonal generator')
        require(all(sum(qs[j] * cs[k - j] for j in range(N + 1)) == 0
                    for k in range(N, 2 * N)), 'diagonal coefficient cancellation')
        ps = [sum((qs[j] * cs[k - j] for j in range(k + 1)), F(0)) for k in range(N)]
        qa, pa = evaluate(qs, 2), evaluate(ps, 2)
        denominator = lcm(qa.denominator, pa.denominator)
        A, B = int(qa * denominator), int(b * pa * denominator)
        content = gcd(A, B)
        require(content != 0, 'diagonal evaluated pair nonzero')
        A, B = A // content, B // content
        precision = 2 * N - valuation(content)
        residue = prefix(tape, a, b)[-1][2]
        require((A * residue + B) % (1 << precision) == 0, 'diagonal divisibility')
        height = abs(A) + abs(B)
        require(height > 1 << precision, 'specified diagonal surplus is negative')
        results.append({'name': name, 'precision': precision, 'height_bits': height.bit_length(),
                        'surplus': precision - log2(height)})
    return results
