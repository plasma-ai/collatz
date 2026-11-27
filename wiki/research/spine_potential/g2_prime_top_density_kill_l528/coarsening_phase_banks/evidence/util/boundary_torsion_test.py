"""Cheap exact test of smooth firing multiplicity in the complete phase alphabet.

Subsets of rows are formal incidence controls. Actual histories and full images
are tested separately in multithreshold_test.py; no subset is called realized.
"""

import json
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from .common import output_path

from .multijump_test import need, orbit
from .multithreshold_test import columns, full, kernel, phase_rows, rational_level


def boundary_row(data,palette,start,z):
    descriptions=[(a,start,3,z) for a in palette]
    descriptions += [(a,start-1,4,2*z-1) for a in palette]
    levels=[rational_level(zz,a) for a,t,b,zz in descriptions]
    counts=[-level-data[a]['Op'][t] for (a,t,b,zz),level in zip(descriptions,levels)]
    omega=max(counts)
    return [3**(omega-count)*(zz/(a*b*Q(3)**level)).__floor__()
            for (a,t,b,zz),level,count in zip(descriptions,levels,counts)]+[1]


def alphabet(palette,seed=1109431399,start=33):
    data={a:orbit(seed,'self',a) for a in palette}
    cuts,ideal=phase_rows(data,palette,start)
    scale=1
    while scale < 10*max(palette):
        scale *= 3
    rows=list(ideal)
    labels=[f'cell {cut}' for cut in cuts[:-1]]
    for cut in cuts[:-1]:
        while (cut*scale).denominator != 1:
            scale *= 3
        row=boundary_row(data,palette,start,cut*scale)
        if row not in rows:
            rows.append(row)
            labels.append(f'even boundary {cut}')
    return rows,labels


def smooth(n):
    vals=[]
    for p in (2,3):
        v=0
        while n and n%p == 0:
            n //= p
            v += 1
        vals.append(v)
    return vals


def test(palette):
    rows,labels=alphabet(palette)
    width=len(rows[0])
    need(len(rows) <= 15, 'bounded exhaustive formal first test')
    histogram=Counter()
    best=[]
    maximum=[-1,-1]
    subsets=0
    for size in range(1,min(width,len(rows))+1):
        for indices in combinations(range(len(rows)),size):
            basis=kernel([rows[i] for i in indices],width)
            subsets += 1
            if not basis:
                continue
            for j,row in enumerate(rows):
                if j in indices:
                    continue
                values=[sum(c*x for c,x in zip(gamma,row)) for gamma in basis]
                target=gcd(*values)
                if not target:
                    continue
                histogram[target] += 1
                valuations=smooth(target)
                if any(v>b for v,b in zip(valuations,maximum)):
                    maximum=[max(v,b) for v,b in zip(valuations,maximum)]
                    best.append(dict(constraints=list(indices),target_row=j,
                                     target=target,valuations=valuations,
                                     kernel=basis,images=values))
    return dict(palette=palette,rows=rows,labels=labels,subsets=subsets,
                target_histogram=dict(histogram),maximum_valuations=maximum,witnesses=best)


def main():
    results=[test(p) for p in ([1],[1,5],[1,5,7])]
    lifts=[]
    seed,start,palette=1109431399,33,[1,5,7]
    data={a:orbit(seed,'self',a) for a in palette}
    for gamma in ([1,-12,3,0,-4,3,0],[-2,-2,3,0,0,3,-1]):
        checked=[]
        for shift in range(len(data[1]['z'])-start):
            rr=columns(data,palette,start,shift)
            if rr is None:
                break
            image=full(rr,gamma,seed+1)
            checked.append(image['value'])
            if image['value']:
                lifts.append(dict(seed=str(seed),start=start,gamma=gamma,first_firing=shift,
                                  prefix_values=checked,full_image=image))
                break
    output=dict(scope='complete finite formal row subsets; displayed source lifts are finite and keep their actual first firing',results=results,actual_lifts=lifts)
    output_path(__file__).write_text(json.dumps(output,indent=2)+'\n')
    for r in results:
        print({k:v for k,v in r.items() if k not in ('rows','labels','witnesses')})
    print(json.dumps(lifts,indent=2))


if __name__ == '__main__':
    main()
