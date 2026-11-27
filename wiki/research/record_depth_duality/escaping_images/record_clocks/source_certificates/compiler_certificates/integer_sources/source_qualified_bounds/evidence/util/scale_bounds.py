"""Complete finite first test of source-sized comparison scale bounds.

Enumerate native output sources A<=2^16, and recover every native input
ancestor G>A of the polynomial endpoint. This checks all finite endpoint
comparisons with 1<=A<G<=2^16, at every available j and every start s.
No infinite-input tiling or universal coverage is asserted.
"""
from .check_support import need, output_path

def orbit(g):
    values = [g]
    while g % 8 in (0, 7):
        g = (9 * g + int(g % 8 == 7)) // 8
        values.append(g)
    return values

def predecessor(y):
    for e in (0, 1):
        if 8 * y - e > 0 and (8 * y - e) % 9 == 0:
            x = (8 * y - e) // 9
            need(x % 8 in (0, 7) and 8 * y == 9 * x + e, 'x % 8 in (0, 7) and 8 * y == 9 * x + e')
            return x
    return None

def ceil_log_r(G):
    k = 0
    a = b = 1
    while a < G * b:
        a *= 9
        b *= 8
        k += 1
    return k

def floor_log8(G):
    k = 0
    while 8 ** (k + 1) <= G:
        k += 1
    return k

def main():
    X = 2 ** 16
    counts = {'positive': 0, 'signed': 0}
    cases = {}
    for A in range(1, X):
        a = orbit(A)
        for kind in ('positive', 'signed'):
            degree = 1 if kind == 'positive' else 2
            for j in range(1, (len(a) - 1) // degree + 1):
                y = A + a[j] if degree == 1 else A - a[j] + a[2 * j]
                G = y
                s = 0
                while G is not None and G > A:
                    if G <= X:
                        g = orbit(G)
                        need(len(g) > s and g[s] == y, 'len(g) > s and g[s] == y')
                        counts[kind] += 1
                        if kind == 'signed':
                            need(s < 2 * j, 's < 2 * j')
                            k = 2 * j - s
                            D = a[k] - G
                            need(D >= 1, 'D >= 1')
                            if D == 1:
                                need((G + 1) % 8 ** s == 0, '(G + 1) % 8 ** s == 0')
                            else:
                                need((D - 1) * 9 ** s + 8 ** s <= (a[j] - A) * 8 ** s, '(D - 1) * 9 ** s + 8 ** s <= (a[j] - A) * 8 ** s')
                            need(9 ** j < 2 * (G + 2) * 8 ** j, '9 ** j < 2 * (G + 2) * 8 ** j')
                            cases.setdefault(('signed', D == 1), (A, G, j, s, D))
                        else:
                            need(9 ** s * 8 ** j < (8 ** j + 9 ** j) * 8 ** s, '9 ** s * 8 ** j < (8 ** j + 9 ** j) * 8 ** s')
                            need(9 ** j < G * 8 ** j, '9 ** j < G * 8 ** j')
                            if s <= j:
                                k = j - s
                                D = G - a[k]
                                need(D >= 2, 'D >= 2')
                                need((D - 1) * 9 ** s + 8 ** s <= A * 8 ** s, '(D - 1) * 9 ** s + 8 ** s <= A * 8 ** s')
                                cases.setdefault(('positive', s <= j, D == 1), (A, G, j, s, D))
                            else:
                                k = s - j
                                D = g[k] - A
                                need(D >= 2, 'D >= 2')
                                need((D - 1) * 9 ** j + 8 ** j <= A * 8 ** j, '(D - 1) * 9 ** j + 8 ** j <= A * 8 ** j')
                                cases.setdefault(('positive', False, False), (A, G, j, s, D))
                    G = predecessor(G)
                    s += 1
    need(all(counts.values()), 'all(counts.values())')
    need(counts == {'positive': 13414, 'signed': 4748}, 'complete source scale counts')
