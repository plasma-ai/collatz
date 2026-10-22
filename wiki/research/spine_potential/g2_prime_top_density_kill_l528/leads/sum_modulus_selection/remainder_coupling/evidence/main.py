"""Check original-coordinate remainder coupling on three exact sign windows.

The default reconstructs all four r=570/r=3072, p=5/p=23 controls.
It preserves the complete constant-plane certificates, the r570 fixed
section and the r3072 mixed linear-remainder repair. New tests measure the
entire affine fiber with prescribed shifted remainder, and complete
monomial-remainder planes. Every norm and character comparison is exact.
The full run also checks the r6143 delayed character family and its paired
repair. No source-uniform rate follows. --quick omits r3072 and r6143.

Inputs: assets/source.json and assets/doubled_source.json, containing the
full literal sources, plus small literal convention controls. Arithmetic:
integers and rationals in one-thread python-flint, with tools.Checker and
evidence_parser and util/exact.py. Run from the repository root with
uv run --no-sync python -O <this file>. Outputs are disposable witnesses;
the full literal input and these deterministic algorithms suffice to rerun.
The full run uses sequential dense solves and is expected to take minutes.
"""

from __future__ import annotations

import gc
import itertools
import json
import math
import subprocess
import sys
import time
from pathlib import Path

from flint import fmpz_mat, fmpz_poly, nmod_mat

from tools import Checker, evidence_parser
from util.delayed import small_block_controls, small_delay_controls
from util.exact import (
    chart,
    congruences,
    convolution,
    dense_section,
    extension_certificate,
    fixed_remainder_fiber,
    fixed_sum_fiber,
    gram,
    nearest_character_coset,
    need,
    reconstruct,
    reduce_original,
    score,
    toeplitz_section,
)

HERE = Path(__file__).resolve().parent
sys.set_int_max_str_digits(1_000_000)


def report(value):
    print(json.dumps(value), flush=True)


def small_controls(checker):
    for r in range(1, 13):
        moments = [5 * ((j * j + 3 * j) % 7 - 3) for j in range(2 * r - 1)]
        moments[r - 1] = 6
        rhs = [
            [(j * j + offset * j + 3) % 11 - 5 for j in range(r)] for offset in (1, 4)
        ]
        d1, a1 = toeplitz_section(moments, rhs)
        d2, a2 = dense_section(moments, rhs)
        need(
            all(a1[i][j] * d2 == a2[i][j] * d1 for i in range(r) for j in range(2)),
            'all twelve bordered/dense controls',
        )
    checker.check('twelve exact Toeplitz controls', True)
    for left, right in [
        ([-(2**700) + 17, 0, 2**1031 - 1], [1, -2, 2]),
        ([0, 0], [1, -1]),
        ([3, -5, 7], [-2, 1, 1, -3]),
    ]:
        product = fmpz_poly(left) * fmpz_poly(right)
        output = convolution(left, right)
        checker.check(
            'signed-limb convention',
            output == [int(product[i]) for i in range(len(output))],
        )
    for rows, d in [
        ([[2, 4], [3, 5]], 6),
        ([[0, 0], [4, 8]], 12),
        ([[2, 3, 4], [0, 6, 9]], 15),
    ]:
        lattice = congruences(rows, d)
        for z in itertools.product(range(-3, 4), repeat=len(rows[0])):
            belongs = all(sum(x * y for x, y in zip(row, z)) % d == 0 for row in rows)
            coords = lattice.solve(fmpz_mat([[v] for v in z]))
            need(
                belongs == all(coords[i, 0].q == 1 for i in range(len(z))),
                'entire finite parameter cube',
            )
        checker.check('complete small congruence cube', True)
    small_rows = [[2, -1, 0, 1], [1, 1, -1, 0], [0, 2, 1, -1]]
    identity = [[int(i == j) for j in range(3)] for i in range(3)]
    affine = fixed_sum_fiber(small_rows, identity)
    norms = []
    for coefficients in itertools.product(range(-5, 6), repeat=3):
        q = [
            sum(coefficients[i] * small_rows[i][j] for i in range(3)) for j in range(4)
        ]
        if sum(q) == affine['step']:
            norms.append(sum(v * v for v in q))
    checker.check(
        'rank-two affine nearest point agrees with the entire small cube',
        affine['norm'] == min(norms),
    )
    coset = nearest_character_coset(small_rows, identity, small_rows[0], identity[0], 5)
    checker.check(
        'exact character rounding control',
        sum(coset['vector']) % 5 == 2 and 4 * coset['norm'] <= coset['trace'],
    )


