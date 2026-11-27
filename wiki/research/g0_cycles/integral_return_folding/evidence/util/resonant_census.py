"""Complete primitive mixed resonant source necklaces through fourteen macros."""
import json
from itertools import combinations
from math import gcd
from pathlib import Path


def primitive(s):
    return all(s != s[:d]*(len(s)//d) for d in range(1,len(s)) if len(s)%d==0)


def compositions(n,e):
    for cuts in combinations(range(1,n),e-1):
        p=(0,)+cuts+(n,)
        yield tuple(p[i+1]-p[i] for i in range(e))


def num_runs(ones,zeros):
    n=0;k=0
    for a,b in zip(ones,zeros):
        n=3**a*n+2**k*(3**a-2**a)
        k+=a+b
    return n


def main():
    cells={};sources=0
    for n in range(2,15):
        for mask in range(1,2**n-1):
            s=mask.bit_count();r=n-s
            if (7*r+s)%10:continue
            K,A=2*r+3*s,3*r+5*s
            delta=2**A-3**K
            if delta<=0:continue
            w=tuple((mask>>j)&1 for j in range(n))
            if not primitive(w):continue
            if w!=min(w[j:]+w[:j] for j in range(n)):continue
            src=sum(((1,1,1,0,0) if b else (1,1,0) for b in w),())
            g=gcd(numerator(src),delta)
            cells.setdefault((r,s),{}).setdefault(g,w)
            sources+=1
    records=[]
    for (r,s),classes in sorted(cells.items()):
        K,A=2*r+3*s,3*r+5*s;delta=2**A-3**K
        pending=set(classes);found={}
        for e in (1,2,3):
            if not pending:break
            for ones in compositions(K,e):
                for zeros in compositions(A-K,e):
                    n=num_runs(ones,zeros)
                    for g in tuple(pending):
                        if n%g==0:
                            tgt=sum(((1,)*a+(0,)*b for a,b in zip(ones,zeros)),())
                            require(numerator(tgt)==n and len(tgt)==A and sum(tgt)==K, 'target formula')
                            found[g]=tgt;pending.remove(g)
                    if not pending:break
                if not pending:break
        print('r,s',r,s,'gcds',sorted(classes),'unresolved',sorted(pending),flush=True)
        for g,w in classes.items():
            records.append({'r':r,'s':s,'g':g,'source_macro':''.join('B' if b else 'A' for b in w),
                            'target':''.join(map(str,found[g])) if g in found else None})
    require(sources==260 and len(cells)==6 and len(records)==7, 'complete resonant necklace domain')
    require(all(r['target'] is not None for r in records), 'every gcd class has a retained target')
    stored=json.loads((Path(__file__).resolve().parent.parent/'assets/resonant_targets.json').read_text())
    require(records==stored, 'complete retained source-target witness table')
    print('Primitive necklaces',sources,'cells',len(cells),'gcd classes',len(records),
          'unresolved',sum(r['target'] is None for r in records))
