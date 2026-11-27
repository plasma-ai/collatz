"""Separate numerical clock laws from their finite changing-source realizers."""

from paths import OUT, SLOW_PATH
from checks import require
import json
import math


from prefix_lifts import realize


def law(mode, endpoint):
    ks = []
    for n in range(4, endpoint+1):
        if mode == 'mixed':
            total = 3 * 2**n
            q,r = divmod(total,n)
            ks.extend([q+1]*r+[q]*(n-r))
        else:
            ks.extend([n]*n)
        ks.append(2**n)
    return ks


rows = []
a = math.log2(3)
for mode in ('atomic','mixed'):
    for endpoint in (16,32,64,128):
        ks = law(mode,endpoint)
        total = sum(ks)
        # For a formal floor-saturating clock law, q_i=.049 K_i+O(1)
        # and g_i=(a-1)K_i. No integer orbit is claimed by this table.
        largest = sorted(ks,reverse=True)
        residual4 = (a-1+.049)*(total-sum(largest[:4]))/total
        rows.append(dict(kind=mode,blocks=endpoint-3,edges=len(ks),
                         N=str(total), log2N_per_edge=math.log2(total)/len(ks),
                         max_K_fraction=max(ks)/total,
                         four_deleted_floor_weight_ratio=residual4,
                         required_floor_ratio=.049))
finite = []
for mode in ('atomic','mixed'):
    for endpoint in (6,8,10):
        ks = law(mode,endpoint)
        word = []
        for k in ks:
            t = (951*k)//1000
            c = (1<<t)-(1 if t%2 else 5)
            require(c > 0 and math.gcd(c,6)==1 and c**1000 <= 1 << (951*k), 'clock_laws: c > 0 and math.gcd(c, 6) == 1 and (c ** 1000 <= 1 << 951 * k)')
            word.append((k,k,c))
        r = realize(word)
        finite.append(dict(kind=mode,blocks=endpoint-3,edges=r['edges'],N=r['N'],
                           source_bits=r['source_bits']))
out = dict(numerical_clock_laws=rows, finite_changing_source_realizers=finite)
(OUT/'clock_law_results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2),flush=True)
