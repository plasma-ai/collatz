"""Exact induced affine pair itinerary at the unchanged actual EOE original."""
from pathlib import Path
from fractions import Fraction as F
import json,sys
from core import need,T,val
from runtime import step,RETURN_WORD,word_map
from runtime import OUT
row=next(r for r in json.loads((OUT/'exit_panel.json').read_text()) if r['exit']=='010')
bits=RETURN_WORD+row['bits'];N,A=row['N'],row['A'];L=len(bits)
st=(3,92);rows=[];seen={st:770};cycles=[]
for t in range(770,L):
    e,c=st;u,v=3**max(-e,0),3**max(e,0)
    p=int(bits[t]);q=p^(c&1)
    nxt=step(st,p)
    h=max(u,v,abs(c));ne,nc=nxt;nh=max(3**abs(ne),abs(nc))
    rows.append(dict(t=t,state=st,p=p,q=q,next=nxt,height=h,next_height=nh))
    if nxt in seen:
        lo=seen[nxt];w=bits[lo:t+1];aa,bb,hh=word_map(map(int,w))
        fp=None if aa==hh else F(bb,hh-aa)
        cycles.append(dict(start=lo,end=t+1,state=nxt,word=w,
                           fixed_point=None if fp is None else [fp.numerator,fp.denominator],
                           slope=[aa,hh]))
    else:seen[nxt]=t+1
    st=nxt
small=[]
for x in range(1,200):
    z=27*x+92;xx,zz=x,z;tx=tz=0
    while xx!=1:xx=T(xx);tx+=1;need(tx<10000,'small control orbit')
    while zz!=1:zz=T(zz);tz+=1;need(tz<10000,'small control orbit')
    if (tx-tz)%2:small.append(dict(x=x,z=z,tau_x=tx,tau_z=tz))
out=dict(j=row['j'],N=N,A=A,length=L,rows=rows,cycles=cycles,
         phase_separated_examples=small[:12])
(OUT/'explore.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(length=L,distinct=len(seen),end=st,cycle_count=len(cycles),
                     first_cycles=cycles[:10],phase_separated_examples=small[:4],
                     max_exponent=max(abs(r['state'][0]) for r in rows),
                     max_height_bits=max(r['height'].bit_length() for r in rows)),indent=2))
