"""Full same-source, signed two-bank replay and the net-residual control."""
from pathlib import Path
from fractions import Fraction as F
import json
import math
import sys
from ledger_checks import need, out, norm

HERE=Path(__file__).parent
sys.set_int_max_str_digits(0)
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)


def vq(n,q):
    v=0
    while n%q==0:
        n//=q
        v+=1
    return v


def bezout(x,t):
    old_r,r=x,t
    old_s,s=1,0
    old_v,v=0,1
    while r:
        k=old_r//r
        old_r,r=r,old_r-k*r
        old_s,s=s,old_s-k*s
        old_v,v=v,old_v-k*v
    if old_r<0:
        old_r,old_s,old_v=-old_r,-old_s,-old_v
    need(old_r==1 and old_s*x+old_v*t==1,"primitive arc Bezout lift")
    return old_s,old_v


def lg(x):
    return math.log2(x.numerator)-math.log2(x.denominator) if isinstance(x,F) else math.log2(abs(x))


def replay(name,rs,q,sign):
    rows=[{k:int(v) if isinstance(v,str) and v.lstrip('-').isdigit() else v for k,v in row.items()} for row in rs]
    P=K=0
    tags=[]
    for i,row in enumerate(rows):
        tags.append(dict(index=i,binary_clock=K,prefix_phase=P,next_phase=P+row['D'],
                         toll=row['C'],sign=sign,bank=row['u'],endpoint=row['v']))
        P+=row['D']; K+=row['k']
    U=rows[0]['u']; endpoint=rows[-1]['v']
    for tag in tags:
        tag['phase']=P-tag['next_phase']
        tag['value']=sign*(1<<tag['binary_clock'])*q**tag['phase']*tag['toll']
    X=q**P*U; T=sum(tag['value'] for tag in tags); Z=(1<<K)*endpoint
    need(X+T==Z,"complete same-source prefix")
    g=math.gcd(X,T); x,t,z=X//g,T//g,Z//g
    pureq=53
    puretwo=84 if q==3 else 123
    need(vq(x,q)>=pureq,"available native phase")
    h=out(x,q)*(1<<puretwo)*q**(vq(x,q)-pureq)
    a,b=x-h,z-h
    need(h not in (0,x,z),"all residuals nonzero")
    triples=[[x,-h,-a],[a,t,-b],[h,b,-z]]
    gs=[math.gcd(*c) for c in triples]
    primitive=[[v//gg for v in c] for c,gg in zip(triples,gs)]
    need(primitive[0]==[q**pureq,-(1<<puretwo),(1<<puretwo)-q**pureq],"selected mixed-phase vertex")
    need(all(math.gcd(gs[i],gs[j])==1 for i in range(3) for j in range(i)),"valuation refunds coprime")
    r,s,v=h//(gs[0]*gs[2]),a//(gs[0]*gs[1]),b//(gs[1]*gs[2])
    G=out(math.prod(gs),q); V=out(r*s*v,q)
    H0=max(abs(x),abs(t),abs(z))
    Hs=[max(map(abs,c)) for c in primitive]; Hprod=math.prod(Hs)
    Ns=[norm(c,q) for c in triples]
    need(math.prod(Ns)/norm([x,t,-z],q)==F(Hprod,H0*G*V*V),"L3871 complete price")
    original=[X]+[tag['value'] for tag in tags]+[-Z]
    R0=norm(original,q); Q=R0/math.prod(Ns)
    need(Q**20>2**K,"chosen complete circuit price exceeds K/20")
    aa,bb=bezout(x,t); A=h*aa; B=h*bb
    need(A*X+B*T==g*h,"integer original-column lift")
    rec=dict(name=name,q=q,sign=sign,source=U,K=K,P=P,endpoint=endpoint,
             original_columns=original,tags=tags,arc_gcd=g,x=x,t=t,z=z,h=h,a=a,b=b,
             vertex_gcds=gs,primitive=primitive,residual_out_parts=[out(r,q),out(s,q),out(v,q)],
             G=G,V=V,heights=Hs,lift_A=A,lift_B=B,
             lift_absolute_mass=abs(A*X)+abs(B*T),
             original_norm=str(R0),full_ratio=str(Q),
             phi_original=lg(R0),vertex_phi=[lg(n) for n in Ns],
             vertex_height=[lg(H) for H in Hs],
             full_D=lg(Q),full_S=lg(Hprod),full_price=lg(Q)+lg(Hprod)/64,
             selected_price=lg(R0)-lg(Ns[0])+lg(Hs[0])/64,
             D_gt_K_over_20=(Q**20>2**K))
    return rec


if __name__=='__main__':
    fs=json.loads((HERE.parent/'assets/fixtures.json').read_text())
    data=[replay(name,fs[name],q,sign) for name,q,sign in
          [('stair14',3,1),('stair8_q3_s-1',3,-1),('stair8_q5_s1',5,1)]]
    # Two disjoint corrected views cannot be combined by canceling their prices.
    L=12; N=1<<(2*L); R=(1<<L)-1
    need((N+R)&((1<<L)-1)==(1<<L)-1,"first new run")
    need(((N-R)>>L)&((1<<L)-1)==(1<<L)-1,"second disjoint new run")
    need(N&((1<<(2*L))-1)==0,"neither run belongs to the source")
    result=dict(circuits=data,net_residual_counterexample=dict(L=L,N=N,R1=R,R2=-R,
                  supports=[[0,L],[L,2*L]],source_bank=N+1))
    (OUTPUT/'phase_window_replay.json').write_text(json.dumps(result,indent=1)+"\n")
    print(json.dumps([{k:c[k] for k in ('name','q','sign','K','P','phi_original','full_D','full_S','full_price','selected_price','D_gt_K_over_20')} for c in data],indent=1))
