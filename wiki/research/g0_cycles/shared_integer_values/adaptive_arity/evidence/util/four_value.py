"""Integer-only replay of the balanced four-value certificate.

The partition is by smooth part <= T or > T. Integer interval keys replace
all floating point in the real-close leg; composite residues replace CRT keys.
Author-recorded computation; no independent verification tier.
"""

import random
import time

import numpy as np

from .common import core, cycle, require


def levels(T):
    p3 = 1
    while True:
        p2 = 1
        while p2 * p3 <= T:
            p2 *= 2
        yield p2 * p3
        if p2 == 1:
            break
        p3 *= 3


def norm(i, j, k, last):
    return tuple(sorted((tuple(sorted((i, j))), tuple(sorted((k, last))))))


def detect(N, D, p, q):
    x = N[p[0]] + N[p[1]] - N[q[0]] - N[q[1]]
    return x != 0 and core(x) < D


def low_exact(N, D, ranks):
    """Existence check, with exact ordering and adjacent distinct sums."""
    pairs = [(i, j) for h, i in enumerate(ranks) for j in ranks[h:]]
    sums = [N[i] + N[j] for i, j in pairs]
    order = sorted(range(len(sums)), key=sums.__getitem__)
    span = (max(sums) - min(sums)) // D + 1
    cap = 3 * span
    m2 = 1 << cap.bit_length()
    m3 = 1
    while m3 <= cap:
        m3 *= 3
    inv2, inv3 = pow(D, -1, m2), pow(D, -1, m3)
    r2 = [s * inv2 % m2 for s in sums]
    r3 = [s * inv3 % m3 for s in sums]
    p3 = 1
    tested = 0
    while p3 <= cap:
        p2 = 1
        while p2 * p3 <= cap:
            last = {}
            for u in order:
                key = (r2[u] % p2, r3[u] % p3)
                if key in last:
                    v = last[key]
                    x = sums[u] - sums[v]
                    if x and core(x) < D:
                        return False, (pairs[u], pairs[v], p2 * p3)
                last[key] = u
            tested += 1
            p2 *= 2
        p3 *= 3
    return True, tested


