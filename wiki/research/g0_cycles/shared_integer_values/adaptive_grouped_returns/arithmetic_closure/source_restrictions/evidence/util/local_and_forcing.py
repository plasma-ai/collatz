"""Focused checks of the local witness and bounded small-forcing cycles."""
import json
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path
REPO = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').exists())
BASE = Path(__file__).resolve().parents[1]
OUT = BASE/'output'
OUT.mkdir(exist_ok=True)
MATCHED = REPO/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence'

sys.path.insert(0, str(MATCHED))
from util.sources import Table, physical, need, domain
from util.images import section

word = json.loads((BASE/'assets/word_419h.json').read_text())
tab = Table(physical(word))
need(domain(tab.row), "complete distinct positive missing-43 source")
tab.rotate(min(range(tab.m), key=lambda i: tab.ns[i]))
s = section(tab, 0, 11)
need(s['kind'] == 'line', 'nonempty witness')
X = 14335
Y = F(int(tab.pp[11])*X+int(tab.cp[11]), 2**tab.sp[11])
A, B, C = map(F, s['old']['image']['form'])
H = A*X+B*Y+C
need(abs(H) < int(s['gap']) and H != 0, 'strict witness excludes candidate')
need(Y.denominator == 1, 'candidate follows the first path')

endpoints=(F(X),Y,2*X+1,8*Y+1)
need(endpoints == (14335,310007,28671,2480057), 'actual matched witness endpoints')
differences=[(endpoints[(i+1)%4]-endpoints[i])/s['old']['contents'][i] for i in range(4)]
need(differences == [295672,-281336,14,-2465722], 'all four content divisions pass')
need(X%3==1 and (2*X+1)%3==0, 'incoming modulo-three conditions fail')
zero=section(tab,0,1)
need(zero['base']==('11','17') and zero['direction']==('12','18')
     and zero['image']==('0','0') and (14335-11)%12!=0,
     'actual zero-image nonmembership counterexample')

real = F(int(tab.ns[0]), int(tab.q))
res = []
for p in (23, 23**2, 331):
    n, q = real.numerator, real.denominator
    need(gcd(q,p) == 1, 'actual rational is p-integral')
    res.append(dict(modulus=p, candidate=X % p, source=n*pow(q,-1,p) % p))
cleared = section(tab, 0, 11, forcing=int(tab.q), cleared=True)
need(not cleared['strict'], 'full-forcing clearing survives')
local = dict(candidate=X, Y=str(Y), H=str(H), contents=s['old']['contents'],
             base=s['base'], direction=s['direction'], image=s['image'],
             gap=s['gap'], zero_allowed=s['zero_allowed'], residues=res,
             q_bits=int(tab.q).bit_length(), clearing_survives=True)

# Corrected local-support statement: dyadic exponents in matched endpoints
# can exceed the first path's endpoint parity modulus.
extra_two = None
for i in range(25):
    for j in range(i+1, min(tab.k,i+15)):
        sec = section(tab,i,j)
        if sec['kind'] != 'line':
            continue
        dx = int(sec['direction'][0])
        v2 = (dx & -dx).bit_length()-1
        S = tab.sp[j]-tab.sp[i]
        if v2 > S+1:
            extra_two = dict(i=i,j=j,path_exponent=S,
                             x_modulus=str(dx),v2_x_modulus=v2,
                             match_i=list(map(str,tab.match[i])),
                             match_j=list(map(str,tab.match[j])))
            break
    if extra_two:
        break
local['extra_dyadic_precision_example'] = extra_two
(OUT/'local_witness.json').write_text(json.dumps(local,indent=2)+'\n')
print('LOCAL',json.dumps(local))

# Every complete forcing-q return cycle with all canonical anchors in
# 1 <= n <= 1024*q appears in this finite deterministic graph. No statement
# is made about an orbit leaving this height box.
cycles = []
tested = edges_count = 0
for q in range(1,2000,2):
    if q % 3 == 0:
        continue
    top = 1024*q
    residues = (50*q+81) % 162
    edges = {}
    for n in range(residues or 162,top+1,162):
        if gcd(n,q) != 1:
            continue
        tested += 1
        t = n+q
        v = (t & -t).bit_length()-1
        a = v-1
        z = t >> v
        numer = 3**(a+4)*z+q
        if numer % 256 != 128:
            continue
        nxt = numer//128
        if 1 <= nxt <= top:
            need(nxt % 162 == residues, 'same canonical integer residue')
            edges[n] = (nxt,a)
    edges_count += len(edges)
    done = set()
    for n in edges:
        if n in done:
            continue
        seq, seen, cur = [],{},n
        while cur in edges and cur not in done and cur not in seen:
            seen[cur]=len(seq)
            seq.append(cur)
            cur = edges[cur][0]
        if cur in seen:
            cyc = seq[seen[cur]:]
            pads = [edges[x][1] for x in cyc]
            cycles.append(dict(q=q,period=len(cyc),anchors=cyc,paddings=pads))
        done.update(seq)
out = dict(q_max=1999,normalized_anchor_ceiling=1024,
           coprime_canonical_starts=tested,edges=edges_count,cycles=cycles)
(OUT/'small_forcing.json').write_text(json.dumps(out,indent=2)+'\n')
print('SMALL_FORCING',json.dumps(out))
