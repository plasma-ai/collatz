"""Exact finite-realizer ceilings, nonconverses and full primitive transport."""
from fractions import Fraction
from math import gcd
from common import (require, source, contacts, image, v2, fmpq_poly, combine)
from boundary import orbit, data, prefix
from cross_section import Z

def realizer(word):
    a, b, residue = (1, 0, 0)
    for t, bit in enumerate(word):
        require((a * residue + b) % 2 ** t == 0, 'literal parity congruence')
        if (a * residue + b) // 2 ** t % 2 != bit:
            residue += 2 ** t
        if bit:
            a, b = (3 * a, 3 * b + 2 ** t)
    return residue or 2 ** len(word)

def prefix_word(start, N):
    x = start
    word = []
    for _ in range(N):
        while x % 2 == 0:
            word.append(0)
            x //= 2
        word.append(1)
        x = (3 * x + 1) // 2
    return word

def lemma_z():
    checked = 0
    for start in (2, 6, 26, 62, 702, 4094, 65534):
        for N in (5, 9, 15, 21):
            p = prefix_word(start, N)
            least = realizer(p)
            C = least + 1
            F, _ = source(start, N)
            Fleast, _ = source(least, N)
            require(F == Fleast, 'complete N letters agree at the least realizer')
            _, _, es, _ = orbit(least, N)
            for n in sorted({(N + 1) // 2, min(N - 1, (N + 1) // 2 + 2)}):
                G = N + es[N - n]
                for U in contacts(F, n, N):
                    aa, bb = image(U, n)
                    val = aa * C + bb
                    if not val:
                        continue
                    g = gcd(aa, bb)
                    primitive_norm = (abs(aa) + abs(bb)) // g
                    require(v2(val) >= G, 'least-realizer guaranteed floor')
                    exponent = G - v2(g)
                    left = Fraction(2 ** exponent) if exponent >= 0 else Fraction(1, 2 ** (-exponent))
                    require(left <= C * primitive_norm, 'exact guaranteed primitive least-realizer ceiling')
                    checked += 1
    absent = []
    for k in (1, 2, 4, 8, 16, 32):
        word = [0, 1] + [0] * k + [1, 1]
        start = realizer(word)
        F, _ = source(start, 3)
        require(F == 1 + 2 * (2 ** k - 1) * Z, 'complete three-letter counterexample')
        require(not contacts(F, 1, 3), 'grade-one contact lattice is zero')
        require(start + 1 > 2 ** k, 'growing least realizer despite absent contact')
        absent.append(dict(k=k, start=start, C=start + 1))
    for s in (2, 4, 8, 16, 32):
        require(realizer([1] * s) == 2 ** s - 1, 'all-odd least positive realizer')
        F, _ = source(2 ** s - 1, s)
        require(F == 0, 'complete all-odd source letters vanish')
        require(all((image(U, (s + 1) // 2)[1] == 0 for U in contacts(F, (s + 1) // 2, s))), 'all images vanish at the rational compatible bank zero')

def transport():
    checked = 0
    records = data('prefix_witnesses.json')
    triples = []
    for r in records:
        triples.extend(((int(r['start']) + 1, r['odd_prefix'], r['even_prefix'], int(ap), int(bp)) for ap, bp in r['exact_original_images']))
    for rec in data('selected_boundaries.json')['wide']:
        a, E, n, N = (rec['a'], rec['E'], rec['n'], rec['N'])
        F = fmpq_poly(rec['source_coefficients'])
        bs = [(fmpq_poly(q), fmpq_poly((fmpq_poly(q) * F).coeffs()[:n])) for q in rec['basis_Q']]
        HH, obs = prefix(int(rec['start']), int(rec['localstart']), a, E, n, N, bs)
        triples.extend(((int(rec['start']) + 1, a, E, *image(combine(s['coefficients'], obs), a + n)) for s in rec['selection']['selected']))
    for C, a, E, ap, bp in triples:
        S = a + E
        theta = Fraction(3 ** a * C, 2 ** S)
        A = Fraction(ap, 3 ** a)
        value = ap * C + bp
        require(value and value % 2 ** S == 0, 'nonzero transported integral local value')
        v = value // 2 ** S
        D = abs(v - A * theta) + abs(A) * theta / C
        require(abs(ap) + abs(bp) == 2 ** S * D, 'exact raw transport norm')
        g = gcd(ap, bp)
        odd = g // 2 ** v2(g)
        primitive_price = Fraction(2 ** (v2(value) - v2(g)), (abs(ap) + abs(bp)) // g)
        formula = Fraction(2 ** v2(v) * odd, 1) / D
        require(primitive_price == formula, 'primitive transport includes full odd content')
        require(v % odd == 0 and 2 ** v2(v) * odd <= abs(v), 'primitive corollary repair')
        if v != A * theta:
            require(primitive_price <= abs(v) / abs(v - A * theta), 'real-agreement corollary survives primitive reduction')
        if odd > 1:
            require(primitive_price != Fraction(2 ** v2(v), 1) / D, 'raw identity is not primitive identity')
        checked += 1

def run():
    lemma_z()
    transport()
