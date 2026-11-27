"""Exact finite modular constructor; source words only, no target input.

The modulus is gcd(D,rho) for a minimal native source, and is the full D
on an ordinary source. A finite pass is not a uniform coverage theorem.
"""
from pathlib import Path
from math import gcd
import json
from triple_spans import source,charge,require,fixtures

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def solve(word,g=3,include_bits=False):
    word,xs,c,d=source(word,g)
    require(d>0 and c>0,'positive inverse domain')
    modulus=d//c
    require(modulus<=2000000,'explicit memory limit on exact modulus')
    k=len(word)
    a=0
    weights=[]
    for i,e in enumerate(word):
        weights.append((pow(g,k-1-i,modulus)*pow(2,a,modulus))%modulus)
        a+=e
    mask=(1<<modulus)-1
    def shift(bits,amount):
        amount%=modulus
        return bits if not amount else ((bits<<amount)&mask)|(bits>>(modulus-amount))
    states={(1,False):1<<weights[0]}
    layers=[states]
    for i in range(1,k):
        new={}
        for (previous,zero),bits in states.items():
            for bit in (0,1):
                if word[i-1]+bit-previous<1:
                    continue
                key=(bit,zero or bit==0)
                new[key]=new.get(key,0)|shift(bits,weights[i] if bit else 0)
        states=new
        layers.append(states)
    finals=[key for key,bits in states.items() if key[1] and bits&1 and word[-1]+1-key[0]>=1]
    out={'word':word,'multiplier':g,'forcing':c,'modulus':modulus,'determinant':d,
         'source_minimum':min(xs),'reachable_counts':[
             {f'{bit}:{int(zero)}':bits.bit_count() for (bit,zero),bits in layer.items()}
             for layer in layers]}
    if include_bits:
        out['_final_sets']=states
    if not finals:
        return {**out,'outcome':'no_binary_profile'}
    bit,zero=finals[0]
    residue=0
    hs=[0]*k
    for i in range(k-1,0,-1):
        hs[i]=bit
        prior=(residue-(weights[i] if bit else 0))%modulus
        candidates=[(p,z) for (p,z),bits in layers[i-1].items()
                    if (z or bit==0)==zero and word[i-1]+bit-p>=1 and (bits>>prior)&1]
        require(bool(candidates),'exact predecessor')
        bit,zero=candidates[0]
        residue=prior
    hs[0]=bit
    require(bit==1 and not zero and residue==weights[0],'anchored predecessor')
    require(0 in hs and sum(w*h for w,h in zip(weights,hs))%modulus==0,'proper native profile')
    rho,a=0,0
    for e,h in zip(word,hs):
        rho=g*rho+(1<<a)*h
        a+=e
    require(c*rho%d==0,'full determinant payment')
    u=[c*rho//d]
    for e,h in zip(word,hs):
        num=g*u[-1]+c*h
        require(num%(1<<e)==0,'integer carry')
        u.append(num>>e)
    require(u.pop()==u[0],'carry closure')
    nums=[x+v for x,v in zip(xs,u)]
    require(all(n%(1<<h)==0 for n,h in zip(nums,hs)),'dyadic literal admission')
    ys=[n>>h for n,h in zip(nums,hs)]
    f=[e+hs[(i+1)%k]-hs[i] for i,e in enumerate(word)]
    require(min(f)>=1 and all(y>0 and y%2 for y in ys),'positive odd target')
    require(charge(f,ys,g)==[c]*k,'literal rows')
    require(0<u[0]<xs[0] and ys[0]<xs[0],'strict anchored minimum')
    return {**out,'outcome':'strict','height':hs,'carry':u,'target_word':f,
            'target_states':ys,'target_minimum':min(ys),'target_maximum':max(ys)}


def main():
    result=[]
    for name,word,g,sign in fixtures():
        row={'name':name,**solve(word,g)}
        result.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in
              ('word','height','carry','target_word','target_states','reachable_counts')}),flush=True)
    (HERE/'binary_profiles.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    main()
