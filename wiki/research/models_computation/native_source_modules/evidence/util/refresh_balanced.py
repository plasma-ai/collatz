"""One-extra-degree first test of the complete endpoint refresh."""

from fractions import Fraction as F
from util.endpoint_refresh import case, native_data
from util.projective_envelope import ck
from util.full_conductor import unit_hankel


def run():
    out = []
    for n, a, b, cap in [
        (27, 3, 1, 48),
        (871, 3, 1, 48),
        (63728127, 3, 1, 48),
        (5, 3, -1, 8),
        (17, 3, -1, 10),
        (13, 5, 1, 8),
        (17, 5, 1, 10),
    ]:
        data = native_data(n, a, b, 2 * cap + 2)
        for d in range(2, cap + 1):
            if not unit_hankel(data['x'], d):
                continue
            rec = case(data, 2 * d + 2, d - 1, d, 2 * d - 1)
            ck(
                rec is not None and rec['Q'] == 2 * d,
                'old unit order acquires the whole old balanced bank',
            )
            rec['old_order'] = d
            out.append(rec)
    return out
