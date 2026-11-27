"""Independent finite-word certificates, native controls, and inverse-tree regressions."""
from collections import deque
from pathlib import Path
import json,sys
from core import T,need,val,minimum
from runtime import RETURN_WORD
from runtime import OUT

def affine(w):
    a,b,h=1,0,1
    for p in w:
        if p=='1':a,b=3*a,3*b+h
        h*=2
    return a,b,h

def native(n,L,m=3,c=1):
    w=''
    for _ in range(L):w+=str(n&1);n=T(n,m,c)
    return w,n

fold=json.loads((OUT/'folded_return.json').read_text())
P,tail=fold['prefix'],fold['tail'];a,b,h=affine(P)
need(val(abs(b-10*a+10*h))==75,'exact reserve after prefix P')
need(len(P)==767 and len(tail)==135,'lengths')
fold_checks=[]
for r in fold['certificates']:
    j,s=r['j'],r['s'];N=181549864782+188286357654*j;A=2*N//3+2
    w=P+'011'*s+tail;L=len(w);M=1<<L
    need(native((pow(3,A,M)-10)%M,L)[0]==w,'full native folded source')
    aa,bb,hh=affine(w)
    for d in (3,31):
        v,_=native((pow(3,A+d,M)-1)%M,L);cc,ee,gg=affine(v)
        need(aa==3**d*cc and bb-10*aa==ee-cc and hh==gg,'independent folded two-word identity')
        need(A+d<=N-2 and N>=30,'original price')
        ac,bc,hc=affine(w[:-4]);dc,ec,gc=affine(v[:-4])
        need(ac==3**(d+1)*dc and bc-10*ac==3*(ec-dc)+2*hc and hc==gc,
             'covered x=3z+2 return four steps before payment')
        if s==0:
            cp,ep,gp=affine(v[:767])
            need(3**d*cp==27*a and ep-cp==27*(b-10*a)+263*h and gp==h,
                 'both offsets have exact loop base state (3,263)')
    fold_checks.append(dict(s=s,length=L,reserve=75+2*s,offsets=[3,31]))

ee=next(r for r in json.loads((OUT/'exit_panel.json').read_text()) if r['exit']=='00')
L=ee['hit']['clock'];w=RETURN_WORD+ee['bits'];M=1<<L
need(len(w)==L==777,'EE first paying calibration length')
need(native((pow(3,ee['A'],M)-10)%M,L)[0]==w,'EE fixed actual native word')
v,_=native((pow(3,ee['A']+15,M)-1)%M,L);aa,bb,hh=affine(w);cc,dd,gg=affine(v)
need(aa==3**15*cc and bb-10*aa==dd-cc and hh==gg,'EE donor direct identity')
need(ee['A']+15<=ee['N']-2,'EE original price')
ee_cert=dict(j=ee['j'],source_word=w,donor_word=v,offset=15,length=L,
             source_head_clock_add=36+L,donor_head_clock_add=15+L)

# Independently traverse the finite inverse tree by explicit states and E cost.
small=0
for H in range(2,160):
    for budget in range(4):
        q=deque([(H,0)]);seen=set();best=None
        while q:
            z,e=q.popleft()
            if (z,e) in seen:continue
            seen.add((z,e))
            if z%2==0 and z%3 and (best is None or z<best):best=z
            if e<budget:q.append((2*z-1,e+1))
            if z%3==0:q.append((2*z//3,e))
        need(best==minimum(budget,H)[0],'complete inverse grammar vs independent queue')
        small+=1

cycles={}
for m,c,start in ((3,-1,5),(3,-1,17),(5,1,13),(5,1,17)):
    n=start;xs=[]
    while n not in xs:
        xs.append(n);n=T(n,m,c)
    need(n==start and 1 not in xs,'complete disjoint positive control cycle')
    cycles[f'{m}x{c:+d}:{start}']=xs
need(native(10,3,3,-1)==('011',10),'minus control follows EOO forever at positive10')
need(native(10,3,3,1)[1]!=10,'plus loop has negative, not positive, fixed point')
need(native(11,3,3,-1)[0]=='100' and native(11,3,3,-1)[1]!=native(3,3,3,-1)[1],
     'minus map does not inherit OEE absorption')
need(native(5,6,5,1)[0]=='111100' and native(5,6,5,1)[1]!=native(1,6,5,1)[1],
     'five map does not inherit O^4EE absorption')
for m,c in ((3,-1),(5,1)):
    need(native(3,2,m,c)[0]=='10','original OO first guard fails in controls')
out=dict(folded=fold_checks,EE_certificate=ee_cert,inverse_queue_cases=small,
         controls=cycles,optimized=not __debug__)
(OUT/'final_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(folded=fold_checks,EE_length=L,inverse_queue_cases=small,controls=cycles,
                     optimized=not __debug__),indent=2))
