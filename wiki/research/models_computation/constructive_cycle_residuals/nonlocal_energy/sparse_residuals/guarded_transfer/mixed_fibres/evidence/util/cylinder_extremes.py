"""Test whether the frozen local cylinder alone forces its height cap."""

from common import HERE, ROOT, WORD, require

import json
import math
import os
from pathlib import Path
from mixed_family import mpz
from two_fibre_mixed import actual_channel, chosen_rotations


def main():
    print('pid', os.getpid(), flush=True)
    root = ROOT
    result = []
    old = (
        root
        / 'wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/assets/near_critical_word.json'
    )
    for name, path in [('source15601', old), ('source190537', WORD)]:
        original = json.loads(path.read_text())
        K = len(original)
        A = sum(original)
        cert = json.loads((HERE / f'two_fibre_{name}_certificate.json').read_text())
        cyl = json.loads((HERE / f'cylinder_{name}.json').read_text())
        coeffs = {int(i): mpz(c) for i, c in cert['coefficients'].items()}
        anchor = int(cert['label'][1:])
        back = cyl['maximum_backward_length']
        forward = cyl['maximum_forward_length']
        protected = {(anchor + i) % K for i in range(-back, forward)}
        unit = original.index(1)
        protected |= {unit, (unit + 1) % K}
        free = [(anchor + i) % K for i in range(K) if (anchor + i) % K not in protected]
        alpha = mpz(cyl['alpha'])
        beta = mpz(cyl['beta'])
        C = mpz(cyl['denominator'])
        for order in ('ascending', 'descending'):
            values = sorted((original[i] for i in free), reverse=order == 'descending')
            w = list(original)
            for i, v in zip(free, values):
                w[i] = v
            require(
                'cylinder_extremes: w != original and sum(w) == A and (math.gcd(K, A) == 1)',
                w != original and sum(w) == A and (math.gcd(K, A) == 1),
            )
            require(
                'cylinder_extremes: all((w[i] == original[i] for i in protected))',
                all((w[i] == original[i] for i in protected)),
            )
            D, N, H, b, s = actual_channel(w, cert['label'], cert['shift'])
            DD, nums = chosen_rotations(w, set(coeffs))
            require('cylinder_extremes: DD == D', DD == D)
            dot = sum((c * nums[ix] for ix, c in coeffs.items()), mpz(0))
            require(
                'cylinder_extremes: C * dot == alpha * N + beta * D and sum(coeffs.values()) % 2 == 0',
                C * dot == alpha * N + beta * D and sum(coeffs.values()) % 2 == 0,
            )
            inside = 0 < dot < 2 * D
            size = (abs(N) // D).bit_length()
            image_size = (abs(dot) // D).bit_length()
            result.append(
                dict(
                    source=name,
                    order=order,
                    K=K,
                    A=A,
                    preserved_letters=len(protected),
                    inside_height_interval=bool(inside),
                    coordinate_floor_bits=size,
                    literal_floor_bits=image_size,
                    coordinate=float(N / D) if size < 1000 else None,
                    literal_ratio=float(dot / D) if image_size < 1000 else None,
                )
            )
    require(
        "cylinder_extremes: any((not row['inside_height_interval'] for row in result))",
        any((not row['inside_height_interval'] for row in result)),
    )
    (HERE / 'cylinder_extremes.json').write_text(json.dumps(result, indent=1))
    print(result, flush=True)


if __name__ == '__main__':
    main()
