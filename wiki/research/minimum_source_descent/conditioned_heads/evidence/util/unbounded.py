"""Unbounded-offset companions, without a state or excursion cutoff.

Test actual affine donors b=(u*n+h)/2^s on complete finite source
cylinders. Outputs must remain in {110,101,011}^K, but their offsets
from (u/2^s)T^(3k)(n) are unrestricted. For 1/8<=u/2^s<1,
s<=7 and -20<=h/2^s<=2, every n>=1019 has 0<b<=n-6.
An infinite such output would descend by L(b)<=b+10<n+5<L(n),
without claiming L(b)=(u/2^s)L(n). Finite survival is only a test.
"""
import argparse
import json
import random
import time
from pathlib import Path
from fractions import Fraction as F
from .words import cylinder_residue

def balanced_depth(b, K, block=1):
    for k in range(K // block):
        odds = 0
        for _ in range(3 * block):
            if b & 1:
                b = 3 * b + 1 >> 1
                odds += 1
            else:
                b >>= 1
        if odds != 2 * block:
            return block * k
    return block * (K // block)

def run(block):
    args = argparse.Namespace(samples=1200, K=120, seed=94113, block=block)
    rng = random.Random(args.seed)
    slopes = [(s, u) for s in range(1, 8) for u in range(1, 2 ** s, 2) if 8 * u >= 2 ** s and (args.block == 1 or 8 * u <= 7 * 2 ** s)]
    max_additive = F(2 ** args.block * (9 ** args.block - 4 ** args.block), 9 ** args.block - 8 ** args.block)
    if not args.K % args.block == 0:
        raise ValueError('evidence obligation failed')
    thresholds = [5, 10, 20, 40, 80, args.K]
    counts = {k: 0 for k in thresholds}
    maxes = []
    witnesses = []
    t0 = time.monotonic()
    for i in range(args.samples):
        word = 'AAA' + ''.join((rng.choice('AB') for _ in range(args.K)))
        bits = ''.join(('110' if c == 'A' else '101' for c in word))
        n = cylinder_residue(bits)
        if not n >= 1019:
            raise ValueError('evidence obligation failed')
        if not balanced_depth(n, args.K, args.block) == args.K:
            raise ValueError('evidence obligation failed')
        if not balanced_depth((3 * n + 1) // 2, args.K, args.block) == args.K:
            raise ValueError('evidence obligation failed')
        if not balanced_depth(5 * (n + 3) // 2, args.K, args.block) == args.K:
            raise ValueError('evidence obligation failed')
        best = 0
        best_map = None
        for s, u in slopes:
            d = 2 ** s
            residue = int(-u * n % d)
            top = 2 if args.block == 1 else 20
            for h in range(-20 * d + (residue + 20 * d) % d, top * d + 1, d):
                b = (u * n + h) // d
                if not ((u * n + h) % d == 0 and 0 < b <= n - 6):
                    raise ValueError('evidence obligation failed')
                if not b + max_additive < n + 5:
                    raise ValueError('evidence obligation failed')
                k = balanced_depth(b, args.K, args.block)
                if k > best:
                    best = k
                    best_map = [s, u, h]
        maxes.append(best)
        for k in counts:
            counts[k] += best >= k
        if best >= 20:
            witnesses.append(dict(word=word, best_depth=best, map=best_map))
        if (i + 1) % 200 == 0 or i + 1 == args.samples:
            result = dict(scope=vars(args), samples=i + 1, slopes=len(slopes), max_additive=str(max_additive), survival=counts, maximum=max(maxes), witnesses=witnesses, seconds=time.monotonic() - t0)
            print(json.dumps({k: v for k, v in result.items() if k not in ('witnesses', 'scope')}), flush=True)
    expected = {1: (62, 1, 0, 0, 48), 3: (80, 2, 0, 0, 63), 4: (168, 3, 0, 0, 48)}
    if not tuple((counts[k] for k in (20, 40, 80, 120))) + (max(maxes),) == expected[block]:
        raise ValueError('evidence obligation failed')

def main():
    for block in (1, 3, 4):
        run(block)
