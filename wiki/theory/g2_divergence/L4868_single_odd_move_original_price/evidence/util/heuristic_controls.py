"""Exact finite checks; see the owning evidence page for scope."""

def need(condition, message):
    if not condition:
        raise ValueError(message)

from fractions import Fraction as F

def T(x, c=1, k=3):
    return x // 2 if x % 2 == 0 else (k * x + c) // 2

def coeff(w):
    a = 1
    c = 0
    for i, e in enumerate(w):
        if e == '1':
            a *= 3
            c = 3 * c + 2 ** i
    return (a, c, 2 ** len(w))

def word(x, L):
    w = ''
    for _ in range(L):
        w += str(x % 2)
        x = T(x)
    return (w, x)
out = {}
need(word(5, 3) == ('100', 2) and word(4, 3) == ('001', 2), "exact obligation: word(5, 3) == ('100', 2) and word(4, 3) == ('001', 2)")
out['same_length_weight_integer_edit'] = {'n': 5, 'm': 4, 'n_word': '100', 'm_word': '001', 'common_future': 2}
rows = []
for q in (1, 2, 3, 10, 50, 100):
    x = 2 ** (3 * q) - 5
    y = x - 2
    need(x > y > 0, 'exact obligation: x > y > 0')
    wx, ex = word(x, 3 * q)
    wy, ey = word(y, 3 * q)
    need(wx == '110' * q and wy == '101' * q and (ex - ey == 2), "exact obligation: wx == '110' * q and wy == '101' * q and (ex - ey == 2)")
    need(ex == 9 ** q - 5 and ey == 9 ** q - 7, 'exact obligation: ex == 9 ** q - 5 and ey == 9 ** q - 7')
    a = 1
    d = 1
    for e in wx:
        a *= 3 ** int(e)
        d *= 2
        need(a >= d, 'exact obligation: a >= d')
    rows.append({'q': q, 'x': x, 'y': y, 'endpoint_x': ex, 'endpoint_y': ey})
out['calm_nondecoupling_cylinders'] = rows
found = []
for n in range(3, 100002, 2):
    x = n
    a = 1
    d = 1
    floor = True
    w = ''
    for t in range(1, 2000):
        e = x % 2
        w += str(e)
        a *= 3 ** e
        d *= 2
        x = T(x)
        floor = floor and x >= n
        if a < d:
            if floor:
                found.append({'n': n, 't': t, 'x': x, 'a': a, 'd': d, 'word': w})
            break
        if x < n:
            break
    if len(found) >= 5:
        break
out['coefficient_floor_is_stronger'] = found
for n in (27, 23547):
    x = T(n)
    y = (n - 1) // 2
    a = 1
    b = F(2)
    rows = []
    for j in range(300):
        need(F(x) == F(3) ** a * y + b, 'exact obligation: F(x) == F(3) ** a * y + b')
        if x == y:
            rows.append({'x_clock': j + 1, 'y_clock': j, 'value': x, 'a': a, 'b': str(b)})
            break
        ex = x % 2
        ey = y % 2
        na = a + ex - ey
        b = (3 ** ex * b + ex - F(3) ** na * ey) / 2
        a = na
        x = T(x)
        y = T(y)
    out[f'point_merger_{n}'] = rows
need([T(v, -1) for v in (5, 7, 10)] == [7, 10, 5], 'exact obligation: [T(v, -1) for v in (5, 7, 10)] == [7, 10, 5]')
out['minus_control'] = [5, 7, 10]
need(F(1, 3) + F(2, 9) == F(5, 9), 'exact obligation: F(1, 3) + F(2, 9) == F(5, 9)')
need(F(5, 9) / (1 - F(8, 9)) == 5, 'exact obligation: F(5, 9) / (1 - F(8, 9)) == 5')
out['calm_periodic_real_sum'] = 5
need(out['point_merger_27'] == [{'x_clock': 69, 'y_clock': 68, 'value': 2,
                              'a': 8, 'b': '-13120'}],
     'point merger occurs before a formal identity state')
need(not out['point_merger_23547'], 'opposite terminal phases at fixed offset')
