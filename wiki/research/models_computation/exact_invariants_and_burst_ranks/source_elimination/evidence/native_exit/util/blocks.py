"""Maximal common-parity blocks and native charge failures on one actual original."""
from pathlib import Path
from fractions import Fraction as F
import json,sys
from core import need,T,val
from runtime import step,RETURN_WORD,word_map
from runtime import OUT
data=json.loads((OUT/'explore.json').read_text());rows=data['rows'];by_t={r['t']:r for r in rows}
source=next(r for r in json.loads((OUT/'exit_panel.json').read_text()) if r['exit']=='010')
bits=RETURN_WORD+source['bits'];A=source['A'];N=source['N'];L=len(bits)
# Exact positive values reduced modulo sufficient powers of 2 give the actual common length.
mod=1<<(L+64)
x=(pow(3,A,mod)-10)%mod;z=(pow(3,A+3,mod)-1)%mod
actual={}
for t in range(L):
    if t>=770:
        delta=z-x;need(delta!=0,'nonmerged modular values')
        actual[t]=val(abs(delta),2)
        need(actual[t]<L+64-t,'exact valuation within remaining modular precision')
        need(x&1==by_t[t]['p'] and z&1==by_t[t]['q'],
             'native modular values agree with both pair parities')
    x=T(x);z=T(z)
blocks=[];t=770
while t<L:
    r=actual[t]
    if t+r>=L:break
    for k in range(r):need(by_t[t+k]['p']==by_t[t+k]['q'],'full common block')
    need(by_t[t+r]['p']!=by_t[t+r]['q'],'first opposite parity')
    end=t+r+1
    if end>=L:break
    st=by_t[t]['state'];en=by_t[end]['state'];aa,bb,hh=word_map(map(int,bits[t:end]))
    rec=dict(start=t,end=end,common=r,next_common=actual[end],word=bits[t:end],
             state=st,next=en,height=by_t[t]['height'],next_height=by_t[end]['height'],
             slope=[aa,hh],carry=bb)
    blocks.append(rec);t=end
failures=[b for b in blocks if b['next_height']>b['height'] and b['next_common']>=b['common']
          and b['slope'][0]>=b['slope'][1]]
# The terminal envelope R*v-u+c is a sufficient value bound at companion 1.
def envelope_coeff(st):
    e,c=st;u,v=3**max(-e,0),3**max(e,0)
    return v,c-u
examples=[]
for b in blocks[:12]:examples.append({**b,'terminal_envelope_before':envelope_coeff(b['state']),
                                     'terminal_envelope_after':envelope_coeff(b['next'])})
out=dict(j=source['j'],blocks=blocks,coordinatewise_failures=failures[:8],first_blocks=examples)
(OUT/'blocks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(block_count=len(blocks),first_blocks=examples[:3],coordinatewise_failures=failures[:4]),indent=2))
need(any(b['start']==1043 and b['end']==1045 and b['state']==[14,-5249998] and b['next']==[13,-5930402] for b in failures),'stated native blockwise counterexample')
