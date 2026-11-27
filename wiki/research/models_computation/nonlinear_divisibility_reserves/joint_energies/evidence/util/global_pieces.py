"""Exact native checks; no numerical optimizer or private input is used."""

from __future__ import annotations

import math
from pathlib import Path

from util.energies import cd, exit_odd

HERE = Path(__file__).resolve().parents[1] / 'assets'
EV = HERE.parent


def check() -> list[dict[str, object]]:
    """Replay every declared exact obligation for this component."""
    directions = [
        (a, b) for a in range(-2, 3) for b in range(-2, 3) if math.gcd(a, b) == 1
    ]
    weights = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]

    def pieces(n: int) -> dict[tuple[int, ...], int]:
        H = n.bit_length()
        P = [a - b for a, b in cd.table(n, 1)]
        return {
            (a, b, d, p, r): sum(

                    h**p * (H - h) ** r * max(0, a * P[h] + b * P[h + 1]) ** d
                    for h in range(2, H)

            )
            for a, b in directions
            for d in (1, 2, 3)
            for p, r in weights
        }

    out = []
    for k in (95, 127):
        n = 7 * (1 << k + 1) - 2
        e, clock = exit_odd(n // 2)
        if e != 7 * 3**k - 1 or clock != k or (not n % 3) or (not e % 3):
            raise ArithmeticError('literal creation domain')
        x = n
        for j in range(k + 1):
            if x <= 1 or not x % 3 or (j > 0 and x % 2 != 1):
                raise ArithmeticError('native interior guard')
            x = cd.model.step(x)
        if x != e:
            raise ArithmeticError('literal endpoint')
        fn, fe = (cd.model.observations(n)[0], cd.model.observations(e)[0])
        if fn[0] != 41 or fe[0] != 41 or min(fn[1], fe[1]) <= 64:
            raise ArithmeticError('matched guard and absent finite correction')
        a, b = (pieces(n), pieces(e))
        drops = {key: a[key] - b[key] for key in a}
        if len(drops) != 288 or max(drops.values()) >= 0 or fn[1] >= fe[1]:
            raise ArithmeticError('strict piecewise target dominance')
        repair = fn[1] ** 2 * fn[4] - fe[1] ** 2 * fe[4]
        if repair <= k:
            raise ArithmeticError('global local-product repair does not pay')
        out.append(
            {
                'u': 7,
                'k': k,
                'source': n,
                'exit': e,
                'source_f': fn,
                'target_f': fe,
                'pieces': len(drops),
                'max_profile_drop': max(drops.values()),
                'min_profile_drop': min(drops.values()),
                'height_drop': fn[1] - fe[1],
                'local_H2_b10_drop': repair,
                'local_repair_even_margin': repair - k - 1,
            }
        )
    return out
