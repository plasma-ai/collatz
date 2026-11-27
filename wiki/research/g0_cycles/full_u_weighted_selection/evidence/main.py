"""Author finite tests for weighted full-U selection and half-target repairs.

From repository root: uv run --no-sync python -O followed by this path.
Uses assets/*.json, local util formulas, and the exact L1057 word at its
corpus path. Checks 45 source controls and all their minimum-root envelopes,
the retained 82-letter stress control, four explicit weighted/positive
repairs, 109 adjacent transfers, 46 complete signed corrections, and two
shorter changed-forcing cycles. Exact integers/Fractions and gmpy2; no writes.
Also checks all-root repairs, the complete positive-triple method and
fixed-root strand-flip tests, source-conditioning and half-period controls,
aggregate valuations, a complete all-odd triple obstruction and its mixed
absolute-mass repair, and the separate positive near-cell context driver.
A few minutes/less than 2 GiB.
No ordinary-unit supplier or census is proved.
"""

import json
import subprocess
import sys
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
from model import core, norm, rho, profile, primitive, wrapped_word, minimum_pair
from discovery import nums
from envelopes import bounds, contexts
from continuations import all_root_repairs, strand_controls
from source_tests import aggregate_controls, conditioning, further_repairs

CHECKER = Checker(quiet=True)