def slice_plane(rows, parameters, zero_coordinate):
    projection = fmpz_mat([[row[zero_coordinate]] for row in parameters])
    h, u = projection.hnf(transform=True)
    need(
        u * projection == h and abs(int(u.det())) == 1, 'complete zero-coordinate slice'
    )
    need(h[0, 0] != 0 and all(h[i, 0] == 0 for i in range(1, len(rows))), 'one pivot')
    q = (u * fmpz_mat(rows)).tolist()[1:]
    z = (u * fmpz_mat(parameters)).tolist()[1:]
    return reduce_original(
        [[int(v) for v in row] for row in q], [[int(v) for v in row] for row in z]
    )


def record_family(rows, parameters, r, p):
    heights = [max(map(abs, q)) for q in rows]
    return dict(
        height_bits=[h.bit_length() for h in heights],
        sums=[sum(q) % p for q in rows],
        paid=[h * h <= 2 ** (9 * r) for h in heights],
        rows=[[str(v) for v in q] for q in rows],
        parameters=[[str(v) for v in z] for z in parameters],
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    small_controls(checker)
    small_delay_controls(checker)
    small_block_controls(checker)
    if not args.quick:
        # Isolate the two large block solves before the ordinary controls,
        # so their native allocation pools cannot accumulate across runs.
        completed = subprocess.run(
            [sys.executable, '-O', str(HERE / 'util/delayed.py')], check=False
        )
        checker.check('complete delayed-family subprocess', completed.returncode == 0)
        if completed.returncode:
            return checker.finish()
    source = json.loads((HERE / 'assets/source.json').read_text())
    signs = source['a']
    domain = [(c['r'], c['prime'], c['jump_index']) for c in source['cases']]
    checker.check(
        'literal signs and four-case coverage',
        len(signs) == 9217
        and all(v in (-1, 1) for v in signs)
        and domain
        == [(570, 5, 1139), (570, 23, 1138), (3072, 5, 6142), (3072, 23, 6142)],
    )
    checker.check('strict rational score majorant', 243**250 > 2**1981)
    cases = domain[:2] if args.quick else domain
    for r in sorted({case[0] for case in cases}):
        qualification = score(signs, r)
        checker.check(
            f'r={r}: complete signed score',
            qualification['maximum'] == 14035 < 25 * r
            and qualification['maximal_runs'] == {570: 731867, 3072: 21238215}[r],
        )
        report(dict(r=r, score=qualification))
    values = [signs[j + 2] - signs[j + 1] for j in range(1139)]
    coefficients = [
        [values[k - j] % 3 for j in range(1, 570)] for k in range(569, 1139)
    ]
    augmented = [
        row + [-values[k] % 3] for row, k in zip(coefficients, range(569, 1139))
    ]
    checker.check(
        'retained exact-prefix nonliftability',
        nmod_mat(coefficients, 3).rank() == 569
        and nmod_mat(augmented, 3).rank() == 570,
    )
    del coefficients, augmented
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    for r, p, n in cases:
        start = time.monotonic()
        m = 1 if p == 5 else 0
        info = chart(signs, r, p, n, m)
        need(
            len(info['g']) - 1 >= r.bit_length() - 1, 'low-score remainder-depth bound'
        )
        expected = (
            (569, 571, 855)
            if (r, p) == (570, 5)
            else ((569, 570, 855) if r == 570 else (3071, 3072, 4608))
        )
        checker.check(
            f'r={r}, p={p}: actual jump and surplus',
            tuple(info[k] for k in ('order', 'post', 'surplus')) == expected,
        )
        report(dict(stage='solve', r=r, p=p, columns=len(info['rhs'])))
        denominator, numerators = dense_section(info['moments'], info['rhs'])
        need(denominator % p != 0, 'same-prime denominator')
        gc.collect()
        report(
            dict(
                stage='solved',
                r=r,
                p=p,
                denominator_bits=denominator.bit_length(),
                seconds=int(time.monotonic() - start),
            )
        )
        constant, constant_parameters = reconstruct(
            info, denominator, numerators, 0, signs
        )
        metric = gram(constant)
        need(len(constant) == 2 and len(info['g']) == r + 1, 'entire constant plane')
        need(
            int(metric[0, 0]) <= int(metric[1, 1])
            and 2 * abs(int(metric[0, 1])) <= int(metric[0, 0]),
            'exact Gauss shortest norm',
        )
        whole_plane = int(metric[0, 0]) > (2 * r + 1) * 2 ** (10 * r)
        constant_record = record_family(constant, constant_parameters, r, p)
        checker.check(
            f'r={r}, p={p}: retained whole-plane conclusion',
            all(constant_record['paid']) and all(constant_record['sums'])
            if (r, p) == (570, 5)
            else whole_plane,
        )
        report(
            dict(
                r=r,
                p=p,
                m=0,
                height_bits=constant_record['height_bits'],
                sums=constant_record['sums'],
                whole_plane_above_rate5=whole_plane,
            )
        )
        retained = dict(r=r, p=p, constant=constant_record)
        if (r, p) == (570, 5):
            least = math.lcm(
                *(denominator // math.gcd(denominator, row[0]) for row in numerators)
            )
            v = [0] * (r + 1)
            for i in range(r):
                v[info['offset'] + i] = least * numerators[i][0] // denominator
            fixed = [-value for value in convolution(v, info['g'], 2 * r + 1)]
            fixed[0] += least
            content = math.gcd(*fixed)
            fixed = [value // content for value in fixed]
            need(
                all(
                    value == 0
                    for value in convolution(fixed, signs, 3 * r + 1)[2 * r + 1 :]
                ),
                'fixed section equations',
            )
            checker.check(
                'retained primitive fixed-section failure',
                max(map(abs, fixed)) > 2 ** (5 * r)
                and sum(fixed) % p != 0
                and content == 1,
            )
        if m == 1:
            mixed, mixed_parameters = reconstruct(
                info, denominator, numerators, 1, signs
            )
            mixed_record = record_family(mixed, mixed_parameters, r, p)
            need(
                len(mixed) == 3 and any(mixed_record['sums']),
                'complete mixed family character',
            )
            endpoint_pairs = [(q[0] % p, sum(q) % p) for q in mixed]
            first, second = mixed[:2]
            transverse = [first[0] * b - second[0] * a for a, b in zip(first, second)]
            compressed = transverse[1:]
            product = convolution(compressed, signs, 3 * r + 1)
            checker.check(
                f'r={r}: paid two-functional transversality and staggered equations',
                endpoint_pairs
                == ([(2, 3), (4, 2), (1, 3)] if r == 570 else [(2, 3), (4, 3), (4, 1)])
                and all(mixed_record['paid'])
                and transverse[0] == 0
                and sum(transverse) % p == (2 if r == 570 else 4)
                and all(product[j] == 0 for j in range(2 * r, 3 * r))
                and max(map(abs, transverse))
                <= 2 * max(max(map(abs, q)) for q in mixed) ** 2,
            )
            report(
                dict(
                    r=r,
                    endpoint_pairs=endpoint_pairs,
                    endpoint_minor=sum(transverse) % p,
                )
            )
            if r == 3072:
                checker.check(
                    'retained simultaneous three-vector repair',
                    all(mixed_record['paid']) and all(mixed_record['sums']),
                )
            report(
                dict(
                    r=r,
                    p=p,
                    m=1,
                    height_bits=mixed_record['height_bits'],
                    sums=mixed_record['sums'],
                )
            )
            retained['mixed'] = mixed_record
            monomial, monomial_parameters = slice_plane(mixed, mixed_parameters, 0)
            if r == 3072:
                need(abs(info['g'][-1]) == 1, 'saturated linear-remainder control')
            monomial_record = record_family(monomial, monomial_parameters, r, p)
            monomial_minimum = int(gram(monomial)[0, 0])
            report(
                dict(
                    r=r,
                    monomial_height_bits=monomial_record['height_bits'],
                    monomial_above_rate5=monomial_minimum > (2 * r + 1) * 2 ** (10 * r),
                )
            )
            checker.check(
                f'r={r}: complete monomial-remainder plane',
                all(monomial_record['paid'])
                if r == 570
                else monomial_minimum > (2 * r + 1) * 2 ** (10 * r),
            )
            retained['monomial'] = monomial_record
            fiber_records = []
            for index, q in enumerate(constant):
                total = sum(q)
                fiber = fixed_remainder_fiber(mixed, mixed_parameters, [0, total])
                need(fiber is not None, 'shifted remainder is integrally feasible')
                minimum, direction = fiber
                height = max(map(abs, q))
                factor = 1 + 2 * (2 * r + 1) * sum(map(abs, info['g']))
                norm = sum(v * v for v in minimum)
                violates = norm > (2 * r + 1) * (factor * height) ** 2
                need(
                    sum(minimum) == total and sum(direction) == 0,
                    'whole-fiber character',
                )
                for row in (minimum, direction):
                    need(
                        all(
                            v == 0
                            for v in convolution(row, signs, 3 * r + 1)[2 * r + 1 :]
                        ),
                        'whole-fiber original equations',
                    )
                report(
                    dict(
                        r=r,
                        fixed_shift=index,
                        source_bits=height.bit_length(),
                        fiber_height_bits=max(map(abs, minimum)).bit_length(),
                        minimum_norm_bits=norm.bit_length(),
                        factor=factor,
                        polynomial_transport_fails=violates,
                    )
                )
                checker.check(
                    f'r={r}, input={index}: entire fixed-shift fiber exceeds the derived budget',
                    violates,
                )
                fiber_records.append(
                    dict(
                        source=index,
                        factor=factor,
                        violates=violates,
                        minimum=[str(v) for v in minimum],
                        direction=[str(v) for v in direction],
                    )
                )
            retained['fibers'] = fiber_records
            literal = fixed_sum_fiber(mixed, mixed_parameters)
            literal_height = max(map(abs, literal['minimum']))
            for row in [literal['minimum']] + literal['directions']:
                need(
                    all(
                        v == 0 for v in convolution(row, signs, 3 * r + 1)[2 * r + 1 :]
                    ),
                    'every literal-sum fiber equation',
                )
            need(
                literal['step'] == 2 and math.gcd(*literal['minimum']) == 1,
                'least positive sum and primitive original vector',
            )
            checker.check(
                f'r={r}: complete least-positive-sum fiber',
                literal_height * literal_height <= 2 ** (9 * r)
                if r == 570
                else literal['norm'] > (2 * r + 1) * 2 ** (10 * r),
            )
            report(
                dict(
                    r=r,
                    least_sum=literal['step'],
                    literal_sum_height_bits=literal_height.bit_length(),
                    literal_sum_minimum_norm_bits=literal['norm'].bit_length(),
                    literal_sum_above_rate5=literal['norm']
                    > (2 * r + 1) * 2 ** (10 * r),
                )
            )
            seed_parameters = [constant_parameters[0][0], 0, constant_parameters[0][1]]
            simultaneous = nearest_character_coset(
                mixed, mixed_parameters, constant[0], seed_parameters, p
            )
            q = simultaneous['vector']
            need(
                all(v == 0 for v in convolution(q, signs, 3 * r + 1)[2 * r + 1 :]),
                'simultaneous output original equations',
            )
            checker.check(
                f'r={r}: whole simultaneous rounding cost and original character paid',
                simultaneous['trace'] <= 4 * 2 ** (9 * r)
                and sum(q) % p == sum(constant[0]) % p != 0,
            )
            report(
                dict(
                    r=r,
                    simultaneous_height_bits=max(map(abs, q)).bit_length(),
                    sum_modp=sum(q) % p,
                    norm_bits=simultaneous['norm'].bit_length(),
                    trace_pays_rate9half=simultaneous['trace'] <= 4 * 2 ** (9 * r),
                )
            )
            extension = extension_certificate(
                constant, constant_parameters, constant_parameters[0], simultaneous, p
            )
            weight = sum(map(abs, info['g']))
            initial_bound = (
                (p * p + 1)
                * (2 * r + 1)
                * (1 + weight) ** 2
                * (r * weight * weight) ** r
            )
            need(
                extension['old_trace'] <= initial_bound,
                'entire initial Cramer trace allowance',
            )
            checker.check(
                f'r={r}: first simultaneous trace contraction only',
                simultaneous['trace'] ** 3 <= r**24 * extension['old_trace'] ** 2,
            )
            report(
                dict(
                    r=r,
                    primitive_extension_step_bits=extension[
                        'quotient_step'
                    ].bit_length(),
                    orbit_multiplier_bits=abs(extension['t']).bit_length(),
                    exact_orbit_cost=True,
                    first_contraction=True,
                )
            )
            retained['literal_sum'] = dict(
                step=literal['step'],
                minimum=[str(v) for v in literal['minimum']],
                directions=[[str(v) for v in row] for row in literal['directions']],
                parameters=[str(v) for v in literal['parameters']],
                gram=[[str(v) for v in row] for row in literal['gram']],
            )
            retained['simultaneous'] = dict(
                vector=[str(v) for v in q],
                parameters=[str(v) for v in simultaneous['parameters']],
                trace=str(simultaneous['trace']),
                multipliers=[str(v) for v in simultaneous['multipliers']],
                fractions=[str(v) for v in simultaneous['fractions']],
                diagonal=[str(v) for v in simultaneous['diagonal']],
            )
            retained['extension'] = {
                key: str(value) for key, value in extension.items()
            }
        (output / f'certificate_{r}_{p}.json').write_text(json.dumps(retained) + '\n')
        del numerators
        gc.collect()
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
