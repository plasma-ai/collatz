"""Exploratory Haar diagnostics for fully priced harmonic overlap weights.

The coefficient law is fitted on one phase sample, then the complete price
is evaluated on an independent sample. No quadrature enclosure is claimed.
Exact formulas and the convex dual-gap proof are in L3750.
"""

from __future__ import annotations

import json
import math
import os
import random
from pathlib import Path

from artifacts import artifact_path

os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['VECLIB_MAXIMUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'

import numpy as np
from arithmetic_tests import orbit, require

DEN = 2**256


def sample(n, N, a, c, width, phase_count, seed, time_grid=None):
    xs = orbit(n, N, a, c)
    rng = random.Random(seed)
    phases = [rng.getrandbits(256) for _ in range(phase_count)]
    size = time_grid or (1 << max(10, (16 * N).bit_length()))

    def weight(k):
        coeff = np.zeros((phase_count, size), dtype=complex)
        for t, x in enumerate(xs):
            angles = np.fromiter(
                (((p * x * k) % DEN) / DEN for p in phases), float, phase_count
            )
            coeff[:, t] = np.exp(2j * np.pi * angles)
        return 1 + np.abs(np.fft.fft(coeff, axis=1)) ** 2

    V = weight(2)
    labels = ['dilation_' + str(j) for j in range(width)]
    weights = [weight(a**j).reshape(-1) for j in range(width)]
    # Period-envelope channels retain all three literal periodic controls.
    for p in (2, 3, 7):
        coeff = np.zeros(size, dtype=complex)
        coeff[np.arange(0, N, p)] = 1
        D = 1 + np.abs(np.fft.fft(coeff)) ** 2
        weights.append(np.broadcast_to(D, V.shape).reshape(-1))
        labels.append('period_' + str(p))
    return V, np.stack(weights), labels, size


def optimize(V, W, iterations=240):
    inv = 1 / W
    J = np.mean(inv * V, axis=1)
    assets = inv / J[:, None]
    p = np.ones(len(J)) / len(J)
    old = math.inf
    for it in range(iterations):
        S = p @ assets
        B = -float(np.mean(np.log(S)))
        require(old + 1e-10 >= B, 'EM price must decrease on its finite sample')
        ratios = np.mean(assets / S, axis=1)
        gap = float(np.max(ratios) - 1)
        if gap < 1e-6:
            break
        p *= ratios
        p /= p.sum()
        old = B
    S = p @ assets
    ratios = np.mean(assets / S, axis=1)
    B = -float(np.mean(np.log(S)))
    return p / J, dict(
        sample_price=B,
        sample_dual_gap=float(np.max(ratios) - 1),
        iterations=it + 1,
        mixing_probabilities=p.tolist(),
    )


def price(V, W, q):
    pi = q / sum(q)
    S = pi @ (1 / W)
    L = -float(np.mean(np.log(S)))
    R = math.log(float(np.mean(V * S)))
    return dict(
        log_weight_mass=L,
        log_reciprocal_ratio=R,
        price=L + R,
        ratio_mean=math.exp(R),
        law=pi.tolist(),
    )


def run_case(n, N, a=3, c=1, width=16):
    Vt, Wt, labels, size = sample(n, N, a, c, width, 64, 1907)
    V, W, _, _ = sample(n, N, a, c, width, 128, 3001)
    Vf, Vtf = V.reshape(-1), Vt.reshape(-1)
    result = dict(
        n=str(n),
        N=N,
        a=a,
        c=c,
        width=width,
        time_grid=size,
        train_phases=64,
        validation_phases=128,
        validation_M=float(np.mean(np.log(V))),
        validation_M_standard_error=float(
            np.std(np.mean(np.log(V), axis=1), ddof=1) / math.sqrt(len(V))
        ),
    )
    for name, count in [('dilation_only', width), ('with_period_envelopes', width + 3)]:
        q, info = optimize(Vtf, Wt[:count])
        trial = price(Vf, W[:count], q)
        result[name] = {**info, **trial, 'labels': labels[:count]}
    for K in (1, 4, width):
        Wavg = np.mean(W[:K], axis=0)
        result['arithmetic_' + str(K)] = float(
            np.mean(np.log(Wavg)) + np.log(np.mean(Vf / Wavg))
        )
        q, info = optimize(Vtf, Wt[:K])
        result['harmonic_' + str(K)] = {**info, **price(Vf, W[:K], q)}
    print(
        n,
        a,
        c,
        N,
        'M',
        round(result['validation_M'], 6),
        'arith',
        round(result['arithmetic_' + str(width)], 6),
        'harm',
        round(result['dilation_only']['price'], 6),
        'repaired',
        round(result['with_period_envelopes']['price'], 6),
        'sample_gap',
        result['with_period_envelopes']['sample_dual_gap'],
        flush=True,
    )
    return result


def main():
    cases = [
        (9785245695, 18, 3, 1),
        (9785245695, 36, 3, 1),
        (28421783759099645432693444557934690303, 66, 3, 1),
        (28421783759099645432693444557934690303, 132, 3, 1),
        (1, 128, 3, 1),
        (5, 129, 3, -1),
        (13, 126, 5, 1),
    ]
    out = [run_case(*case) for case in cases]
    artifact_path(Path(__file__).stem + '.json').write_text(
        json.dumps(out, indent=2) + '\n'
    )
    print('exploratory complete-price diagnostics saved; no Haar enclosure')


if __name__ == '__main__':
    main()
