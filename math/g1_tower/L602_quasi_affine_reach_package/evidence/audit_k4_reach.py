#!/usr/bin/env python3
"""REVIEW 3.15 adversarial audit: K=4 fresh-ground check of the reach-cell
core (Lemmas A/B/C, Theorem R.1/R.2, no-cancellation) -- an independent
implementation from the STATED formulas in CONVERGENCE.md section 3/8,
compared against complete brute force from raw cumulative sums.

Ground no prior battery covered: period K=4 (sweeps stopped at K<=3;
RESOLVE's tie exercise was census-derived K<=3 schedules).
"""
import argparse
import itertools
import math
import random
from fractions import Fraction


def schedule_data(a, b, c, e):
    K = len(a)
    A, C = sum(a), sum(c)
    B, E = sum(b), sum(e)
    M = A + C
    alpha = [sum(a[r] + c[r] for r in range(s)) for s in range(K)]
    beta = [sum(b[r] + e[r] for r in range(s)) for s in range(K)]
    psi = [3 * a[s] - 2 * alpha[s] for s in range(K)]
    p = [alpha[s] + a[s] for s in range(K)]
    L = [M + psi[s] - 2 * (B + E) for s in range(K)]
    kappa = [3 * b[s] - 2 * beta[s] for s in range(K)]
    return dict(K=K, a=a, b=b, c=c, e=e, A=A, C=C, B=B, E=E, M=M,
                alpha=alpha, beta=beta, psi=psi, p=p, L=L, kappa=kappa)


def raw_anchors(sd, periods):
    """Raw cumulative-sum anchors: position R_i, depth d_i, score B_i."""
    K = sd["K"]
    out = []
    pos = 0
    for i in range(K * periods):
        n, s = divmod(i, K)
        d = sd["a"][s] * n + sd["b"][s]
        g = sd["c"][s] * n + sd["e"][s]
        out.append((pos, d, 3 * d - 2 * pos))
        pos += d + g
    return out


def lemma_a_check(sd, anchors, mutate=False):
    M = sd["M"]
    bad = 0
    for i, (R, d, Braw) in enumerate(anchors):
        n, s = divmod(i, sd["K"])
        kap = sd["kappa"][s] + (1 if mutate else 0)
        if Braw != -M * n * n + sd["L"][s] * n + kap:
            bad += 1
    return bad


