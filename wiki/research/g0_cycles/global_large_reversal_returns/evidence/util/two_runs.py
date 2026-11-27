"""Two-anchor bounds and the common-prefix residue-trap repair."""
from fractions import Fraction as F
from random import Random
import json
from pathlib import Path
import sys
from words import rho, v2q
from lattice import signed_cycle

def image(w, letters, H):
    c = 2 ** H - 1
    for a, rev in letters:
        w = (c * (2 ** a + 2) - 3 * w) / 2 ** a if rev else (3 * w + c * (2 ** a - 2)) / 2 ** a
    return w

def one(H, j, s, Ps, extras):
    P0, P1, P2 = Ps
    if not (P1 and j and s):
        raise AssertionError('P1 and j and s')
    prefix = P0 + [1] * j + P1 + [1] * s + P2
    n = len(prefix) + 1
    r = len(P0) + len(P1) + len(P2)
    rhomin = H + 1
    As = [sum(prefix) + rhomin + b for b in extras]
    R = rho(prefix + [rhomin])
    N = 3 ** n
    c = 2 ** H - 1
    B = 2 ** H
    us = signed_cycle(N, c * R, As)
    a0 = len(P0)
    a1 = len(P0) + j + len(P1)
    wfirst = []
    wsecond = []
    mu1 = []
    mu2 = []
    for i, b in enumerate(extras):
        w = c - us[i]
        wfirst.append(image(w, [(a, False) for a in prefix[:a0]], H))
        wsecond.append(image(w, [(a, False) for a in prefix[:a1]], H))
        full = [(a, False) for a in prefix] + [(rhomin + b, True)]
        first = full[a0:] + full[:a0]
        second = full[a1:] + full[:a1]
        mu1.append(image(F(0), first, H))
        mu2.append(image(F(0), second, H))
    if not all((v2q(w) == j + 1 for w in wfirst)):
        raise AssertionError('all((v2q(w) == j + 1 for w in wfirst))')
    if not all((v2q(w) == s + 1 for w in wsecond)):
        raise AssertionError('all((v2q(w) == s + 1 for w in wsecond))')
    if not all((abs(mu) < max(2 * B, 3 * F(3, 2) ** s) for mu in mu1)):
        raise AssertionError('all((abs(mu) < max(2 * B, 3 * F(3, 2) ** s) for mu in mu1))')
    if not all((0 < mu < 2 * B * F(3, 2) ** j for mu in mu2)):
        raise AssertionError('all((0 < mu < 2 * B * F(3, 2) ** j for mu in mu2))')
    if 2 ** (j + 1) < max(2 * B, 3 * F(3, 2) ** s) and 2 ** (s + 1) < 2 * B * F(3, 2) ** j:
        if not j + s < 3 * H + 2:
            raise AssertionError('j + s < 3 * H + 2')
        m = min(As)
        if not 8 * m > 9 * n:
            raise AssertionError('8 * m > 9 * n')
        if not 9 ** n < 2 ** (2 * m + n):
            raise AssertionError('9 ** n < 2 ** (2 * m + n)')
    return n

def main():
    rng = Random(2062)
    count = 0
    maxn = 0
    for H in [1, 2, 3, 5, 11, 21, 37]:
        for _ in range(12):
            j = rng.randrange(1, 7 * H + 2)
            s = rng.randrange(1, 7 * H + 2)
            Ps = [[rng.randrange(2, 5) for _ in range(rng.randrange(4))], [rng.randrange(2, 5) for _ in range(rng.randrange(1, 4))], [rng.randrange(2, 5) for _ in range(rng.randrange(4))]]
            n = one(H, j, s, Ps, [0, 1, 2])
            maxn = max(maxn, n)
            count += 1
    rows = []
    for H in [3, 5, 11, 21, 37]:
        j = 8 * H
        s = 8 * H - 2
        n = one(H, j, s, [[], [2], []], [0, 1, 2])
        R = rho([1] * j + [2] + [1] * s + [H + 1])
        m = n + H + 1
        size = (2 ** H - 1) * R * 3 ** n < 2 ** (3 * m)
        first = 2 ** (j + 1) < max(2 ** (H + 1), 3 * F(3, 2) ** s)
        second = 2 ** (s + 1) < 2 ** (H + 1) * F(3, 2) ** j
        if not (not first or not second):
            raise AssertionError('not first or not second')
        rows.append(dict(H=H, n=n, lattice_size_holds=size, first_clock_survives=first, second_clock_survives=second))
    print(json.dumps(dict(two_run_words=count, max_n=maxn, parameterized_complement=rows)))
if __name__ == '__main__':
    main()
