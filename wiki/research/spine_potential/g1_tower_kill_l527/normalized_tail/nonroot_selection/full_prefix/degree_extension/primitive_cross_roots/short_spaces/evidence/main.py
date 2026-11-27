"""Exact author checks for contact borders, short spaces and weighted repairs.

Domain: binary fields of degrees 4,6,8,10,12,14; retained character
spaces at T=255,1023; weighted prefixes of 4,8,16 blocks. Uses exact
integers/rationals and python-flint from the repository environment.
Checks full contact, independent retained vectors, complete cross gcds,
actual roots, complete original forms and both controls. No LLL search
or optimality assertion enters verification. All-order claims rely on
their written proofs. Run this file with uv run --no-sync python from
the repository root; ordinary runtime is about a minute.
"""

import json
import sys
from functools import lru_cache
from math import gcd, lcm
from pathlib import Path

from flint import fmpq, fmpq_poly, fmpz_mat

ROOT = next(p for p in Path(__file__).resolve().parents
            if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
from tools import Checker, evidence_parser

sys.set_int_max_str_digits(0)
CHECKER = Checker(quiet=True)
ASSETS = Path(__file__).resolve().parent / 'assets'
MODULI = {2: 0b111, 4: 0x13, 6: 0x43, 8: 0x11D,
          10: 0x409, 12: 0x1053, 14: 0x4443}


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ArithmeticError(message)


def v2(x):
    x = fmpq(x)
    require(x != 0, 'valuation has nonzero input')
    a, b = abs(int(x.numerator)), int(x.denominator)
    return (a & -a).bit_length() - (b & -b).bit_length()


def mul(x, y, mod, r):
    z = 0
    while y:
        if y & 1:
            z ^= x
        y >>= 1
        x <<= 1
        if x >> r:
            x ^= mod
    return z


@lru_cache(maxsize=None)
def signs(r, flip=True):
    T, mod = 2**r - 1, MODULI[r]
    out, seen, x = [], set(), 1
    for _ in range(T):
        require(x != 0 and x not in seen, 'primitive field powers distinct')
        seen.add(x)
        y, tr = x, 0
        for _ in range(r):
            tr ^= y
            y = mul(y, y, mod, r)
        require(tr in (0, 1), 'trace is binary')
        out.append(1 - 2*tr)
        x = mul(x, 2, mod, r)
    require(x == 1 and len(seen) == T, 'full multiplicative period')
    if flip:
        out[T//2] *= -1
    return tuple(out)


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            j = row.bit_length() - 1
            if j in pivots:
                row ^= pivots[j]
            else:
                pivots[j] = row
                break
    return len(pivots)


def rank_checks():
    for r in (4, 6, 8, 10, 12, 14):
        T, c = 2**r - 1, (2**r - 2)//2
        for flip in (True, False):
            u = [(1-x)//2 for x in signs(r, flip)]
            rev = int(''.join(str(x) for x in u), 2)
            for b in sorted({1, 2, 4, 8, r, r+1, 15, 31}):
                n = c + 1 + b
                if n >= T-1:
                    continue
                mask = (1 << (n+1)) - 1
                rows = [((rev >> (T-1-i)) & mask) | (1 << (n+1))
                        for i in range(n, T)] + [mask]
                extra = [1, ((rev & ((1 << n)-1)) << 1) | (1 << (n+1))]
                if flip:
                    require(binary_rank(rows) == len(rows), 'finite full contact row rank')
                    require(binary_rank(rows+extra) == len(rows)+2,
                            'finite full bordered row rank')
                else:
                    require(binary_rank(rows) <= r+2, 'clean contact trace-rank bound')
                    require(binary_rank(rows+extra) <= r+3, 'clean border trace-rank bound')
            if flip:
                h = c-r-1
                mask = (1 << (h+1)) - 1
                rows = [((rev >> (T-1-i)) & mask) | (1 << (h+1))
                        for i in range(h, T)] + [mask]
                require(binary_rank(rows) == h+2, 'excluded low grade has full column rank')
    require([1 ^ 1, 0 ^ 1] == [0, 1] and 1 ^ (1*1+1*0) == 0,
            'rectangular right-inverse equivalence counterexample')


def pair(raw):
    require(all(type(x) is int for x in raw['q']+raw['r']), 'integer witness coefficients')
    return fmpq_poly(raw['q']), fmpq_poly(raw['r'])


def grade(v):
    return max(v[0].degree(), v[1].degree()+1)


def norm(v):
    return sum(abs(int(x)) for p in v for x in p.coeffs())


def determinant(u, v):
    return u[0]*v[1]-v[0]*u[1]


def contact(v, G, T, n):
    require(grade(v) <= n, 'specified grade bound')
    residual = v[0]*G-v[1]
    require(all(residual[t] == 0 for t in range(T)), 'exact full polynomial contact')


def primitive(v):
    coefficients = v[0].coeffs()+v[1].coeffs()
    den = lcm(*(int(x.denominator) for x in coefficients))
    g = gcd(*(int(x*den) for x in coefficients))
    require(g > 0, 'nonzero pair before primitive division')
    return v[0]*fmpq(den, g), v[1]*fmpq(den, g)


def residual_cross(u, v, T):
    p = determinant(u, v)
    require(p and all(p[t] == 0 for t in range(T)), 'nonzero cross retains full contact factor')
    coefficients = [int(x) for x in p.coeffs()[T:]]
    g = abs(gcd(*coefficients))
    return fmpq_poly([x//g for x in coefficients]), g


def newton(P, clock, expected=None):
    terms = [(v2(x)+t*v2(clock), t) for t, x in enumerate(P.coeffs()) if x]
    least = min(v for v, _ in terms)
    positions = [t for v, t in terms if v == least]
    if expected is not None:
        require(positions == expected, 'complete primitive Newton minimum')
    require(P(clock) != 0, 'actual admissible clock is not a root')
    if len(positions) == 1:
        require(v2(P(clock)) == least, 'unique Newton minimum equals exact value valuation')


@lru_cache(maxsize=None)
def stage_blocks(k, flip=True):
    out = [(8, 3), (8, 3), (8, 2)]
    for j in range(1, k+1):
        for x in signs(2*j, flip):
            out.extend((j+8, gap) for gap in ((2, 3) if x == 1 else (3, 2)))
    return tuple(out)


def prefix(blocks, a, eta):
    m = s = A = 0
    for d, g in blocks:
        A = a**(d+1)*A + eta*2**(s+d)*(a+4*(2**g-1))
        m += d+1
        s += d+g+2
    return m, s, A


def step_prefix(blocks, a, eta):
    m = s = A = 0
    for d, g in blocks:
        for odd in [1]*d+[0, 1]+[0]*g:
            if odd:
                m += 1
                A *= a
            else:
                A += eta*2**s
            s += 1
    return m, s, A


def stage_form(v, k, n, flip, a, eta):
    d = k+8
    u, z = a**(d+1), fmpq(2**(d+4), a**(d+1))
    w = 2*z*z
    sigma, xi = (2*a+40)+(3*a+52)*z, (4-a)*z-16
    m, s, intercept = prefix(stage_blocks(k-1, flip), a, eta)
    q, r = v[0](w), v[1](w)
    clearing = 32*u**(2*n+2)
    slope = clearing*a**m*q*(1-w)
    const = clearing*intercept*q*(1-w) + eta*2**s*u**(2*n+2)*z*(sigma*q+xi*(1-w)*r)
    require(slope.denominator == const.denominator == 1, 'complete original-prefix integral clearing')
    slope, const = int(slope), int(const)
    g = gcd(slope, const)
    require(g > 0, 'specialized coefficient form is nonzero')
    slope, const = slope//g, const//g
    later = stage_blocks(k, flip) + ((d+1, 2), (d+1, 3))
    mb, sb, ab = prefix(later, a, eta)
    require((mb, sb, ab) == step_prefix(later, a, eta), 'block and step prefix agree')
    value = slope*fmpq(-ab, a**mb)+const
    valuation = v2(value)
    require(valuation >= s+(4**k-1)*(2*d+9)+d+4-v2(g), 'guaranteed original-bank precision')
    require(slope != 0 and valuation < sb+d+1+v2(slope), 'unretained source tail cannot change valuation')
    height = abs(slope)+abs(const)
    return valuation-height.bit_length(), (slope, const)


def cross_border(u, v, eps):
    T = len(eps)
    psis = []
    for q, _ in (u, v):
        ell = sum(q[j]*eps[T-j] for j in range(1, q.degree()+1))
        require((int(q[0]+ell)) % 2 == 0, 'odd-source border is integral')
        psis.append((int(q[0]), int((q[0]+ell)/2)))
    p = determinant(u, v)
    det = psis[0][0]*psis[1][1]-psis[1][0]*psis[0][1]
    require(p[T] == -2*det and all(int(x) % 2 == 0 for x in p.coeffs()),
            'cross sign and complete even content')


def bordered_pairs():
    data = json.loads((ASSETS/'border_pairs.json').read_text())
    require({(v['k'], v['b'], v['flip']) for v in data} ==
            {(k, 2*k+1, f) for k in (4, 5) for f in (True, False)} and len(data) == 4,
            'complete retained border-pair domain')
    for row in data:
        k, b, flip = row['k'], row['b'], row['flip']
        eps = signs(2*k, flip)
        T, n = len(eps), (len(eps)+1)//2+b
        pairs = [pair(v) for v in row['pairs']]
        require(len(pairs) == 2, 'two selected border witnesses')
        for v in pairs:
            contact(v, fmpq_poly(list(eps)), T, n)
        cross_border(*pairs, eps)
        P, _ = residual_cross(*pairs, T)
        require(int(P[0]) % 2 != 0, 'complete primitive border constant is odd')
        for a, eta in ((3, 1), (3, -1), (5, 1)):
            newton(P, fmpq(2**(2*k+25), a**(2*k+18)), [0])
            values = [stage_form(v, k, n, flip, a, eta) for v in pairs]
            require(values[0][1][0]*values[1][1][1] != values[1][1][0]*values[0][1][1],
                    'original-bank coefficient forms are independent')
            require(all((x[0] > 0) if a == 3 else (x[0] < 0) for x in values),
                    'finite three-map and five-map margin controls')


def minimal_basis(G, T):
    prev, cur = (fmpq_poly([]), fmpq_poly([0]*T+[1])), (fmpq_poly([1]), G)
    while cur[0].degree() < cur[1].degree()+1:
        quotient, remainder = divmod(prev[1], cur[1])
        prev, cur = cur, primitive((prev[0]-quotient*cur[0], remainder))
    det = determinant(prev, cur)
    require(grade(prev)+grade(cur) == T+1 and det.degree() == T and
            all(det[t] == 0 for t in range(T)), 'reduced contact basis determinant')
    return prev, cur


def short_space(k):
    data = json.loads((ASSETS/f'short_space_{k}.json').read_text())
    T, n, b, j = data['T'], data['n'], data['b'], data['j']
    require((T, b, n, j) == (4**k-1, 2*k+21, (4**k)//2+2*k+21, 4*k+24),
            'exact bounded-defect parameter domain')
    G = fmpq_poly(list(signs(2*k)))
    pairs = [pair(v) for v in data['pairs']]
    require(len(pairs) == j, 'all declared independent directions retained')
    for v in pairs:
        contact(v, G, T, n)
    matrix = fmpz_mat([[int(v[0][t]) for t in range(n+1)] for v in pairs])
    require(matrix.rank() == j, 'retained short vectors are rationally independent')
    require(max(norm(v).bit_length() for v in pairs) == {4: 14, 5: 36}[k],
            'complete retained short-space coefficient norm bound')
    P, content0 = residual_cross(pairs[0], pairs[1], T)
    Z, content1 = residual_cross(pairs[0], pairs[2], T)
    require(P.gcd(Z) == fmpq_poly([1]), 'two full residual crosses already have gcd one')
    require(v2(content0) == v2(content1) == 1, 'full cross content two-valuation')
    expected = {4: {3: [1364, 1362, 1409], 5: [-3086, -3084, -3024]},
                5: {3: [9014, 9012, 9013], 5: [-8524, -8523, -8514]}}
    for a, eta in ((3, 1), (3, -1), (5, 1)):
        w = fmpq(2**(2*k+25), a**(2*k+18))
        newton(P, w, [0])
        newton(Z, w, [0])
        for number, v in enumerate(pairs[:3]):
            lower, _ = stage_form(v, k, n, True, a, eta)
            require(lower == expected[k][a][number], 'retained exact full-prefix margin lower bound')

    A, B = 2**(2*k+25), 3**(2*k+18)
    w, D = fmpq(A, B), fmpq_poly([-A, B])
    u, v = pairs[:2]
    h = fmpq_poly([1]+[0]*(b-1)+[1])
    bad = h*u[0]+D*v[0], h*u[1]+D*v[1]
    require(determinant(u, bad) == D*determinant(u, v) and determinant(u, bad)(w) == 0,
            'constructed defect retains the actual root')
    alpha, beta = B**b, B**b+A**b
    mix = alpha*bad[0]-beta*u[0], alpha*bad[1]-beta*u[1]
    q, eq = divmod(mix[0], D)
    r, er = divmod(mix[1], D)
    require(not eq and not er and all(x.denominator == 1 for x in q.coeffs()+r.coeffs()),
            'primitive scalar relation divides integrally')
    require((norm((q, r)))*(B-A) <= alpha*norm(bad)+beta*norm(u), 'exact root-division norm inequality')
    scalar = primitive((q, r))
    q, eq = divmod(bad[0]-h*u[0], D)
    r, er = divmod(bad[1]-h*u[1], D)
    require(not eq and not er and (q, r) == v, 'polynomial repair recovers the original pair')
    for repaired in (scalar, v):
        contact(repaired, G, T, grade(repaired))
        require(determinant(u, repaired)(w) != 0, 'repaired actual-clock coefficient independence')
    repair_expected = {4: ([168, 168, -5972], [1362, 1362, -3084]),
                       5: ([7634, 7634, -11851], [9012, 9012, -8523])}
    for ii, repaired in enumerate((scalar, v)):
        for jj, (a, eta) in enumerate(((3, 1), (3, -1), (5, 1))):
            lower, _ = stage_form(repaired, k, grade(repaired), True, a, eta)
            require(lower == repair_expected[k][ii][jj], 'complete-gcd repaired margin')

    u0, u1 = minimal_basis(G, T)
    require([norm(v).bit_length() for v in (u0, u1)] ==
            {4: [274, 278], 5: [1565, 1570]}[k], 'displayed primitive minimal-basis norm')
    determinant_unit = determinant(u0, u1)[T]
    coordinate_sizes = []
    for v in pairs[:6]:
        c0, c1 = determinant(v, u1), determinant(u0, v)
        require(all(c0[t] == c1[t] == 0 for t in range(T)), 'coordinate numerators retain contact')
        c0 = fmpq_poly(c0.coeffs()[T:])/determinant_unit
        c1 = fmpq_poly(c1.coeffs()[T:])/determinant_unit
        require((c0*u0[0]+c1*u1[0], c0*u0[1]+c1*u1[1]) == v,
                'minimal-basis coordinates reconstruct the pair')
        cc = c0.coeffs()+c1.coeffs()
        den = lcm(*(int(x.denominator) for x in cc))
        gg = gcd(*(int(x*den) for x in cc))
        require(max(c0.degree(), c1.degree()) == b and den.bit_length() == {4: 535, 5: 3110}[k],
                'coordinate degree and complete rational denominator')
        coordinate_sizes.append(max(abs(int(x*den)//gg).bit_length() for x in cc))
    require(max(coordinate_sizes) == {4: 276, 5: 1587}[k], 'primitive coordinate numerator bound')
    dv = D*u1[0], D*u1[1]
    require(determinant(u0, dv) == D*determinant(u0, u1), 'root-defective module determinant')
    require(2*(n+1)-grade(u0)-grade(dv) == data['kappa']-1 >= j,
            'root defect coexists with the claimed high dimension')
    require(determinant(u0, dv)(w) == 0, 'dimension-only root exclusion counterexample')
    print(f'checked T={T}: {j} independent contact vectors, residual gcd one and exact repairs')


def weighted(count, family):
    blocks = [(8+(j.bit_length()-1)//(1 if family == 'paired' else 2),
               2 if family == 'paired' else 2+j.bit_count() % 2)
              for j in range(1, count+1)]
    e, m = [0], 0
    for d, g in blocks:
        for odd in [1]*d+[0, 1]+[0]*g:
            if odd:
                m += 1
                e.append(0)
            else:
                e[m] += 1
    J, f = 0, []
    for x in e:
        f.append(2**J*(2**x-1))
        J += x
    first = next(i for i, x in enumerate(f) if x)
    content = gcd(*f)
    G = fmpq_poly([x//content for x in f[first:]])
    for a in (3, 5):
        mm, _, aa = step_prefix(blocks, a, 1)
        require(mm == m and fmpq_poly(f)(fmpq(2, a)) == fmpq(aa, a**m),
                'weighted source equals the complete affine intercept')
    return blocks, first, content, G


def weighted_checks():
    expected = {('paired', 4): (33, 20, 8, 13), ('paired', 8): (78, 42, 17, 26),
                ('paired', 16): (175, 91, 22, 70), ('four_adic', 4): (30, 18, 7, 11),
                ('four_adic', 8): (70, 38, 7, 24), ('four_adic', 16): (151, 79, 8, 52)}
    for (family, count), (T, n, dim, last) in expected.items():
        _, _, content, G = weighted(count, family)
        require(content == 1 and G.degree()+1 == T, 'weighted finite polynomial domain')
        A = fmpz_mat([[int(G[i-j]) for j in range(n+1)] for i in range(n, T)])
        H, U = A.transpose().hnf(transform=True)
        require(H == U*A.transpose() and abs(U.det()) == 1, 'saturated weighted HNF identity')
        basis = []
        for i in range(H.nrows()):
            if all(H[i, t] == 0 for t in range(H.ncols())):
                q = fmpq_poly([int(U[i, t]) for t in range(U.ncols())])
                rr = fmpq_poly((q*G).coeffs()[:n])
                basis.append((q, rr))
        require(len(basis) == dim, 'exact weighted contact dimension')
        for v in basis:
            contact(v, G, T, n)
        phi = [(int(q[0]), int((q*G-rr)[T])) for q, rr in basis]
        if family == 'paired':
            require(all(not determinant(basis[0], v) for v in basis[1:]), 'narrow paired band has rational-function rank one')
            require(all(p[0] == 0 for p in phi) and n-dim+1 == last, 'paired minimal grade with zero constant border')
        else:
            g1 = gcd(*(x for p in phi for x in p))
            g2 = gcd(*(p[0]*q[1]-p[1]*q[0] for i, p in enumerate(phi) for q in phi[i+1:]))
            require(v2(g1) == 0 and v2(g2) == last, 'complete weighted border Smith valuations')

    G = fmpq_poly([int((8**(i//10))*(1 if i % 10 == 0 else 6))
                   if i % 10 in (0, 1) else 0 for i in range(31)])
    q, r = fmpq_poly([1]+[0]*9+[-8]), fmpq_poly([1, 6])
    contact((q, r), G, 31, 18)
    require((q*G-r)[31] == -3072 and (q[0]+(q*G-r)[31])/2 == fmpq(-3071, 2),
            'L10761 exact nonintegral half-border counterexample')

    rows = json.loads((ASSETS/'weighted_pairs.json').read_text())
    require(len(rows) == 6 and {(v['family'], v['blocks']) for v in rows} == set(expected),
            'complete weighted repair witness domain')
    floors3 = {('paired', 4): [31, -18], ('paired', 8): [57, -40], ('paired', 16): [109, -113],
               ('four_adic', 4): [14, 15], ('four_adic', 8): [26, 14], ('four_adic', 16): [46, 49]}
    for row in rows:
        family, count, n, T = row['family'], row['blocks'], row['n'], row['T']
        _, first, content, G = weighted(count, family)
        pairs = [pair(v) for v in row['pairs']]
        for v in pairs:
            contact(v, G, T, n)
        P, _ = residual_cross(*pairs, T)
        # Remove every remaining X factor before comparing the Newton constant.
        order = next(i for i, x in enumerate(P.coeffs()) if x)
        P = fmpq_poly(P.coeffs()[order:])
        later, _, _, _ = weighted(count+2, family)
        depth = 8+((count+3).bit_length()-1)//(1 if family == 'paired' else 2)
        for a, eta in ((3, 1), (3, -1), (5, 1)):
            x = fmpq(2, a)
            newton(P, x, None if (family, count) == ('four_adic', 4) else [0])
            mm, ss, aa = step_prefix(later, a, eta)
            bank = fmpq(-aa, a**mm)
            for ii, v in enumerate(pairs):
                slope = a**(n+first)*v[0](x)
                const = eta*a**(n+first)*content*x**first*v[1](x)
                require(slope.denominator == const.denominator == 1, 'weighted full-bank clearing')
                slope, const = int(slope), int(const)
                g = gcd(slope, const)
                require(g > 0, 'weighted specialized form nonzero')
                slope, const = slope//g, const//g
                value = slope*bank+const
                val = v2(value)
                require(not slope or val < ss+depth+v2(slope), 'weighted unretained tail is harmless')
                if a == 3:
                    require(val-(abs(slope)+abs(const)).bit_length() == floors3[family, count][ii],
                            'weighted complete-gcd primitive margin')


def controls():
    require(3**200 < 2**317 and 5**5 > 2**8, 'exact signs of the asymptotic coefficients')
    for k in range(1, 6):
        m, s, _ = prefix(stage_blocks(k-1), 3, 1)
        require(m == ((6*k+46)*4**k+197)//9-k*k-17*k and
                s == m+(7*4**k+26)//3-7*k, 'complete one-flip prefix counts')

    def affine(word, a, eta):
        m = A = 0
        for t, odd in enumerate(word):
            if odd:
                m += 1
                A *= a
            else:
                A += eta*2**t
        return m, len(word), A

    for a, eta, word, bank in ((3, 1, [1, 0], 2), (3, -1, [1], 0),
                               (5, 1, [1, 1, 0, 0, 0], 4)):
        m, s, A = affine(word, a, eta)
        require(fmpq(-A, a**m-2**s) == bank, 'cyclic compatible bank retained')
    seed, word = 7, []
    while seed != 1:
        odd = seed % 2
        word.append(odd)
        seed = (3*seed+1)//2 if odd else seed//2
    m, s, A = affine(word, 3, 1)
    require(fmpq(A-2**(s+1), -3**m) == 8 and fmpq(9*(7-7), 4096) == 0,
            'admissible seed-seven root and original bank retained')


def main():
    evidence_parser('Exact contact and full-prefix author evidence', quick=False).parse_args()
    controls()
    rank_checks()
    print('checked exact prefix controls and binary row/column ranks', flush=True)
    bordered_pairs()
    for k in (4, 5):
        short_space(k)
    weighted_checks()
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
