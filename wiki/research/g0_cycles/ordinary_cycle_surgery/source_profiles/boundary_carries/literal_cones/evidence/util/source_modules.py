"""Exact author replay of literal rounding and source-module failure/repair.

Standard library only. The two unrestricted finite joins are reconstructed,
not read from discovery output. No optimizer, CAS, or compiler is consumed.
The owning evidence/main.py loads this helper and its retained assets.
"""
import json
from collections import defaultdict
from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path

from . import literal_cones as old

need = old.need


def polyrem(v, q):
    v = list(v)
    need(q[-1] == 1, 'monic integer polynomial')
    while len(v) >= len(q):
        a, j = v[-1], len(v)-len(q)
        for i, b in enumerate(q):
            v[i+j] -= a*b
        v.pop()
    return v


def rounding(Z, A):
    base = [old.floorlog2(z/Z[0]) for z in Z]
    theta = [z/(Z[0]*F(2)**b)-1 for z, b in zip(Z, base)]
    cuts = sorted(set([F(0), F(1)]+theta))
    terms = []
    for lo, hi in zip(cuts, cuts[1:]):
        u = (lo+hi)/2
        B = [b+int(u<t) for b, t in zip(base, theta)]+[A]
        f = tuple(v-w for w, v in zip(B, B[1:]))
        a = Z[0]*(hi-lo)
        need(min(f) >= 1 and max(f) <= 3 and a > 0,
             'canonical literal ternary component')
        need(a.denominator & (a.denominator-1) == 0,
             'dyadic canonical coefficient')
        terms.append((f, a))
    need(all(sum(a*old.powers(f)[i] for f, a in terms) == Z[i]
             for i in range(len(Z))), 'complete canonical rounding identity')
    return terms


def bounded_family(K, A, G):
    k, l = K//2, K-K//2

    def partial(n):
        def rec(e, s, r, w):
            if len(e) == n:
                yield tuple(e), s, r
                return
            for a in range(1, 4):
                if s+a+n-len(e)-1 <= A-(K-n):
                    yield from rec(e+[a], s+a, 3*r+w, w*2**a)
        yield from rec([], 0, 0, 1)

    right, count = defaultdict(list), 0
    for e, s, r in partial(l):
        right[s, r % G].append(e)
        count += 1
    result = []
    for e, s, r in partial(k):
        count += 1
        key = A-s, (-3**l*r*pow(2, -s, G)) % G
        result.extend(e+v for v in right.get(key, []))
    return result, count


def full_join(K, A, modulus, weights):
    """All positive words, any exponent, paying one combined linear residue."""
    k, l = K//2, K-K//2

    def partial(n, offset):
        def rec(i, s, residue, ends):
            if i == n:
                yield s, residue, ends
                return
            nr = (residue+weights[offset+i]*2**s) % modulus
            for a in range(1, A-(K-n)-s-(n-i-1)+1):
                yield from rec(i+1, s+a, nr, ends | (1 << (s+a-1)))
        yield from rec(0, 0, 0, 0)

    # Integer keys and mostly single integer values keep this below 2 GiB.
    right, count, right_count = {}, 0, 0
    for s, r, code in partial(l, k):
        key = s*modulus+r
        previous = right.get(key)
        if previous is None:
            right[key] = code
        elif isinstance(previous, int):
            right[key] = [previous, code]
        else:
            previous.append(code)
        count += 1
        right_count += 1
    inverse = [pow(2, -s, modulus) for s in range(A+1)]
    result = []
    for s, r, code in partial(k, 0):
        count += 1
        want = (-r*inverse[s]) % modulus
        entry = right.get((A-s)*modulus+want)
        if entry is None:
            continue
        for tail in [entry] if isinstance(entry, int) else entry:
            ends = (code | (tail << s)) & ~(1 << (A-1))
            B = [0]+[j+1 for j in range(A-1) if (ends >> j) & 1]+[A]
            need(len(B) == K+1, 'full joined length, including seam')
            result.append(tuple(v-u for u, v in zip(B, B[1:])))
    need(right_count == comb(A-k, l), 'complete right half count')
    need(count == comb(A-k, l)+comb(A-l, k), 'complete two-half count')
    need(len(set(result)) == len(result), 'distinct full joined words')
    return result, count


