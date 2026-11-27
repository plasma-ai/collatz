"""Exact periodic max-plus rates and explicitly finite iid samples; no general iid rate theorem."""
from checking import require, OUTPUT
from fractions import Fraction
from itertools import permutations
import json
from pathlib import Path
import numpy as np
from reader_checks import make_tail
NEG = -10 ** 12

def times(a, b):
    sums = a[:, :, None] + b[None, :, :]
    missing = (a[:, :, None] <= NEG // 2) | (b[None, :, :] <= NEG // 2)
    return np.max(np.where(missing, NEG, sums), axis=1)

def table(mats):
    d = len(mats[0])
    identity = np.full((d, d), NEG, dtype=np.int64)
    np.fill_diagonal(identity, 0)
    tab = []
    for value in range(256):
        m = identity
        for shift in range(7, -1, -1):
            m = times(m, mats[value >> shift & 1])
        tab.append(m)
    return (np.array(tab), identity)

def product_word(word, mats, tab, identity):
    prod = identity.copy()
    rounded = len(word) // 8 * 8
    for byte in np.packbits(word[:rounded]):
        prod = times(prod, tab[byte])
    for bit in word[rounded:]:
        prod = times(prod, mats[bit])
    return prod

def cycle_mean(m):
    d = len(m)
    vals = []
    for k in range(1, d + 1):
        for cyc in permutations(range(d), k):
            entries = [int(m[cyc[i], cyc[(i + 1) % k]]) for i in range(k)]
            if min(entries) > NEG // 2:
                vals.append(Fraction(sum(entries), k))
    return max(vals)

def run():
    word, _ = make_tail(6, 545746)
    cases = {'sparse max of zero/one counts': [[[1, NEG], [NEG, 0]], [[0, NEG], [NEG, 1]]], 'sparse S3 with digit weights': [[[NEG, 1, NEG], [1, NEG, NEG], [NEG, NEG, 1]], [[NEG, 0, NEG], [NEG, NEG, 0], [0, NEG, NEG]]], 'dense dimension 3': [[[2, 0, 1], [1, 0, 0], [0, 1, 0]], [[0, 2, 0], [1, 0, 1], [2, 0, 0]]]}
    out = []
    for label, data in cases.items():
        mats = [np.array(x, dtype=np.int64) for x in data]
        tab, identity = table(mats)
        tail_product = product_word(word, mats, tab, identity)
        tail_rate = cycle_mean(tail_product) / len(word)
        estimates = []
        for seed in range(3):
            rand = np.random.default_rng(seed).integers(0, 2, 262144, dtype=np.uint8)
            prod = product_word(rand, mats, tab, identity)
            estimates.append(int(prod.max()) / len(rand))
        out.append(dict(label=label, tail_rate=str(tail_rate), iid_estimates=estimates, sampled_brackets=[float(Fraction(5151, 250)) * x - 20 * float(tail_rate) for x in estimates]))
    return out
