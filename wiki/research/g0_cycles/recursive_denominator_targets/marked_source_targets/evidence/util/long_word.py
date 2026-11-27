"""First fixed stress test, exact centered radius <=3; stop at a strict hit."""
from itertools import combinations_with_replacement
from pathlib import Path
import json,time
from math import gcd
from phase_seeds import source, decode, rank, require
from checks import numerator
from blocked_decoder import BlockDecoder,crosscheck

HERE = Path(__file__).resolve().parents[1] / "output"
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())

def run():
    checked=crosscheck()
    p=ROOT/'wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/assets/binary_pair_word.json'
    word=json.loads(p.read_text())['word'];w=tuple(map(int,word))
    d,g,c,x=source(w);R=rank(w,g);k,a=len(w),sum(w)
    require((k,a,g)==(306,485,1) and gcd(k,a)==1, 'fixed primitive binary input')
    require(min(x)>2*c,'all-negative unscaled forms are negative on this fixture')
    ds=[v-c for v in x]
    bd=BlockDecoder(c,k,a)
    sums={0:[(0,())]}
    for h in (1,2):
        sums[h]=[(sum(ds[i] for i in ids),ids) for ids in combinations_with_replacement(range(k),h)]
    levels=[];hit=None;t0=time.monotonic()
    for h in (1,2,3):
        seen=closed=strict=0
        for np in range(h+1):
            # All centers are positive, so all-negative nonempty forms are negative.
            if np==0:continue
            pluses=sums[np] if np<3 else ((sum(ds[i] for i in ids),ids) for ids in combinations_with_replacement(range(k),3))
            minuses=sums[h-np]
            for it,(u,plus) in enumerate(pluses):
                for v,minus in minuses:
                    z=c+u-v
                    if z<=0:continue
                    seen+=1
                    if not bd.accepts(z):continue
                    result=decode(z,c,3,k,a)
                    require(result is not None,'independent complete decoder of hit')
                    t,ys,rt=result;closed+=1
                    if rt>=R:continue
                    strict+=1;const=1-len(plus)+len(minus)
                    require(numerator(t)==sum(g*x[i] for i in plus)-sum(g*x[i] for i in minus)+const*d,'complete source-paid identity')
                    hit={'radius':h,'plus':plus,'minus':minus,'constant':const,'seed':z,
                         'target':t,'rank':rt,'G_target':gcd(numerator(t),d)}
                    break
                if hit:break
                if it and it%10000==0:
                    print(json.dumps({'radius':h,'positive_slots':np,'outer':it,'certificates':seen,'seconds':round(time.monotonic()-t0,2)}),flush=True)
            if hit:break
        levels.append({'radius':h,'tested_positive_certificates':seen,'closed_certificates':closed,
                       'complete':hit is None,'strict':strict})
        print(json.dumps(levels[-1]),flush=True)
        if hit:break
    ans={'word':word,'K':k,'A':a,'D':d,'G':g,'c':c,'source_rank':R,
         'decoder_crosschecks':checked,'levels':levels,'hit':hit}
    (HERE/'long_word.json').write_text(json.dumps(ans,indent=2)+'\n')
    print(json.dumps({'hit':hit,'seconds':round(time.monotonic()-t0,2)}),flush=True)

if __name__=='__main__':run()
