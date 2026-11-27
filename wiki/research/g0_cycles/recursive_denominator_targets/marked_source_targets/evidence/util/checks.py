"""Exact author checks and all-cell conductor-ring first tests.

Run from the repository root. No cached success is consumed.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parents[1] / "output"
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())


def require(p, msg):
    if not p:
        raise ArithmeticError(msg)


def rots(w):
    return [w[i:] + w[:i] for i in range(len(w))]


def primitive(w):
    return not any(w == w[:j] * (len(w) // j)
                   for j in range(1, len(w)) if len(w) % j == 0)


def numerator(w, p=3):
    n, s = 0, 0
    for e in w:
        n = p * n + 2**s
        s += e
    return n


def compositions(a, k):
    for cuts in combinations(range(1, a), k - 1):
        cs = (0,) + cuts + (a,)
        yield tuple(cs[i + 1] - cs[i] for i in range(k))


def matrix(v, c):
    k = len(v)
    return [[v[(i-j) % k] * (c if i < j else 1)
             for j in range(k)] for i in range(k)]


def mul(v, w, c):
    k = len(v)
    ans = [F(0)] * k
    for i, x in enumerate(v):
        for j, y in enumerate(w):
            q, r = divmod(i+j, k)
            ans[r] += x*y*c**q
    return ans


def solve(mat, rhs):
    k = len(rhs)
    m = [[F(x) for x in row] + [F(y)] for row, y in zip(mat, rhs)]
    pivots = []
    for j in range(k):
        r = next((r for r in range(len(pivots), k) if m[r][j]), None)
        if r is None:
            continue
        h = len(pivots)
        m[h], m[r] = m[r], m[h]
        z = m[h][j]
        m[h] = [x/z for x in m[h]]
        for r in range(k):
            if r != h and m[r][j]:
                z = m[r][j]
                m[r] = [x-z*y for x, y in zip(m[r], m[h])]
        pivots.append(j)
    if any(not any(row[:k]) and row[k] for row in m):
        return None, len(pivots)
    x = [F(0)]*k
    for i, j in enumerate(pivots):
        x[j] = m[i][k]
    return x, len(pivots)


def det(mat):
    m = [list(row) for row in mat]
    n = len(m)
    prev, sign = 1, 1
    for k in range(n-1):
        j = next((j for j in range(k, n) if m[j][k]), None)
        if j is None:
            return 0
        if j != k:
            m[k], m[j] = m[j], m[k]
            sign = -sign
        for i in range(k+1, n):
            for j in range(k+1, n):
                z = m[i][j]*m[k][k]-m[i][k]*m[k][j]
                require(z % prev == 0, 'Bareiss exact division')
                m[i][j] = z//prev
        prev = m[k][k]
    return sign*m[-1][-1]


def alpha(w, normalized=False):
    k, a = len(w), sum(w)
    s, ds = 0, []
    for i, e in enumerate(w):
        ds.append(k*s-a*i)
        s += e
    mn = min(ds) if normalized else 0
    v = [F(0)]*k
    for d in ds:
        q, r = divmod(d-mn, k)
        v[r] += F(2)**q
    return v, ds


def wordpoly(w):
    s, v = 0, []
    for e in w:
        v.append(2**s)
        s += e
    return v[::-1]


def strip(n, primes=(2, 3)):
    n = abs(n)
    if n == 0:
        return 0
    for p in primes:
        while n % p == 0:
            n //= p
    return n


def sintegral(v, primes=(2, 3)):
    return all(strip(x.denominator, primes) == 1 for x in v)


def rank(w, g):
    require(all(numerator(t) % g == 0 for t in rots(w)), 'common forcing rank')
    rt = next(w[:j] for j in range(1, len(w)+1)
              if len(w) % j == 0 and w == w[:j]*(len(w)//j))
    # Native minimum uses the full presentation; repeated reduced forcing is unchanged.
    return (sum(rt)-len(rt), sum(e > 1 for e in rt),
            min(numerator(t) for t in rots(w))//g)


def ln_bounds(x, n=120):
    x = F(x)
    if x < 1:
        l, h = ln_bounds(1/x, n)
        return -h, -l
    z = (x-1)/(x+1)
    lo = 2*sum((z**(2*j+1)/F(2*j+1) for j in range(n)), F(0))
    err = 2*z**(2*n+1)/((2*n+1)*(1-z*z))
    return lo, lo+err


def regime():
    l2, h2 = ln_bounds(2)
    l3, h3 = ln_bounds(3)
    lam = F(158497, 100000)
    _, hp = ln_bounds(3+F(1, 2**68))
    require(hp < lam*l2, 'ordinary lambda bound under H(2^68)')
    _, hl = ln_bounds(lam)
    llm, _ = ln_bounds(lam-1)
    rate = lam*hl-(lam-1)*llm-l3+F(793, 10000)*h2
    require(rate < 0, 'entropy rate below -0.0793')
    rr = 72057431991
    require(rr < 2**37 and 520 < 2**10, 'polynomial prefactor bounds')
    require(10+14*37-F(793, 10000)*rr < -5700000000,
            'ratio below 2^(-5.7 billion)')
    require(F(28, rr) < F(793, 10000), 'monotonic tail')
    require(l2*520 > 360, 'L328 implies 1/(520 K^14)')
    # Refute the decimal rate used in the uncorrected rate formula even at the limiting critical slope.
    lamlo, lamhi = l3/h2, h3/l2
    ll, _ = ln_bounds(lamlo)
    _, hsmall = ln_bounds(lamhi-1)
    flaw_lower = lamlo*ll-(lamhi-1)*hsmall-h3+F(794, 10000)*l2
    require(flaw_lower > 0, '-0.0794 is too strong')
    return {'correct_rate': '-793/10000', 'conditional_floor': rr,
            'requires': ['H(2^68)', 'L46', 'L328 with its source qualification']}


def ratio_scan(kmax=18):
    ct = 0
    best = None
    for k in range(3, kmax+1):
        for e in range(1, k):
            a = k+e
            d = 2**a-3**k
            if d <= 0:
                continue
            for places in combinations(range(k), e):
                w = [1]*k
                for i in places:
                    w[i] = 2
                w = tuple(w)
                if w != min(rots(w)) or not primitive(w):
                    continue
                ct += 1
                g = gcd(numerator(w), d)
                r = F(comb(a-1, k-1), g)
                require(r >= 6, f'ratio counterexample {w}')
                if best is None or r < best[0]:
                    best = (r, w, g)
    return {'count': ct, 'min_ratio': str(best[0]), 'word': best[1], 'G': best[2]}


def unit_audit():
    norms, windows, identities = 0, 0, 0
    for k in range(2, 13):
        for a in range(1, 3*k+1):
            v = [0]*k
            v[0] = 1
            q, r = divmod(a, k)
            v[r] += 2**q
            g = gcd(a, k)
            m, ell = k//g, a//g
            n = det(matrix(v, 2))
            predicted = (1-(-1)**m*2**ell)**g
            require(n == predicted, f'norm {k,a}')
            smooth = ell in ({1, 3} if m % 2 else {1, 2})
            require((strip(n) == 1) == smooth, f'unit classification {k,a}')
            norms += 1
    for k in range(2, 8):
        for a in range(k+1, 2*k):
            if gcd(k, a) != 1:
                continue
            for w in compositions(a, k):
                v, ds = alpha(w)
                pi = [F(0)]*k
                q, r = divmod(a, k)
                pi[r] += 2**q
                pi[0] -= 3
                eta = [F(0)]*k
                d = 2**a-3**k
                for i, di in enumerate(ds):
                    q, r = divmod(di, k)
                    eta[r] += F(numerator(rots(w)[i]), d)*F(2)**q
                require(mul(pi, eta, 2) == v, 'raw beta identity')
                identities += 1
                for aa in range(1, k):
                    u = [F(0)]*k
                    u[0], u[aa] = F(1,3), F(1,3)
                    prod = mul(u, v, 2)
                    wordshaped = all(x > 0 and strip(x.numerator, (2,)) == 1
                                     and strip(x.denominator, (2,)) == 1 for x in prod)
                    cc = (-aa*pow(a, -1, k)) % k
                    nn = (a*cc+aa)//k
                    criterion = all(abs(sum((w+w)[i:i+cc])-nn) == 1
                                    for i in range(k))
                    require(criterion == wordshaped, f'window rule {w,aa}')
                    windows += 1
    pairs = [('115', '133', 5), ('1212221222', '1212121232', 3),
             ('1212122222', '1212121232', 3)]
    out = []
    for ww, tt, p in pairs:
        w, t = tuple(map(int, ww)), tuple(map(int, tt))
        vw, ds = alpha(w, True)
        vt, dt = alpha(t, True)
        u, r = solve(matrix(vw, 2), vt)
        inv, rr = solve(matrix(vt, 2), vw)
        require(r == len(w) == rr and sintegral(u, (2,p)) and sintegral(inv, (2,p)),
                'both directions of normalized unit')
        d = 2**sum(w)-p**len(w)
        g = gcd(numerator(w,p), d)
        require(g == gcd(numerator(t,p), d), 'whole gcd')
        out.append({'source': w, 'target': t, 'multiplier': p,
                    'normalized_u': list(map(str,u)), 'raw_theta_shift': min(dt)-min(ds),
                    'G':g, 'D':d, 'source_blocks':sum(x>1 for x in w),
                    'target_blocks':sum(x>1 for x in t)})
    # The old field is unsound without coprimality, already at the excluded boundary.
    vw, _ = alpha((2,2), True)
    vt, _ = alpha((1,3), True)
    u, _ = solve(matrix(vw,2), vt)
    require(u == [F(3,2), 0], 'word22 false field companion')
    require(gcd(numerator((2,2)),7) == 7 and gcd(numerator((1,3)),7) == 1,
            'word22 loses the full conductor')
    return {'norm_checks':norms, 'beta_checks':identities, 'window_checks':windows, 'pairs':out}


def allcell():
    inputs = json.loads((ROOT/'wiki/research/g0_cycles/integral_return_folding/evidence/assets/binary_targets.json').read_text())
    counts = {'classes':0, 'unique_rational_quotient':0, 'singular':0, 'no_quotient':0,
              'S_integral':0, 'D_integral':0, 'D_unit':0, 'same_G':0, 'repeated_sources':0}
    rows = []
    for cell in inputs:
        k, a = cell['K'], cell['A']
        d = 2**a-3**k
        for item in cell['classes']:
            w, t, g = tuple(item['source']), tuple(item['target']), item['g']
            counts['classes'] += 1
            counts['repeated_sources'] += not primitive(w)
            gt = gcd(numerator(t),d)
            require(g == gcd(numerator(w),d) and gt % g == 0, 'class G')
            if primitive(w):
                require(rank(t,g)[:2] < rank(w,g)[:2], 'original primitive rank')
            bw, bt = wordpoly(w), wordpoly(t)
            # P_w = (z-3) sum_i x_i 2^S_i z^(K-1-i), with z^K=2^A.
            eta = [F(x*numerator(r),d) for x,r in zip(bw,rots(w)[::-1])]
            pi = [F(-3), F(1)] + [F(0)]*(k-2)
            require(mul(pi,eta,2**a) == bw, 'all-cell closing identity')
            u, r = solve(matrix(bw,2**a),bt)
            row = {'K':k,'A':a,'G':g,'Gt':gt,'source':w,'target':t,'matrix_rank':r,
                   'source_rank':rank(w,g),'target_rank':rank(t,g),
                   'strict_primitive_rank':rank(t,g)[:2] < rank(w,g)[:2]}
            counts['same_G'] += g == gt
            if u is None:
                counts['no_quotient'] += 1
                row['status'] = 'no rational multiplier'
            elif r < k:
                counts['singular'] += 1
                row['status'] = 'singular: particular quotient only'
                require(mul(u,bw,2**a) == bt,'singular quotient check')
            else:
                counts['unique_rational_quotient'] += 1
                require(mul(u,bw,2**a) == bt,'quotient check')
                s = sintegral(u)
                ok = all(gcd(x.denominator,d)==1 for x in u)
                counts['S_integral'] += s
                counts['D_integral'] += ok
                row.update(S_integral=s,D_integral=ok)
                if ok:
                    residue = sum((x.numerator*pow(x.denominator,-1,d)*pow(3,j,d)
                                   for j,x in enumerate(u)),0) % d
                    require((numerator(t)-residue*numerator(w)) % d == 0,'full D transport')
                    row['selected_gcd'] = gcd(residue,d)
                    require(gt == g*gcd(residue,d//g),'exact rational gcd charge')
                    inv, ri = solve(matrix(u,2**a),[1]+[0]*(k-1))
                    unit = inv is not None and ri == k and all(gcd(x.denominator,d)==1 for x in inv)
                    counts['D_unit'] += unit
                    row['D_unit'] = unit
                row['denominator_bad_primes_gcd'] = sorted({gcd(x.denominator,d) for x in u if gcd(x.denominator,d)>1})
                row['status']='unique'
            rows.append(row)
    return {'counts':counts,'rows':rows}


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'audit':
        ans = {'regime':regime(), 'units':unit_audit(), 'ratio_scan':ratio_scan()}
    elif mode == 'allcell':
        ans = allcell()
    else:
        raise SystemExit(mode)
    (HERE/f'{mode}.json').write_text(json.dumps(ans, indent=2)+'\n')
    print(json.dumps({k:v for k,v in ans.items() if k != 'rows'}, indent=2))
