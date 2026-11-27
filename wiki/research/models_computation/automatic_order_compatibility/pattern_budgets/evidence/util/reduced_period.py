"""The exact depth period need not be the unreduced affine modulus order."""
import json
from pathlib import Path
from sympy import n_order

def verify():
    rows = []
    if not (int(n_order(2, 175)) == 60 and int(n_order(2, 35)) == 12):
        raise ValueError('int(n_order(2, 175)) == 60 and int(n_order(2, 35)) == 12')
    for m in (1, 13, 25, 37, 49, 61):
        P = 1 << m
        numerator = 55 * P + 65
        if not numerator % 175 == 0:
            raise ValueError('numerator % 175 == 0')
        W = numerator // 175
        if not 0 <= W < P:
            raise ValueError('0 <= W < P')
        x, y = (W + 7 * P, W + 2 * P)
        if not x % 64 == 15:
            raise ValueError('x % 64 == 15')
        a = (81 * x + 65) // 64
        if not (a % 4 == 0 and a // 4 == y):
            raise ValueError('a % 4 == 0 and a // 4 == y')
        rows.append(dict(m=m, W=W, x=x, y=y))
    (Path(__file__).resolve().parent.parent / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(rows, indent=2) + '\n')
    print('g h h: depths 1 mod12, not a single class mod60; six exact paths pass')
if __name__ == '__main__':
    verify()
