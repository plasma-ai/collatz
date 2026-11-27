"""Exact first tests of unit rank-cut bounds on the joint normal forms."""
from .checks import need
from fractions import Fraction as F
import itertools
import json
import random
from pathlib import Path
import sys
from .joint import LEDGER, branch, cumulative, normal_form, quot, rho, exact_source

def values(a):
    return [F(3 + 2 * j) + 2 * s for j, s in enumerate(cumulative(a))]

def cut_bounds(a):
    s = a[0]
    for j, x in enumerate(a[1:], 1):
        if 2 * x > j - 1 + s:
            return False
        s += x
    return True

def height_bound(a):
    y = values(a)
    return y[0] <= F(23, 5) or 16 * y[-1] >= 27 * y[0] + 23

def check(a, d):
    a = list(map(F, a))
    K = len(a)
    C = cumulative(a)
    kind, lam = branch(quot(a, 2 * d) + quot(C, 2 * d), quot(a, 3 * d) + quot(C, 3 * d))
    if kind != 'noncentral':
        return None
    form = normal_form(a, d, lam)
    if not cut_bounds(a) or not height_bound(a):
        return None
    beta = 2 * lam / (2 * lam - 3)
    b = quot(a, d)
    t = [rho(x, 3) - rho(x, 2) for x in b]
    active = [j for j, x in enumerate(t) if x]
    if form == 'small_total':
        crossing = next((j for j, x in enumerate(C) if x >= 3 * d))
        need(crossing > 0, 'crossing > 0')
        prior = C[crossing - 1]
        need(2 * d - F(crossing - 1, 3) <= prior < 2 * d, '2 * d - F(crossing - 1, 3) <= prior < 2 * d')
    elif form == 'one_jump_positive':
        j = active[0]
        if j == 0:
            need(3 * d <= 4 * K - 15, '3 * d <= 4 * K - 15')
        else:
            need(6 * d <= j - 2, '6 * d <= j - 2')
    elif form == 'one_jump_negative':
        j = active[0]
        if j == 0:
            need(17 * d <= 16 * K - 60, '17 * d <= 16 * K - 60')
        else:
            need(5 * d <= j - 2, '5 * d <= j - 2')
    elif form == 'two_units_positive':
        need(all((x.denominator == 1 for x in a)), 'all((x.denominator == 1 for x in a))')
        if t[0] == 2:
            need(18 * d <= 4 * K - 15, '18 * d <= 4 * K - 15')
        elif t[0] == 1:
            need(len(active) == 2 and 3 * d <= active[1] - 2, 'len(active) == 2 and 3 * d <= active[1] - 2')
        else:
            j = active[0]
            need((7 if t[j] == 1 else 15) * d <= j - 2, '(7 if t[j] == 1 else 15) * d <= j - 2')
    if form != 'small_total':
        need(3 * d <= 4 * K - 15, '3 * d <= 4 * K - 15')
    return form

def random_checks():
    rng = random.Random(2608)
    counts = {}
    dependent = 0
    tested = 0
    for _ in range(50000):
        K = rng.randrange(2, 65)
        d = rng.randrange(1, 65)
        form = rng.randrange(5)
        if form == 0:
            a = [0] * K
            for _ in range(rng.randrange(3 * d, 4 * d)):
                a[rng.randrange(K)] += 1
        else:
            mass = rng.randrange(2 * d if form == 1 else d)
            a = [0] * K
            for _ in range(mass):
                a[rng.randrange(K)] += 1
            j = rng.randrange(K)
            if form == 1:
                a[j] += d * rng.choice((4, 10, 16))
            elif form == 2:
                a[j] += d * rng.choice((3, 9, 15))
            elif form == 3:
                a[j] += 2 * d * rng.choice((4, 7, 10))
            else:
                k = rng.choice([i for i in range(K) if i != j])
                beta = rng.choice((4, 10, 16))
                a[j] += d * beta
                a[k] += d * beta
        tested += 1
        result = check(a, d)
        if result:
            dependent += 1
            counts[result] = counts.get(result, 0) + 1
    for K in range(2, 33):
        for d in range(1, 17):
            for jump, cap in ((4, 2), (3, 1), (8, 1)):
                a = [0] * K
                a[0] = jump * d
                for j in range(cap * d - 1):
                    a[1 + j % (K - 1)] += 1
                check(a, d)
                tested += 1
    return dict(tested=tested, passing_cut_height=dependent, forms=counts)

