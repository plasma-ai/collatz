"""Exact finite arithmetic controls; no asymptotic upper estimate. Invoked by the owning evidence/main.py, with all checks active under -O."""

import json
from fractions import Fraction as F
from math import log2
from energy_tests import HERE, check, inner, states


def main():
    m, h0, final_h = (63728127, 10, 26)
    summary, starting = states(m, 3, h0, h0 + 8)
    current = starting[h0]
    initial_energy = current['squared_cost']
    positive_variation = F(0)
    gross_rows, gross_width = (F(0), F(0))
    records = []
    for h in range(h0, final_h):
        K = h + 9
        latest, full = states(m, 3, h + 1, K)
        widened, new = (full[h], full[h + 1])
        check(
            widened['feasible'] and new['feasible'],
            'coherent width budget remains feasible',
        )
        a = current['beta'] + [F(0)]
        b, c = (widened['beta'], new['beta'])
        weights = [(j + 1) ** 2 for j in range(K + 1)]
        omega = current['squared_cost'] - widened['squared_cost']
        eta = new['squared_cost'] - widened['squared_cost']
        check(omega >= 0 and eta >= 0, 'nonnegative separate row and width terms')
        check(
            inner([x - y for x, y in zip(a, b)], [x - y for x, y in zip(a, b)], weights)
            == omega,
            'exact width change',
        )
        check(
            inner([x - y for x, y in zip(c, b)], [x - y for x, y in zip(c, b)], weights)
            == eta,
            'exact row change',
        )
        net = eta - omega
        positive_variation += max(F(0), net)
        gross_rows += eta
        gross_width += omega
        check(
            new['squared_cost'] == initial_energy + gross_rows - gross_width,
            'complete changing-width telescoping',
        )
        check(
            new['squared_cost'] <= initial_energy + positive_variation,
            'positive unpaid imbalance is sufficient',
        )
        records.append(
            {
                'old_h': h,
                'full_K': K,
                'width_release': str(omega),
                'row_charge': str(eta),
                'net': str(net),
                'energy': str(new['squared_cost']),
                'energy_increased': net > 0,
                'source_bits': latest['source_bits'],
                'endpoint': latest['endpoint'],
            }
        )
        current = new
    result = {
        'm': m,
        'heights': [h0, final_h],
        'initial_energy': str(initial_energy),
        'gross_row_energy': str(gross_rows),
        'gross_width_release': str(gross_width),
        'positive_variation': str(positive_variation),
        'final_energy': str(current['squared_cost']),
        'final_source': latest['actual_source'],
        'final_vector': latest['integer_vector'],
        'records': records,
    }
    return result
    pass
