"""Complete two-incoming-block affine transducer test, with the full 3^10 guard."""
from support import require
from fractions import Fraction
from itertools import product
from pathlib import Path
import importlib.util
import json
HERE = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('one', HERE / 'guarded_shadow.py')
one = importlib.util.module_from_spec(sp)
sp.loader.exec_module(one)
af = one.af

def main():
    cs = af.carry_dictionary(1)
    p, q = (243, 128)
    p2 = p * p
    G = p * p + p * q + q * q
    found = []
    candidate_count = 0
    guard_checks = 0
    for c000, c001, c010, c100 in product(cs, repeat=4):
        A = q * q * c100 - G * c000 + p * q * c010 + p * p * c001
        if A <= 0:
            continue
        num = 106 * A - p2 * c000
        if num % 115:
            continue
        B00 = num // 115
        num = p2 * c001 - 107 * A + p * B00
        if num % q:
            continue
        B01 = num // q
        num = p2 * c010 - 106 * A + p * B01
        if num % q:
            continue
        B10 = num // q
        require('p2 * c100 == 106 * A + q * B00 - p * B10', p2 * c100 == 106 * A + q * B00 - p * B10)
        num = 107 * A + q * B01 - p * B10
        if num % p2:
            continue
        c101 = num // p2
        if c101 not in cs:
            continue
        for c011 in cs:
            candidate_count += 1
            num = p2 * c011 - 107 * A + p * B01
            if num % q:
                continue
            B11 = num // q
            n110 = 106 * A + q * B10 - p * B11
            n111 = 107 * A - 115 * B11
            if n110 % p2 or n111 % p2:
                continue
            c110, c111 = (n110 // p2, n111 // p2)
            if c110 not in cs or c111 not in cs:
                continue
            B = [B00, B01, B10, B11]
            C = [c000, c001, c010, c011, c100, c101, c110, c111]
            words = [cs[c] for c in C]
            for state in range(4):
                e0, e1 = (state // 2, state % 2)
                D = p * (106 + e0) + q * (106 + e1)
                residue = D * pow(q * q, -1, p2) % p2
                require('(A * residue + B[state]) % p2 == 0', (A * residue + B[state]) % p2 == 0)
                for digit in (0, 1):
                    r = 18 if digit == 0 else 87
                    h = r + q * ((residue - r) * pow(q, -1, p2) % p2)
                    while A * h + B[state] <= 0:
                        h += q * p2
                    x = (A * h + B[state]) // p2
                    require('p2 * x == A * h + B[state]', p2 * x == A * h + B[state])
                    h1 = (p * h + 106 + digit) // q
                    require('q * h1 == p * h + 106 + digit', q * h1 == p * h + 106 + digit)
                    y = af.replay(x, words[2 * state + digit])
                    new = 2 * e1 + digit
                    require('p2 * y == A * h1 + B[new]', p2 * y == A * h1 + B[new])
                    guard_checks += 1
            best = Fraction(1)
            best_prefix = ''
            for w in words:
                O = 0
                for j, b in enumerate(w, 1):
                    O += int(b)
                    a = Fraction(3 ** O, 2 ** j)
                    if a < best:
                        best = a
                        best_prefix = w[:j]
            R = Fraction(27 * A, 8388608)
            if one.smooth23(A):
                require('R * best >= 1', R * best >= 1)
            if R * best < 1:
                require('A % 17 == 0', A % 17 == 0)
            found.append({'A': A, 'B': B, 'words': words, 'ratio': str(R), 'smooth23': one.smooth23(A), 'smallest_phase_ratio': str(R * best), 'phase_prefix': best_prefix})
    found.sort(key=lambda row: (row['A'], row['B']))
    out = {'maps': found, 'count': len(found), 'guard_checks': guard_checks, 'candidate_count_after_four_edges': candidate_count}
    return out
