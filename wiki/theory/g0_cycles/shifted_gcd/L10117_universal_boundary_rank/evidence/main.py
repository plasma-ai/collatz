"""Exact author checks. Run from the repository root:

uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/evidence/main.py

Full coverage is used in both modes. Standard-library arithmetic
and the repository Checker are required. No files are written.
This is author evidence, not an independent examination.
"""
from tools import Checker, evidence_parser

evidence_parser("Check L10117 exact obligations.").parse_args()
CHECKER = Checker(quiet=True)

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
H = {(4,5820),(5,18970),(5,19255),(5,21370),(6,101175),
     (6,102695),(6,110375),(6,110780),(6,151740),(7,766140),
     (7,771840),(7,1214095),(8,6400640),(8,10394775)}
base_asset = ROOT/'wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/assets/pair_level_five_subset.json'
BASE = {tuple(x['state']) for x in json.loads(base_asset.read_text())}
BASE |= {(1,40),(2,855),(1,0),(2,0),(3,160),(3,295),(4,1440),(4,1575),
         (4,3420),(2,40),(2,60),(3,215),(2,15),(3,3130),(2,-25),(0,-70),(0,-15)}
BASE |= {tuple(x['source']) for x in json.loads((HERE.parents[1]/'L10118_crossing_component_covers/evidence/assets/initial_consumers.json').read_text())}
checks = 0


def require(ok, why):
    global checks
    checks += 1
    if not CHECKER.check(why, bool(ok)):
        raise ValueError(why)


def v2(n):
    return (n & -n).bit_length()-1


def step(n, e):
    require(n > 5 and n % 2 == 1 and gcd(n, 5) == 1, 'positive reduced q5 input')
    x = 3*n+5
    require(v2(x) == e and e % 3 == 1, 'exact permitted exponent')
    y = x // 2**e
    require(y > 5 and (y+5) % 14 == 0 and gcd(y, 5) == 1, 'positive integral U output')
    return y


def affine(words):
    ends = []
    for j, word in enumerate(words):
        A, c = (F(1), F(0)) if j == 0 else (F(8**8), F(-6400640))
        for e in word:
            A, c = 3*A/2**e, 3*c/2**e + F(5, 14)*(1-F(2, 2**e))
        ends.append((A, c))
    return ends


def held_consumer(l,a):
    while True:
        if (l,a) in BASE or (l > 0 and (21*a == 5*(8**l-1) or (a == 0 and l%2 == 1))):
            return True
        if l < 2 or (a-15)%64:
            return False
        l,a = l-2,(a-15)//64


