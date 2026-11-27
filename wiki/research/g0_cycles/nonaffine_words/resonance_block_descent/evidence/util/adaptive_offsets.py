"""First test of source-dependent offset selection at unchanged counts."""
from block_redistribution import carry, orbit, compositions, need
from unequal_blocks import assemble
from itertools import product
from math import gcd
from pathlib import Path
from collections import Counter
import json

OUT = Path(__file__).resolve().parents[1] / 'output'
OFFSETS = list(compositions(4,5))


def test_blocks(blocks):
    h, B = len(blocks[0]), sum(blocks[0])
    need(all(len(u)==h and sum(u)==B for u in blocks), 'equal counts')
    a,b = 3**h,1<<B
    D = 16*b**5-a**5
    cs = [carry(u) for u in blocks]
    powers = [a**(4-i)*b**i for i in range(5)]
    C = sum(c*p for c,p in zip(cs,powers))
    G = gcd(D,C)
    d = D//G
    sw = assemble(blocks,(0,0,0,0,4))
    X = orbit(sw,d)
    need(X is not None and len(set(X))==len(sw), 'primitive source')
    counts = Counter()
    witness = None
    for s in OFFSETS:
        scale = 1
        CT = 0
        for j in range(5):
            CT += cs[j]*powers[j]*scale
            scale <<= s[j]
        if CT % G:
            continue
        counts['admitted'] += 1
        tw = assemble(blocks,s)
        Y = orbit(tw,d)
        need(Y is not None, 'target whole admission')
        if len(set(Y)) > 1 and (len(set(Y)),max(Y)) < (len(X),max(X)):
            counts['useful'] += 1
            if witness is None:
                witness = dict(offsets=s,period=len(set(Y)),source_max=str(max(X)),
                               target_max=str(max(Y)))
    return dict(h=h,B=B,blocks=blocks,G=str(G),forcing=str(d),
                source_floor=min(X)//d,counts=dict(counts),witness=witness)


def main():
    controls = json.loads((OUT/'unequal_blocks.json').read_text())
    repairs = [test_blocks(tuple(map(tuple,controls[key]['blocks'])))
               for key in ('admission_failure','rank_failure')]
    census = []
    first_failure = None
    for h,B in ((3,4),(15,23),(121,191)):
        E = B-h+1
        base = (1,)*(h-1)+(E,)
        early = (2,)+(1,)*(h-2)+(E-1,)
        late = (1,)*(h-2)+(2,E-1)
        choices = (base, early, late)
        stats = Counter()
        local_failure = None
        for blocks in product(choices,repeat=5):
            r = test_blocks(blocks)
            stats['sources'] += 1
            stats['guard_min_gt_3d'] += r['source_floor'] >= 3
            stats['has_useful_target'] += r['witness'] is not None
            if r['witness'] is None and local_failure is None:
                local_failure = r
                if first_failure is None:
                    first_failure = r
        census.append(dict(h=h,B=B,stats=dict(stats),failure=local_failure))
        print(h,B,dict(stats),'first failed G', None if local_failure is None else local_failure['G'],flush=True)
    data = dict(controls=repairs,census=census,first_failure=first_failure)
    (OUT/'adaptive_offsets.json').write_text(json.dumps(data,indent=2)+'\n')
    print('controls',[(r['counts'],r['witness']) for r in repairs],flush=True)


if __name__ == '__main__':
    main()
