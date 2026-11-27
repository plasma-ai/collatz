"""Whole paired phase operator; floating diagnostics, not a certificate."""

import json
import math

import numpy as np
from scipy.signal import lfilter
from scipy.special import logsumexp


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def geometric(values):
    # Infinite cyclic law, with an explicit <= 2^-128 omitted tail.
    size = len(values)
    indices = np.arange(-129, size - 1) % size
    extended = values[indices]
    return lfilter([0.5], [1.0, -0.5], extended)[128:]


def residues(n, base):
    modulus = base**n
    size = (base - 1) * base ** (n - 1)
    output = np.empty(size, dtype=np.int64)
    value = 1
    for i in range(size):
        output[i] = value
        value = 2 * value % modulus
    require(value == 1, "primitive-root period failed")
    return output


def run(output, base=3, max_n=14):
    exponents = [2, 8, 32, 128, 512, 2048]
    rows = []
    for parity in [0, 1]:
        previous = np.ones(1 if parity == 0 else base - 1)
        previous_moments = {p: 0.0 for p in exponents}
        for n in range(2 + parity, max_n + 1, 2):
            r = residues(n, base)
            q = base**n
            phi = 0.875 + np.cos(2 * np.pi * (r / q)) / 8
            lifted = np.tile(previous, len(r) // len(previous))
            new = geometric(geometric(phi * lifted))
            require(np.all(new > 0), "nonpositive survival")
            expected_mean = (7 / 8) ** (n // 2)
            require(abs(float(np.mean(new)) - expected_mean) < 2e-13,
                    f"mean identity failed at n={n}")
            moments = {
                p: float(logsumexp(p * np.log(new)) - math.log(len(new)))
                for p in exponents
            }
            maximizer = int(np.argmax(new))
            row = {
                "base": base,
                "n": n,
                "units": len(r),
                "maximum": float(new[maximizer]),
                "maximizing_residue": int(r[maximizer]),
                "maximizing_power": maximizer,
                "mean": float(np.mean(new)),
                "log_moments": moments,
                "log_dimension_paid_ratios": {
                    p: math.log(len(new) / len(previous))
                    + moments[p] - previous_moments[p]
                    for p in exponents
                },
                "certified": False,
            }
            rows.append(row)
            print(json.dumps(row), flush=True)
            previous, previous_moments = new, moments
    path = (output / f"frequency_moment_base{base}_results.json")
    path.write_text(json.dumps(rows, indent=2) + "\n")