def real_leg(N, D, T, omit_small=False):
    """Enumerate every pair of pair sums within T, using integer floor keys.

    q_i=floor(y_i/T). A pair sum is in [q_i+q_j,q_i+q_j+2)*T.
    Thus exact separation <T implies key separation <=2.
    """
    K = len(N)
    n = K * (K + 1) // 2
    starts = np.array([i * K - i * (i - 1) // 2 for i in range(K)], dtype=np.int64)
    q = np.array([x // (D * T) for x in N], dtype=np.uint64)
    require(max(map(int, q)) * 2 < 2**64 - 1, "real key overflow")
    keys = np.empty(n, dtype=np.uint64)
    sentinel = np.uint64(2**64 - 1)
    for i in range(K):
        a = q[i] + q[i:]
        if omit_small and q[i] == 0:
            a[q[i:] == 0] = sentinel
        keys[starts[i] : starts[i] + K - i] = a
    order = np.argsort(keys)
    keys.sort()
    end = int(np.searchsorted(keys, sentinel))
    hits = set()
    candidates = 0

    def ij(p):
        i = np.searchsorted(starts, p, side="right") - 1
        return int(i), int(i + p - starts[i])

    close = np.nonzero(keys[1:end] - keys[: end - 1] <= 2)[0]
    cuts = np.nonzero(close[1:] > close[:-1] + 1)[0] + 1
    blocks = np.split(close, cuts)
    max_block = 0
    for block in blocks:
        if not len(block):
            continue
        lo, hi = int(block[0]), int(block[-1]) + 2
        ps = [ij(v) for v in order[lo:hi]]
        max_block = max(max_block, len(ps))
        if omit_small and any(all(v in p for p in ps) for v in ps[0]):
            continue  # covered by the separate exact single-pair check
        for u, p in enumerate(ps):
            for v in range(u + 1, len(ps)):
                if keys[lo + v] - keys[lo + u] > 2:
                    break
                q = ps[v]
                if omit_small and set(p) & set(q):
                    continue
                candidates += 1
                if detect(N, D, p, q):
                    hits.add(norm(*p, *q))
    return hits, {"candidates": candidates, "max_block": max_block}


def single_pairs(N, D, T):
    order = sorted(range(len(N)), key=N.__getitem__)
    for u, i in enumerate(order):
        for j in order[u + 1 :]:
            x = N[j] - N[i]
            if x >= T * D:
                break
            if x and core(x) < D:
                return False, (i, j)
    for M in levels(T):
        groups = {}
        for i, x in enumerate(N):
            key = x % M
            for j in groups.get(key, []):
                diff = x - N[j]
                if diff and core(diff) < D:
                    return False, (i, j)
            groups.setdefault(key, []).append(i)
    return True, None


def residue_leg(N, D, T, log=print):
    K = len(N)
    n = K * (K + 1) // 2
    hits = set()
    total = 0
    for M in levels(T):
        require(2 * M < 2**64, "residue key overflow")
        inv = pow(D, -1, M)
        r = np.array([x * inv % M for x in N], dtype=np.uint64)
        keys = np.empty(n, dtype=np.uint64)
        at = 0
        for i in range(K):
            keys[at : at + K - i] = (r[i] + r[i:]) % np.uint64(M)
            at += K - i
        keys.sort()
        dup = np.unique(keys[1:][keys[1:] == keys[:-1]])
        del keys
        groups = {}
        if len(dup):
            for i in range(K):
                a = (r[i] + r[i:]) % np.uint64(M)
                for h in np.nonzero(np.isin(a, dup))[0]:
                    groups.setdefault(int(a[h]), []).append((i, i + int(h)))
        checked = 0
        for ps in groups.values():
            for u, p in enumerate(ps):
                for q in ps[u + 1 :]:
                    checked += 1
                    if detect(N, D, p, q):
                        hits.add(norm(*p, *q))
        total += checked
        log(f"residue M={M}: candidates={checked}, detectors={len(hits)}")
    return hits, total


def validate():
    rng = random.Random(6201)
    total = 0
    for trial in range(16):
        if trial < 8:
            w = [1] * 8 + [2] * 13
            rng.shuffle(w)
            N, D = cycle(w)
        else:
            D = rng.choice([5, 7, 11, 35, 143])
            N = rng.sample(range(D + 1, 5000), 16)
        T = 128
        pairs = [(i, j) for i in range(len(N)) for j in range(i, len(N))]
        brute = {
            norm(*p, *q)
            for u, p in enumerate(pairs)
            for q in pairs[u + 1 :]
            if detect(N, D, p, q)
        }
        a, _ = real_leg(N, D, T)
        b, _ = residue_leg(N, D, T, lambda _: None)
        require(a | b == brute, f"brute-force coverage failed at trial {trial}")
        low_ok, _ = low_exact(N, D, list(range(len(N))))
        require(low_ok == (not brute), "low screen disagrees with brute force")
        total += len(brute)
    print(f"PASS: 16 brute-force comparisons, {total} detections", flush=True)


def verify(values, denominator):
    """Run every leg of the full balanced four-value absence certificate."""
    start = time.monotonic()
    threshold = 1 << 50
    ranks = [i for i, x in enumerate(values) if x < 8 * threshold * denominator]
    ok, info = low_exact(values, denominator, ranks)
    print("low screen", len(ranks), info, flush=True)
    require(ok, "low screen found a detector")
    require(single_pairs(values, denominator, threshold)[0], "pair detector found")
    hits, info = real_leg(values, denominator, threshold, omit_small=True)
    print("real screen", info, flush=True)
    require(not hits, "real screen found a balanced four-value detector")
    hits, count = residue_leg(
        values, denominator, threshold, lambda message: print(message, flush=True)
    )
    require(not hits, "residue screen found a balanced four-value detector")
    print(
        "full balanced four-value certificate",
        count,
        f"{time.monotonic() - start:.1f}s",
        flush=True,
    )
