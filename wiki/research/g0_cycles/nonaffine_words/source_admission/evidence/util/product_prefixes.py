"""First test of the bounded-offset repair on ordinary integer rows."""
from collections import Counter
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
from product_codes import need,step,row_candidates


def row(a,b,c,B):
    x=a*b+c
    if min(a,b)<3 or x<=0 or 3*abs(c)>x or abs(c)>B:
        return None,'guard'
    y,e=step(x,1)
    z,f=step(y,1)
    ap,u=step(a,1)
    bp,v=step(b,1)
    cp=z-ap*bp
    if e+f!=u+v:
        return None,'clock'
    if abs(cp)>B or 3*abs(cp)>z:
        return None,'offset'
    need(3*(a+b)==9*c+2+2**e-2**(u+v)*cp,'quadratic row equation')
    return dict(a=a,b=b,c=c,x=x,e=e,f=f,ap=ap,bp=bp,cp=cp),''


def main():
    B=32
    counts=Counter()
    examples={}
    longest=[]
    states=0
    for a in range(3,512,2):
        for b in range(a,512,2):
            for c in range(-B,B+1,2):
                states+=1
                r,failure=row(a,b,c,B)
                if r is None:
                    counts['initial_'+failure]+=1
                    continue
                counts['rows']+=1
                counts['nonpositive_to_nonpositive' if c<=0 and r['cp']<=0 else 'other_signs']+=1
                need(c>0 or r['cp']<=0,'nonpositive offset cone')
                if c==0:
                    need(r['cp']<=-2,'zero offset strictly exits')
                key=('positive' if c>0 else ('zero' if c==0 else 'negative'))
                if key not in examples:
                    examples[key]=r
                rs=[r]
                aa,bb,cc=r['ap'],r['bp'],r['cp']
                for _ in range(200):
                    rr,reason=row(aa,bb,cc,B)
                    if rr is None:
                        break
                    rs.append(rr)
                    aa,bb,cc=rr['ap'],rr['bp'],rr['cp']
                else:
                    raise ValueError('uncategorized long prefix; do not call it closed')
                if len(rs)>len(longest):
                    longest=rs
                    counts['longest']=len(rs)
                    print('longest',len(rs),'start',a,b,c,'exit',reason,flush=True)
    for r in list(examples.values())+[longest[0]]:
        cs=row_candidates(r['x'],r['e'],r['e']+r['f'],1,3,B)
        need(any((v['a'],v['b'],v['c'],v['cp'])==
                 (r['a'],r['b'],r['c'],r['cp']) for v in cs),'inverse compiler row')
    return dict(bound=B,factor_max=511,states=states,counts=dict(counts),
                examples=examples,longest=longest)


if __name__=='__main__':
    out=main()
    (OUT/'product_prefixes.json').write_text(json.dumps(out,indent=2)+'\n')
    print('SUMMARY',json.dumps({k:v for k,v in out.items() if k!='longest'}),flush=True)
