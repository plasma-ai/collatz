"""All-tail-word obstruction, with exact bounds and small exhaustive checks."""
import json
from itertools import product
from pathlib import Path
from defect_surgery import ROOT, numerator, setup, need


def compositions(n,s):
    if n==1:
        yield [s]
        return
    for first in range(1,s-n+2):
        for tail in compositions(n-1,s-first):
            yield [first]+tail


def cmax(n,s):
    return 3**(n-1)+2**(s-n+1)*(3**(n-1)-2**(n-1))


def analyze(word):
    row,es,d,cb,defect,prefix=setup(word)
    k,e=len(es),sum(es)
    covered=[]
    for r in range(k):
        tail=es[r:]
        ell,s=len(tail),sum(tail)
        fake=numerator(tail)+6*2**(s-4)
        lo,hi=3**ell-2**ell,cmax(ell,s)
        bound=max(abs(fake-lo),abs(fake-hi))
        if bound<d:
            covered.append(dict(prefix=r,tail_length=ell,tail_sum=s,
                                bound_bits=bound.bit_length(),D_bits=d.bit_length(),
                                margin=str(d-bound)))
    need(covered,'some terminal repair domain is ruled out')
    first=covered[0]
    need([r['prefix'] for r in covered]==list(range(first['prefix'],k)),
         'all longer tested prefixes retain the obstruction')
    return dict(k=k,e=e,first_excluded_prefix=first['prefix'],
                largest_excluded_tail=first['tail_length'],
                first_tail_sum=first['tail_sum'],
                tested_prefixes=k,excluded_prefixes=len(covered),
                bound_bits=first['bound_bits'],D_bits=first['D_bits'],
                first_margin=first['margin'])


for n in range(1,7):
    for s in range(max(n,4),n+7):
        values=[numerator(w) for w in compositions(n,s)]
        need(min(values)==3**n-2**n and max(values)==cmax(n,s),
             'exact extreme numerator formulas against exhaustive small words')
        # Every possible prefix ending in exponent four and forcing seven
        # has a different numerator from every unit word of these counts.
        if s-4>=n-1:
            prefixes=compositions(n-1,s-4) if n>1 else ([[]] if s==4 else [])
            for p in prefixes:
                fake=numerator(p+[4])+6*2**(s-4)
                need(fake not in values,'terminal-seven uniqueness against all small literal words')

words=json.loads((ROOT/'assets/words.json').read_text())
out={name:analyze(words[name]) for name in ('coprime_contents_61','sparse_certificates_179')}
(Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=2)+'\n')
for name,row in out.items():
    print(name,{key:row[key] for key in ('k','first_excluded_prefix','largest_excluded_tail','first_tail_sum','bound_bits','D_bits')})
print('small numerator bounds and forcing-seven uniqueness checked exactly')
