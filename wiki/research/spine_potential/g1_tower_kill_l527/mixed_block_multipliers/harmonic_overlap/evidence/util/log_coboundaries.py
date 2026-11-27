"""Full-return tests of multiplicative, Haar-centred dilation corrections.

Each feature is log D(s,u**a)-log D(s,u), whose exact Haar mean
vanishes. Finite phase averages are diagnostics, not integral enclosures.
Fitting and validation use independent spatial phase samples. The complete
price, including the sampled logarithmic-normalization correction, is kept.
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path

from arithmetic_tests import orbit, require
from artifacts import artifact_path
from harmonic_weights import DEN, np, optimize, sample


def log_features(n, N, M, a, c, width, count, seed, size, selectors):
    xs = orbit(n, M, a, c)
    rng = random.Random(seed)
    phases = [rng.getrandbits(256) for _ in range(count)]
    masks = [('complete', list(range(M)))]
    if selectors:
        masks += [
            ('old', list(range(N))),
            ('return', list(range(N, M))),
            ('even', [t for t, x in enumerate(xs) if x % 2 == 0]),
            ('odd', [t for t, x in enumerate(xs) if x % 2 == 1]),
        ]
    features, labels = [], []
    for label, times in masks:
        if len(times) < 2:
            continue
        prev = None
        for j in range(width + 1):
            coeff = np.zeros((count, size), dtype=complex)
            k = a**j
            for t in times:
                angles = np.fromiter(
                    (((p * xs[t] * k) % DEN) / DEN for p in phases), float, count
                )
                coeff[:, t] = np.exp(2j * np.pi * angles)
            curr = np.log1p(np.abs(np.fft.fft(coeff, axis=1)) ** 2).reshape(-1)
            if prev is not None:
                features.append(curr - prev)
                labels.append(label + '_' + str(j - 1))
            prev = curr
    return np.stack(features), labels


def fit(log_base, features, limit=35):
    # Subtracting a sampled constant changes neither the full finite-sample
    # price nor the resulting boundary density up to irrelevant scaling.
    centred = features - np.mean(features, axis=1)[:, None]
    theta = np.zeros(len(features))

    def value(th, derivatives=False):
        log_values = log_base + th @ centred
        peak = float(np.max(log_values))
        w = np.exp(log_values - peak)
        result = peak + math.log(float(np.mean(w)))
        if not derivatives:
            return result
        w /= w.sum()
        gradient = centred @ w
        hessian = (centred * w) @ centred.T - np.outer(gradient, gradient)
        return result, gradient, hessian

    start = value(theta)
    for iteration in range(limit):
        current, gradient, hessian = value(theta, True)
        if float(np.max(np.abs(gradient))) < 1e-8:
            break
        direction = np.linalg.solve(hessian + 1e-8 * np.eye(len(theta)), -gradient)
        slope = float(gradient @ direction)
        require(slope < 0, 'positive Newton descent')
        length = 1.0
        while length > 2**-25:
            proposal = theta + length * direction
            if value(proposal) <= current + 1e-4 * length * slope:
                theta = proposal
                break
            length /= 2
        else:
            break
    final, gradient, _ = value(theta, True)
    return theta, dict(
        iterations=iteration + 1,
        sample_gain=start - final,
        sample_gradient_max=float(np.max(np.abs(gradient))),
        theta_l1=float(np.sum(np.abs(theta))),
        theta=theta.tolist(),
    )


def full_price(V, S, features=None, theta=None):
    logS = np.log(S)
    if features is not None:
        logS += theta @ features
    logs = np.log(V) + logS
    peak = float(np.max(logs))
    ratio = peak + math.log(float(np.mean(np.exp(logs - peak))))
    shape = -float(np.mean(logS))
    return dict(price=shape + ratio, shape=shape, log_ratio=ratio)


def run(n, N, M, a=3, c=1, count=48, validation_count=96):
    width, size = 8, 1 << max(10, (16 * M).bit_length())
    # Refit all old and new channels on this run's training sample; never use
    # validation phases to choose a coefficient.
    Vnt, Wnt, _, _ = sample(n, N, a, c, width + 1, count, 1907, size)
    Vt, Wt, _, _ = sample(n, M, a, c, width + 1, count, 1907, size)
    Vn, Wn, _, _ = sample(n, N, a, c, width + 1, validation_count, 3001, size)
    V, W, _, _ = sample(n, M, a, c, width + 1, validation_count, 3001, size)
    old_q, old_fit = optimize(Vnt.reshape(-1), Wnt)
    old_pi = old_q / old_q.sum()
    St, S = old_pi @ (1 / Wnt), old_pi @ (1 / Wn)
    Wt = np.concatenate([Wt, (1 / St)[None, :]])
    W = np.concatenate([W, (1 / S)[None, :]])
    new_q, harmonic_fit = optimize(Vt.reshape(-1), Wt)
    new_pi = new_q / new_q.sum()
    Ht, H = new_pi @ (1 / Wt), new_pi @ (1 / W)
    Vtf, Vf = Vt.reshape(-1), V.reshape(-1)
    Ft, labels = log_features(n, N, M, a, c, width, count, 1907, size, True)
    F, _ = log_features(n, N, M, a, c, width, validation_count, 3001, size, True)
    old_price = full_price(Vn.reshape(-1), S)['price']
    result = dict(
        n=str(n),
        N=N,
        M=M,
        a=a,
        c=c,
        time_grid=size,
        train_phases=count,
        validation_phases=validation_count,
        old_price=old_price,
        forced_price=full_price(Vf, S)['price'],
        harmonic_price=full_price(Vf, H)['price'],
        sampled_M=float(np.mean(np.log(Vf))),
        max_feature_mean_error=float(np.max(np.abs(np.mean(F, axis=1)))),
        labels=labels,
        old_fit=old_fit,
        harmonic_fit=harmonic_fit,
    )
    for base_name, (base_t, base) in [('old', (St, S)), ('harmonic', (Ht, H))]:
        for feature_name, length in [('whole', width), ('with_selectors', len(labels))]:
            th, info = fit(np.log(Vtf * base_t), Ft[:length])
            diagnostic = full_price(Vf, base, F[:length], th)
            diagnostic['gain'] = full_price(Vf, base)['price'] - diagnostic['price']
            diagnostic['increment_from_old'] = diagnostic['price'] - old_price
            diagnostic['sampled_log_normalization_shift'] = float(
                th @ np.mean(F[:length], axis=1)
            )
            result[base_name + '_' + feature_name] = {**info, **diagnostic}
    print(
        n,
        a,
        c,
        N,
        M,
        'old',
        old_price,
        'forced',
        result['forced_price'],
        'harmonic',
        result['harmonic_price'],
        'M',
        result['sampled_M'],
        flush=True,
    )
    for name in (
        'old_whole',
        'old_with_selectors',
        'harmonic_whole',
        'harmonic_with_selectors',
    ):
        row = result[name]
        print(
            ' ',
            name,
            'price',
            row['price'],
            'gain',
            row['gain'],
            'unpaid',
            row['increment_from_old'],
            'gradient',
            row['sample_gradient_max'],
            flush=True,
        )
    return result


def main():
    cases = [
        (9785245695, 18, 36, 3, 1),
        (28421783759099645432693444557934690303, 66, 132, 3, 1),
        (1, 16, 32, 3, 1),
        (5, 15, 30, 3, -1),
        (13, 14, 28, 5, 1),
    ]
    out = [run(*case) for case in cases]
    artifact_path(Path(__file__).stem + '.json').write_text(
        json.dumps(out, indent=2) + '\n'
    )
    print('All multiplicative tests finished; floating diagnostics only.', flush=True)


if __name__ == '__main__':
    main()
