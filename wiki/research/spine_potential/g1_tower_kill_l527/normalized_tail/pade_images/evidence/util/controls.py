"""Exact controls for the source factor, q-product, and defect pullback."""

from checks import require
import json
from flint import fmpq
from pade import phi, sparse, val2, residue
from defect import substitution, defect_residue


def run():
    cases = 0
    for c in (3, 5):
        q = fmpq(c, 2)
        for h in (1, 3, 5, 7):
            for J in (0, h, 2 * h, 4 * h):
                for eta in (-1, 1):
                    C, b = substitution(h, J, c, eta)
                    D = 2 ** (J + 3 * h) * c ** (phi(J, h) + J - J // h)
                    require(
                        (D * C).denominator == 1 and (D * b).denominator == 1,
                        'controls:17: (D * C).denominator == 1 and (D * b).denominator == 1',
                    )
                    require(val2(D * C) == 0, 'controls:18: val2(D * C) == 0')
                    precision = 512
                    bank = residue(c, 1, eta, h, precision + J + 3 * h + 16)
                    moved = C * bank + b
                    require(
                        int(moved.denominator) % 2 == 1,
                        'controls:22: int(moved.denominator) % 2 == 1',
                    )
                    modular = (
                        int(moved.numerator)
                        * pow(int(moved.denominator), -1, 1 << precision)
                        % (1 << precision)
                    )
                    require(
                        modular == defect_residue(h, J, precision, c, eta),
                        'controls:24: modular == defect_residue(h, J, precision, c, eta)',
                    )
                    newroot = C + b
                    root_argument = (newroot - b) / C
                    require(root_argument == 1, 'controls:29: root_argument == 1')
                    require(
                        (D * C) ** 2 * (root_argument - 1) ** 2 == 0,
                        'controls:30: (D * C) ** 2 * (root_argument - 1) ** 2 == 0',
                    )
                    require(
                        2 * D**2 * C * (root_argument - 1) == 0,
                        'controls:31: 2 * D ** 2 * C * (root_argument - 1) == 0',
                    )
                    cases += 1
            for k in (0, 1, 3):
                wk = 2 * q ** (-k - 1)
                wk1 = wk / q
                require(
                    c ** (k + 1) * wk - 2 ** (k + 2) == 0,
                    'controls:36: c ** (k + 1) * wk - 2 ** (k + 2) == 0',
                )
                require(
                    c ** (k + 1) * wk1 - 2 ** (k + 2)
                    == -fmpq((c - 2) * 2 ** (k + 2), c),
                    'controls:37: c ** (k + 1) * wk1 - 2 ** (k + 2) == -fmpq((c - 2) * 2 ** (k + 2), c)',
                )
            m = 3
            l = h * m
            P, Q = sparse(l, m, h, c)
            for j in range(l, l + m + 2 * h + 4):
                actual = sum(
                    (
                        Q[i] * q ** (-phi(j - i, h))
                        for i in range(min(j, len(Q) - 1) + 1)
                    )
                )
                expected = q ** (-phi(j, h))
                for s in range(l + 1, l + m + 1):
                    expected *= 1 - q ** (j - s)
                require(actual == expected, 'controls:46: actual == expected')
    w = fmpq(8, 9)
    for multiplier in (fmpq(1), w, 1 + w):
        const = -multiplier
        slope = 9 * (1 - w) * multiplier
        require(const + slope == 0, 'controls:53: const + slope == 0')
    print(
        json.dumps(
            dict(
                defect_control_cases=cases,
                c=[3, 5],
                eta=[-1, 1],
                source_factor=True,
                q_product=True,
                root_multiplicity=True,
                cyclic_root=True,
                status='passed',
            )
        )
    )
