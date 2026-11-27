"""Reconstruct deep forms and projected shortest directions at the full price.

Default: 33280 terminal determinant polynomials; 144 forced flat-center tests;
30 shifted kernel/prime tests; 16 saturated quotients; the actual ramp n=8
persistence counterexample; four tropical/content controls at degree 14;
four exterior-content comparisons; six constant-window forms; native cycles.
--quick: 512 terminal polynomials, eight flat centers, 12 kernel/prime tests,
four quotients, two exterior comparisons. All specific persistence, tropical,
constant-window and native-cycle counterexamples are unchanged. One FLINT
thread; run under a 4 GiB memory ceiling. Finite panels prove no cofinal claim.
Every failure guard remains active with python -O.
"""

from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import importlib.util
import random
import sys

from flint import ctx, fmpz_mat
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1] / 'rectangular_forms'
sys.path[:0] = [str(BASE / 'valuation_selection/evidence/util'),
                str(BASE / 'evidence/util'), str(HERE / 'util')]

from checks import require
from determinants import optimum, polynomial_determinant
from forms import (bn_power, congruence, cut, frac, pair, quotient_data, rows, val)
from rectangular import cumulative, kernel_basis, matrix, vp, word

ctx.threads = 1
q, z = F(8, 9), F(128, 243)


def terminal_polynomial(bits, n):
    m, bottom = 8*n, (n-1)//2
    center, size = m-bottom, 3*bottom+2
    cc = cumulative(bits)

    def f(j):
        return j*(j-1)//2+cc[j]

    slope = f(center)-f(center-1)
    exponents = [[f(center+a-b)-f(center)-slope*(a-b)
                  for b in range(size)] for a in range(size)]
    require(all(e >= 0 for row in exponents for e in row), 'Convex supporting line')
    poly = polynomial_determinant(exponents)
    flat = bits[center-1:center+1] == [1, 0]
    if not bottom and flat:
        require(not poly, 'Actual order-one terminal degeneracy')
        return 0
    require(bool(poly), 'Nonzero terminal determinant polynomial')
    first = next(k for k in range(poly.degree()+1) if poly[k])
    if flat:
        dp, dm = 1+bits[center+1], 2-bits[center-2]
        degree = min(dp, dm)
        nu = int(dp == degree)+int(dm == degree)
        coefficient = (-1)**(bottom+1)*bottom*nu
    else:
        degree, coefficient = 0, 1
    require(first == degree and int(poly[first]) == coefficient,
            'Exact terminal leading coefficient and degree')
    require(matrix(bits, m, size-1, range(-bottom, n+1)).det() != 0,
            'Independent integer determinant specialization')
    return coefficient


