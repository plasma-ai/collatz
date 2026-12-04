"""Finite remainder for BOD Psi rigidity, with the exact 1.01 height window.

The analytic reduction bounds the larger n by 399 whenever the smaller is
below 256. This enumerates the larger rectangular set n <= 400, including
all F <= 3n of the correct parity (not just the BOD density bound).
The height comparison uses bit lengths of 3**(100*n), with no logarithms.
"""
from math import gcd
import json
from fractions import Fraction

def require(ok, message):
    if not ok: raise ArithmeticError(message)

def cls(n, total, d):
    p = total - d
    num = abs(3**n - 2**p) if p >= 0 else abs(3**n * 2**(-p) - 1)
    den = 2**abs(d)-1
    while num % 2 == 0: num //= 2
    while num % 3 == 0: num //= 3
    while den % 3 == 0: den //= 3
    g = gcd(num,den)
    return num//g, den//g

seen = {}; collisions = []; triples = 0; bod_triples = 0; extra_window = []
for n in range(1,401):
    floor100 = (3**(100*n)).bit_length()-1
    floor_alpha_n = (3**n).bit_length()-1
    for total in range(n,3*n+1,2):
        for height_total in range(floor_alpha_n-1,floor_alpha_n+3):
            d = height_total-total
            if not d or not -101 <= floor100-100*height_total <= 100: continue
            key = cls(n,total,d)
            t = (n,total,d)
            triples += 1
            bod_triples += total <= n+2*((n+6)//4)
            if key in seen: collisions.append((seen[key],t))
            else: seen[key]=t
            if height_total not in (floor_alpha_n,floor_alpha_n+1):
                extra_window.append(t)
expected = [((1,1,1),(2,2,2)), ((2,4,-1),(3,3,1))]
require(sorted(collisions) == sorted(expected), str(collisions))
independent_checks = 0
for n in range(1,31):
    for total in range(n,3*n+1,2):
        for d in range(-2*n-2,n+2):
            if not d: continue
            psi = (Fraction(3)**n * Fraction(2)**(d-total)-1)/(Fraction(2)**d-1)
            if psi == 0: continue
            num, den = abs(psi.numerator), psi.denominator
            for prime in (2,3):
                while num % prime == 0: num //= prime
                while den % prime == 0: den //= prime
            require((num,den) == cls(n,total,d), 'independent Psi class formula')
            independent_checks += 1
print(json.dumps(dict(triples=triples,bod_triples=bod_triples,
                      expanded_window_triples=len(extra_window),
                      collisions=collisions,analytic_finite_bound=399,
                      enumerated_bound=400,independent_checks=independent_checks),indent=2))
