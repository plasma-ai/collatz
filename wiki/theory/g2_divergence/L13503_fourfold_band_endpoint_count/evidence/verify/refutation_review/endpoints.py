"""Independent finite tests of L13503, clause (a), in models that can be computed.

Routes (all exact integer or Fraction arithmetic; numpy only for vectorised
integer orbit steps):

A. One band [X/4, X): the endpoints are found BACKWARD from every odd y of the
   band, branching over every exponent e with (2^e y - 1)/3 an odd integer of
   the band (no uniqueness is assumed). They are compared with a FORWARD scan.
B. Every band system: a forward scan of every odd start below X records the
   minimum and maximum of its k-path; a clean path lies in [L, 4L) exactly for
   L in (max/4, min]. A sweep over L gives the largest single-band count, and a
   dynamic programme over L with L' <= L/8 gives the largest count over all band
   systems below X. For X below 2^14000 every eps_0 <= 1e-4 has eps_0 k < 1, so
   E(X, U, eps_0) is exactly the set of endpoints of clean paths.
C. Lemma 3.1 (exact formula for a_i, edges and z = 1) and Lemma 3.2 (Sch_m built
   from the arcs and the raised index; every clean m-block with values >= Z_m
   must give a sequence of Sch_m with more than d m - 2 ones).
D. Records and coverage on every clean path of A and B and on every path with
   at most 3 exceptional edges in a four-band system: the identity across exits,
   Lemma 2.3, Lemma 8.1, display (8.1), Lemma 2.2 on the suffix [k - n, k) for
   endpoints <= Y_0, Lemma 4.1 with blocks of m = 8 on the suffix and on the six
   pieces, and the membership of the bin sum of every endpoint >= Y_0 in the
   target set of Lemma 8.5 for two choices of Y.
"""

import bisect
import heapq
import math
import sys
from collections import Counter
from fractions import Fraction as F

import numpy as np

failures = []


def check(name, ok, detail=''):
    print(('  [ok] ' if ok else '  [FAIL] ') + name + (f'   {detail}' if detail else ''), flush=True)
    if not ok:
        failures.append(name)


def clock(B):
    """Least k with 10 k >= 7 B, i.e. ceil((7/10) log2 X) at X = 2^B."""
    k = 0
    while 10 * k < 7 * B:
        k += 1
    return k


def step(z):
    """Odd map by repeated halving; returns (O(z), e)."""
    n = 3 * z + 1
    e = 0
    while n % 2 == 0:
        n //= 2
        e += 1
    return n, e


# ---------------------------------------------------------------- A: backward
def backward_endpoints(L, k, chunk=1 << 21):
    ends = []
    branch = 0
    y_all_lo, y_all_hi = L + 1 if L % 2 == 0 else L, 4 * L
    for lo in range(y_all_lo, y_all_hi, 2 * chunk):
        y = np.arange(lo, min(y_all_hi, lo + 2 * chunk), 2, dtype=np.int64)
        cur, org = y, np.arange(y.size)
        for _ in range(k):
            ps, os_ = [], []
            cnt = np.zeros(cur.size, dtype=np.int16)
            for e in range(1, 7):
                cand = (cur << e) - 1
                ok = (cand % 3 == 0)
                p = cand // 3
                ok &= (p >= L) & (p < 4 * L) & ((p & 1) == 1)
                cnt += ok
                ps.append(p[ok])
                os_.append(org[ok])
            if cnt.size:
                branch = max(branch, int(cnt.max()))
            cur, org = np.concatenate(ps), np.concatenate(os_)
        ends.append(y[np.unique(org)])
    return np.concatenate(ends), branch


# ---------------------------------------------------------------- B: forward
def forward_scan(B, k, chunk=1 << 22):
    X = 1 << B
    out = []
    for start in range(1, X, 2 * chunk):
        z0 = np.arange(start, min(X, start + 2 * chunk), 2, dtype=np.int64)
        z, mn, mx = z0.copy(), z0.copy(), z0.copy()
        for _ in range(k):
            n = 3 * z + 1
            z = n // (n & -n)
            np.minimum(mn, z, out=mn)
            np.maximum(mx, z, out=mx)
        sel = mx < 4 * mn
        out.append(np.stack([z0[sel], mn[sel], mx[sel], z[sel]], axis=1))
    return np.concatenate(out)


