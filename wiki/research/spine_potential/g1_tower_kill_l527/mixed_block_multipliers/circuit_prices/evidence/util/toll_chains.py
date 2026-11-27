"""Exact first tests of repeated head-ratio translation chains.

No candidate word is treated as an infinite integer source.  The output
distinguishes a rational toll identity from a realized native trajectory.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import math

OUT = Path(__file__).resolve().parents[1] / 'output'

def require(value, message):
    if not value:
        raise RuntimeError(message)

def valuation(n, p):
    require(n != 0, "valuation of zero")
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def vq(q, p):
    return valuation(q.numerator, p) - valuation(q.denominator, p)

def compositions(length, budget):
    if not length:
        yield ()
    else:
        for d in range(budget + 1):
            for rest in compositions(length - 1, budget - d):
                yield (d,) + rest

def toll(word):
    result = F(1)
    for d in reversed(word):
        result = 1 + 2 * F(2, 3)**d * result
    return result

def decode_toll(c, length):
    result = []
    for _ in range(length):
        d = vq(c - 1, 2) - 1
        require(d >= 0, "negative decoded depth")
        result.append(d)
        c = (c - 1) / (2 * F(2, 3)**d)
    require(c == 1, "nonterminal toll decoding")
    return tuple(result)

def step(z):
    require(z > 0 and z % 2 == 1, "positive odd shifted even input")
    d = valuation(z + 1, 2) - 1
    return (3**d * (z + 1)) // 2**(d + 1), d

def ratios(n, count):
    # n is a shifted even input, so the original shortcut source is n-1.
    z = n
    zs = [z]
    ys = [F(1)]
    depths = []
    for _ in range(count):
        ys.append(ys[-1] * F(z+1, z))
        z, d = step(z)
        depths.append(d)
        zs.append(z)
    return zs, ys, depths

def rational_ratios(z,count):
    z=F(z);zs=[z];ys=[F(1)];ds=[]
    for _ in range(count):
        require(z>0 and vq(z,2)==0,'positive 2-adic odd rational')
        ys.append(ys[-1]*(z+1)/z)
        d=vq(z+1,2)-1
        require(d>=0,'legal rational next depth')
        z=F(3,2)**d*(z+1)/2
        zs.append(z);ds.append(d)
    return zs,ys,ds

def binomial_trial(N,alpha):
    xs=[97]
    for _ in range(N):
        x=xs[-1];xs.append((3*x+1)//2 if x%2 else x//2)
    h={(0,F(1)):F(1),(1,F(3,2)):F(-1),
       (6,F(9,7)):-alpha,(7,F(27,14)):alpha}
    hz=defaultdict(F)
    for (t,q),c in h.items():
        for i,x in enumerate(xs[:-1]):
            hz[t+i,q*(x+1)]+=c
    hn=sum(c*c for c in h.values())
    gn=sum(c*c for c in hz.values())
    return dict(N=N,alpha=str(alpha),energy=str(hn+gn),
                multiplier_norm=str(hn),product_norm=str(gn),
                last_product_time=max(t for (t,q),c in hz.items() if c))

def main():
    rows = []
    for ell in [2,3,4,5]:
        # Three equal successive lag-ell ratios force theta^2<M for
        # theta>1, and theta<1 otherwise.  Since theta>A=3^(L-ell)/2^L,
        # this finite exact cutoff covers both orientations.
        cap = 2**ell-1
        limit = ell
        while 3**(2*(limit-ell)) < cap*2**(2*limit):
            limit += 1
        limit -= 1
        budget = limit-ell
        words = list(compositions(ell - 1, budget))
        data = {toll(w): w for w in words}
        require(len(data) == len(words), "toll word injectivity")
        require(all(decode_toll(c, ell-1) == w for c,w in data.items()),
                "exact recursive toll decoder")
        vals = sorted(data)
        triples = []
        for i, a in enumerate(vals):
            for b in vals[i+1:]:
                c = b*b/a
                if c in data:
                    triples.append(dict(values=list(map(str,(a,b,c))),
                                        words=[data[a],data[b],data[c]]))
        native_trials = []
        native_chains = []
        for triple in triples:
            cs=list(map(F,triple['values']))
            ws=list(triple['words'])
            for cword,words0 in [(cs,ws),(list(reversed(cs)),list(reversed(ws)))]:
                theta=cword[1]/cword[0]
                for length in range(ell,limit+1):
                    if any(sum(w)>length-ell for w in words0):
                        continue
                    slope=F(3**(length-ell),2**length)
                    ratio=theta/slope
                    if ratio<=1:
                        continue
                    z=cword[0]/(ratio-1)
                    valid_integer=z.denominator==1 and z.numerator%2==1
                    row=dict(words=words0,length=length,theta=str(theta),
                             ratio=str(ratio),z=str(z),positive_odd_integer=valid_integer)
                    zq,yq,dq=rational_ratios(z,3*ell)
                    row['rational_ratios']=[str(yq[(i+1)*ell]/yq[i*ell]) for i in range(3)]
                    row['rational_depths']=dq
                    row['rational_three_chain']=all(yq[(i+1)*ell]/yq[i*ell]==ratio for i in range(3))
                    if valid_integer:
                        zs,ys,dd=ratios(z.numerator,3*ell)
                        row['actual_ratios']=[str(ys[(i+1)*ell]/ys[i*ell]) for i in range(3)]
                        if all(ys[(i+1)*ell]/ys[i*ell]==ratio for i in range(3)):
                            native_chains.append(row)
                    native_trials.append(row)
        rows.append(dict(lag=ell,time_length_bound=limit,total_depth_bound=budget,
                         words=len(words),gp_triples=triples,
                         native_trials=native_trials,native_chains=native_chains))
        require(not native_chains,'no three-edge native nonperiodic chain in the proved finite lag range')
        print('lag',ell,'words',len(words),'GP triples',len(triples),flush=True)
        if triples:
            print(json.dumps(triples[:5]),flush=True)
        print('native trials',len(native_trials),'native chains',len(native_chains),flush=True)
    # Arbitrarily many separate native lag-two realizers, with fixed ratio.
    families = []
    for k in range(1,5):
        q = 2**(2*3**k)-1
        candidates = []
        for d in range(k+2):
            z = q*toll((d,))
            require(z.denominator == 1 and z.numerator % 2 == 1,
                    'integral lag-two candidate')
            zs, ys, depths = ratios(z.numerator,2)
            require(depths[0] == d and ys[2] == F(q+1,q),
                    'actual finite lag-two ratio')
            candidates.append(dict(d=d,z=str(z),next_z=str(zs[1]),
                                   ratio=str(ys[2]),source=str(z-1)))
        families.append(dict(k=k,q=str(q),candidates=candidates))
    # The same-source native collision from the original source 97 occurs
    # at shifted even inputs 147 and 189 in the same head orbit.
    zs,ys,depths=ratios(147,8)
    require(zs[2]==189 and ys[2]/ys[0]==ys[4]/ys[2]==F(64,63),
            'same-source lag-two collision')
    require(ys[6]/ys[4] != F(64,63), 'third edge does not continue')
    require([len(row['gp_triples']) for row in rows]==[0,0,1,0],
            'entire bounded word classification')
    before=binomial_trial(9,F(1,10))
    after=binomial_trial(14,F(1,6))
    inherited=binomial_trial(14,F(1,10))
    require([F(binomial_trial(N,F(0))['energy']) for N in [9,14]]==[10,12],
            'scalar Gram diagonals')
    require([F(binomial_trial(N,F(1))['energy']) for N in [9,14]]==[18,20],
            'scalar Gram cross entries and exact optima')
    require(F(before['energy'])==F(99,10) and F(after['energy'])==F(35,3),
            'two-edge binomial complete price')
    require(F(after['energy'])-F(before['energy'])==F(53,30),
            'two-edge binomial full return remains positive')
    out=dict(searches=rows,separate_source_families=families,
             native_collision=dict(zs=zs,depths=depths,
                                   pair_ratios=[str(ys[i+2]/ys[i]) for i in [0,2,4]]),
             binomial=dict(before=before,after=after,inherited=inherited))
    (OUT/'toll_chains.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__ == '__main__':
    main()
