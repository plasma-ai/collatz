"""Exact cycle operation checks; scope is documented by the evidence owner."""

import itertools
import math
import random
from fractions import Fraction as F
from block_calibration import convergence_floor
from transforms import all_cell_data, cycle

def word(vals):
    qs, A = ([], 0)
    for a in vals:
        qs.append(A)
        A += a
    K = len(vals)
    rho = sum((3 ** (K - 1 - i) * 2 ** q for i, q in enumerate(qs)))
    return (A, tuple(qs), rho, 2 ** A - 3 ** K)

def triple(p, q, r):
    K = p + q + r
    A = 3 * p + q + 2 * r
    rho = 3 ** (q + r) * ((8 ** p - 3 ** p) // 5) + 8 ** p * 3 ** r * (3 ** q - 2 ** q) + 8 ** p * 2 ** q * (4 ** r - 3 ** r)
    D = 2 ** A - 3 ** K
    E = 2 ** (q + 2 * r + 1) + 3 ** (q + r + 1) - 5 * 2 ** q * 3 ** r
    if not 5 * rho - D == 2 * 8 ** p * E:
        raise ValueError('Failed exact obligation: 5 * rho - D == 2 * 8 ** p * E')
    return (A, K, rho, D, E)

def triple_checks():
    rng = random.Random(20261024)
    checked = 0
    for _ in range(3000):
        p, q, r = (rng.randint(1, 25) for _ in range(3))
        A, K, rho, D, E = triple(p, q, r)
        if not word([3] * p + [1] * q + [2] * r)[2:] == (rho, D):
            raise ValueError('Failed exact obligation: word([3] * p + [1] * q + [2] * r)[2:] == (rho, D)')
        vals = [3] * p + [1] * q
        _, _, rr, DD = word(vals)
        _, _, rot_rho, rot_D = word([2] * r + vals)
        if not rot_D == D:
            raise ValueError('Failed exact obligation: rot_D == D')
        if not rot_rho - D == 4 ** r * (rr - DD):
            raise ValueError('Failed exact obligation: rot_rho - D == 4 ** r * (rr - DD)')
        if not (rho % abs(D) == 0) == ((rr - DD) % abs(D) == 0):
            raise ValueError('Failed exact obligation: (rho % abs(D) == 0) == ((rr - DD) % abs(D) == 0)')
        checked += 1
    floor = convergence_floor()
    count = 0
    integral = []
    for K in range(3, 1024):
        A = (3 ** K).bit_length()
        for p in range(1, (A - K - 1) // 2 + 1):
            q = p + 2 * K - A
            r = A - K - 2 * p
            if not (p >= 1 and q >= 1 and (r >= 1)):
                raise ValueError('Failed exact obligation: p >= 1 and q >= 1 and (r >= 1)')
            aa, kk, rho, D, E = triple(p, q, r)
            if not (aa, kk) == (A, K):
                raise ValueError('Failed exact obligation: (aa, kk) == (A, K)')
            count += 1
            if rho % D == 0:
                integral.append([p, q, r, rho // D])
    if not not integral:
        raise ValueError('Failed exact obligation: not integral')
    A, K, rho, D, E = triple(1, 3, 1)
    _, _, rest_rho, rest_D = word([3, 1, 1, 1])
    return dict(random_identity_checks=checked, finite_remainder_words=count, K_max=1023, convergence_floor=floor, integral=integral, residual_witness=dict(vals=[3, 1, 1, 1, 2], n=str(F(rho, D)), Delta=D, R8_stripped=2 * E, R4_stripped=rest_rho - rest_D, stripped_word_Delta=rest_D, stripped_word_point=str(F(rest_rho, rest_D))))


def residual_and_affine_controls():
    rng = random.Random(59)
    for _ in range(2000):
        a, b, L = [rng.randint(1, 5) for _ in range(3)]
        c, d = 2**a, 2**b
        vals = [rng.randint(1, 5) for _ in range(rng.randint(1, 8))]
        _, _, rho, D = word([b]*L + vals)
        _, _, rr, DD = word(vals)
        E = (c-d) * 3**len(vals) * ((d**L-3**L)//(d-3))
        if (c-3)*rho-D != d**L*((c-3)*rr-DD)+E:
            raise ValueError('Inhomogeneous block-stripping identity failed')
    rows = []
    for start, multiplier, offset in [(-1,3,1),(-5,3,1),(-17,3,1),(1,3,-1),(5,3,-1),(17,3,-1),(13,5,1),(17,5,1)]:
        states, seen = [], set()
        n = start
        while n not in seen:
            seen.add(n)
            states.append(n)
            n = (multiplier*n+offset)//2 if n%2 else n//2
        if n != start:
            raise ValueError('Control did not close at the specified point')
        qs = tuple(i for i,n in enumerate(states) if n%2)
        D, rho, ys = cycle(len(states), qs, multiplier, offset)
        if ys != [F(n) for n in states if n%2]:
            raise ValueError('Control word did not recover the same actual orbit')
        rows.append(dict(start=start,multiplier=multiplier,offset=offset,A=len(states),K=len(qs),Delta=D,odd=list(map(str,ys))))
    return dict(inhomogeneous_identity_checks=2000,affine_cycles=rows)

def induced_rotation(A, K, length):
    out = []
    for r in range(length):
        s, t = (r, 0)
        while True:
            s = (s + A) % K
            t += 1
            if s < length:
                break
        ell = (r + A * t) // K
        out.append(dict(start=r, end=s, odd_steps=t, shortcut_steps=ell))
    if not sum((x['odd_steps'] for x in out)) == K:
        raise ValueError("Failed exact obligation: sum((x['odd_steps'] for x in out)) == K")
    if not sum((x['shortcut_steps'] for x in out)) == A:
        raise ValueError("Failed exact obligation: sum((x['shortcut_steps'] for x in out)) == A")
    return out

def near_checks():
    A, K, h, u = (27, 17, 12, 19)
    D, B = (2 ** A - 3 ** K, 3 ** h - 2 ** u)
    if not A * h - K * u == 1:
        raise ValueError('Failed exact obligation: A * h - K * u == 1')
    if not math.gcd(D, B) == 1:
        raise ValueError('Failed exact obligation: math.gcd(D, B) == 1')
    first_return = induced_rotation(A, K, K - h)
    if not len({(x['odd_steps'], x['shortcut_steps']) for x in first_return}) == 3:
        raise ValueError("Failed exact obligation: len({(x['odd_steps'], x['shortcut_steps']) for x in first_return}) == 3")
    qs = tuple(range(K))
    row = all_cell_data(A, qs)
    if not all((F(x) > 0 for x in row['transformed_odd'])):
        raise ValueError("Failed exact obligation: all((F(x) > 0 for x in row['transformed_odd']))")
    if not any((b < 0 for b in row['coefficients_by_i'])):
        raise ValueError("Failed exact obligation: any((b < 0 for b in row['coefficients_by_i']))")
    d = F(row['n']).denominator
    lattice = all_cell_data(A, qs, offset=d)
    if not all((F(x).denominator == 1 for x in lattice['transformed_odd'])):
        raise ValueError("Failed exact obligation: all((F(x).denominator == 1 for x in lattice['transformed_odd']))")
    q0 = F(lattice['Q']).numerator
    if not q0 % B:
        raise ValueError('Failed exact obligation: q0 % B')
    if not math.gcd(q0, B) == 1:
        raise ValueError('Failed exact obligation: math.gcd(q0, B) == 1')
    positive_integer_offset_cycle = {'offset': d, 'n': lattice['n'], 'transformed_Q': lattice['Q'], 'Q_mod_parent': q0 % B, 'source_coefficients': row['coefficients_by_i'], 'source_scale': row['scale']}
    C = [A * i // K for i in range(K + 1)]
    arbitrary_b = [2 ** (C[i + 1] - C[i]) - 3 for i in range(K)]
    if not sum((arbitrary_b[i] * 3 ** (K - 1 - i) * 2 ** C[i] for i in range(K))) == D:
        raise ValueError('Failed exact obligation: sum((arbitrary_b[i] * 3 ** (K - 1 - i) * 2 ** C[i] for i in range(K))) == D')
    return dict(A=A, K=K, parent_conductor=B, Delta=D, parent_gcd=math.gcd(D, B), first_return=first_return, rational_start=row['n'], lattice=positive_integer_offset_cycle, arbitrary_signed_source=arbitrary_b)

def repair_controls():
    row = all_cell_data(5, (0, 1, 2), offset=5)
    xs = list(map(F, row['transformed_odd']))
    level = [xs[0], xs[2], xs[1]]
    derivatives = [level]
    for _ in range(2):
        level = [2 * level[0] - level[-1]] + [2 * (level[i] - level[i - 1]) for i in range(1, 3)]
        derivatives.append(level)
    if not derivatives == [[14, 22, 26], [2, 16, 8], [-4, 28, -16]]:
        raise ValueError('Failed exact obligation: derivatives == [[14, 22, 26], [2, 16, 8], [-4, 28, -16]]')
    D, rho, yy = cycle(7, (0, 1, 4), multiplier=5)
    if not yy == [F(17), F(43), F(27)]:
        raise ValueError('Failed exact obligation: yy == [F(17), F(43), F(27)]')
    residual = ((8 - 5) * 43 - 1) // 8 ** 2
    if not (residual == 2 and 0 < residual < 43):
        raise ValueError('Failed exact obligation: residual == 2 and 0 < residual < 43')
    if not (16 * 7 - 10 * 11 == 2 and 3 ** 7 > 2 ** 11):
        raise ValueError('Failed exact obligation: 16 * 7 - 10 * 11 == 2 and 3 ** 7 > 2 ** 11')
    row = all_cell_data(9, (0, 1, 2, 3, 4))
    den = F(row['n']).denominator
    lattice = all_cell_data(9, (0, 1, 2, 3, 4), offset=den)
    g, h = (row['g'], row['h'])
    if not 2 ** row['u'] > 3 ** h:
        raise ValueError("Failed exact obligation: 2 ** row['u'] > 3 ** h")
    H = abs(F(lattice['Q']))
    W = den * row['W']
    if not H.denominator == 1:
        raise ValueError('Failed exact obligation: H.denominator == 1')
    if not 3 * g * H < W * (g + 2 * h):
        raise ValueError('Failed exact obligation: 3 * g * H < W * (g + 2 * h)')
    bases = []
    for A, K in [(5, 3), (8, 5)]:
        count, ms = 0, set()
        for rest in itertools.combinations(range(1, A), K-1):
            qs = (0,) + rest
            D, rho, ys = cycle(A, qs)
            if rho % D == 0:
                raise ValueError('Unexpected integral base word')
            count += 1
            ms.add(sum(((qs[i+1] if i+1<K else A)-qs[i] >= 2) for i in range(K)))
        bases.append(dict(A=A, K=K, count=count, m_values=sorted(ms)))
    D, rho, ys = cycle(8, (0, 1, 3, 4, 6))
    if F(rho, D) != F(319, 13):
        raise ValueError('Wrong m=3 base witness')
    return dict(positive_integer_3x5_start=19, repeated_level_derivatives=[[int(x) for x in v] for v in derivatives], five_x_plus_one_odd_cycle=list(map(str, yy)), five_x_plus_one_strict_residual=residual, noncoprime_near_cell=dict(A=16, K=10, g=2, h=7, u=11), far_lattice=dict(offset=den, H=str(H), W=W, g=g, h=h), base_censuses=bases, m3_base_witness=dict(A=8, qs=[0,1,3,4,6], point=str(F(rho,D))))

def all_cell_positivity():
    rng = random.Random(716)
    totals = dict(words=0, noncoprime_words=0, near_words=0, near_noncoprime_words=0, positive_coordinates=0)
    examples = []
    for A in range(3, 61):
        for K in range(A // 2 + 1, A):
            if 2 ** A <= 3 ** K:
                continue
            g = math.gcd(A, K)
            hs = [h for h in range(1, K) if (A * h - g) % K == 0]
            for h in hs:
                u = (A * h - g) // K
                near = 3 ** h > 2 ** u
                for _ in range(3):
                    qs = (0,) + tuple(sorted(rng.sample(range(1, A), K - 1)))
                    row = all_cell_data(A, qs, h_override=h)
                    D, rho, yy = cycle(A, qs)
                    xx = list(map(F, row['transformed_odd']))
                    for i in range(K):
                        j = (i - h) % K
                        ell = qs[i] - qs[j] + (A if i < h else 0)
                        ci = 2 ** ell * yy[i] - 3 ** h * yy[j]
                        if not (ci.denominator == 1 and ci > 0):
                            raise ValueError('Failed exact obligation: ci.denominator == 1 and ci > 0')
                        d_i = qs[i] - A * i // K
                        rhs = 2 * row['scale'] * F(2) ** (d_i - ell) * ((3 ** h - 2 ** u) * yy[j] + ci)
                        if not rhs == xx[i]:
                            raise ValueError('Failed exact obligation: rhs == xx[i]')
                    totals['words'] += 1
                    totals['noncoprime_words'] += g > 1
                    if near:
                        if not all((x > 0 for x in xx)):
                            raise ValueError('Failed exact obligation: all((x > 0 for x in xx))')
                        totals['near_words'] += 1
                        totals['near_noncoprime_words'] += g > 1
                        totals['positive_coordinates'] += len(xx)
                        if g > 1 and len(examples) < 3:
                            examples.append([A, K, g, h, u])
    return dict(totals=totals, near_noncoprime_examples=examples)
