"""Exact event-driven full-depth selection and the first-exit price bound.

The selector computes each full envelope by the ordinary finite cutoff.
It may fail to terminate on an unknown orbit. A finite run is not a proof
of termination for a fixed hypothetical divergent source.
"""
import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "output"
ASSETS = HERE / "assets"
from .arithmetic import need, step
from .later_exits import full_trace
from .nested_exits import normalized_cost


def certify(x):
    need(x > 0 and isinstance(x, int), 'ordinary positive input')
    y = x
    best, witness, run = -1, 0, 0
    horizon = 13*(x+1).bit_length()
    for j in range(horizon):
        d = ((y+1)&-(y+1)).bit_length()-1
        score = 3*d-2*j
        if score > best:
            best, witness, run = score, j, d
        y = step(y)
    return dict(D=best, witness=witness, depth=run, horizon=horizon)


def select(x, W, max_jumps=20):
    # The bound is only an executable test limit, not a termination assertion.
    y, time, odds = x, 0, 0
    rows = []
    for _ in range(max_jumps+1):
        cert = certify(y)
        row = dict(time=time, value_bits=y.bit_length(), **cert)
        if cert['D'] <= W:
            rows.append(row)
            return dict(time=time, value=str(y), odds=odds, steps=rows)
        jump = cert['witness']+cert['depth']-W//3
        need(jump > 0, 'strict advance')
        row['jump'] = jump
        rows.append(row)
        for _ in range(jump):
            odds += y&1
            y = step(y)
        time += jump
    raise RuntimeError('selector test limit exceeded; no termination claim')


def main():
    # The cutoff and price constants use exact integer certificates.
    need(3**39 < 2**62, '13-bitlength complete envelope cutoff')
    need(5**40 < 2**55*3**24 and 3**24 < 2**39,
         'ordinary reciprocal compression certificates')
    need(2*63**40 > 64**40, 'reciprocal sum constant 512')
    need(F(512, 2**12) == F(1, 8), 'W=1440 gives M=2^480 and sum<1/8')
    need(F(8, 7)*F(61, 1000) < F(1, 10), 'G entrance keeps strict 1/10 cap')
    need(F(8, 7)*F(3**23, 2**37) < F(9, 10), 'H entrance keeps strict 9/10 cap')
    inputs = json.loads((OUT / 'nested_exits.json').read_text())
    out = []
    for fixture in inputs['fixtures']:
        m = int(fixture['companion'])
        values, odds, ds = full_trace(m)
        s = inputs['output_entry_time']
        for W in (12, 1440):
            result = select(values[s], W)
            e = s+result['time']
            expected = next(j for j in range(s, len(values)) if ds[j] <= W)
            need(e == expected, 'finite cutoff jumps find the exact FIRST full-depth exit')
            need(int(result['value']) == values[e], 'same original literal trajectory')
            for a in result['steps']:
                start = s+a['time']
                need(a['D'] == ds[start], 'independent complete-trajectory agreement')
                if 'jump' in a:
                    need(all(ds[j] > W for j in range(start, start+a['jump'])),
                         'every skipped cut is rigorously excluded')
            price_ratio = normalized_cost(values, odds, e)/normalized_cost(values, odds, s)
            if W == 1440:
                need(len(set(values[s:e])) == e-s, 'pre-exit interval has no repetition')
                need(all(v >= 2**480 for v in values[s:e]),
                     'every value before a nontrivial W exit is above M')
                need(price_ratio < F(8, 7), 'first-exit source-cost inflation bound')
            out.append(dict(q=fixture['q'], W=W, entrance_time=s,
                            exit_time=e, inflation=str(price_ratio), **result))
    # Exact control: the ordinary height inequality already fails for 5x+1.
    # 1 -> 3 -> 8 -> 4 -> 2 -> 1 gives D(1)=4 > 3*log2(2)=3.
    controls = dict(quinary_cycle=[1, 3, 8, 4, 2], quinary_D_at_one=4,
                    plus_height_bound_at_one=3,
                    minus_budget='same upper bound on nonrepeating positive segments; no exit supply')
    # A positive 2-adic rational cycle illustrates why the height implication
    # is specific to ordinary integers: 1^d 0^d has depth d at a value <1.
    d = 3000
    rational = F(3**d-2**d, 4**d-3**d)
    need(0 < rational < 1, 'positive rational high-depth cycle')
    num = (rational+1).numerator
    need(((num & -num).bit_length()-1) == d,
         'positive rational can have huge depth at small real size')
    result = dict(fixtures=out, controls=controls,
                  rational_control=dict(word_ones=d, word_zeros=d,
                                        starting_depth=d, minimum_full_D=3*d//5))
    (OUT / 'first_exit.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps([dict(q=a['q'], W=a['W'], delay=a['time'],
                           jumps=len(a['steps'])-1,
                           certified_cuts=[dict(time=z['time'], D=z['D'])
                                           for z in a['steps']]) for a in out], indent=2))


if __name__ == '__main__':
    main()
