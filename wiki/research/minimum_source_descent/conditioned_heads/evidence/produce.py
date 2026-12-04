"""All-length, floor/cap-limited heads on nested deep H1 prefixes.

Tests the proposed removal of the finite odd-surplus cap. A missed head
only gives survival in this search; no infinite ordinary source is claimed.
Each accepted head is replayed and its price is compared exactly.
"""
import argparse
import heapq
import json
import random
import time
from fractions import Fraction as F
from pathlib import Path
import gmpy2
from gmpy2 import mpz
from util.words import cylinder_residue

def head(y, X, source, eps, cap):
    xf = float(X)
    heap = [(-1.0, 0, y, 0, 0)]
    tb = seen = 0
    best = 0.0
    while heap:
        negc, _, b, s, o = heapq.heappop(heap)
        c = -negc
        best = max(best, c / xf)
        if c >= xf * (1 - 1e-10):
            clock = F(3 ** o, 2 ** s)
            if clock > X or (clock == X and b < source):
                x = b
                bits = []
                for _ in range(s):
                    bit = int(x & 1)
                    bits.append(str(bit))
                    x = 3 * x + 1 >> 1 if bit else x >> 1
                if not (x == y and sum(map(int, bits)) == o):
                    raise ValueError('evidence obligation failed')
                return dict(status='hit', length=s, odds=o, price=str(X / clock), donor=str(b), head=''.join(bits), nodes=seen)
        seen += 1
        if seen >= cap:
            return dict(status='cap', nodes=seen, best_relative_clock=best)
        if b % 3 == 0:
            continue
        if c / 2 >= eps:
            tb += 1
            heapq.heappush(heap, (-c / 2, tb, 2 * b, s + 1, o))
        if b % 3 == 2 and 1.5 * c >= eps:
            tb += 1
            heapq.heappush(heap, (-1.5 * c, tb, (2 * b - 1) // 3, s + 1, o + 1))
    return dict(status='floor', nodes=seen, best_relative_clock=best)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--samples', type=int, default=120)
    ap.add_argument('--K', type=int, default=6)
    ap.add_argument('--floor', type=float, default=0.0001)
    ap.add_argument('--cap', type=int, default=100000)
    ap.add_argument('--seed', type=int, default=31029)
    ap.add_argument('--output', required=True)
    args = ap.parse_args()
    rng = random.Random(args.seed)
    rows = []
    t0 = time.monotonic()
    M = 120
    m3 = mpz(3) ** M
    for i in range(args.samples):
        tails = ['0' + format(rng.randrange(8192), '013b') for _ in range(args.K)]
        ds = [60 + 4 * j for j in range(args.K)]
        bits = ''.join(('1' * d + R for d, R in zip(ds, tails)))
        m2 = mpz(1) << len(bits)
        r = cylinder_residue(bits)
        nu = mpz(rng.randrange(int(m3)))
        n = r + m2 * ((nu - r) * gmpy2.invert(m2, m3) % m3)
        root = head(n, F(1), n, args.floor, args.cap)
        row = dict(tails=tails, depths=ds, native_mod_729=int(n % 729), root=root, anchors=[])
        if root['status'] != 'hit':
            x, s, o = (n, 0, 0)
            for j, (d, R) in enumerate(zip(ds, tails)):
                for bit in '1' * d + R:
                    if not int(x & 1) == int(bit):
                        raise ValueError('evidence obligation failed')
                    if bit == '1':
                        x = 3 * x + 1 >> 1
                        o += 1
                    else:
                        x >>= 1
                    s += 1
                h = head(x, F(3 ** o, 2 ** s), n, args.floor, args.cap)
                h['stretch'] = j + 1
                h['source_length'], h['source_odds'] = (s, o)
                if h['status'] == 'hit':
                    if not h['odds'] <= o + M:
                        raise ValueError('Haar precision exhausted')
                row['anchors'].append(h)
                if h['status'] == 'hit':
                    break
        rows.append(row)
        if (i + 1) % 20 == 0 or i + 1 == args.samples:
            summary = dict(samples=i + 1, root_ok=sum((r['root']['status'] != 'hit' for r in rows)), residual=sum((r['root']['status'] != 'hit' and (not any((h['status'] == 'hit' for h in r['anchors']))) for r in rows)), caps=sum((h['status'] == 'cap' for r in rows for h in r['anchors'])), seconds=time.monotonic() - t0)
            print(json.dumps(summary), flush=True)
            Path(args.output).write_text(json.dumps(dict(scope=vars(args), summary=summary, rows=rows), indent=2) + '\n')
if __name__ == '__main__':
    main()
