"""Exact finite evidence for L2706-L2710 and the sum/U lattice tests.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/evidence/main.py

Uses Python integers, Fraction and the shared Checker. It reads retained
source words and loop counts from the enclosing integer-transport evidence,
plus assets/controls.json here. It checks complete finite counterexamples,
all 107 targets in five small strips, the full carry/reset identities, the
selected 212-record survey and four long-window certificates. Allow about
a minute, longer on a busy host. No cached output, private paths, network or
Lean are needed. No universal cut or ordinary-unit target supplier is proved.
"""

import json
import sys
from fractions import Fraction as F
from functools import reduce
from itertools import combinations
from math import gcd, lcm
from pathlib import Path

from tools import Checker, evidence_parser

OLD = Path(__file__).resolve().parents[2] / 'evidence'
sys.path.insert(0, str(OLD))
from util.cut_spacing import (check_cut, context_cut, signed_coordinates,
                              source_values, valuation)
from util.model import (compositions, legal_heights, numerator, profile,
                        replay, rho, targets_by_words)
from util.ordered_reset_checks import check_source, concat, power
from util.return_words import EXP, LOOPS, MID, PRE, SUF

CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def core(value):
    if not value:
        return F(0)
    n = abs(value.numerator)
    return F(n // (2**valuation(n, 2) * 3**valuation(n, 3)), value.denominator)


def source(word):
    word = tuple(word)
    f, xs = source_values(word, need)
    p = signed_coordinates(word, f, xs, need)
    need(p['D'] > 0 and p['a'] < 2*p['t'] and len(set(p['H'])) > 1,
         'positive sub-two mean and changing half height')
    return f, xs, p


def sum_spacing(p):
    t, S = p['t'], p['S']
    symbols = list(zip(p['alpha'], p['H'][:t], strict=True))
    values = []
    for i, j in combinations(range(t), 2):
        if S[i] == S[j]:
            continue
        length = total = 0
        while length < t and symbols[(i+length) % t] == symbols[(j+length) % t]:
            total += p['alpha'][(i+length) % t]
            length += 1
        need(length < t, 'equal cyclic forcing words have equal fixed points')
        need(2**total*(S[(j+length) % t]-S[(i+length) % t])
             == 3**length*(S[j]-S[i]), 'exact common sum-context equation')
        values.append((abs(S[j]-S[i])/2**total, i, j, length, total))
    return min(values) if values else None


def arc_counts(word, f, xs):
    size = len(word)
    positive = fixed = ordinary = 0
    for i in range(size):
        r = total = 0
        for length in range(1, size):
            e = word[(i+length-1) % size]
            r = 3*r+2**total
            total += e
            K = 2**total-3**length
            if K <= 0:
                continue
            positive += 1
            center = F(r, K)
            gap = F(xs[(i+length) % size]-xs[i], f)
            need(center == F(xs[i], f)+2**total*gap/K, 'proper arc-center identity')
            if all(word[(i+j) % size] == word[i] for j in range(length)):
                fixed += 1
            elif (f*center).denominator == 1:
                ordinary += 1
    return positive, fixed, ordinary


def wedge(S, U, i, j):
    return (U[i]*S[j]-U[j]*S[i])/gcd(abs(U[i]), abs(U[j]))


def bezout(values):
    g, coefficients = 0, []
    for value in values:
        old_r, r = g, value
        old_s, s, old_t, t = 1, 0, 0, 1
        while r:
            q = old_r // r
            old_r, r = r, old_r-q*r
            old_s, s = s, old_s-q*s
            old_t, t = t, old_t-q*t
        if old_r < 0:
            old_r, old_s, old_t = -old_r, -old_s, -old_t
        coefficients = [old_s*c for c in coefficients]+[old_t]
        g = old_r
    need(sum(c*v for c, v in zip(coefficients, values, strict=True)) == g,
         'exact Bezout coefficients')
    return g, coefficients


def kernel_image(S, U):
    g, b = bezout(U)
    need(g > 0, 'nonzero signed coordinate')
    B = sum(c*s for c, s in zip(b, S, strict=True))
    f = lcm(*(s.denominator for s in S))
    forms = [s-(u//g)*B for s, u in zip(S, U, strict=True)]
    d, weights = bezout([int(f*v) for v in forms])
    scale = sum(c*(u//g) for c, u in zip(weights, U, strict=True))
    c = [v-scale*w for v, w in zip(weights, b, strict=True)]
    need(sum(v*u for v, u in zip(c, U, strict=True)) == 0, 'full kernel cancellation')
    value = sum(v*s for v, s in zip(c, S, strict=True))
    need(value == F(d, f), 'kernel image generator')
    return value


def check_sum_and_arcs(native):
    w = tuple(native['W1016']['word'])
    f, xs, p = source(w)
    need((p['t'], p['a'], f, min(xs)) == (10, 16, 6487, 54185), 'L2706 source')
    need(all(u.denominator == 1 for u in p['U']), 'L2706 entire U')
    need(p['alpha'] == [2,1,2,1,2,1,1,2,3,1], 'L2706 normalized exponents')
    need(p['H'][:10] == [3,2,2,1,1,0,0,3,3,1], 'L2706 half heights')
    need(sum_spacing(p) == (F(699,499),0,5,0,0), 'complete S-spacing minimum')
    count = 0
    for v in compositions(10,16):
        need(rho(v) % 6487 != 0, 'every unit half composition fails')
        count += 1
    need(count == 5005, 'entire positive half cell')
    delta = p['S'][4]-p['S'][1]
    need(delta == F(500544,6487) and core(delta) == F(869,6487), 'mixed S-core repair')
    for name, expected in [('den11',1),('den24917',1),('den1753',2)]:
        _, _, control = source(native[name]['word'])
        need(sum_spacing(control)[0] == expected, 'ordinary-S near-source spacing')

    w = tuple(native['corridor233']['word'])
    f, xs, p = source(w)
    need((f,min(xs)) == (233,1015) and all(u.denominator == 1 for u in p['U']),
         'L2707 full-U size control')
    need(arc_counts(w,f,xs) == (131,5,0), 'all proper positive nonconstant arc centers fail')
    p = profile(w)
    legal = targets = corners = corner_targets = 0
    for q in legal_heights(p['alpha'],p['H'][:p['t']]):
        legal += 1
        is_corner = all(z in (0,h) for z,h in zip(q,p['H'],strict=False))
        corners += is_corner
        if numerator(p['c'],q) % 7:
            continue
        targets += 1
        corner_targets += is_corner
        R = numerator(p['c'],q)//7
        path = replay(p,R,233)
        need(path is not None and path[-1] == R, 'corridor full target seam')
    need((legal,targets,corners,corner_targets) == (84,12,9,0), 'corridor complete target sets')
    need(replay(p,4681,233) == (4681,3569,5470,4219,6445,1223,1951,3043,4681),
         'interior changed-word target witness')


def check_pairs(data):
    f,xs,p = source(data['pair_word'])
    U = list(map(int,p['U'])); S = p['S']
    need(all(u.denominator == 1 for u in p['U']) and (f,min(xs)) == (233,647),
         'L2708 full-U size control')
    need(U[:8] == [-3,-1,1,3,3,3,5,2], 'L2708 exact signed coordinate')
    need([233*s for s in S[:8]] == [11051,17625,13743,21197,16189,12433,18999,7212],
         'L2708 exact S coordinate')
    values = [core(wedge(S,U,i,j)) for i,j in combinations(range(16),2) if wedge(S,U,i,j)]
    need(min(values) == 1 and wedge(S,U,0,15) == 2, 'every primitive pair core is nonstrict')
    physical=check_cut(tuple(data['pair_word']),f,xs,0,1,need,remove_three=True)
    need(physical['quotient']=='55/233','exact unrestricted physical repair')
    c,indices = data['triple_coefficients'],data['triple_indices']
    need(sum(z*U[i] for z,i in zip(c,indices,strict=True)) == 0, 'three-phase U cancellation')
    v = sum(z*S[i] for z,i in zip(c,indices,strict=True))
    need(v == F(-736,233) and core(v) == F(23,233), 'three-phase repair')
    need(kernel_image(S,U) == F(2,233), 'complete kernel image')


def check_carries(native,data):
    total_targets = 0
    for name, expected in zip(data['target_sources'],data['target_counts'],strict=True):
        w = tuple(native[name]['word']); f,xs,p0 = source(w); p = profile(w);t=p['t']
        need(all(u.denominator == 1 for u in p['U']), 'full-U carry control')
        minima={'forcing47':F(25,47),'forcing2617':F(4199,2617),
                'corridor233':F(1015,233),'projection233':F(727,233),
                'closure2617':F(4247,2617)}
        need(F(min(xs),f)==minima[name], 'exact normalized minimum of each carry control')
        need(f == native[name]['f'], 'actual reduced forcing')
        U=list(map(int,p['U'][:t+1])); P=[int(f*(s+u)/2) for s,u in zip(p['S'][:t+1],U,strict=True)]
        legal=zero=0; targets={};supports=[]
        for q in legal_heights(p['alpha'],p['H'][:t]):
            legal+=1;n=numerator(p['c'],q)
            if f*n%p['D']:
                continue
            R0=f*n//p['D'];R=replay(p,R0,f)
            need(R is not None and R[-1]==R0, 'literal periodic target')
            need(tuple(valuation(z,2) for z in R[:-1])==q,'target exact dyadic heights')
            k=[x-y for x,y in zip(R,P,strict=True)]
            need(all(v and v!=-f*u for v,u in zip(k,U,strict=True)), 'all phases avoid both tracks')
            eta=[v%abs(u) for v,u in zip(k,U,strict=True)]
            A=[(v-r)//u for v,r,u in zip(k,eta,U,strict=True)]
            C=[2*z+f for z in A]
            need(k[-1]==k[0]+f*U[0] and eta[-1]==eta[0], 'periodic target and remainder seams')
            need(A[-1]==-A[0]-f and C[-1]==-C[0] and A[-1]!=A[0], 'twisted odd coefficient seam')
            for i,alpha in enumerate(p['alpha']):
                eps=2**p['ell'][i]-2**p['rr'][i]
                need(f*(2**q[i]-2**p['ell'][i]) == A[i]*eps
                     +2**alpha*U[i+1]*(A[i+1]-A[i])+2**alpha*eta[i+1]-3*eta[i],
                     'exact full remainder correction')
                need(2*R[i]==f*p['S'][i]+C[i]*U[i]+2*eta[i], 'centered target reconstruction')
                need(2*f*2**q[i] == f*(1+2**p['H'][i])+C[i]*eps
                     +2**alpha*U[i+1]*(C[i+1]-C[i])+2*(2**alpha*eta[i+1]-3*eta[i]),
                     'centered forcing correction')
            support=sum(bool(r) for r in eta[:-1]);supports.append(support);zero+=support==0
            targets[R0]=q
            if name=='forcing47' and R0==286:
                need(R==(286,119,101,175,143,119,202,175,286), 'explicit forcing-47 target')
                need(eta==[0,1,0,1,0,0,0,0,0] and A[0]==-166 and A[-1]==119,
                     'explicit unavoidable-remainder repair')
        need([legal,len(targets),zero,min(supports)]==expected, 'complete phase-multiple counts')
        independent=targets_by_words(w,f)
        need({r:item['q'] for r,item in independent.items()}==targets,
             'independent positive compositions match all legal targets')
        total_targets+=len(targets)
        g=reduce(gcd,U);d=reduce(gcd,p['H']);G=p['D']//f
        need(g==1 and (2**d-1)%g==0 and sum(p['c'])%gcd(G,g)==0, 'global U content and cofactor')
    need(total_targets==107,'all five occupied strips')


def check_local_resets(native,data):
    w=tuple(native['W1016']['word']);p=profile(w);t=p['t']
    for Y,expected,expected_core in zip(data['local_seeds'],data['local_resets'],
                                        data['local_core_minima'],strict=True):
        paths=[]
        for start,half in ((8*Y+1,w[:t]),(Y,w[t:])):
            path=[start]
            for e in half:
                z=path[-1]
                need(z>1 and z%2==1 and valuation(3*z+1,2)==e,'every ordinary local inverse phase')
                path.append((3*z+1)>>e)
            paths.append(path)
        S=[];U=[];P=[]
        for i in range(t+1):
            left=2**p['ell'][i]*paths[0][i];right=2**p['rr'][i]*paths[1][i]
            P.append(left);S.append(left+right);U.append(left-right)
        need(U==list(map(int,p['U'][:t+1])),'entire integer U path retained')
        delta=S[-1]-S[0]
        need(delta==expected and 2**p['a']*delta==p['D']*(p['S'][0]-S[0]),'exact nonzero S reset')
        need(F(2**p['a']*delta,p['D']).denominator==6487,'no integer initial-S closing translation')
        k=[1-z for z in P];eta=[z%abs(u) for z,u in zip(k,U,strict=True)]
        A=[(z-r)//u for z,r,u in zip(k,eta,U,strict=True)]
        need((A[-1]+A[0]+1)*U[0]==eta[-1]-eta[0]+F(delta,2), 'reset retained in coefficient seam')
        need(A[-1]+A[0]+1==delta//2, 'exact local coefficient-seam defect')
        need(min(core(F(S[j]-S[i])) for i,j in combinations(range(t),2) if S[j]!=S[i])==expected_core,
             'exact ordinary local S-core minimum')


def check_surveys(native):
    more=json.loads((OLD/'assets/transport_continuation.json').read_text())
    rows=list(native.values())+[r for group in ('crossing_sources','empty_sources') for r in more[group]]
    need(len(rows)==176,'specified sum/arc survey inputs')
    full=size=noarc=0
    for row in rows:
        w=tuple(row['word']);f,xs,p=source(w)
        if any(u.denominator!=1 for u in p['U']):
            continue
        full+=1;size+=min(xs)>f
        need(min(core(p['S'][j]-p['S'][i]) for i,j in combinations(range(p['t']),2)
                 if p['S'][j]!=p['S'][i])<1,'selected full-U sources have strict S mixed cores')
        noarc += min(xs)>f and arc_counts(w,f,xs)[2]==0
    need((full,size,noarc)==(167,42,26),'exact finite sum/arc survey counts')
    graphs=json.loads((OLD/'assets/signed_bridges.json').read_text())['groups']
    rows += [r for group in graphs for r in group['sources'][:12]]
    need(len(rows)==212,'specified primitive-pair survey inputs')
    full=adjacent_fail=adjacent_size=pair_fail=0
    for row in rows:
        w=tuple(row['word']);f,xs,p=source(w)
        if any(u.denominator!=1 for u in p['U']):
            continue
        full+=1;U=list(map(int,p['U']));S=p['S'];t=p['t'];adj=[]
        need(reduce(gcd,U)==1,'selected global U content')
        for i,alpha in enumerate(p['alpha']):
            value=wedge(S,U,i,i+1);g=gcd(abs(U[i]),abs(U[i+1]))
            need(value==F(2)**(p['H'][i]+1-alpha)*F(xs[i]-xs[i+t],f)/g,
                 'adjacent wedge and physical antipode identity')
            if value: adj.append(core(value))
        fail=not adj or min(adj)>=1
        adjacent_fail+=fail;adjacent_size+=fail and min(xs)>f
        vals=[core(wedge(S,U,i,j)) for i,j in combinations(range(2*t),2) if wedge(S,U,i,j)]
        pair_fail+=min(vals)>=1
    need((full,adjacent_fail,adjacent_size,pair_fail)==(203,36,34,26),'exact primitive-pair survey counts')


def check_projective_controls(native):
    for name,row in native.items():
        p=profile(row['word']);fM=lcm(*(u.denominator for u in p['U']))
        U=[int(fM*u) for u in p['U']];S=p['S'];fD=lcm(*(s.denominator for s in S))
        value=kernel_image(S,U)
        need(value==kernel_image(S,[7*u for u in U]),'projective kernel invariance')
        need((value.denominator==1)==(fD==1),'kernel integrality matches S membership on controls')
        if name in {'den11','den24917','den1753','forcing59','forcing2741'}:
            need(fM>1 and fD==1 and value==2,'ordinary-S missing-U kernel control')
            need(min(core(wedge(S,U,i,j)) for i,j in combinations(range(len(U)),2)
                     if wedge(S,U,i,j))==1,'projective pair test does not supply missing U')
        if name in {'W1016','W2337'}:
            need(fM==1 and value==F(2,fD),'full-U missing-S kernel control')
        if name=='L1077':
            need((fD,fM)==(84997,439291),'L1077 lacks both conductors')


def check_windows(data):
    counts=json.loads((OLD/'assets/cut_controls.json').read_text())['long_arc_counts']
    for (n,m),expected in zip(counts,data['long_window_counts'],strict=True):
        pair=concat(PRE,power(EXP,n),MID,power(LOOPS['C'],m),SUF)
        w,f,xs,p=check_source(pair,need);t=p['t'];K=len(w)
        need(min(xs)>f,'long-window physical phases exceed one')
        cut=context_cut(w,f,xs,need);need(cut is not None,'long physical certificate')
        length=cut['length'];runs=[]
        for k in (cut['i'],cut['j']):
            runs.append(sum(w[(k+r-1)%K]>1 and w[(k+r)%K]==1 for r in range(length)))
        total_runs=sum(w[(r-1)%K]>1 and w[r]==1 for r in range(K))
        _,_,_,_,_,sl,st=expected;i,j=13,15
        symbols=list(zip(p['alpha'],p['H'][:t],strict=True));S=p['S']
        need(all(symbols[(i+r)%t]==symbols[(j+r)%t] for r in range(sl)), 'long S common context')
        need(sum(p['alpha'][(i+r)%t] for r in range(sl))==st,'long S context total')
        need((S[j]-S[i])*3**sl==2**st*(S[(j+sl)%t]-S[(i+sl)%t]), 'long S context identity')
        need(0<(S[j]-S[i])/2**st<1,'long strict S certificate')
        need([t,p['a'],length,runs[0],total_runs,sl,st]==expected and runs[0]==runs[1],
             'long-window exact run counts')
        need(length<92,'local windows do not reach the proposed run threshold')


def check_comparisons():
    for multiplier,forcing,start,expected in [(3,-1,1,(1,1)),(3,-1,5,(2,3)),(3,-1,17,(7,11)),
                                               (5,1,1,(2,5)),(5,1,13,(3,7)),(5,1,17,(3,7))]:
        x=start;seen=[];word=[]
        while x not in seen:
            seen.append(x);value=multiplier*x+forcing;e=valuation(value,2)
            word.append(e);x=value>>e
        need(x==start and (len(word),sum(word))==expected,'ordinary comparison cycle')
        need(len(word)%2 or sum(word)%2,'no primitive even-even antecedent')
        for i,j in combinations(range(len(seen)),2):
            need(core(F(2*(seen[j]-seen[i])))>=1,'ordinary comparison S core')


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    data=json.loads((Path(__file__).resolve().parent/'assets/controls.json').read_text())
    native={row['name']:row for row in json.loads((OLD/'assets/modular_transport.json').read_text())['sources']}
    check_sum_and_arcs(native)
    check_pairs(data)
    check_carries(native,data)
    check_local_resets(native,data)
    check_surveys(native)
    check_projective_controls(native)
    check_windows(data)
    check_comparisons()
    return CHECKER.finish()


if __name__=='__main__':
    raise SystemExit(main())
