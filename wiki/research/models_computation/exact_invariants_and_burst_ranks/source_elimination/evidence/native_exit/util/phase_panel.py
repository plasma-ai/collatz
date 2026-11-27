"""All three negative-five phases, both exponent parities, fixed actual EOE source."""
import json,sys
from pathlib import Path
from core import T,need,val
from runtime import step,RETURN_WORD,word_map,ZERO
from runtime import OUT
row=next(r for r in json.loads((OUT/'exit_panel.json').read_text()) if r['exit']=='010')
N,A=row['N'],row['A'];bits=RETURN_WORD+row['bits']
prof={(c,d):(d,10*3**d-c) if d>=0 else (d,10-c*3**(-d))
      for c in (5,7,10) for d in range(-128,1)}
hits=[]
for t,p in enumerate(bits):
    prof={key:step(s,int(p)) for key,s in prof.items()}
    hs=[key for key,s in prof.items() if s==ZERO]
    for c,d in hs:
        k=A+d
        if c==5:
            ell=(3*k+(k%2))//2;head_c=5 if k%2==0 else 7
        elif c==7:
            ell=(3*k-(k%2))//2;head_c=7 if k%2==0 else 5
        else:
            ell=(3*k-2+(k%2))//2;head_c=5 if k%2==0 else 7
        # Head = 2^ell-head_c; canonical Q=(2/3)^v*(2^ell-head_c+1).
        v=0
        while (pow(2,ell,3**(v+1))-head_c+1)%(3**(v+1))==0:v+=1
        delta=ell-N
        ca,cb,cd=2**v,2**v*(1-head_c),3**v
        if delta>=0:ca*=2**delta
        else:cb*=2**(-delta);cd*=2**(-delta)
        # Compare coefficients of Z=2^N, then bounded constants, exactly.
        ra,rb,rd=2**36,17*2**30-4*3**23,3**23
        da,db=ca*rd-ra*cd,cb*rd-rb*cd
        need(N>abs(db).bit_length()+2,'large positive original comparison')
        paid=(da<0 or (da==0 and db<0))
        L=t+1;M=1<<L;w=bits[:L]
        x=(pow(3,k,M)-c)%M;vw=''
        for _ in range(L):vw+=str(x&1);x=T(x)
        aa,bb,hh=word_map(map(int,w));cc,ee,gg=word_map(map(int,vw))
        need(aa*3**(-d)==cc and bb-10*aa==ee-c*cc,'full formal phase merger')
        hits.append(dict(c=c,d=d,clock=L,head_exponent_offset=delta,
                         head_constant=head_c,canonical_valuation=v,paid=paid,
                         donor_word=vw))
        del prof[(c,d)]
need(len(hits)==1 and hits[0]['c']==10 and hits[0]['d']==0 and not hits[0]['paid'],
     'only unpaid source phase')
out=dict(j=row['j'],N=N,A=A,tested_clock=len(bits),offset_range=[-128,0],hits=hits)
(OUT/'phase_panel.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps([{k:v for k,v in h.items() if k!='donor_word'} for h in hits],indent=2))
