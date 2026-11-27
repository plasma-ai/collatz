"""Seek a true odd-content obstruction before the candidate leaves its prefix.

The candidate must pass incoming mod three,
all prefix minimum inequalities and every endpoint parity/mod-three row.
"""
import json
import random
import sys
from fractions import Fraction as F
from pathlib import Path
REPO = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').exists())
BASE = Path(__file__).resolve().parents[1]
OUT = BASE/'output'
OUT.mkdir(exist_ok=True)
MATCHED = REPO/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence'

sys.path.insert(0, str(MATCHED))
from util.sources import physical, domain, Table, need
from util.images import section

rng = random.Random(1943)
N, A = 419, 1189
counts = dict(words=0,domain=0,candidate_below_bound=0,incoming_pass=0,
              prefix_minimum_pass=0,base_rows_pass=0,extra_content=0,strict=0)
examples = []
for attempt in range(100):
    cuts = sorted(rng.sample(range(A+N-1),N-1))
    w = [b-a-1 for a,b in zip([-1]+cuts,cuts+[A+N-1])]
    row = physical(w)
    counts['words'] += 1
    if not domain(row):
        continue
    counts['domain'] += 1
    shift = min(range(len(row['nums'])),key=lambda i:row['nums'][i])
    es = row['es'][shift:]+row['es'][:shift]
    U = F(row['k']*2**row['e'],3*int(row['d']))
    jstar = S = cp = 0
    while 2**(S+1) <= U:
        cp = 3*cp+2**S
        S += es[jstar]
        jstar += 1
    mod = 2**(S+1)
    r = ((2**S-cp)*pow(3**jstar,-1,mod)) % mod
    if not (5 <= r < U):
        continue
    counts['candidate_below_bound'] += 1
    if r % 3 != (-1)**(es[-1] % 2) % 3:
        continue
    counts['incoming_pass'] += 1
    values = [r]
    while len(values) <= len(es):
        x = values[-1]
        y = 3*x+1
        v = (y & -y).bit_length()-1
        if v != es[len(values)-1]:
            break
        values.append(y >> v)
    dev = len(values)-1
    need(dev >= jstar, 'candidate has its prescribed collapsed prefix')
    if min(values[:jstar+1]) < r:
        continue
    counts['prefix_minimum_pass'] += 1
    tab = Table(row)
    tab.rotate(shift)
    found = []
    for i in range(dev):
        for j in range(i+1,dev+1):
            X,Y = F(values[i]),F(values[j])
            ux,vx = tab.match[i]
            uy,vy = tab.match[j]
            ends = (X,Y,ux*X+vx,uy*Y+vy)
            inc = [tab.es[(cut-1)%tab.m] for cut in (i,j,i+tab.k,j+tab.k)]
            if not all(x.denominator==1 and x.numerator % 2 == 1
                       and x.numerator % 3 == (-1)**(e%2) % 3
                       for x,e in zip(ends,inc)):
                continue
            counts['base_rows_pass'] += 1
            sec = section(tab,i,j)
            gs = sec['old']['contents']
            diffs = [(ends[(t+1)%4]-ends[t])/gs[t] for t in range(4)]
            need(diffs[0].denominator == diffs[2].denominator == 1,
                 'parallel-path contents are automatic')
            bad = [t for t in (1,3) if diffs[t].denominator != 1]
            if not bad:
                continue
            counts['extra_content'] += 1
            if sec['kind']=='line':
                aa,bb,cc=map(F,sec['old']['image']['form'])
                H=aa*X+bb*Y+cc
                strict = abs(H)<int(sec['gap']) and (H!=0 or not sec['zero_allowed'])
            else:
                H=None
                strict=True
            counts['strict'] += bool(strict)
            found.append(dict(i=i,j=j,contents=gs,bad_edges=bad,
                              normalized_diffs=list(map(str,diffs)),
                              H=str(H),kind=sec['kind'],strict=bool(strict),
                              gap=sec.get('gap'),base=sec.get('base'),
                              direction=sec.get('direction')))
    examples.append(dict(attempt=attempt,candidate=r,jstar=jstar,deviation=dev,
                         witnesses=found[:3]))
    print('qualified attempt',attempt,'candidate',r,'extra contents',len(found),flush=True)
    if found:
        (OUT/'cross_content_word.json').write_text(json.dumps(w)+'\n')
        break
    if len(examples)>=8:
        break
out=dict(counts=counts,examples=examples)
(OUT/'cross_content.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2),flush=True)
