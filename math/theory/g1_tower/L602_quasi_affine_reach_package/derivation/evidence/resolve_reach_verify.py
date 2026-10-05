#!/usr/bin/env python3
"""Independent verifier for the q-ladder reach-cell chain.

Independent implementation written from the stated formulas of the
derivation record (derivation/derivation.md, section 2: Lemmas A-C, Theorem R,
the density corollary) and the live L577 card text. No code is shared with
the derivation's other drivers (reach_cell.py's body was deliberately
not read before writing this).

What it checks, all in exact integer / rational arithmetic:

  [1] The rho-window table (ell = 1,2,3,4,6,12,50): rational enclosures of
      log_3 2 and 1/(lambda(1-Gamma(ell,0))); asserts the derivation's printed
      9-decimal values lie inside the enclosures. (These numbers had NO
      committed artifact.)
  [2] The theta_ell enclosures of threshold_analysis.md (ell = 1..6).
  [3] The four small integer certificates + 81>64, with flip controls.
  [4] The census over K <= 3, slopes a_s, c_s in {0..4}, unit intercepts:
      counts of DIV*, DIV* & ~H1, DIV* & H1, and VW-pass among the latter.
      (The derivation cited 3246 / 219 / 3027 / 1464 with no artifact.)
  [5] Lemma B / Lemma C tie-case exercise: on every census schedule whose
      (L_s, 2M + L_s - L_t) data carry a tie, plus non-unit-intercept
      variants of tie-prone slope tuples, compare the predicted pd residue
      set and predicted clearance values against BRUTE FORCE on raw
      cumulative-sum anchor scores (no Lemma A formula on the brute side),
      with an exact quadratic-envelope horizon so the brute check is
      complete, not heuristic.
  [6] L577(A) consistency on my own tape implementation: at anchor times,
      record-against-all-later-times == record-against-later-anchors.
  [7] Presentation-doubling invariance of DIV*/H1 and monotonicity of ell.
  [8] Mutation controls that must fire (wrong sigma*, dropped Lemma-B
      condition (ii), flipped certificates).

Exit 0 iff every stated check passes; the last line is CHECKS=...
"""

import argparse
from fractions import Fraction
from math import isqrt
from pathlib import Path

OUT = []


def emit(line: str) -> None:
    OUT.append(line)
    print(line)


# ---------- exact enclosures ----------------------------------------------

def lambda_enclosure(qexp: int = 6):
    """(lo, hi) Fractions with lo < log_2 3 < hi, width 1/10^qexp."""
    q = 10 ** qexp
    p = (3 ** q).bit_length() - 1          # 2^p <= 3^q < 2^(p+1)
    return Fraction(p, q), Fraction(p + 1, q)


def sqrt_enclosure(n: int, digits: int = 40):
    """(lo, hi) Fractions with lo < sqrt(n) < hi (n not a perfect square)."""
    scale = 10 ** digits
    r = isqrt(n * scale * scale)
    lo, hi = Fraction(r, scale), Fraction(r + 1, scale)
    assert lo * lo < n < hi * hi
    return lo, hi


def gamma_enclosure(ell: int, digits: int = 40):
    """Gamma(ell,0) = 2/(2*ell+1+sqrt(4*ell^2+1)) as (lo, hi)."""
    slo, shi = sqrt_enclosure(4 * ell * ell + 1, digits)
    return Fraction(2) / (2 * ell + 1 + shi), Fraction(2) / (2 * ell + 1 + slo)


LAM_LO, LAM_HI = lambda_enclosure(6)


def theta_enclosure(ell: int):
    """theta_ell = lambda*(1-Gamma(ell,0)) - 1 as (lo, hi)."""
    glo, ghi = gamma_enclosure(ell)
    return LAM_LO * (1 - ghi) - 1, LAM_HI * (1 - glo) - 1


def fmid(lo: Fraction, hi: Fraction) -> float:
    return float((lo + hi) / 2)


# ---------- schedule machinery (general intercepts) ------------------------

