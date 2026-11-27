"""Exact affine-cycle reconstruction, primitive clearings, and the bounded word box."""
from .checks import need
import sys, json, math
from math import gcd
from itertools import product

def cycle(word, m=3):
    K = len(word)
    E = sum(word)
    D = 2 ** E - m ** K
    S = [0]
    for e in word[:-1]:
        S.append(S[-1] + e)
    n0 = sum((m ** (K - 1 - j) * 2 ** S[j] for j in range(K)))
    n = [n0]
    for i in range(K - 1):
        num = m * n[-1] + D
        need(num % 2 ** word[i] == 0, 'num % 2 ** word[i] == 0')
        n.append(num // 2 ** word[i])
    need(m * n[-1] + D == 2 ** word[-1] * n0, 'm * n[-1] + D == 2 ** word[-1] * n0')
    return (n, D)

def reduced(word):
    n, D = cycle(word)
    g = abs(D)
    for x in n:
        g = gcd(g, x)
    s = 1 if D > 0 else -1
    return ([s * x // g for x in n], abs(D) // g, g, D)

def rank_excess(Y, L=3):
    order = sorted(range(len(Y)), key=Y.__getitem__)
    a = [(Y[order[0]] - L) // 2] + [(Y[j] - Y[i]) // 2 - 1 for i, j in zip(order, order[1:])]
    return (order, a)

def central(a, d):
    """h_(4d)=h_(6d)=h_(12d) with nonzero tail, integer source."""
    b = [x // d for x in a]
    return all((x % 6 in (0, 1) for x in b)) and max(b) >= 6

def profile(Y, d, L=3):
    order, a = rank_excess(Y, L)
    r = [x % (6 * d) for x in a]
    h = [0] * len(Y)
    acc = L
    for j, i in enumerate(order):
        acc = L + 2 * r[0] if j == 0 else acc + 2 + 2 * r[j]
        h[i] = acc
    return h

def apply_A(word, v, c=0):
    K = len(word)
    return [2 ** word[i] * v[(i + 1) % K] - 3 * v[i] - c for i in range(K)]

def controls():
    out = []
    for word, c, Y, d in (((1, 1, 2, 4), 1225, (511, 1379, 2681, 2317), 2), ((1, 2, 2, 2, 2), 27179089921, (43547166379, 78910294529, 65977493377, 56277892513, 49003191865), 16777216)):
        Y = list(Y)
        need(apply_A(word, Y, c) == [0] * len(word), 'apply_A(word, Y, c) == [0] * len(word)')
        z, q, g, D = reduced(word)
        k = c // q
        need(k * q == c and [k * x for x in z] == Y, 'k * q == c and [k * x for x in z] == Y')
        content = c
        for x in Y:
            content = gcd(content, x)
        need(content == k, 'content == k')
        M = 12 * d
        need(c % M == 1 and k * q % M == 1, 'c % M == 1 and k * q % M == 1')
        qi = pow(q, -1, M)
        need(all(((x - zz * qi) % M == 0 for x, zz in zip(Y, z))), 'all(((x - zz * qi) % M == 0 for x, zz in zip(Y, z)))')
        order, a = rank_excess(Y)
        H = profile(Y, d)
        cen = central(a, d)
        same = []
        for t in range(1, 4):
            k2 = k + t * M
            Y2 = [k2 * x for x in z]
            o2, a2 = rank_excess(Y2)
            same.append((o2 == order, central(a2, d), profile(Y2, d) == H, min(Y2) > k2 * q))
        out.append(dict(word=word, c=c, q=q, g=g, D=D, k=k, content=content, d=d, central=cen, H=H, AH=apply_A(word, H), minY_gt_c=min(Y) > c, k_shift_invariant=same, q_mod_12d=q % M))
    return out

def search(Kmax, extra, emax_cap):
    """Enumerate words starting at the cycle minimum (e_0=1)."""
    stats = dict(words=0, pos_distinct=0, above=0, g_gt1=0, cong12=0, eligible_states=0, eligible_above=0, central_states=0, central_above=0, R_counterexamples=0, R_any_min=0, central_mod_q_any=0)
    hits = []
    for K in range(2, Kmax + 1):
        Emin = (3 ** K).bit_length()
        for E in range(Emin, Emin + extra + 1):

            def comps(rem, parts, prefix):
                if parts == 1:
                    if 1 <= rem <= emax_cap:
                        yield (prefix + [rem])
                    return
                for e in range(1, min(emax_cap, rem - (parts - 1)) + 1):
                    yield from comps(rem - e, parts - 1, prefix + [e])
            for rest in comps(E - 1, K - 1, [1]) if K > 1 else []:
                word = rest
                stats['words'] += 1
                z, q, g, D = reduced(word)
                if min(z) <= 0 or len(set(z)) != K or z[0] != min(z):
                    continue
                stats['pos_distinct'] += 1
                above = z[0] > q
                stats['above'] += above
                stats['g_gt1'] += g > 1
                if q % 12 == 1:
                    stats['cong12'] += 1
                order, a = rank_excess(z)
                if min(a) < 0:
                    continue
                if q == 1:
                    hits.append(dict(kind='ordinary', word=word))
                    continue
                Q = (q - 1) // 12 if (q - 1) % 12 == 0 else 0
                ds = [d for d in range(1, math.isqrt(Q) + 1) if Q % d == 0] if Q else []
                ds = sorted(set(ds + [Q // d for d in ds])) if Q else []
                for d in ds:
                    if 6 * d > max(a):
                        continue
                    stats['eligible_states'] += 1
                    stats['eligible_above'] += above
                    b = [x // d for x in a]
                    big = sum((1 for x in b if x >= 2))
                    pass
                    if central(a, d):
                        stats['R_any_min'] += 1
                        rec = dict(kind='R', word=word, q=q, g=g, d=d, above=above, dyadic=d & d - 1 == 0, z=z if K <= 12 else None)
                        if above:
                            stats['R_counterexamples'] += 1
                        hits.append(rec)
                d = 1
                while 6 * d <= max(a):
                    if central(a, d):
                        stats['central_states'] += 1
                        stats['central_above'] += above
                    d *= 2
    return (stats, hits)
