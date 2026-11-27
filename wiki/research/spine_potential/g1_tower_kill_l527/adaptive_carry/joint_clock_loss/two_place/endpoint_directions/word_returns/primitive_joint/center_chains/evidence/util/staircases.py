"""Finite exhaustive staircase tests, with all coefficient choices in named boxes.

Exact identities, divisibility and degeneracy decisions. Floating logarithms
only rank exploratory scores; exact integer witnesses accompany the maxima.
"""
from itertools import product
from pathlib import Path
import json
import math
HERE = Path(__file__).resolve().parents[1] / 'output'
import sys
BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'packet_trees/evidence/util'))
from common import require

def nondegenerate(xs):
    for mask in range(1, (1 << len(xs)) - 1):
        if sum((x for i, x in enumerate(xs) if mask >> i & 1)) == 0:
            return False
    return True

def census(j, kmax, dmax, signed):
    letters = [(k, d, c) for k in range(1, kmax + 1) for d in range(1, dmax + 1) for c in range(-(1 << k) if signed else 1, (1 << k) + 1) if c]
    total = positive = primitive = nd = 0
    best = None
    for es in product(letters, repeat=j):
        N = sum((e[0] for e in es))
        S = sum((e[1] for e in es))
        ns = ss = R = 0
        terms = []
        for k, d, c in es:
            R = 3 ** d * R + (c << ns)
            ns += k
            ss += d
        A = -R * pow(3 ** S, -1, 1 << N) % (1 << N)
        total += 1
        if not A:
            continue
        numerator = 3 ** S * A + R
        require(numerator % (1 << N) == 0, 'exact obligation: numerator % (1 << N) == 0')
        B = numerator >> N
        if B <= 0:
            continue
        positive += 1
        banks = [A]
        for k, d, c in es:
            u = 3 ** d * banks[-1] + c
            require(u % (1 << k) == 0, 'exact obligation: u % (1 << k) == 0')
            banks.append(u >> k)
        require(banks[-1] == B, 'exact obligation: banks[-1] == B')
        if all((c > 0 for k, d, c in es)):
            require(min(banks) > 0, 'exact obligation: min(banks) > 0')
        if all((math.gcd(c, 6) == 1 for k, d, c in es)):
            require(all((m % 2 for m in banks[:-1])), 'exact obligation: all((m % 2 for m in banks[:-1]))')
            require(all((m % 3 for m in banks[1:])), 'exact obligation: all((m % 3 for m in banks[1:]))')
        n = s = 0
        terms = [3 ** S * A]
        for k, d, c in es:
            s += d
            terms.append((c << n) * 3 ** (S - s))
            n += k
        terms.append(-(B << N))
        require(sum(terms) == 0, 'exact obligation: sum(terms) == 0')
        if math.gcd(*terms) != 1:
            continue
        primitive += 1
        if signed and (not nondegenerate(terms)):
            continue
        nd += 1
        cost = A * math.prod((abs(c) for k, d, c in es))
        gap = math.prod((2 + k + d for k, d, c in es))
        excess = N - math.log2(cost)
        remainder = excess - 0.01 * (N + math.log2(3) * S)
        ratio = remainder / math.log2(gap)
        if best is None or ratio > best['ratio']:
            best = dict(ratio=ratio, excess=excess, A=A, B=B, letters=es, N=N, S=S, cost=cost, gap_product=gap, banks=banks, exceeds_C_one=(1 << N) ** 100 > cost ** 100 * (1 << N) * 3 ** S * gap ** 100)
    return dict(j=j, Kmax=kmax, Dmax=dmax, signed=signed, total=total, positive_endpoint=positive, primitive=primitive, nondegenerate=nd, best=best)

def periodic():
    best = None
    for k in range(1, 129):
        for d in range(1, 129):
            c = (1 << k) - 3 ** d
            if c <= 0:
                continue
            ratio = (k - math.log2(c) - 0.01 * (k + math.log2(3) * d)) / math.log2(2 + k + d)
            if best is None or ratio > best['ratio']:
                best = dict(K=k, D=d, C=c, ratio=ratio)
    return best

def main():
    rows = []
    for j, k, d, sign in [(1, 10, 10, True), (2, 3, 3, True), (3, 3, 3, True), (4, 2, 2, True)]:
        z = census(j, k, d, sign)
        rows.append(z)
        print(json.dumps(z), flush=True)
    result = dict(censuses=rows, periodic=periodic())
    (HERE / 'staircases.json').write_text(json.dumps(result, indent=2) + '\n')
    print('Repeated bank-one control', result['periodic'], flush=True)
if __name__ == '__main__':
    main()
