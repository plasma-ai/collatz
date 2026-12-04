"""First test of the zero-lower-cluster reset, with the full constant retained."""
import sys, json
from pathlib import Path
from collections import Counter
from math import gcd
import gmpy2 as g
from gmpy2 import mpz, mpq
HERE = Path(__file__).resolve().parent
import source as sgr
stats = Counter()
ex = []
for seed in (10, 27, 2473):
    w, tau = sgr.mixed_word(seed)
    src = sgr.literal(w)
    K = src['K']
    h = src['h']
    n = src['n']
    D = src['D']
    aa = {K - 1: mpq(-1, 3)}
    for i in range(K - 2, K - 161, -1):
        aa[i] = ((mpz(1) << w[i]) * aa[i + 1] - 1) / 3
    bottoms = [i for i in range(K // 4, K // 4 + 100) if w[i] == 1 and h[i] == h[i + 1]][:5]
    for bottom in bottoms:
        for f in range(K - 80, K - 2):
            for r in (1, 2, 3, 5, 9):
                l = f + r
                if l >= K:
                    continue
                top, mid = (f, l) if h[f] > h[l] else (l, f)
                m = h[top] - h[mid]
                d = h[mid] - h[bottom]
                if m <= 0 or d <= 0 or d % m:
                    continue
                G = (mpz(1) << m) - 1
                A = (mpz(1) << m) * ((mpz(1) << d) - 1) // G
                tri = {top: A, mid: -A - 1, bottom: mpz(1)}
                T = sgr.bounded(tri, (bottom + 1, bottom), -2, 1)
                if not (T[bottom] == 3 and T[bottom + 1] == -2):
                    raise ArithmeticError('T[bottom] == 3 and T[bottom + 1] == -2')
                beta = A * aa[top] - (A + 1) * aa[mid] - 1
                DT = sum((c * n[i] for i, c in T.items()))
                stats['forms'] += 1
                if not beta:
                    stats['aligned'] += 1
                    if not sgr.strip(DT) >= D:
                        raise ArithmeticError('sgr.strip(DT) >= D')
                    continue
                vb = sgr.val(beta.numerator, 2) - sgr.val(beta.denominator, 2)
                if not beta.denominator % 2:
                    raise ArithmeticError('beta.denominator % 2')
                width = m + d
                if not vb <= width + 8 * (K - f + 1):
                    raise ArithmeticError('vb <= width + 8 * (K - f + 1)')
                if not w[-1] > vb:
                    raise ArithmeticError('w[-1] > vb')
                if not sgr.val(DT, 2) == vb:
                    raise ArithmeticError('sgr.val(DT, 2) == vb')
                stats['reset_verified'] += 1
                up = [f, l]
                FU = sgr.esum(src, f, l)
                LU = sum((T[z] * mpz(3) ** (z - f) * (mpz(1) << FU - sgr.esum(src, f, z)) for z in up))
                AG = sgr.sgr(src, T, bottom + 1, f)['A']
                if not (AG and LU and (sgr.val(AG, 3) == sgr.val(LU, 3))):
                    raise ArithmeticError('AG and LU and (sgr.val(AG, 3) == sgr.val(LU, 3))')
                terms = []
                for z, c in ((top, 1), (mid, -1)):
                    W = mpz(3) ** (z - f) * (mpz(1) << FU - sgr.esum(src, f, z))
                    terms.extend([c * (mpz(1) << m + d) * W, (-1 if z == top else 1) * (mpz(1) << (m if z == top else 0)) * W])
                if not sum(terms) == G * LU:
                    raise ArithmeticError('sum(terms) == G * LU')
                for z in terms:
                    if not sgr.strip(z) == 1:
                        raise ArithmeticError('sgr.strip(z) == 1')
                stats['ternary_transfer_and_expansion_verified'] += 1
                if len(ex) < 3:
                    ex.append(dict(seed=seed, triangle=[top, mid, bottom], pair=[bottom + 1, bottom], m=m, d=d, closing=w[-1], beta_v2=vb, DT_v2=sgr.val(DT, 2), upper_span=r, closing_distance=K - f, upper_v3=sgr.val(LU, 3)))
out = dict(stats=dict(stats), examples=ex)
(HERE.parent / 'output/reset.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out))
