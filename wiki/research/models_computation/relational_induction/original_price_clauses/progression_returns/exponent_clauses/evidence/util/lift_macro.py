"""Exact finite checks; infinite scope is supplied by the owning proof."""

from fractions import Fraction as F
from itertools import product
from .common import require


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def path(x, L):
    w = []
    for _ in range(L):
        w.append('O' if x & 1 else 'E')
        x = T(x)
    return (''.join(w), x)


def data(w):
    A, C, D = (1, 0, 1)
    for s in w:
        if s == 'O':
            A, C = (3 * A, 3 * C + D)
        D *= 2
    return (A, C, D)


def run():
    Fs, v = path(3**527 - 1, 3877)
    Gh, w = path(3**526 - 1, 3939)
    require(v == w == 8, 'v == w == 8')
    require(
        (Fs.count('O'), Gh.count('O')) == (1921, 1961),
        "(Fs.count('O'), Gh.count('O')) == (1921, 1961)",
    )
    A, C, D = data(Fs)
    B, H, Q = data(Gh)
    require(3**527 * A + C - A == 8 * D, '3 ** 527 * A + C - A == 8 * D')
    require(3**526 * B + H - B == 8 * Q, '3 ** 526 * B + H - B == 8 * Q')
    require(
        F(3**527 * A, D) / F(3**526 * B, Q) == F(2**62, 3**39),
        'F(3 ** 527 * A, D) / F(3 ** 526 * B, Q) == F(2 ** 62, 3 ** 39)',
    )
    rows = []
    for h, t in [(3940, 1), (3941, 1), (3942, 3), (3947, 5), (3960, 1)]:
        Delta = 243 * (1 << h) * t
        N = 527 + Delta
        require(N % 486 == 41, 'N % 486 == 41')
        require(N >= 2 * (h + 4), 'N >= 2 * (h + 4)')
        zmod = pow(3, Delta, 1 << h + 3) - 1
        require(
            zmod % (1 << h + 2) == 0 and zmod % (1 << h + 3) != 0,
            'zmod % (1 << h + 2) == 0 and zmod % (1 << h + 3) != 0',
        )
        require(
            pow(3, N, 1 << 3877) == pow(3, 527, 1 << 3877),
            'pow(3, N, 1 << 3877) == pow(3, 527, 1 << 3877)',
        )
        require(
            pow(3, N - 1, 1 << 3939) == pow(3, 526, 1 << 3939),
            'pow(3, N - 1, 1 << 3939) == pow(3, 526, 1 << 3939)',
        )
        r = h - 3940
        k, eps = divmod(r, 2)
        ax = 3**2448 * (1 << r + 62)
        ay = 3**2487 * (1 << r)
        for _ in range(k):
            require(ax % 4 == ay % 4 == 0, 'ax % 4 == ay % 4 == 0')
            ax = 3 * ax // 4
            ay = 3 * ay // 4
        for _ in range(31):
            require(ax % 4 == 0, 'ax % 4 == 0')
            ax = 3 * ax // 4
        require(
            ax == (1 << eps) * 3 ** (2479 + k), 'ax == (1 << eps) * 3 ** (2479 + k)'
        )
        require(ay == 3**8 * ax, 'ay == 3 ** 8 * ax')
        source_clock = 3877 + 3 + 2 * k + 62
        head_clock = 3939 + 3 + 2 * k
        require(
            source_clock == head_clock == 3942 + 2 * k,
            'source_clock == head_clock == 3942 + 2 * k',
        )
        require(source_clock <= h + 2, 'source_clock <= h + 2')
        rows.append(
            {
                'h': h,
                't': t,
                'k': k,
                'eps': eps,
                'post_clock': source_clock,
                'v3_x_minus_1': 2479 + k,
                'final_ratio': 3**8,
            }
        )
    toy = []
    for h, t in [(6, 1), (7, 1), (8, 3), (9, 1)]:
        Delta = (1 << h) * t
        N = 3 + Delta
        W = (3**Delta - 1) // (1 << h + 2)
        require(W % 2 == 1, 'W % 2 == 1')
        x = 3**N - 1
        y = 3 ** (N - 1) - 1
        _, x = path(x, 5)
        require(x == 8 + 243 * (1 << h - 3) * W, 'x == 8 + 243 * (1 << h - 3) * W')
        require(y == 8 + 9 * (1 << h + 2) * W, 'y == 8 + 9 * (1 << h + 2) * W')
        _, x = path(x, 3)
        _, y = path(y, 3)
        k, eps = divmod(h - 6, 2)
        for _ in range(k):
            require(x % 4 == y % 4 == 1, 'x % 4 == y % 4 == 1')
            x = T(T(x))
            y = T(T(y))
        require(
            x == 1 + 243 * (1 << eps) * 3**k * W,
            'x == 1 + 243 * (1 << eps) * 3 ** k * W',
        )
        require(
            y == 1 + 9 * (1 << eps + 5) * 3**k * W,
            'y == 1 + 9 * (1 << eps + 5) * 3 ** k * W',
        )
        toy.append({'h': h, 't': t, 'N': N, 'k': k, 'eps': eps})
    shadow = 0
    for L in range(1, 12):
        for letters in product('EO', repeat=L):
            a, c, d = data(''.join(letters))
            if (d - c) % a == 0 and (d - c) // a > 0:
                require(d > a, 'd > a')
                shadow += 1
    return {
        'literal_meeting': {
            'source_clock': 3877,
            'head_clock': 3939,
            'value': 8,
            'source_odds': 1921,
            'head_odds': 1961,
        },
        'lifts': rows,
        'toy_lifts': toy,
        'positive_shadow_words': shadow,
    }
