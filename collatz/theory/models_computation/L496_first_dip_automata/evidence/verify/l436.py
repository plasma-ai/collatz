#!/usr/bin/env python3
"""l436.py -- independent verifier for L436 (first-dip automata family).

Written from the statement text of
math/models_computation/L436_first_dip_automata/_index.md (and PROOF.md
prose) BEFORE reading the author's evidence code, and completed before
any author output was opened.

Constructions (all mine, on my aut.py toolkit):
  route D: single DFA per (rig, j) built directly from per-class interval
    rows for F_j = D_j \\ D_{j-1} -- the subtraction happens at the
    arithmetic class-row level, then ONE lazy trie+derivative automaton is
    built (no automaton products at all);
  route B: my B_j (dip-within) automata, F = B_j & ~B_{j-1} by product;
  route E: my E_j (level event) automata, F = E_j & ~(E_1 | ... | E_{j-1})
    by running-union product.
Minimization: my Hopcroft (Moore cross-check on spot levels). Exact
integer arithmetic throughout; no floats anywhere.

Legs:
  L1 three-way isomorphism of the minimal automata (C9, strengthened);
  L2 chain containment all consecutive pairs + F_j & B_{j-1} empty all j
     (premises of the set-algebra closure), plus belt-and-braces full
     pairwise product disjointness on a wide pair range (C10);
  L3 emptiness pattern vs Beatty staircase from integer powers (C11);
  L4 oracle bridge: exhaustive to 2^16, random 63-bit AND 80-bit,
     canonicity rejections, n=1 rejected everywhere (C12);
  L5 survivor identity: my g vector, N(k) formula vs my DIRECT
     never-drift-positive class count, cross-rig g equality, h vectors
     (C13 + DC1);
  L6 state-count diff vs the statement rows, sign-diff level set;
  L7 horizon push: j = 19, 20 for m = 3 rigs, j = 13, 14 for (5,+1);
  L8 Myhill-Nerode certificates: algorithm-independent lower bound on
     minimal size, verified against the pure orbit-simulation oracle
     (ORIGINAL leg);
  L9 my shortest witnesses (bit length + value) for later diff vs author
     data;
  M1/M2/M3 mutation legs (planted violations must be caught).
"""

import argparse
import json
import random
import sys
import time
from collections import deque

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from aut import DFA, build_dfa_lazy, product, minimize, moore, trim, canon, hopcroft, enc  # noqa: E402

# ---------------------------------------------------------------------------
# statement data (typed from _index.md by hand)

RIGS = {"3p": (3, 1), "3m": (3, -1), "5p": (5, 1)}
K_STMT = {"3p": 18, "3m": 18, "5p": 12}
K_PUSH = {"3p": 20, "3m": 20, "5p": 14}
SIZES_STMT = {
    "3p": [4, 5, 1, 7, 10, 1, 15, 22, 1, 34, 1, 67, 109, 1, 198, 325, 1, 567],
    "3m": [4, 5, 1, 7, 10, 1, 13, 22, 1, 37, 1, 68, 110, 1, 198, 328, 1, 568],
    "5p": [4, 1, 6, 1, 11, 1, 20, 1, 1, 49, 1, 102],
}
SIGN_DIFF_LEVELS = {7, 10, 12, 13, 16, 18}

# ---------------------------------------------------------------------------
# map, oracle, exact division helpers


def T(n, m, b):
    return n // 2 if n % 2 == 0 else (m * n + b) // 2


def sigma_upto(n, m, b, cap):
    """Least t in [1, cap] with T^t(n) < n, else None (sigma > cap)."""
    x = n
    for t in range(1, cap + 1):
        x = T(x, m, b)
        if x < n:
            return t
    return None


