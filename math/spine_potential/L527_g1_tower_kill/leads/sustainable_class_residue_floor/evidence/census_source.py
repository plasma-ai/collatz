#!/usr/bin/env python3
"""Residue-tree census of the V-sustainable class: the counting face of G_V.

Exact integer arithmetic throughout (floats only in display columns).

Census object, stated exactly (the OUTER surrogate):
  Fix N, V >= 1, allowance F (default 12).  For each odd residue class
  C mod 2^N (word prefix w_0..w_{N-1} via the Terras/cylinder bijection),
  ACCEPT iff there exists an integer threshold G >= G_min(C) such that,
  with pd(G) = {complete in-window anchors r : B_r >= max(later complete
  in-window scores, G)} (B_r = 3d - 2r), there is a pd(G) anchor p* with
  p* <= F and p* > last_dip_V (last clock k in [0,N] with
  Delta(k) = (3^{O_k}+C_k)/2^k <= V), and every pd(G) anchor rho >= p*
  satisfies: interior (has next pd(G) anchor rho' in window):
  2d + 3d' - 2(rho'-rho) > V; last in window: 5d > V.
  G_min(C) = 3*(trailing-ones length) - 2*(trailing-run start) if the
  prefix ends in ones, else -infinity.

OUTER property (candidate proof in the report): every class containing a
seed whose true orbit realizes a V-sustainable pd-interval [i,j] (SUST
page definition) with p_i <= F and e(p_j) >= N is accepted.  Hence
min(accepted C) is a certified lower bound on every such seed.

Two independent enumerators:
  direct: iterate T on the integer class representative; test impl A
          (definition-style: suffix score maxima; Q via global suffix max).
  tree:   DFS over parity words with the cylinder carry recursion
          C_{k+1} = 3^{w_k} C_k + w_k 2^k; residue via -C*3^{-O} mod 2^N;
          test impl B (recursion-style: reverse pd scan seeded at G;
          Q via the consecutive-pd record ledger).
Counts, minima and full-set checksums must agree exactly.

Pre-registered mutation controls:
  --mutate-carry : odd-step carry multiplier 3 -> 5 and even-step 1 -> 3
                   (the "3^w -> 3^w + 2" mutation); counts must change.
  --mutate-ledger: impl B interior ledger 3d' -> 2d'; counts must change.
"""

import argparse
import json
import sys
from multiprocessing import Pool

NEG = -10**9


# ----------------------------------------------------------------- shared
def runs_of(w, N):
    """Complete anchors [(r,d),...] and truncated trailing run (r,len) or None."""
    anchors = []
    trunc = None
    k = 0
    while k < N:
        if w[k]:
            r = k
            while k < N and w[k]:
                k += 1
            if k < N:
                anchors.append((r, k - r))
            else:
                trunc = (r, k - r)
        else:
            k += 1
    return anchors, trunc


def deltas_A(w, N):
    """As[k] = 3^{O_k} + C_k so Delta_k = As[k]/2^k, k = 0..N."""
    A = 1
    As = [1]
    for k in range(N):
        if w[k]:
            A = 3 * A + (1 << k)
        As.append(A)
    return As


def last_dip(As, V, N):
    for k in range(N, -1, -1):
        if As[k] <= (V << k):
            return k
    return -1  # unreachable: As[0] = 1 <= V


def g_candidates(B, trunc, N):
    gmin = 3 * trunc[1] - 2 * trunc[0] if trunc else NEG
    cands = {gmin}
    for b in B:
        if b >= gmin:
            cands.add(b)
    return sorted(cands)


