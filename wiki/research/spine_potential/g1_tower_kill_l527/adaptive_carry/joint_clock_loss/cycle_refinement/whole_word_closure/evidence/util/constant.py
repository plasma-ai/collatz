"""Exact fixed-exponent minima and finite strict-run census."""
from array import array
from math import gcd, isqrt, log2, prod
from .common import require

def floor_sum(n, m, a, b):
    """sum(floor((a*i+b)/m), i=0..n-1), including signed a,b."""
    qa, a = divmod(a, m)
    qb, b = divmod(b, m)
    ans = qa * n * (n - 1) // 2 + qb * n
    while True:
        if a >= m:
            ans += (n - 1) * n * (a // m) // 2
            a %= m
        if b >= m:
            ans += n * (b // m)
            b %= m
        y = a * n + b
        if y < m:
            return ans
        n = y // m
        b = y % m
        m, a = (a, m)

def count_residues(lo, hi, mod, a, rmax):

    def prefix(n):
        return floor_sum(n, mod, a, 0) - floor_sum(n, mod, a, -rmax - 1)
    return prefix(hi + 1) - prefix(lo)

def two_edge(q, d, k, sign=1):
    qa, b2 = (q ** d, 2 ** k)
    require(sign * (b2 - qa) > 0, 'exact arithmetic obligation')
    a, b = sorted((qa, b2))
    gap = b - a
    best = gap * gap
    banks = [1, 1]
    tolls = [gap, gap]
    calls = leaves = 0
    coeff = -2 * a % gap

    def visit(lo, hi):
        nonlocal best, banks, tolls, calls, leaves
        calls += 1
        if lo > hi:
            return
        z = 2 * (a + b) * lo
        rmax = min(gap - 1, (isqrt(z * z + 4 * (best - 1)) - z) // 2)
        if rmax < 1 or count_residues(lo, hi, gap, coeff, rmax) == 0:
            return
        if lo == hi:
            leaves += 1
            r = coeff * lo % gap
            if not 1 <= r <= rmax:
                return
            diff = 2 * lo
            m = (a * diff + r) // gap
            n = m + diff
            if gcd(m * n, 2 * q) != 1:
                return
            cs = [b * n - a * m, b * m - a * n]
            p = prod(cs)
            require(p > 0, 'exact arithmetic obligation')
            if p < best:
                best, banks, tolls = (p, [m, n], cs)
            return
        mid = (lo + hi) // 2
        visit(lo, mid)
        visit(mid + 1, hi)
    visit(1, (best - 2) // (2 * (a + b)))
    if sign == -1:
        tolls = [qa * banks[i] - b2 * banks[(i + 1) % 2] for i in range(2)]
    require(all((c > 0 and gcd(c, 2 * q) == 1 for c in tolls)), 'exact arithmetic obligation')
    require(prod(tolls) == best, 'exact arithmetic obligation')
    require(all((b2 * banks[(i + 1) % 2] == qa * banks[i] + sign * tolls[i] for i in range(2))), 'exact arithmetic obligation')
    return dict(q=q, sign=sign, D=d, K=k, t=2, minimum_product=best, stationary_product=gap ** 2, banks=banks, tolls=tolls, mean=0.99 * k - log2(best) / 2, boxes=calls, leaves=leaves)

def product_search(q, d, k, t):
    a, b = (q ** d, 2 ** k)
    require(b > a, 'exact arithmetic obligation')
    gap = b - a
    modulus = b ** t - a ** t
    weights = [a ** (t - 1 - i) * b ** i for i in range(t)]
    inverse = pow(weights[-1], -1, modulus)
    best = gap ** t
    tolls = [gap] * t
    visited = 0
    if t == 1:
        return dict(q=q, D=d, K=k, t=t, minimum_product=best, tolls=tolls, visited=1)

    def descend(cs, p, total, floor):
        nonlocal best, tolls, visited
        pos = len(cs)
        if pos == t - 1:
            visited += 1
            c = -total * inverse % modulus
            if c < floor or c == 0 or gcd(c, 2 * q) != 1 or (p * c >= best):
                return
            trial = cs + [c]
            s = sum((w * c0 for w, c0 in zip(weights, trial, strict=True)))
            if s % modulus:
                raise AssertionError('closure')
            m = s // modulus
            banks = [m]
            for c0 in trial:
                m, r = divmod(a * m + c0, b)
                if r or gcd(m, 2 * q) != 1:
                    return
                banks.append(m)
            require(banks[-1] == banks[0] and min(banks) > 0, 'exact arithmetic obligation')
            best = p * c
            tolls = trial
            return
        remaining = t - pos - 1
        bound = (best - 1) // (p * floor ** remaining)
        for c in range(floor, bound + 1):
            if gcd(c, 2 * q) == 1:
                descend(cs + [c], p * c, total + weights[pos] * c, floor)
    for c in range(1, gap + 1):
        if gcd(c, 2 * q) == 1:
            descend([c], c, weights[0] * c, c)
    return dict(q=q, D=d, K=k, t=t, minimum_product=best, tolls=tolls, visited=visited, mean=0.99 * k - log2(best) / t)

def root_floor(n, p):
    lo, hi = (0, 1 << (n.bit_length() + p - 1) // p)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid ** p <= n:
            lo = mid
        else:
            hi = mid
    return lo

def runs(d, k, limit):
    a, b = (3 ** d, 2 ** k)
    require(a < b, 'exact arithmetic obligation')
    gap = b - a
    bound = root_floor(2 ** (99 * k) - 1, 100)
    allrun = array('I', [0]) * (limit + 1)
    paidrun = array('I', [0]) * (limit + 1)
    record = [0, 0]
    starts = [None, None]
    for m in range(1, limit + 1, 2):
        if m % 3 == 0:
            continue
        n = (a * m + b - 1) // b
        if n >= m or n % 2 == 0 or n % 3 == 0:
            continue
        c = b * n - a * m
        require(0 < c < b, 'exact arithmetic obligation')
        allrun[m] = allrun[n] + 1
        if c <= bound:
            paidrun[m] = paidrun[n] + 1
        for j, score in enumerate((allrun[m], paidrun[m])):
            if score > record[j]:
                record[j] = score
                starts[j] = m
    paths = []
    for start, score in zip(starts, record, strict=True):
        path = []
        m = start
        if m is not None:
            for _ in range(score):
                n = (a * m + b - 1) // b
                path.append([m, n, b * n - a * m])
                m = n
        paths.append(path)
    return dict(D=d, K=k, limit=limit, stationary_bank_one_toll=gap, stationary_positive_loss=gap <= bound, positive_loss_toll_max=bound, longest_strict_legal=record[0], longest_strict_positive_loss=record[1], starts=starts, paths=paths)

def checks():
    for mod in range(1, 15):
        for a in range(-mod, mod):
            for b in range(-mod, mod):
                require(floor_sum(10, mod, a, b) == sum(((a * i + b) // mod for i in range(10))), 'exact arithmetic obligation')
    for d, k in [(1, 2), (1, 4), (2, 4), (3, 5), (4, 7), (5, 8)]:
        row = two_edge(3, d, k)
        a, b = (3 ** d, 2 ** k)
        gap = b - a
        q = gap * gap
        brute = q
        for m in range(1, q // gap + 1, 2):
            if m % 3 == 0:
                continue
            for n in range(m, q // gap + 1, 2):
                if n % 3 == 0:
                    continue
                cs = [b * n - a * m, b * m - a * n]
                if min(cs) > 0:
                    brute = min(brute, prod(cs))
        require(row['minimum_product'] == brute, (row, brute))
