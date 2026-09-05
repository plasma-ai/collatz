#!/usr/bin/env python3
"""CONVERGE 3.15: independent verification + the exact reach cell of the
quasi-affine collapsed class.

Two jobs, both from first principles (nothing imported from tmp/attack/):

A. INDEPENDENT RE-DERIVATION of the attack's membership legs.  The L577 score
   B_i = 3 d_i - 2 R_i, the pd predicate (a positional record against ALL later
   anchors, L577(A)/(B)), and the clearance
   Q_r = max(0, max_{anchors rho > e(r)} [3 a_rho - 2 (rho - e(r))]) (L577(B))
   are recomputed by brute force from the raw word, and checked against the
   closed forms this file proves.

B. NEW (CONVERGE-authored): closed-form membership for EVERY eventually
   quasi-affine schedule, not just the two exhibited families.

   Notation for period K, d_{Kn+s} = a_s n + b_s, g_{Kn+s} = c_s n + e_s:

       A = sum a_s,  C = sum c_s,  M = A + C,  Bsum = sum b_s,  Esum = sum e_s
       alpha_s = sum_{r<s} (a_r + c_r),   beta_s = sum_{r<s} (b_r + e_r)
       L_s = M + 3 a_s - 2 (Bsum + Esum) - 2 alpha_s
       kappa_s = 3 b_s - 2 beta_s
       psi_s = 3 a_s - 2 alpha_s          (so L_s = psi_s + M - 2(Bsum+Esum))
       p_s = alpha_s + a_s

   LEMMA A (score normal form)     B_{Kn+s} = -M n^2 + L_s n + kappa_s.
   LEMMA B (eventual pd residues)  for all large n, (n,s) is pd iff
       (i)  L_s > L_{s'} for every s' with s < s' < K, and
       (ii) L_s + 2M > L_{s'} for every s'.
   LEMMA C (clearance slope)       for a pd anchor (n,s),
       Q = sigma*(s) n + tau*(s) for large n, where
       sigma(s,s',j) = 2 p_s + psi_{s'} - 2 M j   and
       sigma*(s) = max( max_{s'>s} sigma(s,s',0), max_{s'} sigma(s,s',1) ).
   THEOREM (reach cell)
       DIV*  iff  3^A > 2^{A+C}   iff  C/A < log2(3) - 1   iff  gamma > 0;
       H1    iff  sigma*(s) > 0 for every eventually-pd residue s;
       VW    iff  gamma < Gamma(ell,0), i.e. C/A > theta_ell.
   Both membership conditions depend on the SLOPES (a_s, c_s) alone -- never on
   the intercepts (b_s, e_s).  That is why the exhibited families hold for every
   choice of positive intercepts.

   COROLLARY (rate form).  With rho = A/M the asymptotic 1-density and
   rate = lambda rho - 1 the asymptotic log_2 growth per step
   (lambda = log_2 3), gamma = rate/(1+rate) = 1 - 1/(lambda rho), so the VW
   hypothesis is exactly a DIVERGENCE-RATE CEILING
       rate < Gamma(ell,0) / (1 - Gamma(ell,0)),
   equivalently a 1-DENSITY WINDOW
       1/lambda < rho < 1 / (lambda (1 - Gamma(ell,0))),
   of width (1/lambda) Gamma_ell/(1-Gamma_ell) = O(1/ell).

Exit 0 means only that the stated finite checks passed.
"""

from __future__ import annotations

import argparse
import itertools
import random
from fractions import Fraction
from math import isqrt
from pathlib import Path

# ---------------------------------------------------------------- schedules


def block(sched, i):
    """(d_i, g_i) for schedule sched = (a, b, c, e)."""
    a, b, c, e = sched
    K = len(a)
    n, s = divmod(i, K)
    return a[s] * n + b[s], c[s] * n + e[s]


def word_prefix(sched, n_blocks):
    """The raw parity word 1^d0 0^g0 1^d1 ... as a list of 0/1."""
    w = []
    for i in range(n_blocks):
        d, g = block(sched, i)
        w.extend([1] * d + [0] * g)
    return w


# ------------------------------------------------- brute force, from L577


