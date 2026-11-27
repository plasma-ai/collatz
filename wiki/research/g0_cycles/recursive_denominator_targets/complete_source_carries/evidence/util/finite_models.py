"""Exact determinant tails and complete finite chart classifications."""
from fractions import Fraction as F
from itertools import product
from math import comb, gcd
from pathlib import Path
import json
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
HERE = Path(__file__).resolve().parents[1]/'output'
sys.path.insert(0, str(ROOT / 'wiki/research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence/util'))
from exact import data, compositions, smooth, values


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def powf(p, n):
    return F(p) ** n


def two_power_repairs():
    A = (1, 1, 2, 1, 2)
    B = (2, 1, 2, 1, 2)
    B2 = (2, 2, 1, 2, 1, 2)
    out = {}
    P, Q, V = (2, 2), (1,), (2, 2, 1)
    _, _, nu, du = data(P + Q)
    _, _, nv, dv = data(V)
    require(du > 0 and data(Q)[3] < 0 and dv * nu - nv * du == 0, 'R=0 counterexample')
    out['zero_resultant_counterexample'] = {'P': P, 'Q': Q, 'V': V, 'r': 1, 'U_data': data(P+Q)}

    # Exact power inequalities give r < (n+7)/12 for the B2 family.
    require(F(256, 243)**12 < F(243, 128), 'slope domination')
    require(F(1024, 729) < F(256, 243)**7, 'prefix domination')
    require(data(B2+A*2+B*18)[3] < 0 < data(B2+A*2+B*19)[3], 'r2 first positivity')
    require(data(A*2+B*24)[3] < 0 < data(A*2+B*25)[3], 'unprefixed r2 first positivity')
    require(data(B2+A+B*5)[3] < 0 < data(B2+A+B*6)[3], 'prefixed r1 first positivity')
    require(data(B2+A+B*6)[3] > 28826280, 'prefixed r1 remainder empty')
    require(data(A+B*12)[3] < 0 < data(A+B*13)[3], 'unprefixed r1 first positivity')
    require(data(A+B*13)[3] > 51678, 'unprefixed r1 remainder empty')
    require(99144 % data(B2)[3] != 0 and 99144 % data(B2+B)[3] != 0, 'r0 finite candidates fail divisibility')
    require(data(B2+B*2)[3] > 99144, 'r0 finite remainder complete')
    require(3**(6+5*19) > 520*361016*(9+6*19)**14, 'uniform family tail base')
    require(3**5 * 123**14 > 129**14, 'uniform family tail ratio')
    require(3**(5*25) * 10 > 520*4494*(6*25)**14, 'unprefixed family base')
    require(3**5 * 25**14 > 26**14, 'unprefixed tail ratio')
    for r in range(1, 30):
        u = B2+A*r
        _, _, nu, du = data(u)
        exact_r = 13*nu-421*du
        require(115*exact_r == 41516712*243**r-52918272*128**r, 'closed resultant')
        require(0 < exact_r < 361016*243**r, 'resultant bound')
    out['uniform_F'] = {'base_n_prefixed': 19, 'base_n_unprefixed': 25, 'status': 'exact tail checks pass'}
    families = [
        ((), (1,), (2,), 'Steiner'),
        ((), A, B, 'A_B'), (B2, A, B, 'B2_A_B'),
        ((), (1,2), (2,), '12_2'), ((1,), (1,2), (2,), '1_12_2'),
        ((), (1,1,2), (2,), '112_2'), ((), (1,), (1,2,2), '1_122'),
        ((), A, (2,), 'A_2'), ((), (1,), B, '1_B'),
        ((2,1), (1,), (2,), '21_1_2'),
        ((), (1,1,2,1,2,1,2), (2,1,2,2), '1121212_2122'),
        (P, Q, V, 'zero_resultant_exception'),
    ]
    decided = []
    require(3*14**14 > 15**14, 'generic tail ratio')
    for p, q, v, label in families:
        kp, ap, np, dp = data(p)
        kq, aq, nq, dq = data(q)
        kv, av, nv, dv = data(v)
        require(dq < 0 < dv, 'opposite signs')
        rq, rv, rp = F(2**aq,3**kq), F(2**av,3**kv), F(2**ap,3**kp)
        h = ell = 1
        while rp*rq**h >= 1:
            h += 1
        while rv*rq**ell >= 1:
            ell += 1
        c, d = kp+kq*h, kv+kq*ell
        C = dv*(np+F(2**ap*nq, abs(dq)))+nv*max(2**ap, 3**kp)
        nstar = 14
        while 3**(kp+nstar*kv) <= 520*C*(c+d*nstar)**14:
            nstar += 1
        count, ordinary, zero = 0, [], []
        for n in range(nstar):
            for r in range(h+ell*n):
                w = p+q*r+v*n
                if not w:
                    continue
                k, a, nw, dw = data(w)
                if dw <= 0:
                    continue
                require(k < c+d*n, 'exact length envelope')
                count += 1
                _, _, nu, du = data(p+q*r)
                rr = dv*nu-nv*du
                require(abs(rr) < C*3**(r*kq), 'resultant estimate')
                require(dv*nw-nv*dw == 3**(n*kv)*rr, 'complete determinant')
                if rr == 0:
                    zero.append([r,n])
                if nw % dw == 0:
                    ordinary.append([r,n,nw//dw])
        decided.append({'family': label, 'H': h, 'L': ell, 'C': str(C), 'nstar': nstar,
                        'checked': count, 'ordinary': ordinary, 'zero_resultants': zero})
    out['two_power_decisions'] = decided
    return out


def fixed_m_test(m=3):
    A, B = (1,1,2,1,2), (2,1,2,1,2)
    qnum, qden = 243**m, 256**(m-1)
    require(qnum > qden, 'positive exponential margin')
    nstar = 15
    require(qnum*15**15 > qden*16**15, 'tail ratio from n15')
    while 9*qnum**nstar <= 520*(6*m*nstar)**14*(312*m*nstar+3789)*qden**nstar:
        nstar += 1
    checked = 0
    positive = 0
    for ns in product(range(nstar), repeat=m):
        if max(ns) != ns[-1]:
            continue
        # Exact positivity implies 12*sum(rs) < sum(ns).
        for rsum in range(1, (sum(ns)-1)//12+1):
            for cuts in compositions(m, rsum+m):
                rs = tuple(c-1 for c in cuts)
                w = sum((A*r+B*n for r,n in zip(rs,ns)), ())
                k,a,nw,dw = data(w)
                checked += 1
                if dw <= 0:
                    continue
                positive += 1
                require(nw % dw != 0, 'unexpected ordinary member of m3 family')
    return {'m': m, 'nstar': nstar, 'tested_parameter_rows': checked, 'positive_rows': positive,
            'ordinary': [], 'qnum': qnum, 'qden': qden}


def three_type_charges():
    words = [(1,2), (1,1,2), (1,2,2)]
    ds = [data(w) for w in words]
    xs = [F(t[2],t[3]) for t in ds]
    targets = {}

    def cell(k,a):
        key = (k,a)
        if key not in targets:
            targets[key] = {data(w)[2]: w for w in compositions(k,a)}
        return targets[key]

    ys = [[F(n,t[3]) for n in cell(t[0],t[1])] for t in ds]
    charges, candidates = 0, 0
    found = []
    for k1,k2,e1,e2 in product(range(-2,4),range(-2,4),range(-1,2),range(-1,3)):
        dk, de = (0,k1,k2), (0,e1,e2)
        da = tuple(dk[i]+de[i] for i in range(3))
        cells = {(i,j): (ds[i][0]+dk[j]-dk[i], ds[i][1]+da[j]-da[i]) for i in range(3) for j in range(3)}
        if any(k < 0 or a < k or (k == 0 and a != 0) for k,a in cells.values()):
            continue
        charges += 1
        scale = [F(3)**dk[i]/F(2)**da[i] for i in range(3)]
        for y in product(*ys):
            k,a = cells[(0,1)]
            for n01 in cell(k,a):
                alpha = (F(n01,2**a)-y[1]+F(3**k,2**a)*y[0])/(scale[1]*(xs[0]-xs[1]))
                if alpha <= 0 or not smooth(alpha.denominator):
                    continue
                slopes = [alpha*s for s in scale]
                beta = [y[i]-slopes[i]*xs[i] for i in range(3)]
                if any(not smooth(b.denominator) for b in beta):
                    continue
                candidates += 1
                edges = {}
                for (i,j),(kt,at) in cells.items():
                    nt = 2**at*(slopes[j]*(xs[i]-xs[j])+y[j])-3**kt*y[i]
                    if nt.denominator != 1 or int(nt) not in cell(kt,at):
                        break
                    edges[f'{i}{j}'] = cell(kt,at)[int(nt)]
                else:
                    # Each retained chart is exactly a change of cut in the
                    # source: one step backward, or through the block and its
                    # universally shared following initial 1.
                    offsets = []
                    for i in range(3):
                        charts = { (F(4,3),F(-1,3)): -1 }
                        for off in range(len(words[i])+2):
                            prefix = (words[i]+(1,))[:off]
                            kk,aa,nn,_ = data(prefix)
                            charts[(F(3**kk,2**aa),F(nn,2**aa))] = off
                        require((slopes[i],beta[i]) in charts, 'chart is a literal source cut')
                        offsets.append(charts[(slopes[i],beta[i])])
                    require(all(dk[i] == offsets[i]-offsets[0] for i in range(3)), 'odd count is cut displacement')
                    for i in range(3):
                        for j in range(3):
                            context = (2,)+words[i]+words[j]+(1,)
                            expected = context[1+offsets[i]:1+len(words[i])+offsets[j]]
                            require(edges[f'{i}{j}'] == expected, 'target edge is the exact intervening source segment')
                    contracting = [i for i in range(3) if 0 < slopes[i] <= 1 and 9*slopes[i]+beta[i] < 9]
                    found.append({'dk': dk,'de':de,'alpha':str(alpha), 'slopes':list(map(str,slopes)),
                                  'beta':list(map(str,beta)),'edges':edges,'cut_offsets':offsets,'minimum_contracting_types':contracting})
    return {'words': words, 'charge_patterns': charges, 'smooth_candidates': candidates, 'solutions': found}


def calibrate_context_model(model):
    alphabet = [tuple(w) for w in model['words']]
    positive=admitted=0
    for k in range(2,13):
        for source in product((1,2),repeat=k):
            if 1 not in source or data(source)[3] <= 0:
                continue
            positive += 1
            start=next(i for i in range(k) if source[i]==1 and source[(i-1)%k]==2)
            w=source[start:]+source[:start]
            tokens=[]
            i=0
            while i<k:
                j=i+1
                while j<k and w[j]==1:
                    j+=1
                while j<k and w[j]==2:
                    j+=1
                if w[i:j] not in alphabet:
                    break
                tokens.append(alphabet.index(w[i:j]))
                i=j
            if i<k:
                continue
            admitted+=1
            rotations={w[j:]+w[:j] for j in range(k)}
            for solution in model['solutions']:
                target=sum((tuple(solution['edges'][f'{t}{tokens[(j+1)%len(tokens)]}']) for j,t in enumerate(tokens)),())
                require(target in rotations,'complete context target is only a source rotation')
    return {'positive_binary_presentations':positive,'inside_three_type_language':admitted,'outside':positive-admitted}


if __name__ == '__main__':
    ans = {'repairs': two_power_repairs(), 'three_power': fixed_m_test(), 'varying_slopes': three_type_charges()}
    ans['two_defect_repair']=fixed_m_test(2)
    ans['context_calibration']=calibrate_context_model(ans['varying_slopes'])
    output = (HERE/'finite_models.json')
    output.write_text(json.dumps(ans,indent=2)+'\n')
    print(json.dumps({'result_file': str(output), 'three_power': ans['three_power'],
                      'two_defect_repair':ans['two_defect_repair'],'context_calibration':ans['context_calibration'],
                      'two_power': [{'family':r['family'],'nstar':r['nstar'],'checked':r['checked'],'ordinary_rows':len(r['ordinary'])} for r in ans['repairs']['two_power_decisions']],
                      'varying_slope_counts': {k:v for k,v in ans['varying_slopes'].items() if k != 'solutions'},
                      'solutions':len(ans['varying_slopes']['solutions']),
                      'minimum_contracting_types':sorted(set(i for r in ans['varying_slopes']['solutions'] for i in r['minimum_contracting_types']))}, indent=2))
