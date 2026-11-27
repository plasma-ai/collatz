"""A falsifiable exact policy: native integer-residual descent with block repair."""
from fractions import Fraction as F
from math import gcd
from .signatures import residue, native_prefix
from .common import need


def state(left,right,i,j):
    a,b,d=left[i][:3]; A,B,D=right[j][:3]
    k=F(D*a,A*d); U,V=k.numerator,k.denominator
    N=U*F(B-D,D)-V*F(b-d,d)
    need(N.denominator==1,'integral native residual')
    return N.numerator,U,V

def nxt(N,U,V,side,letter,m=3,c=1):
    beta=m+c-2
    if side=='s':
        nn,uu,vv=(N+V,U,2*V) if letter=='E' else (m*N-beta*V,m*U,2*V)
    else:
        nn,uu,vv=(N-U,2*U,V) if letter=='E' else (m*N+beta*U,2*U,m*V)
    g=gcd(uu,vv);need(nn%g==0,'native gcd divides carry')
    return nn//g,uu//g,vv//g

def run(K=2048,block=16):
    v=residue(7429,K);left,lw=native_prefix(1+v,K=K);right,rw=native_prefix(1+6561*v,6561,1,K=K)
    i=j=298; entry=298; steps=[]; repairs=[]; hits=[]; barriers=[]
    while i<K and j<K:
        N,U,V=state(left,right,i,j)
        choices=[]
        for side in 'sh':
            ni,nj=i+(side=='s'),j+(side=='h');ch=lw[i] if side=='s' else rw[j]
            new=nxt(N,U,V,side,ch)
            need(new==state(left,right,ni,nj),'residual recurrence vs affine triples')
            choices.append((abs(new[0]),max(ni,nj),ni+nj,side,ni,nj,new))
        choice=min(choices)
        # At a nonzero local minimum, seek an actual two-sided native block.
        if N and choice[0]>=abs(N):
            candidates=[]
            for a in range(1,min(block,K-i)+1):
                for b in range(1,min(block,K-j)+1):
                    new=state(left,right,i+a,j+b)
                    if abs(new[0])<abs(N):candidates.append((a+b,max(a,b),abs(new[0]),a,b,new))
            if not candidates:
                barriers.append({'clocks':[i,j],'N':N,'U':U,'V':V,'next':[[c[3],c[-1]] for c in choices],
                                 'two_sided_limit':block,'source_word':lw[i:i+block],'head_word':rw[j:j+block]})
                break
            _,_,_,a,b,new=min(candidates)
            repairs.append({'clocks':[i,j],'old':[N,U,V],'source':lw[i:i+a],'head':rw[j:j+b],'new':new})
            i+=a;j+=b
        else:
            *_,side,i,j,new=choice
        steps.append([i,j,*new])
        if new[0]==0:
            a,b,d=left[i][:3];A,B,D=left[entry][:3]
            sl=F(a,d)-F(A,D);of=F(b,d)-F(B,D)
            down=sl<=0 and sl*3**2479+of<0
            hits.append([i,j,str(F(new[2],new[1])),down])
            if down:entry=i
    data={'K':K,'block':block,'start':[298,298],'steps':steps,'repairs':repairs,'hits':hits,'barriers':barriers}
    return data
