"""Positive-only beam construction at the same fractional entry.

Nonhits have no exhaustive meaning. Even letters are layered; all native
odd interruptions are retained before ranking/pruning a layer.
"""
import argparse,json,math,time
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
from lift_core import *

ap=argparse.ArgumentParser()
ap.add_argument('--width',type=int,default=3000)
ap.add_argument('--evens',type=int,default=100)
args=ap.parse_args()
start=time.monotonic()
precision=800
powers=[3**j for j in range(precision+K0+1)]
# State tuple: O count, affine constant B, exact residue, inverse word.
beam=[(0,B0,ymod(precision),'')]
visits=0
layers=[]
best=None
for e in range(args.evens+1):
    candidates={}
    for o,B,r,word in beam:
        while True:
            visits+=1
            k=K0+o
            need(o<precision-1,'beam precision exhausted')
            state=1<<(14+e+o),B,k
            if price(state)<0:
                need(state_mod(state,4)==r%81,'independent complete actual guard')
                need(affine_sign(Fraction(state[0],3**k),Fraction(B,3**k))>0,'positive actual donor')
                result={'payer':{'word':word,'e':e,'o':o,'A':str(state[0]),'B':str(B),'k':k},
                        'visits':visits,'seconds':time.monotonic()-start,'scope':'literal positive witness; search pruned'}
                (OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(result,indent=2)+'\n')
                print(json.dumps(result),flush=True)
                raise SystemExit
            if r%3!=0:
                candidates[(o,B)]=(o,B,r,word)
            if r%3!=2:
                break
            B=2*B-powers[k]
            r=((2*r-1)//3)%powers[precision-o-1]
            o+=1
            word+='O'
    ordered=sorted(candidates.values(),key=lambda row:(-row[0],row[1]/3**(K0+row[0])))
    kept=ordered[:args.width]
    if not kept:
        break
    maxo=kept[0][0]
    score=math.log(32/9)+e*math.log(2)-maxo*math.log(1.5)
    row={'e':e,'candidates':len(candidates),'kept':len(kept),'max_o':maxo,'log_leading_ratio':score}
    layers.append(row)
    if best is None or score<best['log_leading_ratio']:
        best={**row,'word':kept[0][3]}
    if e%10==0:
        print(json.dumps({**row,'visits':visits,'seconds':time.monotonic()-start}),flush=True)
    beam=[(o,2*B,(2*r)%powers[precision-o],word+'E') for o,B,r,word in kept]
result={'payer':None,'width':args.width,'even_layers':args.evens,'visits':visits,'best':best,
        'layers':layers,'seconds':time.monotonic()-start,
        'scope':'positive-only beam at h10834; pruned layers are not exclusions'}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='layers'}),flush=True)
