"""Exact reduced pair/terminal first test; retain actual units and kappa."""
import sys, json
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict, Counter
from itertools import combinations
EV = Path(__file__).resolve().parents[1]
from arithmetic import word, states
from arithmetic import lg
from arithmetic import canonical, normalized, basis

def require(ok, message):
    if not ok: raise ArithmeticError(message)

def val(x, p):
    if not x: return 1000000
    n, d = abs(x.numerator), x.denominator
    v = 0
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v

def norm(x):
    return abs(x) * F(2) ** (-val(x, 2)) * F(3) ** (-val(x, 3)) if x else F(0)

stats = Counter(); examples = {}; shifts = set(); potential_shifts = set()
fixture=json.loads((EV/'assets/literal_inputs.json').read_text())
for case, data in enumerate(fixture['pt_sources']):
    w = word(data['types'], data['permutations'], 2, data['closing'])
    xs, K, E, D = states(w)
    mu, offset = basis(w)
    v, a = F(1, 3), F(-1, 3); up = {K-1:(v,a)}
    R = 32
    for c in range(K-2, K-R-1, -1):
        v, a = 2**w[c]*v/3, (2**w[c]*a-1)/3
        up[c] = v, a
    # Candidate repair: exact unit multiple of an ORIGINAL initial pair or
    # canonical triangle, with all equal-height fallbacks retained.
    unit_roots = {}
    initial_forms = [{aa:1, bb:-1} for aa,bb in combinations(range(R),2)]
    initial_forms += [canonical(xs,tri) for tri in combinations(range(R),3)]
    for cf in initial_forms:
        m = sum(cf[i]*mu[i] for i in cf)
        b = sum(cf[i]*offset[i] for i in cf)
        if m and norm(m)==1:
            unit_roots.setdefault(-b/m, cf)
    pair = defaultdict(list); term = defaultdict(list)
    for aa in range(R):
        for c in up:
            nn = normalized(xs, {c:1, aa:-1}, D)
            pair[nn[1]*up[c][0]].append((aa,c,nn))
    for tri in combinations(sorted(up),3):
        cf = canonical(xs,tri); nn = normalized(xs,cf,D)
        if not nn: continue
        lam = sum(cf[i]*up[i][0] for i in cf)
        off = sum(cf[i]*up[i][1] for i in cf)
        if lam and norm(lam)==1:
            stats['terminal_unit_slope_presentations'] += 1
            for vc,ac in up.values():
                candidate = ac-vc*off/lam
                if candidate.denominator==1 and candidate.numerator%2:
                    potential_shifts.add(candidate)
        if lam: term[nn[1]*lam].append((tri, cf, nn, lam, off))
    for lead, pp in pair.items():
        for aa,c,np in pp:
            for tri,cf,nt,lam,off in term[lead]:
                kappa = up[c][1] - nt[1]/np[1]*off
                gap = np[0]-nt[0]
                require(gap == -np[1]*(xs[aa]-kappa), 'complete shifted residual')
                require(norm(gap) == norm(xs[aa]-kappa), 'unit invariant shift norm')
                require(kappa.denominator==1 and kappa.numerator%2,
                        'actual amplitudes force an odd integer shift')
                v2, v3 = val(kappa,2), val(kappa,3)
                z2,z3 = val(xs[aa]-kappa,2), val(xs[aa]-kappa,3)
                key = (v2,v3,kappa>0,z2>0,z3>0)
                stats[str(key)] += 1
                stats['matches'] += 1
                stats['strict'] += norm(gap)<1
                stats['close'] += 0<abs(gap)<2
                stats['actual_state'] += kappa in xs
                project = (kappa-offset[aa])/mu[aa] in unit_roots
                stats['unit_local_projection'] += project
                stats['strict_without_unit_local_projection'] += norm(gap)<1 and not project
                stats['kappa_'+str(kappa)+'_matches'] += 1
                stats['kappa_'+str(kappa)+'_unit_local_projection'] += project
                shifts.add(kappa)
                exkey = str((v2,v3,kappa>0,z2>0,z3>0))
                if exkey not in examples:
                    examples[exkey] = dict(case=case,pair=[aa,c],tri=tri,cf=cf,
                                          kappa=str(kappa),gap=str(gap),N=str(norm(gap)),
                                          contents=[np[2:],nt[2:]],v2z=z2,v3z=z3)
require(stats['matches']==15615 and stats['unit_local_projection']==15492,
        'full retained pair-terminal domain')
require(shifts=={F(-1),F(23),F(35),F(53)}, 'exact retained shifts')
require(stats['strict']==912 and stats['close']==0,
        'retain strict shifted states separately from close gaps')
print(json.dumps(dict(stats=stats,distinct_kappa=len(shifts),kappa_samples=list(map(str,sorted(shifts)[:30])),
                      potential_odd_integral_kappa=list(map(str,sorted(potential_shifts))),
                      examples=examples),indent=2))
