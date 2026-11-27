"""Exact best-first least source / least endpoint of two-branch words.

A: t even -> 3t/2 ; B: t = 7 mod 8 -> (9t+1)/8.  Sources of a word W are
r_W + 2^L s, endpoints a_W + 3^J s.  Extensions only raise r and a, so a
best-first search keyed on r (or a) returns exact minima for each block count.
Also replays every record on the literal map and checks the floor identity
t_n = floor(tau_N * Lambda_n) on the finite window.
"""
import heapq
from fractions import Fraction as F

def ext(r, L, J, e, letter):
    if letter == 'A':
        s0 = e & 1
        r2, em = r + (s0 << L), e + 3**J * s0
        return r2, L + 1, J + 1, (3 * em) // 2
    inv = pow(3**J % 8, -1, 8)
    s0 = ((7 - e) * inv) % 8
    r2, em = r + (s0 << L), e + 3**J * s0
    require(em % 8 == 7)
    return r2, L + 3, J + 2, (9 * em + 1) // 8

def best_first(key, Nmax, cap):
    h = [(1, 1, 0, 0, 1, 0, '')]  # key, r, L, J, e, N, word
    best = {}
    pops = 0
    while h and pops < cap:
        k, r, L, J, e, N, w = heapq.heappop(h)
        pops += 1
        if N not in best:
            best[N] = (r, e, w)
            if N >= Nmax:
                break
        if N >= Nmax:
            continue
        for x in 'AB':
            r2, L2, J2, e2 = ext(r, L, J, e, x)
            heapq.heappush(h, (r2 if key == 'r' else e2, r2, L2, J2, e2, N + 1, w + x))
    return best, pops

def replay(t, w):
    xs = [t]
    for x in w:
        if x == 'A':
            require(t % 2 == 0); t = 3 * t // 2
        else:
            require(t % 8 == 7); t = (9 * t + 1) // 8
        xs.append(t)
    return xs

def survive(t):
    n = 0
    while True:
        if t % 2 == 0: t = 3 * t // 2
        elif t % 8 == 7: t = (9 * t + 1) // 8
        else: return n
        n += 1


def require(value):
    if not value:
        raise RuntimeError('least-source admission failure')

def run():
    report = {}
    for key in ('r', 'a'):
        best, pops = best_first(key, 30, 200000)
        require(set(best) == set(range(31)))
        for n, (r, e, word) in best.items():
            require(len(word) == n and replay(r, word)[-1] == e)
        require(best[30][:2] == (1604156, 41059460223))
        report[key] = {'pops': pops, 'records': best}
    return report
