"""Check exact finite witnesses for source budgets and polynomial escape.

Default and --quick both check the full declared finite domain. Floating
diagnostic logarithms are never proof inputs. No infinite exclusion is tested.
"""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from math import gcd, lcm
from pathlib import Path
import json
import sys

from flint import fmpz_mat, fmpz_poly, fmpq_poly, fmpq, ctx
from tools import Checker, evidence_parser
from util.common import need, native, lift
from util import source_budget_checks as budgets
from util import differential_escape as differential
from util import differential_compression as compression
from util import reduced_native_price as reduced

ctx.threads = 1
ASSETS = Path(__file__).resolve().parent / 'assets'


def ZP(values):
    return fmpz_poly([int(v) for v in values])


def QP(values):
    return fmpq_poly([fmpq(str(v)) for v in values])


def read(name):
    return json.loads((ASSETS / (name + '.json')).read_text())


def ev(poly, x):
    return sum(F(str(c))*x**i for i, c in enumerate(poly.coeffs()))


def order(poly):
    return next((i for i, v in enumerate(poly.coeffs()) if v), None)


def matches_mod(poly, precision):
    return not poly or order(poly) >= precision


def exact_part(value):
    if isinstance(value, dict):
        return {k: exact_part(v) for k, v in value.items()
                if not k.startswith('log2') and not isinstance(v, float)}
    if isinstance(value, list):
        return [exact_part(v) for v in value]
    return value


def verify_lp(record, T, u, weights):
    n = len(u)
    H, U = fmpz_mat(T).transpose().hnf(transform=True)
    basis = [[int(U[j, i]) for i in range(n)] for j in range(n)
             if all(H[j, k] == 0 for k in range(H.ncols()))]
    need(len(basis) == record['dim'], 'Saturated LP kernel dimension')
    if record['gamma_zero']:
        need(all(sum(a*b for a, b in zip(v, u)) == 0 for v in basis),
             'Gamma is zero on the entire kernel')
        return
    a = record['row']
    gamma = sum(x*y for x, y in zip(a, u))
    need(gamma == int(record['gamma']) and gamma != 0, 'Actual LP Gamma')
    need(all(sum(x*y for x, y in zip(a, t)) == 0 for t in T), 'Primal membership')
    price = F(record['raw_price'])
    need(sum(abs(x)*w for x, w in zip(a, weights)) == price*abs(gamma), 'Primal price')
    sigma = [F(v) for v in record['subgradient']]
    need(len(sigma) == n and all(abs(v) <= 1 for v in sigma), 'Dual box')
    need(all(not a[i] or sigma[i] == (1 if F(a[i], gamma) > 0 else -1)
             for i in range(n)), 'Complementary subgradients')
    for v in basis:
        need(sum(v[i]*weights[i]*sigma[i] for i in range(n)) ==
             price*sum(v[i]*u[i] for i in range(n)), 'Exact dual equality on saturated kernel')


def directional():
    records = read('directional_checks') + [read('quinary')]
    need({(r['seed'], r['N'], r['m'], r['c']) for r in records} ==
         {(27,24,3,1),(837799,80,3,1),(2**20-1,24,3,1),
          (5,24,3,-1),(17,24,3,-1),(13,24,5,1),(27,24,5,1),(7,24,5,1)},
         'Complete native, rational-replay and affine-control domain')
    for r in records:
        seed, N, m, c, L = (r[k] for k in ('seed','N','m','c','L'))
        b, M = N+1, N+1+L
        data = native(seed, M+2, m, c)
        ns, gs, ys, ds, bits, offsets, odds = data
        T = [[ds[b+t-i] for i in range(b)] for t in range(L)]
        u, w = gs[1:b+1][::-1], list(map(F, ys[1:b+1][::-1]))
        verify_lp(r['actual'], T, u, w)
        C = [F(ys[j])*F(2,m)**j for j in range(b+1)]
        smooth = [C[b]*F(m,2)**j for j in range(b,0,-1)]
        verify_lp(r['smooth'], T, u, smooth)
        twin = [F(seed)]
        for bit in bits:
            twin.append((m*twin[-1]+c*bit)/2)
        TT = [[c*bits[b+t-i] for i in range(b)] for t in range(L)]
        verify_lp(r['twin'], TT, [1]*b, twin[1:b+1][::-1])
        need(r['twin']['first_noninteger'] == next((j for j, y in enumerate(twin) if y.denominator != 1), None),
             'Exact first noninteger replay state')
        if not r['actual']['gamma_zero']:
            need(r['actual']['bank'] == lift(seed, r['actual']['row'], data, m), 'Full original LP bank')
            pa, ps = F(r['actual']['raw_price']), F(r['smooth']['raw_price'])
            ratios = [smooth[i]/w[i] for i in range(b)]
            need(min(ratios)*pa <= ps <= max(ratios)*pa, 'Exact weight stability interval')
            if not r['twin']['gamma_zero']:
                pt = F(r['twin']['raw_price'])
                need(F(r['twin']['correct_D_actual_over_D_twin']) == m**L*pt/pa,
                     'Native endpoint multiplier is retained')