def need(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ValueError(message)


def asset(name):
    return json.loads((HERE/'assets'/name).read_text())


def source_controls():
    rows = asset('source_controls.json')
    need(len(rows) == 45 and len({r['name'] for r in rows}) == 45, 'complete control inputs')
    for row in rows:
        p = profile(row['word'])
        w,x,t,n = p['w'],p['x'],p['t'],p['n']
        fast, denominator = nums(w)
        need([F(z,denominator) for z in fast] == x, 'discovery arithmetic matches direct reconstruction')
        need(primitive(w) and min(x) > 0, 'primitive positive rational control')
        need(all(2**w[i]*x[(i+1) % n] == 3*x[i]+1 for i in range(n)), 'literal source recurrence')
        need(all((row['forcing']*z).denominator == 1 for z in x), 'actual forcing is ordinary')
        if row['group'] in ('retained_full_u','additional_full_u'):
            need(all(u.denominator == 1 for u in p['U']), 'full-U input scope')
        for rotation in range(n):
            alpha = p['alpha'][rotation:]+p['alpha'][:rotation]
            ell = (p['ell'][rotation:]+p['ell'][:rotation])[:t]
            rr = (p['rr'][rotation:]+p['rr'][:rotation])[:t]
            ee = w[rotation:]+w[:rotation]
            h0 = p['h'][rotation]
            need(wrapped_word(alpha,ell) == ee[:t-1]+(ee[t-1]-h0,), 'ell seam at every root')
            need(wrapped_word(alpha,rr) == ee[t:-1]+(ee[-1]+h0,), 'r seam at every root')
            need(min(wrapped_word(alpha,[max(u,v) for u,v in zip(ell,rr)])) >= 1, 'folded maximum legal')
        out = bounds(p)
        need(out['bound'] < 1, 'retained weighted all-root envelope')
        if min(x) >= 3:
            root = min(range(n), key=x.__getitem__)
            actual = next(z for z in out['roots'] if z['root'] == root)
            need(min(x) <= actual['upper'], 'actual minimum survives pruning')
        if row['name'] == 'word_82_130_1':
            need(min(c['ratio'] for c in contexts(p)) > 1, 'forward-only control fails')
            need(bounds(p,weighted=False)['bound'] == F(16157,8192), 'unweighted envelope fails')
            need(out['bound'] < F(11,40), 'weighted repair on the retained 82-letter input')
    print('45 retained controls, twisted seams and all-root weighted envelopes passed.')


def explicit_repairs():
    rows = asset('weighted_repairs.json')
    need(len(rows) == 4, 'four retained repair inputs')
    for row in rows:
        p = profile(row['word'])
        w,x = p['w'],p['x']
        den = 2**sum(w)-3**len(w)
        numerators = [int(z*den) for z in x]
        u,v,prime,exponent,sign = row['pair']
        need(u in {core(z) for z in numerators} and v in {core(z) for z in numerators}, 'weighted cores come from actual phases')
        value = F(core(u-sign*prime**exponent*v),den)
        need(0 < value == F(row['weighted']) < 1, 'explicit smooth-weighted repair')
        i,j,k,c = row['triple_indices']
        need(0 < norm(c*x[i]+x[j]+x[k]) == F(row['triple']) < 1, 'explicit positive repair')
        need(p['S'][0].denominator == row['Sden'] and p['U'][0].denominator == row['Uden'], 'retained conductor scope')
        if row['name'] in ('best_58','best_82'):
            best,_ = minimum_pair(x)
            need(best[0] > 1, 'unrestricted physical-pair counterexample')
    print('Four exact weighted and positive repair certificates passed.')


def construction_controls():
    p = profile(asset('modular_collision.json'))
    t,w = p['t'],p['w']
    need((t,p['a']) == (29,46) and primitive(w), 'modular collision cell')
    need(min(p['x']) >= 3 and all(u.denominator == 1 for u in p['U']), 'collision has full U and required size')
    need((rho(w[:t])-rho(w[t:])) % p['M'] == 0 and sum(w[:t]) == sum(w[t:]), 'equal-total half collision modulo M')
    need(minimum_pair(p['x'])[0][0] < 1, 'collision still has a physical cut')
    p = profile(asset('nonzero_height.json'))
    need((p['t'],p['a']) == (94,149) and primitive(p['w']), 'nonzero-height cell')
    need(min(p['x']) >= 3 and all(u.denominator == 1 for u in p['U']), 'nonzero-height full-U size')
    need((min(map(abs,p['h'])),max(map(abs,p['h']))) == (1,13), 'no zero-height root')
    need(all(s.denominator > 1 for s in p['S']), 'nonzero-height example omits ordinary S')


def near_square():
    source = HERE.parents[3]/'theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json'
    v = tuple(json.loads(source.read_text()))
    t,a = len(v),sum(v)
    need((t,a) == (306,485) and 3**t < 2**a < 4**t, 'near-square seed cell')
    count, rv, M = 0, rho(v), 2**a+3**t
    for i in range(t-1):
        if v[i+1] < 2:
            continue
        u = list(v)
        u[i] += 1
        u[i+1] -= 1
        u = tuple(u)
        difference = rho(u)-rv
        need(difference == 3**(t-i-2)*2**sum(v[:i+1]), 'adjacent-transfer formula')
        need(norm(F(-difference,M)) == F(1,M), 'antipodal norm equals 1/M')
        need(primitive(u+v), 'primitive even-even perturbation')
        count += 1
    need(count == 109, 'complete legal adjacent-transfer set for this seed')


def signed_corrections():
    data = asset('signed_corrections.json')
    p = profile(data['source']['word'])
    t,a,f = p['t'],p['a'],data['source']['forcing']
    alpha = p['alpha'][:t]
    B = [min(f*p['P'][i],f*p['Q'][i]) for i in range(t)]
    L = [(2**alpha[i]*B[(i+1) % t]-3*B[i])/f for i in range(t)]
    need(all(u.denominator == 1 for u in p['U']), 'signed control has full unit U')
    need(all((f*x).denominator == 1 for x in p['x']), 'signed control actual forcing')
    need(B == list(map(F,data['B'])) and L == list(map(F,data['L'])), 'minimum track and its forcing')
    need(all(b > 0 and b.denominator == 1 for b in B) and
         all(l >= 1 and l.denominator == 1 for l in L), 'positive ordinary baseline')
    expected = set()
    mixed = 0
    for row in data['targets']:
        v,q,R,k = row['v'],row['q'],row['R'],list(map(F,row['k']))
        need(len(q) == t and len(R) == t+1 and R[-1] == R[0], 'complete target closure')
        need(tuple(v) == wrapped_word(alpha,q) and min(v) >= 1, 'target legal exponents')
        need(all(0 <= q[i] <= abs(p['h'][i]) for i in range(t)), 'boxed target')
        need(all(R[i] > 0 and R[i] % 2**q[i] == 0 and (R[i]//2**q[i]) % 2 == 1 for i in range(t)), 'exact target valuations')
        need(all(R[i] < f*p['S'][i] for i in range(t)), 'entire target lies in the literal strip')
        need(all(2**alpha[i]*R[i+1] == 3*R[i]+f*2**q[i] for i in range(t)), 'entire literal target')
        need(k == [R[i]-B[i] for i in range(t)], 'complete signed difference')
        need(all(2**alpha[i]*k[(i+1) % t]-3*k[i] == f*(2**q[i]-L[i]) for i in range(t)), 'signed correction equation')
        expected.add(tuple(q))
        mixed += min(k) < 0 < max(k)
    found = set()
    for cuts in combinations(range(1,a),t-1):
        ends = (0,*cuts,a)
        v = tuple(ends[i+1]-ends[i] for i in range(t))
        if f*rho(v) % p['D']:
            continue
        delta = [0]
        for i in range(t-1):
            delta.append(delta[-1]+v[i]-alpha[i])
        for q0 in range(max(-z for z in delta), min(abs(p['h'][i])-delta[i] for i in range(t))+1):
            found.add(tuple(q0+z for z in delta))
    need(found == expected and len(found) == len(data['targets']) == 46 and mixed == 6, 'complete occupied box and six mixed corrections')
    alpha,base,R = (1,1,1,5),(1,2,4,7),(1,2,4,8)
    need([2**alpha[i]*base[(i+1) % 4]-3*base[i] for i in range(4)] == [1,2,2,11], 'unit baseline forcing')
    need([2**alpha[i]*R[(i+1) % 4]-3*R[i] for i in range(4)] == [1,2,4,8], 'unit fixed-boundary correction')


def shorter_cycles():
    rows = asset('shorter_cycles.json')
    need(len(rows) == 2, 'two changed-forcing comparisons')
    for row in rows:
        w,x,f = row['word'],row['values'],row['forcing']
        n,s = len(w),sum(w)
        need(len(x) == n and len(set(x)) == n and primitive(w), 'primitive actual cycle')
        need(all(z > 0 and z % 2 for z in x), 'ordinary positive odd values')
        need(all(2**w[i]*x[(i+1) % n] == 3*x[i]+f for i in range(n)), 'actual forcing recurrence')
        need((n,s) == (row['period'],row['total']), 'displayed period and total')
        t,a = row['source_half_period'],row['source_half_total']
        need(t % n != 0 and s*t != a*n and n < 2*t, 'shorter target has incompatible clock and slope')
    print('Complete signed corrections and shorter changed-forcing comparisons passed.')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    source_controls()
    explicit_repairs()
    construction_controls()
    near_square()
    signed_corrections()
    shorter_cycles()
    all_root_repairs(need)
    strand_controls(need)
    conditioning(need)
    aggregate_controls(need)
    further_repairs(need)
    subprocess.run([sys.executable, '-O', str(HERE/'context_controls/main.py')], check=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
