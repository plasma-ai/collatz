"""Exact first tests for partial-injection and nested-factor proposals.

No finite test proves an asymptotic statement. All interval endpoints use
Fraction arithmetic.
"""
from fractions import Fraction as F
import json
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'output'

def step(x, a=3, c=1):
    return (a * x + c) // 2 if x & 1 else x // 2

def cylinder_counts(z, a=3, nmax=40):
    rows = [(F(z), F(a * z), '')]
    counts = [1]
    for n in range(1, nmax + 1):
        nxt = []
        for lo, hi, w in rows:
            l, h = (max(lo, F(z)), min(hi, 2 * F(z) - F(1, a)))
            if l < h:
                nxt.append(((a * l + 1) / 2, (a * h + 1) / 2, w + '1'))
            l, h = (max(lo, 2 * F(z)), min(hi, F(a * z)))
            if l < h:
                nxt.append((l / 2, h / 2, w + '0'))
        rows = sorted(nxt)
        if not all((r[1] <= s[0] for r, s in zip(rows, rows[1:]))):
            raise ValueError('failed exact obligation')
        if not len(rows) <= n + 1:
            raise ValueError('failed exact obligation')
        counts.append(len(rows))
    return counts

def narrow_native(limit, a=3, c=1):
    best = (0, 0, 0)
    for x in range(1, limit):
        path, seen = ([x], {x})
        lo = hi = x
        while True:
            y = step(path[-1], a, c)
            l, h = (min(lo, y), max(hi, y))
            if y in seen or h >= a * l:
                break
            path.append(y)
            seen.add(y)
            lo, hi = (l, h)
        L = len(path) - 1
        n = ((a - 1) * lo - 1).bit_length()
        if not L <= 2 * n:
            raise ValueError((a, c, x, path))
        w = ''.join((str(y & 1) for y in path[:-1]))
        if c == 1:
            for j in range(1, L + 1):
                if not len({w[i:i + j] for i in range(L - j + 1)}) <= j + 1:
                    raise ValueError('failed exact obligation')
        if L > best[0]:
            best = (L, x, lo)
    return best

def nested():
    out = []
    for row in (Path(__file__).resolve().parents[1] / 'assets' / 'dyadic_3p1.txt').read_text().splitlines():
        Y, L, _, x, _ = map(int, row.split())
        q = Y.bit_length() - 1
        if q < 20:
            continue
        path = [x]
        while path[-1] < Y:
            path.append(step(path[-1]))
        if not len(path) - 1 == L:
            raise ValueError('failed exact obligation')
        z = min(path[:-1])
        w = ''.join((str(v & 1) for v in path[:-1]))
        counts = [len({w[i:i + n] for i in range(L - n + 1)}) for n in range(q, q + 9)]
        if not counts == [L - n + 1 for n in range(q, q + 9)]:
            raise ValueError('failed exact obligation')
        pure = F(7, 5)
        sites = []
        bits = []
        for j in range(q + 8):
            b = int(pure < 2)
            if 2 < pure < F(29, 10) and j + 1 < q + 8:
                sites.append(j)
            bits.append(b)
            pure = pure * (F(3, 2) if b else F(1, 2))
        if not all((bits[j:j + 2] == [0, 1] for j in sites)):
            raise ValueError('failed exact obligation')
        if not all((k >= j + 2 for j, k in zip(sites, sites[1:]))):
            raise ValueError('failed exact obligation')
        variants = 1 << len(sites)
        for mask in range(variants):
            v = F(7 * z, 5)
            bb = bits.copy()
            for k, j in enumerate(sites):
                if mask >> k & 1:
                    bb[j:j + 2] = [1, 0]
            for b in bb:
                if not z <= v < Y:
                    raise ValueError('failed exact obligation')
                v = (3 * v + 1) / 2 if b else v / 2
            if not z <= v < Y:
                raise ValueError('failed exact obligation')
        out.append(dict(q=q, L=L, z=z, nested_factors=counts, exact_real_variants=variants, variant_length=q + 8))
    return out

def main():
    counts = {}
    for a in (3, 5):
        for z in (1, 2, 3, 7, 31, 257, 65537):
            counts[f'{a},{z}'] = cylinder_counts(z, a)
    native = {f'{a},{c}': narrow_native(1 << 16, a, c) for a, c in ((3, 1), (5, 1), (3, -1))}
    out = dict(partial_injection=counts, native=native, nested=nested())
    (HERE / 'attack_tests.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(dict(native=native, nested=out['nested']), indent=2))
if __name__ == '__main__':
    main()
