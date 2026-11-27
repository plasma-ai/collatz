"""Exact author replay of retained cyclic-return mathematics.

Uses no discovery producer. This is not independent review.
"""

from .support import require
from .return_inputs import load_asset
from fractions import Fraction as F
def v2(n):
    require(n != 0, 'nonzero valuation input')
    return (abs(n) & -abs(n)).bit_length() - 1
def replay(A, C, word):
    for e in word:
        require(e % 3 == 1 and A % 2**e == 0 and (3*C+5) % 2**e == 0, 'allowed row divides the whole cylinder')
        A, C = 3*A // 2**e, (3*C+5) // 2**e
        require(A % 2 == 0 and C % 2 == 1, 'row exponent is exact on the whole cylinder')
    return A, C
CERT = {tuple(r['state']) for r in load_asset('pair_level_five_subset.json')}
def terminal(l, a):
    return l > 0 and (21*a == 5*(8**l-1) or (a == 0 and l % 2 == 1))
def strips(l, a):
    out = [(l, a)]
    while l >= 2 and (a-15) % 64 == 0:
        l, a = l-2, (a-15)//64
        out.append((l, a))
    return out
def sync_signature(SP, SQ):
    """SP,SQ physical forms (A,C) of the two paths at equal clock; returns (l,a,low_index)."""
    (AP, CP), (AQ, CQ) = SP, SQ
    if AQ >= AP:
        lo, hi, low = SP, SQ, 0
    else:
        lo, hi, low = SQ, SP, 1
    ratio, l = F(hi[0], lo[0]), 0
    while ratio > 1:
        ratio /= 8; l += 1
    require(ratio == 1, 'slope ratio is a power of eight')
    num = 8**l*(lo[1]+5) - (hi[1]+5)
    require(num % 14 == 0, 'integral offset')
    return l, num // 14, low
def check_cover(state, leaves, allowed_targets):
    l, a = state
    require(sum(F(1, 2**z['bits']) for z in leaves) == 1, 'complete dyadic partition')
    for j, z in enumerate(leaves):
        r, b = z['residue'], z['bits']
        require(0 <= r < 2**b, 'canonical residue')
        for y in leaves[:j]:
            require((r - y['residue']) % 2**min(b, y['bits']) != 0, 'disjoint cylinders')
    edges = []
    for z in leaves:
        r, b = z['residue'], z['bits']
        starts = [(14*2**b, 14*r-5), (14*8**l*2**b, 14*(8**l*r-a)-5)]
        if z['kind'] == 'reject':
            A, C = replay(*starts[z['path']], z['word'])
            e = v2(3*C+5)
            require(e == z['valuation'] and e < v2(A) and e % 3 != 1, 'forced forbidden valuation')
            continue
        k = z['step']
        require(k > 0 and len(z['words'][0]) == len(z['words'][1]) == k, 'equal clock')
        SP, SQ = [replay(*s, w) for s, w in zip(starts, z['words'])]
        if z['kind'] == 'merge':
            require(SP == SQ, 'coalescence'); continue
        ll, aa, low = sync_signature(SP, SQ)
        chain = strips(ll, aa)
        if z['kind'] in ('known', 'terminal'):
            require(any(s in CERT or terminal(*s) for s in chain), 'exit to a certified signature or terminal')
            continue
        require(z['kind'] == 'edge', 'leaf kind')
        tg = tuple(z['target'])
        require(tg in chain and tg in allowed_targets, 'edge reaches a registered class through sibling strips')
        # low coordinate at the target as an affine map of the source low coordinate u=r+2^b s
        lowA, lowC = (SP, SQ)[low]
        alpha = F(lowA, 14*2**b); beta = F(lowC+5, 14) - alpha*r
        edges.append(dict(src=state, tgt=tg, alpha=alpha, beta=beta, r=r, b=b, step=k))
    return edges
def main():
    data = load_asset('forced_return_covers.json')
    n = 0
    for f in data['funnels']:
        st, nx = tuple(f['state']), tuple(f['next'])
        edges = check_cover(st, f['leaves'], {nx})
        require(len(edges) >= 1 and all(e['tgt'] == nx for e in edges), 'single forced successor class')
        n += 1
    print('funnel steps verified:', n)
    comp = {tuple(c['state']) for c in data['component']}
    W = {(1, -56): F(1), (2, -88): F(4)}
    allE = []
    for c in data['component']:
        allE += check_cover(tuple(c['state']), c['leaves'], comp)
    for e in allE:
        l, a = e['src']
        u = e['r']
        while u < 1 or 8**l*u - a < 1: u += 2**e['b']
        slope = W[e['tgt']]*e['alpha'] - W[e['src']]
        gain = W[e['tgt']]*(e['alpha']*u + e['beta']) - W[e['src']]*u
        require(slope > 0 and gain > 0, 'weighted potential strictly increases on the whole edge domain')
        require((W[e['tgt']]*(e['alpha']*u + e['beta'])).denominator == 1, 'potential values are integers')
        print('component edge', e['src'], '->', e['tgt'], 'rows', e['step'], 'map', e['alpha'], e['beta'], 'potential slope', slope)
    print('component edges verified:', len(allE))
    # low-sibling identity: F(64v-15)=F(v) with exponent +6, for the exact row formula
    for v in range(1, 2000):
        s1, s2 = 21*v-5, 21*(64*v-15)-5
        require(s2 == 64*s1, 'sibling numerator identity')
        e1, e2 = 1+v2(s1), 1+v2(s2)
        f1 = (3*F(v) + F(5*(2**(e1-1)-1), 7))/2**e1
        f2 = (3*F(64*v-15) + F(5*(2**(e2-1)-1), 7))/2**e2
        require(e2 == e1+6 and f1 == f2, 'low-sibling replacement keeps the successor')
    print('low-sibling identity verified on v<2000 (it is the algebraic identity 21(64v-15)-5=64(21v-5))')
