"""Same clock word on random original sources and on full-prefix lifts."""

from paths import OUT, SLOW_PATH
from checks import require
import json
import math
import random

from ceiling_tests import LIMIT

rng = random.Random(3813797)
saved = json.loads(SLOW_PATH.read_text())
es = [(e['D'],e['K'],int(e['C'])) for e in saved['sequence']]
ns = [0]
ss = [0]
ms = [1]
for d,k,c in es:
    ns.append(ns[-1]+k)
    ss.append(ss[-1]+d)
    ms.append((3**d*ms[-1]+c) >> k)

survivors = [0]*(len(es)+1)
per_edge = [0]*len(es)
for _ in range(32):
    source = 0
    while math.gcd(source,6) != 1:
        source = rng.randrange(1 << 399, 1 << 400)
    m = source
    alive = True
    survivors[0] += 1
    for i,(d,k,_) in enumerate(es):
        product = 3**d*m
        c = (-product) % (1 << k)
        nxt = (product+c) >> k
        hit = 0 < c <= LIMIT[k] and math.gcd(m*nxt*c,6) == 1
        per_edge[i] += bool(hit)
        alive = alive and hit
        survivors[i+1] += bool(alive)
        require(nxt*(1 << ns[i+1]) <= source*(1 << 20)*3**ns[i+1], 'path_controls: nxt * (1 << ns[i + 1]) <= source * (1 << 20) * 3 ** ns[i + 1]')
        m = nxt

lift_checks = []
for _ in range(8):
    u = 6*rng.randrange(1 << 399, 1 << 400)
    source = 1+(1 << ns[-1])*u
    m = source
    retained = []
    for i,(d,k,c) in enumerate(es):
        require((-3**d*m) % (1 << k) == c, 'path_controls: -3 ** d * m % (1 << k) == c')
        m, rem = divmod(3**d*m+c,1 << k)
        require(rem == 0 and math.gcd(m,6) == 1, 'path_controls: rem == 0 and math.gcd(m, 6) == 1')
        expected = ms[i+1]+3**ss[i+1]*(1 << (ns[-1]-ns[i+1]))*u
        require(m == expected, 'path_controls: m == expected')
        require(m*(1 << ns[i+1]) <= source*(1 << 20)*3**ns[i+1], 'path_controls: m * (1 << ns[i + 1]) <= source * (1 << 20) * 3 ** ns[i + 1]')
        if i+1 in [1,2,8,16,32,64,128] and ns[-1]-ns[i+1] >= 261:
            require(m % (1 << 261) == ms[i+1] % (1 << 261), 'path_controls: m % (1 << 261) == ms[i + 1] % (1 << 261)')
            retained.append(i+1)
    lift_checks.append(dict(source_bits=source.bit_length(),
                            identical_exit_windows_at=retained))
out = dict(random_sources=32,
           prefix_survivors={str(j):survivors[j] for j in [0,1,2,3,4,8,16,32,64,128,256]},
           total_random_valid_edges=sum(per_edge),
           full_prefix_lifts=lift_checks)
(OUT/'path_control_results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2),flush=True)
