"""Positive arc inequalities, rotations, and a rational logarithm certificate."""
from common import require

def run():
    from fractions import Fraction as Q
    from math import gcd
    from itertools import combinations
    from common import rho

    def cyclic_arcs(t, positions):
        p = sorted(positions)
        for i, j in zip(p, p[1:] + [p[0] + t]):
            yield [k % t for k in range(i + 1, j + 1)]

    def check(alpha, beta):
        t = len(alpha)
        a = sum(alpha)
        require(sum(beta) == a, 'sum(beta) == a')
        D = 2 ** a - 3 ** t
        if D <= 0 or alpha == beta:
            return 0
        N = gcd(D, rho(alpha), rho(beta))
        cum = 0
        shifts = []
        for x, y in zip(alpha, beta):
            shifts.append(cum)
            cum += y - x
        R = max(shifts) - min(shifts)
        pos = [i for i in range(t) if alpha[i] != beta[i]]
        for arc in cyclic_arcs(t, pos):
            L = len(arc)
            S = sum((alpha[i] for i in arc))
            require(N < 2 ** (R + 1) * 3 ** (t - L) * 2 ** (a - S - (t - L)), 'N < 2 ** (R + 1) * 3 ** (t - L) * 2 ** (a - S - (t - L))')
            k = arc[0]
            aa = alpha[k:] + alpha[:k]
            bb = beta[k:] + beta[:k]
            d = rho(bb) - rho(aa)
            require(d != 0, 'd != 0')
            rotated_shifts = []
            running_shift = 0
            for old_letter, new_letter in zip(aa, bb):
                rotated_shifts.append(running_shift)
                running_shift += new_letter - old_letter
            mu = max(0, -min(rotated_shifts[L:]))
            X = Q(d * 2 ** mu, 2 ** S)
            require(X.denominator == 1 and X.numerator % N == 0, 'X.denominator == 1 and X.numerator % N == 0')
            require(abs(X) < 2 ** (R + 1) * rho(aa[L:]), 'abs(X) < 2 ** (R + 1) * rho(aa[L:])')
        return 1
    count = 0
    for t in range(4, 45):
        for r in range(1, t):
            if gcd(t, r) != 1:
                continue
            b = [(i + 1) * r // t - i * r // t for i in range(t)]
            d = pow(r, -1, t)
            brot = b[d:] + b[:d]
            require(sum((x != y for x, y in zip(b, brot))) == 2, 'sum((x != y for x, y in zip(b, brot))) == 2')
            slots = [i for i, x in enumerate(b) if x]
            for H in (1, 2, 5):
                for s in (1, 3, 5):
                    for p1, p2 in [(-1, -1)] + list(combinations(slots[:3], 2)):
                        al = [1 + H * x for x in b]
                        if p1 == -1:
                            al[slots[-1]] += s
                            m = 1
                        else:
                            al[p1] += 1
                            al[p2] += s - 1
                            m = 2
                        be = al[d:] + al[:d]
                        require(sum((x != y for x, y in zip(al, be))) <= 2 + 2 * m, 'sum((x != y for x, y in zip(al, be))) <= 2 + 2 * m')
                        psi = []
                        E = 0
                        for i, x in enumerate(al):
                            psi.append(Q(E) - Q(sum(al) * i, t))
                            E += x
                        require(max(psi) - min(psi) <= H + s, 'max(psi) - min(psi) <= H + s')
                        count += check(al, be)
    print('mechanical sums, near-rotations, cleared arc integers:', count)
    many_count = 0
    for t in range(6, 30):
        for r in range(3, t):
            if gcd(t, r) != 1:
                continue
            b = [(i + 1) * r // t - i * r // t for i in range(t)]
            slots = [i for i, x in enumerate(b) if x]
            H = 3
            s = 5
            m = min(s, len(slots))
            al = [1 + H * x for x in b]
            for j in slots[:m]:
                al[j] += 1
            al[slots[m - 1]] += s - m
            d = pow(r, -1, t)
            be = al[d:] + al[:d]
            require(sum((x != y for x, y in zip(al, be))) <= 2 + 2 * m, 'sum((x != y for x, y in zip(al, be))) <= 2 + 2 * m')
            require(al != be, 'al != be')
            many_count += check(al, be)
    print('three-or-more exception checks:', many_count)
    H = s = 37
    L = 17893411524264
    p = 7424487058133643226760315326773094104089923645409653507784052165424058333411159500681369602
    q = 4684329789982734508069668273531137423535988313371414820725252763148986544730991453819737163
    t = L * q
    a = L * p
    r = (a - t) // H
    if r % 2 == 0:
        r -= 1
    require(a == t + H * r + s and gcd(t, r) == 1, 'a == t + H * r + s and gcd(t, r) == 1')
    require(r % 2 == 1, 'r % 2 == 1')
    gD = gcd(2 ** H + 1, pow(2, a, 2 ** H + 1) - pow(3, t, 2 ** H + 1))
    gM = gcd(2 ** H - 1, pow(2, a, 2 ** H - 1) + pow(3, t, 2 ** H - 1))
    require((gD, gM) == (45812984491, 616318177), '(gD, gM) == (45812984491, 616318177)')
    require(2 ** 300 < t < 2 ** 350, '2 ** 300 < t < 2 ** 350')

    def log_interval(n, N=400):
        z = Q(n - 1, n + 1)
        lower = 2 * sum((z ** (2 * j + 1) / Q(2 * j + 1) for j in range(N)), Q(0))
        error = 2 * z ** (2 * N + 1) / (Q(2 * N + 1) * (1 - z * z))
        return (lower, lower + error)
    l2, u2 = log_interval(2)
    l3, u3 = log_interval(3)
    require(0 < a - t * u3 / l2 < a - t * l3 / u2 < 1, '0 < a - t * u3 / l2 < a - t * l3 / u2 < 1')
    delta_lower = a - t * u3 / l2
    require(delta_lower > Q(1, 2 ** 300), 'delta_lower > Q(1, 2 ** 300)')
    P = H + s
    R = 2 * P
    fixed_rhs = 350 + H + R + P + 304
    require(fixed_rhs == 913 and t // (2 * s + 2) > fixed_rhs, 'fixed_rhs == 913 and t // (2 * s + 2) > fixed_rhs')
    print('Source-free fixed H37 bound: delta>2^-300; every unchanged arc L<913; at most 76 changes for ANY redistribution of 37 divisions; contradiction')
    print('H37 guard and bound certificate:', {'H': H, 'P': P, 'R': R, 'gD': gD, 'gM': gM, 't_bits': t.bit_length(), 'fixed_rhs': fixed_rhs})
    require((count, many_count) == (15712, 220), 'complete arc test windows')
    require(2 ** 345 < t < 2 ** 346 and q > 2 ** 300, 'height-37 period bounds')
    require(gcd(t, a) == L and Q(a, t) < Q(8, 5), 'height-37 exact ratio and period divisor')
