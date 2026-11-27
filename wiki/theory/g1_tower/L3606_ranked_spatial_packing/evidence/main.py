"""Exact finite optimization and paid reset tests for ranked spatial packing.

Weights are (1,1/2,0,...). The optimizer permits all subintervals and uses
the stated finite endpoint. Its small cases are compared with exhaustive
pair enumeration. The large positive-integer control is reconstructed from
the tracked record-transport evidence, including its full pd certificate.
"""
from pathlib import Path
from fractions import Fraction as F
import importlib.util
import re
import numpy as np
from tools import Checker, evidence_parser

ROOT=Path(__file__).resolve().parents[5]
spec=importlib.util.spec_from_file_location(
    'record_control',
    ROOT/'wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/evidence/main.py')
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

def require(ok,msg):
    if not ok: raise ValueError(msg)

def intervals(n,s):
    bits=bin(n-1)[2:]; W=len(bits)
    return list(reversed([(W-x.end(),W-x.start()) for x in re.finditer('1+',bits) if x.end()-x.start()>s]))

def p2(bank,cap,s=12,price=F(1,100)):
    """Exact finite maximum, weights (1,1/2,0,...), nondecreasing phases.

    f[x] is the greatest excess of a prior one-interval ending at or below
    x. Arbitrary subintervals are allowed, so partially overlapping maximal
    runs are handled by trimming at a cut x. No infinite cutoff is inferred.
    """
    width=(bank*3**cap).bit_length()+2
    f=np.zeros(width+1,dtype=np.int32); positions=np.arange(width+1,dtype=np.int32)
    best=F(0); at=0; n=bank
    for a in range(cap+1):
        for l,K in intervals(n,s):
            ell=K-l-s
            value2=max(2*ell,2*ell+int(f[l]),K-s+int(np.max(2*f[l:K-s+1]-positions[l:K-s+1])))
            value=F(value2,2)-price*a
            if value>best: best=value; at=a
            if f[K]<ell:
                f[l+s:K+1]=np.maximum(f[l+s:K+1],positions[l+s:K+1]-l-s)
                f[K:]=np.maximum(f[K:],ell)
        n*=3
    return best,at

def brute(bank,cap,s):
    records=[]; n=bank
    for a in range(cap+1):
        for l,K in intervals(n,s):
            for u in range(l,K):
                for v in range(u+s+1,K+1): records.append((a,u,v,v-u-s))
        n*=3
    best=F(0)
    for a,l,K,e in records:
        best=max(best,e-F(a,100))
        for b,u,V,f in records:
            if a<=b and K<=u:
                best=max(best,max(e,f)+F(min(e,f),2)-F(b,100))
    return best

def small_checks():
    counts=0
    for M in range(1,24,2):
        for s in (0,1,2):
            actual=p2(M,5,s)[0]; expected=brute(M,5,s)
            require(actual==expected,f'exact all-subinterval DP M={M} s={s}')
            counts+=1
    trims=0; laws=0
    for k in range(1,8):
        for A in range(1,1<<k,2):
            for m in range(1,20,2):
                for o in range(3):
                    numerator=(m<<k)-A
                    if numerator<=0 or numerator%3**o: continue
                    B=numerator//3**o
                    for a in range(9):
                        source=3**(a+o)*B-1
                        for l,K in intervals(3**a*m,0):
                            left=l if a==0 else min(K,l+2*a)
                            if left<K:
                                length=K-left
                                require(((source>>(k+left))&((1<<length)-1))==(1<<length)-1,'trimmed transported interval')
                            trims+=1
                    if (k+A+m+o)%23==0:
                        cap=6; s=1
                        source=p2(B,cap+o,s)[0]
                        z=m; high=F(0)
                        for a in range(cap+1):
                            E=max([K-l-s for l,K in intervals(z,s)]+[0])
                            high=max(high,F(E,2)-F(101*a,100)); z*=3
                        lower=max(0,k-A.bit_length()-s)-F(o,100)+high
                        require(source>=lower,'complete finite paid packing reset')
                        laws+=1
    return dict(exhaustive_dp_cases=counts,trimmed_run_checks=trims,paid_reset_cases=laws)

def deep_chain():
    orbit,anchors,depths=mod.control(); rows=[]
    for i,(c,d) in enumerate(zip(anchors,depths)):
        cap=sum(depths[i+1:]); val,a=p2(orbit[c+d]+1,cap)
        rows.append({'i':i,'cap':cap,'P2':str(val),'at':a})
    return rows


def crt_control():
    h,L,d,d0,G,D=256,1024,128,32,160,128
    q3,q2=3**d0,1<<(D+2)
    r3=((pow(2,G,q3)-1)*pow(pow(2,G+d,q3),-1,q3))%q3
    r2=(((1<<(D+1))-1)*pow(3**d,-1,q2))%q2
    residue=r2+q2*((r3-r2)*pow(q2,-1,q3)%q3)
    modulus=q2*q3
    cap=(1<<L)//3**h
    m=residue+modulus*((cap-residue)//modulus)
    A=(1<<G)-1
    B0=(m<<(G+d))-A
    B1=3**d*m
    seed=((B0//q3)<<d0)-1
    orbit=[seed]
    while orbit[-1]!=1 and len(orbit)<30000:
        x=orbit[-1]
        orbit.append((3*x+1)//2 if x%2 else x//2)
    require(orbit[-1]==1,'complete CRT integer termination certificate')
    orbit.extend([2,1,2,1])
    anchors=(0,d0+G,d0+G+d+1)
    require(orbit[d0]+1==B0 and orbit[d0+G+d]+1==B1,'same integer reaches both banks')
    require([mod.v2(orbit[t]+1) for t in anchors]==[d0,d,D],'three exact CRT anchor depths')
    best=-10**20
    pds={}
    for t in range(len(orbit)-1,-1,-1):
        depth=mod.v2(orbit[t]+1)
        score=3*depth-2*t
        if score>=best:
            pds[t]=depth
        best=max(best,score)
    require(set(anchors)<=pds.keys(),'all three CRT anchors globally pd')
    require(min(depth for t,depth in pds.items() if t<=d0+G+d)==13,'fully deep scope through target exit')
    return p2(B0,d+D,8),p2(B1,D,8)


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker=Checker()
    counts=small_checks()
    checker.check('exhaustive finite two-rank optimization',counts['exhaustive_dp_cases']==36)
    checker.check('upper intervals survive complete paid transport',counts['trimmed_run_checks']==44567)
    checker.check('complete finite endpoint reset inequalities',counts['paid_reset_cases']==80)
    rows=deep_chain()
    checker.check('the complete matched domain is retained',
                  rows[0]=={'i':0,'cap':9752,'P2':'14897/25','at':512}
                  and rows[-1]=={'i':19,'cap':0,'P2':'506','at':0})
    checker.check('a local increase survives the expanded resource',
                  rows[4]['P2']=='29819/50' and rows[5]['P2']=='59687/100')
    checker.check('all twenty exact finite optima',len(rows)==20
                  and rows[18]['P2']=='12017/20')
    crt=crt_control()
    print('Fully deep CRT matched packing values:',crt)
    checker.check('fully deep CRT profiles retain the consumed phase price',
                  crt==((F(12236,25),256),(F(12268,25),128)))
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