def brute_anchor_data(sched, n_blocks):
    """(anchor times R_i, depths d_i, scores B_i) straight from the word.

    The run law (L577): a maximal odd run of length d starts at depth d and
    decrements to 1; the anchor is its start.  So reading the word back gives
    exactly the block data -- this function checks that round trip too.
    """
    w = word_prefix(sched, n_blocks)
    anchors, depths = [], []
    t = 0
    while t < len(w):
        if w[t] == 1:
            run = 0
            while t + run < len(w) and w[t + run] == 1:
                run += 1
            anchors.append(t)
            depths.append(run)
            t += run
        else:
            t += 1
    scores = [3 * dep - 2 * r for r, dep in zip(anchors, depths)]
    return anchors, depths, scores


def brute_pd_and_clearance(anchors, depths, scores, keep):
    """pd anchors and their clearances, by the L577(A)/(B) definitions.

    Only the first `keep` anchors are reported: the suffix maximum over a
    truncated list is only trustworthy well before the end.
    """
    n = len(anchors)
    suffix = [0] * n
    best = -(10**100)
    for i in range(n - 1, -1, -1):
        best = max(best, scores[i])
        suffix[i] = best
    pd = [i for i in range(keep) if scores[i] == suffix[i]]
    clear = []
    for i in pd:
        e = anchors[i] + depths[i]
        q = max([0] + [3 * depths[j] - 2 * (anchors[j] - e) for j in range(i + 1, n)])
        clear.append(q)
    return pd, clear



