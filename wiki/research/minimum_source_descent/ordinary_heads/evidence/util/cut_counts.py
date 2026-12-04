"""Exact finite original-price cut counts; no inference from a capped miss.

Every inverse word stops at its J-th odd inverse.  The source has J odds,
so a head of length t+r has original price 2**r.  Native admission through
this cut depends on the word alone.  Output is a rigorous energy lower
bound, never an upper tail estimate.
"""
import argparse
import json
import random
import time
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
from .words import info, source, follow

class Cap(Exception):
    pass

def counter(residue, odds, length, extra, cap):
    powers = [3 ** j for j in range(odds + 1)]
    nodes = 0

    @lru_cache(None)
    def count(r, j, s):
        nonlocal nodes
        nodes += 1
        if nodes > cap:
            raise Cap
        if not j:
            return int(s == 0)
        if s < j or r % 3 == 0:
            return 0
        if j == 1:
            return int((s - 1) % 2 == (0 if r % 3 == 2 else 1))
        ans = count(2 * r % powers[j], j, s - 1)
        if r % 3 == 2:
            ans += count((2 * r - 1) // 3 % powers[j - 1], j - 1, s - 1)
        return ans

    def words(r, j, s, rev=''):
        if not j:
            if not s:
                yield rev[::-1]
            return
        if s < j or r % 3 == 0:
            return
        if j == 1:
            if count(r, j, s):
                yield (rev + '0' * (s - 1) + '1')[::-1]
            return
        rr = 2 * r % powers[j]
        if count(rr, j, s - 1):
            yield from words(rr, j, s - 1, rev + '0')
        if r % 3 == 2:
            rr = (2 * r - 1) // 3 % powers[j - 1]
            if count(rr, j - 1, s - 1):
                yield from words(rr, j - 1, s - 1, rev + '1')
    rows = []
    try:
        for s in range(odds, length + extra + 1):
            c = count(residue, odds, s)
            if c:
                rows.append((s - length, c))
    except Cap:
        count.cache_clear()
        raise
    return (rows, nodes, words, count)

def analyze(bits, extra, cap):
    t, j, c = info(bits)
    mod = 3 ** j
    r = c * pow(2, -t, mod) % mod
    started = time.monotonic()
    try:
        rows, nodes, words, count = counter(r, j, t, extra, cap)
    except Cap:
        return dict(status='cap', length=t, odds=j, seconds=time.monotonic() - started)
    lower = sum((F(4) ** (-rr) * number for rr, number in rows))
    strict = [rr for rr, num in rows if rr < 0]
    out = dict(status='complete', length=t, odds=j, nodes=nodes, counts=rows, energy_lower=str(lower), energy_float=float(lower), strict_price=bool(strict), equal_clock_tie=False, seconds=time.monotonic() - started)
    candidates = []
    if strict:
        candidates.append(next(words(r, j, t + min(strict))))
    at_same = next((num for rr, num in rows if rr == 0), 0)
    if at_same <= 1000:
        same = list(words(r, j, t))
        if same:
            h = max(same, key=lambda w: info(w)[2])
            if info(h)[2] > c:
                out['equal_clock_tie'] = True
                candidates.append(h)
    out['witnesses'] = []
    for h in candidates:
        ss, oo, ch = info(h)
        if not oo == j:
            raise ValueError('Exact obligation: oo == j')
        p = F(2) ** (ss - t)
        q = (p * c - ch) / 3 ** j
        ns = []
        for lift in (0, 1, 7):
            n = source(bits) + lift * 2 ** t
            b = p * n + q
            if not (b.denominator == 1 and b > 0):
                raise ValueError('Exact obligation: b.denominator == 1 and b > 0')
            if not follow(n, bits) == follow(int(b), h):
                raise ValueError('Exact obligation: follow(n, bits) == follow(int(b), h)')
            ns.append(dict(n=str(n), b=str(b)))
        out['witnesses'].append(dict(head=h, price=str(p), offset=str(q), ordinary=ns))
    count.cache_clear()
    return out

def small_checks():
    checks = 0
    for j in range(1, 5):
        for s in range(j, 9):
            got = {}
            for tail in product('01', repeat=s - 1):
                h = '1' + ''.join(tail)
                if h.count('1') != j:
                    continue
                _, _, c = info(h)
                r = c * pow(2, -s, 3 ** j) % 3 ** j
                got[r] = got.get(r, 0) + 1
            for r in range(3 ** j):
                rows, _, _, count = counter(r, j, s, 0, 100000)
                actual = next((n for d, n in rows if d == 0), 0)
                if not actual == got.get(r, 0):
                    raise ValueError('Exact obligation: actual == got.get(r, 0)')
                count.cache_clear()
                checks += 1
    return checks

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--extra', type=int, default=8)
    ap.add_argument('--cap', type=int, default=300000)
    ap.add_argument('--samples', type=int, default=12)
    ap.add_argument('--blocks', type=int, default=16)
    ap.add_argument('--output', required=True)
    args = ap.parse_args()
    checked = small_checks()
    rng = random.Random(42971)
    tapes = [('A_tail', 'A' * args.blocks), ('gap2_A_tail', ('AAABBBA' + 'A' * args.blocks)[:args.blocks]), ('short_ABBB', ('AAA' + 'BBBA' * args.blocks)[:args.blocks]), ('sparse_A', ('AAA' + ''.join(('B' + 'A' * k for k in range(1, 30))))[:args.blocks])]
    tapes += [(f'random_{i}', 'AAA' + ''.join((rng.choice('AB') for _ in range(args.blocks - 3)))) for i in range(args.samples)]
    checkpoints = [k for k in (3, 4, 5, 7, 10, 14, 20, 28, 40) if k <= args.blocks]
    if args.blocks not in checkpoints:
        checkpoints.append(args.blocks)
    rows = []
    for name, w in tapes:
        row = dict(name=name, word=w, checkpoints=[])
        for k in checkpoints:
            bits = ''.join(('110' if b == 'A' else '101' for b in w[:k]))
            a = analyze(bits, args.extra, args.cap)
            row['checkpoints'].append(dict(blocks=k, **a))
            print(json.dumps(dict(name=name, blocks=k, **{x: a[x] for x in ('status', 'seconds')}, **{x: a[x] for x in ('nodes', 'energy_float', 'strict_price', 'equal_clock_tie') if x in a})), flush=True)
        rows.append(row)
        Path(args.output).write_text(json.dumps(dict(scope=vars(args), small_checks=checked, rows=rows), indent=2) + '\n')
if __name__ == '__main__':
    main()