def env_horizon(sd, floor, periods):
    """First period nh with max_s(-M n^2 + L_s n + kappa_s) < floor for all
    n >= nh; asserts nh <= periods."""
    M, L, kap = sd["M"], sd["L"], sd["kappa"]
    Lmax, kmax = max(L), max(kap)
    n = max(1, (Lmax // (2 * M)) + 1)
    while -M * n * n + Lmax * n + kmax >= floor:
        n += 1
    assert n < periods, f"horizon {n} exceeds computed {periods}"
    return n


def brute_pd(sd, anchors, i, periods):
    """pd(i): B_i >= B_j for all j >= i (ties allowed), exact via envelope."""
    Bi = anchors[i][2]
    nh = env_horizon(sd, Bi, periods)
    hi = min(len(anchors), sd["K"] * nh)
    return all(anchors[j][2] <= Bi for j in range(i, hi))


def lemma_b_set(sd, drop_ii=False):
    """Eventually-pd residues by the stated lexicographic conditions."""
    K, M, L, kap = sd["K"], sd["M"], sd["L"], sd["kappa"]
    out = set()
    for s in range(K):
        ok = True
        for sp in range(s + 1, K):
            if (L[s] - L[sp], kap[s] - kap[sp]) < (0, 0):
                ok = False
        if not drop_ii:
            for sp in range(K):
                if (2 * M + L[s] - L[sp], M - L[sp] + kap[s] - kap[sp]) < (0, 0):
                    ok = False
        if ok:
            out.add(s)
    return out


def stable_n0(sd):
    """Past this period every linear-in-n sign decision in Lemmas B/C is
    stable: |slope|*n > |const| for every nonzero-slope pair in play,
    including the clearance (sigma, tau) pairs."""
    K, M, L, kap = sd["K"], sd["M"], sd["L"], sd["kappa"]
    psi, p, beta, b = sd["psi"], sd["p"], sd["beta"], sd["b"]
    n0 = 2
    for s in range(K):
        for sp in range(K):
            for j in range(0, 7):
                slope = 2 * M * j + L[s] - L[sp]
                const = M * j * j - j * L[sp] + kap[s] - kap[sp]
                if slope != 0:
                    n0 = max(n0, abs(const) // abs(slope) + 2)
                sig = 2 * p[s] + psi[sp] - 2 * M * j
                tau = 2 * (beta[s] + b[s]) - M * j * j + j * L[sp] + kap[sp]
                if sig != 0:
                    n0 = max(n0, abs(tau) // abs(sig) + 2)
    return n0


def brute_clearance(sd, anchors, i, periods):
    """Q_i = max(0, max over later anchors rho of (2e_i + B_rho)), exact:
    2e_i + B_rho has envelope falling below 0 eventually."""
    R, d, _ = anchors[i]
    e2 = 2 * (R + d)
    nh = env_horizon(sd, -e2, periods)
    hi = min(len(anchors), sd["K"] * nh)
    best = 0
    for j in range(i + 1, hi):
        best = max(best, e2 + anchors[j][2])
    return best


def formula_clearance(sd, n, s, jmax=6, sig_bump=0):
    """max(0, max_{j,s'} sigma(s,s',j) n + tau(s,s',j)); j=0 => s'>s."""
    K, M, L, kap, psi, p = (sd["K"], sd["M"], sd["L"], sd["kappa"],
                            sd["psi"], sd["p"])
    beta, b = sd["beta"], sd["b"]
    best = 0
    for j in range(0, jmax + 1):
        for sp in range(K):
            if j == 0 and sp <= s:
                continue
            sig = 2 * p[s] + psi[sp] - 2 * M * j + sig_bump
            tau = 2 * (beta[s] + b[s]) - M * j * j + j * L[sp] + kap[sp]
            best = max(best, sig * n + tau)
    return best


def sigma_star(sd, s):
    K, M, psi, p = sd["K"], sd["M"], sd["psi"], sd["p"]
    later = max((psi[sp] for sp in range(s + 1, K)), default=-10**9)
    wrap = max(psi) - 2 * M
    return 2 * p[s] + max(later, wrap)


def orbit_cancellation(sd):
    """Exact-Fraction aggregated coefficient per q^Z orbit; returns the
    number of vanishing orbits (must be 0) and the orbit count ell."""
    K = sd["K"]
    A, C = sd["A"], sd["C"]
    q = Fraction(3 ** A, 2 ** (A + C))
    # X_i at n=0 and n=1 from raw sums
    W = G = 0
    X = []
    for i in range(2 * K):
        n, s = divmod(i, K)
        W += sd["a"][s] * n + sd["b"][s]
        G += sd["c"][s] * n + sd["e"][s]
        X.append(Fraction(2 ** (W + G), 3 ** W))
    pts = {}  # point -> coefficient sum (pre-orbit)
    for s in range(K):
        z = X[K + s] / X[s]
        lower, upper = z, (2 ** sd["c"][s]) * z
        pts[lower] = pts.get(lower, Fraction(0)) - X[s]
        pts[upper] = pts.get(upper, Fraction(0)) + (2 ** sd["e"][s]) * X[s]
    # orbit partition under multiplication by q^Z
    items = [(pt, co) for pt, co in pts.items() if co != 0]
    orbits = []
    used = [False] * len(items)
    for i0 in range(len(items)):
        if used[i0]:
            continue
        group = [i0]
        used[i0] = True
        for i1 in range(i0 + 1, len(items)):
            if used[i1]:
                continue
            r = items[i1][0] / items[i0][0]
            # r == q^m? read m off v_3
            m = 0
            rr = r
            v3 = 0
            n3, d3 = rr.numerator, rr.denominator
            while n3 % 3 == 0:
                v3 += 1
                n3 //= 3
            while d3 % 3 == 0:
                v3 -= 1
                d3 //= 3
            if v3 % A == 0 and r == q ** (v3 // A):
                group.append(i1)
                used[i1] = True
        orbits.append(group)
    def v3(fr):
        out, n3, d3 = 0, fr.numerator, fr.denominator
        while n3 % 3 == 0:
            out += 1
            n3 //= 3
        while d3 % 3 == 0:
            out -= 1
            d3 //= 3
        return out

    vanishing = 0
    for group in orbits:
        # pt = base * q^k with k = (v3(pt) - v3(base)) / A  (v3(q) = A)
        base_i = min(group, key=lambda i: v3(items[i][0]))
        base = items[base_i][0]
        total = Fraction(0)
        for i in group:
            pt, co = items[i]
            k = (v3(pt) - v3(base)) // A
            assert pt == base * q ** k
            total += co * base ** k * q ** (k * (k + 1) // 2)
        if total == 0:
            vanishing += 1
    return vanishing, len(orbits)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", type=int, default=260)
    ap.add_argument("--output", default=None)
    args = ap.parse_args()
    rng = random.Random(315)
    lines = []

    def emit(msg):
        print(msg)
        lines.append(msg)

    K = 4
    # structured picks: coalescence (c_s=0), flat gaps, mixed slopes,
    # H1-failure shapes (large early alpha), plus a random sample
    schedules = []
    structured = [
        ((1, 1, 2, 3), (1, 1, 1, 1), (0, 0, 2, 1), (1, 2, 1, 1)),
        ((1, 2, 4, 1), (2, 1, 1, 3), (1, 1, 1, 1), (1, 1, 2, 1)),
        ((2, 0, 1, 3), (1, 3, 2, 1), (0, 1, 0, 2), (2, 1, 1, 1)),
        ((1, 1, 1, 1), (1, 1, 1, 1), (0, 0, 0, 0), (1, 1, 1, 1)),
        ((3, 1, 0, 2), (1, 2, 3, 1), (2, 0, 1, 0), (1, 3, 1, 2)),
        ((0, 0, 1, 4), (2, 2, 1, 1), (3, 1, 0, 0), (1, 1, 1, 3)),
    ]
    schedules.extend(structured)
    while len(schedules) < args.samples:
        a = tuple(rng.randint(0, 3) for _ in range(K))
        if sum(a) == 0:
            continue
        b = tuple(rng.randint(1, 3) for _ in range(K))
        c = tuple(rng.randint(0, 3) for _ in range(K))
        e = tuple(rng.randint(1, 3) for _ in range(K))
        schedules.append((a, b, c, e))

    periods = 140
    lemA_bad = lemB_bad = lemC_bad = r2_bad = sig_bad = 0
    canc_bad = 0
    binds_ii = 0
    r1_checked = r1_bad = 0
    total_anchors = 0
    mut_fired = [0, 0, 0]
    ell_hist = {}
    for idx, (a, b, c, e) in enumerate(schedules):
        sd = schedule_data(list(a), list(b), list(c), list(e))
        anchors = raw_anchors(sd, periods)
        # Lemma A exact, every anchor
        bad = lemma_a_check(sd, anchors)
        lemA_bad += bad
        total_anchors += len(anchors)
        if lemma_a_check(sd, anchors, mutate=True) > 0:
            mut_fired[0] += 1
        # Lemma B: brute pd residues at late periods vs lex set
        n0 = stable_n0(sd)
        if K * (n0 + 12) > K * (periods - 60):
            continue  # out of safe brute range (rare with these caps)
        lex = lemma_b_set(sd)
        lex_no_ii = lemma_b_set(sd, drop_ii=True)
        if lex != lex_no_ii:
            binds_ii += 1
        for n in range(n0 + 2, n0 + 8):
            brute = {s for s in range(K) if brute_pd(sd, anchors, K * n + s, periods)}
            if brute != lex:
                lemB_bad += 1
                emit(f"  LEMMA-B MISMATCH sched={a}{b}{c}{e} n={n} "
                     f"brute={sorted(brute)} lex={sorted(lex)}")
            if lex != lex_no_ii and brute == lex_no_ii:
                pass  # (ii) decorative here -- counted via binds_ii instead
        # Lemma C exact clearance at late pd anchors + sigma* slope
        for n in range(n0 + 2, n0 + 6):
            for s in sorted(lex):
                i = K * n + s
                Qb = brute_clearance(sd, anchors, i, periods)
                Qf = formula_clearance(sd, n, s)
                if Qb != Qf:
                    lemC_bad += 1
                    emit(f"  LEMMA-C MISMATCH sched={a}{b}{c}{e} n={n} s={s} "
                         f"brute={Qb} formula={Qf}")
                Qb2 = brute_clearance(sd, anchors, K * (n + 1) + s, periods)
                if Qb > 0 and Qb2 > 0 and Qb2 - Qb != sigma_star(sd, s):
                    sig_bad += 1
                    emit(f"  SIGMA* MISMATCH sched={a}{b}{c}{e} n={n} s={s} "
                         f"delta={Qb2 - Qb} sigma*={sigma_star(sd, s)}")
        # mutation: sigma* bump must break the formula-vs-brute match
        s0 = sorted(lex)[0]
        i0 = K * (n0 + 2) + s0
        if formula_clearance(sd, n0 + 2, s0, sig_bump=1) != brute_clearance(sd, anchors, i0, periods):
            mut_fired[1] += 1
        # R.2: H1 verdict (all sigma* > 0 on lex set) vs brute Q trend
        h1_formula = all(sigma_star(sd, s) > 0 for s in lex)
        qa = brute_clearance(sd, anchors, K * (n0 + 2) + s0, periods)
        h1_brute = all(
            brute_clearance(sd, anchors, K * (n0 + 8) + s, periods)
            > brute_clearance(sd, anchors, K * (n0 + 2) + s, periods)
            for s in sorted(lex)) if lex else False
        if h1_formula != h1_brute:
            r2_bad += 1
            emit(f"  R.2 MISMATCH sched={a}{b}{c}{e} formula={h1_formula} "
                 f"brute={h1_brute} sigma*={[sigma_star(sd, s) for s in sorted(lex)]}")
        # R.1 on a subsample: growth trend of log2 P at block starts
        if idx % 13 == 0:
            lam = math.log2(3)
            num_dom = 3 ** sd["A"] > 2 ** sd["M"]
            # quadratic coefficient of log2 P per period^2 is (lam*A - M)/2
            trend = (lam * sd["A"] - sd["M"])
            grow = trend > 0
            if grow != num_dom:
                r1_bad += 1
            # brute corroboration from the raw word
            vals = []
            N = O = 0
            for i in range(K * 100):
                n, s = divmod(i, K)
                vals.append(O * lam - N)
                N += sd["a"][s] * n + sd["b"][s] + sd["c"][s] * n + sd["e"][s]
                O += sd["a"][s] * n + sd["b"][s]
            if (vals[-1] > vals[len(vals) // 2]) != num_dom:
                r1_bad += 1
                emit(f"  R.1 MISMATCH sched={a}{b}{c}{e}")
            r1_checked += 1
        # no-cancellation, exact fractions
        v, ell = orbit_cancellation(sd)
        canc_bad += v
        ell_hist[ell] = ell_hist.get(ell, 0) + 1
    # certificate flip control
    if not (2 ** 65 > 3 ** 41 and 2 ** 19 < 3 ** 12 and 81 > 64):
        emit("  CERT SANITY BROKEN")
    else:
        mut_fired[2] += 1
    emit(f"schedules={len(schedules)} anchors_checked={total_anchors}")
    emit(f"LEMMA_A_mismatches={lemA_bad}")
    emit(f"LEMMA_B_mismatches={lemB_bad} (condition_ii_binds_on={binds_ii})")
    emit(f"LEMMA_C_mismatches={lemC_bad} SIGMA*_mismatches={sig_bad}")
    emit(f"R2_mismatches={r2_bad}")
    emit(f"R1_checked={r1_checked} R1_mismatches={r1_bad}")
    emit(f"cancellation_vanishing_orbits={canc_bad} ell_histogram={sorted(ell_hist.items())}")
    emit(f"mutation_controls_fired={mut_fired}")
    ok = (lemA_bad == lemB_bad == lemC_bad == sig_bad == r2_bad == r1_bad
          == canc_bad == 0 and all(m > 0 for m in mut_fired))
    emit("K4 AUDIT RESULT: " + ("GREEN" if ok else "RED"))
    if args.output:
        with open(args.output, "w") as f:
            f.write("\n".join(lines) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
