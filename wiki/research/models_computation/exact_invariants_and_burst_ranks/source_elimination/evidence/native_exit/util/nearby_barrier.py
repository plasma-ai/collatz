"""Finite proof certificate excluding every constant-shift, same-leading-term shadow merger."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
from core import need
from runtime import OUT
a0=F(452462283127,3**23)
need(a0.denominator==3**23,'exact denominator')
bounds=[F(2**e)+F(8,3)*F(8,9)**e for e in range(12)]
Bmax=max(bounds);Dmax=(Bmax-a0)//2
need(Dmax==1021,'derived exact shift cutoff')
rows=[];survivors=[]
for delta in range(0,Dmax+1):
    x=a0+2*delta;j=e=0;word=''
    while j<23 and e<=11 and x>1:
        p=x.numerator&1;word+=str(p)
        if p:x=(3*x-1)/2;j+=1
        else:x=x/2;e+=1
    if x<=1:reason='cannot return above1'
    elif e>11:reason='integer-tail cocycle would be positive'
    else:
        need(j==23 and x.denominator==1,'exact first integer entrance')
        tailI=2*e-22;limit=4*F(3,2)**(-tailI)
        if x-1>limit:reason='integer5-basin potential bound fails'
        else:
            # Remaining exact integer check only when the necessary bound permits it.
            b=x;t=odds=0;seen=set();tail=''
            while b not in (1,5,17):
                need(b not in seen and t<10000,'finite residual validation')
                seen.add(b);p=b.numerator&1;tail+=str(p);odds+=p;t+=1
                b=(3*b-1)/2 if p else b/2
            gotI=3*odds-2*t
            if b==5 and gotI==tailI:reason='admissible';survivors.append(delta)
            else:reason='exact integer tail has incompatible cycle or cocycle'
    rows.append(dict(delta=delta,odd=j,even=e,entrance=[x.numerator,x.denominator],
                     word=word,reason=reason))
need(survivors==[0],'unique zero-shift shadow match')
hist={}
for r in rows:hist[r['reason']]=hist.get(r['reason'],0)+1
out=dict(a0=[a0.numerator,a0.denominator],I=1,max_shift=Dmax,
         bounds=[[b.numerator,b.denominator] for b in bounds],
         maximum=[Bmax.numerator,Bmax.denominator],hist=hist,rows=rows,survivors=survivors)
(OUT/'nearby_barrier.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(max_shift=Dmax,hist=hist,survivors=survivors,
                     base=rows[0],max_prefix=max(len(r['word']) for r in rows)),indent=2))