def terminal_checks(quick):
    singular = []
    for local in product((0, 1), repeat=3):
        bits = [0]*6+list(local)
        if terminal_polynomial(bits, 1) == 0:
            singular.append(''.join(map(str, local)))
    require(singular == ['010', '110'], 'Complete order-one counterexamples')
    expected = {3: {1: 448, 2: 64}, 5: {1: 24576, -2: 4096, -4: 4096}}
    for n in ((3,) if quick else (3, 5)):
        counts = {}
        for local in product((0, 1), repeat=3*n):
            coefficient = terminal_polynomial([0]*(6*n)+list(local), n)
            require(vp(coefficient, 2) < 3, 'Unique least two-adic determinant term')
            counts[coefficient] = counts.get(coefficient, 0)+1
        require(counts == expected[n], 'Exhaustive terminal coefficient counts')
        print(f'    terminal n={n}: {sum(counts.values())} words', flush=True)
    rng = random.Random(9936403)
    for n in ((7,) if quick else (7, 11, 13, 15, 19, 23)):
        center = 8*n-(n-1)//2
        count = 8 if quick else 24
        for trial in range(count):
            bits = [rng.randrange(2) for _ in range(9*n)]
            bits[center-1:center+1] = [1, 0]
            bits[center-2], bits[center+1] = trial % 2, (trial//2) % 2
            require(vp(terminal_polynomial(bits, n), 2) < 3,
                    'Forced flat-center specialization')
        print(f'    flat terminal n={n}: {count} words', flush=True)


def shifted_checks(quick):
    failures = set()
    for name in ('center', 'thue_morse', 'period2'):
        for n in ((1, 9) if quick else (1, 5, 9, 13, 17)):
            nominal, bottom = 8*n, (n-1)//2
            bits = word(name, 9*n+24, nominal)
            center = nominal-bottom
            shift = int(bits[center-1:center+1] == [1, 0])
            m, d, cc = nominal+shift, 2*n-bottom, cumulative(bits)
            require(bits[m-bottom-1:m-bottom+1] != [1, 0], 'Strict shifted center')

            def price(anchor):
                ell = anchor-2*n
                return d*(2*anchor+5)+ell*ell+4*ell+2*cc[ell]

            e, olde = price(m), price(nominal)
            precision = 3*m*(m+2*n+1)//2+7*(m+n+1)
            oldv = 120*n*n+75*n+7
            require(precision-oldv == shift*(27*n+10), 'Full precision increment')
            require(e-olde == shift*(15*n+6+2*bits[6*n]), 'Full prefix-price increment')
            if shift:
                require(2**(precision-oldv) > 3**(e-olde), 'Ternary ceiling improves')
            if (name, n) == ('thue_morse', 9):
                require((m, e, precision) == (73, 5413, 10655), 'Shifted exact example')
            for prime in (3, 5):
                qp, zp = F(8, prime**2), F(128, prime**5)
                kernel, rank = kernel_basis(matrix(bits, m, d, range(1-bottom, n+1), p=prime))
                require(kernel.nrows() == 2 and rank == n+bottom, 'Deep row rank')
                require(matrix(bits, m, d-1, range(-bottom, n+1), p=prime).det() != 0,
                        'Shifted terminal injectivity')
                partial, total = [], F(0)
                for j in range(m+n+9):
                    total += qp**(j*(j-1)//2+cc[j])*zp**j
                    partial.append(total)
                t, values = qp**m*zp, []
                for r in rows(kernel):
                    b = sum((r[k]*t**k for k in range(d+1)), F(0))
                    a = sum((r[k]*t**k*partial[m-bottom-k] for k in range(d+1)), F(0))
                    olda = sum((r[k]*t**k*partial[m-k] for k in range(d+1)), F(0))
                    require(a == olda, 'Lowered and original truncations agree')
                    a, b = prime**e*a, prime**e*b
                    require(a.denominator == b.denominator == 1, 'Full original denominator')
                    require(max(abs(a), abs(b)) <= 5*max(map(abs, r))*prime**e,
                            'Full original height')
                    remainder = b*partial[-1]-a
                    require(not remainder or val(remainder, 2) >= precision, 'Finite remainder precision')
                    values.append([int(a), int(b)])
                require(fmpz_mat(values).det() != 0, 'Independent deep evaluations')
                determinant = int((kernel*kernel.transpose()).det())
                det_pass = 100*determinant*prime**(2*e) < 3*2**(2*precision)
                if prime == 3 and name != 'period2' and n in (13, 17):
                    require(not det_pass, 'Retained failure of the DET sufficient bound')
                    failures.add((name, n))
                if prime == 5:
                    require(5*5**e > 2**precision, 'Complete quinary price fails')
            print(f'    shifted {name} n={n}: M={m}, e={e}, V={precision}', flush=True)
    if not quick:
        require(len(failures) == 4, 'Four full-price DET failures')


def norm2(gram, coords):
    return sum(F(coords[i]*coords[j])*frac(gram[i, j]) for i in range(2) for j in range(2))


def shortest_checks(quick):
    for name in ('center', 'thue_morse', 'ramp', 'period2'):
        for n in ((4,) if quick else (4, 6, 8, 10)):
            st, _, basis, gram = quotient_data(word(name, 9*n, 8*n), n)
            pairs = [[int(x*3**st['E']) for x in pair(st, r)] for r in basis[:2]]
            aa, bb = [p[0] for p in pairs], [p[1] for p in pairs]
            beta, j, size = 36*n*(n+1), 3*n, 2*n+1
            k = beta-j*j-4*j-2*st['C'][j]
            reduced = congruence(gram, *aa, 3**k)
            original = cut(st, basis, gram, j)
            require(reduced['a'] == original['a'], 'Congruence flag equals the original cut')
            av = sum(x*y for x, y in zip(reduced['coords'], aa))
            bv = sum(x*y for x, y in zip(reduced['coords'], bb))
            require(av and bv and vp(av, 3) < vp(bv, 3), 'Shortest direction has TG')
            a, b, c = (reduced[key] for key in ('a', 'b', 'c'))
            area2 = a*c-b*b
            require(3*a*a <= 4*area2, 'Planar Hermite bound')
            require((3*area2/F(4*size*size))**(n+1) > bn_power(n)**4,
                    'Uniform area threshold dominates counting budget')
            require((area2/(a*size))**(n+1) > bn_power(n)**2, 'Exact transverse floor')
            content = gcd(*aa)
            zero = [aa[1]//content, -aa[0]//content]
            zb = sum(x*y for x, y in zip(zero, bb))
            require(zb and sum(x*y for x, y in zip(zero, aa)) == 0, 'Primitive A-zero line')
            require(vp(zb, 2) >= st['V'] and vp(zb, 3) >= beta, 'Both coprime B divisibilities')
            floor = F(2**(2*st['V']), 3**(2*(st['E']-beta)))*(1-st['t']**2)
            require(norm2(gram, zero) >= floor, 'A-zero projected norm lower bound')
            require((floor/F(size*3**(2*k)))**(n+1) > bn_power(n)**2, 'Paid competitor excludes A-zero')
            print(f'    shortest {name} n={n}: TG and A-zero exclusion', flush=True)


def persistence_counterexample():
    n = 8
    st, _, basis, gram = quotient_data(word('ramp', 9*n, 8*n), n)
    pairs = [[int(x*3**st['E']) for x in pair(st, r)] for r in basis[:2]]
    aa, bb = [p[0] for p in pairs], [p[1] for p in pairs]
    previous = None
    for k in range(1865, 1878):
        rr = congruence(gram, *aa, 3**k)
        u = rr['line']
        require(previous is None or u == previous, 'Thirteen consecutive minimizing levels')
        previous = u
        ha = val(F(sum(x*y for x, y in zip(u, aa))))
        hb = val(F(sum(x*y for x, y in zip(u, bb))))
        require((ha, hb) == (1871, 2732), 'Finite primitive valuations in actual ramp quotient')
        scalar = gcd(*rr['coords'])
        require(scalar == 3**max(0, k-ha), 'Exact primitive-line scaling')
        require(norm2(gram, u)*scalar**2 == rr['a'], 'Reconstructed minimizing norm')


def tropical_controls():
    expected_bits = {'ramp': (1305, 164), 'center': (13, 1578),
                     'thue_morse': (5, 1561), 'period2': (683, 869)}
    for name in expected_bits:
        d, m = 14, 64
        bits = word(name, m+d+10, m)
        cc = cumulative(bits)
        exponents = [[k*(k+1)//2-k*i+cc[m+i-k]-cc[m+i]
                      for k in range(d+1)] for i in range(1, d+1)]
        equations = matrix(bits, m, d, range(1, d+1))
        minors = []
        for omit in range(d+1):
            cols = [k for k in range(d+1) if k != omit]
            minors.append(int(fmpz_mat([[int(equations[i, k]) for k in cols]
                                       for i in range(d)]).det()))
        content = gcd(*minors)
        core = content//(2**vp(content, 2)*3**vp(content, 3))
        primitive = max(abs(v//content) for v in minors)
        require((core.bit_length(), primitive.bit_length()) == expected_bits[name],
                'Complete nonunit content and primitive cofactor height')
        for omit in (0, d//2, d):
            sub = [[row[k] for k in range(d+1) if k != omit] for row in exponents]
            low, multiplicity, signed = optimum(sub)
            high, upper_mult, _ = optimum(sub, -1)
            pred2 = 3*(low-sum(min(row) for row in exponents))
            pred3 = 2*(sum(max(row) for row in exponents)-high)
            require(vp(minors[omit], 2) >= pred2 and vp(minors[omit], 3) >= pred3,
                    'Tropical lower valuation bounds')
            if multiplicity == 1:
                require(vp(minors[omit], 2) == pred2, 'Unique minimum valuation')
            if upper_mult == 1:
                require(vp(minors[omit], 3) == pred3, 'Unique maximum valuation')
            if name == 'ramp':
                require(multiplicity == upper_mult == 1, 'Constant word has strict extrema')
            if name == 'center' and omit == d:
                require((multiplicity, signed, pred2, vp(minors[omit], 2)) == (610, 0, 42, 47),
                        'Cancellation at a tied tropical minimum')


def exterior_checks(quick):
    for name in ('center', 'thue_morse'):
        for n, depth in (((9, 2),) if quick else ((9, 2), (17, 5))):
            m = 8*n
            bits = word(name, m+n+10, m)
            cc = cumulative(bits)
            kernel, _ = kernel_basis(matrix(bits, m, 2*n-depth, range(1-depth, n+1)))
            vectors = rows(kernel)
            rank, size = kernel.nrows(), kernel.ncols()
            selected = set()
            for a in range(rank):
                cols = set(range(a)) | set(range(size-(rank-1-a), size))
                selected.add(tuple(sorted(cols)))
                for old in cols:
                    for new in (old-1, old+1):
                        if 0 <= new < size and new not in cols:
                            selected.add(tuple(sorted(cols-{old}|{new})))
            records = []
            for cols in sorted(selected):
                cofactors = [(-1)**j*int(fmpz_mat([[vectors[a][k] for k in cols]
                             for a in range(rank) if a != j]).det()) for j in range(rank)]
                content = gcd(*cofactors)
                if content:
                    records.append((content, cofactors))
            chosen = []
            floor = None
            for content, cofactors in sorted(records, key=lambda rec: rec[0], reverse=True):
                if fmpz_mat(chosen+[cofactors]).rank() > len(chosen):
                    chosen.append(cofactors)
                    floor = content
                if len(chosen) == rank:
                    break
            require(len(chosen) == rank and floor is not None, 'Spanning cofactor family')
            determinant = int((kernel*kernel.transpose()).det())
            e = (2*n-depth)*(2*m+5)+36*n*n+24*n+2*cc[6*n]
            precision = 120*n*n+75*n+7
            partial, total = [], F(0)
            for j in range(m+1):
                total += q**(j*(j-1)//2+cc[j])*z**j
                partial.append(total)
            t, evaluated = q**m*z, []
            for row in vectors:
                a = 3**e*sum((row[k]*t**k*partial[m-depth-k]
                              for k in range(size)), F(0))
                b = 3**e*sum((row[k]*t**k for k in range(size)), F(0))
                require(a.denominator == b.denominator == 1, 'Deep exterior full price')
                evaluated.append([int(a), int(b)])
            require(fmpz_mat(evaluated).rank() == 2, 'Higher-rank deep evaluation has rank two')
            paid = rank**rank*determinant*25*3**(2*e) < 2**(2*precision)*floor**2
            require(paid == (n == 9), 'Exact success and failure of specified exterior bound')
            print(f'    exterior {name} n={n}, depth={depth}: paid={paid}', flush=True)


def constant_windows_and_controls():
    for n in (5, 9, 13):
        m, depth = 8*n, (n-1)//2
        d, s = 2*n-depth, n+depth
        for bit in (0, 1):
            bits = word('thue_morse', m+n+60, m)
            bits[6*n:9*n] = [bit]*(3*n)
            cc = cumulative(bits)
            gaussian = [F(1)]
            for h in range(1, s+1):
                gaussian = [(gaussian[k] if k < h else F(0))+
                            (q**(h-k)*gaussian[k-1] if k else F(0)) for k in range(h+1)]
            lower = (bit-depth)*s
            upper = max(k*(n+bit-k) for k in range(s+1))
            scale = 2**(-3*lower)*3**(2*upper)
            r = [scale*(-1)**k*q**((bit-depth)*k)*gaussian[k] for k in range(s+1)]+[F(0)]
            require(all(x.denominator == 1 for x in r), 'Integral Gaussian coefficients')
            r = list(map(int, r))
            require(matrix(bits, m, d, range(1-depth, n+1))*fmpz_mat([r]).transpose()
                    == fmpz_mat(n+depth, 1), 'Deep constant-window kernel')
            norm, t = max(map(abs, r)), q**m*z
            require(norm <= 9**(n*n+3*n+1), 'Gaussian coefficient budget')
            require(2*sum((abs(r[k])*t**k for k in range(1, d+1)), F(0)) < r[0], 'Real cone')
            e = d*(2*m+5)+36*n*n+24*n+2*cc[6*n]
            precision = 120*n*n+75*n+7
            require(5*norm*3**e < 2**(precision-n*n), 'Paid margin exceeds n squared')
            b = sum((r[k]*t**k for k in range(d+1)), F(0))
            rho = (2*n+1)*q**(40*n*n+4*n-1)*z**(9*n+1)/(1-t)
            require(126*abs(b) > norm*rho, 'Original real remainder comparison')
            require(5*5**e > 2**precision, 'Quinary control retains full price')
    path = BASE / 'refinements/evidence/main.py'
    spec = importlib.util.spec_from_file_location('real_gap_controls', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.real_gap_and_controls()


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    jobs = [
        ('terminal leading terms and order-one counterexamples', lambda: terminal_checks(args.quick)),
        ('shifted rank, full prices, DET failures and quinary controls', lambda: shifted_checks(args.quick)),
        ('saturated shortest-direction criterion and zero-A exclusion', lambda: shortest_checks(args.quick)),
        ('actual shortest-line persistence counterexample', persistence_counterexample),
        ('tropical cancellation and omitted nonunit content', tropical_controls),
        ('exterior-content product floor and paid comparisons', lambda: exterior_checks(args.quick)),
        ('constant-window construction, retained real gap and native cycles', constant_windows_and_controls),
    ]
    for label, job in jobs:
        try:
            job()
        except Exception as error:
            checker.check(label, False, str(error))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
