"""Unique affine-address decoder for a fixed-weight zero head.

If g starts u/p, g(0)=-D/2^b in v coordinates, with D odd.
At specified ternary count a, the forward word is unique. Peel its
first letter, using D/3^a modulo 4. Every branch lowers b.
This is an independent replacement for the inverse branching query.
"""
from pathlib import Path
import importlib.util
from fractions import Fraction as Q
from itertools import product
import json
import random

P = Path(__file__).with_name('long_odd_compiler.py')
spec = importlib.util.spec_from_file_location('compiler', P)
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
E = C.E


def decode(D, b, a):
    if a < 0 or a > b or D < 0:
        return None
    power = 3**a
    g = []
    while b:
        if D < 0 or a < 0 or a > b:
            return None
        if D == 0:
            if a != b:
                return None
            g.append('o'*b)
            a = b = 0
            break
        if D % 2 == 0:
            if a == 0:
                return None
            g.append('o')
            D //= 2
            b -= 1
            a -= 1
            power //= 3
        elif b < 2:
            return None
        elif (D-power) % 4 == 0:
            g.append('p')
            D = (D-power)//4
            b -= 2
        else:
            if a == 0:
                return None
            power //= 3
            if (D-power) % 4:
                raise ValueError('unique odd branch arithmetic')
            g.append('u')
            D = (D-power)//4
            a -= 1
            b -= 2
    if D != 0 or a != 0:
        return None
    return ''.join({'o':'V', 'u':'U', 'p':'P'}[c] for c in ''.join(g)[::-1])


def spectrum(D, b):
    return {a: H for a in range(b) if (H := decode(D, b, a)) is not None}


def cycle_head(A, d, cap):
    """Complete first-integer v=2 query, using its three possible b counts."""
    for b in range(d, d+3):
        for a in range(max(0, (2*b-cap+2)//3), b+1):
            D = 2*3**a-A*2**(b-d)
            H = decode(D, b, a)
            if H is not None:
                return H
    return None


def main():
    checked = witnesses = 0
    for length in range(1, 9):
        for first in 'up':
            for rest in product('oup', repeat=length-1):
                g = first+''.join(rest)
                v = Q(0)
                for c in g:
                    v = E.F[c](v)
                b = v.denominator.bit_length()-1
                old = dict(E.zero_spectrum(v.numerator, b))
                new = spectrum(-v.numerator, b)
                C.require(set(old) == set(new), ('spectrum mismatch', g, old, new))
                for a, H in new.items():
                    C.require(E.replay(v, H) == 0 and C.counts(H) == (a, b),
                              'decoded head and exact counts')
                    C.require(H == old[a], 'same unique old head')
                    witnesses += 1
                checked += 1
    rng = random.Random(5820)
    large = 0
    for _ in range(1000):
        g = rng.choice('up')+''.join(rng.choice('oup') for _ in range(100))
        v = Q(0)
        for c in g:
            v = E.F[c](v)
        a, b = C.counts(g)
        H = decode(-v.numerator, b, a)
        C.require(H == ''.join({'o':'V','u':'U','p':'P'}[c] for c in g[::-1]),
                  '101-letter unique reverse')
        large += 1
    # Complete non-generated numerator tests, so failures as well as known
    # forward images are compared with the independent inverse recursion.
    negatives = 0
    for b in range(2, 11):
        for D in range(1, min(3**(b-2), 4000)+1, 2):
            old = dict(E.zero_spectrum(-D, b))
            new = spectrum(D, b)
            C.require(set(old) == set(new), ('arbitrary spectrum mismatch', D, b))
            negatives += 1
    cycles = 0
    for d in range(11):
        for A in range(-99, 100, 2):
            v = Q(A, 2**d)
            for cap in range(-d-2, 2*d+5):
                old = E.head(A, d, cap)
                new = cycle_head(A, d, cap)
                C.require((old is None) == (new is None),
                          ('cycle-head mismatch', A, d, cap, old, new))
                if new is not None:
                    C.require(E.replay(v, new) == 2 and 2*C.counts(new)[1]-3*C.counts(new)[0] <= cap,
                              'decoded cycle head')
                cycles += 1
    print(json.dumps(dict(generated_shadow_spectra=checked, decoded_witnesses=witnesses,
                         random_long_word_reversals=large,
                         arbitrary_odd_numerator_spectra=negatives,
                         cycle_head_queries=cycles), indent=2))


if __name__ == '__main__':
    main()
