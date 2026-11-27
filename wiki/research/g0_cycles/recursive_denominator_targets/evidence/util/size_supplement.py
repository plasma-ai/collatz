"""Complete divisor-conditioned cell and explicit zero-pulse certificates."""
import json
from math import gcd
from pathlib import Path

from .literal import N, D, F, root, rank, require
from .quotients import describe

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def words(k):
    out = [((),0,0)]
    for _ in range(k):
        out = [(w+(e,),a+e,3*n+2**a) for w,a,n in out for e in (1,2)]
    return out


def generate_cell(k, a, divisors):
    cut = k//2
    left, right = words(cut), words(k-cut)
    sources, counts = set(), {}
    d = 2**a-3**k
    for g in divisors:
        require(d%g == 0, 'modulus divides original full conductor')
        buckets = {}
        for w, aa, n in right:
            buckets.setdefault((aa,n%g),[]).append((w,n))
        found = 0
        for w, aa, n in left:
            residue = (-3**(k-cut)*n*pow(2,-aa,g))%g
            for v, nv in buckets.get((a-aa,residue),[]):
                full = w+v
                nn = 3**len(v)*n+2**aa*nv
                require(nn == N(full) and nn%g == 0, 'split full numerator')
                found += 1
                values, z = [nn], nn
                for e in full[:-1]:
                    z, rem = divmod(3*z+d,2**e)
                    require(rem == 0, 'exact source rotation')
                    values.append(z)
                j = values.index(min(values))
                sources.add(full[j:]+full[:j])
        counts[g] = found
    return sources, counts


def rotations(w, expected_g):
    d, n = D(w), N(w)
    start = n
    for e in w:
        require(gcd(n,d) == expected_g, 'complete rotation gcd')
        n, rem = divmod(3*n+d,2**e)
        require(rem == 0 and n%2, 'exact odd rotation')
    require(n == start, 'rotation closure')


def check_pulse(w,t):
    require(min(t)>0 and max(t)>2 and (len(w),sum(w)) == (len(t),sum(t)), 'literal strict same-cell target')
    h = [1]
    for e,f in zip(w,t):
        h.append(h[-1]+f-e)
    require(h[-1] == 1 and set(h) == {0,1}, 'closed zero-pulse profile')
    s = charge = 0
    for j,e in enumerate(w):
        charge += 3**(len(w)-1-j)*2**s*(2**h[j]-2)
        s += e
    require(charge == 2*(N(t)-N(w)) and charge<0, 'exact negative signed charge')
    d, g = D(w), gcd(N(w),D(w))
    require(d>0 and gcd(N(t),d) == g and rank(t)<rank(w), 'full gcd and original primitive rank')
    rotations(w,g)
    rotations(t,g)
    for m in (2,3):
        ww, tt = w*m,t*m
        multiplier, rem = divmod(D(ww),d)
        require(rem == 0 and N(ww) == multiplier*N(w) and N(tt) == multiplier*N(t), 'complete repeated numerator transport')
        require(gcd(N(tt),D(ww)) == multiplier*g and rank(tt)<rank(ww), 'repeated full gcd and primitive rank')


def check_size_supplement():
    data = json.loads((ASSETS/'size_cell_29.json').read_text())
    k,a = data['cell']
    require((k,a,tuple(data['divisors'])) == (29,46,(39409,44110909)), 'declared finite domain')
    sources, counts = generate_cell(k,a,data['divisors'])
    require(counts == {39409:1276,44110909:0} and len(sources) == 44, 'complete source counts')
    require(all(root(w)==w and gcd(N(w),D(w))==39409 for w in sources), 'primitive complete gcd classes')
    descriptions = {w:describe(w) for w in sources}
    weak = {w for w,z in descriptions.items() if z['passes_size']}
    require(len(weak)==17 and sum(z['passes_strong_size'] for z in descriptions.values())==1, 'weak and strong source sizes')
    retained = {}
    for row in data['targets']:
        w,t = tuple(map(int,row['source'])),tuple(map(int,row['target']))
        require(w not in retained, 'unique source certificate')
        retained[w]=t
        check_pulse(w,t)
    require(set(retained)==weak, 'certificate covers every eligible complete source')
    w,t = tuple(map(int,data['specified_source'])),tuple(map(int,data['specified_target']))
    z = describe(w)
    require((N(w),D(w),z['G'],z['delta']) == (294134303872339,1738366812781,39409,44110909), 'specified complete source')
    require(z['passes_size'] and not z['passes_strong_size'], 'specified source size scope')
    require(N(t)==225992130090323 and rank(w)==(17,17) and rank(t)==(17,15), 'specified target original rank')
    check_pulse(w,t)

    bounded = json.loads((ASSETS/'bounded_word.json').read_text())
    w = sum(((1,1)+(2,)*n for n in bounded['run_twos']),())
    require((len(w),sum(w),rank(w),gcd(N(w),D(w))) == (1277,2024,(747,747),1), 'large source exact data')
    z = describe(w)
    require(z['passes_strong_size'], 'large source strong size')
    require(2369<min(F(v['t']) for v in z['valleys'])<2370 and 15994<min(F(v['h']) for v in z['valleys'])<15995, 'large normalized quotient bounds')
    require(w[2:4]==(2,2), 'large specified replacement site')
    t = w[:2]+(1,3)+w[4:]
    require(rank(t)==(747,746), 'large pulse primitive rank')
    check_pulse(w,t)
