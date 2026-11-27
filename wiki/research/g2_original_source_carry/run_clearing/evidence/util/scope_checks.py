"""Countertests for overextended finite-atlas/long-run claims, with exact guards."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from random import Random
import json
OUT=Path(__file__).resolve().parents[1]/'output'
from core import require as req
def dep(w):
    c=0
    for j,b in enumerate(w):c=3*c if b=='1' else c+2**j
    return c
def pole(w):return F(dep(w),2**len(w)-3**w.count('1'))
def comp(f,g):return f[0]*g[0],f[0]*g[1]+f[1]
def fw(w):return F(3**w.count('1'),2**len(w)),F(dep(w),2**len(w))
def t1():
    rng=Random(819)
    for _ in range(300):
        n,m=(rng.randrange(1,2**40) for j in (0,1));cuts=[]
        for orig in (n,m):
            z=orig+1;o=0;rows=[];completion=F(orig+1)
            for t in range(200):
                P=F(3**o,2**t)
                if z%2==0:z=3*z//2;o+=1
                else:
                    z=(z+1)//2;Q=F(3**o,2**(t+1));completion+=F(1,2)/Q
                    req(F(z)/Q==completion,'finite completion identity')
                    rows.append((t+1,Q))
            cuts.append(rows)
        for (t,P),(s,Q) in zip(*cuts):req(F(2,3)**(s-t)/P==1/Q,'matched-even identity')
    return 300

def normal_form():
    for x0 in range(1,20000):
        x=x0;y=x0+6
        for j in range(40):
            xx=x;w=''
            for k in range(3):w+=str(xx%2);xx=(3*xx+1)//2 if xx%2 else xx//2
            ok=w in ('110','101');req(ok==(y%8 in (1,7)),'normal-form equivalence')
            if not ok:break
            s=1 if y%8==1 else -1
            yn=(9*y-s)//8
            req(yn==xx+6 and yn%9 in (1,8),'forward map')
            req((8*yn+s)//9==y and (yn-s)%9==0,'backward sign')
            x,y=xx,yn
    return 19999

def periodic():
    pairs=[(('11110111000','11110110100'),('11101110001','11011101010'),(F(1,32),F(-47,2))),
           (('110','101'),('110','011'),(F(5,2),F(6)))]
    num=0
    for us,vs,H in pairs:
        for k in range(1,6):
            for labs in product((0,1),repeat=k):
                u=''.join(us[x] for x in labs);v=''.join(vs[x] for x in labs)
                req(H[0]*pole(u)+H[1]==pole(v),'periodic pole')
                num+=1
    return num

def discontinuity():
    rows=[]
    for n in (20,40,80,160):
        m=0
        while 2**(m+1)*8**n<=9**n:m+=1
        m-=1
        h=F(2**m*8**n,9**n);req(F(1,4)<h<=F(1,2),'h bound')
        w='110'*n+'0'*m;tail=-pole(w)
        req(tail==F(4-5*F(8,9)**n+h,1-h),'tail identity')
        req(tail-4>1,'non-continuity witness')
        rows.append(dict(n=n,m=m,gain=str(1/h),tail=float(tail),limit_word_tail=4))
    return rows

def long_run_tape():
    tape='';cuts=[];stage_gains=[]
    for j in range(3,35):
        stage=('1'*(4*j)+'0'*j)*7+'1'*(4*j)+'0'*(8*(j+1))
        cuts.append(len(tape)+len(stage)-8*(j+1));tape+=stage
        g=F(3**(32*j),2**(47*j+8));req(g>1,'positive stage gain');stage_gains.append(g)
    ds=[0]*(len(tape)+1)
    for j in range(len(tape)-1,-1,-1):ds[j]=ds[j+1]+1 if tape[j]=='1' else 0
    for cut in cuts[:-1]:req(max(3*ds[j]-2*(j-cut) for j in range(cut,len(tape)))==0,'finite restriction of exact full-D-zero formula')
    req(3**32>2**50,'symbolic gain lower bound')
    return dict(stages=32,letters=len(tape),shallow_cuts=len(cuts)-1,
                formulas='stage j=(1^(4j)0^j)^7 1^(4j)0^(8(j+1)); j>=3',
                claimed_scope='formal tapes only; full-D zero follows from the written all-stage inequality')

def asynchronous_example():
    H=(F(3,4),F(1,4));K=(F(27,16),F(0))
    req(comp(K,fw('00'))==comp(fw('1001'),H),'run-exit identity')
    return dict(input='00',output='1001',initial=list(map(str,H)),final=list(map(str,K)))
if __name__=='__main__':
    r=dict(matched_even_pairs=t1(),normal_form_starts=normal_form(),periodic_pole_cases=periodic(),
           discontinuity=discontinuity(),long_runs=long_run_tape(),exit_example=asynchronous_example())
    (OUT/'scope_checks.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