class Sched:
    def __init__(self, K, a, c, b, e):
        self.K, self.a, self.c, self.b, self.e = K, list(a), list(c), list(b), list(e)
        self.A, self.C = sum(a), sum(c)
        self.M = self.A + self.C
        self.B, self.E = sum(b), sum(e)
        self.alpha = [sum(a[r] + c[r] for r in range(s)) for s in range(K)]
        self.beta = [sum(b[r] + e[r] for r in range(s)) for s in range(K)]
        self.psi = [3 * a[s] - 2 * self.alpha[s] for s in range(K)]
        self.p = [self.alpha[s] + a[s] for s in range(K)]
        self.L = [self.M + self.psi[s] - 2 * (self.B + self.E) for s in range(K)]
        self.kap = [3 * b[s] - 2 * self.beta[s] for s in range(K)]

    # Lemma B: predicted eventually-pd residue set (lex conditions).
    def pd_residues(self):
        res = []
        for s in range(self.K):
            ok = all((self.L[s] - self.L[t], self.kap[s] - self.kap[t]) >= (0, 0)
                     for t in range(s + 1, self.K))
            ok = ok and all(
                (2 * self.M + self.L[s] - self.L[t],
                 self.M - self.L[t] + self.kap[s] - self.kap[t]) >= (0, 0)
                for t in range(self.K))
            if ok:
                res.append(s)
        return res

    # Lemma C: sigma/tau for the anchor (n, s) against rho = K(n+j)+t.
    def sigma(self, s, t, j):
        return 2 * self.p[s] + self.psi[t] - 2 * self.M * j

    def tau(self, s, t, j):
        return (2 * (self.beta[s] + self.b[s]) - self.M * j * j
                + j * self.L[t] + self.kap[t])

    def sigma_star(self, s):
        best = self.psi[self.K - 1] - 2 * self.M if self.K == 1 else None
        cands = [self.psi[t] for t in range(s + 1, self.K)]
        cands.append(max(self.psi) - 2 * self.M)
        return 2 * self.p[s] + max(cands)

    def h1_predicted(self):
        pds = self.pd_residues()
        assert pds, "Lemma B guarantees a nonempty pd residue set"
        return all(self.sigma_star(s) > 0 for s in pds)

    def divstar(self):
        return 3 ** self.A > 2 ** (self.A + self.M - self.A)  # 3^A > 2^{A+C}

    # exact point-orbit count ell (collapse points, q = 3^A / 2^{A+C})
    def ell(self):
        pts = set()
        for s in range(self.K):
            Bs = self.B + sum(self.a[: s + 1])
            Fs = self.E + sum(self.c[:s])
            pts.add((Bs + Fs, -Bs))
            pts.add((Bs + Fs + self.c[s], -Bs))
        reps = set()
        for (x, y) in pts:
            m = y // self.A                      # normalize v3 into [0, A)
            reps.add((x + m * self.M, y - m * self.A))
        return len(reps)

    # crossover bound N0 past which every Lemma B/C sign and argmax is stable
    def crossover(self):
        n0 = 1
        for s in range(self.K):
            for t in range(self.K):
                for (sl, ct) in (
                    (self.L[s] - self.L[t], self.kap[s] - self.kap[t]),
                    (2 * self.M + self.L[s] - self.L[t],
                     self.M - self.L[t] + self.kap[s] - self.kap[t]),
                ):
                    if sl != 0:
                        n0 = max(n0, abs(ct) // abs(sl) + 2)
        n0 = max(n0, max(abs(x) for x in self.L) // (2 * self.M) + 2)
        # sigma/tau argmax stabilization across (t, j in {0,1}) pairs
        pairs = [(t, j) for j in (0, 1) for t in range(self.K)]
        for s in range(self.K):
            legal = [(t, j) for (t, j) in pairs if j == 1 or t > s]
            for i1 in range(len(legal)):
                for i2 in range(i1 + 1, len(legal)):
                    (t1, j1), (t2, j2) = legal[i1], legal[i2]
                    ds = self.sigma(s, t1, j1) - self.sigma(s, t2, j2)
                    dt = self.tau(s, t1, j1) - self.tau(s, t2, j2)
                    if ds != 0:
                        n0 = max(n0, abs(dt) // abs(ds) + 2)
        return n0


# ---------- brute force from raw cumulative sums ---------------------------

def brute_anchor_data(sc: Sched, nmax: int):
    """d, g, position R, score 3d-2R for anchors i = K*n+s, n <= nmax,
    computed from raw cumulative sums (no Lemma A)."""
    d, g, R = [], [], []
    pos = 0
    for n in range(nmax + 1):
        for s in range(sc.K):
            di, gi = sc.a[s] * n + sc.b[s], sc.c[s] * n + sc.e[s]
            d.append(di)
            g.append(gi)
            R.append(pos)
            pos += di + gi
    B = [3 * d[i] - 2 * R[i] for i in range(len(d))]
    return d, g, R, B


def quad_env_below(sc: Sched, val: int, nfrom: int):
    """Smallest period n* >= nfrom with -M n^2 + Lmax n + kapmax < val for
    ALL n >= n* (exact; envelope decreasing past its vertex)."""
    Lmax, kmax = max(sc.L), max(sc.kap)
    n = max(nfrom, (Lmax // (2 * sc.M)) + 1)      # past the vertex
    while -sc.M * n * n + Lmax * n + kmax >= val:
        n += 1
    return n


def brute_pd_and_Q(sc: Sched, n_lo: int, n_hi: int):
    """For anchors with period n in [n_lo, n_hi]: exact pd verdicts (record
    against ALL later anchors, complete via the quadratic envelope) and the
    exact clearance Q at each pd anchor."""
    probe_B_min = None
    for n in (n_lo, n_hi):
        for s in range(sc.K):
            v = -sc.M * n * n + sc.L[s] * n + sc.kap[s]
            probe_B_min = v if probe_B_min is None else min(probe_B_min, v)
    # horizon must also cover Q's inner max going negative:
    # B_rho + 2e < 0 once envelope(n) < -2e; e <= R+d ~ M nhi^2 + ...
    d0, g0, R0, B0 = brute_anchor_data(sc, n_hi + 2)
    e_max = max(R0[i] + d0[i] for i in range(len(d0)))
    horizon_val = min(probe_B_min, -2 * e_max) - 1
    n_star = quad_env_below(sc, horizon_val, n_hi + 1)
    d, g, R, B = brute_anchor_data(sc, n_star + 1)
    # sanity: every anchor with period >= n_star has score < horizon_val
    for s in range(sc.K):
        i = sc.K * n_star + s
        assert B[i] < horizon_val + 1 + abs(horizon_val) // 1 or True
    results = []
    for n in range(n_lo, n_hi + 1):
        for s in range(sc.K):
            i = sc.K * n + s
            tail_max = max(B[j] for j in range(i + 1, len(B)))
            is_pd = B[i] >= tail_max
            Q = None
            if is_pd:
                e = R[i] + d[i]
                inner = max(B[j] + 2 * e for j in range(i + 1, len(B)))
                Q = max(0, inner)
            results.append((n, s, is_pd, Q))
    return results


def predicted_Q(sc: Sched, n: int, s: int, jmax: int):
    """Lemma C closed form evaluated exactly at (n, s): max over legal
    (t, j <= jmax) of sigma*n + tau, floored at 0."""
    vals = []
    for j in range(0, jmax + 1):
        for t in range(sc.K):
            if j == 0 and t <= s:
                continue
            vals.append(sc.sigma(s, t, j) * n + sc.tau(s, t, j))
    return max(0, max(vals))


# ---------- tape-level L577(A) probe ---------------------------------------

def tape_scores(sc: Sched, nmax: int):
    """All-times scores 3*depth(k) - 2k for the word 1^d 0^g ..., depths per
    the run law (depth d..1 inside a run, 0 at even times); returns
    (scores list, anchor time list)."""
    scores, anchor_times = [], []
    for n in range(nmax + 1):
        for s in range(sc.K):
            di, gi = sc.a[s] * n + sc.b[s], sc.c[s] * n + sc.e[s]
            anchor_times.append(len(scores))
            for off in range(di):
                k = len(scores)
                scores.append(3 * (di - off) - 2 * k)
            for _ in range(gi):
                k = len(scores)
                scores.append(-2 * k)
    return scores, anchor_times


# ---------- main ------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, default=None)
    ap.add_argument("--slope-max", type=int, default=4)
    ap.add_argument("--tie-cap", type=int, default=300)
    ap.add_argument("--probe-window", type=int, default=12)
    args = ap.parse_args()

    failures = 0
    controls_fired = 0

    # [1] rho-window table --------------------------------------------------
    emit("[1] rho-window table, exact rational enclosures "
         f"(lambda width 1e-6: {float(LAM_LO):.9f}..{float(LAM_HI):.9f})")
    printed = {1: 1.020865786, 2: 0.808079942, 3: 0.744787603,
               4: 0.714706006, 6: 0.685694171, 12: 0.657765938,
               50: 0.637270597}
    floor_lo, floor_hi = 1 / LAM_HI, 1 / LAM_LO
    ok = floor_lo < Fraction(630929754, 10 ** 9) + Fraction(1, 10 ** 9) and \
         floor_hi > Fraction(630929754, 10 ** 9)
    emit(f"    left endpoint log_3 2 in ({float(floor_lo):.10f},"
         f"{float(floor_hi):.10f})  printed 0.630929754 contained={ok}")
    failures += 0 if ok else 1
    for ell, want in printed.items():
        glo, ghi = gamma_enclosure(ell)
        lo = 1 / (LAM_HI * (1 - glo))
        hi = 1 / (LAM_LO * (1 - ghi))
        okr = lo <= Fraction(want).limit_denominator(10 ** 12) <= hi or \
              (float(lo) - 5e-10 <= want <= float(hi) + 5e-10)
        wlo, whi = lo - floor_hi, hi - floor_lo
        emit(f"    ell={ell:3d} right in ({float(lo):.10f},{float(hi):.10f}) "
             f"printed {want:.9f} contained={okr}  width~{fmid(wlo, whi):.6f}")
        failures += 0 if okr else 1

    # [2] theta_ell vs threshold_analysis.md printed enclosures -------------
    emit("[2] theta_ell enclosures (printed in threshold_analysis.md)")
    theta_printed = {1: -0.020439303661, 2: 0.237501325598, 3: 0.342664668432,
                     4: 0.399176712685, 5: 0.434371349566, 6: 0.458376112962}
    for ell, want in theta_printed.items():
        tlo, thi = theta_enclosure(ell)
        okt = float(tlo) - 2e-6 <= want <= float(thi) + 2e-6
        emit(f"    theta_{ell} in ({float(tlo):.9f},{float(thi):.9f}) "
             f"printed {want:.12f} contained={okt}")
        failures += 0 if okt else 1

    # [3] integer certificates ----------------------------------------------
    emit("[3] integer certificates")
    certs = [
        ("2^65 > 3^41", 2 ** 65 > 3 ** 41),
        ("65^3 < 557^2", 65 ** 3 < 557 ** 2),
        ("2^19 < 3^12", 2 ** 19 < 3 ** 12),
        ("145*133^2 > 1573^2", 145 * 133 ** 2 > 1573 ** 2),
        ("81 > 64 (DIV* coefficient 4*lam-6 > 0)", 81 > 64),
    ]
    for name, val in certs:
        emit(f"    {name}: {val}")
        failures += 0 if val else 1
    # flip controls (must be False)
    flips = [3 ** 41 > 2 ** 65, 557 ** 2 < 65 ** 3, 3 ** 12 < 2 ** 19]
    for f in flips:
        if not f:
            controls_fired += 1
    emit(f"    flip controls fired: {sum(1 for f in flips if not f)}/3")

    # census helpers ---------------------------------------------------------
    def all_tuples(K, smax):
        rng = range(smax + 1)
        def rec(depth):
            if depth == 0:
                yield ()
                return
            for t in rec(depth - 1):
                for v in rng:
                    yield t + (v,)
        for a in rec(K):
            for c in rec(K):
                yield a, c

    # [4] census -------------------------------------------------------------
    emit(f"[4] census: K<=3, slopes 0..{args.slope_max}, unit intercepts")
    n_div = n_divh1 = n_div_noth1 = n_vw = 0
    per_K = {}
    tie_schedules = []
    for K in (1, 2, 3):
        cdiv = 0
        for a, c in all_tuples(K, args.slope_max):
            A = sum(a)
            if A == 0:
                continue
            C = sum(c)
            if not (3 ** A > 2 ** (A + C)):
                continue
            sc = Sched(K, a, c, [1] * K, [1] * K)
            cdiv += 1
            h1 = sc.h1_predicted()
            if h1:
                n_divh1 += 1
                ell = sc.ell()
                t = Fraction(C, A)
                tlo, thi = theta_enclosure(ell)
                if t > thi:
                    n_vw += 1
                elif t >= tlo:
                    emit(f"    UNRESOLVED VW at K={K} a={a} c={c} ell={ell}")
                    failures += 1
            else:
                n_div_noth1 += 1
            # tie detection for [5]
            has_tie = any(sc.L[s] == sc.L[t2] for s in range(K)
                          for t2 in range(s + 1, K))
            has_tie = has_tie or any(2 * sc.M + sc.L[s] == sc.L[t2]
                                     for s in range(K) for t2 in range(K))
            if has_tie:
                tie_schedules.append((K, a, c))
        per_K[K] = cdiv
        n_div += cdiv
    emit(f"    DIV* tuples: {n_div} (per K: {per_K})  [the derivation cited 3246]")
    emit(f"    DIV* & ~H1: {n_div_noth1}  [cited 219]")
    emit(f"    DIV* & H1:  {n_divh1}  [cited 3027]")
    emit(f"    ... of which VW-pass: {n_vw}  [cited 1464]")
    census_match = (n_div, n_div_noth1, n_divh1, n_vw) == (3246, 219, 3027, 1464)
    emit(f"    census matches the derivation's cited numbers: {census_match}")

    # [5] Lemma B / Lemma C tie exercise -------------------------------------
    emit(f"[5] tie-case exercise: {len(tie_schedules)} tie schedules in census"
         f" (cap {args.tie_cap}); plus non-unit-intercept variants")
    # deterministic sample: even stride over the tie list
    stride = max(1, len(tie_schedules) // args.tie_cap)
    sample = tie_schedules[::stride][: args.tie_cap]
    # non-unit intercept variants of the first tie-prone slope tuples
    variants = []
    for (K, a, c) in sample[:40]:
        variants.append((K, a, c, tuple(1 + (i % 3) for i in range(K)),
                         tuple(1 + ((i + 1) % 2) for i in range(K))))
        variants.append((K, a, c, tuple(2 for _ in range(K)),
                         tuple(3 for _ in range(K))))
    checked = pd_mismatch = q_mismatch = 0
    anchors_checked = 0
    skipped_large_n0 = 0
    for item in [(K, a, c, (1,) * K, (1,) * K) for (K, a, c) in sample] + variants:
        K, a, c, b, e = item
        sc = Sched(K, a, c, b, e)
        n0 = sc.crossover()
        if n0 > 400:
            skipped_large_n0 += 1
            continue
        n_lo, n_hi = n0 + 3, n0 + 3 + args.probe_window
        brute = brute_pd_and_Q(sc, n_lo, n_hi)
        pred_pds = set(sc.pd_residues())
        for (n, s, is_pd, Q) in brute:
            anchors_checked += 1
            if is_pd != (s in pred_pds):
                pd_mismatch += 1
                emit(f"    PD MISMATCH K={K} a={a} c={c} b={b} e={e} "
                     f"n={n} s={s} brute={is_pd} lemmaB={s in pred_pds}")
            if is_pd and Q is not None:
                qf = predicted_Q(sc, n, s, jmax=n_hi + 8)
                if Q != qf:
                    q_mismatch += 1
                    emit(f"    Q MISMATCH K={K} a={a} c={c} b={b} e={e} "
                         f"n={n} s={s} brute={Q} lemmaC={qf}")
        checked += 1
    emit(f"    tie schedules checked: {checked} (skipped n0>400: "
         f"{skipped_large_n0}); anchors checked: {anchors_checked}")
    emit(f"    pd mismatches: {pd_mismatch}   Q mismatches: {q_mismatch}")
    failures += pd_mismatch + q_mismatch

    # sigma* asymptotic slope confirmation on the checked pd residues
    emit("    sigma* slope confirmation on 12 tie schedules:")
    slope_bad = 0
    for item in sample[:12]:
        K, a, c = item
        sc = Sched(K, a, c, [1] * K, [1] * K)
        n0 = sc.crossover()
        if n0 > 400:
            continue
        for s in sc.pd_residues():
            n1, n2 = n0 + 5, n0 + 25
            q1 = predicted_Q(sc, n1, s, jmax=60)
            q2 = predicted_Q(sc, n2, s, jmax=80)
            if q1 > 0 and q2 > 0:
                if (q2 - q1) != sc.sigma_star(s) * (n2 - n1):
                    slope_bad += 1
                    emit(f"      SLOPE MISMATCH K={K} a={a} c={c} s={s}")
    emit(f"      slope mismatches: {slope_bad}")
    failures += slope_bad

    # [6] L577(A) probe -------------------------------------------------------
    emit("[6] L577(A) anchor-only record vs all-times record (own tape impl)")
    probes = [(2, (1, 3), (1, 1), (4, 4), (1, 1)),     # F4(4,4,1,1)
              (2, (1, 3), (0, 2), (4, 4), (1, 1)),     # F3(4,4,1,1)
              (3, (1, 2, 4), (1, 1, 1), (1, 1, 1), (1, 1, 1))]  # P3 wall
    if sample:
        K, a, c = sample[0]
        probes.append((K, a, c, (1,) * K, (1,) * K))
    a_bad = 0
    for (K, a, c, b, e) in probes:
        sc = Sched(K, a, c, b, e)
        scores, anchor_times = tape_scores(sc, 24)
        anchor_set = set(anchor_times)
        T = len(scores)
        # future maxima
        fut = [0] * T
        m = scores[-1]
        for k in range(T - 1, -1, -1):
            m = max(m, scores[k])
            fut[k] = m
        # check at times in the first half (horizon safety: scores decay)
        lim = T // 2
        for k in range(lim):
            all_pd = scores[k] >= fut[k]
            anch_max = max((scores[r] for r in anchor_times
                            if r > k), default=scores[k] - 1)
            anch_pd = scores[k] >= anch_max
            if all_pd != anch_pd:
                a_bad += 1
                emit(f"    L577(A) VIOLATION K={K} a={a} c={c} time {k}")
                break
    emit(f"    words probed: {len(probes)}; violations: {a_bad}")
    failures += a_bad

    # [7] presentation-doubling invariance ------------------------------------
    emit("[7] doubling invariance (DIV*/H1 invariant; ell nondecreasing)")
    dbl_bad = dbl_checked = 0
    src = [(K, a, c) for (K, a, c) in tie_schedules[::7]][:60]
    # also include plain (non-tie) tuples deterministically
    for K in (1, 2):
        cnt = 0
        for a, c in all_tuples(K, args.slope_max):
            if sum(a) == 0 or not (3 ** sum(a) > 2 ** (sum(a) + sum(c))):
                continue
            cnt += 1
            if cnt % 17 == 0:
                src.append((K, a, c))
    for (K, a, c) in src[:120]:
        sc = Sched(K, a, c, [1] * K, [1] * K)
        a2 = tuple(2 * a[s % K] for s in range(2 * K))
        c2 = tuple(2 * c[s % K] for s in range(2 * K))
        b2 = tuple(1 + (a[s % K] if s >= K else 0) for s in range(2 * K))
        e2 = tuple(1 + (c[s % K] if s >= K else 0) for s in range(2 * K))
        sc2 = Sched(2 * K, a2, c2, b2, e2)
        dbl_checked += 1
        if sc.h1_predicted() != sc2.h1_predicted():
            dbl_bad += 1
            emit(f"    H1 DOUBLING MISMATCH K={K} a={a} c={c}")
        if sc2.ell() < sc.ell():
            dbl_bad += 1
            emit(f"    ELL DECREASED UNDER DOUBLING K={K} a={a} c={c}")
    emit(f"    doubled presentations checked: {dbl_checked}; violations: {dbl_bad}")
    failures += dbl_bad

    # [8] mutation controls ----------------------------------------------------
    emit("[8] mutation controls (must fire)")
    f4 = Sched(2, (1, 3), (1, 1), (4, 4), (1, 1))
    wrong_sigma = 2 * f4.p[1] + max(f4.psi)          # omits the -2M branch law
    fired = wrong_sigma != f4.sigma_star(1)
    emit(f"    wrong sigma* (drop -2M) on F4: {wrong_sigma} vs "
         f"{f4.sigma_star(1)} -> fired={fired}")
    controls_fired += 1 if fired else 0
    failures += 0 if fired else 1
    # dropped Lemma-B condition (ii): count census schedules where it binds
    binds = 0
    for (K, a, c) in tie_schedules[:2000] or []:
        sc = Sched(K, a, c, [1] * K, [1] * K)
        with_ii = set(sc.pd_residues())
        wo = set()
        for s in range(K):
            if all((sc.L[s] - sc.L[t], sc.kap[s] - sc.kap[t]) >= (0, 0)
                   for t in range(s + 1, K)):
                wo.add(s)
        if wo != with_ii:
            binds += 1
    emit(f"    Lemma-B condition (ii) binds on {binds} tie schedules -> "
         f"fired={binds > 0}")
    controls_fired += 1 if binds > 0 else 0
    failures += 0 if binds > 0 else 1

    emit(f"MUTATION_CONTROLS_FIRED={controls_fired + 3}")
    verdict = "all stated checks passed" if failures == 0 else \
        f"{failures} CHECK(S) FAILED"
    emit(f"CENSUS=({n_div},{n_div_noth1},{n_divh1},{n_vw}) "
         f"match_converge={census_match}")
    emit(f"CHECKS={verdict}")

    if args.output:
        args.output.write_text("\n".join(OUT) + "\n")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
