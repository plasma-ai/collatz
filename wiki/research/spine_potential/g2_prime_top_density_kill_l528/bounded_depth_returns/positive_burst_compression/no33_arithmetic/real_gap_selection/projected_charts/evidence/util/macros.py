"""Literal block maps and complete affine forms on positive finite prefixes."""

from fractions import Fraction
import math
from flint import fmpz_mat, fmpz_poly
from algebra import require
from common import val

FAMILIES = {'GE3': ('110', '101'), 'GE11': ('11110111000', '11110110100')}


def block(bits, p):
    A, c, Q = (1, 0, 1)
    for b in bits:
        if b == '1':
            A, c = (p * A, p * c + Q)
        Q *= 2
    return (A, c, Q)


def finite(name, p, m):
    blocks = FAMILIES[name]
    h = len(blocks[0])
    s = [j.bit_count() % 2 for j in range(3 * m)]
    P, _, Q = block(blocks[0], p)
    D = P - Q
    ee = [(p - 2) * block(b, p)[1] + Q - P for b in blocks]
    e0, change = (ee[0], ee[1] - ee[0])
    C = D + 2 * max(map(abs, ee))
    parity = ''.join((blocks[j] for j in s))
    PP, cc, QQ = block(parity, p)
    x = -cc * pow(PP, -1, QQ) % QQ + QQ
    zeta = (p - 2) * x + 1
    xx = x
    for b in parity:
        require(xx % 2 == int(b), 'xx % 2 == int(b)')
        xx = (p * xx + 1) // 2 if b == '1' else xx // 2
        require(xx > 0, 'xx > 0')
    width = 2 * m + 1
    A = fmpz_mat([[s[i + r] - s[i] for i in range(width)] for r in range(1, m)])
    L, U = A.transpose().lll(transform=True)
    K = fmpz_mat(
        [
            U.tolist()[i]
            for i in range(U.nrows())
            if not any((L[i, j] for j in range(L.ncols())))
        ]
    ).lll()
    gamma = min(K.tolist(), key=lambda rr: sum((abs(int(x)) for x in rr)))
    gamma = list(map(int, gamma))
    while gamma[-1] == 0:
        gamma.pop()
    degree = len(gamma) - 1
    length = m
    t = sum((gamma[i] * s[i] for i in range(degree + 1)))
    require(
        all(
            (
                sum((gamma[i] * s[i + r] for i in range(degree + 1))) == t
                for r in range(length)
            )
        ),
        'all((sum((gamma[i] * s[i + r] for i in range(degree + 1))) == t for r in range(length)))',
    )
    require(max(map(abs, gamma)) <= 2 * m + 1, 'max(map(abs, gamma)) <= 2 * m + 1')
    initial = list(gamma)
    while sum((gamma[i] * P**i * Q ** (degree - i) for i in range(degree + 1))) == 0:
        quotient, rem = divmod(fmpz_poly(gamma), fmpz_poly([-P, Q]))
        require(not rem, 'not rem')
        gamma = list(map(int, quotient))
        degree -= 1
        length += 1
        t = sum((gamma[i] * s[i] for i in range(degree + 1)))
        require(
            all(
                (
                    sum((gamma[i] * s[i + r] for i in range(degree + 1))) == t
                    for r in range(length)
                )
            ),
            'all((sum((gamma[i] * s[i + r] for i in range(degree + 1))) == t for r in range(length)))',
        )
    E = [0]
    for i in range(degree):
        E.append(P * E[-1] + ee[s[i]] * Q**i)
    kap = e0 * sum(gamma) + change * t
    AA = D * sum((gamma[i] * P**i * Q ** (degree - i) for i in range(degree + 1)))
    BB = (
        D * sum((gamma[i] * E[i] * Q ** (degree - i) for i in range(degree + 1)))
        + kap * Q**degree
    )
    require(AA != 0, 'AA != 0')
    H = sum((abs(gamma[i]) * Fraction(P, Q) ** i for i in range(degree + 1)))
    require(
        abs(AA) + abs(BB) <= C * Q**degree * H,
        'abs(AA) + abs(BB) <= C * Q ** degree * H',
    )
    value = AA * zeta + BB
    require(value % Q ** (degree + length) == 0, 'value % Q ** (degree + length) == 0')
    gg = math.gcd(AA, BB)
    prec = h * (degree + length) - val(gg, 2)
    aa, bb = (AA // gg, BB // gg)
    lower = h * length - math.log2(float(H)) - math.log2(C)
    margin = prec - math.log2(abs(aa) + abs(bb))
    require(
        Fraction(2) ** prec * C * H >= Q**length * (abs(aa) + abs(bb)),
        'Exact primitive height and precision bound',
    )
    return dict(
        name=name,
        p=p,
        m=m,
        degree=degree,
        length=length,
        source_bits=x.bit_length(),
        source_nonzero=AA != 0,
        value_nonzero=value != 0,
        guaranteed_margin=margin,
        lower_bound=lower,
        initial_gamma=initial,
    )
