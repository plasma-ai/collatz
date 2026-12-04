"""Exact rational obligations for the original-source birth boundary.

No numerical optimizer, private inputs, or cached successes are used.
The mathematical reduction has author standing only.
"""

from fractions import Fraction as Q
from .checks import require
from .coupled_test import source_terms
from .full_slack import extra_terms


def forcing():

    def suppliers(z):
        terms, donors, count = source_terms(z, 64 * z)
        R = sum(terms.values(), Q(0))
        x = (2 * z - 1) // 3
        extra, tail = extra_terms(x, z, 64 * z)
        H = tail + sum((h2 for y, records, h2 in extra), Q(0))
        return (R, H, count, len(extra))

    length = 16
    parent = 2**length - 1
    lower = Q(0)
    rows = []
    for j in range(1, length):
        z = 3**j * 2 ** (length - j) - 1
        require(z == (3 * parent + 1) // 2, 'Exact check: z == (3 * parent + 1) // 2')
        R, H, count, hc = suppliers(z)
        a = Q(2 * z - 1, 2 * z) ** 6
        arrival_lower = Q(9, 4) * (1 + lower)
        margin = a * arrival_lower - R - (1 - a) * H
        lower = max(Q(0), margin)
        row = {
            'j': j,
            'endpoint': z,
            'incoming_parent': parent,
            'parent_stock_lower': str(arrival_lower / Q(9, 4) - 1),
            'arrival_lower': str(arrival_lower),
            'R_unaged': str(R),
            'H_unaged': str(H),
            'margin': str(margin),
            'stock_lower': str(lower),
            'sibling_states': count,
            'input_terms': hc,
        }
        rows.append(row)
        parent = z
    v = 9 * 2**14 - 1
    r = 256 * v
    R, H, count, hc = suppliers(r)
    a = Q(2 * r - 1, 2 * r) ** 6
    lift_margin = a * Q(9, 4) - R - (1 - a) * H
    require(lift_margin > 0, 'Exact check: lift_margin > 0')
    require(
        all((Q(row['stock_lower']) > 0 for row in rows[1:])),
        "Exact check: all((Q(row['stock_lower']) > 0 for row in rows[1:]))",
    )
    w = rows[-1]['endpoint']
    require(w < r < (3 * w + 1) // 2, 'Exact check: w < r < (3 * w + 1) // 2')
    u = (3 * w + 1) // 8
    require(
        8 * u == 3 * w + 1 and u % 3 == 2 and (u <= r),
        'Exact check: 8 * u == 3 * w + 1 and u % 3 == 2 and (u <= r)',
    )
    terminal_price_lower = Q(1, w * w) - Q(9, (3 * w + 1) ** 2)
    require(terminal_price_lower > 0, 'Exact check: terminal_price_lower > 0')
    price_lower = {w: terminal_price_lower}
    for row in reversed(rows[1:-1]):
        z = row['endpoint']
        nxt = (3 * z + 1) // 2
        price_lower[z] = Q(9, 4) * Q(2 * nxt - 1, 2 * nxt) ** 6 * price_lower[nxt]
    next_v = (3 * v + 1) // 2
    delta_lower = Q(1, 4**8) * (
        price_lower[v]
        + Q(9, 4) * (1 - Q(2 * next_v - 1, 2 * next_v) ** 6) * price_lower[next_v]
    )
    require(delta_lower > 0, 'Exact check: delta_lower > 0')
    out = {
        'v': v,
        'lift': r,
        'boundary': r,
        'odd_chain': rows,
        'lift_R_unaged': str(R),
        'lift_H_unaged': str(H),
        'lift_birth_only_stock_margin': str(lift_margin),
        'all_required_stocks_proved_positive': True,
        'outgoing_odd_record': w,
        'first_future_active': u,
        'terminal_price_lower': str(terminal_price_lower),
        'v_price_lower': str(price_lower[v]),
        'strictly_negative_birth_coefficient_upper': str(-delta_lower),
        'scope': 'canonical complementary prices in this known noncyclic component; L7829 pending independent review',
    }
    require(
        R == Q(453189694569031, 211106232532992) and H == Q(3, 4),
        'exact lift suppliers',
    )
    require(
        all((Q(row['R_unaged']) == Q(4849027, 3145728) for row in rows[3:])),
        'complete odd-block sibling totals',
    )
    require(lift_margin > Q(103, 1000), 'strict forced lift stock')
    for j, lower_bound in (
        (2, Q(58, 100)),
        (3, Q(201, 100)),
        (4, Q(523, 100)),
        (8, Q(148)),
        (12, Q(3812)),
        (15, Q(43432)),
    ):
        require(
            Q(rows[j - 1]['stock_lower']) > lower_bound,
            ('stated odd-block stock bound', j),
        )
    require(
        max((row['input_terms'] for row in rows)) == 81273,
        'complete largest input census',
    )
    require(price_lower[v] > Q(106, 10**20), 'stated positive price enclosure')
    require(
        -delta_lower < -Q(16, 10**24), 'strict negative complementary birth coefficient'
    )
    for original in (2**16 - 1, r):
        x, seen = (original, set())
        while x not in (1, 2):
            require(
                x not in seen and len(seen) < 100000,
                ('noncyclic component certificate', original),
            )
            seen.add(x)
            x = (3 * x + 1) // 2 if x & 1 else x // 2
    out['scope'] = (
        'canonical complementary prices on the known ordinary-cycle component, assuming the author-recorded L7829 argument'
    )
    for base in (5, 8, 11, 41, 47, 71):
        z = 256 * base
        sibling, odd_input, _, _ = suppliers(z)
        factor = Q(2 * z - 1, 2 * z) ** 6
        margin = factor * Q(9, 4) - sibling - (1 - factor) * odd_input
        require(
            (margin > 0) == (base in (8, 11, 47, 71)),
            ('scope of birth-only sufficient stock test', base),
        )
    return out
