"""Finite posterior-mixture test; no asymptotic conclusion.

All residue maps are evaluated with integer arithmetic. Probabilities and
entropy are float64. Letter truncation is 54; head total height is capped at
30. The omitted head probability is exactly 2**-30 sum_{j<m} binom(30,j).
The omitted unordered pair variance is at most four times this probability.
"""

import itertools
import math

import numpy as np

AMAX = 54
HCAP = 30
ROOTS = np.exp(2j * np.pi * np.arange(3) / 3)


def make_laws(nmax):
    laws = [np.ones(1)]
    for n in range(1, nmax + 1):
        mod = 3**n
        base = 1 + 3 * np.arange(3 ** (n - 1), dtype=np.int64)
        mu = np.zeros(mod)
        for a in range(1, AMAX + 1):
            idx = base * pow(2, -a, mod) % mod
            mu[idx] += 2.0 ** (-a) * laws[-1]
        laws.append(mu)
    return laws


def digit(mu):
    q = mu.reshape(3, -1)
    low = q.sum(axis=0)
    probs = np.divide(q, low, out=np.zeros_like(q), where=low > 0)
    psi = ROOTS @ probs
    mask = probs > 0
    kl = float(np.sum(q[mask] * np.log(3 * probs[mask])))
    osc = float(np.abs(q - low / 3).sum())
    v = float(np.dot(low, np.abs(psi) ** 2))
    return (low, psi, kl, osc, v)


def heads(m):
    records = []
    for h in range(m, HCAP + 1):
        for cuts in itertools.combinations(range(1, h), m - 1):
            cumulative = cuts + (h,)
            numerator = sum((3**j * 2 ** (h - a) for j, a in enumerate(cumulative)))
            records.append((h, numerator))
    return records


def mixture(m, n, laws, full_context_pairs=False):
    """N=n ambient level, tail length k=n-m; all denominators actual."""
    k = n - m
    mod, coarse = (3**n, 3 ** (n - 1))
    tail_low, psi, _, _, v_in = digit(laws[k])
    actual_low, _, _, _, v_out = digit(laws[n])
    ys = np.arange(len(tail_low), dtype=np.int64)
    energy = np.abs(psi) ** 2
    records = heads(m)
    u = np.zeros(coarse)
    b = np.zeros(coarse, dtype=complex)
    a = np.zeros(coarse)
    same_height_num = np.zeros(coarse)
    split_total = 0.0
    split_groups = 0
    for h, items in itertools.groupby(records, key=lambda z: z[0]):
        items = list(items)
        p, inv = (2.0 ** (-h), pow(2, -h, mod))
        uh, bh, ah = (np.zeros(coarse), np.zeros(coarse, complex), np.zeros(coarse))
        groups = {}
        for _, numerator in items:
            offset = numerator % mod * inv % mod
            fine = (offset + 3**m * inv % mod * ys) % mod
            ls, ds = (fine % coarse, fine // coarse)
            zs = ROOTS[ds] * (psi if h % 2 == 0 else psi.conj())
            weights = p * tail_low
            uh[ls] += weights
            bh[ls] += weights * zs
            ah[ls] += weights * energy
            groups.setdefault(offset % coarse, []).append(offset // coarse)
        u += uh
        b += bh
        a += ah
        same_height_num += uh * ah - np.abs(bh) ** 2
        for low_offset, digits in groups.items():
            if len(digits) < 2:
                continue
            spread = len(digits) ** 2 - abs(ROOTS[digits].sum()) ** 2
            if spread < 1e-08:
                continue
            split_groups += 1
            ls = (low_offset + 3**m * inv % coarse * ys) % coarse
            num = p**2 * tail_low**2 * energy * spread
            split_total += float(
                np.divide(
                    num,
                    actual_low[ls],
                    out=np.zeros_like(num),
                    where=actual_low[ls] > 0,
                ).sum()
            )
    safe = actual_low > 0
    retained_var = float(((u * a - abs(b) ** 2)[safe] / actual_low[safe]).sum())
    same_height = float((same_height_num[safe] / actual_low[safe]).sum())
    same_context = None
    if full_context_pairs:
        hs = np.array([h for h, _ in records], dtype=np.int64)
        invs = np.array([pow(2, -int(h), mod) for h in hs], dtype=np.int64)
        offsets = (
            np.array([num % mod for _, num in records], dtype=np.int64) * invs % mod
        )
        mult = 3**m * invs % mod
        ps = np.exp2(-hs.astype(float))
        same_context = 0.0
        for y in range(len(tail_low)):
            fine = (offsets + mult * y) % mod
            ls, ds = (fine % coarse, fine // coarse)
            order = np.argsort(ls)
            ls, ds = (ls[order], ds[order])
            starts = np.r_[0, 1 + np.flatnonzero(ls[1:] != ls[:-1])]
            weights = ps[order] * tail_low[y]
            zs = ROOTS[ds] * np.where(hs[order] % 2 == 0, psi[y], psi[y].conjugate())
            gu = np.add.reduceat(weights, starts)
            gb = np.add.reduceat(weights * zs, starts)
            numerator = gu**2 * energy[y] - abs(gb) ** 2
            den = actual_low[ls[starts]]
            same_context += float(
                np.divide(
                    numerator, den, out=np.zeros_like(numerator), where=den > 0
                ).sum()
            )
    tail = sum(math.comb(HCAP, j) for j in range(m)) / 2**HCAP
    actual_var = v_in - v_out
    if not retained_var >= -1e-10:
        raise ArithmeticError(
            "Finite mathematical check failed: retained_var >= -1e-10"
        )
    if not -1e-09 <= actual_var - retained_var <= 4 * tail + 1e-09:
        raise ArithmeticError(
            "Finite mathematical check failed: -1e-09 <= actual_var - retained_var <= 4 * tail + 1e-09"
        )
    result = {
        "m": m,
        "n": n,
        "k": k,
        "words": len(records),
        "omitted_head_mass": tail,
        "v_in": v_in,
        "v_out": v_out,
        "relative_gain": actual_var / v_in,
        "actual_variance": actual_var,
        "retained_pair_variance": retained_var,
        "equal_height_pair_variance": same_height,
        "distinct_height_pair_variance": retained_var - same_height,
        "equal_height_exact_split_variance": split_total,
        "exact_split_groups": split_groups,
        "equal_tail_context_pair_variance": same_context,
        "distinct_tail_context_pair_variance": None
        if same_context is None
        else retained_var - same_context,
    }
    return result
