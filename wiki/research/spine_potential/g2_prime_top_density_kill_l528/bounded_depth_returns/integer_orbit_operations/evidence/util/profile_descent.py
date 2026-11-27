"""Exact P5-to-bounded-depth affine descent and constant-map optimality tests."""

from fractions import Fraction
from itertools import product
from pathlib import Path
import json

BASE=Path(__file__).resolve().parents[1]
HERE=BASE/'output'
ASSETS=BASE/'assets'


def need(ok,message):
    if not ok:
        raise RuntimeError(message)


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def word_deposit(bits):
    c=0
    for i,bit in enumerate(bits):
        c=3*c+2**i if bit else c
    return c


def literal(x,bits):
    for bit in bits:
        need(x%2==bit,'literal prescribed parity')
        x=step(x)
    return x


def realize(depths):
    bits=[bit for d in depths for bit in [1]*d+[0]]
    odd=sum(bits)
    modulus=2**len(bits)
    seed=-word_deposit(bits)*pow(3**odd,-1,modulus)%modulus or modulus
    x=seed
    anchors=[x]
    for d in depths:
        x=literal(x,[1]*d+[0])
        anchors.append(x)
    # The last block is reserved to certify the final mapped anchor's depth.
    mapped=[]
    for x in anchors[1:-1]:
        need(x%36==31,'positive P5 anchors after one block have fixed source residue')
        mapped.append((17*x-95)//36)
        need(36*mapped[-1]==17*x-95 and mapped[-1]>0,'integral positive image')
    output=[]
    for i,d in enumerate(depths[1:-1]):
        word=[1,1,0] if d==2 else [0,1,1,1]
        need(literal(mapped[i],word)==mapped[i+1],'profile-changing literal dynamics')
        output+=word
    need(0<mapped[0]<seed,'original-source strict descent')
    numerator,offset,denominator=(17,75,32) if depths[0]==2 else (51,133,64)
    need(denominator*mapped[0]==numerator*seed-offset,'complete original-prefix formula')
    ratio=Fraction(numerator,denominator)
    need(0<ratio<1 and numerator%17==0,'improving completion ratio outside the 2,3 unit group')
    runs=''.join(map(str,output)).split('0')
    need(max(map(len,runs),default=0)<=5,'bounded output depth')
    return dict(depths=depths,source=seed,descendant=mapped[0],
                completion_ratio=str(ratio),output_word=output)


def optimality_controls():
    # All2 input: any batched constant dyadic map has b=-B with B on a
    # negative integer cycle of odd fraction2/3. The elementary minimum-odd
    # argument restricts that cycle to 5,7,10 for the signed positive map.
    need(20**2>8*7**2,'minimum odd value cannot be at least7')
    signed={}
    for seed in (1,3,5):
        x=seed; seen={};values=[];bits=[]
        while x not in seen:
            seen[x]=len(values);values.append(x);bits.append(x%2)
            x=(3*x-1)//2 if x%2 else x//2
        at=seen[x]
        signed[str(seed)]=dict(preperiod=at,cycle=values[at:],odd=sum(bits[at:]))
    need(signed['5']==dict(preperiod=0,cycle=[5,7,10],odd=2),'exact reference negative cycle')
    # All3 input: v*=1/11. For1<=a<17, b=-B, no candidate
    # -(11B-a)/11 is periodic under the rational shortcut map at all.
    controls=[]
    for B in (5,7,10):
        for a in range(1,17):
            start=11*B-a
            x=start;seen={};values=[];bits=[]
            for _ in range(1000):
                if x in seen:
                    break
                seen[x]=len(values);values.append(x);bits.append(x%2)
                x=(3*x-11)//2 if x%2 else x//2
            else:
                raise RuntimeError('rational cycle test did not settle')
            at=seen[x]
            need(at>0,'candidate is not an all3 periodic fixed point')
            controls.append(dict(a=a,B=B,source_numerator=start,preperiod=at,
                                 path=values,cycle_start=x))
    return dict(signed_reference=signed,all3_candidates=controls)


def main():
    sample=[]
    count=0
    for depths in product((2,3),repeat=8):
        result=realize(list(depths));count+=1
        if len(sample)<4:
            sample.append(result)
    for depths in ([2+(i.bit_count()%2) for i in range(64)],
                   [2,3]*32,[2]*64,[3]*64):
        sample.append(realize(depths));count+=1
    # A fourth odd-run depth is genuinely outside this transducer.
    transformed_d4=Fraction(17*65+(-95)*(32-81),36)
    allowed_d4=[3**4+2**k*3**(4-k)-2**5 for k in range(5)]
    need(transformed_d4==160 and transformed_d4 not in allowed_d4,'depth-four failure')
    result=dict(finite_histories_checked=count,samples=sample,
                output_dictionary={'2':'110','3':'0111'},
                optimality=optimality_controls(),
                depth_four=dict(transformed_deposit=str(transformed_d4),allowed=allowed_d4))
    (HERE/'profile_descent.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(finite_histories_checked=count,
             long_source_bits=[r['source'].bit_length() for r in sample[-4:]],
             ratios=sorted({r['completion_ratio'] for r in sample}),
             no_smaller_constant_dyadic_slope=len(result['optimality']['all3_candidates']))),flush=True)


if __name__=='__main__':
    main()