def toy(d):
    need(d % 3 == 2 and d >= 8 and (d & d - 1 == 0), 'd % 3 == 2 and d >= 8 and (d & d - 1 == 0)')
    N = (8 * d - 7) // 3
    if N % 3 == 0:
        N = (8 * d + 5) // 3
    y = [N, 4 * d - 3, 4 * d - 1, 4 * d + 3, 4 * d + 5, 4 * d + 9, 4 * d + 11, 6 * d + 17]
    need(all((x % 2 and x % 3 for x in y)), 'all((x % 2 and x % 3 for x in y))')
    need(y == sorted(set(y)) and N % 4 == 3, 'y == sorted(set(y)) and N % 4 == 3')
    need((3 * N + 1) // 2 in y, '(3 * N + 1) // 2 in y')
    need((3 * y[-2] + 1) // 2 == y[-1], '(3 * y[-2] + 1) // 2 == y[-1]')
    a = [F(y[0] - 3, 2)] + [F(v - u, 2) - 1 for u, v in zip(y, y[1:])]
    need(sum(a) == 3 * d and check(a, d) == 'small_total', "sum(a) == 3 * d and check(a, d) == 'small_total'")
    need(cut_bounds(a) and height_bound(a), 'cut_bounds(a) and height_bound(a)')
    failures = []
    for x in y:
        z = 3 * x + 1
        e = 0
        while z % 2 == 0:
            z //= 2
            e += 1
        if z not in y:
            failures.append(dict(x=x, e=e, next=z))
    need(failures, 'failures')
    return dict(d=d, y=y, a=[int(x) for x in a], kind='N0', failures=failures)

def central_localization(src, d):
    a = src['a']
    order = src['order']
    M = 12 * d
    R = sum((rho(x, 6 * d) for x in a))
    H = [F(0)] * len(a)
    s = 0
    for j, i in enumerate(order):
        s += rho(a[j], 6 * d)
        H[i] = 3 + 2 * j + 2 * s
    k = [F(x - 1, M) for x in LEDGER.ROWS.apply_A(src['word'], H, 3)]
    if R >= 2 * d:
        return None
    need(all((x.denominator == 1 for x in k)), 'all((x.denominator == 1 for x in k))')
    need(len(a) <= 4 * d - 5, 'len(a) <= 4 * d - 5')
    neg = [i for i, x in enumerate(k) if x < 0]
    for i in neg:
        e = src['word'][i]
        hn = H[(i + 1) % len(a)]
        need(e >= 2 and H[i] >= 4 * d + 9, 'e >= 2 and H[i] >= 4 * d + 9')
        need(2 ** e * hn <= 6 * len(a) - 2, '2 ** e * hn <= 6 * len(a) - 2')
    floors = all((x >= rho(x, 6 * d) for x in a))
    if src['c'] == 1 and floors and any((y != h for y, h in zip(src['y'], H))):
        need(neg, 'neg')
    return dict(R=R, negative_rows=neg, unit_floors=floors, H=H, k=k)

def main():
    sources = LEDGER.main()
    checked = 0
    for src in sources:
        if src['m'] != 3 or src['c'] != 1 or min(src['y']) <= 1:
            continue
        need(cut_bounds(src['a']) and height_bound(src['a']), "cut_bounds(src['a']) and height_bound(src['a'])")
        checked += 1
    c = 362881
    control = exact_source('compressed_clearing', [1, 1, 1, 4, 2], 3, c)
    rec = central_localization(control, 252)
    need(rec and (not rec['negative_rows']), "rec and (not rec['negative_rows'])")
    unit = exact_source('unit_normalization', [1, 1, 1, 4, 2])
    urec = central_localization(unit, 252)
    need(urec and (not urec['unit_floors']) and (not urec['negative_rows']), "urec and (not urec['unit_floors']) and (not urec['negative_rows'])")
    out = dict(random=random_checks(), unit_sources=checked, toys=[toy(2 ** m) for m in (3, 5, 7, 9, 11, 21)], central_control=rec, central_unit_normalization=urec)
    return out

def descent_certificate():
    checked = 0
    for K in range(5, 13):
        candidates = [h for h in range(7, (6 * K - 2) // 4 + 1, 2) if h % 4 == 3 and h % 3]
        need(set(candidates) <= {7, 11}, 'set(candidates) <= {7, 11}')
        for d in (8, 16, 32, 2 ** 20):
            M = 12 * d
            cap = 4 * d + 2 * K - 1
            for start in candidates:
                h = start
                path = [h]
                for _ in range(4):
                    n = 3 * h + 1
                    e = 0
                    while n % 2 == 0:
                        n //= 2
                        e += 1
                    need(M % 2 ** (e + 1) == 0, 'M % 2 ** (e + 1) == 0')
                    modulus = M // 2 ** e
                    lo = (7 - n + modulus - 1) // modulus
                    hi = (cap - n) // modulus
                    candidates_next = [n + modulus * k for k in range(lo, hi + 1) if (n + modulus * k > h) == (e == 1) and n + modulus * k != h]
                    if n < 7:
                        need(not candidates_next, 'not candidates_next')
                        break
                    need(candidates_next == [n], 'candidates_next == [n]')
                    h = n
                    path.append(h)
                else:
                    raise ValueError(str(path))
                checked += 1
    out = dict(checked=checked, lengths=[5, 12], large_scales=[8, 16, 32, 2 ** 20], paths=[[7, 11, 17, 13, 5], [11, 17, 13, 5]], conclusion='No nonzero unit central state with full floors and K<=12; d<8 uses the exhaustive graph.')
    return out
