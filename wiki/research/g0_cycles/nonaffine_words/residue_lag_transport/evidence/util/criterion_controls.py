"""Exact row replays on retained sources; exact limits of signed rank."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import gcd
from pathlib import Path
import json
import sys

OUT=Path(__file__).resolve().parents[1] / 'output'
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lap_lifting import Cone, modq, orbit, prefixes, primitive, require, signed_check


def main():
    w=(1,)*12+(2,3,7); f=(1,2,1,2,2)*3
    cone=Cone(w); cs=(0,)*15; beta=cone.solve(f,cs)
    require(gcd(cone.scale,cone.D)==1 and min(beta)<0,'signed zero-carry full units')
    prime=signed_check(w,f,cs,beta)
    require(prime['source_denominator']==13*186793 and prime['target_denominator']==13,
            'entire 186793 factor removed')

    w=(1,5); f=(3,3); cone=Cone(w); H=prefixes(f); N=gcd(cone.scale,cone.D)
    require(N==5,'native11 image modulus')
    rejected=[]
    for perm in permutations(range(2)):
        cs=tuple(j-i for j,i in enumerate(perm))
        rhs=[Q(3)**c*Q(2)**H(j-c) for j,c in enumerate(cs)]
        image=any(all(modq(sum(a*b for a,b in zip(row,v))-r,N)==0
                      for row,r in zip(cone.matrix,rhs))
                  for v in product(range(N),repeat=2))
        require(not image,'no baseline image for either phase permutation')
        rejected.append(dict(permutation=perm,carries=cs,rhs=[str(r) for r in rhs]))
    negative=dict(word=w,target=f,forcing=11,modulus=N,
                  source=[str(x) for x in orbit(w,3,11)],
                  target_values=[str(x) for x in orbit(f,3,11)],rejected=rejected)

    w=(1,3,3); f=(1,1,5); cone=Cone(w,5); cs=(0,0,0); beta=cone.solve(f,cs)
    require(beta==(Q(1),Q(2),Q(-16)), 'multiplier-five exact signed coefficients')
    require(all(gcd(b.denominator,cone.D)==1 for b in beta),'full conductor units')
    X,Y=orbit(w,5,1),orbit(f,5,1)
    require(all(y.denominator==1 for y in Y) and len(primitive(w))==len(primitive(f))==3,
            'both literal ordinary five cycles of the same primitive period')
    require(max(Y)==83 and max(X)==43,'signed same-period maximum increases')
    S,H=prefixes(w),prefixes(f)
    for j in range(3):
        raw=[b*Q(2)**S(j-t) for t,b in enumerate(beta)]
        require(sum(raw)==Q(2)**H(j),'literal row')
        require(sum(a*X[(j-t)%3] for t,a in enumerate(raw))/sum(raw)==Y[j],
                'signed zero-crossing value row')
    five=dict(word=w,target=f,beta=[str(b) for b in beta],
              source=[str(x) for x in X],output=[str(y) for y in Y],
              source_max=43,target_max=83,primitive_period=3,lower_original_rank=False)
    result=dict(prime=prime,native11=negative,five17=five)
    (OUT/'criterion_controls.json').write_text(json.dumps(result,indent=2)+'\n')
    print('prime periods',prime['source_period'],prime['target_period'],
          'denominators',prime['source_denominator'],prime['target_denominator'],flush=True)
    print('native11: both permutations fail mod5; five17: literal unit target has larger maximum',flush=True)


if __name__=='__main__':
    main()
