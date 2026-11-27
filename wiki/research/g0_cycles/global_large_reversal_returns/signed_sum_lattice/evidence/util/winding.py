"""Fixed-return winding and one-vertex lattice controls."""

from fractions import Fraction as F
from math import gcd
from checking import require


def rho(word):
    R, q = (0, 1)
    for e in word:
        R = 3 * R + q
        q <<= e
    return R


def apply_word(U, word, c, flip=()):
    for i, e in enumerate(word):
        v = 3 * U - c
        require(
            v and (v & -v).bit_length() - 1 == e, 'v and (v & -v).bit_length() - 1 == e'
        )
        U = v >> e
        if i in flip:
            U = -U
    return U


def scalar_cycle(gains, offset):
    slope, add = (F(1), F(0))
    for g in gains:
        slope, add = (g * slope, g * add + offset)
    require(slope < 1, 'slope < 1')
    start = add / (1 - slope)
    vals = []
    x = start
    for g in gains:
        vals.append(x)
        x = g * x + offset
    require(x == start, 'x == start')
    return vals


def control59():
    H, B, c, h, d = (2, 4, 3, 5, 59)
    u, v = (57, -93)
    prefix = [1, 1]
    winding = [3, 2, 1, 1, 2, 5, 1, 1, 4, 7, 1]
    require(apply_word(u, prefix, d * c) == v, 'apply_word(u, prefix, d * c) == v')
    require(apply_word(v, winding, d * c) == v, 'apply_word(v, winding, d * c) == v')
    require(
        apply_word(v, [3], d * c, flip=(0,)) == u,
        'apply_word(v, [3], d * c, flip=(0,)) == u',
    )
    alpha = F(3 ** len(winding), 1 << sum(winding))
    beta = F(27, 32)
    require(alpha == F(177147, 268435456), 'alpha == F(177147, 268435456)')
    require(0 < alpha < 1 and 0 < beta < 1, '0 < alpha < 1 and 0 < beta < 1')
    Tmax = F(2 * u, 1) / (1 - beta)
    lattice = lambda y: F(2 * B * (c * y + u), h)
    candidates = [
        (y, lattice(y)) for y in range(1, 135, 2) if 2 * u < lattice(y) <= Tmax
    ]
    require(
        len(candidates) == 65 and candidates[0][0] == 5 and (candidates[-1][0] == 133),
        'len(candidates) == 65 and candidates[0][0] == 5 and (candidates[-1][0] == 133)',
    )
    require(
        beta * alpha * Tmax + 2 * u < candidates[0][1],
        'beta * alpha * Tmax + 2 * u < candidates[0][1]',
    )
    edges = []
    for y, T in candidates:
        target = beta * T + 2 * u
        yn = F(target * h / (2 * B) - u, c)
        if yn.denominator == 1 and yn.numerator % 2 and (5 <= yn <= 133):
            edges.append((y, int(yn)))
    fixed = F(665, 32 - 27)
    require(
        fixed == 133 and (133, 133) in edges, 'fixed == 133 and (133, 133) in edges'
    )
    require(lattice(133) == Tmax == F(3648, 5), 'lattice(133) == Tmax == F(3648, 5)')
    tests = [(0,), (1,), (2,), (0, 1, 0), (1, 0, 2, 0, 0), (3, 1, 0, 2, 1, 0, 0)]
    for ms in tests:
        Ts = scalar_cycle([beta * alpha**m for m in ms], 2 * u)
        ys = [F(T * h / (2 * B) - u, c) for T in Ts]
        xs = [B * y + u for y in ys]
        require(
            all((x > y > 0 for x, y in zip(xs, ys))),
            'all((x > y > 0 for x, y in zip(xs, ys)))',
        )
        integral = all((y.denominator == 1 for y in ys))
        require(
            integral == all((m == 0 for m in ms)),
            'integral == all((m == 0 for m in ms))',
        )
        for i, m in enumerate(ms):
            word = prefix + winding * m + [3]
            require(
                apply_word(u, word, d * c, flip=(len(word) - 1,)) == u,
                'apply_word(u, word, d * c, flip=(len(word) - 1,)) == u',
            )
            require(
                F(3 ** len(word), 1 << sum(word)) == beta * alpha**m,
                'F(3 ** len(word), 1 << sum(word)) == beta * alpha ** m',
            )
    odd_return = [3, 1, 1]
    Q, N = (32, 27)
    R = d * rho(odd_return)
    A0 = c * R + (Q - N) * v
    require((R, A0) == (2891, 8208), '(R, A0) == (2891, 8208)')
    divisor = h * A0
    require(divisor == 41040, 'divisor == 41040')
    for m in range(5):
        q, n = (1 << 28, 3**11)
        D = Q * q**m - N * n**m
        sigma = F(A0 * q**m, D * c) - F(v, c)
        S = h * sigma
        if S.denominator == 1:
            require(divisor % D == 0, 'divisor % D == 0')
        require((S.denominator == 1) == (m == 0), '(S.denominator == 1) == (m == 0)')
        if m:
            require(D > divisor, 'D > divisor')
    require(
        Q * q - N * n == 8585151623 > divisor, 'Q * q - N * n == 8585151623 > divisor'
    )


