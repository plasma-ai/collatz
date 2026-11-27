"""Literal zero-tail lifts; variable later clocks, never an infinite construction.

Each integer is fixed throughout its own completed orbit. The list of integers
is only a first test of the proposed repair of the frozen-clock failure.
"""

from fractions import Fraction
from .recurrence_scope import orbit, order, require, step
from .recurrence_helpers import envelope
from .recurrence_fixture import prefix


def carry_pair(n, j, length, q=3, c=1):
    """Reconstruct both lag-j prefixes by shared original binary increments."""
    rem = n % 2**j
    initial = prefix(rem, j, q, c)
    r, x, y = (rem, initial['x'], 0)
    ox, oy = (initial['O'], 0)
    records = []
    for t in range(j, length):
        eps = n >> t & 1
        ex, ey = (x + eps & 1, y + eps & 1)
        require(ex ^ ey == x - y & 1, ('shared-bit parity', t))
        x = (q**ex * (x + eps * q**ox) + c * ex) // 2
        y = (q**ey * (y + eps * q**oy) + c * ey) // 2
        ox, oy = (ox + ex, oy + ey)
        r += eps * 2**t
        if t + 1 >= n.bit_length():
            require(r == n, ('source changed after its last bit', t))
        records.append(dict(t=t + 1, bit=eps, x=x, y=y, odd_x=ox, odd_y=oy))
    want_x, want_y = (prefix(n, length, q, c), prefix(n >> j, length - j, q, c))
    require(
        (x, y, ox, oy) == (want_x['x'], want_y['x'], want_x['O'], want_y['O']),
        'joint source carry does not recover literal orbits',
    )
    return records


def run():
    n0, j, frozen = (270271, 5, 146)
    a, b = (Fraction(1, 768), Fraction(-43699, 768))
    rows, all_hits, all_coefficients = ([], [], [])
    for k in range(256):
        n, m = (n0 + 2**frozen * k, (n0 >> j) + 2 ** (frozen - j) * k)
        require(m == n >> j and order(m) < order(n), ('unpaid', k))
        xs, complete_x = orbit(n)
        ys, complete_y = orbit(m)
        require(complete_x and complete_y, ('unfinished future', k))
        loss = next((t for t, x in enumerate(xs) if order(x) < order(n)))
        out_index = {y: s for s, y in enumerate(ys)}
        cycle_start = out_index[step(ys[-1])]
        cycle_period = len(ys) - cycle_start
        ox, oy = ([0], [0])
        for x in xs:
            ox.append(ox[-1] + (x & 1))
        for y in ys:
            oy.append(oy[-1] + (y & 1))
        hits, coefficients = ([], [])
        for t in range(n.bit_length() + 1, loss):
            x = xs[t]
            numerator = x - 43699
            if numerator > 0 and numerator % 768 == 0:
                y = numerator // 768
                if y in out_index:
                    s = out_index[y]
                    if s <= m.bit_length() and s >= cycle_start:
                        s += ((m.bit_length() - s) // cycle_period + 1) * cycle_period
                    if s > m.bit_length():
                        event = dict(
                            k=k, t=t, s=s, x=x, y=y, D_x=envelope(x), D_y=envelope(y)
                        )
                        hits.append(event)
                        all_hits.append(event)
            s = t + 3
            yp = prefix(m, s)
            if yp['O'] == ox[t] - 1:
                event = dict(
                    k=k,
                    t=t,
                    s=s,
                    x=x,
                    y=yp['x'],
                    b=str(Fraction(yp['x']) - a * x),
                    D_y=envelope(yp['x']),
                )
                coefficients.append(event)
                all_coefficients.append(event)
        rows.append(
            dict(
                k=k,
                n=n,
                m=m,
                B=n.bit_length(),
                stable_loss=loss,
                cuts=max(0, loss - n.bit_length() - 1),
                input_repeat=len(xs),
                output_repeat=len(ys),
                hits=hits,
                canonical_coefficient_returns=coefficients,
            )
        )
    joint = carry_pair(n0, j, 180)
    require(
        all((r['bit'] == 0 for r in joint if r['t'] > n0.bit_length())),
        'nonzero source tail',
    )
    seed = next((e for e in all_hits if e['k'] == 0))
    require((seed['t'], seed['s']) == (146, 65), ('seed missing', seed))
    report = dict(
        frozen_input_prefix=frozen,
        sample_count=len(rows),
        eligible_pairs=sum((r['cuts'] > 0 for r in rows)),
        total_cuts=sum((r['cuts'] for r in rows)),
        hits=all_hits,
        canonical_coefficient_returns=all_coefficients,
        source_pair_carry=joint,
        rows=rows,
    )
    return report
