"""Exact local block and physical-path operations for the retained controls."""
from fractions import Fraction as F
from checks import need, vp, profile, rho

def blocks(p):
    t=p['t']
    for i in range(t):
        if p['H'][i] or not p['H'][(i-1)%(2*t)]:
            continue
        r=1
        while p['H'][(i+r)%(2*t)]==0:
            r+=1
            need(r<t,'nonconstant half height')
        w=tuple(p['alpha'][(i+j)%t] for j in range(r))
        yield i,i+r,w

def zero_transfer(p, R, f, i, end, w):
    t=p['t'];r=len(w);c=sum(w)
    U=[int(z) for z in p['U']]
    need(all(z.denominator==1 for z in p['U']),'full unit U for residue lattice')
    raw_P=[f*(s+u)/2 for s,u in zip(p['S'],p['U'])]
    need(all(z.denominator==1 for z in raw_P),'actual ordinary reference at every phase')
    P=list(map(int,raw_P))
    k0=R[i%t]-P[i];k1=R[end%t]-P[end]
    eta0=k0%abs(U[i]);eta1=k1%abs(U[end])
    A0=(k0-eta0)//U[i];A1=(k1-eta1)//U[end]
    need(c==vp(U[i],2),'all initial two-adic content consumed')
    need(k0%2**c==0,'target entrance congruence')
    need(2**c*k1==3**r*k0,'exact homogeneous carry transfer')
    need(A1==A0 and 2**c*eta1==3**r*eta0,'quotient and remainder transfer')
    need(eta0%2**c==0 and eta1%3**r==0,'both residue lattices')
    d=abs(U[i])//2**c
    need(eta0//2**c==eta1//3**r<d,'single integer residue parameter')
    return dict(start=i,end=end,word=w,total=c,odd_part=d,k_start=k0,k_end=k1,
                A=A0,eta_start=eta0,eta_end=eta1)

def literal_pair(first,second,Y,H=3,u=1):
    xs=[2**H*Y+u,Y]
    paths=[[xs[0]],[xs[1]]]
    for j,w in enumerate((first,second)):
        for e in w:
            x=paths[j][-1]
            need(x>0 and x%2==1 and vp(3*x+1,2)==e,'actual unit ordinary branch')
            paths[j].append((3*x+1)//2**e)
    h=[H]
    for e,f in zip(first,second,strict=True):
        h.append(h[-1]+f-e)
    U=[];S=[];alpha=[]
    for j,z in enumerate(h):
        P=2**max(-z,0)*paths[0][j];Q=2**max(z,0)*paths[1][j]
        U.append(P-Q);S.append(P+Q)
        if j<len(first):
            alpha.append(first[j]-max(-h[j+1],0)+max(-z,0))
    for j,a in enumerate(alpha):
        need(a>=1,'positive normalized edge')
        need(2**a*U[j+1]==3*U[j]+2**max(-h[j],0)-2**max(h[j],0),'full U recurrence')
        need(2**a*S[j+1]==3*S[j]+1+2**abs(h[j]),'full S recurrence')
    return dict(first=first,second=second,paths=paths,h=h,U=U,S=S,alpha=alpha)
