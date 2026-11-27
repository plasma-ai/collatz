"""Exact finite valuation horizons, anchored profiles, and their controls."""
from util.checks import require
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
import json
import math
from pathlib import Path
import sys

def step(n, a=3, b=1):
    y = a * n + b
    require(y > 0, 'y > 0')
    v = (y & -y).bit_length() - 1
    return (y >> v, v)

def horizon(n, c):
    return (n ** c).bit_length() - 1

def local(n, c=12, num=19, den=10, a=3, b=1):
    h = horizon(n, c)
    x, A, w, best, arg = (n, 0, 0, 0, 0)
    for s in range(1, h + 2):
        x, v = step(x, a, b)
        A += v
        if A > h:
            return (best, arg)
        w += num - den * v
        if w > best:
            best, arg = (w, s)
    raise AssertionError('strictly increasing valuation budget')

def local_x(n, c=12, num=19, den=10, a=3, b=1):
    s, v = step(n, a, b)
    l0 = local(n, c, num, den, a, b)[0]
    l1 = local(s, c, num, den, a, b)[0]
    return max(0, num - den * v + l1 - l0)

def profile(m, c=12, num=19, den=10, a=3, b=1, limit=100000):
    pts = [m]
    A = [0]
    W = [0]
    seen = {m: 0}
    for t in range(limit):
        nxt, v = step(pts[-1], a, b)
        pts.append(nxt)
        A.append(A[-1] + v)
        W.append(W[-1] + num - den * v)
        if nxt in seen:
            pre, T = (seen[nxt], t + 1)
            break
        seen[nxt] = t + 1
    else:
        raise AssertionError(('finite orbit test ceiling', m, limit))
    K = [A[t] + horizon(pts[t], c) for t in range(T + 1)]
    while A[-1] <= max(K):
        nxt, v = step(pts[-1], a, b)
        pts.append(nxt)
        A.append(A[-1] + v)
        W.append(W[-1] + num - den * v)
    J = [bisect_right(A, k) - 1 for k in K]
    R = [max(range(t, J[t] + 1), key=lambda s: W[s]) for t in range(T + 1)]
    M = [W[r] for r in R]
    X = [max(0, M[t + 1] - M[t]) for t in range(T)]
    runs = []
    t = 0
    while t < T:
        if not X[t]:
            t += 1
            continue
        u = t + 1
        while u < T and X[u]:
            u += 1
        cost = sum(X[t:u])
        require(cost == M[u] - M[t], 'cost == M[u] - M[t]')
        require(R[u] > J[t], 'R[u] > J[t]')
        runs.append(dict(start=t, end=u, n=pts[t], next=pts[u], cost=cost, arg=R[u], record=pts[R[u]], A=A[R[u]] - A[t], length=R[u] - t, max_before=M[t], max_after=M[u]))
        t = u
    for t in range(T):
        require(X[t] == local_x(pts[t], c, num, den, a, b), 'X[t] == local_x(pts[t], c, num, den, a, b)')
    return dict(pts=pts, A=A, W=W, K=K, J=J, R=R, M=M, X=X, runs=runs, T=T, pre=pre, num=num, den=den, c=c)

def summary(p):
    runs = p['runs']
    return dict(steps=p['T'], terminal=p['pts'][p['T']], sumX=str(Fraction(sum(p['X']), p['den'])), events=sum((x > 0 for x in p['X'])), runs=runs, run_start_increases=[(x['start'], y['start'], x['n'], y['n']) for x, y in zip(runs, runs[1:]) if y['n'] >= x['n']], run_endpoint_increases=[r for r in runs if r['next'] >= r['n']], record_increases=[(x['start'], y['start'], x['record'], y['record']) for x, y in zip(runs, runs[1:]) if y['record'] >= x['record']])

def witnesses():
    cases = [(29298405119, 12, 19), (1136939359903, 12, 17), (35140604398799008052524135, 16, 19)]
    out = {}
    for m, c, num in cases:
        p = profile(m, c, num)
        out[str((m, c, num))] = summary(p)
    return out

def controls():
    out = {}
    for a, b, m, num, den in [(3, -1, 5, 19, 10), (3, -1, 17, 19, 10), (5, 1, 13, 121, 50), (5, 1, 17, 121, 50)]:
        p = profile(m, 12, num, den, a, b)
        require(p['pre'] == 0, "p['pre'] == 0")
        gain = p['W'][p['T']]
        require(gain > 0 and sum(p['X']) >= gain, "gain > 0 and sum(p['X']) >= gain")
        require(p['M'][p['T']] - p['M'][0] == gain, "p['M'][p['T']] - p['M'][0] == gain")
        out[str((a, b, m))] = dict(period=p['pts'][:p['T']], gain=str(Fraction(gain, den)), X=[str(Fraction(x, den)) for x in p['X']], sumX=str(Fraction(sum(p['X']), den)))
    return out

