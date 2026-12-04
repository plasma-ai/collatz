"""Complete fixed-total cycle decision by an exact minimum bound.

This searches neither a heuristic height box nor a bounded orbit census.
If a positive 3x+f cycle has n odd steps and total a, its minimum m obeys
2**a <= (3+f/m)**n. A B with (3*B+f)**n < 2**a*B**n
therefore gives m < B. Enumerate all odd m below B and their n literal
steps. Repetitions are allowed; all cycles with the specified totals occur.
"""
import json
from pathlib import Path
import sys

from paths import OUT, ROOT, EV, ASSETS, half_sources
sys.path.insert(0, str(EV))
from util.model import profile, rho


def need(condition, message):
    if not condition:
        raise AssertionError(message)


def minimum_bound(n, a, f):
    need(2**a > 3**n and f > 0, 'positive contracting cell')
    def beyond(b):
        return (3*b+f)**n < 2**a*b**n
    hi = 1
    while not beyond(hi):
        hi *= 2
    lo = hi//2
    while hi-lo > 1:
        mid = (hi+lo)//2
        if beyond(mid):
            hi = mid
        else:
            lo = mid
    need(beyond(hi) and (hi == 1 or not beyond(hi-1)), 'sharp integer product bound')
    return hi


def cell(n, a, f, minimum_ceiling=None):
    B = minimum_bound(n, a, f)
    stop = B if minimum_ceiling is None else min(B, minimum_ceiling)
    found = []
    for m in range(1, stop, 2):
        x = m
        word = []
        total = 0
        for j in range(n):
            y = 3*x+f
            e = (y & -y).bit_length()-1
            x = y >> e
            total += e
            word.append(e)
            # Every presentation at its minimum obeys these necessary bounds.
            if x < m or total+(n-j-1) > a:
                break
        else:
            if x == m and total == a:
                need((2**a-3**n)*m == f*rho(word), 'fixed point identity')
                found.append(dict(minimum=m, word=word))
    return dict(n=n, a=a, f=f, strict_bound=B, search_stop=stop,
                exhaustive_cell=stop==B, odd_starts=stop//2, cycles=found)


def main():
    result = []
    for n,a,f in ((25,40,251),(37,59,125),(9,15,2617),(10,16,1),(23,37,1),(4,7,1)):
        r=cell(n,a,f)
        result.append(r)
        print(json.dumps({k:v for k,v in r.items() if k!='cycles'} | dict(cycle_count=len(r['cycles']))), flush=True)
    need(not result[0]['cycles'], '251 absent full half cell')
    need(not result[1]['cycles'], '125 absent full half cell')
    need(result[2]['cycles'], 'positive control')
    need(all(not r['cycles'] for r in result[3:]), 'three empty ordinary control cells')
    sources=[]
    for row in half_sources():
        word=row['word']; f=row['f']
        p=profile(word)
        need(all((f*x).denominator==1 for x in p['x']), 'all actual source phases ordinary')
        need(p['x'][0].denominator==f,'actual forcing is the reduced source denominator')
        values=[int(f*x) for x in p['x']]
        for i,(x,e) in enumerate(zip(values,word,strict=True)):
            top=3*x+f
            need(x%2==1 and (top&-top)==2**e and top//2**e==values[(i+1)%len(values)],
                 'all source phases and valuations are literal')
        need(all(x.denominator==1 and x for x in p['U']), 'unit U full and nonzero')
        need(min(p['x'])>1 and len(set(p['H']))>1, 'size and variable height')
        need(len(set(p['x']))==len(word), 'primitive source')
        sources.append(dict(f=f,word=word,minimum=str(min(p['x'])),D=p['D'],M=p['M']))
    (OUT/'cycle_cells.json').write_text(json.dumps(dict(cells=result,sources=sources),indent=2)+'\n')


if __name__ == '__main__':
    main()
