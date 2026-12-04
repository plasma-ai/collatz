"""Exact reverse-tree tests. Every path is a native ancestor, not chosen future bits."""
from fractions import Fraction
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
N0, DN = (181549864782, 188286357654)

def negative_tree(K=24, slack=6):
    rows = []
    states = [(10, 0, ())]
    for k in range(1, K + 1):
        new = []
        cap = 3 * k // 2 + slack
        for d, s, word in states:
            if d % 3 == 0:
                continue
            for a in range(1, cap - s + 1):
                num = (1 << a) * d + 1
                if num % 3:
                    continue
                dn = num // 3
                sn = s + a
                need('2 * sn - 3 * k >= -2', 2 * sn - 3 * k >= -2)
                new.append((dn, sn, word + (a,)))
        states = new
        best = min(states, key=lambda row: row[1])
        rows.append(dict(k=k, count=len(states), min_s=best[1], d=best[0], word=best[2], cap=cap))
    return rows

def anchor_tree(precision=24, max_s=40):
    mod = 3 ** precision
    rX = pow(2, N0, mod)
    need('pow(2, DN, mod) == 1', pow(2, DN, mod) == 1)
    root = (4 * rX - 5) % mod
    stack = [(0, 0, 0, root, ())]
    total = 0
    by_k = {}
    cheap = []
    record = None
    while stack:
        k, s, c, r, word = stack.pop()
        total += 1
        coeff = Fraction(4 * (1 << s), 3 ** k)
        orig = Fraction(1 << 36, 3 ** 23)
        if record is None or coeff < record['coefficient']:
            record = dict(k=k, s=s, c=c, word=word, coefficient=coeff, residue=r)
        item = by_k.setdefault(k, dict(count=0, min_s=s))
        item['count'] += 1
        item['min_s'] = min(item['min_s'], s)
        if coeff < orig:
            cheap.append(dict(k=k, s=s, c=c, word=word, coefficient=str(coeff), residue=r))
        if k == precision or r % 3 == 0:
            continue
        modulus = 3 ** (precision - k - 1)
        for a in range(1, max_s - s + 1):
            num = (1 << a) * r - 1
            if num % 3:
                continue
            cn = (1 << a) * c + 3 ** k
            rn = num // 3 % modulus
            stack.append((k + 1, s + a, cn, rn, word + (a,)))
    record['coefficient'] = str(record['coefficient'])
    return dict(precision=precision, max_s=max_s, total=total, counts=by_k, cheapest=record, cheaper_than_original=cheap)

def actual_anchor(j, precision=128, ceiling=32, node_cap=200000):
    N = N0 + DN * j
    mod = 3 ** precision
    root = (4 * pow(2, N, mod) - 5) % mod
    stack = [(0, 0, 0, root, ())]
    total = 0
    best = Fraction(4)
    best_row = None
    leaves = dict(precision=0, divisible3=0, ceiling=0)
    orig_a = Fraction(1 << 36, 3 ** 23)
    orig_b = Fraction(17 * (1 << 30), 3 ** 23) - 4
    while stack and total < node_cap:
        k, s, c, r, word = stack.pop()
        total += 1
        a = Fraction(1 << s + 2, 3 ** k)
        b = 1 - Fraction(5 * (1 << s) + c, 3 ** k)
        if a < best:
            best = a
            best_row = dict(k=k, s=s, c=c, word=word, residue=r)
        if a <= orig_a and (orig_a - a) * (1 << 1024) + orig_b - b > 0:
            need('a * (1 << 1024) + b > 1', a * (1 << 1024) + b > 1)
            return dict(j=j, precision=precision, ceiling=ceiling, count=total, paid=dict(k=k, s=s, c=c, word=word, coefficient=str(a), price_constant=str(b)), leaves=leaves)
        # Certify every rejected node at every real X>=2**1024, rather than
        # treating failure of a sufficient acceptance condition as exclusion.
        need('unpaid node is positive and no cheaper for every original size',
             a * (1 << 1024) + b > 1 and a >= orig_a
             and (a-orig_a) * (1 << 1024) + b-orig_b >= 0)
        if k == precision:
            leaves['precision'] += 1
            continue
        if r % 3 == 0:
            leaves['divisible3'] += 1
            continue
        next_mod = 3 ** (precision - k - 1)
        children = []
        aa = 1
        while 1 << s + aa + 2 <= ceiling * 3 ** (k + 1):
            num = (1 << aa) * r - 1
            if num % 3 == 0:
                children.append((k + 1, s + aa, (1 << aa) * c + 3 ** k, num // 3 % next_mod, word + (aa,)))
            aa += 1
        if not children:
            leaves['ceiling'] += 1
        stack.extend(reversed(children))
    return dict(j=j, precision=precision, ceiling=ceiling, count=total, paid=None, complete=not stack, best=str(best), best_state=best_row, leaves=leaves)
from .common import need
