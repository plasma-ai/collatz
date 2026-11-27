"""Literal target-8/9 pulses, arbitrary-prefix cone bounds, and a unit repair.

The retained parameters determine the complete positive original source and
its O^a E^b prefix. Only five states are materialized; the full prefix is proved
algebraically. Full-pd labels use the complete ordinary suffix, not a cutoff.
"""

import json
from fractions import Fraction as Q
from .common import output_path

from .multijump_test import need, orbit
from .multithreshold_test import columns, full, rational_level


def exponent_for(x, a):
    b = 0 if x % 3 == 2 else 1
    for k in range(1, a):
        step = 2 * 3**(k-1)
        candidates = [b+j*step for j in range(3)
                      if (pow(2, b+j*step, 3**(k+1))*x+1) % 3**(k+1) == 0]
        need(len(candidates) == 1, 'unique lift in the primitive binary power class')
        b = candidates[0]
    need(b >= 1, 'nonempty literal even prefix')
    return b


def case(ell, a):
    q = 3**ell
    x = 14*q-2
    b = exponent_for(x, a)
    u, rem = divmod((1 << b)*x+1, 3**a)
    need(rem == 0 and u > 0 and u % 2 == 1, 'literal positive odd part')
    seed = (1 << a)*u-1
    t = a+b
    need((3**a*u-1) == (1 << b)*x, 'complete odd-run endpoint')
    xs = {t-1: 2*x, t: x}
    counts = {t-1: a, t: a}
    for j in range(t, t+3):
        bit = xs[j] % 2
        xs[j+1] = (3*xs[j]+1)//2 if bit else xs[j]//2
        counts[j+1] = counts[j]+bit
    z = {j: value+1 for j, value in xs.items()}
    ps = {j: 3**counts[j] for j in xs}
    es = {j: (1 << j)*z[j]-ps[j]*(seed+1) for j in xs}
    need(es[t] == (1 << t)-(1 << a), 'entire original carry is charged')
    need(all(v >= 0 for v in es.values()), 'positive ternary shifted carries')
    palette = [1, 5, 7]
    data = {}
    for threshold in palette:
        levels = {j: rational_level(Q(z[j]), threshold) for j in xs}
        data[threshold] = dict(seed=seed, z=z, P=ps, E=es, a=levels,
                               Op={j: counts[j]-levels[j] for j in xs})
    rows = [columns(data, palette, t, s) for s in range(4)]
    need(all(r is not None for r in rows), 'complete original coefficient rows exist')
    g8 = [1, -12, 3, 0, -4, 3, 0]
    g9 = [-2, -2, 3, 0, 0, 3, -1]
    repair = [0, -10, 0, -1, 0, 11, 0]
    w8 = [full(r, g8, seed+1) for r in rows]
    w9 = [full(r, g9, seed+1) for r in rows[:2]]
    wr = [full(r, repair, seed+1) for r in rows]
    need([r['value'] for r in w8] == [0, 0, 0, -8], 'target eight has its actual chronological first firing')
    need([r['value'] for r in w9] == [0, 9], 'target nine has its actual chronological first firing')
    need([r['value'] for r in wr] == [0, 0, 0, 1], 'source correction gives an actual unit firing')
    need(int(w8[-1]['pair'][0]) == -562*3**(a-ell), 'exact eight-pulse original slope')
    need(int(w9[-1]['pair'][0]) == 362*3**(a-ell-1), 'exact nine-pulse original slope')
    need(Q(w8[-1]['quality']) < Q(64, 273), 'prefix-independent negative eight-pulse surplus')
    need(Q(w9[-1]['quality']) < Q(54, 623), 'prefix-independent negative nine-pulse surplus')
    expected = [3**(a-ell), ((1 << t)+es[t])//q]
    need(list(map(int, wr[-1]['primitive'])) == expected,
         'unit correction is exactly the canonical positive completion pair')
    exact_quality = Q((1 << (t+1))*q, 3**a+es[t]+(1 << t))
    need(Q(wr[-1]['quality']) == exact_quality, 'complete corrected height, content and odd decoder')
    need(wr[-1]['odd_decoder'] == '7', 'constant odd decoder remains')
    suffix = orbit(x, 'self', 1)
    pd = suffix['D'][0] == 0
    return dict(ell=ell, odd_prefix=a, even_prefix=b, original_source_bits=seed.bit_length(),
                original_source_formula='2^a*(2^b*(14*3^ell-2)+1)/3^a-1',
                selected_clock=t, selected_state=x, full_selected_D=suffix['D'][0],
                both_selected_cuts_full_pd=pd,
                raw_prefix8=[r['value'] for r in w8], raw_prefix9=[r['value'] for r in w9],
                repaired_prefix=[r['value'] for r in wr],
                surplus8_bounds=w8[-1]['surplus_bounds'], surplus9_bounds=w9[-1]['surplus_bounds'],
                repaired_surplus_bounds=wr[-1]['surplus_bounds'], repaired_height_bits=int(wr[-1]['height']).bit_length(),
                repaired_precision=wr[-1]['precision'], repaired_decoder=wr[-1]['odd_decoder'])


def main():
    # Large integers are generated only from the retained exact parameters.
    import sys
    sys.set_int_max_str_digits(0)
    need(2*((3*5-1)//2+1)-3*(5+1) == -2,
         'the signed control has a negative shifted carry')
    need(2*((5*1+1)//2+1)-5*(1+1) == -2,
         'the quinary control has a negative shifted carry')
    cases = [case(ell, ell+extra) for ell in range(2, 9) for extra in (2, 3)]
    summary = dict(cases=len(cases), both_full_pd=sum(c['both_selected_cuts_full_pd'] for c in cases),
                   bounds=dict(target8='64/273', target9='54/623'),
                   scope='exact all-prefix bounds proved separately; these finite literal sources all converge')
    output_path(__file__).write_text(json.dumps(dict(summary=summary, cases=cases), indent=2)+'\n')
    print(json.dumps(dict(summary=summary,
                          full_pd_cases=[c for c in cases if c['both_selected_cuts_full_pd']]), indent=2))


if __name__ == '__main__':
    main()
