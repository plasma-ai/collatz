"""Exact decision of the size-preserving period-shortening repair at f=251.

This is a bounded target decision on one retained source, not a discovery
census. min(x)>f forces 3**n < 2**a < 4**n. For each n<50 this gives
finitely many a, and the exact minimum bound supplies all candidate minima.
"""
import json
from pathlib import Path
from cycle_cells import need, minimum_bound

from paths import OUT, ROOT, EV, ASSETS, half_sources


def literal_cycle(m,f):
    x=m;word=[];xs=[]
    while x not in xs:
        xs.append(x);top=3*x+f;e=(top&-top).bit_length()-1
        word.append(e);x=top>>e
        need(len(word)<10000,'recorded short witness returns')
    cut=xs.index(x)
    return dict(f=f,values=xs[cut:],word=word[cut:])


def main():
    f=251;rows=[];found=[]
    for n in range(2,50):
        a0=(3**n).bit_length()
        for a in range(a0,2*n):
            B=minimum_bound(n,a,f); starts=0
            for m in range(f+2,B,2):
                starts+=1;x=m;total=0;word=[]
                for j in range(n):
                    top=3*x+f;e=(top&-top).bit_length()-1
                    x=top>>e;total+=e;word.append(e)
                    if x<m or total+n-j-1>a:break
                else:
                    if x==m and total==a:
                        found.append(dict(n=n,a=a,minimum=m,word=word))
            rows.append(dict(n=n,a=a,strict_bound=B,odd_starts=starts))
    witnesses=[literal_cycle(91,251),literal_cycle(47,125)]
    need(not found,'no size-preserving shorter cycle at forcing 251')
    need(len(rows)==484 and sum(r['odd_starts'] for r in rows)==530111,'complete period and total domain')
    need(max(r['strict_bound'] for r in rows)==299214,'largest exact cell minimum bound')
    need(len(witnesses[0]['word'])==40 and min(witnesses[0]['values'])==91,'251 genuine shorter witness')
    need(len(witnesses[1]['word'])==19 and min(witnesses[1]['values'])==47,'125 genuine shorter witness')
    result=dict(f=f,source_period=50,minimum_condition='minimum > forcing',cells=rows,
                total_odd_starts=sum(r['odd_starts'] for r in rows),found=found,shorter_witnesses=witnesses)
    (OUT/'shorter_cells.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(cells=len(rows),odd_starts=result['total_odd_starts'],max_bound=max(r['strict_bound'] for r in rows),
                         found=found,shorter_witnesses=[dict(f=r['f'],period=len(r['word']),total=sum(r['word']),minimum=min(r['values'])) for r in witnesses])),flush=True)


if __name__=='__main__':main()
