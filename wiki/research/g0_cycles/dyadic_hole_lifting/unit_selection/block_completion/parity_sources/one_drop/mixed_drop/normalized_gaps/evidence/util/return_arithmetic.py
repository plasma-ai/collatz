"""Exact first test of equal virtual-period / height-ratio return lengths.

The height candidates enclose every positive arc whose additive relative
correction is at most 1/1000. An extra upper height is included when needed.
For each primitive (p,F), compare R(r,d) up to powers of two.
"""
from support import require, OUTPUT
from fractions import Fraction as Q
from pathlib import Path
import json
from block_response import lg

def strip2(x):
    n, d = (x.numerator, x.denominator)
    while n and n % 2 == 0:
        n //= 2
    while d % 2 == 0:
        d //= 2
    return (n, d)

def run():
    tested = 0
    collisions = 0
    bad = []
    for p in range(1, 33):
        for f in range(p, 3 * p + 1, 2):
            seen = {}
            for m in range(1, 33):
                r, F = (p * m, f * m)
                rho = Q(3 ** r, 2 ** F)
                h = (3 ** r).bit_length() - 1 - F
                top = lg(2 * rho * Q(1001, 1000))
                for d in range(h, top + 1):
                    if not d:
                        continue
                    R = (Q(2) ** (-d) - rho) / (rho - 1)
                    key = strip2(R)
                    tested += 1
                    if key in seen:
                        collisions += 1
                        if seen[key] != (r, d):
                            bad.append({'p': p, 'F0': f, 'first': seen[key], 'second': [r, d], 'ratio': str(R)})
                    seen[key] = (r, d)
    result = {'ratio_recipes': tested, 'repeated_classes': collisions, 'different_return_collisions': bad}
    (OUTPUT / 'return_arithmetic.json').write_text(json.dumps(result, indent=2) + '\n')
    print({'ratio_recipes': tested, 'repeated_classes': collisions, 'different_return_collisions': len(bad)}, flush=True)
if __name__ == '__main__':
    run()
