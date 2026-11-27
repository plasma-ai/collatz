"""Finite permutation groups and complete decorated cyclic counts; no asymptotic inference."""
from checking import require, OUTPUT
from fractions import Fraction
import numpy as np

def compose(p, q):
    return tuple((q[p[i]] for i in range(len(p))))

def gen_group(gens):
    n = len(gens[0])
    e = tuple(range(n))
    elems = [e]
    idx = {e: 0}
    k = 0
    while k < len(elems):
        x = elems[k]
        k += 1
        for g in gens:
            y = compose(x, g)
            if y not in idx:
                idx[y] = len(elems)
                elems.append(y)
    return (elems, idx)

def analyse(gens, word, log2a, m, label=''):
    elems, idx = gen_group(gens)
    G = len(elems)
    mul = np.array([[idx[compose(a, b)] for b in elems] for a in elems], dtype=np.int64)
    dig = np.array([idx[g] for g in gens], dtype=np.int64)
    P = len(word)
    steps = dig[word]
    pref = steps.copy()
    k = 1
    while k < P:
        new = pref.copy()
        new[k:] = mul[pref[:-k], pref[k:]]
        pref = new
        k *= 2
    pi = int(pref[-1])
    excl = np.empty(P, dtype=np.int64)
    excl[0] = 0
    excl[1:] = pref[:-1]
    o, x = (1, pi)
    while x != 0:
        x = int(mul[x, pi])
        o += 1
    counts = np.zeros(2 * G, dtype=np.int64)
    start = 0
    for r in range(o):
        g = mul[start, excl]
        counts += np.bincount(2 * g + word, minlength=2 * G)
        start = int(mul[start, pi])
    require(start == 0, 'start == 0')
    total = o * P
    bmax = counts.max() / total
    top = 1.0 / (2 * G)
    ratio = bmax / top
    ok = log2a * top - m * bmax > 0
    res = dict(label=label, order=G, pi_order=o, total=int(total), max_count=int(counts.max()), min_count=int(counts.min()), max_ratio_to_uniform=round(float(ratio), 6), allowed_ratio=round(log2a / m, 6), bracket_holds=bool(ok))
    return (res, counts)