# ---------------------------------------------------------------- impl A
def test_A(anchors, trunc, ld, V, F, N, want_stats=False):
    """Definition-style: pd via suffix max array; interior Q via suffix max."""
    # deep-block repair: a true interval may START at the truncated anchor
    # (its run covers the rest of the window); only Delta is checkable there
    if trunc is not None and trunc[0] <= F and ld < trunc[0]:
        return (True, (1, N - trunc[0], 0)) if want_stats else True
    if not anchors:
        return (False, None) if want_stats else False
    B = [3 * d - 2 * r for (r, d) in anchors]
    na = len(anchors)
    suf = [NEG] * (na + 1)
    for i in range(na - 1, -1, -1):
        suf[i] = B[i] if B[i] > suf[i + 1] else suf[i + 1]
    for G in g_candidates(B, trunc, N):
        pd = [i for i in range(na) if B[i] >= G and B[i] >= suf[i + 1]]
        st = None
        for i in pd:
            r = anchors[i][0]
            if r <= F and r > ld:
                st = i
        if st is None:
            continue
        chain = [i for i in pd if i >= st]
        ok = True
        for t, i in enumerate(chain):
            r, d = anchors[i]
            e = r + d
            if t + 1 < len(chain):
                if suf[i + 1] + 2 * e <= V:  # Q at interior pd anchor
                    ok = False
                    break
            else:
                if 5 * d <= V:  # last in-window pd anchor
                    ok = False
                    break
        if ok:
            if want_stats:
                span = N - anchors[st][0]
                return True, (len(chain), span, 1 if G > g_candidates(B, trunc, N)[0] else 0)
            return True
    return (False, None) if want_stats else False


# ---------------------------------------------------------------- impl B
def test_B(anchors, trunc, ld, V, F, N, mutate_ledger=False):
    """Recursion-style: reverse pd scan seeded at G; record-ledger Q."""
    # deep-block repair (see test_A)
    if trunc is not None and trunc[0] <= F and ld < trunc[0]:
        return True
    if not anchors:
        return False
    B = [3 * d - 2 * r for (r, d) in anchors]
    na = len(anchors)
    cled = 2 if mutate_ledger else 3
    for G in g_candidates(B, trunc, N):
        run = G
        pdrev = []
        for i in range(na - 1, -1, -1):
            if B[i] >= run:
                pdrev.append(i)
            if B[i] > run:
                run = B[i]
        pdidx = pdrev[::-1]
        st = None
        for i in pdidx:
            r = anchors[i][0]
            if r <= F and r > ld:
                st = i
        if st is None:
            continue
        chain = [i for i in pdidx if i >= st]
        ok = True
        for t in range(len(chain)):
            r, d = anchors[chain[t]]
            if t + 1 < len(chain):
                r2, d2 = anchors[chain[t + 1]]
                if 2 * d + cled * d2 - 2 * (r2 - r) <= V:
                    ok = False
                    break
            else:
                if 5 * d <= V:
                    ok = False
                    break
        if ok:
            return True
    return False


# ------------------------------------------------------------- direct enum
def word_direct(C, N):
    w = []
    x = C
    for _ in range(N):
        b = x & 1
        w.append(b)
        x = (3 * x + 1) // 2 if b else x // 2
    return w


def direct_chunk(args):
    lo, hi, N, Vs, F, want_stats = args
    cnt = {V: 0 for V in Vs}
    mn = {V: None for V in Vs}
    ck = {V: 0 for V in Vs}
    stats = {V: [0, 0, 0, 0] for V in Vs}  # nchains, sum_len, sum_span, n_G_gt_min
    for C in range(lo, hi, 2):
        w = word_direct(C, N)
        anchors, trunc = runs_of(w, N)
        if not anchors and trunc is None:
            continue
        As = deltas_A(w, N)
        for V in Vs:
            ld = last_dip(As, V, N)
            if ld > F:
                continue
            if want_stats:
                acc, s = test_A(anchors, trunc, ld, V, F, N, want_stats=True)
            else:
                acc = test_A(anchors, trunc, ld, V, F, N)
                s = None
            if acc:
                cnt[V] += 1
                ck[V] += C
                if mn[V] is None or C < mn[V]:
                    mn[V] = C
                if s:
                    stats[V][0] += 1
                    stats[V][1] += s[0]
                    stats[V][2] += s[1]
                    stats[V][3] += s[2]
    return cnt, mn, ck, stats


