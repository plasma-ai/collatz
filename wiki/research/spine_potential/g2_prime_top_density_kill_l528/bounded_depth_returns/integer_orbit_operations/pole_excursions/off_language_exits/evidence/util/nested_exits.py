"""A second forced pole burst after the paid depth-four G candidate.

All examples use the original B/103 entrance and one ordinary companion.
Full D is computed from complete convergent futures, never a truncated word.
The rational shadow specifies cylinders; it is not an ordinary orbit.
"""
import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "output"
ASSETS = HERE / "assets"
from .arithmetic import data, envelope_profile, need, residue, step
from .half_phase import min_product, shadow
from .guarded_departure import A, ALPHA, B, EI, EO, GAMMA, G, MU, P0, Q
from .later_exits import full_trace


def normalized_cost(values, odds, t):
    return F((values[t]+1)*2**t, 3**odds[t])


def main():
    # The old candidate was s+3*r+1. Fix r=16 and place its shadow at
    # b=-689, a depth-four negative integer which subsequently reaches -1.
    r, b = 16, -689
    old_delay = 3*r+1
    root = F(-253, 27)+F(1648, 243)*F(2, 3)**(3*r-2)*(b+1)
    inp = shadow(root)
    out = shadow(-17+ALPHA*(root+17))
    bs = shadow(b)
    need(inp['cycle'] == '011' and len(inp['pre']) == 79,
         'input enters the negative -10 cycle after 79 steps')
    need(out['cycle'] == '1' and len(out['pre']) == 79,
         'output enters the negative pole after 79 steps')
    li, oi, ci = data(inp['pre'])
    lo, oo, co = data(out['pre'])
    bridge = F(3**12, 206)
    need((li, oi, lo, oo) == (79, 52, 79, 59), 'exact bridge lengths and weights')
    need(ALPHA*F(3**oo, 2**lo) == bridge*F(3**oi, 2**li),
         'whole affine bridge leading coefficient')
    need(F(3**oo*629, 206*2**lo)+F(co, 2**lo)+1
         == bridge*(F(ci, 2**li)+10), 'whole affine bridge constant coefficient')
    need(len(bs['pre']) == 30 and bs['cycle'] == '1', 'second pole itinerary')
    need(inp['pre'].startswith('10110'+'101'*r+'11111'),
         'the old candidate family, including its five terminal ones')
    y = -17+ALPHA*(root+17)
    for bit in out['pre'][:old_delay]:
        need(y.numerator%2 == int(bit), 'rational output parity')
        y = (3*y+1)/2 if bit == '1' else y/2
    need(y == b, 'exact old depth-four candidate shadow')
    need(min_product(inp['pre']+inp['cycle']) == F(81, 128),
         'the original padding still pays the whole new transient')
    need(envelope_profile(inp['pre']+inp['cycle']*2)[0] == 3,
         'fixed transient and two cycles have entrance envelope three')
    for q in (1, 2, 3, 4):
        need(envelope_profile(inp['pre']+inp['cycle']*q+'11111')[0] == 3,
             'the short terminal-guard edge cases also have envelope three')
    pre = B+'11110111000'*65+EI+'11110111000'*12
    t, s = len(pre), len(pre)-Q
    py = F(3**(7*77+43), 2**s)
    need(py > 1, 'entry output multiplier')
    need(P0*MU**77*F(3**40, 2**70)*F(81, 128) > 1,
         'all input prefix multipliers remain paid')
    deposit, p = F(0), F(1)
    for bit in out['pre']:
        if bit == '0':
            deposit += 1/p
        p *= F(3 if bit == '1' else 1, 2)
    need(deposit < F(701, 100), 'second transient costs less than 7.01/Py')
    need(16*(ALPHA-1)+deposit < 10, 'whole offset and deposit below 10/Py')
    rows = []
    for q in (32, 64, 128, 256):
        tail = inp['pre']+inp['cycle']*q+'11111'
        word = pre+tail
        base, unit = residue(word), 1 << len(word)
        lift = (6-base)*pow(unit, -1, 103)%103
        lift = lift or 103
        n = base+lift*unit
        need(n%103 == 6 and min_product(word) >= 1,
             'original odd-prime guard and full prefix payment')
        xs, xo, xd = full_trace(n)
        m = A(xs[Q])
        ys, yo, yd = full_trace(m)
        need(0 < m < n and ys[s] == G(xs[t]), 'one original smaller companion')
        need(xd[t] == 3 and envelope_profile(tail)[0] == 3,
             'full input pd envelope is three')
        agreement = (xs[t]-root).numerator
        v2 = ((agreement & -agreement).bit_length()-1)
        need(v2 == 79+3*q, 'exact input-shadow precision')
        pole, old_exit = s+79, s+old_delay
        second_depth = ((ys[pole]+1)&-(ys[pole]+1)).bit_length()-1
        need(second_depth == 3*q-1, 'exact second odd-run length')
        need(((ys[old_exit]+1)&-(ys[old_exit]+1)).bit_length()-1 == 4,
             'old candidate retains present depth four')
        three_part, v3 = ys[old_exit]+1, 0
        while three_part%3 == 0:
            three_part //= 3
            v3 += 1
        need(v3 == 48, 'actual candidate retains its exact ternary valuation')
        need(yd[old_exit] >= 9*q-63, 'unbounded full depth at the old candidate')
        Kx, Ky = normalized_cost(xs, xo, t), normalized_cost(ys, yo, s)
        Kpole = normalized_cost(ys, yo, pole)
        need(Ky == GAMMA*Kx+16*(ALPHA-1)/py, 'original completion identity')
        need(Kpole == Ky+deposit/py, 'entire second-burst transient is charged')
        need(Kpole/Kx < F(1, 10), 'the same original strict cap survives')
        for h in range(q):
            xx, yy = xs[t+79+3*h], ys[s+79+3*h]
            need(206*(yy+1) == 3**(12+h)*(xx+10),
                 'actual unbounded-slope 011/111 paired blocks')
        for h in (0, q-1):
            ti, si = t+79+3*h, s+79+3*h
            pxi = F(3**xo[ti], 2**ti)
            need(normalized_cost(ys, yo, si)
                 == GAMMA*normalized_cost(xs, xo, ti)+9*GAMMA/pxi,
                 'whole original cost at the unbounded-slope states')
        new_candidate = pole+second_depth-4
        need(normalized_cost(ys, yo, new_candidate) == Kpole,
             'the second odd run adds no cost')
        first_exit = next(e for e in range(s, len(ys)) if yd[e] <= 12)
        first_cost = normalized_cost(ys, yo, first_exit)
        need(first_cost/Kx < F(1, 10), 'actual full-depth exit is still paid')
        rows.append(dict(q=q, source=str(n), companion=str(m), word=word,
                         input_D=xd[t], entrance_D=yd[s], old_candidate_time=old_exit,
                         old_candidate_D=yd[old_exit], second_pole_time=pole,
                         second_depth=second_depth, proved_old_lower_bound=9*q-63,
                         new_candidate_time=new_candidate,
                         new_candidate_D=yd[new_candidate],
                         first_full_exit=first_exit, exit_delay=first_exit-s,
                         exit_D=yd[first_exit], exit_bits=ys[first_exit].bit_length(),
                         original_price_ratio=str(first_cost/Kx),
                         input_steps=len(xs)-1, output_steps=len(ys)-1))
    result = dict(input_shadow=str(root), candidate_shadow=b,
                  input_shadow_itinerary=inp, output_shadow_itinerary=out,
                  candidate_shadow_itinerary=bs, old_delay=old_delay,
                  entry_time=t, output_entry_time=s,
                  bridge_slope=str(bridge), input_bridge_weight=oi,
                  output_bridge_weight=oo, candidate_ternary_valuation=48,
                  original_coefficient=str(GAMMA), extra_deposit=str(deposit),
                  fixtures=rows)
    (OUT / 'nested_exits.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(dict(input_shadow=str(root), extra_deposit=str(deposit),
                         rows=[{k:v for k,v in a.items()
                                if k not in ('source', 'companion', 'word',
                                             'original_price_ratio')}
                               for a in rows]), indent=2))


if __name__ == '__main__':
    main()