def main():
    old.CHECKS = 0
    data = json.loads((Path(__file__).resolve().parents[1] / 'assets' / 'source_module_inputs.json').read_text())
    need(len(data['ternary_separators']) == 4 and len(data['repairs']) == 5,
         'exact declared finite test scope')
    for z in data['ternary_separators']:
        K, A, G = z['K'], z['A'], z['G']
        Z, _, _ = old.shadow(z['word'], z['c'])
        need(all(2*v < w < 8*v for v, w in zip(Z, old.shift(Z, A))),
             'strict geometric ternary bounds')
        terms = rounding(Z, A)
        fs, halves = bounded_family(K, A, G)
        need((len(fs), halves) == (z['targets'], z['halves']),
             'complete ternary family')
        y = list(map(F, z['separator']))
        need(sum(a*b for a, b in zip(y, Z)) < 0, 'negative exact shadow pairing')
        for f in fs:
            need(old.rho(f) % G == 0 and max(f) <= 3, 'literal ternary admission')
            need(sum(a*b for a, b in zip(y, old.powers(f))) >= 0,
                 'every admitted ternary word has nonnegative pairing')
        if K == 6:
            need(sum(old.rho(f) % G == 0 for f, _ in terms) == 1,
                 'canonical dyadic mixture leaves five components unpaid')
    for z in data['repairs']:
        e, c, G = z['word'], z['c'], z['G']
        K, A, D = len(e), sum(e), 2**sum(e)-3**len(e)
        need((K, A) == (z['K'], z['A']) and old.primitive_rank(e) == (A-K, A-K),
             'actual primitive binary source')
        need(c > 1 and G == gcd(D, old.rho(e)) and c*G == D,
             'whole native conductor and forcing')
        Z, J, _ = old.shadow(e, c)
        W = old.powers(e)
        C = [w*x for w, x in zip(W, old.cycle(e, c))]
        total, cofactor_total = [F(0)]*K, [F(0)]*K
        rotor_W, rotor_C = [], []
        aW, aC = W, C
        for _ in range(K):
            rotor_W.append(aW)
            rotor_C.append(aC)
            aW, aC = old.shift(aW, A), old.shift(aC, A)
        bad_spectral_denominator = False
        for term in z['terms']:
            f, coefficient = term['word'], F(term['coefficient'])
            need(len(f) == K and sum(f) == A and min(f) >= 1 and max(f) <= 4,
                 'bounded repaired literal component')
            need(sum(a == 4 for a in f) <= 1 and coefficient > 0,
                 'one exponent-four allowance per positive component')
            need(old.rho(f) % G == 0, 'component pays the entire native conductor')
            T = old.powers(f)
            target_C = [w*x for w, x in zip(T, old.cycle(f, c))]
            total = [s+coefficient*w for s, w in zip(total, T)]
            cofactor_total = [s+coefficient*w for s, w in zip(cofactor_total, target_C)]
            if max(f) >= 3:
                need(old.primitive_rank(f) < old.primitive_rank(e), 'strict original rank')
            if K == 21:
                a = list(map(F, term['source_coefficients']))
                need(len(a) == K and all(gcd(v.denominator, D) == 1 for v in a),
                     'all localized source denominators coprime to full D')
                need(all(sum(v*col[i] for v, col in zip(a, rotor_W)) == T[i]
                         for i in range(K)), 'literal localized source-module identity')
                need(all(sum(v*col[i] for v, col in zip(a, rotor_C)) == target_C[i]
                         for i in range(K)), 'full source-paid target cofactor')
                bad_spectral_denominator |= any(v.denominator % 217463 == 0 for v in a)
            if K == 18:
                # Explicit affine-return normal form; admission was checked above.
                q = D//G
                a = (old.rho(f)//G)*pow(old.rho(e)//G, -1, q) % q
                U = [F(old.rho(f)-a*old.rho(e), D)]
                for i in range(K-1):
                    U.append(3*U[-1]+T[i]-a*W[i])
                need(all(u.denominator == 1 for u in U), 'integral signed return correction')
                need(old.shift(U, A) == [3*u+t-a*w for u, t, w in zip(U, T, W)],
                     'complete affine-return seam')
                need([a*v+c*u for v, u in zip(C, U)] == target_C,
                     'affine-return reconstruction from the same native source')
        need(total == Z and cofactor_total == J, 'exact repaired mixture and cofactor')
        if K == 21:
            need(bad_spectral_denominator, 'localization actually uses the forbidden extra factor')
    for z in data['spectral']:
        e, K, A, G, p, a = (z[k] for k in ('word', 'K', 'A', 'G', 'p', 'root'))
        D, N = 2**A-3**K, G*p
        need(gcd(N, 6) == 1 and gcd(G, p) == 1 and gcd(p, D) == 1,
             'combined residue and extra spectral factor')
        need(pow(a, K, p) == pow(2, A, p), 'twisted spectral root')
        need(old.rho(e, a) % p == 0 and old.rho(e) % G == 0,
             'source has both complete residue zeros')
        h = [pow(a, K-1-i, p) for i in range(K)]
        v = old.powers(e)
        for _ in range(K):
            need(sum(s*t for s, t in zip(h, v)) % p == 0,
                 'annihilator kills every old twisted rotation')
            if K == 18:
                need(not any(polyrem(list(reversed(v)), z['polynomial'])),
                     'exact monic factor of every rational source-module generator')
            v = old.shift(v, A)
        if K == 18:
            q = z['polynomial']
            need(not any(polyrem([-2**A]+[0]*(K-1)+[1], q)),
                 'same monic factor divides the twist polynomial')
            need(sum(v*pow(a, i, p) for i, v in enumerate(q)) % p == 0,
                 'spectral root of the exact rational-span factor')
            need(sum(v*3**i for i, v in enumerate(q)) == 2617,
                 'rational-span factor evaluates to a genuine closing-divisor factor')
        weights = []
        for i in range(K):
            r = pow(3, K-1-i, G)
            weights.append(r+G*((h[i]-r)*pow(G, -1, p) % p))
        fs, halves = full_join(K, A, N, weights)
        need((len(fs), halves) == (z['targets'], z['halves']),
             'complete unrestricted literal spectral census')
        for f in fs:
            need(len(f) == K and sum(f) == A and min(f) >= 1,
                 'unrestricted positive same-count word')
            need(old.rho(f) % G == 0 and old.rho(f, a) % p == 0,
                 'both actual spectral residues')
        Z, _, _ = old.shadow(e, z['c'])
        if K == 21:
            rotations = {tuple(e[j:]+e[:j]) for j in range(K)}
            need(set(fs) == rotations and len(rotations) == K,
                 'only primitive old binary rotations survive the complete test')
        else:
            need(all(old.powers(f)[7] >= 2048 for f in fs),
                 'every word in the complete outer set pays the exact facet')
            need(2048*Z[0]-Z[7] == 14837760,
                 'shadow violates the full rational-span admitted cone facet')
    for row in json.loads((Path(__file__).resolve().parents[1] / 'assets' / 'literal_cone_inputs.json').read_text())['controls']:
        old.cycle(row['word'], row['c'], row['multiplier'], positive=row.get('positive', True))
    print(f'PASS {old.CHECKS} active exact author checks; 4 complete alphabet separators, '
          '5 repaired native mixtures, 2 unrestricted spectral tests; L526 open')


if __name__ == '__main__':
    main()
