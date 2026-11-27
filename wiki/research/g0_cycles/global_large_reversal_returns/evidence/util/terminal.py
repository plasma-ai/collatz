"""Full-prefix terminal shadow with both the 2-adic clock and 3-adic residue."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
import json
from words import rho, v2q
from unequal import signed_cycle

def criterion(H, words):
    c = 2 ** H - 1
    B = 2 ** H
    shadows = []
    possible = []
    ratios = []
    for w in words:
        P = w[:-1]
        E = sum(P)
        ref = F(rho(P) + 2 ** E, 3 ** len(P))
        p, d = (ref.numerator, ref.denominator)
        clock = 2 ** (E + 1)
        z = c * p * pow(clock, -1, d) % d if d > 1 else 0
        if z % 2 == 0:
            z += d
        if not (z > 0 and z % 2 and ((clock * z - c * p) % d == 0)):
            raise AssertionError('z > 0 and z % 2 and ((clock * z - c * p) % d == 0)')
        least = clock * z
        upper = c * (F(p) + F(d, B))
        shadows.append((p, d, E))
        possible.append(least < upper)
        ratios.append(F(least, upper))
    Ns = [3 ** len(w) for w in words]
    Cs = [c * rho(w) for w in words]
    qs = [2 ** sum(w) for w in words]
    us = signed_cycle(Ns, Cs, qs)
    Vs = [p * c - d * u for (p, d, E), u in zip(shadows, us)]
    for i, ((p, d, E), w, u, V) in enumerate(zip(shadows, words, us, Vs)):
        pn, dn, _ = shadows[(i + 1) % len(words)]
        mu = c * (F(pn) + F(dn, 2 ** (w[-1] - 1)))
        lam = F(dn, d) * F(Ns[i], qs[i])
        if not Vs[(i + 1) % len(words)] == mu - lam * V:
            raise AssertionError('Vs[(i + 1) % len(words)] == mu - lam * V')
        if not (mu > 0 and v2q(V) == E + 1):
            raise AssertionError('mu > 0 and v2q(V) == E + 1')
    if not any(possible):
        if not any((u.denominator != 1 for u in us)):
            raise AssertionError('any((u.denominator != 1 for u in us))')
    return (possible, ratios)

def family(H, k):
    ns = [3 * H + i % 3 for i in range(k)]
    t = sum(ns)
    a = (3 ** t).bit_length()
    E = 0
    prev = 0
    words = []
    for i, n in enumerate(ns):
        E += n
        end = a * E // t
        A = end - prev
        prev = end
        p = [1] * (n - 1)
        first = H // 2 + i % 2
        second = first + H + i % 3 + 1
        p[first] = 2
        p[second] = 2
        words.append(p + [A - sum(p)])
    return words

def main():
    rows = []
    for H in [5, 11, 21, 37]:
        for k in [19, 41, 101]:
            words = family(H, k)
            possible, ratios = criterion(H, words)
            coin_seeds = 0
            for w in words:
                N = 3 ** len(w)
                q = 2 ** sum(w)
                C = (2 ** H - 1) * rho(w)
                r = C * pow(N, -1, q) % q
                if not (r % 2 and 0 < r < q):
                    raise AssertionError('r % 2 and 0 < r < q')
                v = (C - N * r) // q
                if not C == N * r + q * v:
                    raise AssertionError('C == N * r + q * v')
                coin_seeds += v > 0 and v % 2 == 1
            if not (not any(possible) and coin_seeds == 0):
                raise AssertionError('not any(possible) and coin_seeds == 0')
            rows.append(dict(H=H, k=k, admissible_seed_blocks=sum(possible), positive_coin_seeds=coin_seeds, least_ratio_floor=min(ratios).numerator // min(ratios).denominator))
    print(json.dumps(dict(terminal_shadow_family=rows)))
    rows = []
    for H in [3, 5, 11, 21, 37]:
        words = [[1] * (H - 2) + [H + 1 + b] for b in [0, 1, 2]]
        possible, ratios = criterion(H, words)
        if not all(possible):
            raise AssertionError('all(possible)')
        rows.append(dict(H=H, possible=possible, first_ratio=str(ratios[0])))
    print(json.dumps(dict(local_CRT_seeds_do_not_close=rows)))
if __name__ == '__main__':
    main()
