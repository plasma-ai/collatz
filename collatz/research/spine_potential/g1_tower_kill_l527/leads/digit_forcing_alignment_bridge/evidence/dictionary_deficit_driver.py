"""Independent CONVERGE verifier for the 1.20 attack product, plus the new work.

Nothing here is imported from or modelled on `tmp/attack/bridge_driver.py`.
w* is rebuilt from the rule stated on the corpus page
(`collatz/research/spine_potential/g1_tower_kill_l527/leads/reanchor_realizer_pinch/_index.md`,
THEOREM T: window `W(L, kappa)`, blocks `L_i = 2^(i+4)`, `kappa_i = 25(i+1)`),
and w_R from the literal schedule displayed in the 1.20 plan.

Exact integer arithmetic throughout.  One printed line per check.
"""

import json
import sys

CHECKS = []
FAILS = []


def check(name, ok, detail=None):
    CHECKS.append({"name": name, "ok": bool(ok), "detail": detail})
    if not ok:
        FAILS.append(name)
    print(("PASS " if ok else "FAIL ") + name
          + ("" if detail is None else "  " + json.dumps(detail)), flush=True)


# ---------------------------------------------------------------- the map T


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def orbit_word(m, n):
    w, x = [], m
    for _ in range(n):
        w.append(x % 2)
        x = T(x)
    return w


# ------------------------------------------- carries, least representatives


def carries(w):
    """O_n and C_n for n = 0..len(w), by the stated recurrence."""
    O, C = [0], [0]
    for n, b in enumerate(w):
        C.append(3 * C[n] + 2 ** n if b else C[n])
        O.append(O[n] + b)
    return O, C


