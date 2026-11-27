"""Exact finite arithmetic controls; no asymptotic upper estimate. Invoked by the owning evidence/main.py, with all checks active under -O."""

import json
from fractions import Fraction as F
from energy_tests import HERE, check, inner, literal_data, states


def main():
    m, h, old_K, K = (31, 5, 6, 7)
    old_summary, old = states(m, 3, h, old_K)
    new_summary, new = states(m, 3, h + 1, K)
    Eold, Ewide, Enew = (
        old[h]['squared_cost'],
        new[h]['squared_cost'],
        new[h + 1]['squared_cost'],
    )
    omega, eta = (Eold - Ewide, Enew - Ewide)
    net = max(F(0), Enew - Eold)
    X, O, lam, gamma, hs = literal_data(m, 3, h + K + 2)
    carry = sum((hs[h + j] / (j + 1) ** 2 for j in range(K + 1)))
    check(omega >= 0 and eta >= 0, 'separate complete positive terms')
    check(Enew == Eold - omega + eta, 'full width-before-row identity')
    check(dot_source(old[h]['beta'], gamma) == 1, 'old source')
    check(dot_source(new[h + 1]['beta'], gamma) == 1, 'new source')
    cur, power, den = (m, 1, 1)
    for step in range(1, 4 * (h + 1 + K) + 1):
        odd = cur % 2
        if odd:
            power *= 3
        den *= 2
        cur = (3 * cur + 1) // 2 if odd else cur // 2
        check(power >= den, 'every paid prefix is coefficient-live')
    result = {
        'm': m,
        'old_h': h,
        'old_K': old_K,
        'new_K': K,
        'paid_terminal_step': 4 * (h + 1 + K),
        'all_paid_states_live': True,
        'old_energy': str(Eold),
        'widened_energy': str(Ewide),
        'new_energy': str(Enew),
        'width_release': str(omega),
        'new_row_charge': str(eta),
        'positive_net': str(net),
        'complete_carry': str(carry),
        'gross_ratio': str(eta / carry),
        'net_ratio': str(net / carry),
        'old_source': old_summary['actual_source'],
        'old_vector': old_summary['integer_vector'],
        'new_source': new_summary['actual_source'],
        'new_vector': new_summary['integer_vector'],
        'old_endpoint': old_summary['endpoint'],
        'new_endpoint': new_summary['endpoint'],
    }
    return result
    pass


def dot_source(beta, gamma):
    return sum((b * g for b, g in zip(beta, gamma)))
