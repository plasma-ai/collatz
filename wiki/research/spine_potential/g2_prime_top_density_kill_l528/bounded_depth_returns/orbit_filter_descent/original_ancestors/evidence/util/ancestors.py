"""Original-price inverse tails and literal positive guard witnesses."""

from fractions import Fraction as F
from .exact import T, trace, order, psi, carry, require


def normal_form(t, V):
    require(bool(V) and V[0] == '0', 'tail starts even')
    U = ('110' * (t // 3 + 1))[:t]
    O, _ = carry(U)
    v, c = carry(V)
    l = len(V)
    b = -trace(-5, t)[0]
    H = 3**v - c - 2**l * b
    require(H < 0 and H % 2 and H % 3**O == 0, 'original attachment divisibility')
    J = H // 3**O
    P, Q = 2**l, 2**t
    r = max(1, v - O)
    while Q * 3**r <= 4 * P:
        r += 1
    d = r + O - v
    B = 5 * P + Q * J
    modulus = 3**r
    residue = -B * pow(P, -1, modulus) % modulus
    threshold = max(
        F((Q * modulus if d == 0 else 0) - B, P),
        F(4 * B - Q * modulus, Q * modulus - 4 * P),
    )
    return dict(
        t=t,
        V=V,
        U=U,
        O=O,
        v=v,
        P=P,
        Q=Q,
        r=r,
        B=B,
        d=d,
        H=H,
        J=J,
        modulus=modulus,
        residue=residue,
        threshold=threshold,
    )


def construct(n, f):
    require(n > max(0, f['threshold']) and order(n)[1] == 2, 'original threshold')
    require(n % 2 ** f['t'] == -5 % 2 ** f['t'], 'original binary prefix')
    numerator = f['P'] * n + f['B']
    denominator = f['Q'] * f['modulus']
    require(numerator % denominator == 0, 'ordinary inverse source')
    W = numerator // denominator
    z = 2 ** f['d'] * W - 1
    source_word = '1' * f['d'] + f['V']
    end_in, input_word, _ = trace(n, f['t'])
    end_out, output_word, _ = trace(z, len(source_word))
    require(z > 0 and W > 0 and W % 2, 'positive odd core')
    require(input_word == f['U'] and output_word == source_word, 'both literal words')
    require(end_in == end_out, 'common future')
    require(order(z) == (W, f['d']) and W < order(n)[0], 'original source price')
    return z


def crt_source(f):
    dyadic = 2 ** max(3, f['t'])
    modulus, a = f['modulus'], f['residue']
    n = a + modulus * ((-5 - a) * pow(modulus, -1, dyadic) % dyadic)
    stride = modulus * dyadic
    threshold = max(0, f['threshold'])
    if n <= threshold:
        n += (int((threshold - n) // stride) + 1) * stride
    return n


def families():
    specs = [
        (507, 7, '0011101100000000', 15231, 3),
        (134217723, 4, '0010100011100', 1005497567, 9),
    ]
    expected_controls = [
        [(8681, 106), (17732, 2479)],
        [(226492406, 25165823), (4682212917083, 209715193)],
    ]
    for (n, t, V, expected, exponent), controls in zip(specs, expected_controls):
        f = normal_form(t, V)
        z = construct(n, f)
        require(z == expected and f['r'] == 7, 'fixed original-source witness')
        period = 486
        classes = [
            j
            for j in range(1, period, 2)
            if (f['P'] * (pow(8, j, 2187) - 5) + f['B']) % 2187 == 0
        ]
        require(classes == [exponent], 'exact exponent residue class')
        require(
            pow(8, period, 2187) == 1
            and pow(8, period // 3, 2187) != 1
            and pow(8, period // 2, 2187) != 1,
            'multiplicative order',
        )
        for (q, c), want in zip([(3, -1), (5, 1)], controls):
            got = (trace(z, f['d'] + len(V), q, c)[0], trace(n, t, q, c)[0])
            require(got == want and got[0] != got[1], 'native guard control')
    # Infinite cycle formulas: symbolic proofs are on the research page.
    require(trace(-17, 11)[:2] == (-17, '11110111000'), 'negative 17-cycle')
    direct = attached = 0
    for n in range(1, 150000):
        u, d = order(n)
        if d in (2, 3, 4) and (n + 17) % 2187 == 0:
            z = (2048 * n - 2363) // 2187
            require(
                z > 0 and trace(z, 11)[:2] == (n, '11110111000'), 'direct cycle guard'
            )
            require(order(z)[1] == 4 and order(z)[0] < u, 'direct original price')
            direct += 1
        if d == 2 and (n + 6) % 729 == 0:
            z = (2048 * n - 105) // 729
            require(z > 0 and trace(z, 12)[:2] == (T(n), '111101110000'), 'C17 guard')
            require(
                order(z) == ((128 * n + 39) // 729, 4) and order(z)[0] < u, 'C17 price'
            )
            attached += 1
    require(direct > 0 and attached > 0, 'nonempty cycle tests')
    require(
        [j for j in range(1, 162, 2) if (pow(8, j, 729) + 1) % 729 == 0] == [81],
        'C17 exponent residue',
    )
    for n, z, L, t, controls in [
        (723, 2031, 12, 1, [(40, 1084), (62, 1808)]),
        (3819, 16095, 14, 4, [(2147, 716), (383749, 5968)]),
    ]:
        require(
            trace(z, L)[0] == trace(n, t)[0] and order(z) < order(n),
            'cycle-derived fixture',
        )
        for (q, c), want in zip([(3, -1), (5, 1)], controls):
            require(
                (trace(z, L, q, c)[0], trace(n, t, q, c)[0]) == want,
                'cycle-derived control',
            )
    tested = 0
    for n in range(11, 2000000, 16):
        if (32 * n + 21) % 243:
            continue
        W = (32 * n + 21) // 243
        z = 32 * W - 1
        require(order(z) == (W, 5) and W < order(n)[0], 'C29 original price')
        require(
            trace(z, 14)[:2] == (trace(n, 4)[0], '11111001001100'), 'C29 literal word'
        )
        tested += 1
    require(tested == 514, 'C29 finite range')
    require(
        [j for j in range(1, 54, 2) if (32 * pow(8, j, 243) - 139) % 243 == 0] == [29],
        'C29 exponent residue',
    )
    for N in range(3, 20, 2):
        n = 8**N - 5
        require(
            all(psi(x) >= order(n) for x in trace(n, 3 * N)[2]),
            'full shadow-window forward floor',
        )


def finite_repairs():
    n, z = 32763, 15497215
    word = '1' * 11 + '00100100010011001101000010000'
    require(trace(z, 40)[:2] == (T(n), word), 'N5 literal repair')
    require(order(z) == (7567, 11) and order(n) == (8191, 2), 'N5 original price')
    f = normal_form(7, '000100000010010101001100')
    require(
        f['r'] == 12 and f['d'] == 10 and f['threshold'] == 3, 'mixed-point threshold'
    )
    W = (3 * f['P'] + f['B']) // (f['Q'] * f['modulus'])
    z = 2 ** f['d'] * W - 1
    require(
        W == 1 and z == 1023 and order(z) > order(3), 'finite-support price failure'
    )
    require(trace(3, 7)[1] != f['U'], 'finite-support binary failure')


def single_burst():
    total = F(0)
    last_r = None
    bound = F(1, 9) / (1 - F(1, 3**11))
    require(bound == F(19683, 177146) and bound < 1, 'infinite union bound')
    for j in range(12):
        l = 4 + 18 * j
        p = 2 ** (l - 1)
        B = (p + 1) // 3
        require(3 * B == p + 1, 'single burst carry')
        r = 0
        while 3**r <= 4 * p:
            r += 1
        if last_r is not None:
            require(r - last_r >= 11, 'ternary depth growth')
        last_r = r
        modulus = 3**r
        residue = -B * pow(p, -1, modulus) % modulus
        require(residue % 9 == 3, 'single burst target cylinder')
        n = residue + modulus * ((3 - residue) * pow(modulus, -1, 8) % 8)
        W = (p * n + B) // modulus
        d = r + 1
        z = 2**d * W - 1
        word = '1' * d + '0' * l
        require(z > 0 and order(z) == (W, d) and W < order(n)[0], 'single burst price')
        require(trace(z, len(word))[:2] == (T(n), word), 'single burst literal word')
        total += F(1, 3 ** (r - 2))
        require(total < bound, 'finite union below infinite bound')
        if j == 0:
            require(
                (n, W, z, len(word)) == (435, 43, 1375, 9), 'first single burst witness'
            )
    require(
        [l for l in range(1, 37) if (10 * pow(2, l - 1, 27) + 1) % 27 == 0] == [4, 22],
        'single burst congruence classes',
    )
    require(
        pow(2, 18, 27) == 1 and pow(2, 9, 27) != 1 and pow(2, 6, 27) != 1,
        'order modulo 27',
    )
