"""Residual Taylor jets modulo 3^20 avoid order 2^m matrices."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
sys.path.insert(
    0, str(ROOT / 'wiki/theory/g1_tower/L3981_two_prime_complete_price/evidence/util')
)
import digit_price as dp

check = dp.gd.check

import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def recurrence(full, last=96):
    prime_power = 20
    modulus = 3**prime_power
    coefficients = [-1] + [0] * last
    N = 1
    uT = 1
    rows = []
    for m in range(last + 1):
        determinant = (1 + 5 * uT) * pow(2, -1, modulus) % modulus if m else 3
        if m == 1:
            determinant = -determinant % modulus
        v = 0
        x = determinant
        while x and x % 3 == 0:
            v += 1
            x //= 3
        rows.append(
            dict(
                m=m,
                order_power_of_two=m,
                detW_mod=str(determinant),
                omega3=v if x else None,
                omega3_lower_bound=prime_power if not x else v,
                uT_mod=str(uT % modulus),
                uD_twice_mod=str(coefficients[0] % modulus),
            )
        )
        if m == last:
            break
        order = len(coefficients) - 1
        composed = []
        for d in range(order + 1):
            composed.append(
                sum(
                    coefficients[j] * math.comb(j, d - j) * 2 ** (2 * j - d)
                    for j in range((d + 1) // 2, d + 1)
                )
                % modulus
            )
        new = []
        for d in range(1, order + 1):
            product = (
                4 * composed[d]
                + 4 * composed[d - 1]
                + (composed[d - 2] if d >= 2 else 0)
            )
            new.append((product - 2 * coefficients[0] * math.comb(2 * N, d)) % modulus)
        uT = (uT + 2 * coefficients[0]) % modulus
        coefficients = new
        N *= 2
    for z in full:
        row = rows[z['m']]
        check(
            row['omega3'] == z['omega3'],
            "jets.py: row['omega3']==z['omega3']",
        )
        check(
            int(row['detW_mod']) == int(z['detW']) % modulus,
            "jets.py: int(row['detW_mod'])==int(z['detW'])%modulus",
        )
        check(
            int(row['uT_mod']) == int(z['uT']) % modulus,
            "jets.py: int(row['uT_mod'])==int(z['uT'])%modulus",
        )
    return rows