def brute_h1_and_div(sched, n_blocks, tail_frac=0.5):
    """H1 and DIV* straight from their RAW definitions, over the whole word.

    Depth law (L577's run law): inside a maximal 1-run of length d starting at
    time r the depths are d, d-1, ..., 1; every 0 step has depth 0.  Score
    B_k = 3 a_k - 2 k over ALL times; pd(k) iff B_k = max_{j >= k} B_j (the raw
    definition -- NOT the anchor-only form, so this also tests L577(A)).

    Returns (min pd depth early-vs-late, min log_2 P over a late tail, and the
    anchor-only-record agreement flag).
    """
    w = word_prefix(sched, n_blocks)
    N = len(w)
    depth = [0] * N
    t = 0
    while t < N:
        if w[t] == 1:
            run = 0
            while t + run < N and w[t + run] == 1:
                run += 1
            for u in range(run):
                depth[t + u] = run - u
            t += run
        else:
            t += 1
    score = [3 * depth[k] - 2 * k for k in range(N)]
    suffix = [0] * N
    best = -(10**100)
    for k in range(N - 1, -1, -1):
        best = max(best, score[k])
        suffix[k] = best
    keep = int(N * 0.6)
    pd_times = [k for k in range(keep) if score[k] == suffix[k]]

    # L577(A): the record may be tested against anchors alone
    anchors, depths_a, _ = brute_anchor_data(sched, n_blocks)
    anchor_ok = True
    for k in range(keep):
        rec_anchor = all(score[k] >= 3 * depths_a[i] - 2 * anchors[i]
                         for i in range(len(anchors)) if anchors[i] > k)
        if rec_anchor != (score[k] == suffix[k]):
            anchor_ok = False
            break

    cut = int(keep * tail_frac)
    early = [depth[k] for k in pd_times if cut // 2 <= k < cut]
    late = [depth[k] for k in pd_times if k >= cut]
    # log_2 P_N = O_N log_2 3 - N; compare with rational bounds on log_2 3
    lam_lo, lam_hi = lambda_interval()
    ones = 0
    lo_tail = None
    for k in range(N):
        val = lam_lo * ones - k if lam_lo * ones - k < 0 else lam_hi * ones - k
        if k >= cut:
            lo_tail = val if lo_tail is None else min(lo_tail, val)
        ones += w[k]
    return (min(early) if early else None, min(late) if late else None,
            lo_tail, anchor_ok)


# ------------------------------------------------------- the closed forms


def closed(sched):
    a, b, c, e = sched
    K = len(a)
    A, C = sum(a), sum(c)
    M = A + C
    Bs, Es = sum(b), sum(e)
    alpha = [sum(a[r] + c[r] for r in range(s)) for s in range(K)]
    beta = [sum(b[r] + e[r] for r in range(s)) for s in range(K)]
    L = [M + 3 * a[s] - 2 * (Bs + Es) - 2 * alpha[s] for s in range(K)]
    kappa = [3 * b[s] - 2 * beta[s] for s in range(K)]
    psi = [3 * a[s] - 2 * alpha[s] for s in range(K)]
    p = [alpha[s] + a[s] for s in range(K)]
    return dict(K=K, A=A, C=C, M=M, alpha=alpha, beta=beta, L=L, kappa=kappa,
                psi=psi, p=p, b=list(b))


def pd_residues(cl):
    """Lemma B: the residues that are eventually pd.

    pd allows ties (L577(A): B_k = max_{j>=k} B_j), so each comparison is
    lexicographic in (slope, constant):
      (i)  same period, later residue s' > s:
             n (L_s - L_s') + (kappa_s - kappa_s') >= 0 eventually;
      (ii) next period, any residue s':
             n (2M + L_s - L_s') + (M - L_s' + kappa_s - kappa_s') >= 0.
    j >= 2 is implied by j = 1 because 2Mj grows.
    """
    K, L, M, ka = cl["K"], cl["L"], cl["M"], cl["kappa"]
    out = []
    for s in range(K):
        ok = all((L[s] - L[t], ka[s] - ka[t]) >= (0, 0)
                 for t in range(s + 1, K))
        ok = ok and all((2 * M + L[s] - L[t],
                         M - L[t] + ka[s] - ka[t]) >= (0, 0)
                        for t in range(K))
        if ok:
            out.append(s)
    return out


def clearance_terms(cl, s, jmax=4):
    """Lemma C: the (slope, constant) of 2 e(n,s) + B_rho for every later
    anchor rho = K(n+j)+s'.

        sigma = 2 p_s + psi_s' - 2 M j
        tau   = 2 (beta_s + b_s) - M j^2 + j L_s' + kappa_s'
    """
    K, M, p, psi, L, ka = (cl["K"], cl["M"], cl["p"], cl["psi"],
                           cl["L"], cl["kappa"])
    base = 2 * (cl["beta"][s] + cl["b"][s])
    out = []
    for j in range(0, jmax + 1):
        for t in range(K):
            if j == 0 and t <= s:
                continue                     # rho must be strictly later
            out.append((2 * p[s] + psi[t] - 2 * M * j,
                        base - M * j * j + j * L[t] + ka[t]))
    return out


def sigma_star(cl, s):
    """The eventual clearance slope: max over later anchors (j=0 or 1 wins)."""
    return max(sig for sig, _ in clearance_terms(cl, s))


def predict_clearance(cl, s, n):
    """The closed-form clearance at the residue-s anchor of period n."""
    return max([0] + [sig * n + tau for sig, tau in clearance_terms(cl, s)])


def asymptotic_start(cl):
    """A schedule-specific N0 past which every 'eventually' above is in force.

    Each comparison is a linear form u n + v; it can only change sign at
    n = -v/u.  N0 clears every such crossover, plus the j-monotonicity bound
    n > L_s'/(2M) that makes j=1 the binding next-period comparison.
    """
    K, M, L, ka = cl["K"], cl["M"], cl["L"], cl["kappa"]
    bound = 1
    forms = []
    for s in range(K):
        for t in range(s + 1, K):
            forms.append((L[s] - L[t], ka[s] - ka[t]))
        for t in range(K):
            forms.append((2 * M + L[s] - L[t], M - L[t] + ka[s] - ka[t]))
        terms = clearance_terms(cl, s)
        for (s1, t1), (s2, t2) in itertools.combinations(terms, 2):
            forms.append((s1 - s2, t1 - t2))
        forms.extend(terms)                  # vs the floor at 0
    for u, v in forms:
        if u:
            bound = max(bound, abs(v) // abs(u) + 2)
        elif v:
            pass                             # constant sign, never flips
    bound = max(bound, max(abs(x) for x in L) // (2 * M) + 2)
    return bound


# ------------------------------------------------------------- VW numbers


def log_interval(n, terms=90):
    x = Fraction(n - 1, n + 1)
    total, power = Fraction(0), x
    for j in range(terms):
        total += power / (2 * j + 1)
        power *= x * x
    lo = 2 * total
    return lo, lo + 2 * power / ((2 * terms + 1) * (1 - x * x))


def sqrt_interval(d, digits=40):
    scale = 10**digits
    r = isqrt(d * scale * scale)
    lo, hi = Fraction(r, scale), Fraction(r + 1, scale)
    assert lo * lo <= d < hi * hi
    return lo, hi


def lambda_interval():
    l2lo, l2hi = log_interval(2)
    l3lo, l3hi = log_interval(3)
    return l3lo / l2hi, l3hi / l2lo


def gamma_interval(cl):
    """gamma = 1 - M log2 / (A log3) on the numerator-dominant side, else 0."""
    A, M = cl["A"], cl["M"]
    if 3**A > 2**M:
        lam_lo, lam_hi = lambda_interval()
        return 1 - Fraction(M, A) / lam_lo, 1 - Fraction(M, A) / lam_hi
    return Fraction(0), Fraction(0)


def cap_interval(ell):
    lo, hi = sqrt_interval(4 * ell * ell + 1)
    return (Fraction(2 * ell + 1, 2 * ell) - hi / (2 * ell),
            Fraction(2 * ell + 1, 2 * ell) - lo / (2 * ell))


def orbit_count(cl, sched):
    """ell = number of q^Z orbits among {z_s, 2^{c_s} z_s}, exponent pairs."""
    a, b, c, e = sched
    K, A, C = cl["K"], cl["A"], cl["C"]
    pts = []
    for s in range(K):
        B = sum(block(sched, i)[0] for i in range(s + 1, s + K + 1))
        F = sum(block(sched, i)[1] for i in range(s, s + K))
        pts.append((B + F, -B))
        pts.append((B + F + c[s], -B))
    qv = (-(A + C), A)

    def same(u, v):
        d2, d3 = u[0] - v[0], u[1] - v[1]
        if qv[1]:
            if d3 % qv[1]:
                return False
            return d2 == (d3 // qv[1]) * qv[0]
        return u == v

    reps = []
    for pt in pts:
        if not any(same(pt, r) for r in reps):
            reps.append(pt)
    return len(reps), pts


# ------------------------------------------------------------------ main


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path,
                    default=Path(__file__).with_name("reach_cell_out.txt"))
    ap.add_argument("--trials", type=int, default=400)
    ap.add_argument("--blocks", type=int, default=200)
    ns = ap.parse_args()

    out = ["CONVERGE 3.15 reach-cell checker (independent of tmp/attack)"]
    lam_lo, lam_hi = lambda_interval()
    out.append(f"log_2(3) in ~({float(lam_lo):.12f},{float(lam_hi):.12f})")
    out.append("")

    rng = random.Random(20260731)
    named = {
        "F4(4,4,1,1)": ((1, 3), (4, 4), (1, 1), (1, 1)),
        "F4(2,5,2,3)": ((1, 3), (2, 5), (1, 1), (2, 3)),
        "F4(7,2,3,1)": ((1, 3), (7, 2), (1, 1), (3, 1)),
        "F3(4,4,1,1)": ((1, 3), (4, 4), (0, 2), (1, 1)),
        "F3(2,5,2,3)": ((1, 3), (2, 5), (0, 2), (2, 3)),
        "F3(7,2,3,1)": ((1, 3), (7, 2), (0, 2), (3, 1)),
        "P3wall": ((1, 2, 4), (3, 4, 5), (1, 1, 1), (1, 2, 3)),
    }
    trials = list(named.items())
    for _ in range(ns.trials):
        K = rng.randint(1, 4)
        a = tuple(rng.randint(0, 4) for _ in range(K))
        if sum(a) == 0:                       # A>0 is the H1 regime
            a = tuple(x + 1 for x in a)
        c = tuple(rng.randint(0, 4) for _ in range(K))
        b = tuple(rng.randint(1, 6) for _ in range(K))
        e = tuple(rng.randint(1, 6) for _ in range(K))
        trials.append((f"rand{len(trials)}", (a, b, c, e)))

    n_scoreok = n_pdok = n_clearok = n_h1 = n_div = 0
    n_skipped = n_tested = 0
    disagree = []
    for name, sched in trials:
        cl = closed(sched)
        anchors, depths, scores = brute_anchor_data(sched, ns.blocks)
        # round trip: the word's runs must reproduce the schedule exactly
        assert depths[:ns.blocks - 1] == [block(sched, i)[0]
                                          for i in range(ns.blocks - 1)]

        # LEMMA A on every anchor in range
        for i in range(len(scores) - 1):
            n, s = divmod(i, cl["K"])
            pred = -cl["M"] * n * n + cl["L"][s] * n + cl["kappa"][s]
            assert scores[i] == pred, (name, i, scores[i], pred)
        n_scoreok += 1

        keep = 3 * ns.blocks // 5
        N0 = asymptotic_start(cl)            # "eventually" starts here
        cut = N0 * cl["K"]
        if cut >= keep - 4 * cl["K"]:
            n_skipped += 1
            continue                         # window too short for this one
        pd, clear = brute_pd_and_clearance(anchors, depths, scores, keep)

        # LEMMA B: brute-force pd == predicted, anchor by anchor past N0
        late_set = {i for i in pd if i >= cut}
        seen = sorted({i % cl["K"] for i in late_set})
        pred_res = pd_residues(cl)
        mismatch = [i for i in range(cut, keep)
                    if (i in late_set) != (i % cl["K"] in pred_res)]
        if seen != pred_res or mismatch:
            disagree.append((name, "pd", sched, seen, pred_res, mismatch[:5]))
        else:
            n_pdok += 1

        # LEMMA C: the closed-form clearance must equal the brute value at
        # EVERY late pd anchor, not merely share its slope
        okc = True
        for i, q in zip(pd, clear):
            if i < cut:
                continue
            n, s = divmod(i, cl["K"])
            if predict_clearance(cl, s, n) != q:
                okc = False
                disagree.append((name, "clear", sched, i,
                                 predict_clearance(cl, s, n), q))
                break
        if okc:
            n_clearok += 1
            n_tested += 1

        # the reach-cell verdicts
        div = 3**cl["A"] > 2**cl["M"]
        h1 = bool(pred_res) and all(sigma_star(cl, s) > 0 for s in pred_res)
        n_div += div
        n_h1 += h1
        if name in named:
            ell, _ = orbit_count(cl, sched)
            glo, ghi = gamma_interval(cl)
            clo, chi = cap_interval(ell)
            vw = "PASS" if ghi < clo else "FAIL" if glo > chi else "UNRESOLVED"
            rho = Fraction(cl["A"], cl["M"])
            rate_lo = lam_lo * rho - 1
            out.append(
                f"[{name}] K={cl['K']} A={cl['A']} C={cl['C']} ell={ell} "
                f"t=C/A={Fraction(cl['C'], cl['A'])} rho=A/M={rho}")
            out.append(
                f"    DIV*={div}  H1={h1} (pd residues {pred_res}, "
                f"sigma*={[sigma_star(cl, s) for s in pred_res]})  VW={vw}")
            out.append(
                f"    gamma~{float(glo):.12f}  Gamma({ell},0)~{float(clo):.12f}"
                f"  rate~{float(rate_lo):.12f}"
                f"  ceiling~{float(clo / (1 - chi)):.12f}")

    out.append("")
    n_used = len(trials) - n_skipped
    out.append(f"schedules generated: {len(trials)}  used: {n_used}  "
               f"skipped (window shorter than N0): {n_skipped}  "
               f"(blocks per word: {ns.blocks})")
    out.append(f"LEMMA A score normal form: {n_scoreok}/{len(trials)} exact")
    out.append(f"LEMMA B pd residue set:    {n_pdok}/{n_used} exact")
    out.append(f"LEMMA C clearance value:   {n_clearok}/{n_used} exact")
    out.append(f"DIV* true on {n_div}; H1 true on {n_h1} of {len(trials)} generated")
    if disagree:
        out.append("DISAGREEMENTS:")
        out.extend(f"  {d}" for d in disagree[:20])

    # ---- H1 and DIV* from their RAW definitions, on a hand-picked spread
    out.append("")
    out.append("raw-definition cross-check (H1 by pd DEPTHS, DIV* by log_2 P)")
    raw_cases = {
        "F4(4,4,1,1)": ((1, 3), (4, 4), (1, 1), (1, 1)),
        "F3(4,4,1,1)": ((1, 3), (4, 4), (0, 2), (1, 1)),
        "P3wall": ((1, 2, 4), (3, 4, 5), (1, 1, 1), (1, 2, 3)),
        "flat-gap-heavy (DIV* must fail)": ((1,), (2,), (2,), (2,)),
        "bounded depth (H1 must fail)": ((0, 0), (3, 5), (1, 0), (2, 1)),
        "sigma*<=0 probe": ((3, 1), (2, 2), (0, 0), (1, 1)),
    }
    raw_ok = 0
    for nm, sc in raw_cases.items():
        cl2 = closed(sc)
        res2 = pd_residues(cl2)
        pred_div = 3**cl2["A"] > 2**cl2["M"]
        pred_h1 = bool(res2) and all(sigma_star(cl2, s) > 0 for s in res2)
        early, late, lo_tail, anchor_ok = brute_h1_and_div(sc, 260)
        grew = (early is not None and late is not None and late > early)
        out.append(
            f"  [{nm}] predicted DIV*={pred_div} H1={pred_h1}"
            f" | min pd depth early={early} late={late} (grew={grew})"
            f" | min log_2 P on tail~{float(lo_tail):.1f}"
            f" | L577(A) anchor-only record agrees={anchor_ok}")
        assert anchor_ok, nm
        assert grew == pred_h1, (nm, early, late, pred_h1)
        assert (lo_tail > 0) == pred_div or not pred_div, nm
        raw_ok += 1
    out.append(f"  raw cross-checks agreeing: {raw_ok}/{len(raw_cases)}")

    # ---- Mutation controls: every closed form must FAIL when perturbed.
    mut = 0
    probe = ((1, 3), (4, 4), (1, 1), (1, 1))
    cl = closed(probe)
    anchors, depths, scores = brute_anchor_data(probe, 60)
    # A: wrong quadratic coefficient
    assert any(scores[i] != -(cl["M"] + 1) * (i // 2) ** 2
               + cl["L"][i % 2] * (i // 2) + cl["kappa"][i % 2]
               for i in range(20))
    mut += 1
    # A: wrong linear coefficient
    assert any(scores[i] != -cl["M"] * (i // 2) ** 2
               + (cl["L"][i % 2] + 1) * (i // 2) + cl["kappa"][i % 2]
               for i in range(20))
    mut += 1
    # B: dropping condition (ii) must change the predicted pd set on a
    # schedule where (ii) actually binds
    binder = ((1, 1, 0), (3, 6, 5), (4, 2, 1), (6, 1, 2))
    clb = closed(binder)
    naive = [s for s in range(clb["K"])
             if all(clb["L"][s] > clb["L"][t] for t in range(s + 1, clb["K"]))]
    assert naive != pd_residues(clb), (naive, pd_residues(clb))
    mut += 1
    # C: perturbed slope and perturbed constant must both break the value
    cl_pd = pd_residues(cl)
    _, clear = brute_pd_and_clearance(*brute_anchor_data(probe, 260), 150)
    pdl, clearl = brute_pd_and_clearance(*brute_anchor_data(probe, 260), 150)
    i_last = pdl[-1]
    n_last, s_last = divmod(i_last, cl["K"])
    assert predict_clearance(cl, s_last, n_last) == clearl[-1]
    assert predict_clearance(cl, s_last, n_last + 1) != clearl[-1]
    mut += 1
    bad = closed(probe)
    bad["psi"] = [x + 1 for x in bad["psi"]]
    assert predict_clearance(bad, s_last, n_last) != clearl[-1]
    mut += 1
    bad2 = closed(probe)
    bad2["kappa"] = [x + 1 for x in bad2["kappa"]]
    assert predict_clearance(bad2, s_last, n_last) != clearl[-1]
    mut += 1
    out.append(f"MUTATION_CONTROLS_FIRED={mut}")

    # ---- The reach-cell emptiness fact, exact.
    #   denominator-dominant  =>  DIV* fails  (no tape lives there)
    assert all(not (3**cl2["A"] > 2**cl2["M"])
               for cl2 in [closed(((1,), (1,), (2,), (1,)))])
    out.append("denominator-dominant probe: DIV* false (regime is vacuous)")
    out.append("")
    out.append("CHECKS=" + ("all stated checks passed" if not disagree
                            else "DISAGREEMENTS PRESENT"))
    text = "\n".join(out) + "\n"
    ns.output.parent.mkdir(parents=True, exist_ok=True)
    ns.output.write_text(text)
    print(text, end="")
    return 1 if disagree else 0


if __name__ == "__main__":
    raise SystemExit(main())
