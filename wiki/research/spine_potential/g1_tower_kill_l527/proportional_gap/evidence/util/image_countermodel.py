"""An explicit integer-bank model satisfying the same odd jet congruences."""

from __future__ import annotations

import json
import math

from .exact import require
from .image_reduction import gauss, norm2
from .odd_bank import odd_bank


def run():
    for h in (10, 20):
        p = 50857
        n = h // 10
        D = p**n
        K = (234 * h * h + 804 * h + 78 + 19) // 20 + (
            65 * h * h + 890 * h + 622 + 19
        ) // 20
        e = 2 * h * h + 29 * h + 60
        L = 3**e
        M = 1
        odd = odd_bank(p, n)
        R = M + (1 << K) * ((odd - M) * pow(1 << K, -1, D) % D)
        modulus = (1 << K) * D
        rows = [[L, -L * R], [0, modulus]]
        u, v = gauss(*rows)
        require(u[0] + u[1] == 0, 'u[0] + u[1] == 0')
        require(
            all(
                (
                    (y + M * x) % (1 << K) == 0 and (y + odd * x) % D == 0
                    for x, y in rows
                )
            ),
            'all(((y + M * x) % (1 << K) == 0 and (y + odd * x) % D == 0 for x, y in rows))',
        )
        root = [L * D, -M * L * D]
        det = L * modulus
        require(norm2(root) < 2 * det, 'norm2(root) < 2 * det')
        require(root[1] % L == 0, 'root[1] % L == 0')
        require(math.gcd(*u) == L * D, 'math.gcd(*u) == L * D')
        print(
            json.dumps(
                dict(
                    test='local_data_do_not_imply_escape',
                    h=h,
                    K=K,
                    actual_odd_jet=odd,
                    odd_modulus_bits=D.bit_length(),
                    mock_dyadic_bank=M,
                    shortest_primitive_root=M,
                    bad_vector_below_image_Minkowski_radius=True,
                )
            ),
            flush=True,
        )
