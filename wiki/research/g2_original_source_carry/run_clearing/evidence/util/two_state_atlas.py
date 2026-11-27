"""Exact two-lookahead-state B9/8 atlas enumeration, all positive scales.
Every edge emits at most seven bits. Counts and clock potentials are exhaustive
for this two-state graph; this is not a census of every three-state automaton.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import lcm, gcd
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'output'
from core import require
def dep(w):
    e=0
    for j,b in enumerate(w): e=3*e if b=='1' else e+2**j
    return e
def words(l,o):
    if l<0 or o<0 or o>l: return {}
    return {dep(w):w for inds in combinations(range(l),o)
            for w in [''.join('1' if j in inds else '0' for j in range(l))]}
def Q(x): return str(x)
def linear_row(i,j,uv,ev):
    # H_j F_ui = F_v H_i. b_i = a_i c_i - e_ii at loops.
    u,v=uv; scale=[F(1), F(3)**u/F(2)**v]
    cs=[4,6]; L=3+([0,v][j]-[0,v][i]); O=2+([0,u][j]-[0,u][i])
    d0,d1,e=ev
    ds=[d0,d1]
    coeff=F(2)**L*(scale[j]*F(cs[i],8)+scale[j]*cs[j])-F(3)**O*scale[i]*cs[i]
    const=-F(2)**L*ds[j]+F(3)**O*ds[i]-e
    return coeff,const

def all_models():
    models=[]; potentials=[]
    for u,v in product(range(-7,8),repeat=2):
        L01,L10=3+v,3-v; O01,O10=2+u,2-u
        if not(0<=L01<=7 and 0<=L10<=7 and 0<=O01<=L01 and 0<=O10<=L10): continue
        potentials.append([u,v])
        opts=[words(3,2),words(3,2),words(L01,O01),words(L10,O10)]
        for d0,d1,e01,e10 in product(*opts):
            A,B=linear_row(0,1,(u,v),(d0,d1,e01))
            C,D=linear_row(1,0,(u,v),(d0,d1,e10))
            if A:
                a=-B/A
                if C*a+D: continue
            elif C:
                if B: continue
                a=-D/C
            else:
                require(B or D,'Unexpected free affine family')
                continue
            if a<=0:continue
            scales=[a,a*F(3)**u/F(2)**v]
            offsets=[scales[0]*4-d0,scales[1]*6-d1]
            outwords=[opts[0][d0],opts[2][e01],opts[3][e10],opts[1][d1]]
            for (i,j),w in zip(product(range(2),repeat=2),outwords):
                require(scales[j]*F(9,8)==scales[i]*F(3**w.count('1'),2**len(w)),'slope')
                require(scales[j]*F([4,6][i],8)+offsets[j]==(3**w.count('1')*offsets[i]+dep(w))/2**len(w),'offset')
            models.append(dict(uv=[u,v], a=list(map(Q,scales)), b=list(map(Q,offsets)), words=outwords))
    return potentials,models

def finite_guard(a,b,r,k,mod3):
    # z=r mod 2^k, z=mod3 mod3. Entire cylinder maps to integral z.
    mod=3*2**k
    rr=next(r+q*2**k for q in range(3) if (r+q*2**k)%3==mod3)
    return (a*rr+b).denominator==1 and (a*mod).denominator==1

def residue(w):
    return (-dep(w)*pow(3**w.count('1'),-1,2**len(w)))%2**len(w)
def classify(models):
    # For each state and D<=16, inspect all 4-block cylinders with that first
    # state, separated by z mod3=1 or2 (native n not 2mod3).
    # This is a finite acquisition test only; no all-continuation assertion.
    paid=[]; lattice=0
    for index,mod in enumerate(models):
        aa=list(map(F,mod['a']));bb=list(map(F,mod['b']))
        for i,D,z3 in product(range(2),range(17),(1,2)):
            a=aa[i]*F(2,3)**D;b=bb[i]*F(2,3)**D
            for labels in product(range(2),repeat=3):
                inp=(i,)+labels
                w=''.join(('110','101')[j] for j in inp)
                r=residue(w);k=len(w)
                if not finite_guard(a,b,r,k,z3):continue
                lattice+=1
                # Depth is fixed on this refined lattice if valuation less
                # than step valuation; otherwise refine first cheap candidate.
                modn=3*2**k
                z=next(r+q*2**k for q in range(3) if (r+q*2**k)%3==z3)
                if z<=1:z+=modn
                Y=a*z+b;step=a*modn
                require(Y.denominator==1 and step.denominator==1,'acquisition')
                def val(n):
                    n=abs(n)
                    return (n & -n).bit_length()-1 if n else 100000
                din=2 if i==0 else 1
                dout=val(Y.numerator)
                if dout>=val(step.numerator) or dout<D:continue
                # Sufficient uniform price for every positive z in cylinder:
                # b<=0 and slope price <1, or price at the least z with b>0.
                rmax=a if b<=0 else max(a,Y/z)
                if Y>1 and rmax**9*F(2)**(8*(din-dout))<1:
                    paid.append(dict(model=index,state=i,D=D,zmod3=z3,labels=inp,
                                     residue=r,modulus=2**k,din=din,dout=dout,
                                     a=str(a),b=str(b)))
    return lattice,paid
if __name__=='__main__':
    p,m=all_models();l,paid=classify(m)
    require(len(p)==15 and len(m)==39 and len(paid)==648,"exact finite atlas coverage")
    require(all(x["state"]==1 for x in paid),"all direct paid cylinders start J")
    result=dict(potentials=p,models=m,integral_cylinders=l,uniformly_paid_cylinders=paid)
    (OUT/'two_state_atlas.json').write_text(json.dumps(result,indent=2)+'\n')
    print('valid potentials',len(p),'exact positive models',len(m),'integral cylinders',l,'paid cylinders',len(paid))
    print(json.dumps(m[:12],indent=2))
    print('paid examples',json.dumps(paid[:12],indent=2))
