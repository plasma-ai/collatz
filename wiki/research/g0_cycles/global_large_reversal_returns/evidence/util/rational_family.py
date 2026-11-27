"""Exact ordinary-source witnesses outside the current sufficient conditions.

All complete paired trajectories are checked with one common odd denominator.
No per-phase growing list or repeated affine reconstruction is used.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
import json
from words import rho, v2
from unequal import residue_test

def test(H, k):
    if not (k % 2 and k >= 19):
        raise AssertionError('k % 2 and k >= 19')
    ns = [3 * H + i % 3 for i in range(k)]
    t = sum(ns)
    Ntot = 3 ** t
    a = Ntot.bit_length()
    Qtot = 2 ** a
    cum = 0
    As = []
    previous = 0
    for n in ns:
        cum += n
        end = a * cum // t
        As.append(end - previous)
        previous = end
    if not (sum(As) == a and a < 2 * t):
        raise AssertionError('sum(As) == a and a < 2 * t')
    words = []
    Rs = []
    for i, (n, A) in enumerate(zip(ns, As)):
        p = [1] * (n - 1)
        first = H // 2 + i % 2
        second = first + H + i % 3 + 1
        p[first] = 2
        p[second] = 2
        rh = A - sum(p)
        if not rh >= H + 1:
            raise AssertionError('rh >= H + 1')
        words.append(p + [rh])
        Rs.append(rho(words[-1]))
    Ns = [3 ** n for n in ns]
    qs = [2 ** A for A in As]
    B = 2 ** H
    c = B - 1
    h = B + 1
    plus = minus = 0
    qprod = 1
    for N, R, q in zip(Ns, Rs, qs):
        plus = N * plus + R * qprod
        minus = -N * minus + R * qprod
        qprod *= q
    if not qprod == Qtot:
        raise AssertionError('qprod == Qtot')
    D = Qtot - Ntot
    M = Qtot + Ntot
    den = D * M
    Snum = h * plus * M
    Unum = c * minus * D
    if not ((Snum + Unum) % 2 == 0 and (Snum - Unum) % (2 * B) == 0):
        raise AssertionError('(Snum + Unum) % 2 == 0 and (Snum - Unum) % (2 * B) == 0')
    x = (Snum + Unum) // 2
    y = (Snum - Unum) // (2 * B)
    start = (x, y)
    mn = min(x, y)
    normal2 = 0
    clocks_hold = True
    anchor_runs = []
    for w in words:
        runs = []
        j = 0
        while j < len(w) - 1:
            if w[j] != 1:
                j += 1
                continue
            end = j
            while end < len(w) - 1 and w[end] == 1:
                end += 1
            runs.append((j, end - j))
            j = end
        if not len(runs) == 3:
            raise AssertionError('len(runs) == 3')
        anchor_runs.append(runs)
        run_at = dict(runs)
        for pos, e in enumerate(w[:-1]):
            left = 0
            while pos + left < len(w) - 1 and w[pos + left] == 1:
                left += 1
            clock = 2 ** (left + 1)
            Wnum = c * den - x + B * y
            if not v2(Wnum) == left + 1:
                raise AssertionError('v2(Wnum) == left + 1')
            clocks_hold &= abs(Wnum) >= clock * den
            xx = 3 * x + den
            yy = 3 * y + den
            if not (xx % 2 ** e == 0 and yy % 2 ** e == 0):
                raise AssertionError('xx % 2 ** e == 0 and yy % 2 ** e == 0')
            x = xx // 2 ** e
            y = yy // 2 ** e
            if not (x % 2 and y % 2):
                raise AssertionError('x % 2 and y % 2')
            mn = min(mn, x, y)
            normal2 += e == 2
        rh = w[-1]
        Wnum = c * den - x + B * y
        if not v2(Wnum) == 1:
            raise AssertionError('v2(Wnum) == 1')
        clocks_hold &= abs(Wnum) >= 2 * den
        xx = 3 * y + den
        yy = 3 * x + den
        if not (xx % 2 ** (rh - H) == 0 and yy % 2 ** (rh + H) == 0):
            raise AssertionError('xx % 2 ** (rh - H) == 0 and yy % 2 ** (rh + H) == 0')
        x = xx // 2 ** (rh - H)
        y = yy // 2 ** (rh + H)
        if not (x % 2 and y % 2):
            raise AssertionError('x % 2 and y % 2')
        mn = min(mn, x, y)
    if not ((x, y) == start and normal2 == 2 * k):
        raise AssertionError('(x, y) == start and normal2 == 2 * k')
    if not mn > den:
        raise AssertionError('mn > den')
    roots = [F(R, N) for R, N in zip(Rs, Ns)]
    es = [v2((z - roots[0]).numerator) for z in roots[1:] if z != roots[0]]
    E = min(min(As), *es)
    Q = 2 ** E
    ok, T, bound = residue_test(Ns, [c * R for R in Rs], qs, Q)
    if not (not ok and T > Q):
        raise AssertionError('not ok and T > Q')
    if not c * minus % M != 0:
        raise AssertionError('c * minus % M != 0')
    edges = []

    def image_zero(letters):
        value = F(0)
        for e, rev in letters:
            value = (c * (2 ** e + 2) - 3 * value) / 2 ** e if rev else (3 * value + c * (2 ** e - 2)) / 2 ** e
        return value
    for i, w in enumerate(words):
        nw = words[(i + 1) % k]
        row = []
        for p, _ in anchor_runs[i]:
            tail = [(e, False) for e in w[p:-1]] + [(w[-1], True)]
            row.append([abs(image_zero(tail + [(e, False) for e in nw[:pnext]])) <= 2 ** (length + 1) for pnext, length in anchor_runs[(i + 1) % k]])
        edges.append(row)
    exclusion = False
    for start_anchor in range(3):
        reached = {start_anchor}
        for edge in edges:
            reached = {b for a in reached for b in range(3) if edge[a][b]}
        exclusion |= start_anchor in reached
    if H == 37 and k == 41:
        if not (mn // den == 48 and t == 4591 and (a == 7277)):
            raise AssertionError('mn // den == 48 and t == 4591 and (a == 7277)')
        if not (clocks_hold and (not exclusion)):
            raise AssertionError('clocks_hold and (not exclusion)')
    return dict(H=H, k=k, t=t, a=a, min_ordinary_floor=mn // den, common_residue_modulus=Q, T_gt_Q=T > Q, unequal_lengths=len(set(ns)) > 1, unequal_totals=len(set(As)) > 1, some_expanding=any((N > q for N, q in zip(Ns, qs))), all_anchor_clock_magnitudes_hold=clocks_hold, cyclic_small_offset_anchor_choice=exclusion, difference_denominator_bits=(M // gcd(M, c * minus)).bit_length(), source_denominator_bits=max((den // gcd(den, x)).bit_length(), (den // gcd(den, y)).bit_length()))
if __name__ == '__main__':
    for H in [5, 11, 21, 37]:
        row = test(H, 41)
        if not row['min_ordinary_floor'] == {5: 31, 11: 159, 21: 33, 37: 48}[H]:
            raise AssertionError("row['min_ordinary_floor'] == {5: 31, 11: 159, 21: 33, 37: 48}[H]")
        print(json.dumps(row))
