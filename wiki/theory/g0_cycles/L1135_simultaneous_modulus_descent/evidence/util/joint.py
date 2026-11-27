"""Focused author checks for the simultaneous-scale trap and carry repair.

The unbounded weighted-pair tail is checked separately by
complement_swap_tail.py --full --swap 155 147 --extra-swap 149 145
--moduli 34992 65536, with its published-source qualifications.
This file consumes no saved search output.
"""

from fractions import Fraction
from itertools import product
from math import gcd
import json

from transfer import (WORD_PATH, require, rotations, stripped,
    local_residue, envelope, upper_table, signature_transfer, controls)
from minima import minimum
from minima import minimum_small


def floor_transfer(word,values,delta,m,multiplier=3,offset=1):
    out=[]
    for i,e in enumerate(word):
        x=Fraction(values[i],delta)
        y=Fraction(values[(i+1)%len(word)],delta)
        r=values[i]*pow(delta,-1,m)%m
        liftmod=(2**e)*m
        lift=values[i]*pow(delta,-1,liftmod)%liftmod
        eta=(lift-r)//m
        t,rem=divmod(multiplier*lift+offset,2**e)
        require(rem==0,'exact local affine lift')
        nxt=t%m
        carry=t//m
        q=(x-r)/m
        qlift=(x-lift)/liftmod
        qnext=(y-nxt)/m
        require(q==2**e*qlift+eta,'dyadic quotient digit')
        require(qnext==multiplier*qlift+carry,'literal affine quotient transfer')
        require((q.denominator==1)==(x.denominator==1),'quotient integrality is full state integrality')
        if x.denominator==1:
            require(q==x.numerator//m,'integral quotient is real floor')
            require(qlift==q.numerator//2**e,'nested integral floors')
        out.append({'phase':i,'e':e,'r':r,'lift':lift,'eta':eta,
                    'q':str(q),'qnext':str(qnext),'carry':carry})
    return out


def main():
    word=json.loads(WORD_PATH.read_text())
    swaps=[(155,147),(149,145)]
    for i,j in swaps:word[i],word[j]=word[j],word[i]
    d,values=rotations(word)
    require((sum(word),len(word))==(485,306),'literal cell')
    require(gcd(sum(word),len(word))==1,'primitive word from coprime totals')
    cells=[(4,7)]+[(4+da,7+db) for da,db in product((-1,0,1),repeat=2) if da or db]+[(4,9),(16,0)]
    rows=[]
    exact={}
    for a,b in cells:
        m=2**a*3**b
        value=minimum(values,d,a,b)
        independent=minimum_small(values,d,m)
        require(value==independent,'independent state-first and pair-first minima agree')
        require(value is not None,'displayed four-sum minimum exists')
        require(all(local_residue(word,i,a,b)[0]==r*pow(d,-1,m)%m
                    for i,r in enumerate(values)),'all local residues agree with original numerators')
        require(signature_transfer(word,d,values,a,b)>0,'lifted transport remains exact')
        exact[a,b]=value
        rows.append({'cell':[a,b],'M':m,'F':str(value[0]),'approx':float(value[0]),'indices':value[1]})
    center=exact[4,7][0]
    neighbors=[exact[c][0] for c in cells[1:9]]
    require(center>1 and all(v>center for v in neighbors),'strict eight-neighbor trap')
    require(min(neighbors)==exact[4,8][0],'least outgoing barrier')
    require(exact[4,9][0]<1,'two-step path attains the barrier')
    require(stripped(sum(values[i] for i in exact[4,7][1]))*34992==
            sum(values[i] for i in exact[4,7][1]),'old quartet full smooth part is exactly center modulus')
    _,upper,_,_=envelope(word)
    m=2**4*3**9
    residues=[local_residue(word,i,4,9)[0] for i in range(len(word))]
    matches=upper_table(residues,upper,m)
    require(bool(matches),'global height envelope also certifies the escape')
    best=min((v,ids) for ids,v in matches.items())
    require(best[0]<210808,'displayed upper envelope bound')
    # Multiplication by d preserves all zero congruences, and gives a literal
    # positive integer cycle with offset d.  Every displayed rank is integral.
    require(gcd(d,6)==1 and all((v[0]*d).denominator==1 for v in exact.values()),
            'integer offset-d scaling preserves the strict trap')
    require(all(2**e*values[(i+1)%len(values)]==3*values[i]+d
                for i,e in enumerate(word)),'literal scaled integer cycle equation')
    local=floor_transfer(word,values,d,34992)
    require(all(0<=r['carry']<=2 for r in local),'positive unit-offset carry range')
    # Positive 3x-1 cycle: the same unlabeled carry range permits a real cycle.
    cd,cv=rotations([1,2],3,-1)
    twin=floor_transfer([1,2],cv,cd,2,3,-1)
    require([r['q'] for r in twin]==['2','3'] and [r['carry'] for r in twin]==[0,2],
            'exact twin quotient and carry countermodel')
    # The proposed common-exponent propagation fails its congruence even on
    # the trivial unit-offset cycle: S=4,M=4,e=2 gives Mnext=3,Snext=4.
    require((3*4+4)//4==4 and 4%3==1,'literal forcing leaves the zero residue')
    require(stripped(4-1)==stripped(4)==1,'subtracting the forcing restores the same norm')
    require(Fraction(4*min(values),d).denominator>1,'zero-cell rank is nonintegral on the counterword')
    controls()
    print(json.dumps({'swaps':swaps,'delta':str(d),'m_blocks':sum(e>1 for e in word),
                      'rows':rows,'barrier':str(exact[4,8][0]),
                      'upper_escape':{'value':str(best[0]),'indices':best[1],'modulus':m},
                      'scaled_offset':'delta','twin_floor_transfer':twin,
                      'standing':'Author finite checks; all-weight qualification is separate.'},indent=2))


if __name__=='__main__':
    main()