def ceil_div(p, q):
    return -((-p) // q)


# ---------------------------------------------------------------------------
# interval machinery (n-level and v-level; None = +infinity)


def norm_ivs(ivs):
    """Sort, drop empty, merge touching/overlapping. [(a,b)], b None = inf."""
    xs = [(a, b) for (a, b) in ivs if b is None or a <= b]
    xs.sort(key=lambda ab: ab[0])
    out = []
    for a, b in xs:
        if out:
            pa, pb = out[-1]
            if pb is None:
                break
            if a <= pb + 1:
                out[-1] = (pa, b if b is None else max(pb, b))
                continue
        out.append((a, b))
    return tuple(out)


def ivs_contains(ivs, x):
    for a, b in ivs:
        if a <= x and (b is None or x <= b):
            return True
    return False


def deriv_ivs(ivs, t):
    """{x : t + 2x in ivs} for LSB-first derivative reading."""
    out = []
    for a, b in ivs:
        a2 = ceil_div(a - t, 2)
        b2 = None if b is None else (b - t) // 2
        if a2 < 0:
            a2 = 0
        out.append((a2, b2))
    return norm_ivs(out)


def n_rows_to_v_ivs(rows, c, M):
    """n-intervals -> v-intervals for n = c + M v, v >= 0, n >= 1."""
    out = []
    for a, b in rows:
        a = max(a, 1)
        lo = ceil_div(a - c, M)
        hi = None if b is None else (b - c) // M
        if lo < 0:
            lo = 0
        out.append((lo, hi))
    return norm_ivs(out)


def sub_rows(rows_j, lf1, uf1):
    """Class rows of F_j: rows_j minus (ray >= lf1 | piece <= uf1) of the
    level-(j-1) parent fold. Complement of the parent set on positives is
    the open gap [uf1+1, lf1-1]."""
    lo_gap = (uf1 or 0) + 1
    hi_gap = None if lf1 is None else lf1 - 1
    out = []
    for a, b in rows_j:
        a2 = max(a, lo_gap)
        if hi_gap is None:
            b2 = b
        else:
            b2 = hi_gap if b is None else min(b, hi_gap)
        out.append((a2, b2))
    return norm_ivs(out)


def fold_rows(lf, uf):
    rows = []
    if lf is not None:
        rows.append((max(lf, 1), None))
    if uf is not None and uf >= 1:
        rows.append((1, uf))
    return norm_ivs(rows)


# ---------------------------------------------------------------------------
# level sweep: per-class affine data, thresholds, folds, g/h vectors


class Level:
    __slots__ = ("j", "M", "lf", "uf", "ray", "pieceU", "g", "h_cond",
                 "h_memb", "ndirect", "lf_prev", "uf_prev")


def sweep(m, b, K, mutate=None):
    """Iterate levels 1..K. Yields Level records (fold arrays at j and j-1,
    level-j threshold arrays, g/h counts, direct survivor count).
    mutate='M2' perturbs g(5) by +1 downstream (handled by caller)."""
    A = [0]
    R = [0]
    lf = [None]
    uf = [None]
    drift_ever = [False]
    cont_ever_cond = [False]
    cont_ever_memb = [False]
    for j in range(1, K + 1):
        M = 1 << j
        half = M >> 1
        powm = [1]
        for _ in range(j + 2):
            powm.append(powm[-1] * m)
        A2 = [0] * M
        R2 = [0] * M
        lf2 = [None] * M
        uf2 = [None] * M
        ray2 = [None] * M
        piece2 = [None] * M
        drift2 = [False] * M
        cc2 = [False] * M
        cm2 = [False] * M
        g = h_cond = h_memb = 0
        for c in range(M):
            p = c & (half - 1) if j > 1 else 0
            a, rho = A[p], R[p]
            n_rep = c if c >= 1 else M
            t = ((powm[a] * n_rep + rho) >> (j - 1)) & 1
            a2 = a + t
            rho2 = (m * rho if t else rho) + (t * b) * half
            A2[c] = a2
            R2[c] = rho2
            d = M - powm[a2]
            rayN = pieceU = None
            if d > 0:
                rayN = max(rho2 // d + 1, 1)
            elif rho2 < 0:
                u = ceil_div(rho2, d) - 1
                if u >= 1:
                    pieceU = u
            ray2[c] = rayN
            piece2[c] = pieceU
            plf, puf = lf[p], uf[p]
            nlf = plf if rayN is None else (rayN if plf is None else min(plf, rayN))
            nuf = puf if pieceU is None else (pieceU if puf is None else max(puf, pieceU))
            lf2[c] = nlf
            uf2[c] = nuf
            if not drift_ever[p] and d > 0:
                g += 1
            drift2[c] = drift_ever[p] or d > 0
            cond_now = d > 0 or pieceU is not None
            memb_now = d > 0 or (pieceU is not None and
                                 ((1 <= c <= pieceU) or (c == 0 and M <= pieceU)))
            if cond_now and not cont_ever_cond[p]:
                h_cond += 1
            if memb_now and not cont_ever_memb[p]:
                h_memb += 1
            cc2[c] = cont_ever_cond[p] or cond_now
            cm2[c] = cont_ever_memb[p] or memb_now
        lev = Level()
        lev.j, lev.M = j, M
        lev.lf, lev.uf = lf2, uf2
        lev.lf_prev, lev.uf_prev = lf, uf
        lev.ray, lev.pieceU = ray2, piece2
        lev.g, lev.h_cond, lev.h_memb = g, h_cond, h_memb
        lev.ndirect = M - sum(drift2)
        yield lev
        A, R, lf, uf = A2, R2, lf2, uf2
        drift_ever, cont_ever_cond, cont_ever_memb = drift2, cc2, cm2


# ---------------------------------------------------------------------------
# automaton construction: trie prefix + interval-derivative suffix


def build_rows_dfa(j, rows_of_class):
    """Complete minimal-ready DFA for {canonical w : val(w) in the class-row
    set}. rows_of_class(c) -> normalized n-interval tuple for class c mod
    2^j. States: ('t', i, c) trie for i < j; ('s', ivs, last) suffix."""
    M = 1 << j

    def step(key, t):
        if key[0] == "t":
            _, i, c = key
            c2 = c + (t << i)
            if i + 1 < j:
                return ("t", i + 1, c2)
            ivs = n_rows_to_v_ivs(rows_of_class(c2), c2, M)
            if not ivs:
                return None
            return ("s", ivs, t)
        _, ivs, _ = key
        ivs2 = deriv_ivs(ivs, t)
        if not ivs2:
            return None
        return ("s", ivs2, t)

    def acc(key):
        if key[0] == "t":
            _, i, c = key
            if i == 0 or not (c >> (i - 1)) & 1:
                return False
            return ivs_contains(rows_of_class(c), c)
        _, ivs, last = key
        return last == 1 and ivs_contains(ivs, 0)

    return build_dfa_lazy((0, 1), ("t", 0, 0), step, acc)


def complement(d):
    return DFA(d.alphabet, d.delta, d.start, set(range(len(d.delta))) - d.accept)


def is_empty_lang(d):
    return not any(s in d.accept for s in range(len(d.delta))) or minimize(d).n == 1 and minimize(d).accept == set()


def product_empty(d1, d2):
    """Is L(d1) & L(d2) empty? Reachable product, early exit on accept."""
    seen = {(d1.start, d2.start)}
    q = deque(seen)
    while q:
        s, t = q.popleft()
        if s in d1.accept and t in d2.accept:
            return False
        for a in d1.alphabet:
            nk = (d1.delta[s][a], d2.delta[t][a])
            if nk not in seen:
                seen.add(nk)
                q.append(nk)
    return True


def shortest_accept(d):
    """BFS shortest accepted word (0-edge preferred); None if empty lang."""
    if d.start in d.accept:
        return []
    prev = {d.start: None}
    q = deque([d.start])
    while q:
        s = q.popleft()
        for a in (0, 1):
            t = d.delta[s][a]
            if t not in prev:
                prev[t] = (s, a)
                if t in d.accept:
                    w = []
                    cur = t
                    while prev[cur] is not None:
                        cur, letter = prev[cur]
                        w.append(letter)
                    return w[::-1]
                q.append(t)
    return None


def val(word):
    return sum(bit << i for i, bit in enumerate(word))


# ---------------------------------------------------------------------------
# Myhill-Nerode certificate (ORIGINAL leg)


def state_reps(d):
    """Shortest word reaching each state (all states of a minimal complete
    DFA are reachable)."""
    reps = {d.start: []}
    q = deque([d.start])
    while q:
        s = q.popleft()
        for a in (0, 1):
            t = d.delta[s][a]
            if t not in reps:
                reps[t] = reps[s] + [a]
                q.append(t)
    return reps


def distinguishers(d):
    """For every pair of distinct states of minimal DFA d, a word e with
    exactly one of the pair accepting after e. Moore-style rounds recording
    (letter, round) splits, then recursive reconstruction with memo."""
    n = len(d.delta)
    cls = [1 if s in d.accept else 0 for s in range(n)]
    when = {}
    for s in range(n):
        for t in range(s + 1, n):
            if cls[s] != cls[t]:
                when[(s, t)] = (0, None)
    rnd = 0
    while len(when) < n * (n - 1) // 2:
        rnd += 1
        sig = {s: (cls[s], cls[d.delta[s][0]], cls[d.delta[s][1]]) for s in range(n)}
        newcls_ids = {}
        newcls = [0] * n
        for s in range(n):
            newcls[s] = newcls_ids.setdefault(sig[s], len(newcls_ids))
        progressed = False
        for s in range(n):
            for t in range(s + 1, n):
                if (s, t) in when:
                    continue
                for a in (0, 1):
                    u, v = d.delta[s][a], d.delta[t][a]
                    key = (min(u, v), max(u, v))
                    if u != v and key in when:
                        when[(s, t)] = (rnd, a)
                        progressed = True
                        break
        if not progressed and len(when) < n * (n - 1) // 2:
            raise AssertionError("MN cert: some pair not distinguishable -- DFA not minimal?")
        cls = newcls
    memo = {}

    def word_for(s, t):
        if s == t:
            raise AssertionError("same state")
        key = (min(s, t), max(s, t))
        if key in memo:
            return memo[key]
        rnd_, a = when[key]
        if a is None:
            w = []
        else:
            w = [a] + word_for(d.delta[key[0]][a], d.delta[key[1]][a])
        memo[key] = w
        return w

    return {(s, t): word_for(s, t) for s in range(n) for t in range(s + 1, n)}


def mn_certificate_check(d, j, m, b, cap):
    """Verify: the |d| state representatives are pairwise inequivalent for
    the ORACLE language {canonical w : sigma(val(w)) = j} -- checked by pure
    orbit simulation, no automata. Returns (n_states, n_pairs)."""
    reps = state_reps(d)
    assert len(reps) == len(d.delta), "unreachable states in minimal DFA"
    dist = distinguishers(d)
    rep_by_state = {s: w for s, w in reps.items()}

    def oracle(word):
        if not word or word[-1] != 1:
            return False
        return sigma_upto(val(word), m, b, cap) == j

    n_pairs = 0
    for (s, t), e in dist.items():
        w1 = rep_by_state[s] + e
        w2 = rep_by_state[t] + e
        r1, r2 = oracle(w1), oracle(w2)
        if r1 == r2:
            raise AssertionError(
                f"MN cert FAILED at pair ({s},{t}): oracle agrees ({r1}) on "
                f"{w1} / {w2}")
        n_pairs += 1
    return len(d.delta), n_pairs


# ---------------------------------------------------------------------------
# per-rig verification run


def beatty_staircase(m, K):
    """{j <= K : exists a >= 0 with 2^(j-1) <= m^a < 2^j} by integer powers."""
    out = set()
    a = 0
    p = 1
    while p < (1 << (K + 1)):
        j = p.bit_length()  # 2^(j-1) <= p < 2^j
        if 1 <= j <= K:
            out.add(j)
        a += 1
        p = m ** a
    return out


def run_rig(tag, quick=False, mutate=None, do_mn=True, push=True):
    m, b = RIGS[tag]
    K = K_STMT[tag]
    KB = K_PUSH[tag] if push else K
    res = {"rig": tag, "m": m, "b": b, "K": K, "KB": KB, "checks": {}, "sizes": {},
           "witness": {}, "g": [], "h_cond": [], "h_memb": [], "ndirect": [],
           "push": {}}
    ck = res["checks"]
    t0 = time.time()

    minB = {0: None}
    runE = None  # running union of E_i, minimized
    runF = None  # running union of F_i (route D), minimized
    fdir_all = {}
    stair = beatty_staircase(m, KB)

    for lev in sweep(m, b, KB, mutate):
        j = lev.j

        def frows_clean(c, lev=lev, j=j):
            rows = fold_rows(lev.lf[c], lev.uf[c])
            p = c & ((1 << (j - 1)) - 1) if j > 1 else 0
            return sub_rows(rows, lev.lf_prev[p], lev.uf_prev[p])

        # M1: remove exactly one guaranteed member from one class's F-row
        # (a +1 threshold nudge can be a semantic no-op -- endpoints are not
        # class-aligned -- so compute the first actual ray member and cut it)
        mut_target = None
        if mutate == "M1" and tag == "3p" and j == 8:
            for c in range(lev.M):
                rows = frows_clean(c)
                ray = [(a2, b2) for (a2, b2) in rows if b2 is None]
                if ray:
                    L = ray[0][0]
                    n0 = c + lev.M * ceil_div(L - c, lev.M)
                    mut_target = (c, n0)
                    break
            assert mut_target is not None, "M1: no nonempty ray row at j=8"

        def frows(c, lev=lev, j=j):
            rows = frows_clean(c)
            if mut_target is not None and c == mut_target[0]:
                n0 = mut_target[1]
                rows = norm_ivs(
                    [(a2, b2) if b2 is not None else (max(a2, n0 + 1), None)
                     for (a2, b2) in rows])
            return rows

        def brows(c, lev=lev):
            return fold_rows(lev.lf[c], lev.uf[c])

        def erows(c, lev=lev):
            rows = []
            if lev.ray[c] is not None:
                rows.append((lev.ray[c], None))
            if lev.pieceU[c] is not None:
                rows.append((1, lev.pieceU[c]))
            return norm_ivs(rows)

        cross = j <= 6  # Moore cross-check on small levels
        Fdir = minimize(build_rows_dfa(j, frows), cross_check=cross)
        Bj = minimize(build_rows_dfa(j, brows), cross_check=cross)
        Ej = minimize(build_rows_dfa(j, erows), cross_check=cross)

        # route B: F = B_j & ~B_{j-1}
        if minB[j - 1] is None:
            Fb = Bj
        else:
            Fb = minimize(product(Bj, complement(minB[j - 1]), lambda x, y: x and y))
        # route E: F = E_j & ~(E_1 | ... | E_{j-1})
        if runE is None:
            Fe = Ej
        else:
            Fe = minimize(product(Ej, complement(runE), lambda x, y: x and y))
        iso = canon(Fdir) == canon(Fb) == canon(Fe)
        ck.setdefault("c9_threeway_iso", {})[j] = iso

        # C10 premises
        if minB[j - 1] is not None:
            ck.setdefault("c10a_chain", {})[j] = product_empty(
                minB[j - 1], complement(Bj))
            ck.setdefault("c10_fj_disj_bprev", {})[j] = product_empty(
                Fdir, minB[j - 1])
        # C10b running union
        runF = Fdir if runF is None else minimize(
            product(runF, Fdir, lambda x, y: x or y))
        ck.setdefault("c10b_union_eq", {})[j] = canon(runF) == canon(Bj)

        # C11 emptiness vs staircase
        empty = len(Fdir.accept) == 0
        ck.setdefault("c11_empty_iff_off_staircase", {})[j] = (
            empty == (j not in stair))

        # sizes + witnesses
        if j <= K:
            res["sizes"][j] = Fdir.n
            res["g"].append(lev.g)
            res["h_cond"].append(lev.h_cond)
            res["h_memb"].append(lev.h_memb)
            res["ndirect"].append(lev.ndirect)
        else:
            res["push"][j] = {"size": Fdir.n, "iso": iso, "empty": empty,
                              "on_stair": j in stair, "g": lev.g,
                              "h_cond": lev.h_cond, "ndirect": lev.ndirect}
        w = shortest_accept(Fdir)
        if w is not None:
            res["witness"][j] = {"bits": len(w), "value": val(w)}
            # re-simulate: sigma of the witness value must be exactly j
            # (under mutation, record instead of assert so detection is
            # reported through the checks table, not a crash)
            sig_ok = sigma_upto(val(w), m, b, KB + 5) == j
            if mutate:
                ck.setdefault("witness_sigma", {})[j] = sig_ok
            else:
                assert sig_ok, f"witness sigma mismatch j={j}"

        fdir_all[j] = Fdir
        minB[j] = Bj
        runE = Ej if runE is None else minimize(
            product(runE, Ej, lambda x, y: x or y))
        if not quick:
            print(f"  [{tag}] j={j:2d} |F|min={Fdir.n:4d} iso={iso} "
                  f"empty={empty} g={lev.g} ({time.time()-t0:.1f}s)", flush=True)

    # belt-and-braces full pairwise disjointness (beyond author's spot pairs)
    pair_max = 10 if quick else 14
    allpairs = True
    for i in range(1, min(K, pair_max) + 1):
        for j2 in range(i + 1, min(K, pair_max) + 1):
            if not product_empty(fdir_all[i], fdir_all[j2]):
                allpairs = False
    for i in range(1, K):
        if not product_empty(fdir_all[i], fdir_all[K]):
            allpairs = False
    ck["c10c_full_pairs"] = allpairs

    # C12: oracle bridge
    NEXH = 1 << 12 if quick else 1 << 16
    ok_exh = True
    for n in range(1, NEXH + 1):
        sg = sigma_upto(n, m, b, KB)
        w = enc(n)
        for j in range(1, K + 1):
            if fdir_all[j].run(w) != (sg == j):
                ok_exh = False
                print(f"  ORACLE MISMATCH n={n} j={j}", flush=True)
    ck["c12_exhaustive"] = ok_exh
    rng = random.Random(43601)
    ok_rand = True
    NR = 20 if quick else 200
    for j in range(1, K + 1):
        for _ in range(NR):
            n = rng.getrandbits(62) | (1 << 62) | 1
            sg = sigma_upto(n, m, b, KB)
            if fdir_all[j].run(enc(n)) != (sg == j):
                ok_rand = False
        for _ in range(NR // 4):
            n = rng.getrandbits(79) | (1 << 79) | 1
            sg = sigma_upto(n, m, b, KB)
            if fdir_all[j].run(enc(n)) != (sg == j):
                ok_rand = False
    ck["c12_random_63_80"] = ok_rand
    ok_canon = True
    for j in range(1, K + 1):
        d = fdir_all[j]
        if d.run([]):
            ok_canon = False
        if d.run(enc(1)):
            ok_canon = False  # n=1 accepted nowhere
        w = shortest_accept(d)
        if w is not None and d.run(w + [0]):
            ok_canon = False  # trailing zero must reject
    ck["c12_canonicity"] = ok_canon

    # C13: survivor identity (my g, my direct count)
    gv = res["g"] + [res["push"][j]["g"] for j in sorted(res["push"])]
    nd = res["ndirect"] + [res["push"][j]["ndirect"] for j in sorted(res["push"])]
    if mutate == "M2":
        gv = list(gv)
        gv[4] += 1
    ok_id = True
    for k in range(1, KB + 1):
        Nk = (1 << k) - sum(gv[jj - 1] << (k - jj) for jj in range(1, k + 1))
        if Nk != nd[k - 1]:
            ok_id = False
    ck["c13_identity_vs_direct"] = ok_id

    # L6: state-count diff vs statement rows
    ck["sizes_match_statement"] = all(
        res["sizes"][j] == SIZES_STMT[tag][j - 1] for j in range(1, K + 1))

    # L8: MN certificates on flagship levels
    if do_mn and not quick:
        mn_levels = [K] if tag != "3p" else [13, K]
        for j in mn_levels:
            n_states, n_pairs = mn_certificate_check(fdir_all[j], j, m, b, KB + 5)
            ck.setdefault("mn_certificate", {})[j] = {
                "states": n_states, "pairs_checked": n_pairs}
            print(f"  [{tag}] MN cert j={j}: {n_states} states, "
                  f"{n_pairs} pairs oracle-verified", flush=True)

    res["elapsed"] = round(time.time() - t0, 1)
    return res


def flatten_ok(res):
    bad = []
    for k, v in res["checks"].items():
        if isinstance(v, dict):
            for j, ok in v.items():
                if ok is False:
                    bad.append(f"{k}[{j}]")
        elif v is False:
            bad.append(k)
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--rig", choices=list(RIGS), default=None)
    ap.add_argument("--mutate", choices=["M1", "M2", "M3"], default=None)
    ap.add_argument("--no-push", action="store_true")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    tags = [args.rig] if args.rig else list(RIGS)
    allres = {}
    for tag in tags:
        print(f"== rig {tag} (m={RIGS[tag][0]}, b={RIGS[tag][1]:+d}) ==", flush=True)
        res = run_rig(tag, quick=args.quick, mutate=args.mutate,
                      do_mn=not args.mutate, push=not args.no_push)
        if args.mutate == "M3" and tag == "3p":
            # corrupt a recorded witness, re-simulation must catch it
            j = 8
            wv = res["witness"][j]["value"] + 2
            caught = sigma_upto(wv, 3, 1, 25) != j
            res["checks"]["m3_witness_corruption_caught"] = caught
        bad = flatten_ok(res)
        res["failed_checks"] = bad
        allres[tag] = res
        print(f"== rig {tag}: {'ALL OK' if not bad else 'FAILED: ' + ', '.join(bad)} "
              f"({res['elapsed']}s) ==", flush=True)

    # cross-rig: g equality (3,+1) vs (3,-1); sign-diff level set
    if "3p" in allres and "3m" in allres:
        allres["cross"] = {}
        allres["cross"]["g_equal_3p_3m"] = allres["3p"]["g"] == allres["3m"]["g"]
        diff = sorted(j for j in range(1, K_STMT["3p"] + 1)
                      if allres["3p"]["sizes"][j] != allres["3m"]["sizes"][j])
        allres["cross"]["sign_diff_levels"] = diff
        allres["cross"]["sign_diff_matches_stmt"] = set(diff) == SIGN_DIFF_LEVELS
        allres["cross"]["h_cond_3m_all_ones"] = all(
            x == 1 for x in allres["3m"]["h_cond"])
        allres["cross"]["h_memb_3m_all_ones"] = all(
            x == 1 for x in allres["3m"]["h_memb"])
        for t2 in ("3p", "5p"):
            allres["cross"][f"h_eq_g_{t2}"] = (
                allres[t2]["h_cond"] == allres[t2]["g"]
                if t2 in allres else None)
        print("cross-rig:", json.dumps(allres["cross"]), flush=True)

    if args.out:
        with open(args.out, "w") as f:
            json.dump(allres, f, indent=1, default=str)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