def band_sweep(rows, X):
    """Return sorted candidates c4 = 4L with N(L) and the best band system."""
    ivs = []
    for z0, mn, mx, zk in rows.tolist():
        lo4, hi4 = mx, min(4 * mn, X)
        if lo4 < hi4 and hi4 >= 4:
            ivs.append((lo4, hi4, zk))
    cands = sorted({c for lo4, hi4, _ in ivs for c in (lo4, hi4) if 4 <= c <= X} | {X})
    ivs.sort()
    heap, counts, distinct, ptr, N = [], Counter(), 0, 0, []
    for c in cands:
        while ptr < len(ivs) and ivs[ptr][0] < c:
            lo4, hi4, zk = ivs[ptr]
            heapq.heappush(heap, (hi4, zk))
            counts[zk] += 1
            if counts[zk] == 1:
                distinct += 1
            ptr += 1
        while heap and heap[0][0] < c:
            hi4, zk = heapq.heappop(heap)
            counts[zk] -= 1
            if counts[zk] == 0:
                distinct -= 1
        N.append(distinct)
    best, prefix = [], []
    for i, c in enumerate(cands):
        j = bisect.bisect_right(cands, c // 8) - 1
        below = prefix[j] if j >= 0 else 0
        best.append(N[i] + below)
        prefix.append(max(best[-1], prefix[-1] if prefix else 0))
    return cands, N, best


# ---------------------------------------------------------------- C: schedules
ALPHA = F(
    '1.584962500721156181453738943947816508759814407692481060455752654541098227794358562522280474918'
)
D_CONST = 2 - ALPHA


def norm_dist(x):
    fr = x - math.floor(x)
    return min(fr, 1 - fr)


def gamma_Z(m):
    gam = min(norm_dist(j * ALPHA) for j in range(1, m + 1))
    # least integer Z >= 1 with m / (3 Z ln 2) < gamma; ln 2 > 0.6931
    Z = math.floor(F(m) / (3 * F('0.6931') * gam)) + 1
    return gam, Z


def schedules(m):
    pts = sorted({(-i * ALPHA) - math.floor(-i * ALPHA) for i in range(m + 1)})
    pts.append(F(1))
    sch = set()
    for a, b in zip(pts, pts[1:]):
        u = (a + b) / 2
        g = [math.floor(u + i * ALPHA) for i in range(m + 1)]
        for raised in [None] + list(range(1, m + 1)):
            f = [g[i] + (1 if i == raised else 0) for i in range(m + 1)]
            adv = tuple(f[i + 1] - f[i] for i in range(m))
            if all(x in (1, 2) for x in adv):
                sch.add(adv)
    return sch


# ---------------------------------------------------------------- D: path data
def path(z0, k):
    zs, es = [z0], []
    for _ in range(k):
        z, e = step(zs[-1])
        zs.append(z)
        es.append(e)
    return zs, es


def analyse(zs, es, lows4, B, k, schs, stats):
    """lows4: band lower edges times 4 (integers or Fractions). Checks D and C.

    schs maps m to (Sch_m, Z_m, window statistics); Lemma 4.1 uses m = 8.
    """
    m = 8
    Zm = schs[8][1]
    X = 1 << B
    q = 3**k

    def band(z):
        for j, l4 in enumerate(lows4):
            if l4 <= 4 * z < 4 * l4:
                return j
        return -1

    bands = [band(z) for z in zs]
    labels = [1 if (j >= 0 and 2 * z >= lows4[j]) else 0 for z, j in zip(zs, bands)]
    tolls = [2 - b for b in labels]
    v = [t * z for t, z in zip(tolls, zs)]
    a = [es[i] - labels[i] + labels[i + 1] for i in range(k)]
    A = [0]
    for x in a:
        A.append(A[-1] + x)
    exc = [i for i in range(k) if bands[i] < 0 or bands[i] != bands[i + 1]]
    ok = True
    # identity on every edge and a_i >= 0
    ok &= all((v[i + 1] << a[i]) == 3 * v[i] + tolls[i] for i in range(k))
    ok &= all(x >= 0 for x in a)
    # Lemma 2.3
    ok &= A[k] <= B + 2 * k + 1
    # Lemma 8.1 for every stretch
    pre = [0]
    for i in range(k):
        pre.append(pre[-1] + (1 if i in exc else 0))
    ok &= all(zs[j] <= 4 * 8 ** (pre[j] - pre[i]) * zs[i] for i in range(k + 1) for j in range(i, k + 1))
    # Lemma 3.1 on clean edges, exact: a_i = floor(log2((3z+1)/L)) - floor(log2(z/L))
    def flog(num, l4):  # floor(log2(4 num / l4)) for l4 = 4L and num >= L
        ratio = F(4 * num) / F(l4)
        assert ratio >= 1
        t = 0
        while ratio >= 2 ** (t + 1):
            t += 1
        return t
    for i in range(k):
        if i in exc:
            continue
        l4 = lows4[bands[i]]
        if a[i] != flog(3 * zs[i] + 1, l4) - flog(zs[i], l4):
            ok = False
        if a[i] not in (1, 2) or (a[i] == 1 and (labels[i], labels[i + 1]) == (0, 1)):
            ok = False
        if i + 1 < k and (i + 1) not in exc and a[i] + a[i + 1] < 3:
            ok = False
        if zs[i] == 1:
            stats['z_equal_1_edges'] += 1
            ok &= a[i] == 2
    # Lemma 3.2 on every clean mm-window with values >= Z_mm
    for mm, (sch, Zmm, wst) in schs.items():
        for i in range(k - mm + 1):
            if any(j in exc for j in range(i, i + mm)) or min(zs[i:i + mm + 1]) < Zmm:
                continue
            w = tuple(a[i:i + mm])
            wst['windows'] += 1
            wst['seen'].add(w)
            if w not in sch or sum(1 for x in w if x == 1) <= D_CONST * mm - 2:
                ok = False
    # Lemma 2.2 with j = 0 and display (8.1)
    inv = pow(pow(2, A[k], q), -1, q)
    tail = sum(3 ** (k - 1 - i) * 2 ** A[i] * tolls[i] for i in range(k))
    ok &= v[k] < q and v[k] == tail * inv % q
    r = 0
    while 3 ** (20 * (r + 1)) * X**19 <= q**19:
        r += 1
    s1 = k // 4
    cuts = [0, s1] + [s1 + l * r for l in range(1, 5)] + [k]
    if not all(cuts[i] <= cuts[i + 1] for i in range(6)):
        stats['pieces_do_not_fit'] += 1
        return ok
    xs, Ds, Ps, Cs = [], [], [], []
    for s, t in zip(cuts, cuts[1:]):
        P = 3**t
        D = 2 ** (A[k] - A[s])
        C = sum(3 ** (t - 1 - i) * 2 ** (A[i] - A[s]) * tolls[i] for i in range(s, t))
        xs.append(F(pow(D, -1, P) * C % P, P))
        Ds.append(D)
        Ps.append(P)
        Cs.append(C)
    total = sum(xs)
    ok &= (total - math.floor(total)) == F(v[k], q)
    # small endpoints: Lemma 2.2 on the suffix of length n
    n = 0
    while 3 ** (20 * n) < 4**20 * X**19:
        n += 1
    if zs[k] ** 20 <= X**19:
        stats['small'] += 1
        if n <= k:
            j0 = k - n
            Pn = 3**n
            tailn = sum(3 ** (k - 1 - i) * 2 ** (A[i] - A[j0]) * tolls[i] for i in range(j0, k))
            ok &= v[k] < Pn and v[k] == tailn * pow(pow(2, A[k] - A[j0], Pn), -1, Pn) % Pn
            ranges = [(j0, k)]
        else:
            stats['n_above_k'] += 1
            ranges = []
    else:
        stats['large'] += 1
        ceilY0 = 1
        lo_, hi_ = 1, X
        while lo_ < hi_:  # least integer Y with Y^20 >= X^19
            mid = (lo_ + hi_) // 2
            if mid**20 >= X**19:
                hi_ = mid
            else:
                lo_ = mid + 1
        ceilY0 = lo_
        for Y in {zs[k], max(ceilY0, zs[k] // 2 + 1)}:
            if not (Y <= zs[k] < 2 * Y and Y**20 >= X**19 and Y <= X):
                ok = False
                continue
            M = -(-q // Y)
            js = [math.floor(M * x) for x in xs[1:5]]
            theta = -(xs[0] + xs[5])
            theta -= math.floor(theta)
            lo, hi = M * theta - 4, M * theta + F(4 * M * Y, q)
            nint = math.ceil(hi) - math.floor(lo) - 1
            ok &= nint <= 9
            jsum = sum(js)
            hit = any(lo < jsum + M * s < hi
                      for s in range(math.floor((lo - jsum) / M) - 1, math.ceil((hi - jsum) / M) + 2))
            ok &= hit
            stats['target_checks'] += 1
        ranges = [(s, t) for s, t in zip(cuts, cuts[1:])]
    # Lemma 4.1 with blocks of m positions inside each piece (or the suffix)
    if min(zs) >= Zm:
        eps = F(len(exc), k)
        Delta = (F(3, m) + D_CONST * m * eps) * k + D_CONST * m
        for s, t in ranges:
            Pi = []
            for b0 in range(s, t - m + 1, m):
                if any(j in exc for j in range(b0, b0 + m)):
                    continue
                Pi += [i for i in range(b0, b0 + m - 1) if a[i] == 1]
            ok &= all(Pi[j + 1] >= Pi[j] + 2 for j in range(len(Pi) - 1))
            ok &= all((tolls[i], tolls[i + 1]) != (2, 1) for i in Pi)
            ok &= len(Pi) >= D_CONST * (t - s) - Delta
            stats['pi_pairs'] += len(Pi)
    return ok


def main():
    t_quick = '--quick' in sys.argv
    print('A. one band [X/4, X): backward against forward')
    pinned = {14: 33, 16: 45, 18: 82, 20: 247, 22: 296, 24: 801}
    top_B = 24 if t_quick else 26
    sweep_top = 22 if t_quick else 26
    results = {}
    for B in range(14, top_B + 1):
        k = clock(B)
        L = 1 << (B - 2)
        ends_b, branch = backward_endpoints(L, k)
        results[B] = (k, ends_b, branch)
        bound_ok = len(ends_b) ** 1000 < 2 ** (499 * B)
        extra = f'author pinned {pinned[B]}' if B in pinned else ''
        check(f'B = {B}, k = {k}: {len(ends_b)} endpoints, max in-band predecessors {branch}, below X^0.499',
              bound_ok and branch <= 1 and (B not in pinned or pinned[B] == len(ends_b)), extra)
    ends16, _ = backward_endpoints(1 << 14, 8)
    check('short clock k = floor(log3(X/4)) = 8 at X = 2^16: 352 endpoints, above X^0.499',
          len(ends16) == 352 and 3**8 <= 1 << 14 < 3**9 and 352**1000 > 2 ** (499 * 16), str(len(ends16)))

    print('B. every band system below X (forward scan and sweep over L)')
    sch = {m: schedules(m) for m in (8, 9, 10, 12)}
    gz = {m: gamma_Z(m) for m in sch}
    for m in sch:
        check(f'm = {m}: |Sch_m| = {len(sch[m])} <= (m+1)^2 = {(m + 1) ** 2}, Z_m = {gz[m][1]}',
              len(sch[m]) <= (m + 1) ** 2)
    wstats = {m: {'windows': 0, 'seen': set()} for m in sch}
    schs = {m: (sch[m], gz[m][1], wstats[m]) for m in sch}
    stats = {'small': 0, 'large': 0, 'target_checks': 0, 'pi_pairs': 0, 'n_above_k': 0,
             'pieces_do_not_fit': 0, 'z_equal_1_edges': 0}
    npaths = 0
    for B in range(14, sweep_top + 1):
        k = clock(B)
        X = 1 << B
        rows = forward_scan(B, k)
        cands, N, best = band_sweep(rows, X)
        top = cands.index(X)
        fwd_top = sorted(int(zk) for z0, mn, mx, zk in rows.tolist() if mn >= X // 4 and mx < X)
        same = B not in results or fwd_top == sorted(results[B][1].tolist())
        imax = max(range(len(N)), key=lambda i: N[i])
        bmax = max(best)
        check(f'B = {B}: forward top band = backward ({N[top]}); best single band {N[imax]} at L = {F(cands[imax], 4)}; '
              f'best band system {bmax}; X^0.499 = {2 ** (0.499 * B):.0f}',
              same and N[top] == len(fwd_top) and bmax ** 1000 < 2 ** (499 * B))
        # C and D on every clean path, with its band taken at both ends of its L-interval
        ok = True
        for z0, mn, mx, zk in rows.tolist():
            zs, es = path(z0, k)
            for l4 in (min(4 * mn, X), F(2 * mx + 1, 2)):
                if not (4 <= l4 <= X and mx < l4 <= 4 * mn):
                    continue
                ok &= analyse(zs, es, [l4], B, k, schs, stats)
                npaths += 1
        check(f'B = {B}: Lemmas 2.2, 2.3, 3.1, 3.2, 4.1, 8.1, (8.1) and Lemma 8.5 targets on {len(rows)} clean paths', ok)

    print('D. four bands with exceptional edges at X = 2^20')
    B, X = 20, 1 << 20
    k = clock(B)
    lows = [300, 2600, 21000, 1 << 18]
    assert all(lows[i + 1] >= 8 * lows[i] for i in range(3)) and 4 * lows[-1] <= X
    larr = np.array(lows, dtype=np.int64)
    z0 = np.concatenate([np.arange(l | 1, 4 * l, 2, dtype=np.int64) for l in lows])
    z = z0.copy()

    def bidx(zv):
        j = np.searchsorted(larr, zv, side='right') - 1
        inside = (j >= 0) & (zv < 4 * larr[np.maximum(j, 0)])
        return np.where(inside, j, -1)

    prev = bidx(z)
    nexc = np.zeros(z.size, dtype=np.int64)
    for _ in range(k):
        n = 3 * z + 1
        z = n // (n & -n)
        cur = bidx(z)
        nexc += ((prev < 0) | (cur != prev)).astype(np.int64)
        prev = cur
    sel = (prev >= 0) & (nexc <= 3)
    by_exc = Counter()
    ends_by = {j: set() for j in range(4)}
    ok = True
    for zz, ne in zip(z0[sel].tolist(), nexc[sel].tolist()):
        zs, es = path(zz, k)
        by_exc[ne] += 1
        for j in range(ne, 4):
            ends_by[j].add(zs[-1])
        ok &= analyse(zs, es, [4 * l for l in lows], B, k, schs, stats)
    check(f'four bands: {sum(by_exc.values())} paths with at most 3 exceptional edges, all lemma checks hold', ok,
          f'paths by exceptional count {dict(sorted(by_exc.items()))}; endpoints with <= 0..3: '
          f'{[len(ends_by[j]) for j in range(4)]}')

    for m in sch:
        st = wstats[m]
        seen = st['seen']
        check(f'm = {m}: {st["windows"]} clean windows, {len(seen)} distinct advance sequences, all in Sch_m, '
              f'min ones {min(sum(1 for x in w if x == 1) for w in seen) if seen else "-"} > d m - 2 = {float(D_CONST) * m - 2:.2f}',
              seen <= sch[m])
    st = stats
    print(f'    totals: clean (path, band) pairs {npaths}; small endpoints {st["small"]}, large {st["large"]}, '
          f'target checks {st["target_checks"]}, Pi positions {st["pi_pairs"]}, n > k cases {st["n_above_k"]}, '
          f'pieces not fitting {st["pieces_do_not_fit"]}, edges at z = 1 {st["z_equal_1_edges"]}')
    print('FAILURES:', failures if failures else 'none')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
