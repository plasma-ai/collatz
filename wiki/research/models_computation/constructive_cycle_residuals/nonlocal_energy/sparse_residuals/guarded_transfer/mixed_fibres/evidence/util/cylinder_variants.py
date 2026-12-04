"""Keep the source window and literal vector fixed; vary the rest of the word."""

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
    results = []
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
        coefficients = {int(i): mpz(c) for i, c in cert['coefficients'].items()}
        anchor = int(cert['label'][1:])
        back = cyl['maximum_backward_length']
        forward = cyl['maximum_forward_length']
        protected = {(anchor + i) % K for i in range(-back, forward)}
        unit = original.index(1)
        protected.add(unit)
        protected.add((unit + 1) % K)
        alpha = mpz(cyl['alpha'])
        beta = mpz(cyl['beta'])
        C = mpz(cyl['denominator'])
        for fraction in (2, 3, 4, 5):
            start = K // fraction
            i = next(
                (
                    (start + j) % K
                    for j in range(K)
                    if (start + j) % K not in protected
                    and (start + j + 1) % K not in protected
                    and (original[(start + j) % K] != original[(start + j + 1) % K])
                )
            )
            w = list(original)
            w[i], w[(i + 1) % K] = (w[(i + 1) % K], w[i])
            require(
                'cylinder_variants: w != original and sum(w) == A and (math.gcd(K, A) == 1)',
                w != original and sum(w) == A and (math.gcd(K, A) == 1),
            )
            require(
                'cylinder_variants: all((w[k] == original[k] for k in protected))',
                all((w[k] == original[k] for k in protected)),
            )
            D, N, H, b, s = actual_channel(w, cert['label'], cert['shift'])
            DD, nums = chosen_rotations(w, set(coefficients))
            require('cylinder_variants: DD == D', DD == D)
            literal = sum((c * nums[ix] for ix, c in coefficients.items()), mpz(0))
            require(
                'cylinder_variants: C * literal == alpha * N + beta * D',
                C * literal == alpha * N + beta * D,
            )
            in_interval = 0 < alpha * N + beta * D < 2 * C * D
            require(
                'cylinder_variants: (0 < literal < 2 * D) == in_interval and sum(coefficients.values()) % 2 == 0',
                (0 < literal < 2 * D) == in_interval
                and sum(coefficients.values()) % 2 == 0,
            )
            results.append(
                dict(
                    source=name,
                    swap_index=i,
                    before=[original[i], original[(i + 1) % K]],
                    after=[w[i], w[(i + 1) % K]],
                    protected_letters=len(protected),
                    coordinate=float(N / D),
                    literal_ratio=float(literal / D),
                    inside_height_interval=bool(in_interval),
                )
            )
    (HERE / 'cylinder_variants.json').write_text(json.dumps(results, indent=1))
    print(results, flush=True)


if __name__ == '__main__':
    main()
