"""Exact unit-basis tests: full phase algebra and affine cyclic cofactors.

Author checks only.  Uses every component of X^K-2^A, and
retains the degree-n forcing cost even when closure linearizes a minor.
"""

from paths import OUTPUT, REPOSITORY, require
import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_poly

from sources import SOURCES, cycle, rotate_to_min
from phase_minors import core, matrix_data

ctx.threads = 1
OUT = OUTPUT



def norm(z, mu=3):
    z = F(z)
    return F(core(z.numerator, mu), core(z.denominator, mu))


def twopow(k):
    return F(2**k) if k >= 0 else F(1, 2**(-k))


def phase_matrix(word, mu=3, c=1, root=True):
    w = rotate_to_min(list(word), mu, c) if root else list(word)
    K, A = len(w), sum(w)
    D, S, xs = cycle(w, mu, c)
    B = [0]
    for e in w:
        B.append(B[-1] + e)
    ell = [(A*t+K-1)//K for t in range(K)]
    p = [B[t]-ell[t] for t in range(K)]
    H = max(0, -min(p))
    q = xs[0].denominator
    require(all(x.denominator == q for x in xs), 'common label denominator')
    cc = [int(q*x)*2**(H+p[t]) for t, x in enumerate(xs)]

    def entry(u, v):
        t = (u-v) % K
        e = ell[t]+ell[v]-ell[u]-A*(u < v)
        require(e in (0, 1), 'balanced-basis structure coefficient')
        return cc[t]*2**e

    # Q(X)=sum 2^B_t x_t X^(K-1-t) in the FULL algebra.
    qq = [int(q*xs[t])*2**B[t] for t in reversed(range(K))]
    pp = [2**B[t] for t in reversed(range(K))]
    mod = fmpz_poly([-2**A]+[0]*(K-1)+[1])
    require((fmpz_poly([-mu, 1])*fmpz_poly(qq)) % mod == c*q*fmpz_poly(pp),
            'full algebra affine identity')
    if gcd(A, K) == 1 and root:
        old = matrix_data(w, mu, c)
        for u, v in [(0, 0), (0, K-1), (K-1, 0), (K//2, K//3)]:
            require(entry(u, v) == old[-1]((-A*u) % K, (-A*v) % K),
                    'coprime field and full phase matrix agree')
    return {'word': w, 'K': K, 'A': A, 'D': D, 'S': S, 'xs': xs,
            'B': B, 'ell': ell, 'p': p, 'H': H, 'q': q, 'cc': cc,
            'entry': entry, 'polynomial': pp, 'modulus': mod}


def sigma(t, dat, mu=3):
    K, A, B = dat['K'], dat['A'], dat['B']
    def jump(j):
        s, r = divmod(j, K)
        b = B[r]+s*A
        return twopow(b)*F(mu)**(-j-1)
    return (sum((jump(j) for j in range(t)), F(0)) if t >= 0
            else -sum((jump(j) for j in range(t, 0)), F(0)))


def affine_minor(dat, rows, cols, mu=3, c=1):
    n = len(rows)
    require(n == len(cols), 'square minor')
    ss = [[sigma(u-v, dat, mu) for v in cols] for u in rows]
    T = lcm(*(z.denominator for row in ss for z in row))
    require(core(T, mu) == 1, 'only native S-prime denominators')
    aa = [[int(T*z) for z in row] for row in ss]
    rr = [[aa[i][j]-aa[i][0]-aa[0][j]+aa[0][0]
           for j in range(1, n)] for i in range(1, n)]
    ac = T*int(fmpz_mat(rr).det()) if n > 1 else T
    bc = int(fmpz_mat(aa).det())
    m = dat['xs'][0]
    linear = F(c)**(n-1)*(ac*m+bc*c)/T**n
    K, A = dat['K'], dat['A']
    def ell(t):
        return (A*t+K-1)//K
    scale = twopow(sum(ell(v) for v in cols)-sum(ell(u) for u in rows))
    scale *= F(mu)**(sum(rows)-sum(cols))
    raw = int(fmpz_mat([[dat['entry'](u % K, v % K) for v in cols]
                       for u in rows]).det())
    literal = F(raw, (dat['q']*2**dat['H'])**n)
    require(literal == scale*linear, 'closed-source affine minor identity')
    common = gcd(ac, bc)
    scontent = abs(common)//core(common, mu) if common else 1
    ac //= scontent
    bc //= scontent
    # Common sign is harmless; the remaining common non-S content is kept.
    if ac < 0 or (ac == 0 and bc < 0):
        ac, bc = -ac, -bc
    require(norm(literal, mu) == norm(F(c)**(n-1)*(ac*m+bc*c), mu),
            'all S-prime scaling charged')
    require((dat['q']*literal).denominator ==
            2**(((dat['q']*literal).denominator).bit_length()-1),
            'minor has at most one non-dyadic source denominator')
    return {'rows': rows, 'columns': cols, 'degree': n,
            'root_coefficient': str(ac), 'forcing_coefficient': str(bc),
            'root_coefficient_bits': abs(ac).bit_length(),
            'forcing_coefficient_bits': abs(bc).bit_length(),
            'common_non_S_content': str(core(gcd(ac, bc), mu)),
            'sigma_denominator': str(T), 'dyadic_clearing_H': dat['H'],
            'literal': str(literal), 'norm': str(norm(literal, mu)),
            'norm_approx': float(norm(literal, mu))}


def all_minors(dat, mu=3, c=1):
    K, q, H, en = dat['K'], dat['q'], dat['H'], dat['entry']
    zero = nonzero = small = 0
    best = None
    by_degree = []
    for n in range(1, K+1):
        nn = zz = ss = 0
        for rr in combinations(range(K), n):
            for cc in combinations(range(K), n):
                raw = int(fmpz_mat([[en(r, s) for s in cc] for r in rr]).det())
                if not raw:
                    zz += 1
                    continue
                nn += 1
                value = F(raw, (q*2**H)**n)
                v = norm(value, mu)
                require((q*value).denominator & ((q*value).denominator-1) == 0,
                        'one-denominator exterior power')
                ss += v < 1
                if q == 1:
                    require(v >= 1, 'ordinary norm floor')
                if best is None or v < best[0]:
                    best = (v, list(rr), list(cc), value)
        zero += zz
        nonzero += nn
        small += ss
        by_degree.append({'degree': n, 'nonzero': nn, 'zero': zz, 'subunit': ss})
    return {'word': dat['word'], 'minimum': str(min(dat['xs'])),
            'root': str(dat['xs'][0]), 'K': K, 'A': dat['A'],
            'D': str(dat['D']), 'q': str(q), 'H': H,
            'nonzero': nonzero, 'zero': zero, 'subunit': small,
            'by_degree': by_degree,
            'best': None if best is None else
            {'norm': str(best[0]), 'rows': best[1], 'columns': best[2],
             'value': str(best[3])}}


def main():
    out = {'controls': {}, 'selected_affine': {}, 'noncoprime': {}}
    extra = [('primitive zero component', [1, 2, 3, 2], 3, 1),
             ('constant-prefix 5', [1, 1, 1, 1, 4], 3, 1),
             ('constant-prefix 7', [1, 1, 1, 1, 1, 1, 6], 3, 1)]
    cases = [z for z in SOURCES if len(z[1]) <= 7]+extra
    for name, word, mu, c in cases:
        dat = phase_matrix(word, mu, c)
        o = all_minors(dat, mu, c)
        o['affine_best'] = affine_minor(dat, o['best']['rows'], o['best']['columns'], mu, c)
        out['controls'][name] = o
        if gcd(dat['A'], dat['K']) > 1:
            nrm = int(dat['modulus'].resultant(fmpz_poly(dat['polynomial'])))
            o['full_numerator_resultant'] = str(nrm)
            o['matrix_rank'] = fmpz_mat([[dat['entry'](u, v)
                                        for v in range(dat['K'])]
                                       for u in range(dat['K'])]).rank()
            out['noncoprime'][name] = o
        print(name, 'minor counts', o['nonzero'], o['zero'], o['subunit'],
              'best', o['best']['norm'], flush=True)
    selected = json.loads((OUT/'adaptive_minors.json').read_text())
    bordered = json.loads((OUT/'bordered_minors.json').read_text())
    large = [z for z in SOURCES if z[0].endswith('306')]
    witness = json.loads((OUT/'height_residues.json').read_text())['modular_cancellation']
    large.append(('929-cancelling 306', witness['word'], 3, 1))
    for name, word, mu, c in large:
        dat = phase_matrix(word, mu, c)
        K, A = dat['K'], dat['A']
        inverse = pow(-A, -1, K)
        dest = {}
        for key, source in [('cubic', selected), ('border', bordered)]:
            mask = source[name]['best']
            rows = [(u*inverse) % K for u in mask['rows']]
            cols = [(v*inverse) % K for v in mask['columns']]
            # A full common column shift leaves E_v unchanged. Use the
            # lift keeping the source window close to the minimum.
            if min(cols) > max(rows):
                cols = [v-K for v in cols]
            val = affine_minor(dat, rows, cols, mu, c)
            require(F(val['norm']) == F(mask['norm']), 'retained selected value')
            dest[key] = val
            print(name, key, 'A,B', val['root_coefficient'], val['forcing_coefficient'],
                  'norm', val['norm_approx'], flush=True)
        out['selected_affine'][name] = dest
    (OUT/'full_algebra.json').write_text(json.dumps(out, indent=2))
    print('PASS: full phase algebra, all small-control minors, and affine identities', flush=True)


if __name__ == '__main__':
    main()
