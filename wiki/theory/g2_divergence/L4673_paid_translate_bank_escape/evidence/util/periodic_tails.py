"""Exact rational and positive-prefix tests of an expanded fixed source bank."""

from support import require, OUTPUT, ASSETS
from fractions import Fraction as F
from pathlib import Path
import itertools
import json
import sys
from core import T, d, D, E, seed, depthword, Jless
from families import inverse_word, orbit_cycle, lift, FILTERS, pair

PREFIX = (4, 2, 3, 2, 4)
BANK = FILTERS + [('43_minus330', F(43, 64), F(-1325, 4), 0)]


def cycle_source(w):
    z = F(E(w), 2 ** len(w) - 3 ** sum(w))
    start = z - 1
    x = start
    for bit in w:
        require(
            x.denominator % 2 == 1 and x.numerator % 2 == bit,
            'literal rational input cycle',
        )
        x = (3 * x + 1) / 2 if bit else x / 2
    require(x == start, 'rational input cycle closes')
    return start


def shadow_states(nstar, a, b, length):
    x, y, de, bt = (nstar, a * (nstar + 1) + b - 1, 0, b)
    trace = []
    for t in range(length + 1):
        require(y + 1 == a * F(3) ** de * (x + 1) + bt, 'periodic_tails: check 26')
        trace.append(dict(t=t, delta=de, b=str(bt), x=str(x), y=str(y)))
        ex, ey = (x.numerator % 2, y.numerator % 2)
        an = a * F(3) ** (de + ey - ex)
        bt = (F(3) ** ey * bt + 1 - ey - an * (1 - ex)) / 2
        x = (3 * x + 1) / 2 if ex else x / 2
        y = (3 * y + 1) / 2 if ey else y / 2
        de += ey - ex
    return trace


def main():
    prefix = depthword([(dd, 1) for dd in PREFIX])
    results = []
    first_break = None
    periods = [(3,), (2,), (4,), (2, 3), (2, 4), (3, 4), (2, 2, 3), (3, 3, 4)]
    for ds in periods:
        w = depthword([(dd, 1) for dd in ds])
        fixed = cycle_source(w)
        nstar = inverse_word(fixed, prefix)
        row = dict(period=ds, fixed=str(fixed), nstar=str(nstar), sources=[])
        input_density = F(sum(w), len(w))
        all_escape = True
        for name, a, b, shift in BANK:
            ys = a * (nstar + 1) + b - 1
            cyc = orbit_cycle(ys, limit=6000)
            if cyc is None:
                row['sources'].append(dict(name=name, unresolved=True))
                all_escape = False
                continue
            pre, pb, vals, bits = cyc
            rho = F(sum(bits), len(bits))
            row['sources'].append(
                dict(
                    name=name,
                    transient=len(pre),
                    cycle=[str(v) for v in vals],
                    bits=''.join(map(str, bits)),
                    rho=str(rho),
                    delta_rate=str(rho - input_density),
                )
            )
            if rho == input_density:
                all_escape = False
        if all_escape and first_break is None:
            first_break = row
        results.append(row)
        print(
            ds,
            [
                (s['name'], s.get('rho'), s.get('delta_rate'), s.get('transient'))
                for s in row['sources']
            ],
        )
    nstar = inverse_word(cycle_source([1, 1, 1, 0]), prefix)
    trace = shadow_states(nstar, F(43, 64), F(-1325, 4), 64)
    for t in range(40, 61):
        require(trace[t]['delta'] == trace[t + 4]['delta'], 'periodic_tails: check 75')
        require(trace[t]['b'] == trace[t + 4]['b'], 'periodic_tails: check 76')
    fixtures = []
    for rr in (12, 32, 80, 160):
        w = prefix + [1, 1, 1, 0] * rr
        for mod3 in (0, 1):
            n = lift(w, mod3)
            p = pair(n, F(43, 64), F(-1325, 4), len(w) - 6)
            require(
                p['depth_m'] == 5 and p['original_J_floor'], 'periodic_tails: check 83'
            )
            fixtures.append(dict(r=rr, mod3=mod3, case=p))
    result = dict(
        periods=results,
        first_break=first_break,
        survivor_trace=trace,
        fixtures=fixtures,
    )
    (OUTPUT / 'periodic_tails.json').write_text(json.dumps(result, indent=2) + '\n')
    print('survivor', trace[40:44])
    print('first break', None if first_break is None else first_break['period'])


if __name__ == '__main__':
    main()
