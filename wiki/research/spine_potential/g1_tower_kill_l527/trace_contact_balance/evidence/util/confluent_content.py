"""Triple-content denominator bound; full contact and native bank tests.

Each planted pair stays in the ORIGINAL K_h: seeds come from the complete
two-sided grade cut K_(h-t). It is not a claim that a short selected space
actually has a root.
"""
import sys,json,math,importlib.util
from pathlib import Path
from root_line_repair import *

def jets(P,n,A,B,t):
    out=[int(P[n])]+[0]*(t-1);bp=1
    for j in range(n-1,-1,-1):
        out=[A*out[i]+(out[i-1] if i else 0) for i in range(t)]
        bp*=B;out[0]+=int(P[j])*bp
    return out

def triple(U,G,T):
    R=U[0]*G-U[1]
    require(all(R[i]==0 for i in range(T)), 'confluent_content: all((R[i] == 0 for i in range(T)))')
    return (U[0],R.right_shift(T),U[1])

def triple_data(U,G,T,n,A,B):
    ps=triple(U,G,T);E=[eval_hom(P,A,B,d) for P,d in zip(ps,(n,n-1,n-1))]
    gg=reduce(gcd,map(abs,E));require(gg, 'confluent_content: gg')
    nn=sum(int(v)**2 for P in ps for v in P.coeffs())
    mv=max(abs(fmpq(v,B**d)) for v,d in zip(E,(n,n-1,n-1)))
    return ps,E,gg,nn,mv

def grade_seeds(k,t):
    T,r,c,b,h=params(k);n=h-t
    rows=load_basis(k)['P']
    edges=fmpz_mat([[*v[n+1:h+1],*v[h+1+n:]] for v in rows])
    H,E=edges.hnf(transform=True);new=E*fmpz_mat(rows)
    cut=[[int(x) for x in new.tolist()[i]] for i in range(len(rows)) if not any(H[i,j] for j in range(2*t))]
    require(len(cut)==len(rows)-2*t, 'confluent_content: len(cut) == len(rows) - 2 * t')
    red=fmpz_mat(cut).lll().tolist();red=sorted(red,key=lambda v:sum(x*x for x in v))
    return [(fmpz_poly([int(x) for x in v[:h+1]]),fmpz_poly([int(x) for x in v[h+1:]])) for v in red]

def run(k,t,a,seeds):
    T,r,c,b,h=params(k);A=2**(2*k+25);B=a**(2*k+18);w=fmpq(A,B)
    G=fmpz_poly(list(M.signs(r)));D=fmpz_poly([-A,B]);L=fmpz_poly([1,1])
    pair=None
    for i,U0 in enumerate(seeds):
        for V0 in seeds[i+1:]:
            if fmpq_poly(U0[0]*V0[1]-V0[0]*U0[1])(w):pair=(U0,V0);break
        if pair:break
    require(pair is not None, 'confluent_content: pair is not None')
    U0,V0=pair
    U=tuple(L*P+D**t*Q for P,Q in zip(U0,V0));V=U0
    require(max(M.grade(U),M.grade(V))<=h, 'confluent_content: max(M.grade(U), M.grade(V)) <= h')
    up,ee,gg,nu2,mv=triple_data(U,G,T,h,A,B)
    vp,_,_,nv2,_=triple_data(V,G,T,h,A,B)
    # Compute the unique rational jet quotient from the largest real component.
    component=max(range(3),key=lambda i:abs(fmpq_poly(up[i])(w)))
    n=h if component==0 else h-1
    uj=jets(up[component],n,A,B,t);vj=jets(vp[component],n,A,B,t)
    cs=[]
    for i in range(t):
        cs.append((fmpq(vj[i])-sum(fmpq(uj[j])*cs[i-j] for j in range(1,i+1)))/uj[0])
        require((cs[-1]*gg**(i+1)).denominator==1, 'confluent_content: (cs[-1] * gg ** (i + 1)).denominator == 1')
    for comp,(pu,pv) in enumerate(zip(up,vp)):
        nn=h if comp==0 else h-1
        ju,jv=jets(pu,nn,A,B,t),jets(pv,nn,A,B,t)
        require(all(sum(cs[j]*ju[i-j] for j in range(i+1))==jv[i] for i in range(t)), 'confluent_content: all((sum((cs[j] * ju[i - j] for j in range(i + 1))) == jv[i] for i in range(t)))')
    P=fmpq_poly([])
    for ci in reversed(cs):P=P*fmpq_poly(D)+ci
    H=math.lcm(*(int(ci.denominator) for ci in P.coeffs()))
    J=fmpz_poly([int(ci*H) for ci in P.coeffs()])
    require(gg**t%H==0, 'confluent_content: gg ** t % H == 0')
    require(H==(A+B)**t, 'confluent_content: H == (A + B) ** t')
    require(gcd(H,*(int(ci) for ci in J.coeffs()))==1, 'confluent_content: gcd(H, *(int(ci) for ci in J.coeffs())) == 1')
    WW=[]
    for pu,pv in zip(U,V):
        q,rem=divmod(H*pv-J*pu,D**t);require(not rem, 'confluent_content: not rem');WW.append(q)
    W=tuple(WW);rawW=W
    require(all(ci.denominator == 1 for pp in W for ci in pp.coeffs()), "complete quotient integrality")
    wc=reduce(gcd,(abs(int(ci)) for pp in W for ci in pp.coeffs()),0)
    require(wc == 1, "planted quotient complete content is one")
    W=tuple(fmpz_poly([int(ci)//wc for ci in pp.coeffs()]) for pp in W)
    require(M.grade(W)<=h-1, 'confluent_content: M.grade(W) <= h - 1')
    M.contact(tuple(map(fmpq_poly,W)),fmpq_poly(G),T,h-1)
    require(fmpq_poly(U[0]*W[1]-W[0]*U[1])(w)!=0, 'confluent_content: fmpq_poly(U[0] * W[1] - W[0] * U[1])(w) != 0')
    # Exact conservative form of the analytic norm bound, with ceil sqrt norms.
    Nu=math.isqrt(nu2)+1;Nv=math.isqrt(nv2)+1
    radius=min(fmpq(1,8),mv/(4*Nu));ell=fmpq(A+B,B)/radius
    rhs=fmpq(gg**t*Nv,(B-A)**t)*(1+fmpq(3*Nu,mv)*sum(ell**i for i in range(t)))
    nw2=sum(int(ci)**2 for pp in triple(rawW,G,T) for ci in pp.coeffs())
    require(nw2<=rhs**2, 'confluent_content: nw2 <= rhs ** 2')
    margins={str(eta):[M.stage_form(tuple(map(fmpq_poly,Z)),k,M.grade(Z),True,a,eta)[0] for Z in (U,W)] for eta in (1,-1)}
    out={'k':k,'a':a,'t':t,'seed_grade':h-t,'input_grade':M.grade(U),'output_grade':M.grade(W),
         'g_bits':gg.bit_length(),'H_bits':H.bit_length(),'raw_one_component_denominator_bits':(abs(uj[0])**t).bit_length(),
         'input_full_log2':.5*log2(sum(int(z)**2 for pp in U for z in pp.coeffs())),
         'output_full_log2':.5*log2(sum(int(z)**2 for pp in W for z in pp.coeffs())),
         'output_complete_content':str(wc),'margins':margins}
    print(json.dumps(out),flush=True)
    return out

if __name__=='__main__':
    for k in map(int,sys.argv[1:] or [4,5]):
        for t in (1,3,20):
            seeds=grade_seeds(k,t)
            for a in (3,5):run(k,t,a,seeds)
