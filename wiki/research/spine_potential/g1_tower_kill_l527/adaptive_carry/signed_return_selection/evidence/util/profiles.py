from checking import require
"""Exact finite mathematical checks; see the owning evidence page."""
import json, sys
from math import gcd
from word import log2, orbit_word, step, is_periodic_at, period_form, primitive

def zfunc(s):
    n = len(s)
    z = [0] * n
    z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = (i, i + z[i])
    return z

def scan_ext(word, T, Lmax, stride=1, seed=None):
    n = len(word)
    os_, Es = ([0], [0])
    for j, b in enumerate(word):
        if b:
            Es.append(3 * Es[-1])
            os_.append(os_[-1] + 1)
        else:
            Es.append(Es[-1] + 2 ** j)
            os_.append(os_[-1])
    best_t = []
    overall = (-1000000000.0, None)
    for t in range(0, min(T, n), stride):
        z = zfunc(word[t:])
        O, E = (0, 0)
        p3 = 3 ** os_[t]
        Et = Es[t]
        bt = (-1000000000.0, None)
        for l in range(1, min(Lmax, n - t - 1) + 1):
            b = word[t + l - 1]
            if b:
                E = 3 * E
                O += 1
            else:
                E = E + 2 ** (l - 1)
            lam = z[l] if l < len(z) else 0
            N = 3 ** O - 2 ** l
            U = N * p3
            V = N * (p3 + Et) + (E << t)
            if seed is not None and U * seed + V == 0:
                continue
            g = gcd(U, V)
            s = t + l + lam - log2((abs(U) + abs(V)) // g)
            if s > bt[0]:
                bt = (s, l, lam)
        best_t.append((t,) + bt)
        if bt[0] > overall[0]:
            overall = (bt[0], (t, bt[1], bt[2]))
    return (best_t, overall)
from math import isqrt

def strict_aperiodic():
    w = []
    d = 4
    for i in range(100):
        w += [1] * d + [0]
        d += 1 + i.bit_count() % 2
    return w

def shallow_bursts():
    w = []
    for i in range(100):
        d = 16 + i
        ceiling = isqrt(d) + (isqrt(d) ** 2 < d)
        b = (3 * (d + 1) - ceiling - 2) // 4
        clearance = 3 * (d + 1) - 2 - 4 * b
        require(ceiling <= clearance <= ceiling + 3, 'ceiling <= clearance <= ceiling + 3')
        w += [1] * d + [0] + [1, 0] * b
    return w

def run_profiles():
    from checking import require
    for name, word in [('strict_aperiodic', strict_aperiodic()), ('slow_clearance_bursts', shallow_bursts())]:
        rows, overall = scan_ext(word, 1201, 1200, 20)
        require(len(rows) == 61, 'complete stated start grid')
        print(name, 'finite approximate log-size profile', overall)
        for lo, hi in [(0, 200), (400, 600), (1000, 1201)]:
            best = max((row for row in rows if lo <= row[0] < hi), key=lambda row: row[1])
            t, _, length, agreement = best
            require(word[t:t + agreement] == word[t + length:t + length + agreement], 'selected profile suffix agreement')
            require(t + length + agreement == len(word) or word[t + agreement] != word[t + length + agreement], 'selected profile agreement endpoint')
            print('start interval', lo, hi, 'selected', best)
