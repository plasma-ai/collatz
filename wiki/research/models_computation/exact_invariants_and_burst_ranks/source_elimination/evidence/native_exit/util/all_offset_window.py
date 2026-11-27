"""Complete actual power-donor window: both post-endpoint clocks at most L.

If A>=3L+3, carry bounds and 3-adic divisibility force an actual meeting
to have equal clocks and A+o=m+p. Thus the finite offset range is complete.
"""
from pathlib import Path
import json,sys,time
from core import need,T
from runtime import RETURN_WORD,step
from runtime import OUT
row=next(r for r in json.loads((OUT/'exit_panel.json').read_text()) if r['exit']=='010')
bits=list(map(int,RETURN_WORD+row['bits']));L=len(bits);N,A=row['N'],row['A']
o=sum(bits);lo=o-L;hi=o
need(L==2687 and o==1386 and (lo,hi)==(-1301,1386),"stated complete window")
# The union over every t<=L of [o_t-t,o_t] is exactly [o_L-L,o_L].
need(A+lo>0 and A+hi<=N-2,'every potentially meeting donor is positive and cheaper')
need(A>=3*L+3,'actual two-clock meetings obey the coefficient filter')
xx=(pow(3,A,1<<(L+8))-10)%(1<<(L+8))
for p in bits:
    need(xx&1==p,'actual unchanged source word by modular reconstruction')
    xx=T(xx)
pow3=[1]
for i in range(L+2):pow3.append(pow3[-1]*3)
def faststep(u,v,c,p):
    q=p^(c&1)
    if p==q:
        c=c//2 if p==0 else (3*c+u-v)//2
    elif p==0:
        v*=3;c=(3*c+u)//2
        if u%3==0:u//=3;v//=3;c//=3
    else:
        u*=3;c=(3*c-v)//2
        if v%3==0:u//=3;v//=3;c//=3
    return u,v,c
for e in range(-8,9):
    for c in range(-100,101):
        for p in (0,1):
            ee,cc=step((e,c),p)
            need(faststep(pow3[max(-e,0)],pow3[max(e,0)],c,p)==
                 (pow3[max(-ee,0)],pow3[max(ee,0)],cc),'homogeneous vs compact transition')
hits=[];start=time.monotonic()
for d in range(lo,hi+1):
    u,v=pow3[max(-d,0)],pow3[max(d,0)];c=10*v-u
    need(not (u==v and c==0),'no initial clock-zero meeting')
    for t,p in enumerate(bits,1):
        u,v,c=faststep(u,v,c,p)
        if u==v and c==0:
            hits.append(dict(d=d,clock=t));break
    if d%500==0:print('offset',d,'elapsed',round(time.monotonic()-start,3),flush=True)
need(not hits,'complete power-endpoint nonmerger')
out=dict(j=row['j'],N=N,A=A,L=L,source_odds=o,complete_d_range=[lo,hi],hits=hits,
         clock_scope='both source and power-endpoint donor clocks independently in [0,L]',
         actual_meeting_filter='A>=3L+3 forces equal clocks and A+source_odds=m+donor_odds')
(OUT/'all_offset_window.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(L=L,source_odds=o,complete_d_range=[lo,hi],hits=hits,
                     seconds=round(time.monotonic()-start,3)),indent=2))
