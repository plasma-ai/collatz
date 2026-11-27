"""Complete dyadic-normalized centered radius <=3 on the fixed long word."""
from itertools import combinations_with_replacement
from pathlib import Path
import json,time
from math import gcd
from phase_seeds import source,decode,rank,v2,require
from checks import numerator
from blocked_decoder import BlockDecoder

HERE = Path(__file__).resolve().parents[1] / "output"

def run():
    word=json.loads((HERE/'long_word.json').read_text())['word'];w=tuple(map(int,word))
    d,g,c,x=source(w);R=rank(w,g);k,a=len(w),sum(w);ds=[v-c for v in x]
    bd=BlockDecoder(c,k,a)
    sums={0:[(0,())]}
    for h in (1,2):
        sums[h]=[(sum(ds[i] for i in ids),ids) for ids in combinations_with_replacement(range(k),h)]
    def forms(h):
        if h<3:return iter(sums[h])
        return ((sum(ds[i] for i in ids),ids) for ids in combinations_with_replacement(range(k),3))
    out=[];hit=None;t0=time.monotonic()
    for radius in (1,2,3):
        checked=closed=0
        for np in range(radius+1):
            for it,(u,plus) in enumerate(forms(np)):
                for v,minus in forms(radius-np):
                    diff=u-v
                    if diff==0:continue
                    for h in range(1,v2(diff)):
                        seed=c+(diff>>h)
                        if seed<=0:continue
                        checked+=1
                        if not bd.accepts(seed):continue
                        ans=decode(seed,c,3,k,a)
                        require(ans is not None,'independent normalized three-phase decoder')
                        t,ys,rt=ans;closed+=1
                        if rt>=R:continue
                        const=(1<<h)-len(plus)+len(minus)
                        require((1<<h)*numerator(t)==sum(g*x[i] for i in plus)-sum(g*x[i] for i in minus)+const*d,'full dyadic source-paid numerator identity')
                        hit={'radius':radius,'height':h,'plus':plus,'minus':minus,'constant':const,
                             'seed':seed,'target':t,'rank':rt,'G_target':gcd(numerator(t),d)}
                        break
                    if hit:break
                if hit:break
                if it and it%100000==0:
                    print(json.dumps({'radius':radius,'positive_slots':np,'outer':it,'certificates':checked,
                                      'seconds':round(time.monotonic()-t0,2)}),flush=True)
            if hit:break
        out.append({'radius':radius,'positive_certificates':checked,'closed_certificates':closed,'complete':hit is None})
        print(json.dumps(out[-1]),flush=True)
        if hit:break
    result={'source':word,'K':k,'A':a,'G':g,'levels':out,'hit':hit}
    (HERE/'dyadic_three.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'hit':hit,'seconds':round(time.monotonic()-t0,2)}),flush=True)

if __name__=='__main__':run()
