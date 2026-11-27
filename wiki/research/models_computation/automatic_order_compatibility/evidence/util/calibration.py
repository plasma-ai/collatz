"""Construct literal unequal-clock, equal-clock and precision-trap paths."""

from .rewrites import need


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def odd(n):
    while n % 2 == 0:
        n //= 2
    return n


def path(u, L):
    p = [u]
    for _ in range(L):
        p.append(T(p[-1]))
    return p


def check_word(u, w):
    p = path(u, len(w))
    for i, c in enumerate(w):
        need(p[i] % 2 == (1 if c == 'O' else 0), 'literal parity word')
    return p


paths = {}
for j in (0, 1):
    n = 1317690363 + 103079215104 * j
    p = 950880807 + 74384733888 * j
    paths[f'A n j={j}'] = check_word(n, 'OOEOOEOOEOEOOEOOEOOEOOEOOEOEOOOOEE')
    paths[f'A p j={j}'] = check_word(p, 'OOOEO')
    need(paths[f'A n j={j}'][-1] == paths[f'A p j={j}'][-1], 'unequal-clock meeting')
    n = 48127 + 25165824 * j
    paths[f'B n j={j}'] = check_word(n, 'OOOOOOOOOOEOOEEEOEEEO')
    paths[f'B p j={j}'] = check_word(n - 2, 'OEEOOOOOOOEOOOEOEOOEE')
    need(paths[f'B n j={j}'][-1] == paths[f'B p j={j}'][-1], 'equal-clock meeting')


def I(a, z):
    need((2**a * z - 1) % 3 == 0, 'inverse macro integral')
    return (2**a * z - 1) // 3


for M in (1, 2):
    P = 2 * 3**M
    s = 2 * P + M + 2
    mod = 3 ** (s + 3)
    z = ((3 ** (s + 2) - 1) * pow(2, -(P + 3), mod)) % mod
    if z % 2 == 0:
        z += mod
    x = I(2, z)
    y = I(P + 2, z)
    x1 = I(2, x)
    y1 = I(2, y)
    q = y1
    for _ in range(s):
        need((2 * q - 1) % 3 == 0, 'inverse odd step integral')
        q = (2 * q - 1) // 3
    need(q < x, 'paying endpoint')
    paths[f'L5267 M={M} p->z'] = path(q, s + 2 + P + 2)
    need(paths[f'L5267 M={M} p->z'][-1] == z, 'large-head continuation meets')
    paths[f'L5267 M={M} x1->z'] = path(x1, 4)
    need(paths[f'L5267 M={M} x1->z'][-1] == z, 'small-head continuation meets')
