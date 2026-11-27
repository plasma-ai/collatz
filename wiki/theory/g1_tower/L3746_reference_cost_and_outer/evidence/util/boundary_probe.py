"""Full boundary energy of the growing two-branch time-outer correction.

Integer phase reduction precedes floating evaluation. These independent
phase samples are exploratory Monte Carlo, never certified Haar bounds.
"""

from __future__ import annotations

import json
import random
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parents[1] / 'output'
DENOM = 2**256


def sample(n: int, a: int, c: int, N: int, count: int, seed: int) -> dict[str, object]:
    """Estimate complete energies from a fixed independent phase sample."""
    rng = random.Random(seed)
    phases_u = [rng.getrandbits(256) for _ in range(count)]
    phase_s = np.array([rng.getrandbits(128) / 2**128 for _ in range(count)])
    s = np.exp(2j * np.pi * phase_s)
    power_s = np.ones(count, dtype=complex)
    fs = [np.zeros(count, dtype=complex) for _ in range(3)]
    x = n
    tail_branches = None
    for t in range(N):
        if t == N - 1:
            tail_branches = (fs[0].copy(), fs[1].copy())
        for j, multiplier in enumerate((1, a, 2)):
            angles = np.fromiter(
                (((phase * x * multiplier) % DENOM) / DENOM for phase in phases_u),
                dtype=float,
                count=count,
            )
            fs[j] += power_s * np.exp(2j * np.pi * angles)
        power_s *= s
        x = x // 2 if x % 2 == 0 else (a * x + c) // 2
    if tail_branches is None:
        raise ValueError('positive graph length is required')
    actual = 1 + abs(fs[2]) ** 2
    logactual = np.log(actual)
    results = []
    for name, pair in [
        ('same_length', (fs[0], fs[1])),
        ('reference_length', tail_branches),
    ]:
        W = 1 + abs(pair[0]) ** 2 + abs(pair[1]) ** 2
        logW = np.log(W)
        ratio = actual / W
        Mjoint, meanratio = float(logW.mean()), float(ratio.mean())
        logenergy = Mjoint + np.log(meanratio)
        influence = logW + ratio / meanratio
        standard_error = float(influence.std(ddof=1) / np.sqrt(count))
        if logenergy < logactual.mean() - 1e-12:
            raise ValueError('sample Jensen inequality failed')
        results.append(
            {
                'weight': name,
                'joint_log_mass': Mjoint,
                'mean_full_ratio': meanratio,
                'normalized_full_energy': float(np.exp(logenergy)),
                'log_energy_standard_error': standard_error,
                'actual_log_mass': float(logactual.mean()),
            }
        )
    return {
        'n': str(n),
        'a': a,
        'c': c,
        'N': N,
        'samples': count,
        'terminal': str(x),
        'estimates': results,
    }


def main() -> None:
    """Run the retained finite probe cases and save ignored diagnostics."""
    cases = [
        (3, 3, 1, 32, 4096),
        (27, 3, 1, 71, 4096),
        (9785245695, 3, 1, 18, 4096),
        (9785245695, 3, 1, 34, 4096),
        (9785245695, 3, 1, 268, 2048),
        (28421783759099645432693444557934690303, 3, 1, 66, 4096),
        (28421783759099645432693444557934690303, 3, 1, 130, 4096),
        (28421783759099645432693444557934690303, 3, 1, 1193, 2048),
        (1, 3, 1, 128, 4096),
        (5, 3, -1, 128, 4096),
        (13, 5, 1, 128, 4096),
    ]
    results = []
    OUT.mkdir(exist_ok=True)
    for i, case in enumerate(cases):
        rec = sample(*case, seed=14214300 + i)
        results.append(rec)
        print(json.dumps(rec), flush=True)
        (OUT / 'joint_boundary.json').write_text(json.dumps(results, indent=2) + '\n')


if __name__ == '__main__':
    main()
