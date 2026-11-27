"""Diagnostic for the exact height-gap decomposition of the quadratic supplier."""

import json

import numpy as np
from scipy.signal import lfilter

from .frequency_moment_attack import geometric, residues


def geom4(values):
    size = len(values)
    indices = np.arange(-65, size - 1) % size
    return lfilter([0.75], [1.0, -0.25], values[indices])[64:]


def component(f, r, q, d):
    if d == 0:
        h = f * f
    else:
        k = d // 3
        z = (2**d - (-1)**k) // 9
        inv = pow(2, -d, q)
        phase = (r * ((z * inv) % q)) % q
        h = f * np.roll(f, d) * np.cos(2 * np.pi * phase / q)
    g2 = geom4(geom4(h))
    g3 = geom4(g2)
    return (2 / 27 * g3 + (d + 1) / 9 * g2) / 2**d


def run(output):
    rows = []
    for parity in [0, 1]:
        f = np.ones(1 if parity == 0 else 2)
        for child_n in range(2 + parity, 13, 2):
            r = residues(child_n, 3)
            q = 3**child_n
            phi = 7 / 8 + np.cos(2 * np.pi * r / q) / 8
            f = geometric(geometric(phi * np.tile(f, len(r) // len(f))))
            aa = geometric(geometric(f))
            comps = {d: component(f, r, q, d) for d in [0, 3, 6, 9, 12, 15, 18]}
            row = {"n": child_n + 2, "certified": False}
            for p in [32, 64, 128]:
                old = np.sum(f**p)
                w = aa**(p-2)
                terms = {d: float((4.5 if d == 0 else 9) * np.sum(w*v) / old)
                         for d, v in comps.items()}
                smooth = float(np.sum(aa**p) / old)
                row[f"p{p}"] = {
                    "components": terms,
                    "smoothing_ratio": smooth,
                    "diagonal_plus_universal_tail": terms[0] + 85 / 588,
                    "three_gap_universal_bound": 7 / 12 * smooth**((p-2)/p),
                    "joint_upper_with_actual_three_gap":
                        (575 / 588) * smooth**((p-2)/p) + terms[3],
                }
            rows.append(row)
            print(json.dumps(row), flush=True)
    (output / "press_height_gap_results.json").write_text(
        json.dumps(rows, indent=2) + "\n")
