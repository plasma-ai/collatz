'A native core family testing carry truncation and integer interval guards.'
from pathlib import Path
from require import require
OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(exist_ok=True)

from fractions import Fraction as F
from pathlib import Path
import json
import sys
from reference_checks import native_block, step

def ceil_f(v):
    return -(-v.numerator // v.denominator)

def test(m):
    h = 3 * m
    k = 2 * m
    P = 9 ** m
    x = (1 << h + 1) - 5
    s = (1 << h) - 5
    require(x.bit_length() - 1 == h, 'x.bit_length() - 1 == h')
    n = s
    ones = 0
    c = 0
    prev = {}
    for i in range(h):
        bit = n & 1
        require(bit == (1 if i % 3 in (0, 1) else 0), 'bit == (1 if i % 3 in (0, 1) else 0)')
        if bit:
            ones += 1
            c = 3 * c + (1 << i)
        n = step(n)
        if i + 1 in (h - 6, h - 3):
            prev[i + 1] = F(c, 3 ** ones)
    require(ones == k and n == P - 5, 'ones == k and n == P - 5')
    qb = F(c, P)
    require(qb == 5 * (1 - F(8, 9) ** m), 'qb == 5 * (1 - F(8, 9) ** m)')
    two = F(P, 1 << h) * (s + prev[h - 6])
    one = F(P, 1 << h) * (s + prev[h - 3])
    require(two == P - 5 - F(85, 64), 'two == P - 5 - F(85, 64)')
    require(one == P - 5 - F(5, 8), 'one == P - 5 - F(5, 8)')
    require(ceil_f(two) == P - 6 and ceil_f(one) == P - 5, 'ceil_f(two) == P - 6 and ceil_f(one) == P - 5')
    require(ceil_f(two) & 1 != n & 1, 'ceil_f(two) & 1 != n & 1')
    require(ceil_f(one) == (one + F(7, 8)).numerator // (one + F(7, 8)).denominator, 'ceil_f(one) == (one + F(7, 8)).numerator // (one + F(7, 8)).denominator')
    y, t, A, carry, _ = native_block(x)
    require(y == (3 * P - 7) // 4 and t == k + 1 and (A == h + 3), 'y == (3 * P - 7) // 4 and t == k + 1 and (A == h + 3)')
    require(y << A == 3 ** t * x + carry, 'y << A == 3 ** t * x + carry')
    wrong_z = P + ceil_f(two)
    require(wrong_z % 4 == 0 and wrong_z % 8 != 0, 'wrong_z % 4 == 0 and wrong_z % 8 != 0')
    wrong_y = wrong_z // 4
    require(y == F(3, 2) * wrong_y + F(1, 2), 'y == F(3, 2) * wrong_y + F(1, 2)')
    require(F(3 ** t, 1 << A) / F(3 ** k, 1 << h + 2) == F(3, 2), 'F(3 ** t, 1 << A) / F(3 ** k, 1 << h + 2) == F(3, 2)')
    if m >= 24:
        require(h >= 71 and 100 * k < 99 * h, 'h >= 71 and 100 * k < 99 * h')
        require(((1 << 44) + 1) * 3 ** (k + 1) > 1 << h + 45, '((1 << 44) + 1) * 3 ** (k + 1) > 1 << h + 45')
        require(3 ** t > 1 << A, '3 ** t > 1 << A')
        require((3 ** t * x).bit_length() - 1 - A >= h, '(3 ** t * x).bit_length() - 1 - A >= h')
        require(y >= x, 'y >= x')
    return dict(m=m, h=h, k=k, carry_error_two_periods=str(qb - prev[h - 6]), endpoint_error_two_periods='85/64', endpoint_error_one_period='5/8', true_t=t, true_A=A, wrong_t=k, wrong_A=h + 2, first_survivor=y >= x)
if __name__ == '__main__':
    rows = [test(m) for m in (3, 9, 24, 25, 50, 100, 1000)]
    require(3 * 9 ** 9 > 8 ** 10, '3 * 9 ** 9 > 8 ** 10')
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(rows, indent=2))
    print('PASS native core carry-truncation failure and guarded one-period repair')
