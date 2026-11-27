"""Constructive common-frequency test of geometric stopped staircases.

The search uses an exact integer lattice, then checks every retained witness
directly against one frequency and an explicit positive-probability Pascal
word. LLL and the bounded coefficient enumeration are discovery tools only;
absence of a witness is not a nonexistence certificate.
"""
from __future__ import annotations
import itertools
import json
import math
import random
from pathlib import Path
from sympy import Matrix
OUT = Path(__file__).resolve().parents[1] / 'output' / 'staircase.json'
SIGMA = math.log2(3)
X = 2 - math.sqrt(4 - 2 * SIGMA)

def word_between(jump, height):
    if jump == 1:
        return [3] if height == 3 else None
    extra = height - (2 * jump + 1)
    if extra < 0 or extra == 1:
        return None
    return [2 + extra] + [2] * (jump - 2) + [3]

def geometry(n, K, fraction, gap, offset):
    c, e = (1, 3)
    rows = []
    for i in range(K):
        N = n - 2 * c + 2
        d = round(fraction * N) + offset
        if N < 3 or d < 0:
            return None
        radius = 3 ** N // (128 * 2 ** d)
        if radius < 1:
            return None
        rows.append(dict(column=c, entry=e, conductor=N, depth=d, top=e + d, radius=radius))
        if i < K - 1:
            jump = max(2, round((d + gap) / 4))
            if word_between(jump, d + gap) is None:
                return None
            c += jump
            e += d + gap
    return rows

def candidate(n, rows):
    K = len(rows)
    basis = []
    for j in range(K - 1):
        basis.append([2 ** (rows[j]['top'] - rows[i]['top']) * 3 ** rows[j + 1]['conductor'] if i <= j else 0 for i in range(K)])
    basis.append([2 ** (rows[-1]['top'] - row['top']) for row in rows])
    bits = [row['radius'].bit_length() - 1 for row in rows]
    scales = [2 ** (max(bits) - b) for b in bits]
    reduced = Matrix([[a * scales[i] for i, a in enumerate(row)] for row in basis]).lll()
    short = [[int(reduced[j, i]) // scales[i] for i in range(K)] for j in range(K)]
    if not all((int(reduced[j, i]) % scales[i] == 0 for j in range(K) for i in range(K))):
        raise ArithmeticError('Finite obligation failed: all((int(reduced[j, i]) % scales[i] == 0 for j in range(K) for i in range(K)))')
    for coefficients in itertools.product(range(-2, 3), repeat=K):
        if not any(coefficients):
            continue
        rho = [sum((coefficients[j] * short[j][i] for j in range(K))) for i in range(K)]
        if any((abs(a) > row['radius'] or a % 2 == 0 or a % 3 == 0 for a, row in zip(rho, rows))):
            continue
        xi = rho[0] * pow(2, rows[0]['top'] - 1, 3 ** n) % 3 ** n
        word = []
        c = e = 0
        for row in rows:
            piece = word_between(row['column'] - c, row['entry'] - e)
            if not piece is not None:
                raise ArithmeticError('Finite obligation failed: piece is not None')
            word += piece
            c, e = (row['column'], row['entry'])
        if len(word) > n // 2:
            continue
        word += [2] * (n // 2 - len(word))
        found = []
        height = 0
        top = -1
        for c, b in enumerate(word, 1):
            height += b
            if b != 3 or height <= top:
                continue
            N = n - 2 * c + 2
            q = 3 ** N
            r = (xi * pow(2, 1 - height, q) + q // 2) % q - q // 2
            if 128 * abs(r) > q:
                continue
            d = (abs(r) & -abs(r)).bit_length() - 1
            top = height + d
            found.append(dict(column=c, entry=height, depth=d, top=top, numerator=str(r)))
        if not [(r['column'], r['entry'], r['depth']) for r in rows] == [(r['column'], r['entry'], r['depth']) for r in found]:
            raise ArithmeticError("Finite obligation failed: [(r['column'], r['entry'], r['depth']) for r in rows] == [(r['column'], r['entry'], r['depth']) for r in found]")
        return dict(n=n, xi=str(xi), geometry=rows, cores=[str(a) for a in rho], word=word, checked_entries=found, total_depth=sum((row['depth'] for row in rows)), excess=sum((row['depth'] for row in rows)) - SIGMA * n)
    return None

def main():
    rng = random.Random(20261024)
    summary = []
    attempts = 0
    for n in [30, 40, 60, 80, 120, 200]:
        best = None
        by_entries = {}
        valid = found = 0
        descriptions = []
        for K in [2, 3]:
            for fraction in [0.65, 0.8, 0.95, X, 1.2, 1.35]:
                for gap in [3, 7, 11, 17]:
                    for offset in [-8, -4, 0]:
                        descriptions.append((K, fraction, gap, offset))
        for _ in range(80):
            descriptions.append((3, X + rng.uniform(-0.25, 0.1), rng.randrange(3, 19), rng.randrange(-8, 1)))
        for K, fraction, gap, offset in descriptions:
            rows = geometry(n, K, fraction, gap, offset)
            if rows is None:
                continue
            valid += 1
            attempts += 1
            bucket = by_entries.setdefault(str(K), dict(valid_geometries=0, witness_geometries=0, best=None))
            bucket['valid_geometries'] += 1
            v = candidate(n, rows)
            if v is None:
                continue
            found += 1
            bucket['witness_geometries'] += 1
            if bucket['best'] is None or v['total_depth'] > bucket['best']['total_depth']:
                bucket['best'] = v
            if best is None or v['total_depth'] > best['total_depth']:
                best = v
        summary.append(dict(n=n, valid_geometries=valid, witness_geometries=found, best=best, by_entries=by_entries))
        print(json.dumps(dict(n=n, valid_geometries=valid, witness_geometries=found, best_depth=None if best is None else best['total_depth'], best_excess=None if best is None else best['excess'])), flush=True)
        OUT.write_text(json.dumps(dict(attempts=attempts, rows=summary), indent=2) + '\n')
if __name__ == '__main__':
    main()
