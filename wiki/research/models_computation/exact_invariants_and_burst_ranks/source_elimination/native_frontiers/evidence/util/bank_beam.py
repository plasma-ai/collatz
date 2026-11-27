"""Positive construction across complete small shadow layers at S_N.

The shadow seed layers are complete; subsequent price-ranked beam layers
are explicitly pruned, so a nonhit is not a negative theorem.
"""
import argparse,json,math,time
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
from lift_core import *

ap=argparse.ArgumentParser()
ap.add_argument('--width',type=int,default=20000)
ap.add_argument('--evens',type=int,default=100)
ap.add_argument('--shadow',type=int,default=8)
args=ap.parse_args()
start=time.monotonic()
prec=800
powers=[3**j for j in range(prec+1)]
Xr=pow2source(prec)
shadow={1:''}
seeds={}
for p in range(args.shadow+1):
    seeds[p]=[(3**p,-c,0,(3**p*Xr-c)%powers[prec],prec,'',p,c,sw)
              for c,sw in shadow.items()]
    nxt={}
    for c,word in shadow.items():
        c*=2;word+='E'
        while True:
            nxt.setdefault(c,word)
            if (2*c+1)%3 or c==1:
                break
            c=(2*c+1)//3;word+='O'
    shadow=nxt

beam=[]
best=None
visits=0
layers=[]
seed_count=sum(map(len,seeds.values()))
for e in range(args.evens+1):
    beam.extend(seeds.get(e,[]))
    candidates={}
    for A,B,k,r,R,word,p,c,sw in beam:
        while True:
            visits+=1
            while k and A%3==0 and B%3==0:
                A//=3;B//=3;k-=1
            state=A,B,k
            relation=price(state)
            if relation<0:
                need(state_mod(state,4)==r%81,'independent actual donor guard')
                need(affine_sign(Fraction(A,3**k),Fraction(B,3**k))>0,'positive donor')
                out={'payer':{'shadow_p':p,'shadow_c':c,'shadow_word':sw,
                              'inverse_tail':word,'A':str(A),'B':str(B),'k':k,
                              'source_clock':'N+9','donor_clock':'N+'+str(len(word)),
                              'initial_reverse_word':'O^(N-'+str(len(sw))+') '+sw},
                     'visits':visits,'seconds':time.monotonic()-start}
                (OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
                print(json.dumps(out),flush=True)
                raise SystemExit
            if r%3:
                key=A,B,k
                if key not in candidates or candidates[key][4]<R:
                    candidates[key]=(A,B,k,r,R,word,p,c,sw)
            if r%3!=2:
                break
            need(R>1,'precision exhaustion')
            A*=2;B=2*B-3**k;k+=1
            r=((2*r-1)//3)%powers[R-1];R-=1;word+='O'
    ranked=sorted(candidates.values(),key=lambda row:math.log2(row[0])-row[2]*math.log2(3))
    kept=ranked[:args.width]
    if not kept:
        break
    rr=kept[0]
    logratio=math.log2(rr[0])-rr[2]*math.log2(3)-math.log2(512/729)
    row={'even_total':e,'candidates':len(candidates),'kept':len(kept),'best_log2_ratio':logratio}
    layers.append(row)
    if best is None or logratio<best['best_log2_ratio']:
        best={**row,'shadow_p':rr[6],'shadow_c':rr[7],'word':rr[5]}
    if e%10==0:
        print(json.dumps({**row,'visits':visits,'seconds':time.monotonic()-start}),flush=True)
    beam=[(2*A,2*B,k,2*r%powers[R],R,word+'E',p,c,sw) for A,B,k,r,R,word,p,c,sw in kept]
out={'payer':None,'seed_count':seed_count,'max_shadow_p':args.shadow,'width':args.width,
     'max_even_total':args.evens,'visits':visits,'best':best,'layers':layers,
     'seconds':time.monotonic()-start,'scope':'complete stated shadow seeds; later beam pruned, nonhit not exclusion'}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='layers'}),flush=True)
