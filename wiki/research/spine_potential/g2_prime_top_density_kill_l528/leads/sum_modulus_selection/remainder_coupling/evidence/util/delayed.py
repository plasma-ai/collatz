"""Exact character-delay certificate and paired-coordinate lift.

The whole-family reduction is proved in phase_delay.md. The literal doubled
source is checked against its retained base, then all qualifications and both
original-coordinate bounds are recomputed. No saved verdict is read.
"""

from __future__ import annotations

import gc
import json
import sys
from math import gcd
from pathlib import Path

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from flint import fmpz_poly

from tools import Checker
from util.exact import (
    character_frame,
    chart,
    congruences,
    convolution,
    dense_section,
    gram,
    need,
    orthogonal_data,
    reconstruct,
    reduce_original,
    score,
)

HERE = Path(__file__).resolve().parents[1]


def emit(**record):
    print(json.dumps(record), flush=True)


def small_delay_controls(checker):
    """Test the parity permutation, signed limbs, and actual chart endpoints."""
    for r in (3, 5, 7, 9):
        moments = [0] * (2 * r - 1)
        for d in range(1 - r, r):
            if d % 2 == 0:
                moments[r - 1 + d] = 6 if d == 0 else 5 * ((d * d + d) % 7 - 3)
        rhs = [
            [(i * i + offset * i + 3) % 11 - 5 for i in range(r)] for offset in (1, 4)
        ]
        denominator, numerators = dense_section(moments, rhs)
        for parity in (0, 1):
            indices = list(range(parity, r, 2))
            size = len(indices)
            small_moments = [moments[r - 1 + 2 * d] for d in range(1 - size, size)]
            small_rhs = [[column[i] for i in indices] for column in rhs]
            dsub, nsub = dense_section(small_moments, small_rhs)
            need(
                all(
                    nsub[i][j] * denominator == numerators[k][j] * dsub
                    for i, k in enumerate(indices)
                    for j in range(2)
                ),
                'parity blocks equal the complete dense solve',
            )
    checker.check('four exact parity-split controls', True)
    left = [2**8201 - 17, -(2**6203) + 9, 0, -(2**4097)]
    right = [1, -3, 0, 2, 1]
    expected = fmpz_poly(left) * fmpz_poly(right)
    product = convolution(left, right)
    checker.check(
        'large signed multi-limb multiplication',
        product == [int(expected[i]) for i in range(len(product))],
    )
    # These literal toy words have the required old jumps. No low-score or
    # large-height conclusion is assigned to them.
    for base in ([1, 1, -1, -1, 1, -1, 1, 1, -1, 1],):
        s, p = 3, 5
        signs = [base[j // 2 + 1] for j in range(3 * (2 * s - 1) + 1)]
        info = chart(signs, 2 * s - 1, p, 4 * s - 4, 2)
        denominator, numerators = dense_section(info['moments'], info['rhs'])
        rows, _ = reconstruct(info, denominator, numerators, 2, signs)
        cnew = []
        total = 0
        for value in info['g'][:-1]:
            total += value
            cnew.append(total)
        need(all(cnew[j] == 0 for j in range(1, len(cnew), 2)), 'toy even connection')
        for q in rows:
            a = [
                q[2 * j] + (q[2 * j + 1] if 2 * j + 1 < len(q) else 0)
                for j in range(2 * s)
            ]
            compressed = convolution(a, base, 3 * s + 1)
            need(
                all(compressed[j] == 0 for j in range(2 * s, 3 * s)),
                'toy projected endpoint equations',
            )
            lifted = [0] * len(q)
            lifted[::2] = a
            product = convolution(lifted, signs, 3 * info['r'] + 1)
            need(
                all(
                    product[j] == 0 for j in range(2 * info['r'] + 1, 3 * info['r'] + 1)
                ),
                'toy integral lift equations',
            )
            need(
                sum(lifted) == sum(q)
                and sum(x * x for x in a) <= 2 * sum(x * x for x in q),
                'toy original character and norm',
            )
    checker.check('complete small chart projection and lift', True)


def small_block_controls(checker):
    """Check all claimed half-blocks, including the shifted actual jump."""
    base = [1, 1, -1, -1, 1, -1, 1, -1, 1, -1]
    s, p, count = 3, 5, 0
    for k in (2, 4, 6, 8):
        half = k // 2
        r, n = k * (s - 1) + half, k * (2 * s - 2) + k - 2
        signs = [base[j // k + 1] for j in range(3 * r + 1)]
        e = k * (s - 1) + 1
        for h in range(s):
            for j in range(half + 1):
                m = k * h + j
                if m >= e:
                    continue
                info = chart(signs, r, p, n, m)
                need(
                    info['order'] == k * (s - 1)
                    and info['post'] == k * (s - 1) + k - 1
                    and len(info['free']) == half,
                    'block actual jump and all nonpivot variables',
                )
                denominator, numerators = dense_section(info['moments'], info['rhs'])
                rows, parameters = reconstruct(info, denominator, numerators, m, signs)
                cnew, total = [], 0
                for value in info['g'][:-1]:
                    total += value
                    cnew.append(total)
                need(
                    all(cnew[t] == 0 for t in range(len(cnew)) if t % k),
                    'block canonical connection support',
                )
                gbase = convolution(cnew[::k], [1, -1])
                for q, z in zip(rows, parameters):
                    a, u = [0] * (2 * s), [0] * (h + 1)
                    for t, value in enumerate(q):
                        a[t // k + int(t % k > half)] += value
                    for t in range(m + 1):
                        u[t // k + int(t % k > half)] += z[t]
                    quotient, remainder = divmod(
                        fmpz_poly(u) - fmpz_poly(a), fmpz_poly(gbase)
                    )
                    need(
                        remainder.is_zero() and quotient.degree() <= s - 1,
                        'complete chart projects into the integral compressed family',
                    )
                    product = convolution(a, base, 3 * s + 1)
                    need(
                        all(product[t] == 0 for t in range(2 * s, 3 * s)),
                        'block projected endpoint equations',
                    )
                    lifted = [0] * (2 * r + 1)
                    lifted[::k] = a
                    product = convolution(lifted, signs, 3 * r + 1)
                    need(
                        all(product[t] == 0 for t in range(2 * r + 1, 3 * r + 1)),
                        'block integral lift in all original rows',
                    )
                    need(
                        sum(a) == sum(q)
                        and max(map(abs, a)) <= k * max(map(abs, q))
                        and sum(v * v for v in a) <= k * sum(v * v for v in q),
                        'block character and original norm bounds',
                    )
                count += 1
    checker.check('all 32 complete small half-block charts', count == 32)


def main():
    sys.set_int_max_str_digits(1_000_000)
    checker = Checker()
    source = json.loads((HERE / 'assets/doubled_source.json').read_text())
    base = json.loads((HERE / 'assets/source.json').read_text())['a']
    signs = source['a']
    s, r, p, n = 3072, 6143, 5, 12284
    checker.check(
        'literal doubled source and exact domain',
        source['s'] == s
        and source['r'] == r
        and source['prime'] == p
        and source['jump_index'] == n
        and len(signs) == 3 * r + 1
        and all(value in (-1, 1) for value in signs)
        and signs == [base[j // 2 + 1] for j in range(3 * r + 1)],
    )
    need(243**250 > 2**1981, 'strict logarithm lower bound')
    qualification = score(signs, r)
    checker.check(
        'complete doubled-window signed score',
        qualification
        == dict(maximum=28532, maximal_runs=63617999, witness=[14, 14, 20, 1])
        and qualification['maximum'] < 25 * r,
    )
    emit(stage='delayed qualification', **qualification)
    info = chart(signs, r, p, n, 2)
    checker.check(
        'same-prime actual jump, surplus and complete chart',
        (info['order'], info['post'], info['surplus']) == (6142, 6143, 9214)
        and len(info['g']) == r + 1
        and info['g'][-1] == -1
        and info['offset'] == 1
        and info['free'] == [0],
    )
    cnew, total = [], 0
    for value in info['g'][:-1]:
        total += value
        cnew.append(total)
    need(all(cnew[j] == 0 for j in range(1, len(cnew), 2)), 'even canonical connection')
    cbase = cnew[::2]
    gbase = convolution(cbase, [1, -1])
    need(
        len(gbase) == s + 1 and sum(gbase) == 0 and gbase[0] == 1,
        'compressed primitive G',
    )
    moments = info['moments']
    need(
        all(moments[r - 1 + d] == 0 for d in range(1 - r, r) if d % 2),
        'entire checkerboard pivot',
    )
    need(
        all(
            info['rhs'][0][i] == info['rhs'][1][i] and info['rhs'][-1][i] == 0
            for i in range(0, r, 2)
        ),
        'whole linear-remainder projection',
    )

    emit(stage='delayed square block', size=s, columns=2)
    even_moments = [moments[r - 1 + 2 * d] for d in range(1 - s, s)]
    even_rhs = [[info['rhs'][j][i] for i in range(0, r, 2)] for j in (0, 2)]
    denominator, numerators = dense_section(even_moments, even_rhs)
    need(denominator % p != 0, 'compressed p-unit denominator')
    for j in range(2):
        candidate = [-v for v in convolution(gbase, [row[j] for row in numerators])]
        candidate[j] += denominator
        product = convolution(candidate, base, 3 * s + 1)
        need(
            all(product[k] == 0 for k in range(2 * s, 3 * s)),
            'original compressed rational section',
        )
    common = gcd(denominator, *(row[0] for row in numerators))
    scale = denominator // common
    wconstant = [row[0] // common for row in numerators]
    astar = [-v for v in convolution(gbase, wconstant)]
    astar[0] += scale
    need(
        gcd(scale, *wconstant) == gcd(*astar) == 1,
        'primitive whole constant projection',
    )
    need(sum(astar) == scale and scale % p != 0, 'projection character is nonzero')
    norm = int(gram([astar])[0, 0])
    checker.check(
        'entire linear-remainder escape family exceeds rate five',
        norm > 2 * (2 * r + 1) * 2 ** (10 * r),
    )
    emit(
        stage='complete projection lower bound',
        height_bits=max(map(abs, astar)).bit_length(),
        norm_bits=norm.bit_length(),
        sum_mod_p=scale % p,
    )

    emit(stage='delayed zero-character block', size=s - 1, columns=1)
    small = s - 1
    odd_moments = [moments[r - 1 + 2 * d] for d in range(1 - small, small)]
    odd_rhs = [[info['rhs'][-1][i] for i in range(1, r, 2)]]
    d_zero, n_zero = dense_section(odd_moments, odd_rhs)
    gc.collect()
    vzero = [d_zero] + [row[0] for row in n_zero]
    need(gcd(*vzero) == 1, 'primitive full zero-projection line')
    polynomial = convolution(cbase, vzero)
    zero = [0] * (2 * r + 1)
    for j, value in enumerate(polynomial):
        zero[2 * j], zero[2 * j + 1] = -value, value
    seed = [0] * (2 * r + 1)
    seed[::2] = astar
    for q in (seed, zero):
        product = convolution(q, signs, 3 * r + 1)
        need(
            all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
            'two complete old generators in the original kernel',
        )
    need(sum(zero) == 0 and sum(seed) == scale, 'full old character image')
    old_rows, old_z = reduce_original(
        [seed, zero], [[scale, wconstant[0]], [0, d_zero]]
    )
    trap, _ = character_frame(old_rows, old_z, p)
    _, diagonal = orthogonal_data(trap)
    trace = sum(diagonal)
    checker.check(
        'whole coset violates the one-step paid contraction',
        8 * norm**3 * trace.denominator**2 > r**24 * trace.numerator**2,
    )

    lattice = congruences(numerators, denominator)
    parameters = [[int(lattice[i, j]) for i in range(2)] for j in range(2)]
    plane = []
    for z in parameters:
        values = [sum(row[j] * z[j] for j in range(2)) for row in numerators]
        need(
            all(value % denominator == 0 for value in values),
            'whole compressed plane is integral',
        )
        w = [value // denominator for value in values]
        a = [-v for v in convolution(gbase, w)]
        for j in range(2):
            a[j] += z[j]
        need(sum(a) == sum(z), 'compressed exact character')
        plane.append(a)
    plane, parameters = reduce_original(plane, parameters)
    need(
        len(plane) == 2 and int(gram(plane).det()) > 0,
        'independent complete compressed plane',
    )
    for a, z in zip(plane, parameters):
        product = convolution(a, base, 3 * s + 1)
        need(
            all(product[j] == 0 for j in range(2 * s, 3 * s)),
            'compressed plane original equations',
        )
        q = [0] * (2 * r + 1)
        q[::2] = a
        product = convolution(q, signs, 3 * r + 1)
        checker.check(
            'paired-coordinate original integral escape within rate three',
            all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1))
            and sum(q) == sum(z)
            and sum(q) % p != 0
            and max(map(abs, q)) ** 2 <= 2 ** (6 * r),
        )
    heights = [max(map(abs, a)).bit_length() for a in plane]
    characters = [sum(a) % p for a in plane]
    emit(
        stage='paired-coordinate repair',
        heights=heights,
        characters=characters,
        old_trace_binary_floor=trace.numerator.bit_length()
        - trace.denominator.bit_length(),
    )
    # These exact scalars are a readable certificate, never a cached input.
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'delayed_certificate.json').write_text(
        json.dumps(
            dict(
                qualification=qualification,
                r=r,
                p=p,
                n=n,
                projection_norm=str(norm),
                projection_sum=str(scale),
                old_trace=[str(trace.numerator), str(trace.denominator)],
                parameters=[[str(v) for v in row] for row in parameters],
                heights=heights,
                characters=characters,
            ),
            indent=2,
        )
        + '\n'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