rows = json.loads((HERE/'assets/returns.json').read_text())
certificates = []
for z in rows:
    u, w, t = z['input'], z['source_odd_input'], z['coast']
    require(u % 1215 == 731 and w % 131072 == 873, 'original-source congruence')
    require((243*w+50005)//131072 == u, 'source supplier input')
    source = [14*w-5, 14*8**4*w-5]
    for e in (4,1,1,7,4):
        source = [step(source[0], e), step(source[1], 1)]
    require(source == [14*u-5, 14*(8**8*u-6400640)-5], 'source reaches original B1')
    n = source[:]
    exps = [0,0]
    visits = []
    state_visits = []
    first_rank = None
    for i, (e,f) in enumerate(zip(*z['word']), 1):
        n = [step(n[0], e), step(n[1], f)]
        U = [(x+5)//14 for x in n]
        exps = [exps[0]+e, exps[1]+f]
        signed = 8+(exps[0]-exps[1])//3
        low, high = (0,1) if signed > 0 else (1,0)
        if signed == 0:
            low, high = sorted((0,1), key=lambda k: U[k])
        l = abs(signed)
        a = 8**l*U[low]-U[high]
        require([l,a] == z['states'][i-1], 'independently recomputed signature')
        require(not held_consumer(l,a), 'no intermediate held consumer or legitimate lift')
        if (l,a) in H:
            visits.append([i,[l,a]])
            if first_rank is None:
                first_rank = 2**l*U[low]-256*u
        # Guard against an alternate H representation of this specific pair.
        for j,b in H:
            if any(U[1-k] == 8**j*U[k]-b for k in (0,1)):
                state_visits.append([i,[j,b]])
    require(visits == z['all_H'] == state_visits, 'first H visit, without early hidden H representation')
    low, high = z['low_path'], z['high_path']
    out = (n[low]+5)//14
    require((n[high]+5)//14 == 8**8*out-6400640, 'actual final B1 identity')
    A,c = affine(z['word'])[low]
    require(A == F(z['A']) and c == F(z['c']), 'independent affine composition')
    require(out == A*u+c, 'same ordinary input realizes affine output')
    require(A == F(3**(107+t),2**(263+t)), 'return multiplier formula')
    if t >= 160:
        require(first_rank > 0 and out > u, 'strictly increasing first H and B1 returns')
    certificates.append(dict(coast=t, steps=z['steps'], input=u, output=out,
                             source_odd_input=w, first_H=visits[0],
                             first_H_rank_difference=first_rank,
                             boundary_rank_difference=256*(out-u)))
    print('replayed', t, 'coast rows;', z['steps'], 'return rows; first H', visits[0][0],
          'increasing H', first_rank > 0, 'increasing B', out > u)

prefix = [x[:102] for x in rows[1]['word']]
prefix_ends = affine(prefix)
A0,c0 = prefix_ends[1]
require(prefix_ends[0] == (4096*A0,4096*c0), 'exact affine S(4,0) prefix endpoint')
require(A0 == F(3**102,2**246), 'prefix multiplier')
require(c0 > 0 and (c0*2**246).denominator == 1, 'positive integral prefix intercept numerator')
B0 = int(c0*2**246)
Hb = c0/A0
require(Hb.denominator == 3**82, 'reduced common shift denominator')
N = Hb.numerator
k = F(50005,2**17)
for z in rows:
    require(F(z['c']) == k+F(z['A'])*Hb, 'common shifted affine return formula')
K = 50005*3**82+2**17*N
require(8*3**265 > 3*2**421, 'first H slope increases from coast 158 onward')
require(50005*pow(2**17,-1,243)%243 == 2, 'ordinary return output source congruence')
family = dict(prefix_words=prefix, prefix_length=102, prefix_exponent_sums=list(map(sum,prefix)),
              B0=B0, H_numerator=N, H_denominator=3**82, K=K,
              certificates=certificates)
require(family == json.loads((HERE/'assets/bridge.json').read_text()), 'complete bridge and witness certificate')

# The retained repetitions use the same two original paths; the normalized
# low/high roles swap after every full B1 return.
block = next(x for x in rows if x['coast'] == 160)
for rec in json.loads((HERE/'assets/repetitions.json').read_text()):
    m,u = rec['blocks'],rec['input']
    require(u%1215 == 731 and u%2**rec['bits'] == rec['residue'], 'repeated source cylinder')
    words = [[],[]]
    for k in range(m):
        for j in (0,1):
            words[j].extend(block['word'][j^(k%2)])
    n = [14*u-5,14*(8**8*u-6400640)-5]
    previous = u
    for i,(e,f) in enumerate(zip(*words),1):
        n = [step(n[0],e),step(n[1],f)]
        if i%267 == 0:
            k = i//267
            low,high = k%2,1-k%2
            out = (n[low]+5)//14
            require((n[high]+5)//14 == 8**8*out-6400640, 'repeated B1 identity')
            require(out == rec['outputs'][k-1] and out > previous, 'each repeated return increases')
            previous = out
    print('replayed repeated blocks',m,'all increasing')
print('PASS', checks, 'checks; prefix exponent sums', family['prefix_exponent_sums'])
print('B0', B0, 'H', str(Hb), 'K bits', K.bit_length())

raise SystemExit(CHECKER.finish())
