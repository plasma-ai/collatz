"""Exact source-pulled plateau forms, small product correction, and controls."""
from support import pc, require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
sys.set_int_max_str_digits(0)
import bank_checks as bc
import refill_checks as rc
from mixed_forms import mul


def outside(x,q=3):
    x=abs(x)
    require(x, 'x')
    while x%2==0:x//=2
    while x%q==0:x//=q
    return x


def complete_norm(xs,q=3):
    zs=xs+[-sum(xs)]
    require(all(zs), 'all(zs)')
    G=math.gcd(*zs)
    zs=[z//G for z in zs]
    H=max(map(abs,zs)); W=math.prod(outside(z,q) for z in zs)
    return dict(R=str(F(H,W)),H=str(H),W=str(W),gcd=str(G),
                Phi=math.log2(H)-math.log2(W),height=math.log2(H))


def pulled(rows,q=3,sigma=1,g=1):
    P=K=C=0
    u0=int(rows[0]['u'])
    out=[]
    for i,r in enumerate(rows):
        C=q**r['D']*C+int(r['C'])*(1<<K)
        P+=r['D']; K+=r['k']
        u=int(r['v']); f=r['next_depth']
        require(q**P*u0+sigma*C==u<<K, 'q**P*u0+sigma*C==u<<K')
        c=q**f-(1<<(f+g)); toll=(1<<g)-1
        # Every original toll and the endpoint correction occur in B.
        A=c*q**P
        B=sigma*(c*C+(1<<K)*toll)
        G=math.gcd(A,B)
        require(G, 'G')
        a,b=A//G,B//G
        h=c*u+sigma*toll
        L=a*u0+b
        require(G*L==(1<<K)*h, 'G*L==(1<<K)*h')
        M=max(abs(a),abs(b))
        V=K+bc.v2(abs(h))-bc.v2(G) if h else None
        if h:
            require(pc.v2(L)==V, 'pc.v2(L)==V')
            require(abs(L)<=M*(u0+1), 'abs(L)<=M*(u0+1)')
            require((1<<V)<=M*(u0+1), '(1<<V)<=M*(u0+1)')
        rec=dict(N=i+1,f=f,g=g,P=P,K=K,terminal_H=pc.v2(h) if h else None,
                        A=str(a),B=str(b),gcd=str(G),source=str(u0),endpoint=str(u),
                        linear_form=str(L),V=V,height_bits=M.bit_length(),
                        gain=V-math.log2(M) if V is not None else None)
        if c*u and h:rec['terminal_norm']=complete_norm([c*u,sigma*toll],q)
        out.append(rec)
    return out


def middle(m,n,t):
    psi=[F(1)]
    for s in range(m,m+n):
        psi=mul(psi,[F(1),-t**(s//2)] if s%2==0 else [F(1),F(0),-t**s])
    return [x*t**(-(j*j//4)) for j,x in enumerate(psi)]


def main():
    out={}
    # Test the exact residue progression used in the global-potential proof.
    for d in range(2,80):
        c=3**d-(1<<(d+1)); residue=3*pow(c,-1,8)%8
        for j in (0,1,100):
            u=residue+8*j
            require(rc.H(u,d)==2 and rc.H(u,d+1)==1, 'rc.H(u,d)==2 and rc.H(u,d+1)==1')
    fixtures=bc.fixtures()
    out['original_fixtures']={f['name']:pulled(f['path']) for f in fixtures}
    for name,rs in out['original_fixtures'].items():
        print('pullback',name,[(r['N'],round(r['gain'],3)) for r in rs],flush=True)
    # Adjacent source-pulled forms have a completely explicit determinant.
    # A one-unit depth jump leaves no outside prime in this determinant.
    out['determinants']=[]
    for fixture in fixtures:
        fs=out['original_fixtures'][fixture['name']]
        d0=fixture['path'][0]['depth']
        initial=dict(A=str(3**d0-(1<<(d0+1))),B='1',gcd='1',f=d0,K=0,P=0)
        for before,after,row in zip([initial]+fs,fs,fixture['path']):
            if int(row['C'])!=1 or row['G']!=1 or row['o']!=0:continue
            d,e=before['f'],after['f']
            A,B,A1,B1=map(int,[before['A'],before['B'],after['A'],after['B']])
            det=A*B1-A1*B
            expected=(3**before['P'])*(1<<before['K'])*(3**d*(1<<(e+1))-3**e*(1<<(d+1)))
            require(det*int(before['gcd'])*int(after['gcd'])==expected, "det*int(before['gcd'])*int(after['gcd'])==expected")
            if d==e:require(det==0, 'det==0')
            elif abs(e-d)==1:
                require(outside(det)==1, 'outside(det)==1')
                require(outside(math.gcd(B,B1))==1, 'outside(math.gcd(B,B1))==1')
            rec=dict(fixture=fixture['name'],N=after['N'],d=d,e=e,determinant=str(det),
                     outside_gcd_B=str(outside(math.gcd(B,B1))))
            if det:
                rec['comparison']=complete_norm([A*B1,-A1*B])
                print('cross determinant',fixture['name'],after['N'],rec['comparison']['Phi'],flush=True)
            out['determinants'].append(rec)
    out['refill']={}
    for n in (16,128):
        r=rc.jump_fixture(31,32,n)
        u,v=map(int,r['states'][:2]); c=3**32-(1<<33)
        # This is the full primitive pair, including division by 3^31.
        A,B=c,3; L=A*u+B; V=pc.v2(L)
        require(V==33+r['refilled_H'], "V==33+r['refilled_H']")
        require((1<<V)<=max(A,B)*(u+1), '(1<<V)<=max(A,B)*(u+1)')
        out['refill'][str(n)]=dict(A=str(A),B=B,V=V,gain=V-math.log2(A),source_bits=u.bit_length())
    out['small_product']=[]
    for q,sigma in ((3,1),(3,-1),(5,1)):
        t=F(2,q); N=4;h=16
        rs=pc.rows_for_depths([h+i//2 for i in range(N+1)],[1]*N,q=q,sign=sigma)
        r=pc.case(f'degree_one_q{q}_sign{sigma}',rs,2,2,q=q,sign=sigma,prescribed_Q=[F(1),-t])
        out['small_product'].append(r)
        require(r['Q_degree']==1, "r['Q_degree']==1")
    out['mismatched_middle']=[]
    rows=fixtures[0]['path']
    for N,n in ((5,2),(6,2),(19,4)):
        m=N-n; Q=middle(m,n,F(2,3))
        failed=False
        try:pc.case(f'wrong_stair_on_deep_N{N}',rows,m,n,prescribed_Q=Q)
        except ValueError as e:
            require(str(e)=='all requested signed cancellations', "str(e)=='all requested signed cancellations'")
            failed=True
        require(failed, 'failed')
        out['mismatched_middle'].append(dict(N=N,n=n,failed_cancellation=True))
    # Original chart controls, including zero forms on genuine cycles.
    controls=bc.controls_and_repairs()['controls']
    out['controls']=[]
    for c in controls:
        rs=[dict(r,depth=r['d'],next_depth=r['dp']) for r in c['rows']]
        q=c['q'];sigma=c['sign']
        for g in (1,3):
            vals=pulled(rs,q,sigma,g)
            out['controls'].append(dict(q=q,sigma=sigma,g=g,rows=vals))
    require(F(9*(7-7),4096)==0, 'F(9*(7-7),4096)==0')
    return out