def height31():
    H = 31
    B = 1 << H
    t0, a0 = (11545611, 23091106)
    tc, ac = (23091222, 46185374)
    s, r = divmod(t0, 5)
    require(3**5 < 2**8 and 3 < 4, '3 ** 5 < 2 ** 8 and 3 < 4')
    exp_bound = 8 * s + 2 * r
    require(exp_bound < a0 - 1, 'exp_bound < a0 - 1')
    require(ac > 2 * tc, 'ac > 2 * tc')
    require(2 * B * B > 4 * (B + 1), '2 * B * B > 4 * (B + 1)')
    require(a0 > H + 2, 'a0 > H + 2')


def signed_local_edges():
    H, B, c, h = (3, 8, 7, 9)
    for X, Y, e, XP, YP in [(213, 35, 4, 53, 5), (213, 23, 4, 35, 5)]:
        U = X - B * Y
        UP = XP - B * YP
        T = F(2 * B * (X - Y), h)
        TP = F(2 * B * (XP - YP), h)
        require(3 * X + 1 == (1 << e + H) * YP, '3 * X + 1 == (1 << e + H) * YP')
        require(3 * Y + 1 == (1 << e - H) * XP, '3 * Y + 1 == (1 << e - H) * XP')
        require(TP == F(3, 1 << e) * T + 2 * UP, 'TP == F(3, 1 << e) * T + 2 * UP')
    for M, d, X, Y in [(3, -1, 17, 5), (5, 1, 17, 13), (3, 1, -5, -17)]:
        B = 2
        h = 3
        e = 1
        ax, ay = (M * X + d, M * Y + d)
        require((ax & -ax).bit_length() - 1 == e, '(ax & -ax).bit_length() - 1 == e')
        require((ay & -ay).bit_length() - 1 == e, '(ay & -ay).bit_length() - 1 == e')
        XP, YP = (ax >> e, ay >> e)
        T = F(2 * B * (X - Y), h)
        TP = F(2 * B * (XP - YP), h)
        require(TP == F(M, 1 << e) * T, 'TP == F(M, 1 << e) * T')
    from local_cost import numerator

    for M, d, start in [
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, 1, 13),
        (5, 1, 17),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
        (3, 59, 133),
    ]:
        z = start
        seen = set()
        word = []
        while z not in seen:
            seen.add(z)
            num = M * z + d
            e = (num & -num).bit_length() - 1
            word.append(e)
            z = num >> e
        require(z == start, 'z == start')
        D = (1 << sum(word)) - M ** len(word)
        require(
            F(d * numerator(word, M), D) == start,
            'F(d * numerator(word, M), D) == start',
        )
        primitive_gcd = gcd(len(word), sum(word))
        require(
            primitive_gcd == (2 if d == 59 else 1),
            'primitive_gcd == (2 if d == 59 else 1)',
        )
