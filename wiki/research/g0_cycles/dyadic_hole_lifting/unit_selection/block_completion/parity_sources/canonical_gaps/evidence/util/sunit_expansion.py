"""Exact bounded S-unit expansion and zero-subsum tests of actual norm gaps.

Finite research evidence; no numerical output is a uniform separation bound.
"""
from pathlib import Path
import json
import math
import sys
import gmpy2 as g
from gmpy2 import mpz, mpq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from branch_census import src, need, BASE, OUT
from forms import canonical, val, strip


def unit(a, b):
    return mpq(mpz(2) ** a) * mpq(mpz(3) ** b) if a >= 0 and b >= 0 else (
        mpq(mpz(1) << max(a, 0), mpz(1) << max(-a, 0))
        * mpq(mpz(3) ** max(b, 0), mpz(3) ** max(-b, 0)))


def triangle(s, labs):
    h, ns = s['h'], s['n']
    H = max(h[t] for t in labs)
    labs = sorted(labs, key=lambda t: (ns[t] << (H-h[t]), t))
    aa = [H-h[t] for t in labs]
    weights = [mpz(1) << a for a in aa]
    raw = [weights[1]-weights[2], weights[2]-weights[0], weights[0]-weights[1]]
    if not any(raw):
        raw = [mpz(1), mpz(-2), mpz(1)]
        pieces = [[(1, 0)], [(-1, 1)], [(1, 0)]]
        gg = mpz(1)
        d = None
    else:
        pieces = [[(1, aa[(i+1)%3]), (-1, aa[(i+2)%3])] if raw[i] else [] for i in range(3)]
        gg = g.gcd(g.gcd(*raw[:2]), raw[2])
        d = math.gcd(*aa)
        need(gg == (mpz(1) << d)-1, 'actual primitive gcd identity')
    cs = dict(zip(labs, [c//gg for c in raw]))
    need(cs == canonical(s, labs), 'original canonical vector')
    presentation_gcd = gg
    if sum(bool(c) for c in cs.values()) == 2:
        need(all(abs(c) <= 1 for c in cs.values()), 'two-active canonical is a primitive pair')
        # Its inactive presentation label can be arbitrarily high. The
        # primitive pair itself has a two-term unit expansion and no divisor.
        pieces = [[(int(cs[t]), 0)] if cs[t] else [] for t in labs]
        gg, d = mpz(1), None
    return dict(labs=labs, cs=cs, pieces=pieces, gcd=gg, d=d,
                presentation_gcd=presentation_gcd)


def all_sums(values):
    a = [(mpz(0), 0)]
    for j, x in enumerate(values):
        a += [(v+x, m|(1 << j)) for v, m in a]
    return a


def zero_subsum(values):
    """Find a smallest nonempty zero subsum by two exact half tables."""
    k = len(values)//2
    left = {}
    for value, mask in all_sums(values[:k]):
        a = left.setdefault(value, [])
        a.append(mask)
        a.sort(key=int.bit_count)
        del a[2:]
    best = None
    for value, mask in all_sums(values[k:]):
        for lm in left.get(-value, []):
            m = lm | (mask << k)
            if m and (best is None or m.bit_count() < best.bit_count()):
                best = m
    return None if best is None else [j for j in range(len(values)) if best >> j & 1]


def analyze(s, presentations):
    ts = [triangle(s, x) for x in presentations]
    K, w, D, ns = s['K'], s['w'], s['D'], s['n']
    active = sorted(set(t for tri in ts for t, c in tri['cs'].items() if c))
    gaps = [(active[(i+1)%len(active)]-active[i]) % K for i in range(len(active))]
    r = active[(max(range(len(gaps)), key=lambda i: gaps[i])+1)%len(active)]
    span = max((t-r)%K for t in active)
    A = {r: 0}
    C = {r: mpq(0)}
    for j in range(span):
        t, nt = (r+j)%K, (r+j+1)%K
        A[nt] = A[t]+w[t]
        C[nt] = (3*C[t]+1)/(1 << w[t])
    T = [sum((c*ns[t] for t, c in tri['cs'].items()), mpz(0)) for tri in ts]
    need(all(T), 'two nonzero canonical forms')
    branches = [(val(t, 2), val(t, 3)) for t in T]
    signs = [1 if t > 0 else -1 for t in T]
    us = [sign*unit(-a, -b) for sign, (a, b) in zip(signs, branches)]
    R = mpq(0)
    offset = mpq(0)
    for sg, u, tri in zip([1, -1], us, ts):
        for t, c in tri['cs'].items():
            if c:
                R += sg*u*c*unit(-A[t], (t-r)%K)
                offset += sg*u*c*C[t]
    actual = mpq(strip(T[0])-strip(T[1]), D)
    need(actual == R*mpq(ns[r], D)+offset, 'literal gap decomposition')
    need(R != 0, 'nonalias requested')
    G = ts[0]['gcd']*ts[1]['gcd']
    terms = []
    for k, (sg, tri) in enumerate(zip([1, -1], ts)):
        a, b = branches[k]
        other = ts[1-k]
        multiplier = [(1, 0)] if other['gcd'] == 1 else [(1, other['d']), (-1, 0)]
        for t, pcs in zip(tri['labs'], tri['pieces']):
            for sign, e in pcs:
                for sign2, e2 in multiplier:
                    terms.append(dict(sign=sg*signs[k]*sign*sign2,
                                      e2=e+e2-a-A[t], e3=(t-r)%K-b,
                                      label=t, form=k))
    need(len(terms) <= 24, 'bounded pure-unit expansion')
    values = [t['sign']*unit(t['e2'], t['e3']) for t in terms]
    need(sum(values, mpq(0)) == G*R, 'expanded leading coefficient')
    amin = min(t['e2'] for t in terms)
    bmin = min(t['e3'] for t in terms)
    factor = unit(amin, bmin)
    integers = [x/factor for x in values]
    need(all(x.denominator == 1 for x in integers), 'primitive integer units')
    integers = [x.numerator for x in integers]
    need(g.gcd(*integers) == 1, 'primitive coordinate gcd')
    keep = list(range(len(terms)))
    removed = []
    while True:
        z = zero_subsum([integers[j] for j in keep])
        if z is None:
            break
        ii = [keep[j] for j in z]
        # A removed leading subsum is not a zero affine expression.
        zz = mpq(0)
        for j in ii:
            t = terms[j]
            p = unit(-A[t['label']], (t['label']-r)%K)
            zz += values[j]*C[t['label']]/p
        removed.append(dict(indices=ii, affine_constant=str(zz/G)))
        drop = set(ii)
        keep = [j for j in keep if j not in drop]
    need(keep and sum(values[j] for j in keep) == G*R, 'residual leading sum')
    residual_gcd = g.gcd(*[integers[j] for j in keep])
    height = max(abs(integers[j]//residual_gcd) for j in keep)
    full_height = max(abs(x) for x in integers)
    maxfull = max(abs(x) for x in values)
    maxkeep = max(abs(values[j]) for j in keep)
    need(s.get('minimum_certified', False), 'global minimum certificate required')
    h0 = s['minimum_height']
    W = max(s['h'][t] for t in active)-h0
    V = max(a+b*math.log2(3) for a,b in branches)
    max_unit_den = max((mpz(1) << a)*mpz(3)**b for a,b in branches)
    Bnormalized = max(abs(u*c) for u,tri in zip(us,ts) for c in tri['cs'].values())
    need(span <= 16*W+64, 'valley span bound at sampled minimum')
    need(height <= (mpz(1) << (130*W+513))*max_unit_den**2, 'projective height budget')
    need(G <= mpz(1) << (2*W), 'clearing divisor height budget')
    need(maxkeep*mpq(ns[r], D)/G >= mpq(mpz(1) << h0, 2*G*max_unit_den), 'surviving unit amplitude')
    need(abs(offset)+2 <= mpz(1) << (12+2*W), 'whole affine constant budget')
    need(abs(offset) <= 1600*Bnormalized*(mpz(1) << W), 'normalized coefficient offset budget')
    need(maxfull*mpq(ns[r],D)/G >= Bnormalized*mpq(mpz(1) << h0,8), 'full expansion amplitude')
    return dict(reference=r, arc_span=span, G=str(G), triangles=[dict(labels=t['labs'], coefficients={i:str(c) for i,c in t['cs'].items()}, clearing_gcd=str(t['gcd']), presentation_gcd=str(t['presentation_gcd'])) for t in ts],
                branches=branches, R=str(R), C=str(offset), gap=float(actual), gap_exact=str(actual),
                minimum_height=h0, active_height_width=W, valuation_cost=V,
                normalized_coefficient_max=str(Bnormalized),
                log2_xref=float(g.log2(mpq(ns[r], D))), terms=terms,
                deleted_zero_groups=removed, retained_indices=keep,
                full_terms=len(terms), residual_terms=len(keep),
                full_height_bits=int(full_height.bit_length()),
                residual_height=str(height), residual_height_bits=int(height.bit_length()),
                log2_residual_height=float(g.log2(height)),
                residual_max_ratio=str(maxkeep/maxfull),
                relative_residual_sum=float(abs(G*R)/maxkeep),
                log2_Rmax_xref=float(g.log2(maxkeep*mpq(ns[r], D)/G)),
                log2_Cplus2=float(g.log2(abs(offset)+2)))


def extend_back(s, count=4):
    K, D, w = s['K'], s['D'], s['w']
    s['n'] = dict(enumerate(s['n']))
    s['h'] = dict(enumerate(s['h']))
    z = s['n'][0]
    for i in range(K-1, K-count-1, -1):
        previous_numerator = (mpz(1) << w[i])*z-D
        need(previous_numerator % 3 == 0, 'literal backward row')
        z = previous_numerator//3
        s['n'][i] = z
        h = z.bit_length()-D.bit_length()
        if (z < D << h) if h >= 0 else (z << -h < D):
            h -= 1
        s['h'][i] = h


def certify_minimum(s):
    """Finite boundary certificate plus exact regional inequalities, no full state array."""
    K, E, w = s['K'], s['E'], s['w']
    ell = 1 if K % 2 else 2
    closing_sum = (E % 6 or 6) if ell == 1 else 2+(E-2)%6
    closing = [closing_sum] if ell == 1 else [1, closing_sum-1]
    mc = (K-ell)//2-(E-closing_sum)//6
    md = (E-closing_sum)//6-mc
    need(mc >= 5 and md > 0, 'long PS regions')
    need(w[-ell:] == closing, 'fixed closing word')
    need(all(sorted(w[4*j:4*j+4]) == [1,1,1,3] for j in range(mc)), 'climb blocks')
    need(all(sorted(w[4*mc+2*j:4*mc+2*j+2]) == [2,4] for j in range(md)), 'descent blocks')
    need(mpz(3)**K > 3*s['D'], 'global positive correction bound gives xmin>1')
    need(3*mpz(81)**5 > 8*mpz(64)**5, 'after five climb blocks every state exceeds x0')
    candidates = list(range(20))+list(range(K-ell,K))+[0]
    nmin = min(s['n'][t] for t in candidates)
    hmin = min(s['h'][t] for t in candidates)
    need(all(z >= nmin for z in s['n'].values()), 'every stored state above certified minimum')
    s.update(minimum_certified=True, minimum_numerator=nmin, minimum_height=hmin)


if __name__ == '__main__':
    out = []
    cases = json.loads((BASE/'assets/gap_witnesses.json').read_text())
    for case in cases:
        s = src(case['K'], case['E'], case['seed'], 80)
        extend_back(s)
        certify_minimum(s)
        a = analyze(s, [case['first'], case['second']])
        a.update(K=case['K'], E=case['E'], seed=case['seed'])
        out.append(a)
        print(json.dumps({k:v for k,v in a.items() if k not in ['terms', 'triangles', 'residual_height']}), flush=True)
    (OUT/'sunit_expansion.json').write_text(json.dumps(out, indent=1))
