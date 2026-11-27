"""Source-paid dyadic divisions of phase contrasts; exact first tests."""
from pathlib import Path
from itertools import product
from math import gcd
import json
from phase_seeds import source,decode,rank,v2,require,rots
from checks import numerator
from blocked_decoder import BlockDecoder

HERE = Path(__file__).resolve().parents[1] / "output"
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())

def test(name,w):
    w=tuple(w);d,g,c,x=source(w);R=rank(w,g);k,a=len(w),sum(w)
    bd=BlockDecoder(c,k,a,h=min(12,a))
    closed=positive=0;hits=[];classes=set();unique=set()
    # Include the actual fixed-point coordinate as an additional phase.
    xx=x+[c];nn=[g*v for v in x]+[d]
    for i,j in product(range(k+1),repeat=2):
        delta=xx[i]-xx[j]
        if delta==0:continue
        for h in range(1,v2(delta)):
            z=c+(delta>>h)
            if z<=0:continue
            positive+=1
            if z in unique:continue
            unique.add(z)
            if not bd.accepts(z):continue
            ans=decode(z,c,3,k,a)
            require(ans is not None,'independent dyadic return decoder')
            t,ys,rt=ans;closed+=1
            if rt>=R:continue
            can=min(rots(t))
            if can in classes:continue
            classes.add(can)
            require((1<<h)*numerator(t)==nn[i]-nn[j]+(1<<h)*d,'full numerator dyadic identity')
            hits.append({'i':i,'j':j,'h':h,'seed':z,'target':t,'rank':rt,'G_target':gcd(numerator(t),d)})
    hits.sort(key=lambda r:r['rank'])
    return {'name':name,'source':w,'D':d,'G':g,'c':c,'source_rank':R,
            'positive_certificates':positive,'distinct_positive_seeds':len(unique),
            'closed_seeds':closed,'strict_classes':len(classes),'witnesses':hits[:20]}

def run():
    data=json.loads((HERE/'phase_seeds.json').read_text())
    cases={k:tuple(v['source']) for k,v in data.items()}
    cases['signed_first_failure']=tuple(json.loads((HERE/'first_failure.json').read_text())['first_failure']['source'])
    cases['long_word']=tuple(map(int,json.loads((HERE/'long_word.json').read_text())['word']))
    out=[test(k,w) for k,w in cases.items()]
    (HERE/'dyadic_repair.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps([{q:r[q] for q in ('name','positive_certificates','distinct_positive_seeds','closed_seeds','strict_classes')} for r in out],indent=2))
    print(json.dumps(out[-1]['witnesses'][:1],indent=2))

if __name__=='__main__':run()