def reps(w):
    """Closed form: R_n = (-C_n 3^-O_n) mod 2^n, y_n = (3^O_n R_n + C_n)/2^n."""
    O, C = carries(w)
    R, Y = [], []
    for n in range(len(w) + 1):
        mod = 2 ** n
        r = 0 if mod == 1 else (-C[n] * pow(pow(3, O[n], mod), -1, mod)) % mod
        R.append(r)
        num = 3 ** O[n] * r + C[n]
        assert num % mod == 0
        Y.append(num // mod)
    return O, C, R, Y


def stream(w):
    """O(N) incremental (O_n, C_n, R_n, y_n, eps_n, 3^O_n).

    At each n the two lifts R_n and R_n + 2^n have time-n endpoints y_n and
    y_n + 3^O_n, of opposite parity; the lift whose parity is w_n is taken.
    Cross-validated against the closed form at the block ends below.
    """
    O = C = R = y = 0
    p3 = 1
    Os, Cs, Rs, Ys, Es, P3 = [0], [0], [0], [0], [], [1]
    for n, b in enumerate(w):
        eps = 0 if y % 2 == b else 1
        if eps:
            R += 1 << n
            y += p3
        Es.append(eps)
        y = (3 * y + 1) // 2 if b else y // 2
        if b:
            C = 3 * C + (1 << n)
            O += 1
            p3 *= 3
        Os.append(O)
        Cs.append(C)
        Rs.append(R)
        Ys.append(y)
        P3.append(p3)
    return Os, Cs, Rs, Ys, Es, P3


# ------------------------------------------------------- word constructions


def wstar_window(L, kappa):
    """u_0 = 3L; D_k = floor((u_(k-1)-3)/5), u_k = u_(k-1) - 2 D_k - 2, stop at
    the first u_r <= kappa.  Pattern `0 1^D_r 0 1^D_(r-1) 0 ... 1^D_1 0`."""
    u, Ds = 3 * L, []
    while u > kappa:
        D = (u - 3) // 5
        Ds.append(D)
        u = u - 2 * D - 2
    word = [0]
    for D in reversed(Ds):
        word += [1] * D + [0]
    return word


def wstar(nblocks):
    w, anchors, blocks = [], [], []
    for i in range(1, nblocks + 1):
        L, kappa = 2 ** (i + 4), 25 * (i + 1)
        n_i = len(w)
        w += wstar_window(L, kappa)
        t_i = len(w)
        w += [1] * L
        anchors.append((t_i, L))
        blocks.append({"i": i, "n": n_i, "t": t_i, "L": L, "N": len(w)})
    return w, anchors, blocks


def wR(nblocks):
    """d_1 = 8, d_(i+1) = ceil(6 d_i/5), g_i = ceil(3 d_i/10); 1^d 0^g ..."""
    w, anchors, rows, d = [], [], [], 8
    for i in range(1, nblocks + 1):
        g = -((-3 * d) // 10)
        t_i = len(w)
        w += [1] * d
        anchors.append((t_i, d))
        rows.append({"i": i, "t": t_i, "d": d, "g": g, "N": len(w)})
        w += [0] * g
        d = -((-6 * d) // 5)
    return w, anchors, rows


# ================================================================== helpers


def all_words(nmax):
    for n in range(1, nmax + 1):
        for v in range(2 ** n):
            yield [(v >> j) & 1 for j in range(n)]


def maximal_one_runs(w):
    out, t = [], 0
    while t < len(w):
        if w[t] == 1:
            D = 0
            while t + D < len(w) and w[t + D] == 1:
                D += 1
            out.append((t, D))
            t += D
        else:
            t += 1
    return out


def verify_theorem_A(O, C, R, Y, windows):
    """(6), (7) and the digit reading of F on the given all-one windows."""
    bad = []
    for (t, D) in windows:
        F = (R[t + D] - R[t]) >> t
        if not 0 <= F < 2 ** D:
            bad.append(("range", t, D))
            continue
        md = 2 ** D
        if F != (-(Y[t] + 1) * pow(pow(3, O[t], md), -1, md)) % md:
            bad.append(("eq6", t, D))
        m = 2 ** (t + D)
        if R[t + D] != (-(C[t] + 2 ** t) * pow(pow(3, O[t], m), -1, m)) % m:
            bad.append(("eq7", t, D))
        for j in range(D):
            if (F >> j) & 1 != (R[t + j + 1] - R[t + j]) >> (t + j):
                bad.append(("digits", t, D, j))
    return bad


def verify_eq11(w, R, Y):
    for n in range(len(w)):
        eps = (R[n + 1] - R[n]) >> n
        if eps != ((Y[n] % 2) ^ w[n]):
            return (n, eps, Y[n] % 2, w[n])
    return None


# =============== battery 1: every word to length 14, closed form, no brute
FORMULA_NMAX = 14
bad_A, bad_11, bad_B, bad_N1 = [], [], [], []
nwords = nruns = 0
for w in all_words(FORMULA_NMAX):
    O, C, R, Y = reps(w)
    nwords += 1
    runs = maximal_one_runs(w)
    nruns += len(runs)
    bad_A += verify_theorem_A(O, C, R, Y, runs)
    e = verify_eq11(w, R, Y)
    if e:
        bad_11.append((w, e))
    for (t, D) in runs:
        F = (R[t + D] - R[t]) >> t
        conds = {F == 0, R[t + D] == R[t], (Y[t] + 1) % 2 ** D == 0}
        if len(conds) != 1:
            bad_B.append((w, t, D))
        # NEW N1.a / N1.b
        lhs = 2 ** t * (2 ** D - 1) - C[t]
        p = 3 ** O[t]
        if lhs > 0 and R[t + D] * p < lhs:
            bad_N1.append(("a", w, t, D))
        if lhs > 0:
            K = max(0, lhs.bit_length() - p.bit_length())
            while K >= 0 and lhs < p * 2 ** K:
                K -= 1
            if K >= 0 and R[t + D].bit_length() - 1 < K:
                bad_N1.append(("b", w, t, D, K))

check("exhaustive:theoremA_eq6_eq7_digitreading", not bad_A,
      {"words": nwords, "one_runs": nruns, "bad": len(bad_A), "nmax": FORMULA_NMAX})
check("exhaustive:eq11_strict_past_xor", not bad_11, {"bad": len(bad_11)})
check("exhaustive:corollaryB_equivalence", not bad_B, {"bad": len(bad_B)})
check("NEW exhaustive:N1a_lower_bound_and_N1b_forcing", not bad_N1, {"bad": len(bad_N1)})

# =============== battery 2: brute force over residues and lifts, length <= 9
BRUTE_NMAX = 9
bad_rep, bad_B2, bad_index, bad_index_exit = [], [], [], []
nwords2 = 0
for w in all_words(BRUTE_NMAX):
    n = len(w)
    O, C, R, Y = reps(w)
    nwords2 += 1
    brute = [r for r in range(2 ** n) if orbit_word(r, n) == w]
    if len(brute) != 1 or brute[0] != R[n]:
        bad_rep.append(w)
    x = R[n]
    for _ in range(n):
        x = T(x)
    if x != Y[n]:
        bad_rep.append(("y", w))
    for (t, D) in maximal_one_runs(w):
        F = (R[t + D] - R[t]) >> t
        if (F == 0) != (orbit_word(R[t], t + D)[t:] == [1] * D):
            bad_B2.append((w, t, D))
        hits = [h for h in range(2 ** D)
                if orbit_word(R[t] + (h << t), t + D)[t:] == [1] * D]
        if hits != [F]:
            bad_index.append((w, t, D, hits))
        if t + D < n and w[t + D] == 0:
            hits0 = [h for h in range(2 ** (D + 1))
                     if orbit_word(R[t] + (h << t), t + D + 1)[t:] == [1] * D + [0]]
            if len(hits0) != 1:
                bad_index_exit.append((w, t, D, hits0))

check("exhaustive:least_representative_vs_bruteforce", not bad_rep,
      {"words": nwords2, "bad": len(bad_rep), "nmax": BRUTE_NMAX})
check("exhaustive:corollaryB_tracking_leg_by_forward_T", not bad_B2, {"bad": len(bad_B2)})
check("exhaustive:alignment_index_exactly_2^D", not bad_index, {"bad": len(bad_index)})
check("exhaustive:with_exit_zero_index_exactly_2^(D+1)", not bad_index_exit,
      {"bad": len(bad_index_exit)})

# ----------------------- the (8) same-triple witness, re-derived from scratch
wit = {}
for pref in ("10", "01"):
    w = [int(c) for c in pref + "10"]
    O, C, R, Y = reps(w)
    wit[pref] = {"O_t": O[2], "C_t": C[2], "R_t": R[2], "y_t": Y[2],
                 "F": (R[3] - R[2]) >> 2, "realizer": R[4]}
check("witness:same_(t,D,O_t)=(2,1,1)_gives_F=0_and_F=1",
      wit["10"]["O_t"] == wit["01"]["O_t"] == 1
      and (wit["10"]["C_t"], wit["10"]["y_t"], wit["10"]["F"]) == (1, 1, 0)
      and (wit["01"]["C_t"], wit["01"]["y_t"], wit["01"]["F"]) == (2, 2, 1)
      and orbit_word(wit["10"]["realizer"], 4) == [1, 0, 1, 0]
      and orbit_word(wit["01"]["realizer"], 4) == [0, 1, 1, 0], wit)

# ------------------ the M=1 separation witness: (10)^inf, zero lifts only
w = [1, 0] * 200
O, C, R, Y = reps(w)
check("witness:M1_depth_one_returns_all_zero_lift",
      all(((R[t + 1] - R[t]) >> t) == 0 and Y[t] == 1 for t in range(2, 398, 2))
      and R[400] == 1, {"even_t_checked": 198, "nu": R[400]})

# ============================================== w*: rebuild and full battery
WSTAR, ANCHORS, BLOCKS = wstar(9)
N9 = len(WSTAR)
O, C, R, Y, E, P3 = stream(WSTAR)
beta = [R[b["N"]].bit_length() - 1 for b in BLOCKS]

check("wstar:rebuilt_from_corpus_rule_matches_published_N_and_t",
      [b["N"] for b in BLOCKS] == [64, 190, 470, 1061, 2282, 4772, 9807, 19945, 40302]
      and [b["t"] for b in BLOCKS] == [32, 126, 342, 805, 1770, 3748, 7759, 15849, 32110],
      {"N": [b["N"] for b in BLOCKS], "t": [b["t"] for b in BLOCKS], "len": N9})

# the incremental stream agrees with the closed form at every block end
badcf = []
for b in BLOCKS:
    n = b["N"]
    mod = 2 ** n
    if R[n] != (-C[n] * pow(pow(3, O[n], mod), -1, mod)) % mod:
        badcf.append(n)
    if 3 ** O[n] * R[n] + C[n] != 2 ** n * Y[n]:
        badcf.append(("y", n))
check("wstar:incremental_stream_equals_closed_form_at_block_ends", not badcf,
      {"block_ends": 9, "bad": len(badcf)})

check("wstar:beta_table_matches_corpus_table",
      beta == [63, 189, 464, 1058, 2281, 4771, 9806, 19943, 40300], {"beta": beta})
check("wstar:least_representative_realizes_prefix_forward_T",
      orbit_word(R[N9], N9) == WSTAR, {"N": N9})

bad = verify_theorem_A(O, C, R, Y, ANCHORS)
check("wstar:theoremA_at_all_9_anchors", not bad, {"anchors": 9, "bad": len(bad)})
allruns = maximal_one_runs(WSTAR)
bad = verify_theorem_A(O, C, R, Y, allruns)
check("wstar:theoremA_at_every_maximal_one_run", not bad,
      {"runs": len(allruns), "bad": len(bad)})

# THEOREM C (15)-(17)
badC, packets = [], []
for k, b in enumerate(BLOCKS):
    Bprev = 0 if k == 0 else BLOCKS[k - 1]["N"]
    t_i, N_i = b["t"], b["N"]
    Ai = (R[t_i] - R[Bprev]) >> Bprev
    Fi = (R[N_i] - R[t_i]) >> t_i
    if R[N_i] != R[Bprev] + (Ai << Bprev) + (Fi << t_i):
        badC.append(("eq16", b["i"]))
    if not (0 <= Ai < 2 ** (t_i - Bprev) and 0 <= Fi < 2 ** (N_i - t_i)):
        badC.append(("range", b["i"]))
    packets.append({"i": b["i"], "A_nonzero": int(Ai != 0), "F_nonzero": int(Fi != 0),
                    "F_v2": ((Fi & -Fi).bit_length() - 1) if Fi else None,
                    "F_top": (Fi.bit_length() - 1) if Fi else None,
                    "F_popcount": bin(Fi).count("1")})
check("wstar:theoremC_block_decomposition_eq16_and_ranges", not badC,
      {"blocks": 9, "bad": len(badC), "packets": packets})

# ================== NEW: the two closed-form series for nu(w), both directions
def series_check(w):
    """mine:  nu = -sum_(w_j=1) 2^j 3^-O_(j+1)
       ATTACK: nu = -1 - sum_(w_j=0) 2^j 3^-k_j   (k_j = ones strictly before j)"""
    n = len(w)
    mod = 2 ** n
    inv3 = pow(3, -1, mod)
    p = 1                      # 3^-O_j
    s_mine = s_att = 0
    for j, b in enumerate(w):
        if b:
            p = (p * inv3) % mod      # now 3^-O_(j+1)
            s_mine = (s_mine + (1 << j) * p) % mod
        else:
            s_att = (s_att + (1 << j) * p) % mod
    return (-s_mine) % mod, (-1 - s_att) % mod, mod


for label, w in (("wstar", WSTAR), ("wR", wR(25)[0]), ("M7_orbit", orbit_word(7, 80))):
    a, bb, mod = series_check(w)
    rn = reps(w)[2][len(w)] if label != "wstar" else R[N9]
    check("NEW series:mine_and_ATTACK_lacunary_both_equal_R_N (%s)" % label,
          a == rn and bb == rn, {"n": len(w), "R_N_bits": rn.bit_length()})

# ============ NEW: N2, the run-coordinate exact congruence and affine recursion
def runs_of(w):
    out, i = [], 0
    while i < len(w):
        b, j = w[i], i
        while j < len(w) and w[j] == b:
            j += 1
        out.append((b, i, j - i))
        i = j
    return out


def verify_N2(w, m, last_run_truncated=True):
    """Along m's orbit: at the start p of a one-run of length d followed by a
    zero-run of length g and then a one-run of length dn, with z = x_p + 1 and
    a = z / 2^d, check v2(z) = d, a = 3^-d (1 - 2^g) mod 2^(g+dn), and
    a_next = (3^d a - 1 + 2^g) / 2^(g+dn) with z_next = a_next 2^dn."""
    rs = runs_of(w)
    xs, x = [], m
    for _ in range(len(w) + 1):
        xs.append(x)
        x = T(x)
    seen, bad, notes = 0, 0, []
    for k in range(len(rs) - 2):
        b, p, d = rs[k]
        b0, _p0, g = rs[k + 1]
        b1, p1, dn = rs[k + 2]
        if b != 1 or b0 != 0 or b1 != 1:
            continue
        z = xs[p] + 1
        if (z & -z).bit_length() - 1 != d:
            bad += 1
            continue
        a = z >> d
        mod = 2 ** (g + dn)
        rhs = (pow(pow(3, d, mod), -1, mod) * (1 - 2 ** g)) % mod
        num = 3 ** d * a - 1 + 2 ** g
        seen += 1
        zn = xs[p1] + 1
        v2 = (zn & -zn).bit_length() - 1
        # the congruence forces v2(z_next) >= dn; "== dn" is the extra statement
        # that the next one-run is exactly dn long, which the word only asserts
        # when that run is not truncated by the end of the prefix.
        truncated = last_run_truncated and k + 2 == len(rs) - 1
        ok = (a % mod == rhs and num % mod == 0 and zn == (num // mod) << dn
              and (v2 >= dn if truncated else v2 == dn))
        if truncated:
            notes.append({"truncated_final_run": True, "dn": dn, "v2_z_next": v2})
        bad += 0 if ok else 1
    return seen, bad, notes


tot = totbad = 0
for m in range(1, 201):
    s, bd, _ = verify_N2(orbit_word(m, 120), m)
    tot += s
    totbad += bd
check("NEW N2:run_coordinate_congruence_on_integer_orbits", totbad == 0,
      {"seeds": 200, "run_triples": tot, "bad": totbad})

s, bd, notes = verify_N2(WSTAR, R[N9])
check("NEW N2:run_coordinate_congruence_on_wstar_prefix", bd == 0,
      {"run_triples": s, "bad": bd, "final_run_note": notes})
WR = wR(25)[0]
s2, b2, _ = verify_N2(WR, reps(WR)[2][len(WR)])
check("NEW N2:run_coordinate_congruence_on_wR_prefix", b2 == 0,
      {"run_triples": s2, "bad": b2})

# ================ NEW: N1, the archimedean deficit is one scalar, and it decides
rows = []
for (t_i, L_i) in ANCHORS:
    Lam = P3[t_i] + C[t_i]
    delta = (Lam.bit_length() - 1) - t_i - L_i
    lhs = 2 ** t_i * (2 ** L_i - 1) - C[t_i]
    rows.append({"t": t_i, "L": L_i, "delta": delta, "size_lane_positive": lhs > 0})
check("NEW N1:wstar_deficit_reproduces_corpus_T5_lock_margins",
      [r["delta"] for r in rows] == [-17, 1, 57, 192, 491, 1125, 2435, 5105, 10505],
      {"delta": [r["delta"] for r in rows]})
check("NEW N1:size_lane_vacuous_at_every_wstar_anchor_with_delta>=0",
      all((not r["size_lane_positive"]) or r["delta"] < 0 for r in rows), {"rows": rows})

sharp = []
for t in range(1, 9):
    for L in range(1, 9):
        Rw = reps([0] * t + [1] * L)[2]
        sharp.append(Rw[t + L] == 2 ** t * (2 ** L - 1)
                     and Rw[t + L].bit_length() - 1 == t + L - 1)
check("NEW N1:bound_attained_on_0^t1^L_family", all(sharp), {"cases": len(sharp)})

badc = []
for w in all_words(10):
    Ow, Cw, Rw, Yw = reps(w)
    for (t, D) in maximal_one_runs(w):
        Lam = 3 ** Ow[t] + Cw[t]
        delta = (Lam.bit_length() - 1) - t - D
        lhs = 2 ** t * (2 ** D - 1) - Cw[t]
        if delta >= 0 and lhs > 3 ** Ow[t]:
            badc.append((w, t, D, delta))
check("NEW N1c:delta>=0_implies_size_lane_bound_at_most_1", not badc, {"bad": len(badc)})

# The product-formula contradiction needs z_(J+1) - k_J log2 3 -> +infinity
# (it must beat the unknown constant log2(M+1+A_infinity)).  Exact integer form:
# gap_J = z_(J+1) - floor(log2 3^k_J).
zeros = [j for j in range(N9) if WSTAR[j] == 0]
gaps = [zeros[a + 1] - ((3 ** O[zeros[a]]).bit_length() - 1) for a in range(len(zeros) - 1)]
check("NEW N1:lacunary_lane_dead_on_wstar (sup_J gap_J bounded, gap_J -> -infinity)",
      max(gaps[6:]) < 0 and gaps[-1] < -10000 and max(gaps) == 19,
      {"zeros": len(zeros), "sup_all_J": max(gaps), "gap_first_8": gaps[:8],
       "gap_last_5": gaps[-5:], "argmax_zero_position": zeros[gaps.index(max(gaps))]})

# N1.d: the lacunary gap at the zero pair spanning an anchor is EXACTLY -delta_hat
badd = []
for (t_i, L_i) in ANCHORS:
    if t_i == 0 or WSTAR[t_i - 1] != 0:
        continue
    zj1 = next(j for j in range(t_i + L_i, N9) if WSTAR[j] == 0) if any(
        WSTAR[j] == 0 for j in range(t_i + L_i, N9)) else None
    if zj1 is None:
        continue
    kj = O[t_i - 1]
    gap = zj1 - ((3 ** kj).bit_length() - 1)
    dhat = ((3 ** O[t_i]).bit_length() - 1) - t_i - L_i
    if gap != -dhat or zj1 != t_i + L_i:
        badd.append((t_i, L_i, gap, -dhat, zj1))
check("NEW N1d:lacunary_gap_at_anchor_pair_equals_minus_delta_hat_exactly", not badd,
      {"anchors_tested": 8, "bad": len(badd)})

# N1.b with the pinned constant: delta <= -2 and L >= 2  =>  beta(t+L) >= -delta-3
badb = []
for w in all_words(12):
    Ow, Cw, Rw, Yw = reps(w)
    for (t, D) in maximal_one_runs(w):
        if D < 2:
            continue
        d = ((3 ** Ow[t] + Cw[t]).bit_length() - 1) - t - D
        if d <= -2 and Rw[t + D].bit_length() - 1 < -d - 3:
            badb.append((w, t, D, d, Rw[t + D].bit_length() - 1))
check("NEW N1b:pinned_constant_beta>=-delta-3_for_delta<=-2_and_L>=2", not badb,
      {"bad": len(badb), "nmax": 12})

# N1.c: delta_hat >= 1  =>  the (a) bound cannot force even one bit
badcc = []
for w in all_words(12):
    Ow, Cw, Rw, Yw = reps(w)
    for (t, D) in maximal_one_runs(w):
        dhat = ((3 ** Ow[t]).bit_length() - 1) - t - D
        lhs = 2 ** t * (2 ** D - 1) - Cw[t]
        if dhat >= 1 and lhs > 3 ** Ow[t]:
            badcc.append((w, t, D, dhat))
check("NEW N1c2:delta_hat>=1_implies_bound_below_2 (no bit forced)", not badcc,
      {"bad": len(badcc), "nmax": 12})

# ------------------------------------ the 3-adic channel: checked and empty
bad3 = [w for w in all_words(10) if w[-1] == 1 and carries(w)[1][len(w)] % 3 == 0]
check("NEW pre-kill:3-adic_channel_empty (C_n never 0 mod 3 after a one step)",
      not bad3, {"bad": len(bad3)})

print()
print("w* beta:      ", " ".join(str(b) for b in beta))
print("w* deficits:  ", " ".join(str(r["delta"]) for r in rows))
print("CHECKS=%d FAILURES=%d" % (len(CHECKS), len(FAILS)))
if FAILS:
    print("FAILED:", FAILS)
out = sys.argv[1] if len(sys.argv) > 1 else "independent_report.json"
with open(out, "w") as f:
    json.dump({"checks": CHECKS, "failures": FAILS, "wstar_beta": beta,
               "wstar_deficits": rows, "wstar_packets": packets}, f, indent=1, sort_keys=True)
print(("PASS" if not FAILS else "FAIL") + " independent_check -> " + out)
sys.exit(1 if FAILS else 0)
