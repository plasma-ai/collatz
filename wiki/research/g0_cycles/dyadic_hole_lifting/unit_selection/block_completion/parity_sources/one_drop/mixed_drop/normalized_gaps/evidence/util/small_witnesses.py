"""Small exact witnesses for the binary-forcing and mixed-type arguments."""
from support import require, OUTPUT
from fractions import Fraction as F
from pathlib import Path
import json

def val2(x):
    n, d = (x.numerator, x.denominator)
    s = 0
    while n and n % 2 == 0:
        n //= 2
        s += 1
    while d % 2 == 0:
        d //= 2
        s -= 1
    return s

def run():
    gamma = (1, 1, -2)
    x = (F(1), F(7), F(11))
    T = sum((c * y for c, y in zip(gamma, x)))
    require(T == -14 and val2(T) == 1, 'small_witnesses: T == -14 and val2(T) == 1')
    require([val2(3 * y + 1) for y in x] == [2, 1, 1], 'small_witnesses: [val2(3 * y + 1) for y in x] == [2, 1, 1]')
    small = []
    for start in (F(1), F(5, 3), F(3), F(5)):
        y = start
        path = []
        for _ in range(4):
            e = val2(3 * y + 1)
            path.append({'x': str(y), 'exponent': e})
            if e not in (1, 3):
                break
            y = (3 * y + 1) / 2 ** e
        require(path[-1]['exponent'] not in (1, 3), "small_witnesses: path[-1]['exponent'] not in (1, 3)")
        small.append({'start': str(start), 'path': path})
    b3 = F(19, 8)
    barycenters = [2 ** d * b3 / (2 ** d - 1) for d in (1, 2)]
    require(all((val2(y) < 0 for y in barycenters)), 'small_witnesses: all((val2(y) < 0 for y in barycenters))')
    result = {'insufficient_binary_digit': {'gamma': gamma, 'states': list(map(str, x)), 'T': str(T), 'valuation': val2(T), 'next_exponents': [2, 1, 1]}, 'mixed_exception_paths': small, 'nonliteral_barycenters': [str(y) for y in barycenters]}
    (OUTPUT / 'small_witnesses.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
if __name__ == '__main__':
    run()
