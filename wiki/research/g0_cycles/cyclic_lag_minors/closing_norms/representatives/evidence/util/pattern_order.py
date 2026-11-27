"""First test of the global order repair, with fixed declared total pairs."""
from arithmetic import OUTPUT
from collections import defaultdict
import itertools
import json
from pattern_carries import HERE, field, pair, words, depths, S

out = dict(domain=[(11,18,3),(13,21,3),(5,12,5),(7,17,5)], records=[])
for K,A,mu in out['domain']:
    seen = set()
    groups = defaultdict(list)
    D = 2**A-mu**K
    for raw in words(A,K):
        w,_=depths(raw)
        if w in seen:
            continue
        seen.add(w)
        groups[S(w,mu)%D].append(w)
    record=dict(K=K,A=A,mu=mu,D=D,words=len(seen),pairs=0,mixed_sign=[],incomparable=[])
    for vals in groups.values():
        if len(vals)<2:
            continue
        for w,v in itertools.combinations(vals,2):
            r=pair(field(w,mu,1,2),field(v,mu,1,2))
            record['pairs']+=1
            if not r['same_sign'] and len(record['mixed_sign'])<4:
                record['mixed_sign'].append(r)
            if not r['comparable'] and len(record['incomparable'])<4:
                record['incomparable'].append(r)
    out['records'].append(record)
    (OUTPUT/'pattern_order.json').write_text(json.dumps(out,indent=2)+'\n')
    print(K,A,mu,'words',len(seen),'pairs',record['pairs'],
          'mixed signs',len(record['mixed_sign']),'incomparable',len(record['incomparable']),flush=True)
