"""Exact residue classes and exploratory conditional logarithmic prices."""

from __future__ import annotations

import json
import math
import random
from pathlib import Path

from arithmetic_tests import orbit, require
from artifacts import artifact_path
from harmonic_weights import DEN, np


def valuation(n, a):
    n, j = abs(n), 0
    require(n > 0, 'distinct states in the fixture')
    while n % a == 0:
        n //= a
        j += 1
    return j


def conditional_graph(xs, a, r, phases, size):
    q = a**r
    groups = {}
    for t, x in enumerate(xs):
        groups.setdefault(x % q, []).append((t, x))
    Q = np.ones((len(phases), size))
    for residue, group in groups.items():
        if len(group) == 1:
            Q += 1
            continue
        coeff = np.zeros_like(Q, dtype=complex)
        for t, x in group:
            exponent = 2 * ((x - residue) // q)
            angles = np.fromiter(
                (((p * exponent) % DEN) / DEN for p in phases), float, len(phases)
            )
            coeff[:, t] = np.exp(2j * np.pi * angles)
        Q += np.abs(np.fft.fft(coeff, axis=1)) ** 2
    return Q, sorted((len(group) for group in groups.values()), reverse=True)


def case(n, N):
    xs, a = orbit(n, N), 3
    maximum = max(valuation(x - y, a) for i, x in enumerate(xs) for y in xs[:i])
    rng = random.Random(3001)
    phases = [rng.getrandbits(256) for _ in range(64)]
    size = 1 << max(10, (16 * N).bit_length())
    rows = []
    for r in sorted({0, 1, 2, 4, 8, maximum + 1}):
        Q, counts = conditional_graph(xs, a, r, phases, size)
        if r > maximum:
            require(
                counts == [1] * N and bool(np.all(Q == N + 1)),
                'exact conditional numerator is constant beyond all difference valuations',
            )
        logs = np.mean(np.log(Q), axis=1)
        rows.append(
            dict(
                r=r,
                residue_counts=counts,
                sampled_log_mass=float(np.mean(logs)),
                standard_error=float(np.std(logs, ddof=1) / math.sqrt(len(logs))),
                exact_constant=N + 1 if r > maximum else None,
            )
        )
    print(
        n,
        N,
        'max_v3',
        maximum,
        [(r['r'], r['sampled_log_mass']) for r in rows],
        flush=True,
    )
    return dict(n=str(n), N=N, max_pair_v3=maximum, rows=rows)


def main():
    nested = json.loads(artifact_path('invariant_returns.json').read_text())
    cases = [
        case(9785245695, 36),
        case(28421783759099645432693444557934690303, 132),
        case(int(nested['fixture']['n']), 185),
    ]
    artifact_path(Path(__file__).stem + '.json').write_text(
        json.dumps(cases, indent=2) + '\n'
    )
    print(
        'Conditional-price tests complete; only constant cases are exact integrals.',
        flush=True,
    )


if __name__ == '__main__':
    main()
