"""First test of the actual weighted two-unit correlation supplier."""

import json

import numpy as np

from .frequency_moment_attack import geometric, residues, require


def run(output):
    rows = []
    a = 7 / 8
    b = 1 / 8
    for base, maximum in [(3, 14), (5, 8)]:
        for parity in [0, 1]:
            previous = np.ones(1 if parity == 0 else base - 1)
            for n in range(2 + parity, maximum + 1, 2):
                r = residues(n, base)
                q = base**n
                lifted = np.tile(previous, len(r) // len(previous))
                cosine = np.cos(2 * np.pi * (r / q))
                aa = geometric(geometric(lifted))
                bb = geometric(geometric(cosine * lifted))
                current = a * aa + b * bb
                require(np.all(current > 0), "negative actual field")
                row = {"base": base, "n": n, "certified": False}
                for p in [32, 64, 128]:
                    old = np.sum(previous**p)
                    quadratic = np.sum(aa**(p-2) * bb**2) / old
                    weight = 1 - a**p - p*a**(p-1)*b
                    upper = base**2*a**p + weight*quadratic
                    row[f"p{p}"] = {"two_unit_ratio": float(quadratic),
                                     "upper_ratio": float(upper),
                                     "actual_ratio": float(np.sum(current**p) / old)}
                rows.append(row)
                print(json.dumps(row), flush=True)
                previous = current
    (output / "frequency_quadratic_results.json").write_text(
        json.dumps(rows, indent=2) + "\n")
