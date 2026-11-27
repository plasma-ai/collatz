"""Independent rectangle enumeration checks the breakpoint optimizer."""

from .checks import require
import json
import math
import random
from pathlib import Path
from flint import fmpz_mat
from .unit_contact import exact_odd_minimum

OUT = Path(__file__).resolve().parents[1] / 'output'


def main():
    rng = random.Random(11286)
    cases = []
    for j in range(150):
        while True:
            rows = [[rng.randrange(-7, 8) for _ in range(6)] for _ in range(2)]
            if fmpz_mat(rows).rank() == 2:
                break
        rows = [[int(v) for v in row] for row in fmpz_mat(rows).lll().tolist()]
        epsilon = [(1, 0), (0, 1), (1, 1)][j % 3]
        incumbent = sum((abs(epsilon[0] * x + epsilon[1] * z) for x, z in zip(*rows)))
        (price, _, coords), zmax, checked = exact_odd_minimum(
            rows, [1] * 6, epsilon, incumbent
        )
        A = sum((v * v for v in rows[0]))
        C = sum((v * v for v in rows[1]))
        B = sum((x * z for x, z in zip(*rows)))
        det = A * C - B * B
        xmax = math.isqrt(incumbent * incumbent * C // det)
        zbound = math.isqrt(incumbent * incumbent * A // det)
        require(zbound == zmax, 'zbound == zmax')
        brute = min(
            (
                sum((abs(x * a + z * b) for a, b in zip(*rows)))
                for x in range(-xmax, xmax + 1)
                if x % 2 == epsilon[0]
                for z in range(-zmax, zmax + 1)
                if z % 2 == epsilon[1]
            )
        )
        require(brute == price, 'brute == price')
        cases.append(
            dict(
                basis=rows,
                epsilon=epsilon,
                minimum=price,
                coordinates=coords,
                x_bound=xmax,
                z_bound=zmax,
                checked=checked,
            )
        )
    (OUT / 'coset_optimizer_checks.json').write_text(json.dumps(cases, indent=2) + '\n')
    print(
        json.dumps(
            dict(
                cases=len(cases),
                exact_agreements=len(cases),
                maximum_coordinate_bound=max(
                    (max(r['x_bound'], r['z_bound']) for r in cases)
                ),
            )
        )
    )


if __name__ == '__main__':
    main()
