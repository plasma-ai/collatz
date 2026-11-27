"""The exact pd-run deposit ledger and its all-cut countercontrol.

These are literal formal words. No ordinary infinite realizer is asserted.
"""
from .common import need, ASSETS, OUTPUT
import json
import random
from fractions import Fraction as Q
from math import ceil, isqrt
from pathlib import Path

def depth(word):
    a = [0] * len(word)
    r = 0
    for i in range(len(word) - 1, -1, -1):
        r = r + 1 if word[i] else 0
        a[i] = r
    return a

def check(word):
    a = depth(word)
    score = [3 * r - 2 * t for t, r in enumerate(a)]
    pd = []
    top = -10 ** 100
    for t in range(len(word) - 1, -1, -1):
        if score[t] >= top:
            pd.append(t)
            top = score[t]
    pd = set(pd)
    anchors = [t for t in range(len(word)) if word[t] and (not t or not word[t - 1])]
    pa = [t for t in anchors if t in pd]
    checked = []
    for s, t in zip(pa, pa[1:]):
        e = s + a[s]
        q = score[t] + 2 * e
        if q <= 0:
            continue
        middle = [u for u in anchors if e <= u < t]
        A = sum((a[u] for u in middle))
        B = len(middle)
        E = t - e - A
        need(E >= B + 1 and A >= B, 'E >= B + 1 and A >= B')
        actual = min((a[u] for u in range(s, e) if u in pd))
        need(actual == ceil(Q(q, 5)), 'actual == ceil(Q(q, 5))')
        need(2 * (A + E) == 3 * a[t] - q, '2 * (A + E) == 3 * a[t] - q')
        O = A + a[t]
        D = B + 1
        need(3 * O - 7 * D == q - 5 + 5 * (A - B) + 2 * (E - B - 1), '3 * O - 7 * D == q - 5 + 5 * (A - B) + 2 * (E - B - 1)')
        checked.append((s, t, q))
    return checked

def near_extreme(k):
    word = []
    starts = []
    for s in range(1, k + 1):
        root = isqrt(s)
        a = root + (root * root < s)
        starts.append(len(word))
        word += [1] * (4 * s) + [0] + [1, 0] * (3 * s - a)
    return (word, starts)

def bursts(k):
    rs = [4 * ceil(Q(3, 2) ** s) for s in range(1, k + 2)]
    word = []
    starts = []
    pre = []
    ends = []
    O = E = D = 0
    for s in range(1, k + 1):
        r, nxt = (rs[s - 1], rs[s])
        starts.append(len(word))
        word += [1] * r
        O += r
        ends.append((s, O, E, D))
        b = (3 * nxt - 5 * s - 3) // 4
        need(b >= 0, 'b >= 0')
        q = 3 * nxt - 2 * (1 + 2 * b)
        need(5 * s < q <= 5 * s + 4 and q < 5 * r, '5 * s < q <= 5 * s + 4 and q < 5 * r')
        word += [0] + [1, 0] * b
        E += b + 1
        O += b
        D += b + 1
        pre.append((s, O, E, D))
    word += [1] * rs[k] + [0]
    return (word, starts, pre, ends)

def main():
    rng = random.Random(317)
    total = 0
    for _ in range(500):
        word = [rng.randrange(2) for _ in range(100)] + [0]
        total += len(check(word))
    w, starts = near_extreme(80)
    tests = check(w + [1] * 324 + [0])
    need(all((s in starts for s, t, q in tests if s < starts[-1])), 'all((s in starts for s, t, q in tests if s < starts[-1]))')
    rows = []
    for kind, k in [('near_extreme', 80), ('bursts', 16)]:
        if kind == 'near_extreme':
            w, starts = near_extreme(k)
            w += [1] * (4 * (k + 1)) + [0]
        else:
            w, starts, pre, ends = bursts(k)
        a = depth(w)
        O = E = D = 0
        last = 1
        for t, b in enumerate(w):
            if b:
                O += 1
            else:
                E += 1
                D += bool(last)
            last = b
            if t + 1 in [s + a[s] for s in starts]:
                need(7 * D <= 3 * O, '7 * D <= 3 * O')
        found = check(w)
        total += len(found)
        rows.append(dict(kind=kind, checked_windows=len(found)))
    O = E = D = 0
    count_rows = []
    for s in range(1, 101):
        r = 4 * ceil(Q(3, 2) ** s)
        nxt = 4 * ceil(Q(3, 2) ** (s + 1))
        O += r
        end = Q(D, O)
        b = (3 * nxt - 5 * s - 3) // 4
        O += b
        E += b + 1
        D += b + 1
        if s in [10, 20, 40, 100]:
            count_rows.append(dict(s=s, at_deep_end=str(end), before_next_deep=str(Q(D, O)), even_over_odd=str(Q(E, O))))
    need(abs(float(Q(D, O)) - 9 / 17) < 1e-09, 'abs(float(Q(D, O)) - 9 / 17) < 1e-09')
    need(abs(float(end) - 3 / 7) < 1e-09, 'abs(float(end) - 3 / 7) < 1e-09')
    output = dict(exact_windows=total, word_tests=rows, burst_count_tests=count_rows)
    (OUTPUT / 'pd_density.json').write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps(output, indent=2))
if __name__ == '__main__':
    main()
