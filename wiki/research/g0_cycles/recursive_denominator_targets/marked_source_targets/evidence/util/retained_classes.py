"""First-test centered radius three on all retained binary source classes."""
from itertools import combinations_with_replacement
from pathlib import Path
from math import gcd
import json
from phase_seeds import source, decode, rank, require
from checks import numerator, primitive
from centered_repair import sums

HERE = Path(__file__).resolve().parents[1] / "output"
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())


def find(w, rmax=3):
    d,g,c,x=source(w);k,a=len(w),sum(w);R=rank(w,g)
    centers=[v-c for v in x]
    sets={j:sums(centers,j) for j in range(rmax+1)}
    seen=set();nclosed=0
    for h in range(1,rmax+1):
        for p in range(h+1):
            for u,plus in sets[p]:
                for v,minus in sets[h-p]:
                    seed=c+u-v
                    if seed<=0 or seed in seen:continue
                    seen.add(seed)
                    ans=decode(seed,c,3,k,a)
                    if ans is None:continue
                    nclosed+=1
                    t,ys,r=ans
                    if r<R:
                        const=1-len(plus)+len(minus)
                        require(numerator(t)==sum(g*x[i] for i in plus)-sum(g*x[i] for i in minus)+const*d,'full divisor payment')
                        return {'radius':h,'plus':plus,'minus':minus,'constant':const,'seed':seed,
                                'target':t,'rank':r,'G_target':gcd(numerator(t),d)}, len(seen), nclosed
    return None,len(seen),nclosed


def run():
    rows=json.loads((ROOT/'wiki/research/g0_cycles/integral_return_folding/evidence/assets/binary_targets.json').read_text())
    out=[]
    for cell in rows:
        for item in cell['classes']:
            w=tuple(item['source'])
            root=next(w[:j] for j in range(1,len(w)+1) if len(w)%j==0 and w==w[:j]*(len(w)//j))
            d,g,c,x=source(w)
            h,n,ret=find(root)
            if h is not None:
                reps=len(w)//len(root)
                t=tuple(h['target'])*reps
                seed=h['seed']
                checked=decode(seed,c,3,len(w),sum(w))
                require(checked is not None and checked[0]==t and checked[2]<rank(w,g),'original primitive rank under repeat')
                const=h['constant'];plus=h['plus'];minus=h['minus']
                require(numerator(t)==sum(g*x[i] for i in plus)-sum(g*x[i] for i in minus)+const*d,'entire repeated divisor identity')
                h['displayed_target']=t
                h['displayed_G_target']=gcd(numerator(t),d)
            out.append({'source':w,'root':root,'K':len(w),'A':sum(w),'G':g,'c':c,
                        'source_rank':rank(w,g),'visited':n,'closed_seeds':ret,'hit':h})
    (HERE/'retained_classes.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'classes':len(out),'repeated':sum(len(r['root'])<len(r['source']) for r in out),
                      'successes':sum(r['hit'] is not None for r in out),
                      'radius_counts':{h:sum(r['hit'] is not None and r['hit']['radius']==h for r in out) for h in (1,2,3)},
                      'failures':[r for r in out if r['hit'] is None]},indent=2))

if __name__=='__main__':run()
