"""Exact author checks. Run from the repository root:

uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10118_crossing_component_covers/evidence/main.py

Full coverage is used in both modes. Standard-library arithmetic
and the repository Checker are required. No files are written.
This is author evidence, not an independent examination.
"""
from tools import Checker, evidence_parser

evidence_parser("Check L10118 exact obligations.").parse_args()
CHECKER = Checker(quiet=True)

import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
base_asset = ROOT/'wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/assets/pair_level_five_subset.json'
BASE = {tuple(z['state']) for z in json.loads(base_asset.read_text())}
BASE |= {(1,40),(2,855),(1,0),(2,0),(3,160),(3,295),(4,1440),(4,1575),
         (4,3420),(2,40),(2,60),(3,215),(2,15)}
D = {(3,2160),(4,14760),(5,18880),(5,29020),(5,32380),(6,115130),
     (6,172695),(10,383499900),(6,501975),(5,94120)}
E = {(6,186600),(8,23412060)}
H = {(4,5820),(5,18970),(5,19255),(5,21370),(6,101175),(6,102695),
     (6,110375),(6,110780),(6,151740),(7,766140),(7,771840),(7,1214095),
     (8,6400640),(8,10394775)}


def require(ok, why):
    if not CHECKER.check(why, bool(ok)):
        raise ValueError(why)


def val(x):
    return (abs(x)&-abs(x)).bit_length()-1 if x else 10**9


def row(A,C,e):
    require(val(3*C+5) == e < val(3*A), 'exact full-cylinder physical valuation')
    return 3*A//2**e, (3*C+5)//2**e


def held(l,a):
    while True:
        if (l,a) in BASE or (l > 0 and (21*a == 5*(8**l-1) or (a == 0 and l%2 == 1))):
            return True
        if l < 2 or (a-15)%64:
            return False
        l,a = l-2,(a-15)//64


def p(l,a):
    return (F(a)+F(5,21))/8**l-F(5,168)


initial = json.loads((HERE/'assets/initial_consumers.json').read_text())
later = json.loads((HERE/'assets/covers.json').read_text())
require(all(p(l,a) > 0 for l,a in D|E|H), 'all finite-component weights positive')
require(len(initial) == 9 and len(later) == 15, 'complete root counts')
consumers = set()
edges = leaves_count = component_leaves = 0
for data in initial+later:
    l,a = data['source']
    mode = data.get('mode','consumer')
    leaves = data['leaves']
    require(sum(F(1,2**z['bits']) for z in leaves) == 1, 'complete dyadic mass')
    for i,z in enumerate(leaves):
        b,r = z['bits'],z['residue']
        require(0 <= r < 2**b, 'canonical residue')
        for old in leaves[:i]:
            require((r-old['residue'])%2**min(b,old['bits']) != 0, 'disjoint cylinders')
        starts = [(14*2**b,14*r-5),(14*8**l*2**b,14*(8**l*r-a)-5)]
        if z['kind'] == 'reject':
            A,C = starts[z['path']]
            for e in z['word']:
                require(e%3 == 1, 'permitted prefix')
                A,C = row(A,C,e)
            row(A,C,z['valuation'])
            require(z['valuation']%3 != 1, 'forbidden terminal exponent')
            continue
        require(z['kind'] in {'known','edge'}, 'no unresolved or unproved leaf')
        words,hi = z['words'],z['high_path']
        require(len(words[0]) == len(words[1]) > 0, 'equal positive clock')
        ends = []
        for (A,C),word in zip(starts,words):
            for e in word:
                require(e%3 == 1, 'permitted prefix')
                A,C = row(A,C,e)
            ends.append((A,C))
        j,off = z['target']
        (LA,LC),(HA,HC) = ends[1-hi],ends[hi]
        require(HA == 8**j*LA and HC+5 == 8**j*(LC+5)-14*off, 'exact endpoint identity')
        if z['kind'] == 'known':
            require(held(j,off), 'held or preceding complete consumer')
            continue
        A = F(LA,14*2**b)
        c = F(LC+5,14)-A*r
        minimum = max(1,(a+8**l)//8**l)
        first = r+max(0,(minimum-r+2**b-1)//2**b)*2**b
        require(A == F(z['A']) and c == F(z['c']) and first == z['first_positive'], 'recorded map and true positivity floor')
        if mode == 'component':
            require((l,a) in D and (j,off) in D|E|H, 'component edge domain')
            ps,pt = p(l,a),p(j,off)
            require(ps > 0 and pt > 0, 'positive weights')
            slope = A/pt-1/ps
            require(slope < 0 and slope*first+c/pt < 0, 'strict full-cylinder rank decrease')
            edges += 1
        else:
            require(mode == 'self' and (j,off) == (l,a), 'stated self-return only')
            require((b,r) == (8,144) and A == F(243,256) and c == F(5,16), 'guarded loop map')
            require((A-1)*first+c < 0, 'guarded ordinary descent')
    leaves_count += len(leaves)
    if mode == 'component':
        component_leaves += len(leaves)
    else:
        consumers.add((l,a))
        BASE.add((l,a))
require(leaves_count == 1673 and component_leaves == 1111 and edges == 33, 'full certificate coverage')
require(consumers == {(1,15),(0,-10),(0,-150),(2,-1305),(0,-55),(0,-75),(0,-25),
                      (0,-460),(3,700),(3,3130),(2,-25),(0,-70),(0,-15)}, 'exact thirteen consumers')
require(abs(F(32)/p(1,40))-abs(F(144)/p(0,-25)) == F(352,595), 'absolute potential crossing failure')
require((F(243)*F(80,13)+80)/256 == F(80,13), 'rational fixed control preserved')
print('1673 complete-cover leaves; thirteen consumers; 1111 component leaves and 33 weighted edges.')

raise SystemExit(CHECKER.finish())
