"""Exploratory Haar weight prices, never certified integration bounds.

Run with the repository Python environment. The exact private-divisor
certificate justifies the finite independent-head model, not its sampling
error. Output is disposable and is not read by main.py.
"""

import argparse
from fractions import Fraction
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).parent


def covariance_values(w, heads, lengths):
    times, values, start = [], [], 0
    for j, length in enumerate(lengths):
        times.extend((start, start + length))
        values.extend((heads[:, j], -heads[:, j] * w**length))
        start += length
    positive = -w.copy()
    for i, t in enumerate(times):
        for j, u in enumerate(times):
            if t > u:
                positive += values[i] * values[j].conjugate()
    return positive, sum(values)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sample-bits', type=int, default=18, choices=range(8, 19))
    args = parser.parse_args()
    records = json.loads((ROOT / 'assets/polynomials.json').read_text())
    fits = {row['N']: row for row in records['squares']}
    lengths = list(range(9, 42, 4))
    cuts = np.cumsum(lengths)
    count, seed = 1 << args.sample_bits, 17717
    rng = np.random.default_rng(seed)
    w = np.exp(2j * np.pi * rng.random(count))
    heads = np.exp(2j * np.pi * rng.random((count, len(lengths))))
    u = np.abs(1 - w) ** 2
    residual = heads[:, 0] * (1 - w ** lengths[0])
    rows = []
    for j in range(1, len(lengths)):
        W = u + np.abs(residual) ** 2
        added = np.abs(1 - w ** lengths[j]) ** 2
        geometric = (W + added + np.sqrt((W - added) ** 2 + 4 * u * added)) / 2
        delta = np.log(geometric / W)
        centered = delta - delta.mean()
        positive, _ = covariance_values(w, heads[:, :j], lengths[:j])
        coefficients = [
            float(Fraction(c)) for c in fits[int(cuts[j - 1])]['basis_coefficients']
        ]
        k = coefficients[0] + coefficients[1] * positive + coefficients[2] * positive**2
        old = np.abs(k) ** 2 * W
        conditional = np.abs(k) ** 2 * geometric

        def slope(theta):
            logweights = np.log(conditional) - theta * centered
            weights = np.exp(logweights - logweights.max())
            return -float(np.sum(weights * centered) / np.sum(weights))

        lo, hi = -1.0, 1.0
        for _ in range(64):
            if slope(lo) <= 0:
                break
            lo *= 2
        else:
            raise ArithmeticError('lower sampled minimum bracket exhausted')
        for _ in range(64):
            if slope(hi) >= 0:
                break
            hi *= 2
        else:
            raise ArithmeticError('upper sampled minimum bracket exhausted')
        for _ in range(45):
            mid = (lo + hi) / 2
            if slope(mid) < 0:
                lo = mid
            else:
                hi = mid
        theta = (lo + hi) / 2
        rows.append(
            {
                'blocks': j + 1,
                'sample_delta_mean': float(delta.mean()),
                'sample_old_energy': float(old.mean()),
                'sample_conditional_energy': float(conditional.mean()),
                'sample_theta': theta,
                'sample_corrected_energy': float(
                    np.mean(conditional * np.exp(-theta * centered))
                ),
                'sample_theta_one_energy': float(
                    np.mean(conditional * np.exp(-centered))
                ),
                'sample_theta_one_identity': float(np.exp(delta.mean()) * old.mean()),
            }
        )
        residual += heads[:, j] * (1 - w ** lengths[j])
    output = ROOT / 'output'
    output.mkdir(exist_ok=True)
    (output / 'sampled_prices.json').write_text(
        json.dumps(
            {
                'certified_haar_bounds': False,
                'samples': count,
                'seed': seed,
                'centering': 'sample mean, not a certified Haar normalization',
                'rows': rows,
            },
            indent=2,
        )
        + '\n'
    )
    print('Exploratory samples only: output/sampled_prices.json')


if __name__ == '__main__':
    main()
