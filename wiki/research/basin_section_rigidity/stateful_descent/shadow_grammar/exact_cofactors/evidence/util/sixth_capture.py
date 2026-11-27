"""Guard and affine proof checks for the exponent cylinder about -1/3.

Long packets and inverse cycle tails use their closed integer identities.
No bounded probe is substituted for a full inverse query.
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
import exact_heads as E
F = 'opooououopouopoupoopop'
H = 'UPUPPVVVUPUVUVVVUVVVV'
M = 1 << 27
R = -pow(3, -1, M) % M

def S(x):
    return (3 * x + 1) // 2 if x % 2 else 3 * x // 4 if x % 4 == 0 else (x - 2) // 4

def forward_affine(word):
    a, b = (Q(1), Q(0))
    for c in word:
        if c == 'o':
            a, b = (3 * a / 2, (3 * b + 1) / 2)
        elif c == 'u':
            a, b = (3 * a / 4, 3 * b / 4)
        else:
            a, b = (a / 4, (b - 2) / 4)
    return (a, b)

def inverse_affine(word):
    a, b = (Q(1), Q(0))
    for c in word:
        if c == 'V':
            a, b = (2 * a / 3, (2 * b - 1) / 3)
        elif c == 'U':
            a, b = (4 * a / 3, 4 * b / 3)
        else:
            a, b = (4 * a, 4 * b + 2)
    return (a, b)

def main():
    af = sum((E.AB[c][0] for c in F))
    bf = sum((E.AB[c][1] for c in F))
    ah = sum((E.AB[c][0] for c in H))
    bh = sum((E.AB[c][1] for c in H))
    if not (af, bf, ah, bh) == (16, 32, 17, 31):
        raise AssertionError('Exact mathematical check failed')
    if not E.replay(E.state(F), H) == 2:
        raise AssertionError('Exact mathematical check failed')
    A, B = forward_affine(F)
    C, D = inverse_affine(H)
    if not (A * C, C * B + D) == (Q(1, 6), Q(-5, 2)):
        raise AssertionError('Exact mathematical check failed')
    for j in range(50):
        r = R + j * M
        y = (12 * pow(9, r, 1 << 32) - 3) % (1 << 32)
        for c in F:
            if not c == ('o' if y % 2 else 'u' if y % 4 == 0 else 'p'):
                raise AssertionError('Exact mathematical check failed')
            y = S(y)
    y0 = (12 * pow(9, R, 1 << 32) - 3) % (1 << 32)
    actual = y0
    while actual % 3:
        actual += 1 << 32
    for _ in range(12):
        x = actual
        for c in F:
            x = S(x)
        for c in H:
            if c == 'P':
                x = 4 * x + 2
            elif c == 'U':
                if not x % 3 == 0:
                    raise AssertionError('Exact mathematical check failed')
                x = 4 * x // 3
            else:
                if not x % 3 == 2:
                    raise AssertionError('Exact mathematical check failed')
                x = (2 * x - 1) // 3
        if not x == (actual - 15) // 6:
            raise AssertionError('Exact mathematical check failed')
        actual += 3 * (1 << 32)
    q = 12 + (1 << 32) * ((60 - 12) * pow(1 << 32, -1, 243) % 243)
    r = R + M * ((5 - R) // 2 * pow(M // 2, -1, 9) % 9)
    if not (q % (1 << 32) == 12 and q % 243 == 60):
        raise AssertionError('Exact mathematical check failed')
    if not (r % M == R and r % 18 == 5):
        raise AssertionError('Exact mathematical check failed')
    if not (64 * q * pow(8, r, 243) - 237) % 81 == 0:
        raise AssertionError('Exact mathematical check failed')
    if not (64 * q * pow(8, r, 243) - 237) % 243 != 0:
        raise AssertionError('Exact mathematical check failed')
    if not Q(64) - Q(81, 6) == Q(101, 2):
        raise AssertionError('Exact mathematical check failed')
    print(json.dumps(dict(F=F, H=H, counts=[af, bf, ah, bh], modulus=M, r_class=R, ratio='1/6', delayed_q=q, delayed_r=r, binary_checks=50, literal_head_replays=12)), flush=True)
if __name__ == '__main__':
    main()
