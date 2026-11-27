"""Exact local, closed rational, and height-31 guards for return arithmetic."""
from fractions import Fraction as F
from pathlib import Path
import runpy
from words import build_word, coords, v2


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def local_large_output():
    H = 5
    B = 2 ** H
    c = B - 1
    W = 543
    X = B * 906510847 + W
    Y = 906510847
    start_Y = Y
    total = 0
    for step in range(1, 401):
        value = 3 * W - c
        alpha = v2(value)
        total += alpha
        ex, ey = v2(3 * X + 1), v2(3 * Y + 1)
        if alpha >= H + 1:
            require((ex, ey) == (alpha + H, alpha - H), 'reversal exponents')
            X, Y = (3 * Y + 1) // 2 ** ey, (3 * X + 1) // 2 ** ex
            W = -value // 2 ** alpha
            break
        require(ex == ey == alpha, 'normal exponents')
        X, Y = (3 * X + 1) // 2 ** alpha, (3 * Y + 1) // 2 ** alpha
        W = value // 2 ** alpha
        require(X == B * Y + W, 'normal reconstruction')
    require((step, total, W, Y) == (19, 29, -1097, 1962487859), 'local witness changed')
    require(X == B * Y + W and Y > start_Y, 'local increase and reconstruction')
    mu = F(3 ** step, 2 ** total)
    require(Y == mu * start_Y + (mu * 543 + F(W, B)) / c, 'complete block formula')
    print('Local large-output block increases Y:', start_Y, Y)


def closed_rational():
    alpha = [1] * 7 + [4, 1, 4, 1, 4, 2] + [1] * 4
    reversals = {7, 9, 11}
    word, _ = build_word(alpha, reversals, 3, 1)
    C, data = coords(word, 3)
    require((data['t'], data['a'], data['D'], data['M']) ==
            (17, 27, 5077565, 263357891), 'rational guard parameters')
    require(min(data['xs']) > 19, 'rational positive phase bound')
    outputs = [C[(j + 1) % 17] for j in sorted(reversals)]
    values = [p['Y'] for p in outputs]
    at = min(range(3), key=lambda i: values[i])
    require(values[(at + 1) % 3] > values[at], 'strict successor at returned minimum')
    require(all(x.denominator > 1 for x in data['xs']), 'rational guard must be nonintegral')
    print('Closed rational guard: all source phases >19, nonintegral')


def height31():
    area = Path(__file__).resolve().parents[3]
    script = area / 'L1083_uniform_constant_height_plus_exclusion/evidence/main.py'
    namespace = runpy.run_path(str(script), run_name='height31_witness')
    require(namespace['main']() == 0, 'complete H31 recurrence replay')
    t, a, H = namespace['STEPS'], namespace['TOTAL'], namespace['HEIGHT']
    B = 2 ** H
    # These bounds give r=3^t/2^a<1/4, and the stated upper bound for Y.
    require(t % 3 == 0 and 3 ** 3 < 2 ** 5 and a - 5 * (t // 3) > 2,
            'height31 exact growth ratio')
    require(B + 4 < 3 * B * (B - 1), 'height31 ordinary phase below one')
    print('H31: Y=(r+1/B)/((B-1)(1-r))<(1+4/B)/(3(B-1))<1')


if __name__ == '__main__':
    local_large_output()
    closed_rational()
    height31()
