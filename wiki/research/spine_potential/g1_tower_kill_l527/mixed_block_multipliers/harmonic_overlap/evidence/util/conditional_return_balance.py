"""Complete signed return balance inside the source's residue vector.

All cuts use the same retained ordinary integer. Both the baseline cost
and the signed overlap are integrated on the same exploratory phase grid.
"""

from __future__ import annotations

import json
import random
from pathlib import Path

from arithmetic_tests import orbit, require
from artifacts import artifact_path
from harmonic_weights import DEN, np


def residue_vector(xs, q, phases, size):
    vector = np.zeros((q, len(phases), size), dtype=complex)
    for t, x in enumerate(xs):
        r = x % q
        exponent = 2 * ((x - r) // q)
        angles = np.fromiter(
            (((p * exponent) % DEN) / DEN for p in phases), float, len(phases)
        )
        vector[r, :, t] = np.exp(2j * np.pi * angles)
    return np.fft.fft(vector, axis=2)


def main():
    source = json.loads(artifact_path('invariant_returns.json').read_text())
    n = int(source['fixture']['n'])
    cuts = [1] + [row['M'] for row in source['rows']]
    size = source['time_grid']
    rng = random.Random(3001)
    phases = [rng.getrandbits(256) for _ in range(64)]
    result = dict(n=str(n), phases=64, time_grid=size, cases=[])
    for q in (1, 3):
        old_vector = residue_vector(orbit(n, cuts[0]), q, phases, size)
        rows = []
        for N, M in zip(cuts, cuts[1:]):
            new_vector = residue_vector(orbit(n, M), q, phases, size)
            block = new_vector - old_vector
            old = 1 + np.sum(np.abs(old_vector) ** 2, axis=0)
            tail = np.sum(np.abs(block) ** 2, axis=0)
            C = np.sum(block * np.conjugate(old_vector), axis=0)
            A = old + tail
            disc = A * A - 4 * np.abs(C) ** 2
            require(float(np.min(disc)) >= -1e-8, 'nonnegative full discriminant')
            D = (A + np.sqrt(np.maximum(0, disc))) / 2
            r = C / D
            actual = 1 + np.sum(np.abs(new_vector) ** 2, axis=0)
            reconstructed = D * np.abs(1 + r) ** 2
            require(
                float(np.max(np.abs(actual - reconstructed))) < 1e-8,
                'full residue-vector return factorization',
            )
            require(float(np.min(D - old)) >= -1e-8, 'nonnegative baseline')
            baseline = float(np.mean(np.log(D / old)))
            saving = -2 * float(np.mean(np.log(np.abs(1 + r))))
            increment = float(np.mean(np.log(actual / old)))
            require(
                abs(baseline - saving - increment) < 1e-10,
                'all signed return terms retained',
            )
            rows.append(
                dict(
                    N=N,
                    M=M,
                    baseline=baseline,
                    signed_saving=saving,
                    increment=increment,
                    max_ratio=float(np.max(np.abs(r))),
                )
            )
            old_vector = new_vector
        result['cases'].append(
            dict(
                q=q,
                rows=rows,
                cumulative_baseline=sum(row['baseline'] for row in rows),
                cumulative_signed_saving=sum(row['signed_saving'] for row in rows),
                cumulative_increment=sum(row['increment'] for row in rows),
            )
        )
        print('q', q, result['cases'][-1], flush=True)
    artifact_path(Path(__file__).stem + '.json').write_text(
        json.dumps(result, indent=2) + '\n'
    )
    print('Conditional signed-balance tests complete; diagnostics only.', flush=True)


if __name__ == '__main__':
    main()
