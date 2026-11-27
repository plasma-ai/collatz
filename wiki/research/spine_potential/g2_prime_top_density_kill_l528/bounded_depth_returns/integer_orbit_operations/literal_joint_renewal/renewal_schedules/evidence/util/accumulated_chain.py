"""Direct replay of the surviving two-acquisition literal chain, no bank cache."""

from __future__ import annotations
from fractions import Fraction as F

from renewal_support import canonical, lit


def run():
    n = 109777992601182043
    hs, D = lit.complete_history(n)
    desc = dict(
        F=(70, 55, 74, 61, 7),
        O=(57, 57, 66, 57, 1),
        G=(76, 53, 82, 62, 3),
        H=(89, 48, 91, 53, 1),
    )
    rows = {key: canonical(n, 3, value, hs[60]) for key, value in desc.items()}
    lit.need(len({r['ray'] for r in rows.values()}) == 4, 'four distinct original rays')
    deadlines = {
        key: lit.order(r['E'], 2) - lit.order(r['ray'][0], 2) for key, r in rows.items()
    }
    lit.need(
        deadlines == dict(F=72, O=71, G=85, H=93), 'both successive deadlines renewed'
    )
    end = next(z['t'] for z in hs if z['x'] < n)
    lit.need(
        end == 92 and max(d[2] for d in desc.values()) == 91,
        'all donor endpoints before actual floor exit',
    )
    for t in (60, 70, 79, 90, 91):
        lit.need(
            D[t] == 3 * lit.order(hs[t]['x'] + 1, 2),
            'full future pd, no truncated label',
        )

    def price(names, t):
        rr = [canonical(n, 3, desc[k], hs[t]) for k in names]
        return F(rr[0]['price'] * rr[1]['price']) / (rr[0]['Q'] * rr[1]['Q'])

    R60 = price('FO', 60)
    R70 = price('GO', 70)
    stages = []
    for left, right, pair, base in [
        (60, 70, 'GO', R60),
        (70, 79, 'GH', R70),
        (79, 90, 'GH', price('GH', 79)),
    ]:
        trace = [
            dict(
                t=t,
                R=price(pair, t),
                locals=[canonical(n, 3, desc[k], hs[t])['local'] for k in pair],
            )
            for t in range(left, right + 1)
        ]
        J = (trace[-1]['R'] / base) ** 2 * F(hs[left]['x'], hs[right]['x'])
        stages.append(
            dict(
                left=left,
                right=right,
                pair=pair,
                J=J,
                acquisition=trace[0]['R'] / base,
                peak=max(z['R'] for z in trace) / base,
                trace=trace,
            )
        )
    checkpoints = {
        t: (price('GO' if t == 70 else 'GH', t) / R60) ** 2 * F(hs[60]['x'], hs[t]['x'])
        for t in (70, 79, 90, 91)
    }
    lit.need(
        stages[0]['J'] * stages[1]['J'] == checkpoints[79],
        'signed logarithmic charges telescope exactly',
    )
    lit.need(
        stages[0]['J'] * stages[1]['J'] * stages[2]['J'] == checkpoints[90],
        'both acquisitions and the later state decrease paid',
    )
    lit.need(
        stages[1]['J'] > 1
        and checkpoints[79] < 1
        and checkpoints[90] < 1 < checkpoints[91],
        'local repayment fails, accumulated credit survives through90 then actual descent92',
    )
    peak = max(
        stages[0]['peak'],
        stages[1]['peak'] * R70 / R60,
        stages[2]['peak'] * price('GH', 79) / R60,
    )
    return dict(
        n=n,
        descriptors=desc,
        rows=rows,
        deadlines=deadlines,
        R60=R60,
        R70=R70,
        full_pd_cuts={
            t: dict(X=hs[t]['x'], depth=lit.order(hs[t]['x'] + 1, 2))
            for t in (60, 70, 79, 90, 91)
        },
        stages=stages,
        cumulative_J=checkpoints,
        overall_peak_factor=peak,
        floor_exit=end,
    )
