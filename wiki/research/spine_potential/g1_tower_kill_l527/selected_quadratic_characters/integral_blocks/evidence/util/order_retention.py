"""Exact native order-basis, saturation and selection certificate replay.

Finite coverage only. Required inputs are the retained literal words, complete
selected coefficient arrays, indices and rational coordinate witnesses. No
private paths, floating decisions, discovery LLL, or cached success is used.
"""
import itertools
import json
import math
import sys
from fractions import Fraction as Q

from flint import fmpq, fmpq_mat, fmpz_mat, fmpz_poly as Poly

from .common import ASSETS, CHECK, need
from .lattice import I_value, Source, conv, integer_source, normal_basis, wnorm
from .literal_words import literal, realize


def read(name):
    return json.loads((ASSETS / ('order_' + name + '.json')).read_text())


def degree(row):
    return max(int(p.degree()) + s for p, s in zip(row, (0, 1, 1)) if p)


def primitive(row):
    g = math.gcd(*(abs(int(x)) for p in row for x in p))
    need(g > 0, 'nonzero discrepancy row')
    return [p // g for p in row]


def residual(row, c, square, n):
    ans = int(row[0][n])
    for p, f in zip(row[1:], (c, square)):
        ans += sum(int(p[k]) * f[n-k]
                   for k in range(min(n, int(p.degree())) + 1))
    return ans


def snapshots(c, ms):
    stop = 2 * max(ms) - 2
    square = conv(c, c, stop)
    basis = [[Poly([int(i == j)]) for j in range(3)] for i in range(3)]
    answer = {}
    for n in range(stop):
        ds = [residual(row, c, square, n) for row in basis]
        inds = [i for i in range(3) if ds[i]]
        need(bool(inds), 'order module has nonzero next residual')
        pivot = min(inds, key=lambda i: (degree(basis[i]), i))
        old = basis[pivot]
        for i in inds:
            if i != pivot:
                basis[i] = primitive([ds[pivot]*a-ds[i]*b
                                      for a,b in zip(basis[i], old)])
        basis[pivot] = [p * Poly([0, 1]) for p in old]
        m = (n + 1) // 2 + 1
        if (n + 1) % 2 == 0 and m in ms:
            need(sum(degree(row) for row in basis) == n + 3,
                 'native shifted degree sum')
            need(all(residual(row, c, square, k) == 0
                     for row in basis for k in range(n+1)), 'every order-basis contact row')
            answer[m] = [[Poly(p) for p in row] for row in basis]
    return answer


def native_rows(basis, m):
    rows = []
    for b in basis:
        for k in range(max(0, m - degree(b))):
            row = [p * Poly([0]*k + [1]) for p in b]
            rows.append([[int(p[a]) for a in range(m)] for p in row])
    return rows


def flatten(row):
    return [v for p in row for v in p]


def valuation(n):
    need(n != 0, 'valuation input is nonzero')
    return (abs(n) & -abs(n)).bit_length() - 1


def xgcd(a, b):
    aa, bb = a, b
    s,t,u,v = 1,0,0,1
    while b:
        q = a // b
        a,b,s,u,t,v = b,a-q*b,u,s-q*u,v,t-q*v
    if a < 0:
        a,s,t = -a,-s,-t
    need(s*aa+t*bb == a, 'exact integer Bezout identity')
    return a,s,t


def integral_snapshots(c, ms):
    stop = 2*max(ms)-2
    square = conv(c,c,stop)
    basis = [[Poly([int(i == j)]) for j in range(3)] for i in range(3)]
    out = {}
    for n in range(stop):
        ds = [residual(b,c,square,n) for b in basis]
        need(math.gcd(*ds) == 1, 'full integral residual ideal is Z')
        pivot = min((i for i in range(3) if ds[i]),
                    key=lambda i:(degree(basis[i]),i))
        basis[0],basis[pivot] = basis[pivot],basis[0]
        ds[0],ds[pivot] = ds[pivot],ds[0]
        for i in (1,2):
            if not ds[i]:
                continue
            g,a,b = xgcd(ds[0],ds[i])
            old,other = basis[0],basis[i]
            basis[0] = [a*x+b*y for x,y in zip(old,other)]
            basis[i] = [-(ds[i]//g)*x+(ds[0]//g)*y for x,y in zip(old,other)]
            ds[0],ds[i] = g,0
        need(abs(ds[0]) == 1, 'unit residual before integral order increment')
        basis[0] = [p*Poly([0,1]) for p in basis[0]]
        m=(n+1)//2+1
        if (n+1)%2 == 0 and m in ms:
            need(abs(int(fmpz_mat([[int(p(1)) for p in row] for row in basis]).det())) == 1,
                 'integral basis determinant has unit coefficient')
            need(all(residual(row,c,square,k) == 0 for row in basis for k in range(n+1)),
                 'complete integral contact rows')
            out[m] = [degree(b) for b in basis]
    return out


def main():
    sys.set_int_max_str_digits(0)
    indices = read('order_basis')
    expected = {
        'dense':[5,14,26,29,37,65], 'sparse':[5,14,26,27,31,43],
        'seed2':[5,14,23,26,37,57], 'thin':[5,14,26,45,55,65],
        'x27':[3,5,14,26,31,56], 'x77031':[3,5,14,26,40],
        'x4098':[4], 'x62':[4],
    }
    need([(r['name'],r['m']) for r in indices] ==
         [(name,m) for name,ms in expected.items() for m in ms], 'complete 37-case order grid')
    words=json.loads((ASSETS/'clearance_words.json').read_text())
    sources={}
    bases={}
    rows={}
    for name,ms in expected.items():
        if name.startswith('x'):
            c,C,_ = integer_source(int(name[1:]),2*max(ms))
        else:
            w=words[name]['word']
            c,C=literal(w),realize(w)+1
        sources[name]=(c,C)
        for m,B in snapshots(c,ms).items():
            bases[name,m]=B
            rows[name,m]=native_rows(B,m)
    ranks={}
    pair_ranks={}
    for r in indices:
        name,m=r['name'],r['m']
        c,_=sources[name]
        B=bases[name,m]
        R=rows[name,m]
        M=fmpz_mat([flatten(a) for a in R])
        need(M.rank() == len(R) == r['native_dimension'], 'independent native rational span')
        square = conv(c,c,2*m-2)
        high = fmpz_mat([[f[k-i] for f in (c,square) for i in range(m-1)]
                         for k in range(m,2*m-2)])
        need(2*(m-1)-high.rank() == len(R), 'complete native rational span')
        need([degree(b) for b in B] == r['degrees'], 'retained native degree profile')
        snf=M.snf()
        index=math.prod(abs(int(snf[k,k])) for k in range(M.nrows()))
        need(index == int(r['native_shift_saturation_index']), 'exact native saturation index')
        factor=int(fmpz_mat([[int(p(1)) for p in b] for b in B]).det())
        need(factor == int(r['primitive_basis_det_factor']), 'rational basis determinant coefficient')
        ev=fmpz_mat([[sum(x*2**k*3**(m-1-k) for k,x in enumerate(p)) for p in a] for a in R])
        ranks[name,m]=int(ev.rank())
        need(ranks[name,m] == r['ev_rank'], 'native evaluation rank')
        T=fmpz_mat([[c[m-1+a-i] for i in range(m-1)] for a in range(m-1)])
        need(bool(T.det()) == r['detT_nonzero'], 'exact diagonal contact determinant')
        square=conv(c,c,2*m-2)
        paired=fmpz_mat([[f[k-i] for i in range(m-1)]
                        for f in (c,square) for k in range(m,2*m-2)])
        pair_ranks[name,m]=int(paired.rank())
        need((paired.rank() == m-1) == (ev.rank() == 3), 'paired-contact rank equivalence')
    witnesses=read('saturated_repair')
    grid={name:ms for name,ms in expected.items()}
    grid['x27']=[14,26,31,56]
    grid['x77031']=[14,26,40]
    need([(r['name'],r['m']) for r in witnesses] ==
         [(name,m) for name,ms in grid.items() for m in ms], 'complete 33-case selected witness grid')
    table={}
    for r in witnesses:
        name,m=r['name'],r['m']
        c,C=sources[name]
        need(C == int(r['C']), 'one unchanged positive ordinary C on each path')
        A=r['selected_witness']
        need(len(A)==3 and all(len(p)==m for p in A) and not A[1][-1] and not A[2][-1],
             'every native cap in retained selected witness')
        need(all(type(x) is int for p in A for x in p), 'all witness coefficients integral')
        need(not any(Source(c,C).series(A,2*m-2)), 'every contact coefficient in selected witness')
        need(I_value(A,C,m) != 0, 'original nonzero source integer')
        need(wnorm(A) == Q(r['saturated_LLL_price']), 'original weighted witness price')
        selected=[a for a in rows[name,m] if I_value(a,C,m)]
        need(bool(selected), 'primitive candidate selection exists on finite control')
        need(min(wnorm(a) for a in selected) == Q(r['primitive_basis_price']), 'primitive candidate price')
        need(r['native_rank'] == len(rows[name,m]), 'actual native rational dimension')
        e=(1+sum(c[:(m+1)//2])).bit_length()-1
        need(e == r['e'] and 1+sum(c[:(m+1)//2]) == 2**e, 'literal cumulative exponent')
        table[name,m]=r
    need(sources['dense'][0][:8] == [0,1,0,6,8,0,0,16], 'displayed native m5 literal')
    need(int(indices[0]['native_shift_saturation_index']) == 131589792, 'displayed native m5 index')
    need(table['dense',5]['selected_witness'] == [[0,0,0,0,-1],[0,0,0,2,0],[0,0,-1,0,0]]
         and Q(table['dense',5]['saturated_LLL_price']) == Q(100,81), 'displayed short native square')
    coords=read('saturation_denominators')
    need(coords[0]['coordinates'] == ['-3/68','0','-1/68','0','0']
         and int(coords[0]['denominator']) == 68, 'displayed unique localization coordinates')
    need([(r['name'],r['m']) for r in coords] == [('dense',5),('dense',14),('dense',26),('seed2',23)],
         'complete localization witness list')
    for r in coords:
        key=r['name'],r['m']
        M=fmpq_mat([flatten(a) for a in rows[key]])
        alpha=fmpq_mat([[fmpq(x)] for x in r['coordinates']])
        v=fmpq_mat([[x] for x in flatten(table[key]['selected_witness'])])
        need(M.transpose()*alpha == v, 'all original coefficients in rational saturation identity')
        den=math.lcm(*(Q(x).denominator for x in r['coordinates']))
        need(den == int(r['denominator']) and valuation(den) == r['v2'], 'unique coordinate denominator')
        need(den >> r['v2'] == int(r['odd_part']) > 1, 'witness outside binary-only saturation')
    failures=read('construction_failures')
    transitions=[('dense',29,37,30),('dense',37,65,94),('sparse',27,31,22),('sparse',31,43,50),
                 ('seed2',23,37,22),('seed2',37,57,26),('thin',45,55,7),('thin',55,65,8)]
    need([(r['name'],r['oldm'],r['m'],r['Q']) for r in failures] == transitions,
         'complete bare-construction comparison list')
    for name,a,b,q in transitions:
        if name == 'thin':
            gains=json.loads((ASSETS/'clearance_gains_thin_graph.json').read_text())
            need(next(r['Q'] for r in gains if r['oldm']==a and r['m']==b)==q, 'retained thin block clearance')
        else:
            gains={r['m']:r for r in json.loads((ASSETS/('clearance_gains_'+name+'.json')).read_text())}
            need(gains[b].get('sumQ',0)-gains[a].get('sumQ',0)==q, 'retained complete block clearance')
        A,B=table[name,a],table[name,b]
        ratio=(Q(B['primitive_basis_price'])/Q(A['primitive_basis_price'])/
               (Q(4,3)**(b-a)*Q(2)**(B['e']-A['e'])))**50*2**q
        need(ratio > 1, 'bare constructed transport fails by exact rational exponentiation')
    integral=read('integral_transport')
    need([(r['name'],r['m']) for r in integral] ==
         [(name,m) for name in ('dense','x27') for m in (5,14,26)], 'complete integral-update grid')
    for name in ('dense','x27'):
        ds=integral_snapshots(sources[name][0],[5,14,26])
        for r in (r for r in integral if r['name']==name):
            need(ds[r['m']]==r['shifted_degrees'], 'retained integral degree profile')
            need(sum(ds[r['m']])-2*r['m']==r['degree_sum_excess'], 'native cap excess')
    controls=read('presence_checks')
    need(len(controls)==39 and [(r['name'],r['m']) for r in controls[:37]] ==
         [(r['name'],r['m']) for r in indices], 'complete presence controls')
    for r in controls[:37]:
        need(r['native_ev_rank']==ranks[r['name'],r['m']] and
             r['paired_rank']==pair_ranks[r['name'],r['m']] and r['columns']==r['m']-1, 'retained paired ranks')
    need([(r['name'],r['m'],r['det'],r['det_valuation'],r['tropical_min'],r['minimum_count'])
          for r in controls[37:]] == [('three_ties',4,20480,12,12,3),('x27_cancellation',7,512,9,7,2)],
         'two stated literal tropical counterexamples')
    for r in controls[37:]:
        c,m=r['literal'],r['m']
        for j in range(len(c)):
            s=1+sum(c[:j+1])
            need(s>0 and s&(s-1)==0, 'tropical input retains every literal cumulative power')
        if r['name']=='x27_cancellation':
            need(c==integer_source(27,len(c))[0], 'ordinary orbit tropical control')
        T=[[c[m-1+a-i] for i in range(m-1)] for a in range(m-1)]
        need(T==r['matrix'], 'full tropical matrix from its literal')
        det=int(fmpz_mat(T).det())
        weights=[sum(valuation(T[i][p[i]]) for i in range(m-1))
                 for p in itertools.permutations(range(m-1)) if all(T[i][p[i]] for i in range(m-1))]
        need(det==r['det'] and valuation(det)==r['det_valuation'], 'exact signed determinant')
        need(min(weights)==r['tropical_min'] and weights.count(min(weights))==r['minimum_count'],
             'all minimizing tropical assignments')
    c=[2**j for j in range(40)]
    A=[[3,4,4],[-4,0,0],[1,0,0]]
    need(not any(Source(c,3).series(A,4)) and I_value(A,3,3)==256 and wnorm(A)==Q(112,9),
         'native cycle low-order selection control')
    for m in (4,5,6,20):
        need(all(I_value(a,3,m)==0 for a in normal_basis(Source(c,3),m)), 'complete native cycle capture')
    print('native order, saturation, source-selection and tropical controls replayed', flush=True)


if __name__ == '__main__':
    main()
    raise SystemExit(CHECK.finish())
