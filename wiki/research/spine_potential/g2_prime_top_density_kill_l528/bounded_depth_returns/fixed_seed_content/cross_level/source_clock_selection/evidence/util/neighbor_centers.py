"""Exact finite checks for neighbor centers; no infinite exclusion is asserted."""
from common import ROOT, BASE, TMP, need
from pathlib import Path
from itertools import product
from fractions import Fraction as F
import json
import time
import sys
from arithmetic import clear

def center_for(z, N, a, E, odd):
    n = z - 1
    need(n % 2, 'n % 2')
    y = (n - 1) // 2
    r = 0
    for _ in range(N - 1):
        r += y % 2
        y = (3 * y + 1) // 2 if y % 2 else y // 2
    X = (a * z + E) // 2 ** N - 1
    aa = odd - r
    if aa <= 0:
        return None
    center = F(y) - F(X, 3 ** aa)
    if center <= 0:
        return None
    M, word = clear(center)
    need(sum(word) == aa, 'sum(word) == aa')
    return dict(center=str(center), a=aa, M=M, k=len(word), word=word)

def main():
    started = time.monotonic()
    data = []
    for K in range(1, 15):
        N = 7 * K
        best = None
        positive = 0
        max_center = F(0)
        for bits in product((0, 1), repeat=K):
            a, E = (1, 0)
            for j, digit in enumerate(bits):
                a, E = (243 * a, 243 * E + (136 + 36 * digit) * 128 ** j)
            R = -E * pow(a, -1, 2 ** N) % 2 ** N
            rec = center_for(R, N, a, E, 5 * K)
            if rec is None:
                continue
            positive += 1
            max_center = max(max_center, F(rec['center']))
            if best is None or rec['M'] > best['M']:
                best = dict(z=R, bits=''.join(map(str, bits)), **rec)
        need(best is not None, 'best is not None')
        a, E = (1, 0)
        for j, digit in enumerate(best['bits']):
            a, E = (243 * a, 243 * E + (136 + 36 * int(digit)) * 128 ** j)
        for lift in (1, 5, 100):
            need(center_for(best['z'] + lift * 2 ** N, N, a, E, 5 * K) == {key: best[key] for key in ('center', 'a', 'M', 'k', 'word')}, "center_for(best['z'] + lift * 2 ** N, N, a, E, 5 * K) == {key: best[key] for key in ('center', 'a', 'M', 'k', 'word')}")
        data.append(dict(K=K, cases=2 ** K, positive=positive, max_center=str(max_center), best=best))
        print({key: val for key, val in data[-1].items() if key != 'best'}, 'max_M', best['M'], 'a', best['a'], 'k', best['k'], flush=True)
    (TMP / 'clearing.json').write_text(json.dumps(data, indent=2) + '\n')
    print('PASS seconds', round(time.monotonic() - started, 3))
