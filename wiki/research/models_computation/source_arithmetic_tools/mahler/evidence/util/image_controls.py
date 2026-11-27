"""The four native cycle originals pay the complete binary lattice price."""

from __future__ import annotations

import math

from .checks import require
from .odd_saturation import gauss


def val2(x: int) -> int:
    """Value a nonzero ordinary integer at two."""
    require(x, 'x')
    return (abs(x) & -abs(x)).bit_length() - 1


def replay() -> list[dict[str, object]]:
    """Reconstruct four native cycles and all twelve paid image controls."""
    records = []
    for mult, sign, original, expected in (
        (3, -1, 5, [5, 7]),
        (3, -1, 17, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, 13, [13, 33, 83]),
        (5, 1, 17, [17, 43, 27]),
    ):
        current = original
        cycle = []
        for _ in expected:
            cycle.append(current)
            value = mult * current + sign
            current = value // 2 ** val2(value)
        require(
            cycle == expected and current == original,
            'cycle == expected and current == original',
        )
        for K in (64, 128, 256):
            red, _ = gauss([[1, -original % (1 << K)], [0, 1 << K]])
            candidates = [
                *red,
                [a + b for a, b in zip(*red)],
                [a - b for a, b in zip(*red)],
            ]
            guard = next(v for v in candidates if v[0] % 3 == 0 and v[1] % 3)
            a, b = guard
            gcd = math.gcd(a, b)
            a, b = (a // gcd, b // gcd)
            value = a * original + b
            require(
                value and abs(value) >= 2 ** val2(value),
                'value and abs(value) >= 2 ** val2(value)',
            )
            h = max(abs(a), abs(b)).bit_length()
            margin = val2(value) - h
            require(
                margin == {5: 2, 13: 3, 17: 4}[original], 'exact native-control margin'
            )
            require(
                2**margin < original + 1,
                'native coefficient margin does not pay the original',
            )
            records.append(
                {
                    'multiplier': mult,
                    'sign': sign,
                    'original': original,
                    'cycle': cycle,
                    'K': K,
                    'value_valuation': val2(value),
                    'height': h,
                    'coefficient_margin': val2(value) - h,
                }
            )
    return records
