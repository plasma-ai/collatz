"""Complete small-window rule tests on explicit controls and finite tapes."""
from collections import Counter
from fractions import Fraction as Q
import json
from first_tests import OUT, KNOWN, apply_rule, point, bits, canon, require


def radical_divides(a,b):
    from math import gcd
    while a>1:
        g=gcd(a,b)
        if g==1:
            return False
        a//=g
    return True


def main():
    controls={
        '3x+1':(3,1,KNOWN),
        '3x-1':(3,-1,KNOWN),
        '5x+1':(5,1,[(0,),bits((2,)),bits((1,4)),bits((1,1,5)),bits((1,3,3))]),
    }
    counts={}
    for name,(m,d,words) in controls.items():
        for r in (3,4):
            good=[]
            for code in range(1<<(1<<r)):
                if all(point(apply_rule(code,r,w),m,d).denominator==1 for w in words):
                    good.append(code)
            expected={('3x+1',3):10,('3x+1',4):576,('3x-1',3):10,
                      ('3x-1',4):576,('5x+1',3):7,('5x+1',4):120}
            require(len(good)==expected[name,r], 'complete integer-cycle rule count')
            # The last two controls in each list are the nonconstant cycles.
            for code in good:
                for w in words[-2:]:
                    image=canon(apply_rule(code,r,w))
                    require(image not in {canon(z) for z in words[-2:] if canon(z)!=canon(w)},
                            'no exchange between the two nonconstant control cycles')
            counts[name+'_'+str(r)]=len(good)

    words=[]
    for n in range(1,15):
        for value in range(1<<n):
            w=tuple((value>>i)&1 for i in range(n))
            if 2**n>3**sum(w):
                words.append(w)
    dens=[point(w).denominator for w in words]
    survivors={}
    expected={0,65535}
    expected.update(sum(((j>>t)&1)<<j for j in range(16)) for t in range(4))
    for mode in ('exact','radical'):
        accepted=[]
        for code in range(65536):
            okay=True
            for w,d in zip(words,dens):
                den=point(apply_rule(code,4,w)).denominator
                if (d%den!=0 if mode=='exact' else not radical_divides(den,d)):
                    okay=False
                    break
            if okay:
                accepted.append(code)
        require(set(accepted)==expected, 'finite positive-determinant denominator test')
        survivors[mode]=accepted
    source=bits((1,)*12+(2,3,7))
    prime_count=0
    prime_dens=Counter()
    for code in range(65536):
        image=canon(apply_rule(code,4,source))
        x=point(image)
        if x>0 and x.denominator%186793 and sum(image)<15 and len(image)>2:
            prime_count+=1
            prime_dens[x.denominator]+=1
            require(x.denominator!=1, 'no ordinary image in this stated filter')
    require(prime_count==37744, 'finite prime-source rule count')
    require(point((1,1,0,0,0,0))==Q(1,11), 'OR source')
    require(point((1,1,0,0,0,1))==Q(47,37), 'OR target')
    result=dict(control_counts=counts,positive_determinant_words=len(words),
                denominator_survivors=survivors,prime_rule_count=prime_count,
                prime_denominators=dict(prime_dens))
    (OUT/'small_codes.json').write_text(json.dumps(result,indent=2)+'\n')
    print('small-code controls complete',counts,len(words),prime_count,flush=True)


if __name__=='__main__':
    main()
