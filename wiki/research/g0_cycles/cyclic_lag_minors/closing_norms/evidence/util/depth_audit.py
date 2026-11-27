from support import require

"""Exact audit of depth-form interfaces; small finite tests, not coverage."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd, prod
import itertools
import json
import sympy as sp
from support import OUTPUT
OUT = OUTPUT
z, t = sp.symbols('z t')

def words(A, K):
    for cuts in itertools.combinations(range(1, A), K - 1):
        q = (0,) + cuts + (A,)
        yield tuple((q[i + 1] - q[i] for i in range(K)))

def primitive(w):
    return all((w != w[:d] * (len(w) // d) for d in range(1, len(w)) if len(w) % d == 0))

def S(w, mu=3):
    s = b = 0
    for a in w:
        s = mu * s + 2 ** b
        b += a
    return s

def depths(w):
    A, K = (sum(w), len(w))
    b = 0
    es = []
    for j, a in enumerate(w):
        es.append(K * b - A * j)
        b += a
    i = min(range(K), key=es.__getitem__)
    w = w[i:] + w[:i]
    b = 0
    es = []
    for j, a in enumerate(w):
        es.append(K * b - A * j)
        b += a
    require(min(es) == 0, 'failed obligation: min(es) == 0')
    return (w, es)

def poly(es, n, base):
    coeff = [0] * n
    for e in es:
        coeff[e % n] += base ** (e // n)
    return sum((c * z ** j for j, c in enumerate(coeff)))

def relative(p, K, d, base=2):
    """Norm to Q(beta^d), of degree k=K/d: z^d=t."""
    k = K // d
    p = sp.rem(p, z ** d - t, z)
    cols = [sp.Poly(sp.rem(z ** i * p, z ** d - t, z), z) for i in range(d)]
    v = sp.Matrix([[cols[i].nth(j) for i in range(d)] for j in range(d)]).det()
    return sp.rem(v, t ** k - base, t).expand()

def main():
    out = {}
    rows = []
    for w in ((1, 1, 3), (1, 2), (1, 1, 2, 3), (1, 1, 1, 4), (1, 2, 2, 2)):
        w, es = depths(w)
        A, K = (sum(w), len(w))
        p2 = poly(es, K, 2)
        p3 = poly(es, A, 3)
        n2 = int(sp.resultant(z ** K - 2, p2, z))
        n3 = int(sp.resultant(z ** A - 3, p3, z))
        rows.append({'word': w, 'A': A, 'K': K, 'depth_exponents': es, 'f_beta': str(p2), 'f_alpha': str(p3), 'N_beta': n2, 'N_alpha': n3, 'D': 2 ** A - 3 ** K})
    out['two_fields'] = rows
    w, es = depths((1, 3))
    p = poly(es, 2, 2)
    quotient = sp.div(p, z ** 4 - 3, z)
    gamma = sp.rem(z ** 4 - 3, z ** 2 - 2, z)
    require(gamma == 1 and S(w) % 7 != 0, 'failed obligation: gamma == 1 and S(w) % 7 != 0')
    out['noncoprime_failure'] = {'word': w, 'A': 4, 'K': 2, 'f_beta': str(p), 'gamma_beta': str(gamma), 'S': S(w), 'D': 7}
    rel = []
    for w in ((1, 1, 2, 3), (1, 1, 1, 4), (1, 2, 2, 2), (1, 1, 1, 2, 3, 3)):
        w, es = depths(w)
        A, K = (sum(w), len(w))
        p = poly(es, K, 2)
        require(gcd(A, K) == 1, 'failed obligation: gcd(A, K) == 1')
        for d in range(2, K + 1):
            if K % d:
                continue
            k = K // d
            n = relative(p, K, d)
            ng = relative(z ** A - 3, K, d)
            expected = (-1) ** (d + 1) * sp.rem(t ** A - 3 ** d, t ** k - 2, t)
            require(sp.expand(ng - expected) == 0, 'failed obligation: sp.expand(ng - expected) == 0')
            coeff = [int(n.coeff(t, j)) for j in range(k)]
            rel.append({'word': w, 'A': A, 'K': K, 'd': d, 'relative_degree': k, 'relative_norm_f': str(n), 'relative_norm_gamma': str(ng), 'coefficients': coeff, 'positive_binary_powers': all((v > 0 and v & v - 1 == 0 for v in coeff))})
    out['relative_norms'] = rel
    repairs = []
    reverse = []
    checks = 0
    best = []
    for K in range(2, 7):
        for A in range(K + 1, 2 * K + 1):
            if gcd(A, K) != 1 or 2 ** A <= 3 ** K:
                continue
            for w in words(A, K):
                if w != min((w[j:] + w[:j] for j in range(K))):
                    continue
                wr, es = depths(w)
                n2 = abs(int(sp.resultant(z ** K - 2, poly(es, K, 2), z)))
                n3 = abs(int(sp.resultant(z ** A - 3, poly(es, A, 3), z)))
                D = 2 ** A - 3 ** K
                checks += 1
                rec = {'word': wr, 'A': A, 'K': K, 'D': D, 'N_beta': n2, 'N_alpha': n3}
                if n3 < D <= n2:
                    repairs.append(rec)
                if n2 < D <= n3:
                    reverse.append(rec)
                if D <= min(n2, n3):
                    best.append(rec)
    out['field_comparison'] = {'necklaces': checks, 'alpha_only': repairs[:12], 'alpha_only_count': len(repairs), 'beta_only': reverse[:6], 'beta_only_count': len(reverse), 'neither': best[:6], 'neither_count': len(best)}
    (OUT / 'depth_audit.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))
if __name__ == '__main__':
    main()
