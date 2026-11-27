"""Reconstruct the two native half-source controls without trusting cached search output."""

def need(condition, message):
    if not condition:
        raise ValueError(message)
from collections import Counter
from math import gcd

def oddpart(n):
    need(n > 0, 'positive odd-part input')
    return n // (n & -n)

def step(n, d):
    v = 3 * n + d
    need(v > 0, 'positive literal numerator')
    e = (v & -v).bit_length() - 1
    need(e >= 1, 'positive valuation')
    return (v >> e, e)

def carry(w):
    c, b = (0, 1)
    for e in w:
        c = 3 * c + b
        b <<= e
    return c

def source(w, d):
    D = 2 ** sum(w) - 3 ** len(w)
    C = carry(w)
    need(D > 0 and D // gcd(D, C) == d, 'full native source conductor')
    need(d * C % D == 0, 'full source determinant admission')
    n = d * C // D
    xs = []
    x = n
    for e in w:
        xs.append(x)
        x, a = step(x, d)
        need(a == e, 'literal source valuation')
    need(x == n and len(set(xs)) == len(w) and (min(xs) > 3 * d), 'primitive closure and source minimum')
    k, r = (len(w) // 2, sum(w) // 2)
    need(len(w) == 2 * k and sum(w) == 2 * r, 'original equal half counts')
    E = 2 ** r + 3 ** k
    need(any((sum((w + w)[i:i + k]) == r and (carry((w + w)[i:i + k]) - carry((w + w)[i + k:i + 2 * k])) % E == 0 for i in range(len(w)))), 'an actual plus-linked equal-clock cut')
    return xs

def orbit(n, d, limit=50000):
    seen = {}
    xs = []
    word = []
    x = n
    for time in range(limit + 1):
        if x in seen:
            t = seen[x]
            return dict(time=time, transient=t, K=time - t, M=max(xs[t:]), minimum=min(xs[t:]), anchor=x, word=word[t:])
        if time == limit:
            return None
        seen[x] = time
        xs.append(x)
        x, a = step(x, d)
        word.append(a)

def seeds(xs):
    return {oddpart(x + y) for i, x in enumerate(xs) for y in xs[i + 1:]}

def maximum_control():
    d = 24917
    w = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 1, 3, 1, 1, 1, 2, 3, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1, 3, 1, 2, 2, 1, 2, 1, 1, 2, 6]
    xs = source(w, d)
    M = max(xs)
    ss = seeds(xs)
    need((len(xs), sum(w), min(xs), M, len(ss)) == (40, 64, 95915, 6942865, 768), 'maximum-control source invariants')
    counts = Counter()
    good = []
    for n in ss:
        r = orbit(n, d)
        need(r is not None, 'all original pair seeds actually close')
        counts[r['K'], r['M']] += 1
        if r['K'] == 1 and r['anchor'] == d:
            continue
        need(r['M'] >= M, 'no eventual nontrivial maximum decrease')
        if (r['K'], r['M']) < (40, M):
            good.append((n, r))
    need(dict(counts) == {(1, 24917): 16, (20, 7077541): 10, (20, 10401157): 2, (20, 11902981): 1, (40, 6942865): 10, (40, 19425289): 2, (40, 29726905): 2, (2937, 32941921): 725}, 'positive odd-part input1')
    need(len(good) == 13 and min((r['time'] for _, r in good)) == 37, 'positive odd-part input4')
    need(oddpart(xs[14] + xs[32]) == 149753, 'positive odd-part input5')
    witness = orbit(149753, d)
    need((witness['transient'], witness['K'], witness['M']) == (49, 20, 7077541), 'positive odd-part input7')
    need(witness['word'] == [1, 1, 2, 1, 1, 1, 2, 3, 4, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 4], 'positive odd-part input8')
    target = witness['word']
    determinant = 2 ** sum(target) - 3 ** len(target)
    need(sum(target) == 32 and witness['minimum'] == 144043, 'maximum-control target clock and minimum')
    need(determinant // gcd(determinant, carry(target)) == d, 'maximum-control full target conductor')
    need((3 * 32 + 1) ** 40 < 2 ** 64 * 32 ** 40, 'positive odd-part input9')
    print('maximum control: all 768 seeds close; 13 period descents; no maximum descent')

def transient_control():
    d = 14303
    w = [1, 1, 1, 1, 3, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 4, 1, 1, 2, 1, 2, 1, 1, 3, 1, 3, 2, 1, 2, 1, 4, 1, 2, 2]
    xs = source(w, d)
    M = max(xs)
    ss = seeds(xs)
    need((len(w), sum(w), min(xs), M, len(ss)) == (34, 54, 635969, 18212155, 552), 'transient-control source invariants')
    goods = []
    for n in ss:
        r = orbit(n, d, 168)
        if r is not None and (r['K'], r['M']) < (34, M) and (not (r['K'] == 1 and r['anchor'] == d)):
            goods.append((n, r))
            need(r['time'] == 168, 'no successful pair certificate before time 168')
    need(goods and oddpart(xs[24] + xs[32]) == 1655723, 'transient-control original phase pair')
    witness = orbit(1655723, d, 168)
    need((witness['transient'], witness['K'], witness['M']) == (151, 17, 6435619), 'transient-control witness transient and target rank')
    target = witness['word']
    need(target == [2, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1, 1, 3, 1, 1, 3], 'complete transient-control target word')
    determinant = 2 ** sum(target) - 3 ** len(target)
    need(sum(target) == 27 and determinant // gcd(determinant, carry(target)) == d, 'transient-control target clock and full conductor')
    print('transient control: all 552 seeds exhausted below step 168; first descent at 151+17')
if __name__ == '__main__':
    maximum_control()
    transient_control()
