"""Exact finite checks; no infinite-source inference from a sample."""

from fractions import Fraction as F
import json
from pathlib import Path

def step(a, c, f):
    e = f ^ (c & 1)
    ap = a + f - e
    k = f + min(a, 0) - min(ap, 0)
    num = 3**k * c + 3**max(-ap, 0) * (1-f) - 3**max(ap, 0) * (1-e)
    if num % 2:
        raise ValueError('nonintegral edge')
    return ap, num // 2


def need(ok, label):
    if not ok:
        raise ValueError(label)


def T(x):
    return (3*x+1)//2 if x & 1 else x//2


def complete(n):
    xs = [n]
    while xs[-1] != 1:
        need(len(xs) < 100000, 'complete orbit cap')
        xs.append(T(xs[-1]))
    ds = [(x+1 & -(x+1)).bit_length()-1 for x in xs]
    D = [3]*len(xs)
    for i in range(len(xs)-2, -1, -1):
        D[i] = max(3*ds[i], D[i+1]-2)
    return xs, ds, D


def pluscarry(w):
    C = 0
    for j, f in enumerate(w):
        C = 3*C if f else C+(1 << j)
    return C


def analyze(item):
    n, length, K, W = (int(item[k]) for k in ('original', 'length', 'K', 'W'))
    xs, ds, D = complete(n)
    X, Y, a, s, rmin = T(n), (n-1)//2, 1, 0, n
    rows = []
    for t in range(min(length+1, len(xs)-1)):
        if abs(a) > K:
            break
        c = 3**max(-a, 0)*(X+1)-3**max(a, 0)*(Y+1)
        rmin = min(rmin, X)
        f, e = X & 1, Y & 1
        rows.append(dict(t=t, a=a, c=c, s=s, X=X, Y=Y, f=f, e=e,
                         D=D[t+1], floor=(rmin >= n)))
        # Swap tracks, including the sign and the lag, before applying
        # the same native recurrence. This is the phase-estimate interface.
        ap, cp = step(-a, -c, e)
        at, ct = step(a, c, f)
        need(ap == -at and cp == -ct, 'symmetric carry dynamics')
        s += f
        a += f-e
        X, Y = T(X), T(Y)
    numerator_count = zero_lift_returns = floor_returns = 0
    max_ratio = F(0)
    for A in range(-K, K+1):
        chosen = []
        for row in rows:
            if row['a'] != A or row['D'] > W:
                continue
            if chosen:
                prev = chosen[-1]
                if 3**(row['s']-prev['s']) < 2**(row['t']-prev['t']+1):
                    continue
            chosen.append(row)
        for lo, hi in zip(chosen, chosen[1:]):
            i, j = lo['t'], hi['t']
            L, weight = j-i, hi['s']-lo['s']
            u, v = [r['f'] for r in rows[i:j]], [r['e'] for r in rows[i:j]]
            need(sum(u) == sum(v) == weight, 'whole two-word weight')
            q, p = 3**max(-A, 0), 3**max(A, 0)
            E = q*pluscarry(u)-p*pluscarry(v)
            need(E == 2**L*hi['c']-3**weight*lo['c'], 'actual signed numerator')
            theta = F(E, 2**L-3**weight)
            max_ratio = max(max_ratio, abs(theta)/((n+1)*3**K))
            numerator_count += 1
            zero_lift_returns += i+1 >= n.bit_length()
            floor_returns += hi['floor']
    selected = 0
    largest_delay = largest_departure_depth = 0
    for B in (0, 1, 7):
        last = None
        for quiet, row in enumerate(rows):
            if abs(row['c']) <= B:
                last = quiet
            if row['D'] > W or last is None:
                continue
            dep = quiet if last == quiet else last+1
            rr = rows[dep]
            need(2*abs(rr['c']) <= 3*B+3**K or dep == quiet,
                 'bounded carry at last departure')
            need(all(abs(z['c']) > B for z in rows[dep:quiet]),
                 'nonlocking interval')
            gap = quiet-dep
            # Exact complete-envelope split at the destination quiet cut.
            pre = max([3*ds[k+1]-2*(k-dep) for k in range(dep, quiet)] or [-1])
            need(D[dep+1] == max(pre, D[quiet+1]-2*gap), 'complete depth split')
            selected += 1
            largest_delay = max(largest_delay, gap)
            largest_departure_depth = max(largest_departure_depth, rr['D'])
    return dict(bits=n.bit_length(), complete_steps=len(xs)-1, paired_steps=len(rows),
                numerator_checks=numerator_count, zero_lift_returns=zero_lift_returns,
                floor_returns=floor_returns, max_center_ratio=str(max_ratio),
                selected_departures=selected, max_delay=largest_delay,
                max_departure_depth=largest_departure_depth)


def finite_histories():
    data = json.loads((Path(__file__).parents[1] / 'assets' / 'inputs.json').read_text())
    witness = data[-1]
    n = int(witness['original'])
    word = list(map(int, witness['input']))
    need(len(word) == witness['length'] + 1, 'original and paired clock lengths')
    z, low = n, n
    for f in word:
        need(z & 1 == f, 'retained original input word')
        z = T(z)
        low = min(low, z)
    need(low == n, 'whole displayed original floor')
    x, y, a = T(n), (n - 1) // 2, 1
    peak = 0
    for _ in range(witness['length']):
        c = 3**max(-a, 0)*(x+1)-3**max(a, 0)*(y+1)
        peak = max(peak, abs(c))
        need(abs(a) <= 2, 'bounded displayed lag')
        a += (x & 1) - (y & 1)
        x, y = T(x), T(y)
    need(a == 1 and x+1 == 3*(y+1) and peak == 9999,
         'large finite excursion returns exactly to zero carry')
    rows = [analyze(item) for item in data]
    need(3**33 < 2**53, 'strict ternary envelope discount')
    need(sum(r['numerator_checks'] for r in rows) > 100, 'nonvacuous return sample')
    return dict(originals=len(data), paired_clocks=sum(r['paired_steps'] for r in rows),
                numerators=sum(r['numerator_checks'] for r in rows),
                post_bit_returns=sum(r['zero_lift_returns'] for r in rows),
                selected_departures=sum(r['selected_departures'] for r in rows),
                excursion_original=n, excursion_peak=peak)