def source_budgets():
    data = read('source_budget_checks')
    need({(r['p'], r['q'], r['N']) for r in data['delayed']} ==
         {(p,q,N) for p,q in ((9,8),(243,128),(2187,2048)) for N in (24,48)},
         'Full transient domain')
    for r in data['delayed']:
        got = budgets.delayed_case(r['p'], r['q'], r['N'])
        need(exact_part(got) == exact_part(r), 'Full source, conductor, coset and ordinary replay')
    for r in data['cycles']:
        need(budgets.signed_cycle(r['seed'], r['m'], r['c']) == r, 'Actual cycle defect')


def poles():
    records = read('pole_checks')
    need({(r['p'],r['q'],r['N']) for r in records} == {(9,8,48),(243,128,48),(2187,2048,48)}, 'Pole domain')
    for r in records:
        p,q,N,M = (r[k] for k in ('p','q','N','M'))
        beta, K = F(q,p), F(q-1,p-q)
        ys,e = [1],[]
        for _ in range(M+1):
            e.append((-p*ys[-1]) % q)
            ys.append((p*ys[-1]+e[-1])//q)
        A,P = ZP(r['A']), ZP(r['P'])
        need(matches_mod(A*ZP(e)-P,M), 'Stored Pade precision')
        need(p*ev(A,beta)+ev(P,beta) == 0 and ev(A,beta) != 0, 'Nonroot source-zero witness')
        h = sum(abs(v) for v in r['A'])
        bound = K*h*beta**M
        need(abs(ev(A,beta)) <= bound, 'Source-zero tail bound')
        hbeta = sum(abs(v)*beta**i for i,v in enumerate(r['A']))
        need(p**(N+1)*(1+K)*hbeta < q**M, 'Complete cheap-row conductor bound')
        for t in r['tests']:
            radius = F(t['radius'])
            floor = abs(r['A'][0])*(1-beta/radius)**A.degree()
            need((floor > bound) == t['root_inside_certified'], 'Exact root-disk certificate')
        fc, factors = A.factor()
        need(int(fc) == int(r['factorization']['content']), 'Factor content')
        need([(list(map(int,f.coeffs())),int(k)) for f,k in factors] ==
             [(z['coefficients'],z['multiplicity']) for z in r['factorization']['factors']], 'Exact rational factorization')
        z = r['bezout']
        A2,P2,C1,C2 = QP(z['A2']),QP(z['P2']),QP(z['C1']),QP(z['C2'])
        need(C1*QP(r['A'])+C2*A2 == 1, 'Full Bezout identity')
        need(matches_mod(A2*QP(e)-P2,M) and p*ev(A2,beta)+ev(P2,beta) == 0, 'Second source-zero pair')
        B = C1*QP(r['P'])+C2*P2
        need(B == QP(z['B_after_cancellation']) and B.degree() >= M, 'Paid numerator degree loss')
        need(ev(B,beta) == -p and all(B[i] == e[i] for i in range(M)), 'Preserved source and digit jet')
        den = lcm(*(F(str(v)).denominator for poly in (C1,C2,B) for v in poly.coeffs()))
        ints = [int(F(str(v))*den) for v in B.coeffs()]
        common = den
        for v in ints:
            common = gcd(common,v)
        need(den == int(z['all_prime_denominator']) and common == int(z['full_pair_content']), 'All-prime Bezout clearing and content')
        need(p*F(z['primitive_constant_denominator'])+ev(ZP(z['primitive_B']),beta) == 0, 'Primitive source zero')


def trajectory(r):
    p,q,M = r['p'],r['q'],r['M']
    y0 = int(r.get('y0',r.get('source')))
    if r['label'] == 'fixed ceiling':
        e,ys = [],[y0]
        for _ in range(M):
            e.append((-p*ys[-1]) % q)
            ys.append((p*ys[-1]+e[-1])//q)
    elif r['label'] == 'guarded delayed binary':
        L = M-r['N']-1
        e = [int(j == L or (j>=L+2 and (j-L-2)%4<2)) for j in range(M)]
        ys = budgets.realize(e,p,q,106 if p==243 else 0,p-q if p!=9 else 1)
        need(ys[0] == y0, 'Unchanged native chart original')
        x0 = budgets.chart_x(y0,p)
        need(x0.denominator == 1 and x0 > 0, 'Positive ordinary chart source')
        bits = [int(b) for digit in e for b in budgets.WORDS[p][digit]]
        data = native(int(x0),len(bits))
        need(data[4] == bits, 'Every physical parity and conductor guard')
        for j,y in enumerate(ys):
            need(budgets.chart_y(data[0][j*len(budgets.WORDS[p][0])],p) == y, 'Every chart endpoint')
    else:
        data = native(y0,M)
        e,ys = data[3],data[2]
    return e,ys


def differential_pairs():
    records = read('differential_escape')
    need(len(records)==8, 'Eight differential first tests')
    for r in records:
        e,ys = trajectory(r)
        p,q,c,y0,M = r['p'],r['q'],r['c'],int(r['y0']),r['M']
        beta = F(q,p)
        z = r['derivative_escape']
        A1,P1,A2,P2 = (ZP(z[k]) for k in ('input_A1','input_P1','input_A2','input_P2'))
        for A,P in ((A1,P1),(A2,P2)):
            need(matches_mod(A*ZP(e)-P,M) and p*y0*ev(A,beta)+c*ev(P,beta)==0, 'Input pair precision and original source zero')
        W = A1*P2-A2*P1
        C = A1.derivative()*A2-A1*A2.derivative()
        D = P1.derivative()*A2-P2.derivative()*A1
        need(W == ZP(z['W']) and C == ZP(z['A']) and D == ZP(z['P']), 'Differential identities')
        need(W == ZP([0,1])**M*ZP([-q,p])*ZP(z['residual_R']), 'Entire determinant factorization')
        value = p*y0*ev(C,beta)+c*ev(D,beta)
        need(value == -c*ev(W.derivative(),beta) and value != 0, 'Useful differential source value')
        paid = differential.paid_pair(C,D,e,p,q,c,y0,M-1)
        for k,v in exact_part(paid).items():
            need(v == z[k], 'Full differential price: '+k)
        if 'common_factor_escape' in r:
            z = r['common_factor_escape']
            got = differential.paid_pair(ZP(z['A']),ZP(z['P']),e,p,q,c,y0,M)
            need(exact_part(got)==exact_part(z), 'Paid common-root alternative')
        if r['label'] in ('fixed ceiling','guarded delayed binary'):
            for j,digit in enumerate(e):
                y,nxt,a = ys[j],ys[j+1],c*digit
                h = p*(2*a-(p-q))*y+a*(a+q)
                need(q*q*nxt*(nxt+1)==p*p*y*(y+1)+h, 'Adjacent-product closure')
                if r['label']=='guarded delayed binary':
                    need(h==p*(p-q)*((2*digit-1)*y+digit), 'Boolean specialization')


def compressions():
    records = read('differential_compression')
    need({(r['p'],r['q'],r['N']) for r in records} == {(9,8,48),(243,128,48),(2187,2048,48),(9,8,80)}, 'Complete compression domain')
    for r in records:
        fresh = compression.compressed_case(r['p'],r['q'],r['N'])
        for key in ('zero_pairs','differential_generators','high_constraint_rank','combination_kernel_dimension',
                    'compressed_image_rank','entire_differential_span_rank','minimum_nonzero_degree_in_span',
                    'minimum_source_nonzero_degree_in_span'):
            need(fresh[key]==r[key], 'Rational-span certificate: '+key)
        e,ys = trajectory(dict(label='fixed ceiling',source=1,**{k:r[k] for k in ('p','q','N','M')}))
        z = r['best_minimum_degree_witness']
        paid = differential.paid_pair(ZP(z['A']),ZP(z['P']),e,r['p'],r['q'],1,1,r['M']-1)
        need(exact_part(paid)==exact_part(z), 'Retained minimum-degree witness price')


def modules():
    inputs = read('differential_escape')
    records = read('module_escape')
    need(len(records)==10, 'All module and saturation-order tests')
    X = QP([0,1])
    for r in records:
        source = next(z for z in inputs if (z['label'],z['p'],z['N'])==(r['label'],r['p'],r['N']))
        e,ys = trajectory(source)
        p,q,c,y0,M = source['p'],source['q'],source['c'],int(source['y0']),source['M']
        beta = F(q,p)
        basis = [[QP(v) for v in row] for row in r['basis']]
        pivots = {}
        for row in basis:
            pos = max(range(2), key=lambda j: (row[j].degree(), j))
            need(pos not in pivots, 'Distinct leading positions')
            pivots[pos] = row[pos].degree()
        need([pivots[j] for j in range(2)] == r['popov_degrees'] and
             sum(pivots.values()) == M+1, 'Complete pivot degree budget')
        for A,P in basis:
            need(matches_mod(A*QP(e)-P,M) and p*y0*ev(A,beta)+c*ev(P,beta)==0, 'Complete zero-module membership')
        det = basis[0][0]*basis[1][1]-basis[1][0]*basis[0][1]
        quotient, rem = divmod(det,X**M*(p*X-q))
        need(not rem and quotient.degree()==0 and bool(quotient), 'Full module determinant, no missing factor')
        z = source['derivative_escape']
        peeled = r['common_factor_removed_before_module']
        old = [QP(z[k]) for k in (('primitive_A','primitive_P') if peeled else ('A','P'))]
        A,P = [QP(v) for v in r['rational_remainder']]
        before = p*y0*ev(old[0],beta)+c*ev(old[1],beta)
        need(before == F(r['original_specialization']) and before == p*y0*ev(A,beta)+c*ev(P,beta) and before != 0,
             'Useful original value preserved by reduction')
        need(matches_mod((old[0]-A)*QP(e)-(old[1]-P),M), 'Subtracted pair is in the whole zero module')
        need(A.degree()<r['popov_degrees'][0] and P.degree()<r['popov_degrees'][1], 'Remainder pivot degrees')
        den = lcm(*(F(str(v)).denominator for poly in (A,P) for v in poly.coeffs()))
        integers = [[int(F(str(v))*den) for v in poly.coeffs()] for poly in (A,P)]
        common = 0
        for row in integers:
            for v in row:
                common = gcd(common,v)
        need(den==int(r['all_prime_denominator']) and common==int(r['coefficient_content']), 'Full clearing and content')
        AA,PP = [ZP([v//common for v in row]) for row in integers]
        paid = differential.paid_pair(AA,PP,e,p,q,c,y0,z['precision'] if peeled else M-1)
        need(exact_part(paid)==exact_part(r['paid']), 'Primitive value, conductor and complete bill')
        if r['label'].startswith('native '):
            data = native(y0,M)
            row = r['original_window_row']
            N = r['N']; L=3*N//4
            need(all(sum(row[i]*data[3][k-i] for i in range(N+1))==0 for k in range(N+1,N+1+L)), 'Original-window membership')
            bank = lift(y0,row,data)
            need(bank == r['original_window_bank'] and bank['gamma']!=0, 'Whole ordinary lift and nonzero Gamma')
            need(F(bank['bill'],2**L*abs(bank['gamma']))==F(r['original_window_price']), 'Homogeneous native price')
        if 'ordinary_pullback' in r:
            pull = r['ordinary_pullback']
            need(int(pull['A'])*int(pull['source'])+int(pull['B'])==pull['denominator']*F(paid['value']), 'Entire binary ordinary pullback')


def reduced_prices_and_cycles():
    records = read('reduced_native_price')
    need(len(records['price'])==6 and len(records['cycles'])==4, 'Reduced price and affine control domain')
    for r in records['price']:
        fresh = reduced.test(r['seed'],r['N'],r['m'],r['carry'])
        for k in ('dimension','gamma_identically_zero'):
            need(fresh[k]==r[k], 'Reduced exact kernel: '+k)
        if not r['gamma_identically_zero']:
            need(fresh['price']==r['price'], 'Exact breakpoint optimum in the whole reduced space')
            data = native(r['seed'],r['N']+1+r['L'],r['m'],r['carry'])
            need(lift(r['seed'],r['row'],data,r['m'])==r['original_bank'], 'Reduced primitive original bank')
    for r in records['cycles']:
        guards = r['original_guards']
        data = native(int(r['y0']),r['M'],guards['multiplier'],guards['carry'])
        fresh = differential.run_case(r['label'],r['p'],r['q'],r['c'],int(r['y0']),data[3],data[2],r['N'],guards)
        need('derivative_escape' not in fresh and 'common_factor_escape' not in fresh, 'Actual affine-cycle zero controls')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for label, fn in [('native dual and weight certificates',directional),
                      ('full transient and actual affine banks',source_budgets),
                      ('source-zero roots and Bezout degree loss',poles),
                      ('useful differential escapes',differential_pairs),
                      ('full differential-span degree thresholds',compressions),
                      ('source-module reduction and every primitive price',modules),
                      ('reduced optima and actual cycle controls',reduced_prices_and_cycles)]:
        try:
            with redirect_stdout(StringIO()):
                fn()
            checker.check(label,True)
        except Exception as exc:
            checker.check(label,False,str(exc))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
