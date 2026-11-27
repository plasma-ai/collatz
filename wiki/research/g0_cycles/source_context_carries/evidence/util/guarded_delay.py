"""Compressed exact first test of unbounded guarded zero-carry delay."""
from fractions import Fraction as F
from math import gcd
import json
from pathlib import Path

from core import need,numerator,source

HERE = Path(__file__).resolve().parent.parent


def main():
    data=json.loads((HERE/'assets'/'words.json').read_text())
    q=data['graph306']; base=data['relation40']
    bs=[base[10*i:10*(i+1)] for i in range(4)]
    c0,xs,_,_=source(q)
    need(min(xs)>4000*c0,'full Q minimum')
    need(q[:2]==[2,2] and q[-2:]==[1,1],'Q boundary letters')
    maxones=0;run=0
    for e in q+q:
        run=run+1 if e==1 else 0
        maxones=max(maxones,run)
    need(maxones<8,'unique delimiter length')
    marker=[1]*8+[2]*12
    vs=[marker+b for b in bs]
    K0=len(q);A0=sum(q);P=3**K0;Q=2**A0;N=numerator(q)
    B=2**sum(vs[0]);R=3**len(vs[0]);Ns=[numerator(v) for v in vs]
    need(2*R>B and R<B,'common terminal block slope in (1/2,1)')
    for v in vs:
        p=z=1
        for e in v:
            p*=3;z*=2**e
            need(4*p>z,'every terminal prefix gain exceeds one quarter')
    need(Ns[0]+Ns[2]==Ns[1]+Ns[3],'alternating terminal contents')
    lo,hi=0,1
    while 2*P**hi>Q**hi:hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if 2*P**mid<=Q**mid:hi=mid
        else:lo=mid
    L=hi
    PL,QL=P**L,Q**L
    need(2*PL<=QL and 2*P**(L-1)>Q**(L-1),'first half contraction')
    NL=N*(QL-PL)//(Q-P)
    need(NL*(Q-P)==N*(QL-PL),'exact repeated-prefix content')
    pp=R*PL;qq=B*QL
    contents=[R*NL+QL*n for n in Ns]
    need(contents[0]+contents[2]==contents[1]+contents[3],'block relation')
    D=qq**4-pp**4
    T=pp**3*contents[0]+pp**2*qq*contents[1]+pp*qq**2*contents[2]+qq**3*contents[3]
    G=gcd(T,D);c=D//G
    X=T//G;ys=[]
    for n in contents:
        ys.append(X)
        need((pp*X+c*n)%qq==0,'full compressed block integer')
        X=(pp*X+c*n)//qq
    need(X==ys[0] and len(set(ys))==4,'compressed source seam')
    need(ys[0]+ys[2]==ys[1]+ys[3],'boundary raw relation')
    need(max(ys)-min(ys)<c and c>1,'distinct subunit boundary differences')
    # Uniform guard proof: r=R/B>1/2, r_Q^L<=1/2.
    # All block starts exceed (r/2)*y_Q, so all Q phases exceed
    # min(Q)/4 and every V phase exceeds min(Q)/16 > 250c.
    yq=F(N,Q-P)
    need(all(4*y>c*yq for y in ys),'source start lower comparison')
    # Compute only the endpoint after Q^L and marker, then the common
    # first B letter. This is where the first nonzero carry occurs.
    pm=3**len(marker);qm=2**sum(marker);nm=numerator(marker)
    zs=[]
    for y in ys:
        need((PL*y+c*NL)%QL==0,'prefix integer')
        z=(PL*y+c*NL)//QL
        need((pm*z+c*nm)%qm==0,'marker integer')
        z=(pm*z+c*nm)//qm
        need((3*z+c)%2==0,'common one')
        zs.append((3*z+c)//2)
    sgn=[1,-1,1,-1]
    W={1:0,2:0}
    for z,b,s in zip(zs,bs,sgn):
        a=b[1]
        need((3*z+c)%2**a==0 and ((3*z+c)//2**a)%2==1,'first differing actual row')
        W[a]+=s*((3*z+c)//2**a)
    need(2*W[1]+4*W[2]==0 and W[1]!=0,'first nonzero carry')
    KK=4*(K0*L+len(vs[0]));AA=4*(A0*L+sum(vs[0]))
    need(5*AA<8*KK,'full exponent ratio guard')
    result=dict(Q_word=q,blocks=bs,marker=marker,L=L,K=KK,A=AA,
                first_defect_depth=K0*L+len(marker)+1,
                source_min_over_c_lower=250,source_c_bits=c.bit_length(),
                source_G_bits=G.bit_length(),max_Q_one_run=maxones,
                has_subunit_boundary_pair=True,
                count_band_support=[1,-1,1,-1])
    return result
    print({k:v for k,v in result.items() if k not in ['Q_word','blocks','marker']},flush=True)
