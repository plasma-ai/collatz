"""Retained finite arithmetic domains; no untested-parameter inference."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from .model import analyze, eligible, need, numerator, valuation


def ceildiv(a,b):
    return -((-a)//b)


def check_box():
    tested=eligible_count=occupancy=0
    worst=F(0);arg=None
    for a in range(1,33):
        for b in range(1,33):
            for e in range(2,17):
                for f in (2,3,4,6,10,16):
                    cterm=3**(b+1)*((1 << (e-1))-1)+((1 << (f-1))-1)*(1 << (b+e))
                    modulus=1 << (b+32+e+f)
                    residue=-cterm*pow(3**(a+b+2),-1,modulus) % modulus
                    for c in range(1,33):
                        tested+=1
                        v=residue % (1 << (b+c+e+f))
                        vp,rem=divmod(3**(a+1)*v+(1 << (e-1))-1,1 << (b+e))
                        w,rem2=divmod(3**(b+1)*vp+(1 << (f-1))-1,1 << (c+f))
                        need(rem==rem2==0 and v>0 and vp>0 and w>0 and v%2 and vp%2,'cofactor equations')
                        d=b+c-2*a
                        if d<=0:continue
                        eligible_count+=1
                        v2=ceildiv((1 << (e-1))*((1 << (b+1))-1)+1,3**(a+1))
                        pp=max(1,ceildiv((1 << (f-1))*((1 << (c+1))-1)+1,3**(b+1)))
                        v3=ceildiv((1 << (b+e))*pp-(1 << (e-1))+1,3**(a+1))
                        lower=max(1,v2,v3)
                        need(v>=lower,'occupancy ceiling')
                        occupancy+=lower*lower*(1 << d)>=3**d
                        ratio=F(3**d,(1 << d)*v*v)
                        need(ratio<=1,'finite three-run bound')
                        if ratio>worst:worst,arg=ratio,[a,b,c,e,f,v]
    need((tested,eligible_count,occupancy)==(2949120,1451520,1268342),'exact finite box coverage')
    need(worst==F(27,4232) and arg==[1,2,3,2,2,23],'finite box extremizer')


def check_small_cofactors():
    count=eligible_count=0;best=F(0);arg=None
    for a in range(1,257):
        pa=3**(a+1)
        for v in range(1,4096,2):
            z=pa*v-1;e=valuation(z)+1;yp=z >> (e-1)
            b=valuation(yp+1)-1
            if b<1:continue
            vp=(yp+1) >> (b+1)
            zz=3**(b+1)*vp-1;f=valuation(zz)+1;ypp=zz >> (f-1)
            c=valuation(ypp+1)-1
            if c<1:continue
            count+=1;d=b+c-2*a
            if d<=0:continue
            eligible_count+=1;ratio=F(3**d,(1 << d)*v*v)
            need(ratio<=1,'small-cofactor bound')
            if ratio>best:best,arg=ratio,[a,b,c,e,f,v]
    need((count,eligible_count)==(131001,609),'small-cofactor coverage')
    need(best==F(27,4232) and arg==[1,2,3,2,2,23],'small-cofactor extremizer')


def check_flat_cells():
    for k,e,expected in ((5,8,(35,12,6)),(6,10,(120,102,3)),(7,12,(462,418,3)),
                         (8,13,(792,651,3)),(8,16,(0,0,0)),(9,15,(2997,2745,3))):
        residues=Counter();denominator=(1 << e)-3**k
        for cuts in combinations(range(1,e),k-1):
            points=(0,)+cuts+(e,);word=[b-a for a,b in zip(points,points[1:])]
            if any(k%d==0 and word==word[:d]*(k//d) for d in range(1,k)):continue
            # Skip words outside the above-one domain before computing its depth.
            n=numerator(word);current=n;valid=True
            for exponent in word:
                if current<=denominator:valid=False;break
                current=(3*current+denominator) >> exponent
            if not valid:continue
            data=analyze(word)
            if not eligible(data) or min(data['exposures'])>1:continue
            residues[n % denominator]+=1
        need((sum(residues.values()),len(residues),max(residues.values(),default=0))==expected,'flat cell distribution')
        need(residues[0]==0,'finite zero residue count')
