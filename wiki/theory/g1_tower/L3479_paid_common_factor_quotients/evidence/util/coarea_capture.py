"""Exact coarea constants, bank metrics, complete reset blocks and cycle controls."""

from __future__ import annotations

import json
import math
from fractions import Fraction as F

from flint import fmpq, fmpq_mat, fmpz_mat

from . import prefix_saturation as sat, projected_layers as proj


def run() -> int:
    """Reconstruct exact witnesses; decimal logarithms are descriptive only."""
    proj.lib.ck(3**29 < 2**46, 'exact certificate: 3 ** 29 < 2 ** 46')
    theta, c0 = (F(1, 5), F(23))
    A = (
        72
        + F(35, 3) * c0
        - (396 + 10 * c0) * theta
        + (225 - 5 * c0) * theta**2
        - (15 + c0) * theta**3
    )

    def scale_primitive(x: F) -> F:
        return 144 * x - 153 * x * x + 12 * x**3

    scale = scale_primitive(F(1, 2)) - scale_primitive(theta)
    average = (A - scale) / (F(1, 2) - theta)
    proj.lib.ck(average < 690, 'exact certificate: average < 690')
    proj.lib.ck(
        414 - 36 * F(1, 2) + 27 * F(1, 2) ** 2 == F(1611, 4),
        'exact certificate: 414 - 36 * F(1, 2) + 27 * F(1, 2) ** 2 == F(1611, 4)',
    )
    proj.lib.ck(5**29 > 2**67, 'exact certificate: 5 ** 29 > 2 ** 67')
    c5 = F(67, 2)
    A5 = (
        72
        + F(35, 3) * c5
        - (396 + 10 * c5) * theta
        + (225 - 5 * c5) * theta**2
        - (15 + c5) * theta**3
    )
    five_average = (A5 - scale) / (F(1, 2) - theta)
    proj.lib.ck(
        five_average > F(1611, 2), 'exact certificate: five_average > F(1611, 2)'
    )
    print(
        json.dumps(
            {
                'volume_coefficient_upper': str(A),
                'scale_sum_coefficient': str(scale),
                'image_average_upper': str(average),
                'twice_precision_min': str(F(1611, 2)),
                'formal_five_volume_coefficient_lower': str(five_average),
            }
        )
    )
    partial_h, bank_sum = (F(0), F(0))
    S, T, run_index = (0, 0, 0)
    for b in range(6):
        E = 29 * b * (b - 1) // 2 + 18 * b
        J = 7 * b * (b - 1) // 2 + b
        proj.lib.ck(
            run_index == J and E - 15 * b == S,
            'exact certificate: run_index == J and S == E - 15 * b',
        )
        T = E + J
        cofactor = F(2**T, 3**S)
        reconstructed_bank = (F(1) + bank_sum) / cofactor
        proj.lib.ck(
            cofactor * reconstructed_bank == F(1) + partial_h / 3,
            'exact certificate: cofactor * reconstructed_bank == F(1) + partial_h / 3',
        )
        proj.lib.ck(
            F(1) <= cofactor * reconstructed_bank < F(13, 12),
            'exact certificate: F(1) <= cofactor * reconstructed_bank < F(13, 12)',
        )
        for depth in [15 * b + 3] + [2] * (7 * b):
            S += depth
            T = S - 3 + run_index
            bank_sum += F(2**T, 3**S)
            run_index += 1
        h = F(2**36, 3**29) ** (b * (b - 1) // 2) * F(2**19, 3**18) ** b
        h *= 1 - F(8, 9) ** (7 * b + 1)
        partial_h += h
        proj.lib.ck(
            partial_h == 3 * bank_sum, 'exact certificate: partial_h == 3 * bank_sum'
        )
    print(
        json.dumps(
            {
                'reset_blocks_checked': 6,
                'normalized_values_in': [1, '13/12'],
                'integer_orbit_claim': False,
            }
        )
    )
    controls = []
    for multiplier, epsilon, start, steps in [
        (3, 1, 1, 4),
        (3, -1, 5, 4),
        (5, 1, 1, 4),
    ]:
        x, total_twos, correction = (start, 0, F(0))
        for i in range(steps):
            correction += F(2**total_twos, multiplier ** (i + 1))
            y = multiplier * x + epsilon
            exponent = (y & -y).bit_length() - 1
            x, total_twos = (y >> exponent, total_twos + exponent)
            proj.lib.ck(
                F(2**total_twos, multiplier ** (i + 1)) * x
                == start + epsilon * correction,
                'exact certificate: F(2 ** total_twos, multiplier ** (i + 1)) * x == start + epsilon * correction',
            )
        controls.append([multiplier, epsilon, start, x])
    print(json.dumps({'actual_cycle_controls': controls}))
    n, t = (4, 0)
    h, precision, Q, V, _ = sat.saturated(n, t, 'zero', with_basis=True)
    G = fmpq_mat(Q * Q.transpose())
    N = fmpq_mat(V.transpose()) * G.inv() * fmpq_mat(V)
    metric = N.inv()
    HH = V.hnf()
    H = fmpz_mat([[HH[i, j] for j in range(2)] for i in range(2)])
    PG = fmpq_mat(H) * metric * fmpq_mat(H.transpose())
    _u, _v, aa, bb, ab, _ = proj.gauss(PG)
    proj.lib.ck(
        aa * bb - ab * ab == PG.det(),
        'exact certificate: aa * bb - ab * ab == PG.det()',
    )
    proj.lib.ck(
        4 * (aa * bb - ab * ab) >= 3 * aa * bb,
        'exact certificate: 4 * (aa * bb - ab * ab) >= 3 * aa * bb',
    )
    proj.lib.ck(
        PG.det() < fmpq(2) ** (4 * precision),
        'exact certificate: PG.det() < fmpq(2) ** (4 * precision)',
    )
    kappa, degree = (n + 2 * t - 1, 2 * n - t)
    three_q = 3 ** sat.three_clock(n, 'zero')(kappa)
    proj.lib.ck(
        all(int(V[i, 0]) % three_q == 0 for i in range(V.nrows())),
        'exact certificate: all((int(V[i, 0]) % three_q == 0 for i in range(V.nrows())))',
    )
    tail = fmpq(100, 99) * h[3 * n + t]
    capture_bound2 = fmpq(9 * three_q**2, degree + 1) / tail**2
    bank = fmpq_mat([[1, -3]])
    bank_metric2 = (bank * metric * bank.transpose())[0, 0] * three_q**2
    proj.lib.ck(
        bank_metric2 >= capture_bound2,
        'exact certificate: bank_metric2 >= capture_bound2',
    )
    coarea_bound2 = fmpq(4, 3) * PG.det() / capture_bound2
    proj.lib.ck(
        fmpq(4, 3) * PG.det() / bank_metric2 > fmpq(2) ** (2 * precision),
        'exact certificate: fmpq(4, 3) * PG.det() / bank_metric2 > fmpq(2) ** (2 * precision)',
    )
    bank_errors = [3 * int(H[i, 0]) + int(H[i, 1]) for i in range(2)]
    error_gcd = math.gcd(*bank_errors)
    bank_q = abs(int(H.det())) // error_gcd
    bank_coordinates = fmpq_mat([[bank_q, -3 * bank_q]]) * fmpq_mat(H).inv()
    proj.lib.ck(
        all(x.q == 1 for x in bank_coordinates),
        'exact certificate: all((x.q == 1 for x in bank_coordinates))',
    )
    full_bank_norm2 = (bank * metric * bank.transpose())[0, 0] * bank_q**2
    functional = fmpq_mat([[3, 1]])
    functional_norm2 = (functional * N * functional.transpose())[0, 0]
    proj.lib.ck(
        PG.det() / full_bank_norm2 == fmpq(error_gcd**2) / functional_norm2,
        'exact certificate: PG.det() / full_bank_norm2 == fmpq(error_gcd ** 2) / functional_norm2',
    )
    print(
        json.dumps(
            {
                'n': n,
                't': t,
                'E': precision,
                'log_image_covol': proj.log2(PG.det()) / 2,
                'log_mu1': proj.log2(aa) / 2,
                'log_mu2': proj.log2(bb) / 2,
                'corrected_capture_lower_log': proj.log2(capture_bound2) / 2,
                'bank_one_metric_lower_log': proj.log2(bank_metric2) / 2,
                'real_bound_companion_upper_log': proj.log2(coarea_bound2) / 2,
                'real_bound_affordable': coarea_bound2 < fmpq(2) ** (2 * precision),
                'exact_bank_one_line_log': proj.log2(full_bank_norm2) / 2,
                'bank_one_error_gcd_v2': int(proj.lib.v2(error_gcd)),
                'bank_one_error_gcd_log': proj.log2(error_gcd),
            }
        )
    )
    return 0
