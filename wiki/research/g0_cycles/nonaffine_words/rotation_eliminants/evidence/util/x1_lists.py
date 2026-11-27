from rotation_tests import need
import random
from math import gcd

def C(W):
    K = len(W)
    P = 0
    c = 0
    for i, e in enumerate(W):
        c += 3 ** (K - 1 - i) * 2 ** P
        P += e
    return c

def Pj(u, v, w):
    return [2] * (u + 1) + [5] + [1] * v + [4] + [1] * (w + 3) + [2, 1]

def Qj(u, v, w):
    return [2] * u + [3] + [1] * (v + 2) + [2, 5] + [1] * w + [3, 1, 1]

def build(lst):
    U = [1, 1, 3] + sum((Pj(*x) for x in lst), []) + [2, 1, 3]
    V = [5, 1, 1] + sum((Qj(*x) for x in lst), []) + [1, 1, 2]
    return (U, V)

def chris(n0, n1):
    n = n0 + n1
    return [0 if j * n1 % n < n0 else 1 for j in range(n)]

def run():
    types = [(0, 0, 4), (0, 0, 8)]
    rows = []
    rng = random.Random(3)
    for n0 in range(1, 60):
        for n1 in range(1, 60):
            if gcd(n0, n1) != 1:
                continue
            for order in ('chris', 'shuffle'):
                sig = chris(n0, n1) if order == 'chris' else rng.sample(chris(n0, n1), n0 + n1)
                U, V = build([types[s] for s in sig])
                t, R = (len(U), sum(U))
                need((t, R) == (len(V), sum(V)), 'exact auxiliary obligation')
                H = 2 ** R - 3 ** t
                if H <= 0:
                    continue
                E = 2 ** R + 3 ** t
                G = gcd(H, C(U) + C(V))
                GE = gcd(E, C(V) - C(U))
                rows.append((order, n0, n1, t, H.bit_length(), G, GE == E))
    for order in ('chris', 'shuffle'):
        rs = [r for r in rows if r[0] == order]
        Gs = sorted(set((r[5] for r in rs)))
        print(order, 'lists with H>0:', len(rs), 'full E-cancel in all:', all((r[6] for r in rs)), 'distinct G:', len(Gs), 'max G bits:', max((g.bit_length() for g in Gs)), 'G values (first 12):', Gs[:12])
        big = [r for r in rs if r[5] > 10 ** 6][:5]
        print('  examples with G>1e6:', [(r[1], r[2], r[3], r[4], r[5].bit_length()) for r in big])
    need(len(rows) == 4002 and all((r[6] for r in rows)), 'complete paired-list domain')
    return {'completed': True}
