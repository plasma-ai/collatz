"""Check the exact hypotheses of the qualified T={3} cluster specialization."""
import sys, json, random
from pathlib import Path
from collections import Counter
from itertools import combinations
from math import gcd
import gmpy2 as g
from gmpy2 import mpz
HERE = Path(__file__).resolve().parent
import source as sgr
from carrier import clusters, slope
stats = Counter()
for seed in (10, 27, 2473):
    w, tau = sgr.mixed_word(seed)
    src = sgr.literal(w)
    K = src['K']
    rng = random.Random(seed + 900)
    for it in range(160):
        labs = rng.sample(range(K), 3) if it < 80 else [rng.randrange(8), rng.randrange(K // 4, 3 * K // 4), K - 1 - rng.randrange(8)]
        labs = sorted(labs, key=lambda i: src['h'][i])
        bot, mid, top = labs
        d = src['h'][mid] - src['h'][bot]
        m = src['h'][top] - src['h'][mid]
        if min(m, d) <= 0:
            continue
        gg = gcd(m, d)
        G = (mpz(1) << gg) - 1
        tri = {top: (mpz(1) << m) * ((mpz(1) << d) - 1) // G, mid: -((mpz(1) << m + d) - 1) // G, bot: ((mpz(1) << m) - 1) // G}
        t = rng.choice(labs)
        options = [z for z in src['byh'][src['h'][t]] if z != t]
        if not options:
            continue
        s = rng.choice(options)
        p, q = rng.choice([(p, q) for p in (-3, -2, -1, 1, 2, 3) for q in (1, 2, 3) if gcd(p, q) == 1])
        raw = {z: q * c for z, c in tri.items()}
        raw[s] = raw.get(s, mpz(0)) + p
        raw[t] -= p
        hh = mpz(0)
        for c in raw.values():
            hh = g.gcd(hh, c)
        T = {z: c // hh for z, c in raw.items()}
        J = src['h'][top]
        cls, _ = clusters(src, T, J, 16)
        expansion = {top: [q * (mpz(1) << m + d), -q * (mpz(1) << m)], mid: [-q * (mpz(1) << m + d), mpz(q)], bot: [q * (mpz(1) << m), mpz(-q)]}
        expansion.setdefault(s, []).extend([p * (mpz(1) << gg), mpz(-p)])
        expansion[t].extend([-p * (mpz(1) << gg), mpz(p)])
        for X in cls:
            r = (X[-1] - X[0]) % K
            F = sgr.esum(src, X[0], X[-1])
            terms = []
            for z in X:
                W = mpz(3) ** ((z - X[0]) % K) * (mpz(1) << sgr.esum(src, z, X[-1]))
                terms.extend((c * W for c in expansion[z]))
            N = hh * G * slope(src, T, X)
            if not (sum(terms) == N and len(terms) <= 10):
                raise ArithmeticError('sum(terms) == N and len(terms) <= 10')
            if not all((sgr.strip(z) == 1 for z in terms)):
                raise ArithmeticError('all((sgr.strip(z) == 1 for z in terms))')
            if not max((sgr.val(z, 3) for z in terms)) <= r + 1:
                raise ArithmeticError('max((sgr.val(z, 3) for z in terms)) <= r + 1')
            if not max((abs(z).bit_length() for z in terms)) <= m + d + F + 2 * r + 3:
                raise ArithmeticError('max((abs(z).bit_length() for z in terms)) <= m + d + F + 2 * r + 3')
            stats['clusters'] += 1
            stats['terms'] += len(terms)
            while True:
                found = None
                for k in range(2, len(terms) + 1):
                    found = next((I for I in combinations(range(len(terms)), k) if sum((terms[i] for i in I)) == 0), None)
                    if found is not None:
                        break
                if found is None:
                    break
                keep = set(found)
                terms = [z for i, z in enumerate(terms) if i not in keep]
                stats['zero_groups_removed'] += 1
            if not sum(terms) == N:
                raise ArithmeticError('sum(terms) == N')
            if N:
                if not terms:
                    raise ArithmeticError('terms')
                stats['nonzero_residuals'] += 1
            else:
                if not not terms:
                    raise ArithmeticError('not terms')
                stats['zero_slopes'] += 1
out = dict(stats=dict(stats), standing='Exact algebra only. No finite check certifies the ineffective Evertse constant or its source proof.')
(HERE.parent / 'output/unit_expansion.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out))
