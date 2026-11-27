"""Exact local norm characters of linked cubic ratio products.

At p=2 mod 3, rational unit residues have unique cube roots in F_p.
Use F_{p^2}=F_p[z]/(z^2+z+1). No numerical number fields are used.
"""
from fractions import Fraction
from sympy import primerange
from . import fixtures as ft

def mul(x, y, p):
    a, b = x
    c, d = y
    return ((a * c - b * d) % p, (a * d + b * c - b * d) % p)

def power(x, e, p):
    r = (1, 0)
    while e:
        if e % 2:
            r = mul(r, x, p)
        x = mul(x, x, p)
        e //= 2
    return r

def inv(x, p):
    if x == (0, 0):
        raise ZeroDivisionError
    return power(x, p * p - 2, p)

def residue(x, p):
    x = Fraction(x)
    return x.numerator * pow(x.denominator, -1, p) % p

def cube_root(a, p):
    return 0 if a % p == 0 else pow(a, pow(3, -1, p - 1), p)

def character(A, B, p, phase=0):
    """Character of (B^(1/3)-A^(1/3))/(B^(1/3)-z A^(1/3))."""
    alpha = cube_root(residue(B, p), p)
    beta = cube_root(residue(A, p), p)
    z = (0, 1)
    bp = mul((beta, 0), power(z, phase, p), p)
    bz = mul(bp, z, p)
    num = ((alpha - bp[0]) % p, -bp[1] % p)
    den = ((alpha - bz[0]) % p, -bz[1] % p)
    e = mul(num, inv(den, p), p)
    if e == (0, 0):
        raise ZeroDivisionError
    value = power(e, (p * p - 1) // 3, p)
    roots = [(1, 0), z, ((p - 1) % p, (p - 1) % p)]
    return roots.index(value)

def run():
    out = {}
    primes = [p for p in primerange(2, 60) if p % 3 == 2 and (p * p - 1) % 9]
    for name, f in ft.FIX.items():
        rows = []
        support = ft.support([Fraction(2), Fraction(f['mult'])] + [Fraction(n, f['denom']) for n, _, _ in f['rows']])
        for p in primes:
            literal, ordered = ([], [])
            for n, a, nxt in f['rows']:
                A = Fraction(f['mult'] * n, f['denom'])
                B = Fraction(2 ** a * nxt, f['denom'])
                if A.denominator % p == 0 or B.denominator % p == 0 or (B - A).numerator % p == 0:
                    literal.append(None)
                    ordered.append(None)
                    continue
                c = character(A, B, p)
                phases = [character(A, B, p, phase=t) for t in range(3)]
                if not phases == [c] * 3:
                    raise ValueError('Failed exact obligation: phases == [c] * 3')
                literal.append(c)
                ordered.append(character(min(A, B), max(A, B), p))
            rows.append(dict(prime=p, in_prime_radical_support=p in support, literal_characters=literal, literal_sum=None if None in literal else sum(literal) % 3, torsion_corrected_sum=None if None in literal else (sum(literal) + len(literal) * ((p * p - 1) // 3)) % 3, ordered_characters=ordered, ordered_sum=None if None in ordered else sum(ordered) % 3))
        out[name] = rows
    local = []
    for n in range(1, 5):
        if (3 * n + 1) % 5:
            local.append([n, character(3 * n, 3 * n + 1, 5)])
    if not len({row[1] for row in local}) > 1:
        raise ValueError('Failed exact obligation: len({row[1] for row in local}) > 1')
    out['p5_coboundary_test'] = local
    ordinary_witnesses = []
    for r, c in local:
        for exponent in range(1, 5):
            for n in range(3, 5000, 2):
                if n % 3 and n % 5 == r:
                    y, a = ft.odd_part(3 * n + 1)
                    if a == exponent:
                        if not character(3 * n, 3 * n + 1, 5) == c:
                            raise ValueError('Failed exact obligation: character(3 * n, 3 * n + 1, 5) == c')
                        ordinary_witnesses.append([n, a, y, c])
                        break
            else:
                raise AssertionError('ordinary residue witness not found')
    out['p5_ordinary_witnesses'] = ordinary_witnesses
    return out