def run_direct(N, Vs, F, procs, want_stats=False, collect_set=None):
    """collect_set: if a V value, also return the full accepted set for that V."""
    if collect_set is not None:
        acc = set()
        for C in range(1, 1 << N, 2):
            w = word_direct(C, N)
            anchors, trunc = runs_of(w, N)
            if not anchors and trunc is None:
                continue
            As = deltas_A(w, N)
            ld = last_dip(As, collect_set, N)
            if ld > F:
                continue
            if test_A(anchors, trunc, ld, collect_set, F, N):
                acc.add(C)
        return acc
    total = 1 << N
    nch = max(1, procs * 8)
    step = max(2, ((total // nch) + 1) & ~1)  # even step keeps chunk starts odd
    chunks = []
    lo = 1
    while lo < total:
        hi = min(total, lo + step)
        chunks.append((lo, hi, N, Vs, F, want_stats))
        lo = hi
    cnt = {V: 0 for V in Vs}
    mn = {V: None for V in Vs}
    ck = {V: 0 for V in Vs}
    stats = {V: [0, 0, 0, 0] for V in Vs}
    with Pool(procs) as pool:
        for c, m, k, s in pool.imap_unordered(direct_chunk, chunks):
            for V in Vs:
                cnt[V] += c[V]
                ck[V] += k[V]
                if m[V] is not None and (mn[V] is None or m[V] < mn[V]):
                    mn[V] = m[V]
                for j in range(4):
                    stats[V][j] += s[V][j]
    return cnt, mn, ck, stats


# --------------------------------------------------------------- tree enum
def tree_subtree(args):
    (prefix, N, Vs, F, mutate_carry, mutate_ledger) = args
    m_odd = 5 if mutate_carry else 3
    m_even = 3 if mutate_carry else 1
    Vmin = min(Vs)
    P = len(prefix)
    # rebuild carry state for the prefix
    C = 0
    O = 0
    As = [1]
    w = list(prefix)
    for k in range(P):
        if w[k]:
            C = m_odd * C + (1 << k)
            O += 1
        else:
            C = m_even * C
        As.append(pow(3, O) + C)  # NB: for the mutated run this Delta-gauge
        # deliberately reads the mutated carry: the census must feel it.
    cnt = {V: 0 for V in Vs}
    mn = {V: None for V in Vs}
    ck = {V: 0 for V in Vs}
    mod = 1 << N
    sys.setrecursionlimit(10000)

    def leaf(Cc, Oc):
        word = w
        anchors, trunc = runs_of(word, N)
        if not anchors and trunc is None:
            return
        inv = pow(pow(3, Oc, mod), -1, mod)
        R = (-Cc * inv) % mod
        if R == 0:
            R = mod
        for V in Vs:
            ld = last_dip(As, V, N)
            if ld > F:
                continue
            if test_B(anchors, trunc, ld, V, F, N, mutate_ledger):
                cnt[V] += 1
                ck[V] += R
                if mn[V] is None or R < mn[V]:
                    mn[V] = R

    def dfs(k, Cc, Oc):
        if k == N:
            leaf(Cc, Oc)
            return
        for bit in (0, 1):
            if bit:
                C2 = m_odd * Cc + (1 << k)
                O2 = Oc + 1
            else:
                C2 = m_even * Cc
                O2 = Oc
            A2 = pow(3, O2) + C2
            # prune: a Delta<=Vmin dip at clock >= F+... kills every V
            if k + 1 > F and A2 <= (Vmin << (k + 1)):
                continue
            w.append(bit)
            As.append(A2)
            dfs(k + 1, C2, O2)
            w.pop()
            As.pop()

    # note: dips at clock <= F are allowed; but the prefix may already be dead
    # for a given V (ld > F) -- leaf() re-checks exactly, pruning is Vmin-only
    dfs(P, C, O)
    return cnt, mn, ck


def run_tree(N, Vs, F, procs, mutate_carry=False, mutate_ledger=False, split=11):
    split = min(split, N - 1)
    prefixes = []
    for bits in range(1 << split):
        pref = (1,) + tuple((bits >> i) & 1 for i in range(split))
        prefixes.append((pref, N, Vs, F, mutate_carry, mutate_ledger))
    cnt = {V: 0 for V in Vs}
    mn = {V: None for V in Vs}
    ck = {V: 0 for V in Vs}
    with Pool(procs) as pool:
        for c, m, k in pool.imap_unordered(tree_subtree, prefixes, chunksize=8):
            for V in Vs:
                cnt[V] += c[V]
                ck[V] += k[V]
                if m[V] is not None and (mn[V] is None or m[V] < mn[V]):
                    mn[V] = m[V]
    return cnt, mn, ck


# ---------------------------------------------------------- true-orbit side
def true_orbit_data(n, cap=200000):
    """Full terminating orbit: (xs, a, M, pd, As). M has exact 1<->2 tail."""
    xs = [n]
    while xs[-1] != 1:
        x = xs[-1]
        xs.append((3 * x + 1) // 2 if x & 1 else x // 2)
        if len(xs) > cap:
            raise RuntimeError(f"seed {n} exceeded {cap} steps")
    t = len(xs) - 1
    a = [((x + 1) & -(x + 1)).bit_length() - 1 for x in xs]
    M = [0] * (t + 2)
    M[t] = 3
    M[t + 1] = 1
    for j in range(t - 1, -1, -1):
        M[j] = max(3 * a[j], M[j + 1] - 2)
    A = 1
    As = [1]
    for k in range(t):
        if xs[k] & 1:
            A = 3 * A + (1 << k)
        As.append(A)
    return xs, a, M, t, As


def true_sustainable_cover(n, V, F, N, cap=200000):
    """Does n's true orbit realize a V-sustainable pd-interval with
    p_i <= F and e(p_j) >= N?  (Terminating orbits only; shape data.)"""
    xs, a, M, t, As = true_orbit_data(n, cap)
    if t < N:
        pass  # orbit enters tail before N; tail Q = 1 <= V kills coverage anyway
    # pd anchors with true Q
    rows = []
    for r in range(t + 1):
        if a[r] >= 1 and (r == 0 or a[r - 1] == 0) and 3 * a[r] == M[r]:
            e = r + a[r]
            Q = M[e] if e <= t + 1 else 1
            rows.append((r, e, Q))
    # Need Delta > V on [p_i, e(p_jj)]; the interval must be Q>V pd-consecutive.
    for i in range(len(rows)):
        if rows[i][0] > F:
            break
        j = i
        while j < len(rows) and rows[j][2] > V:
            j += 1
        j -= 1  # last index with Q > V in the consecutive run from i
        if j < i:
            continue
        if rows[j][1] < N:
            continue
        # find the largest jj <= j with e >= N? any interval [i..jj] with
        # e(p_jj) >= N works; take smallest such jj to minimize dip range
        jj = i
        while rows[jj][1] < N:
            jj += 1
        lo, hi = rows[i][0], rows[jj][1]
        okdip = True
        for k in range(lo, hi + 1):
            if k <= t:
                if As[k] <= (V << k):
                    okdip = False
                    break
            else:
                val = 1 if (k - t) % 2 == 0 else 2
                if val <= V:
                    okdip = False
                    break
        if okdip:
            return True
    return False


# ----------------------------------------------------------------- driver
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["direct", "tree", "both", "validate",
                                     "children", "ftable", "realize"])
    ap.add_argument("--N", type=int, default=18)
    ap.add_argument("--V", type=str, default="1,2,4,8")
    ap.add_argument("--F", type=int, default=12)
    ap.add_argument("--procs", type=int, default=14)
    ap.add_argument("--mutate-carry", action="store_true")
    ap.add_argument("--mutate-ledger", action="store_true")
    ap.add_argument("--stats", action="store_true")
    ap.add_argument("--seed-max", type=int, default=1 << 20)
    ap.add_argument("--flist", type=str, default="2,6,10,14,18")
    ap.add_argument("--tmax", type=int, default=256)
    args = ap.parse_args()
    Vs = [int(v) for v in args.V.split(",")]
    N, F = args.N, args.F

    if args.mode in ("direct", "both"):
        cnt, mn, ck, stats = run_direct(N, Vs, F, args.procs, want_stats=args.stats)
        out = {"mode": "direct", "N": N, "F": F,
               "count": cnt, "min": mn, "checksum": {v: str(ck[v]) for v in Vs}}
        if args.stats:
            out["stats"] = stats
        print(json.dumps(out, sort_keys=True))
    if args.mode in ("tree", "both"):
        cnt, mn, ck = run_tree(N, Vs, F, args.procs,
                               args.mutate_carry, args.mutate_ledger)
        print(json.dumps({"mode": "tree", "N": N, "F": F,
                          "mutate_carry": args.mutate_carry,
                          "mutate_ledger": args.mutate_ledger,
                          "count": cnt, "min": mn,
                          "checksum": {v: str(ck[v]) for v in Vs}},
                         sort_keys=True))

    if args.mode == "validate":
        # every truly realizing seed's class must be OUTER-accepted (both impls)
        res = {}
        for V in Vs:
            hits = 0
            bad = []
            for n in range(1, args.seed_max, 2):
                if true_sustainable_cover(n, V, F, N):
                    hits += 1
                    C = n % (1 << N)
                    w = word_direct(C, N)
                    anchors, trunc = runs_of(w, N)
                    As = deltas_A(w, N)
                    ld = last_dip(As, V, N)
                    okA = test_A(anchors, trunc, ld, V, F, N)
                    okB = test_B(anchors, trunc, ld, V, F, N)
                    if not (okA and okB):
                        bad.append(n)
            res[V] = {"true_realizers": hits, "violations": bad[:20],
                      "n_violations": len(bad)}
        print(json.dumps({"mode": "validate", "N": N, "F": F,
                          "seed_max": args.seed_max, "res": res}, sort_keys=True))

    if args.mode == "children":
        V = Vs[0]
        accN = run_direct(N, [V], F, args.procs, collect_set=V)
        accN1 = run_direct(N + 1, [V], F, args.procs, collect_set=V)
        both = lo_only = hi_only = neither = 0
        small_die = small_tot = 0
        thresh = 1 << max(4, N - 8)
        for C in accN:
            a = C in accN1
            b = (C + (1 << N)) in accN1
            if a and b:
                both += 1
            elif a:
                lo_only += 1
            elif b:
                hi_only += 1
            else:
                neither += 1
            if C < thresh:
                small_tot += 1
                if not a:
                    small_die += 1
        # orphans: accepted children whose parent (mod 2^N) was rejected
        orphans = sum(1 for C in accN1 if (C % (1 << N)) not in accN)
        print(json.dumps({"mode": "children", "N": N, "V": V, "F": F,
                          "acc_N": len(accN), "acc_N1": len(accN1),
                          "both": both, "lo_only": lo_only, "hi_only": hi_only,
                          "neither": neither, "orphans": orphans,
                          "small_thresh": thresh, "small_tot": small_tot,
                          "small_low_child_dies": small_die}, sort_keys=True))

    if args.mode == "ftable":
        V = Vs[0]
        rows = []
        for Fv in [int(x) for x in args.flist.split(",")]:
            cnt, mn, ck, _ = run_direct(N, [V], Fv, args.procs)
            rows.append({"F": Fv, "count": cnt[V], "min": mn[V],
                         "checksum": str(ck[V])})
        print(json.dumps({"mode": "ftable", "N": N, "V": V, "rows": rows},
                         sort_keys=True))

    if args.mode == "realize":
        # bracket other side: fraction of accepted classes with a true realizer
        V = Vs[0]
        acc = run_direct(N, [V], F, args.procs, collect_set=V)
        realized = 0
        for C in sorted(acc):
            found = False
            for tshift in range(args.tmax):
                n = C + (tshift << N)
                if true_sustainable_cover(n, V, F, N):
                    found = True
                    break
            realized += found
        print(json.dumps({"mode": "realize", "N": N, "V": V, "F": F,
                          "accepted": len(acc), "realized_within_tmax": realized,
                          "tmax": args.tmax}, sort_keys=True))


if __name__ == "__main__":
    main()
