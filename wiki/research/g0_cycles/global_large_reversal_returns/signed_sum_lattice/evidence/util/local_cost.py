"""Local integer counterexamples and short exact height-31 certificate."""

from fractions import Fraction as F
from math import prod
from checking import require


def v2(n):
    require(n, 'n')
    return (n & -n).bit_length() - 1


def numerator(word, multiplier=3):
    r, q = (0, 1)
    for e in word:
        r = multiplier * r + q
        q <<= e
    return r


def local_witness(row):
    H, w, u, v, power = (row[k] for k in ('H', 'word', 'u', 'v', 'power'))
    B = 1 << H
    c = B - 1
    n = len(w)
    A = sum(w)
    N = 3**n
    q = 1 << A
    R = numerator(w)
    require(N * u + q * v == c * R, 'N * u + q * v == c * R')
    z = u
    for i, e in enumerate(w):
        z = 3 * z - c
        require(v2(z) == e, 'v2(z) == e')
        z >>= e
        if i == len(w) - 1:
            z = -z
    require(z == v, 'z == v')
    L = prod(((1 << e) - 1 for e in w if e >= 3))
    Q = (1 << w.count(1)) * 3 ** sum((e >= 3 for e in w))
    require(L * u**power < Q * v**power, 'L * u ** power < Q * v ** power')
    T = 1 << A - H
    base = v + B
    residue = R * pow(T, -1, N) % N
    zz = (residue - base) * pow(2 * B, -1, N) % N
    xp = base + 2 * B * zz
    while T * xp <= R:
        xp += 2 * B * N
    Y = (T * xp - R) // N
    X = B * Y + u
    while Y % 3 == 0 or X % 3 == 0 or X >= B * B * Y:
        xp += 2 * B * N
        Y = (T * xp - R) // N
        X = B * Y + u
    X0, Y0 = (X, Y)
    require(
        0 < Y < X < B * B * Y and X % 2 == Y % 2 == 1 and X % 3 and Y % 3,
        '0 < Y < X < B * B * Y and X % 2 == Y % 2 == 1 and X % 3 and Y % 3',
    )
    for i, e in enumerate(w):
        if i == len(w) - 1:
            nx, ny = (3 * Y + 1, 3 * X + 1)
            require(
                v2(nx) == e - H and v2(ny) == e + H,
                'v2(nx) == e - H and v2(ny) == e + H',
            )
            X, Y = (nx >> e - H, ny >> e + H)
        else:
            nx, ny = (3 * X + 1, 3 * Y + 1)
            require(v2(nx) == v2(ny) == e, 'v2(nx) == v2(ny) == e')
            X, Y = (nx >> e, ny >> e)
        require(
            0 < Y < X < B * B * Y and X % 2 == Y % 2 == 1 and X % 3 and Y % 3,
            '0 < Y < X < B * B * Y and X % 2 == Y % 2 == 1 and X % 3 and Y % 3',
        )
    require(
        X == xp and Y == (xp - v) // B and (X - B * Y == v),
        'X == xp and Y == (xp - v) // B and (X - B * Y == v)',
    )
    require(Y < Y0, 'the open ordinary lift decreases its smaller value')


def height31():
    H = 31
    c = (1 << H) - 1
    z = 1
    b = 0
    for j in range(2435):
        y = 3 * z - c
        e = v2(y)
        require(e <= 31, 'e <= 31')
        z = y >> e
        b += e >= 3
    require((z, b) == (-1975826921, 581), '(z, b) == (-1975826921, 581)')
    pass_t, pass_a = (11545611, 23091106)
    winding_t, winding_a = (23091222, 46185374)
    require(7**5 > 2 * 6**5, '7 ** 5 > 2 * 6 ** 5')
    require(5 * (pass_a - 2 * pass_t) + b == 1, '5 * (pass_a - 2 * pass_t) + b == 1')
    require(winding_a - 2 * winding_t == 2930, 'winding_a - 2 * winding_t == 2930')


def congruence_control():
    H = 3
    B = 8
    c = 7
    w = [1, 1, 1, 1, 4]
    N = 3 ** len(w)
    q = 1 << sum(w)
    R = numerator(w)
    U = F(c * R, q + N)
    sigma = F(R, q - N)
    require(
        U == F(1477, 499) and sigma == F(211, 13),
        'U == F(1477, 499) and sigma == F(211, 13)',
    )
    current = U
    P = 2**20 * 3**7
    for i, e in enumerate(w):
        nxt = (3 * current - c) / (1 << e)
        if i == len(w) - 1:
            nxt = -nxt
        modulus = P * (1 << e + 1)
        lift = current.numerator * pow(current.denominator, -1, modulus) % modulus
        require(v2(3 * lift - c) == e, 'v2(3 * lift - c) == e')
        lift_next = 3 * lift - c >> e
        if i == len(w) - 1:
            lift_next = -lift_next
        target = nxt.numerator * pow(nxt.denominator, -1, P) % P
        require(lift_next % P == target, 'lift_next % P == target')
        current = nxt
    require(current == U, 'current == U')
    require(F(15, 48) < 1, 'F(15, 48) < 1')
