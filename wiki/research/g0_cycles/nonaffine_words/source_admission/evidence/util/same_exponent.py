"""Exact finite comparison: exact source identities behind L11645 and the same-exponent pairs.

For every ordered phase pair (i,j), sign s and exponent r<=RMAX with p | 2^r x_i + s x_j,
record the segment type (m,B), the identity check, the reduced forcing and the eventual cycle.
"""
import json, sys
from math import gcd
from pathlib import Path
HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE.parents[2]/'native_traces/evidence/util'))

def need(value,message):
    if not value:
        raise ValueError(message)

from arithmetic import literal, oddpart, step, carry, conductor

RMAX = 10000
d = 2428309; p = 186793
w = [1,2,1,2,1,2,2,1,1,2,2,2,1,1,3]
K, A = len(w), sum(w)
xs = literal(w, d)
need(2**A - 3**K == d == 13*p,'source determinant')
need(p == 2**16 + 2**8*3**5 + 3**10,'cyclotomic factor')   # Phi_3(2^8,3^5)
logs = {}; a = 1
while a not in logs:
    logs[a] = len(logs); a = 2*a % p
order = len(logs)

def seg(i, j):
    m = (j - i) % K
    u = [w[(i+k) % K] for k in range(m)]
    return m, sum(u), u

rows = []
for i in range(K):
    for j in range(K):
        if i == j: continue
        m, B, u = seg(i, j)
        # exact row identity 2^B x_j = 3^m x_i + d C(u)
        need((xs[j] << B) == 3**m*xs[i] + d*carry(u),'source segment identity')
        for s in (1, -1):
            q = (-s*xs[j]*pow(xs[i], -1, p)) % p
            if q not in logs: continue
            r = logs[q]
            # type predicate: p | 2^(r+B) + s 3^m
            need((pow(2, r+B, p) + s*pow(3, m, p)) % p == 0,'source congruence')
            if r > RMAX:
                rows.append(dict(i=i,j=j,s=s,r=r,m=m,B=B,run=False)); continue
            z = oddpart(abs((xs[i] << r) + s*xs[j]))
            g = gcd(z, d); dd = d//g; zz = z//g
            # tracking length along source word from j
            y = z; n = 0; k = j
            while True:
                y2, e = step(y, d)
                if e != w[k % K] or n > 10*r: break
                y = y2; n += 1; k += 1
            seen = {}; path = []; clock = []
            while zz not in seen:
                if len(path) > 400000: raise SystemExit('guard')
                seen[zz] = len(path); path.append(zz)
                zz, e = step(zz, dd); clock.append(e)
            mu = seen[zz]; cyc = path[mu:]; word = clock[mu:]
            rot = min(range(len(word)), key=lambda t: word[t:]+word[:t])
            rows.append(dict(i=i,j=j,s=s,r=r,m=m,B=B,run=True,g=g,dd=dd,track=n,
                transient=mu,K2=len(cyc),M2=g*max(cyc),q2=conductor(word),
                A2=sum(word), word=word[rot:]+word[:rot] if len(word)<=30 else None,
                zmod13=(z//g) % 13, zbits=z.bit_length(),
                lower=(len(cyc), g*max(cyc)) < (K, max(xs)) and not (len(cyc)==1 and g*cyc[0]==d)))
(OUT/'same_exponent.json').write_text(json.dumps(dict(order=order,M=max(xs),xs=xs,rows=rows),indent=2)+'\n')