def families():
    cases = {'edge7': 7, 'edge11': 11, 'return21': 41, 'return12': 27}
    cases.update({f'2^{k}-1': (1 << k) - 1 for k in (5, 10, 20, 30, 60, 120, 240)})
    cases.update({f'10*2^{k}-1': 10 * (1 << k) - 1 for k in (1, 5, 10, 25, 60, 120)})
    cases.update({f'renewal{k}': ((1 << 6 * k + 2) - 13) // 9 for k in (1, 2, 3, 5, 8, 16)})
    for t in range(7, 13):
        N = next((n for n in range(1, 1 << t + 1) if (5 * pow(3, n, 1 << t) + 1) % (1 << t) == 0))
        cases[f'5*2^{N}-1'] = 5 * (1 << N) - 1
    out = {}
    for label, n in cases.items():
        p = profile(n)
        out[label] = dict(n=str(n), T=p['T'], sumX=sum(p['X']), maxX=max(p['X'], default=0))
    for n in range(1, 2048, 2):
        require(local_x(n) == 0, 'local_x(n) == 0')
    out['below2048'] = 'all 1024 odd local X values exactly zero'
    return out

def rank(n, c=12, num=19, den=10, a=3, b=1):
    return n ** den << local(n, c, num, den, a, b)[0]

def rank_jump(n, c=12, num=19, den=10, a=3, b=1):
    """Does the *same* shifted window contain a strict integer-rank drop?"""
    nxt, first = step(n, a, b)
    h = first + horizon(nxt, c)
    r0 = rank(n, c, num, den, a, b)
    x, A = (n, 0)
    rmin, amin, nmin = (r0, 0, n)
    for t in range(1, h + 2):
        x, v = step(x, a, b)
        A += v
        if A > h:
            break
        rx = rank(x, c, num, den, a, b)
        if rx < rmin:
            rmin, amin, nmin = (rx, t, x)
    return dict(descends=rmin < r0, at=amin, to=nmin, initial_rank_bits=r0.bit_length(), min_rank_bits=rmin.bit_length())

def repair():
    out = {}
    for m, c in [(27, 8), (31, 8), (29298405119, 12), (1136939359903, 12), (35140604398799008052524135, 16)]:
        p = profile(m, c)
        tests = [(t, p['pts'][t], rank_jump(p['pts'][t], c)) for t, x in enumerate(p['X']) if x]
        out[str((m, c))] = dict(events=len(tests), failures=[z for z in tests if not z[2]['descends']], first=tests[:2])
    for a, b, m, num, den in [(3, -1, 5, 19, 10), (3, -1, 17, 19, 10), (5, 1, 13, 121, 50), (5, 1, 17, 121, 50)]:
        p = profile(m, 12, num, den, a, b)
        tests = [(n, rank_jump(n, 12, num, den, a, b)) for n in p['pts'][:p['T']]]
        require(any((not r['descends'] for n, r in tests)), "any((not r['descends'] for n, r in tests))")
        out[str((a, b, m))] = tests
    return out

def banks():
    out = {}
    for m, c, num, den, a, b in [(29298405119, 12, 19, 10, 3, 1), (1136939359903, 12, 17, 10, 3, 1), (35140604398799008052524135, 16, 19, 10, 3, 1), (5, 12, 19, 10, 3, -1), (17, 12, 19, 10, 3, -1), (13, 12, 121, 50, 5, 1), (17, 12, 121, 50, 5, 1)]:
        p = profile(m, c, num, den, a, b)
        bank = 0
        record = p['M'][0]
        paid = 0
        for t in range(p['T']):
            d = p['M'][t + 1] - p['M'][t]
            z = max(0, p['M'][t + 1] - record)
            bank += z - d
            paid += z
            record = max(record, p['M'][t + 1])
            require(bank == record - p['M'][t + 1] and bank >= 0, "bank == record - p['M'][t + 1] and bank >= 0")
        require(paid == max(p['M']) - p['M'][0], "paid == max(p['M']) - p['M'][0]")
        out[str((m, c, num, den, a, b))] = dict(raw=str(Fraction(sum(p['X']), den)), fresh=str(Fraction(paid, den)), rank_lambda=[(n, local(n, c, num, den, a, b)[0]) for n in p['pts'][:p['T']]] if b == -1 or a == 5 else None)
    return out

def structured():
    out = {}
    for m, c, num in [(29298405119, 12, 19), (1136939359903, 12, 17), (35140604398799008052524135, 16, 19)]:
        p = profile(m, c, num)
        cases = []
        for t, x in enumerate(p['X']):
            if not x:
                continue
            r = p['R'][t + 1]
            u = r
            while u > t and p['A'][u] - p['A'][u - 1] == 1:
                u -= 1
            y = p['pts'][u] + 1
            d = (y & -y).bit_length() - 1
            odd = y >> d
            cases.append((r - t, r - u, odd, str(p['pts'][r])))
        out[str((m, c, num))] = dict(events=len(cases), last_burst_lengths=dict(Counter((z[1] for z in cases))), max_last_burst=max((z[1] for z in cases)), first_five=cases[:5])
    return out

def algebra():
    out = {}
    for m, a, b, T in [(41, 3, 1, 2), (27, 3, 1, 2), (5, 3, -1, 2), (17, 3, -1, 7), (13, 5, 1, 3), (17, 5, 1, 3)]:
        ns, A, C, word = ([m], [0], [0], [])
        for t in range(T):
            x, v = step(ns[-1], a, b)
            ns.append(x)
            word.append(v)
            C.append(a * C[-1] + b * (1 << A[-1]))
            A.append(A[-1] + v)
        D = [(1 << A[t]) - C[t] - a ** t for t in range(T + 1)]
        c0 = -m % (1 << A[-1] + 1)
        cs = [Fraction(a ** t * c0 - C[t], 1 << A[t]) for t in range(T + 1)]
        require(all((x.denominator == 1 and x.numerator % 2 for x in cs)), 'all((x.denominator == 1 and x.numerator % 2 for x in cs))')
        for t in range(T + 1):
            require((1 << A[t]) * ns[t] == a ** t * m + C[t], '(1 << A[t]) * ns[t] == a ** t * m + C[t]')
            require(Fraction((1 << A[t]) * (ns[t] + cs[t]), a ** t) == m + c0, 'Fraction((1 << A[t]) * (ns[t] + cs[t]), a ** t) == m + c0')
            for s in range(t):
                rhs = a ** s * D[t] - a ** t * D[s]
                require(rhs == a ** t * (1 << A[s]) * (ns[s] - 1) - a ** s * (1 << A[t]) * (ns[t] - 1), 'rhs == a ** t * (1 << A[s]) * (ns[s] - 1) - a ** s * (1 << A[t]) * (ns[t] - 1)')
                require(rhs == a ** s * (1 << A[t]) * (cs[t] + 1) - a ** t * (1 << A[s]) * (cs[s] + 1), 'rhs == a ** s * (1 << A[t]) * (cs[t] + 1) - a ** t * (1 << A[s]) * (cs[s] + 1)')
        out[str((m, a, b))] = dict(word=word, D=D, c0=c0, invariant=m + c0)
    require(10 ** 70 < 3 ** 70 * 2 ** 123, '10 ** 70 < 3 ** 70 * 2 ** 123')
    cases = list(range(3, 2048, 2)) + [29298405119, 35140604398799008052524135]
    for n in cases:
        B = horizon(n, 12)
        q = (1 << B) // n
        if not q % 2:
            q -= 1
        r = q * n - (1 << B)
        require(q > 0 and r < 0 and r % 2 and (-r < 2 * n), 'q > 0 and r < 0 and r % 2 and (-r < 2 * n)')
        require(max(q, -r) ** 12 <= 1 << 11 * B, 'max(q, -r) ** 12 <= 1 << 11 * B')
        require(q * n - r == 1 << B, 'q * n - r == 1 << B')
    out['negative_rational_centers'] = len(cases)
    require(not rank_jump(9, 1)['descends'], "not rank_jump(9, 1)['descends']")
    out['P1_failure'] = dict(n=9, successors=[7, 11, 17], ranks=[rank(n, 1) for n in [9, 7, 11, 17]])
    out['signed_dependent_face'] = dict(n=17, s=1, R=2, u=1, c=1, cprime=3, q=-1, bprime=2)
    return out

def scan(bound):
    nxt = {1: 1}
    for m in range(3, bound, 2):
        x = m
        path = set()
        steps = 0
        while x not in nxt:
            path.add(x)
            y, v = step(x)
            nxt[x] = y
            x = y
            steps += 1
            require(steps < 100000, 'steps < 100000')
        require(x not in path, 'x not in path')
    lam = {n: local(n, 8)[0] for n in nxt}
    xs = {n: max(0, 19 - 10 * step(n)[1] + lam[s] - lam[n]) for n, s in nxt.items()}
    starts = []
    endpoints = []
    jumps = []
    rcache = {n: n ** 10 << l for n, l in lam.items()}
    jump_worst = (0, None)
    for n in xs:
        if not xs[n]:
            continue
        x, A = (n, 0)
        h = step(n)[1] + horizon(nxt[n], 8)
        for t in range(1, h + 2):
            x, v = step(x)
            A += v
            if A > h:
                jumps.append(n)
                break
            if rcache[x] < rcache[n]:
                jump_worst = max(jump_worst, (t, n))
                break
        s = nxt[n]
        while xs[s]:
            s = nxt[s]
        if s >= n:
            endpoints.append((n, s))
        y = s
        while y != 1 and (not xs[y]):
            y = nxt[y]
        if y != 1 and y >= n:
            starts.append((n, y))
    return dict(bound=bound, distinct=len(xs), events=sum((x > 0 for x in xs.values())), endpoint_nondecrease_count=len(endpoints), endpoint_examples=sorted(endpoints)[:8], next_run_nondecrease_count=len(starts), next_run_examples=sorted(starts)[:8], rank_jump_failures=len(jumps), rank_jump_examples=sorted(jumps)[:8], longest_first_rank_jump=jump_worst)
