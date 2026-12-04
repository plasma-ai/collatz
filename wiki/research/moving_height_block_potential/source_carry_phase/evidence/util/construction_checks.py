"""Exact first tests of the proposed bounded carry Bellman construction.

The collision tests concern the proposed compressed recognizer, not HIGH.
The DAG test concerns a spectral-radius-to-payment implication, not descent.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

UTIL = Path(__file__).resolve().parent
sys.path.insert(0, str(UTIL.resolve()))
from terminal_lattice import literal_block, decode_carry, word, recover, recognized_middle

OUT = Path(__file__).resolve().parents[1]/'output'

def need(b, why):
    if not b:
        raise AssertionError(why)

def replay():
    cases = [(x, 3, 1) for x in [1723519,1224961663,2081751768559,
        6852539645233079741799,7219136416377236271195,(1 << 3000)-1,
        4934522710657,493122600554790303]]
    cases += [(x,a,s) for a,s,x in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(5,1,27)]]
    rows = []
    L = F(158497,100000)
    need(3**100000 < 2**158497, 'rational upper bound for log2(3)')
    G16 = (L**16-1)/(L-1)
    need(G16 < 2710, 'geometric bound')
    for x,a,s in cases:
        n=x; T=A=C=0; first=None; bs=[]
        for j in range(1,33):
            if n==1:
                break
            H=n.bit_length()-1
            y,t,D,c=literal_block(n,a,s)
            need(t<=H+1, 'finite block clock')
            need(y < 2*a**(H+1), 'native endpoint bound')
            if a==3:
                Hp=y.bit_length()-1
                need(Hp+1 <= L*(H+1)+2, 'height bound')
                need(D < (1+L)*(H+1), 'shortcut time bound')
            C=a**t*C+(1 << A)*c; T+=t; A+=D
            need(y*(1 << A)==a**T*x+C, 'cumulative original-source carry')
            if y<x and first is None:
                first=j
            bs.append(dict(j=j,H=H,t=t,D=D,T=T,A=A,endpoint=str(y),below_original=y<x))
            n=y
        if a==3:
            for row in bs[:16]:
                need(row['T'] < 12000*x.bit_length(), 'uniform sixteen-block odd-step bound')
        rows.append(dict(x=str(x) if x.bit_length()<100 else '2^3000-1',a=a,s=s,first=first,blocks=bs))
    need([r['first'] for r in rows[:8]]==[7,8,12,3,3,4,14,16], 'retained original descents')
    need(all(r['first'] is None for r in rows[8:]), 'native controls do not descend')
    return dict(log_upper=str(L),geometric16=str(G16),cases=rows)

def collisions():
    rows=[]
    for a in (3,5):
        for d in (2,3,4):
            for m in (4,6,8):
                for q in (1,2,4):
                    M=100*q; e=98*q
                    c0=(a**e-2**e)//(a-2)
                    G=1 << (e-1)
                    c1=c0+G
                    delta=2*a**d
                    W=1 << (M-m)
                    need(min(G,W)>2*delta, 'large collision regime')
                    if c0%W+delta<W:
                        good,bad=c0,c0+delta
                    else:
                        good,bad=c1,c1-delta
                    need(c0<bad<c1, 'bad carry lies in exact first gap')
                    need(good%a**d==bad%a**d, 'equal odd-modulus residue')
                    need(good//W==bad//W, 'equal absolute normalized-carry bucket')
                    need(decode_carry(good,e,M,a) is not None, 'valid carry')
                    need(decode_carry(bad,e,M,a) is None, 'phantom carry')
                    need(good%2==bad%2==1, 'both candidates have an odd original')
                    X=[]
                    for c in (good,bad):
                        x=(1 << M)+(-c*pow(a**e,-1,1 << M))%(1 << M)
                        z=(a**e*x+c)//(1 << M)
                        need(x%2==1 and x.bit_length()-1==M, 'same source height and odd parity')
                        need(z*(1 << M)==a**e*x+c, 'exact integral candidate endpoint')
                        need(a**e >= 1 << M, 'both homogeneous expansion guards hold')
                        X.append(str(x))
                    rows.append(dict(a=a,d=d,m=m,M=M,e=e,good=str(good),bad=str(bad),bucket=str(good//W),residue=good%a**d))
                    rows[-1]['odd_original_candidates']=X
    # Keep the named x97 rejection, independently of buckets.
    x,h,k=97,6,4
    bits,actual_k,z,_=word(x,h,3,1)
    k=actual_k
    suffix=[1,0]
    candidate,detail=recover(x,h,k,[1],suffix)
    positions,required=recognized_middle(x,h,k,[1],suffix,candidate)
    need(candidate==124 and z==125 and required==6 and positions is None, 'x97 exact rejection')
    return dict(rows=rows,x97=dict(x=x,h=h,k=k,actual=z,false=candidate,required=required,details=detail))

def dag():
    # Unit weighted chain of length N, terminal payoff 1. M has spectral radius
    # zero, while its exact start-to-terminal transfer is 1 at every N.
    rows=[]
    for N in (2,3,4,8,32):
        theta=F(1,2)
        phi=[theta**(i-N) for i in range(N+1)]
        need(all(phi[i+1]<=theta*phi[i] for i in range(N)), 'Bellman inequality')
        need(phi[-1]>=1, 'terminal domination')
        need(theta**N*phi[0]==1, 'required initial norm cancels nominal decay')
        need(theta**N*(N+1)<1 if N>=3 else True, 'false state-count prefactor')
        rows.append(dict(length=N,theta=str(theta),phi_start=str(phi[0]),phi_terminal=str(phi[-1]),nominal_state_count_payment=str(theta**N*(N+1)),actual_payment=1))
    return rows

def explicit_state_collision():
    """Same state, actual total count, actual prefix and native core admission."""
    rows=[]
    for x in (737,895):
        h=9
        bits,k,native_z,_=word(x,h,3,1)
        suffix=[1,1,1]
        z,info=recover(x,h,k,[1],suffix)
        positions,C=recognized_middle(x,h,k,[1],suffix,z)
        Cs=19  # terminal shortcut word 111
        raw=3*z+1 if z&1 else z
        val=(raw&-raw).bit_length()-1
        y=raw>>val
        actual_y,t,A,_=literal_block(x)
        H=(3**t*x).bit_length()-1-A
        EPS=1 << 44
        admitted=(100*k<99*h and (EPS+1)*3**(k+1)>1 << (h+45)
            and (EPS+1)*3**t>=EPS*(1 << A) and H>=h)
        need(admitted and k==7 and info['certified'], 'actual-count native-core input with isolated candidate')
        row=dict(C=C,Cs=Cs,Cs_mod27=Cs%27,bucket=C//2,x=x,h=h,k=k,
            prefix=[1],suffix=suffix,M=5,e=3,z=z,y=y,
            xref=str(F((1 << h)*z,3**k)),guard=y*3**k>=(1 << h)*z,
            native_k=k,native_z=native_z,native_suffix=bits[-3:],
            native_first_block=[actual_y,t,A,H],admitted=admitted,
            interval_certified=info['certified'],membership=positions)
        rows.append(row)
    need([(r['Cs_mod27'],r['bucket'],r['guard']) for r in rows]==[(19,29,True)]*2,
         'same complete proposed compressed state')
    need(rows[0]['C']==58 and rows[0]['native_z']==3158 and
         rows[0]['membership'] is not None,'valid native candidate')
    need(rows[1]['C']==59 and rows[1]['z']==3833 and rows[1]['native_z']==3827 and
         rows[1]['membership'] is None,'invalid candidate rejected only with exact carry')
    return rows

if __name__=='__main__':
    data=dict(replay=replay(),collisions=collisions(),dag=dag(),
              explicit_state_collision=explicit_state_collision())
    (OUT/'construction_checks.json').write_text(json.dumps(data,indent=2))
    (OUT/'explicit_collision.json').write_text(json.dumps(data['explicit_state_collision'],indent=2))
    print(json.dumps(dict(descents=[(r['x'],r['a'],r['s'],r['first']) for r in data['replay']['cases']],carry_collisions=len(data['collisions']['rows']),x97=data['collisions']['x97'],dag=data['dag']),indent=2))
    print('PASS exact construction countertests and bounded-height replay')
