"""Check weighted window lifts at their stated finite scope.

Integer and rational arithmetic checks the compact dual witnesses, complete
native banks and image lattices, reciprocal and packet examples, the finite
GE source-length certificate, and the retained control domains. The proofs
of the infinite statements are separate. Full and quick mode have identical
coverage; neither mode performs the discarded Gram-matrix discovery search.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

from flint import fmpz_mat, fmpq_poly
from tools import Checker, evidence_parser
from util.common import need, exact_part, kernel, height, orbit, short_source
from util import local, images, controls, native_charge, source_duals

ASSETS = Path(__file__).resolve().parent / 'assets'


def read(name):
    return json.loads((ASSETS / (name + '.json')).read_text())


def same(actual, expected, label):
    need(exact_part(actual) == exact_part(expected), label)


def local_bounds():
    reciprocal = local.fib_bound()
    need(reciprocal['polynomials'] == 4096, 'All twelve-bit reciprocal inputs')
    packets = local.packet_tests()
    need(len(packets['cases']) == 8, 'Eight growing packets and four weights each')
    theta = F(128, 243)
    bound = (1-theta)/(1-theta-theta**3)
    for N in (16, 24, 40, 60, 80, 120):
        L, b = 3*N//4, N+1
        word = [int(j in (b, b-2, b-3)) for j in range(1, N+L+1)]
        T, K = kernel(word, N)
        basis = []
        for j in range(3):
            a = [int(i == j) for i in range(3)]
            for h in range(L):
                a.append(-a[h]-a[h+2])
            a += [0]*(b-len(a))
            basis.append(a)
        basis += [[int(i == j) for i in range(b)] for j in range(L+3, b)]
        need(len(basis) == len(K) and fmpz_mat(basis).rank() == len(K),
             'Sparse explicit basis has full kernel rank')
        need(all(not any(T*fmpz_mat(b, 1, a)) and height(a) <= bound for a in basis),
             'Sparse basis annihilates every window within the uniform bound')
        f = fmpq_poly([1, 1, 0, 1])
        Q, R = divmod(fmpq_poly([0]*(L+3)+[1]), f)
        need(Q.degree() == L and R.degree() < 3, 'Declared Euclidean quotient')
        coeff = list(Q)
        need(all(x.denominator == 1 for x in coeff), 'Integral monic quotient')
        a = [-int(x) for x in coeff]+[0]*(b-len(coeff))
        need(not any(T*fmpz_mat(b, 1, a)), 'The relevant Pade denominator is in the kernel')
    sample = [1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0]
    rec = local.cf(sample)
    need([r['c'] for r in rec['steps']] ==
         ['1', '-1', '-1', '2', '-3/2', '1/6', '4/3', '3/2', '-7/2', '12/7', '-1/21'],
         'Recursive quotients with every exact pivot')
    need(rec['steps'][0]['next_prefix'] == ['1','0','-1','-1','1','2','-1','-3','-1'],
         'Binary closure fails at the first quotient')
    need(rec['raw_denominator_charge'] == '21168' and rec['signed_pivot_product'] == '-2/7',
         'Raw denominators and determinant charge are distinct quantities')


def finite_ge_bound():
    p, q, c = 243, 128, 115
    first, last = 452, 1899
    B, h = 3*2**453, 3*first//4
    count = 0
    for N in range(first, last+1):
        L = 3*N//4
        need(B**2*p**(2*N+4)*(N+1)**L < c**2*q**(2*L+2*N+2),
             'Every Cramer family is below its full source conductor')
        count += 1
    need(count == 1448 and last+1+3*last//4 == 3324,
         'Exact source-bound interval and required path length')
    need(p**(2*(last+1-h)) > 4*h**(h+4)*q**(2*(last+1-h)),
         'Strict contradiction with the finite state bound')


def dual_certificates():
    records = read('dual_certificates')
    need([r['N'] for r in records] == [60, 120], 'Both declared certificate scales')
    theta = F(128,243)
    for rec in records:
        N = rec['N']
        y, word = 2, []
        for j in range(N+3*N//4+1):
            e = y % 2
            if j:
                word.append(e)
            y = (3*y+e)//2
        need(''.join(map(str, word)) == rec['word'], 'One fixed positive ceiling source')
        T, K = kernel(word, N)
        H, U = T.transpose().hnf(transform=True)
        need(U*T.transpose() == H and abs(int(U.det())) == 1,
             'Unimodular saturated-kernel construction')
        V, D = list(map(int, rec['dual_numerators'])), int(rec['denominator'])
        need(len(V) == N+1 and D > 0, 'Complete integer dual input')
        pairings = [sum(a[i]*V[i] for i in range(N+1)) for a in K]
        need(all(v % D == 0 for v in pairings) and any(pairings),
             'Nonzero integer functional on the entire saturated kernel')
        norm = max(F(abs(v), D)/theta**i for i, v in enumerate(V))
        need(norm*rec['certified_strict_lower'] < 1,
             'Strict weighted dual bound, independent of the discovery method')


def source_images():
    cases = [(27,24,3,1),(837799,80,3,1),(2**20-1,24,3,1),
             (5,24,3,-1),(17,24,3,-1),(1,24,5,1),(13,24,5,1)]
    fresh = [images.ceiling(N) for N in (16,24,60,120)]
    fresh += [images.native(*v) for v in cases]
    fresh += [images.native(short_source(r)[0],72) for r in (2,4,8)]
    same(fresh, read('source_images'), 'Complete pair and joint image lattices')
    for row in fresh:
        if row['label'] == 'fixed ceiling source 2' and row['N'] in (24,60,120):
            need(row['pair_image']['basis'] == [['1','1'],['0','2']],
                 'The control image attains the full conductor congruence')
        if '3x-1' in row['label'] or '5x+1' in row['label']:
            need(row['pair_image']['rank'] == row['joint_image']['rank'] == 0,
                 'Actual affine cycle controls preserve the exceptional rank')


def native_prices():
    rows = read('native_rows')
    need(len(rows) == 8, 'Six canonical native rows and two retained optimum rows')
    source_values = {}
    for rec in rows:
        seed, N, a = int(rec['source']), rec['N'], list(map(int, rec['row']))
        b, L = N+1, 3*N//4
        M = b+L
        n,g,Y,d = orbit(seed,M+1)
        need(len(a) == b and gcd(*a) == 1, 'Whole primitive original-window row')
        need(all(sum(a[i]*d[b+t-i] for i in range(b)) == 0 for t in range(L)),
             'Every native annihilator equation')
        gamma = sum(a[i]*g[b-i] for i in range(b))
        s = sum(a[i]*Y[b-i] for i in range(b))
        need(gamma != 0 and s % 2**L == 0, 'Native direction and full conductor')
        need(sum(a[i]*g[M-i] for i in range(b)) == 3**L*gamma, 'Endpoint Gamma transport')
        BY = sum(abs(a[i])*Y[b-i] for i in range(b))
        FY = sum(abs(a[i])*Y[M-i] for i in range(b))
        FG = sum(abs(a[i])*g[M-i] for i in range(b))
        price = F(BY, 2**L*abs(gamma))
        f0, w, x = F(3,2)**L*F(BY,FY), F(FY,FG), F(FG,3**L*abs(gamma))
        C = [F(2,3)**j*Y[j] for j in range(M+1)]
        ratio = max(C[j+L]/C[j] for j in range(1,b+1))
        mu = min(n[L+1:M+1])
        need(f0*w*x == price and 1/ratio <= f0 <= 1 and x >= 1 and w >= mu,
             'Exact price factorization and its one-way lower bounds')
        need(price >= mu/ratio, 'Whole endpoint-window source floor')
        source_values[(seed,N,rec['kind'])] = (s,a)
    for seed,N in [(27,24),(837799,80)]:
        s0,_ = source_values[(seed,N,'canonical')]
        s1,a = source_values[(seed,N,'retained optimum')]
        factor = F(s0,s1)
        need(any((factor*v).denominator != 1 for v in a),
             'Rational rescaling into the fixed source coset is not an integer lift')
    _,_,_,d = orbit(27,60)
    companion = [-255,9,3,162,-201,27,94]
    need(all(sum(companion[i]*d[t+i] for i in range(7)) == 0 for t in range(6)),
         'Actual original-27 companion windows')
    need(sum(companion[i]*d[6+i] for i in range(7)) != 0,
         'The companion does not continue to its next window')
    need(F(abs(companion[0]),abs(companion[-1])) == F(255,94),
         'Complete companion determinant retains primes 5,17,47')


def burst_products():
    inputs = read('finite_product_inputs')
    need(len(inputs) == 36, 'All native and five-map fixed-dimension tests')
    for rec in inputs:
        fresh = local.form_product(int(rec['seed']),rec['r'],rec['m'])
        same({k:fresh[k] for k in rec},rec,'Exact valuations and primitive product content')


def other_controls():
    fresh = dict(sturmian=controls.sturmian(),balance=controls.balance_tests(),
                 rationals=controls.rational_tests(),retained_ge=controls.retained_ge())
    same(fresh,read('control_inputs'),'Exact finite repetition, balance and rational domains')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    legs = [('binary inverses, integral packet bases and quotient scope',local_bounds),
            ('finite guarded GE source-length certificate',finite_ge_bound),
            ('integer dual certificates for the last minimum',dual_certificates),
            ('whole-source pair and native triple images',source_images),
            ('native Gamma price and fixed-coset integrality',native_prices),
            ('exact burst products and actual five-map normalization',burst_products),
            ('repetition, balance and rational control scope',other_controls),
            ('fifteen exact native optimum certificates and width-growth counterexamples',native_charge.run),
            ('fixed source-value fibers and exact source-zero optima',native_charge.source_fibers),
            ('seven intrinsic first-dual-minimum certificates',source_duals.minimum_certificates),
            ('actual finite source-dual controls',source_duals.finite_dual_controls),
            ('literal coherence, native drift and all-depth residue wraps',source_duals.literal_source_repairs)]
    for label, check in legs:
        try:
            check()
            checker.check(label,True)
        except Exception as exc:
            checker.check(label,False,str(exc))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
