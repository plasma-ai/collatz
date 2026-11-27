"""Exact finite head catalogue with original-source prices.

For each odd count <= K and head length <= floor(log2(3**K)), store
all attainable target residues and the largest carry in each residue.
No cap on the search tree and no randomized nulls.  A missing bit proves
absence only in this stated finite catalogue.
"""
from fractions import Fraction as F
import json
from pathlib import Path
import sys
import numpy as np
from .words import A, B, info

def catalogue(K):
    smax = (3 ** K - 1).bit_length() - 1
    powers = [3 ** j for j in range(K + 1)]
    cur = {0: np.array([0], dtype=np.int64)}
    cumulative = {}
    exact = {}
    for s in range(smax + 1):
        if s:
            nxt = {}
            for o, carr in cur.items():
                mod = powers[o]
                idx = np.flatnonzero(carr >= 0)
                dest = idx * pow(2, -1, mod) % mod if mod > 1 else idx
                arr = nxt.setdefault(o, np.full(mod, -1, dtype=np.int64))
                arr[dest] = np.maximum(arr[dest], carr[idx])
                if o < K:
                    mp = powers[o + 1]
                    dest = (3 * idx + 1) * pow(2, -1, mp) % mp
                    arr = nxt.setdefault(o + 1, np.full(mp, -1, dtype=np.int64))
                    arr[dest] = np.maximum(arr[dest], 3 * carr[idx] + 2 ** (s - 1))
            cur = nxt
        for o, carr in cur.items():
            exact[s, o] = carr
            old = cumulative.get((s - 1, o))
            cumulative[s, o] = carr >= 0 if old is None else old | (carr >= 0)
    return (smax, cumulative, exact)

def targets(blocks):
    bits = ''.join((A if c == 'A' else B for c in blocks))
    out = []
    for t in range(len(bits) + 1):
        _, o, c = info(bits[:t])
        out.append((f'x{t}', F(3 ** o, 2 ** t), 3 ** o, c, 2 ** t, o))
    for k, b in enumerate(blocks):
        t = 3 * k
        _, o, c = info(bits[:t])
        fw = A if b == 'A' else '011'
        for j in range(3):
            _, oj, cj = info(fw[:j])
            aa = 5 * 3 ** (o + oj)
            cc = 3 ** oj * (5 * c + 15 * 2 ** t) + cj * 2 ** (t + 1)
            den = 2 ** (t + 1 + j)
            out.append((f'F{k}+{j}', F(aa, den), aa, cc, den, o + oj))
    return (bits, out)

def cover(blocks, K, cat):
    smax, cum, exact = cat
    total = 3 ** K
    covered = np.zeros(total, dtype=bool)
    bits, ts = targets(blocks)
    increments = []
    for lab, W, aa, cc, den, v3a in ts:
        if not W >= 1:
            raise ValueError('Exact evidence obligation failed')
        before = int(covered.sum())
        for o in range(1, K + 1):
            s = min(smax, (3 ** o * W.denominator // W.numerator).bit_length())
            while s >= o and F(3 ** o, 2 ** s) <= W:
                s -= 1
            if s < o or (s, o) not in cum:
                continue
            mask = cum[s, o]
            mod = 3 ** o
            invden = pow(den, -1, mod)
            tau0 = cc * invden % mod
            if v3a >= o:
                if mask[tau0]:
                    covered[:] = True
            else:
                period = 3 ** (o - v3a)
                idx = np.arange(period, dtype=np.int64)
                tau = (aa * invden % mod * idx + tau0) % mod
                covered.reshape(-1, period)[:] |= mask[tau]
        added = int(covered.sum()) - before
        if added:
            increments.append([lab, added])
    equal_hits = []
    for t in range(min(len(bits), smax) + 1):
        _, o, c = info(bits[:t])
        if o > K or (t, o) not in exact:
            continue
        mod = 3 ** o
        tau = c * pow(2, -t, mod) % mod if mod > 1 else 0
        cm = int(exact[t, o][tau])
        if cm > c:
            equal_hits.append(dict(t=t, odd=o, shift=(cm - c) // mod))
    return dict(K=K, covered=int(covered.sum()), total=total, fraction=float(covered.mean()), increments=increments, equal_price_hits=equal_hits, least_uncovered_residues=np.flatnonzero(~covered)[:20].tolist())

def selfcheck():
    from .words import carries
    cat = catalogue(6)
    _, cum, exact = cat
    for (s, o), arr in exact.items():
        mod = 3 ** o
        expected = np.full(mod, -1, dtype=np.int64)
        for c in carries(s, o):
            r = c * pow(2, -s, mod) % mod if mod > 1 else 0
            expected[r] = max(expected[r], c)
        if not np.array_equal(arr, expected):
            raise ValueError((s, o))
    _, ot, ct = info('11110011')
    _, oh, ch = info('111')
    if not ct * pow(2, -8, 3 ** oh) % 3 ** oh == ch * pow(2, -3, 3 ** oh) % 3 ** oh:
        raise ValueError('Exact evidence obligation failed')
    if not F(3 ** ot, 2 ** 8) / F(3 ** oh, 2 ** 3) == F(27, 32):
        raise ValueError('Exact evidence obligation failed')
