"""Finite transfer guards on three rational witnesses and the L1077 family."""
from math import gcd
from util.affine import rho, delta, rot, transfer, segment_change
from tools import Checker
checker = Checker(quiet=True)

def need(condition, label):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)

def literal(v, d0, d1):
    t = len(v)
    return [x + ds[i + 1] - ds[i] + (1 - 2 * b if i == t - 1 else 0) for b, ds in enumerate((d0, d1)) for i, x in enumerate(v)]
W1016 = [2, 1, 2, 1, 2, 1, 4, 2, 1, 3, 1, 1, 1, 1, 1, 1, 1, 2, 3, 1]
W915 = literal([1, 2, 2, 1, 2, 2, 1, 2, 2], [0, 2, 1, 0, 1, 0, 0, 0, 1, 0], [0, 2, 1, 2, 2, 1, 0, 0, 0, 0])
W2337 = literal([1, 2, 1, 2, 2, 1, 1, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 1, 2, 2, 1, 2, 2], [0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0], [0, 1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1, 1, 2, 2, 1, 0, 0, 0, 0])

def primitive(w):
    K = len(w)
    return all((tuple(w) != rot(w, d) for d in range(1, K) if K % d == 0))

def fold_numerators(w):
    """g=2 cyclotomic split of an even word: D | N_1 = rho(P)+2^h rho(Q) and
    M | N_2 = rho(P)-2^h rho(Q) whenever DM | rho(w) (h = sum P - a)."""
    t = len(w) // 2
    P, Qw = (w[:t], w[t:])
    a2 = sum(w)
    need(a2 % 2 == 0, 'a2 % 2 == 0')
    a = a2 // 2
    h = sum(P) - a
    D, M = (2 ** a - 3 ** t, 2 ** a + 3 ** t)
    need(rho(w) == 3 ** t * rho(P) + 2 ** (a + h) * rho(Qw), 'rho(w) == 3 ** t * rho(P) + 2 ** (a + h) * rho(Qw)')
    if h >= 0:
        N1 = rho(P) + 2 ** h * rho(Qw)
        N2 = rho(P) - 2 ** h * rho(Qw)
    else:
        N1 = 2 ** (-h) * rho(P) + rho(Qw)
        N2 = 2 ** (-h) * rho(P) - rho(Qw)
    return (t, a, h, D, M, N1, N2)

def report(name, w):
    w = tuple(w)
    K, A = (len(w), sum(w))
    Dl = delta(w)
    t, a, h, D, M, N1, N2 = fold_numerators(w)
    need(min(w) >= 1 and primitive(w), 'positive primitive control word')
    need((t, a) == {20: (10, 16), 18: (9, 15), 46: (23, 37)}[K],
         'declared half-cell totals')
    need(D * M == Dl, 'D * M == Dl')
    R = rho(w)
    gD, gM = (gcd(R, D), gcd(R, M))
    need(gD < D and gM == M, 'source is M-integral and D-nonintegral')
    print(f'{name}: K={K}, A={A}, primitive={primitive(w)}, half height h={h}, D={D}, M={M}')
    print(f'   gcd(rho,D)={gD}, gcd(rho,M)={gM}; sum-loop N1 mod D = {N1 % D}, difference-loop N2 mod M = {N2 % M}')
    need((R % D == 0) == (N1 % D == 0) and (R % M == 0) == (N2 % M == 0), '(R % D == 0) == (N1 % D == 0) and (R % M == 0) == (N2 % M == 0)')
    best = []
    stats = {'D': 0, 'M': 0, 'both': 0, 'total': 0}
    maxg = 1
    for i in range(K):
        for j in range(K):
            if i == j or w[j] < 2:
                continue
            wp = transfer(w, i, j)
            Rp = rho(wp)
            need(Rp - R == segment_change(w, i, j), 'Rp - R == segment_change(w, i, j)')
            stats['total'] += 1
            dD, dM = (Rp % D == 0, Rp % M == 0)
            stats['D'] += dD
            stats['M'] += dM
            stats['both'] += dD and dM
            g = gcd(Rp, Dl)
            if g > maxg:
                maxg, best = (g, [(i, j)])
            elif g == maxg:
                best.append((i, j))
    print(f"   one-unit transfers: {stats}; largest gcd(rho',DM) = {maxg} (conductor DM/gcd = {Dl // maxg}) at {best[:4]}")
    expected_total = {20: 152, 18: 136, 46: 1035}[K]
    need(maxg == {20: 65, 18: 413, 46: 707}[K],
         'declared largest neighbor conductor gcd')
    need(stats == {'D': 0, 'M': 0, 'both': 0, 'total': expected_total}, 'complete one-unit component-integrality guard')
    return stats

def main():
    for name, w in [('(10,16) half-cell witness', W1016), ('(9,15) witness', W915), ('(23,37) witness', W2337)]:
        report(name, w)
    print('L1077 padded words: rho(P)+8 rho(Q) = 9 rho(v) and coupled transfers inside B commute with the fold')
    cnt = 0
    for u in range(1, 5):
        for z in range(2, 6):
            for B in [(), (1,), (2,), (1, 2), (2, 1, 1), (1, 1, 3, 2)]:
                P = (u, 4, 1, z) + B + (7,)
                Qw = (u + 1, 3, 1, z) + B + (1,)
                v = (u, 3, 3, z - 1) + B + (4,)
                t, a = (len(v), sum(v))
                if 2 ** a <= 3 ** t:
                    continue
                need(rho(P) + 8 * rho(Qw) == 9 * rho(v), 'rho(P) + 8 * rho(Qw) == 9 * rho(v)')
                w = P + Qw
                need(primitive(w), 'primitive(w)')
                D, M = (2 ** a - 3 ** t, 2 ** a + 3 ** t)
                need(gcd(9, D) == 1, 'gcd(9, D) == 1')
                nb = len(B)
                for ii in range(nb):
                    for jj in range(nb):
                        if ii == jj or B[jj] < 2:
                            continue
                        i, j = (4 + ii, 4 + jj)
                        P2, Q2, v2 = (transfer(P, i, j), transfer(Qw, i, j), transfer(v, i, j))
                        need(rho(P2) + 8 * rho(Q2) == 9 * rho(v2), 'rho(P2) + 8 * rho(Q2) == 9 * rho(v2)')
                        cnt += 1
                need((rho(w) % D == 0) == (rho(v) % D == 0), '(rho(w) % D == 0) == (rho(v) % D == 0)')
    print('   checked; coupled B-transfers commuting with the fold:', cnt)
    need(cnt == 144, 'all declared coupled padded transfers checked')
    return checker.finish()
