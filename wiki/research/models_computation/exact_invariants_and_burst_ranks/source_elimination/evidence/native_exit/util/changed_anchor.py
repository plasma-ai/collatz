"""Original-priced negative-five companions on the remaining actual EOE exit."""
import json,sys
from pathlib import Path
from core import T,need
from runtime import step,RETURN_WORD,word_map,ZERO
from runtime import OUT
row=next(r for r in json.loads((OUT/'exit_panel.json').read_text()) if r['exit']=='010')
N,A=row['N'],row['A'];bits=RETURN_WORD+row['bits']
prof={d:(d,10*3**d-5) if d>=0 else (d,10-5*3**(-d)) for d in range(-128,0,2)}
hit=None
for t,p in enumerate(bits):
    prof={d:step(s,int(p)) for d,s in prof.items()}
    hs=[d for d,s in prof.items() if s==ZERO]
    if hs:hit={'clock':t+1,'offsets':hs};break
if hit:
    d=max(hit['offsets']);L=hit['clock'];M=1<<L;w=bits[:L]
    x=(pow(3,A+d,M)-5)%M;v=''
    for _ in range(L):v+=str(x&1);x=T(x)
    a,b,h=word_map(map(int,w));c,e,g=word_map(map(int,v))
    need(a*3**(-d)==c and (b-10*a)==e-5*c,'formal changed-anchor merger')
    k=A+d;ell=3*k//2
    need(k%2==0 and k>0,'negative-five power construction')
    # For d=-2: exactly one ternary factor, hence Q=(2^(N+1)-8)/3.
    # For d<=-4: raw head rank <=2^(N-3)-4<R, and kappa only reduces it.
    if d==-2:
        need(ell==N and N%6==0,'priced exceptional d=-2')
        need(pow(2,ell-2,9)==4,'v3(2^(ell)-4)=1')
        # coefficient comparison (2/3)<2^36/3^23
        need(2*3**23 <3*2**36,'strict original leading price')
    else:need(ell<=N-3,'raw negative-five price')
    hit.update(donor_word=v,source_word=w,chosen_offset=d,power_exponent=k,
               initial_negative5_head_exponent=ell)
need(hit is None,'stated finite negative-five nonmerger')
out=dict(exit='010',original_j=row['j'],N=N,A=A,hit=hit,scope_offsets=list(range(-128,0,2)),tested_clock=len(bits))
(OUT/'changed_anchor.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('N','A','original_j')} if not hit else
 {'hit':{k:v for k,v in hit.items() if k not in ('donor_word','source_word','power_exponent','initial_negative5_head_exponent')}},indent=2))
