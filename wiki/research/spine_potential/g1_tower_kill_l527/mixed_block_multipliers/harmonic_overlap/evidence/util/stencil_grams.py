"""Balanced affine stencils, genuine bidisk trials, complete exact prices.

Floating solves propose coefficients. Rounded rational coefficients are then
priced by exact integer convolution, including every terminal coefficient.
No computed minimum or asymptotic rate is certified by a floating solve.
"""

from __future__ import annotations

import json
import os
from collections import Counter
from fractions import Fraction
from pathlib import Path

from artifacts import artifact_path

os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['VECLIB_MAXIMUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'

import numpy as np
from arithmetic_tests import orbit, require


def stencil(xs, t, a=3, c=1):
    require(t + 4 < len(xs), 'five rows needed')
    require(all(xs[t + j] % 2 for j in range(4)), 'literal four odd branches')
    coeff = [-a, a + 2, a - 2, -a - 2, 2]
    require(
        sum(coeff) == 0 and sum(j * v for j, v in enumerate(coeff)) == 0,
        'cardinality and original time balance',
    )
    require(
        sum(v * xs[t + j] for j, v in enumerate(coeff)) == 0, 'literal spatial relation'
    )
    # (2z-a)(z-1)(z^2-1); order is positive edges then negative edges.
    edges = [(1, xs[t + 1] - xs[t])] * a
    edges += [(1, xs[t + 4] - xs[t + 3])] * 2
    edges += [(-2, xs[t + 1] - xs[t + 3])] * 2
    edges += [(-1, xs[t + 2] - xs[t + 3])] * (a - 2)
    vertices, current = [(0, 0)], (0, 0)
    for edge in edges:
        current = (current[0] + edge[0], current[1] + edge[1])
        require(current[0] >= 0 and current[1] >= 0, 'bidisk path')
        vertices.append(current)
    require(current == (0, 0), 'complete closed stencil circuit')
    require(len(vertices[:-1]) == len(set(vertices[:-1])), 'simple test circuit')
    return sorted(set(vertices[:-1]))


def product_support(circuits):
    support = {(0, 0)}
    for circuit in circuits:
        support = {(i + k, x + y) for i, x in support for k, y in circuit}
    return sorted(support)


def fit(xs, support, scale=2**26):
    N = len(xs)
    require(support[0] == (0, 0), 'constant normalization coordinate')
    R = Counter((j - i, y - x) for i, x in enumerate(xs) for j, y in enumerate(xs))
    A = np.array(
        [
            [R[(i - k, x - y)] + int(r == s) for s, (k, y) in enumerate(support)]
            for r, (i, x) in enumerate(support)
        ],
        dtype=float,
    )
    forcing_squared = int(np.dot(A[1:, 0], A[1:, 0]))
    tangent_degree = int(max(np.sum(A[1:, 1:], axis=1) - (N + 1), default=0))
    lower = (
        Fraction(N + 1) - Fraction(forcing_squared, N + 1 - tangent_degree)
        if tangent_degree < N + 1
        else None
    )
    q = np.zeros(len(support), dtype=np.int64)
    q[0] = scale
    if len(support) > 1:
        z = np.linalg.solve(A[1:, 1:], -A[1:, 0])
        q[1:] = np.rint(z * scale).astype(np.int64)
    h = {point: int(coef) for point, coef in zip(support, q) if coef}
    result = price(xs, h, scale)
    result.update(
        support=len(support),
        retained_coefficients=len(h),
        h=[[t, str(x), q] for (t, x), q in h.items()],
        denominator=scale,
        forcing_squared=forcing_squared,
        tangent_offdiagonal_row_max=tangent_degree,
        exact_Gershgorin_lower=str(lower) if lower is not None else None,
        Gershgorin_lower_float=float(lower) if lower is not None else None,
    )
    return result


def price(xs, h, scale):
    out = Counter()
    for (i, x), coef in h.items():
        for t, y in enumerate(xs):
            out[i + t, x + y] += coef
    hsq = sum(c * c for c in h.values())
    gsq = sum(c * c for c in out.values())
    require(h[(0, 0)] == scale, 'literal retained coefficient one')
    require(all(t >= 0 and x >= 0 for t, x in h), 'polynomial bidisk support')
    E = Fraction(hsq + gsq, scale * scale)
    return dict(
        energy=str(E),
        energy_float=float(E),
        multiplier_energy=str(Fraction(hsq, scale * scale)),
        product_energy=str(Fraction(gsq, scale * scale)),
        product_time=max(t for t, x in out),
        expected_product_time=max(t for t, x in h) + len(xs) - 1,
        product_terms=sum(v != 0 for v in out.values()),
    )


def return_test(n, before, after, locations):
    xs = orbit(n, after)
    circuits = [stencil(xs, t) for t in locations]
    out = []
    for count in range(1, len(circuits) + 1):
        chosen = locations[:count]
        support = product_support(circuits[:count])
        old_eligible = all(t + 4 < before for t in chosen)
        for N in [before, after] if old_eligible else [after]:
            trial = fit(xs[:N], support)
            require(
                trial['product_time'] == trial['expected_product_time'],
                'terminal retained',
            )
            out.append(dict(n=str(n), N=N, locations=chosen, **trial))
        if old_eligible:
            old = out[-2]
            h = {(t, int(x)): q for t, x, q in old['h']}
            forced = price(xs, h, old['denominator'])
            out[-1]['old_forced_energy'] = forced['energy']
            out[-1]['old_forced_energy_float'] = forced['energy_float']
    return out


def main():
    results = []
    results += return_test(9785245695, 18, 36, [0, 8, 17])
    results += return_test(28421783759099645432693444557934690303, 66, 132, [0, 32, 65])
    # Repair: adjacent, overlapping stencils rather than separated local circuits.
    results += return_test(9785245695, 18, 36, [0, 1, 2, 3])
    results += return_test(
        28421783759099645432693444557934690303, 66, 132, [0, 1, 2, 3]
    )
    # Signed and quinary nonconstant odd-run controls for the stencil itself.
    controls = []
    for a, c, n in ((3, -1, 33), (5, 1, 21)):
        xs = orbit(n, 8, a, c)
        # n=33 has x-1=32; n=21 has 3x+1=64.
        circuit = stencil(xs, 0, a, c)
        trial = fit(xs, circuit)
        controls.append(dict(a=a, c=c, n=n, order=2 * a + 2, **trial))
    payload = dict(
        tests=results,
        controls=controls,
        standing='Exact finite rational trial energies only; no cofinal bound.',
    )
    output = artifact_path(Path(__file__).stem + '.json')
    output.write_text(json.dumps(payload, indent=2) + '\n')
    for row in results:
        print(
            {
                key: row[key]
                for key in (
                    'n',
                    'N',
                    'locations',
                    'support',
                    'energy_float',
                    'product_time',
                    'product_terms',
                    'forcing_squared',
                    'tangent_offdiagonal_row_max',
                    'Gershgorin_lower_float',
                )
            },
            flush=True,
        )
    for row in controls:
        print(
            'control',
            {key: row[key] for key in ('a', 'c', 'n', 'order', 'energy_float')},
        )
    print('complete rational prices saved', output)


if __name__ == '__main__':
    main()
