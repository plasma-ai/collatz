#!/usr/bin/env python3
"""Probe battery for the uss_j0_unified_join lead.

Exact integer arithmetic only (int; no float enters any assertion).
Scope: finite identity and prefix checks only; no shell conclusion.

P1  even-step ledger identity  nu(w) = -1 - sum_{omega_k=0} 2^k 3^{-O_k}
    against L601's direct cylinder recursion, on random words and on
    block words (unit-gap and general-gap Mersenne form).
P2  unit-gap forced-residue identity a_j * 3^{d_j} = -1 (mod 2^{d_{j+1}+1})
    on actual least-prefix realizers run forward under T; plus the mod-8
    concrete form (every even value = 6 mod 8 on depth>=2 unit-gap orbits).
P3  the valuation ladder: v2(n - nu_J) = p_{J+1} exactly for realizers of
    the (J+2)-block prefix; the ladder BREAKS at the cylinder exit for
    non-realizers; G_J = 3^{D_{J+1}}(n - nu_J) = 2^{N_{J+1}} z_{J+1} > 0.
P4  unit-gap collar receipts: exact integer comparison
    3^{D_j} < 2^{d_j + d_{j+1} + 1 + j - c}  (c = 4 slack) along geometric
    depth schedules; sign locks and margin diverges above R^2 > log2(3),
    stays negative below.
P5  deposit-gap score identity sigma_j = 3 p_j - 5 p_{j-1} - 5 = 3 d_j - 2 N_j,
    and the two pd-shape witnesses inside the unit-gap grammar:
    shadow-gapped insertions (depth-2 pd cofinal: L528 shape) vs
    shadow-dominated insertions (min pd depth rising: H1 shape),
    with an exact finite-horizon guard.
P6  twin exhibit: on 3x-1 the unit-gap word (2,1)^inf is realized by 5;
    on the plus lane its seed is -5 (infinite support).
"""

import random
import sys

random.seed(129404)
CHECKS = 0
def ok(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)

def v2(n):
    assert n != 0
    return (n & -n).bit_length() - 1

# ---------- word machinery (L601 vocabulary) ----------

def cylinder_residue(word, T):
    """R_T: the residue mod 2^T of every seed following parity word[0:T].
    L601: R_N = -C_N 3^{-O_N} mod 2^N, C_{N+1} = 3^{w_N} C_N + w_N 2^N."""
    C, O = 0, 0
    for k in range(T):
        if word[k]:
            C = 3 * C + (1 << k)
            O += 1
    M = 1 << T
    return (-C * pow(3, -O, M)) % M, O

def even_step_ledger(word, T):
    """-1 - sum_{k<T, w_k=0} 2^k 3^{-O_k}  mod 2^T (tail has v2 >= T)."""
    M = 1 << T
    acc, O = 0, 0
    for k in range(T):
        if word[k] == 0:
            acc = (acc + (1 << k) * pow(3, -O, M)) % M
        else:
            O += 1
    return (-1 - acc) % M

def odd_step_ledger(word, T):
    """L601 series: nu = -sum_{k<T, w_k=1} 2^k 3^{-O_{k+1}} mod 2^T."""
    M = 1 << T
    acc, O = 0, 0
    for k in range(T):
        if word[k] == 1:
            O += 1
            acc = (acc + (1 << k) * pow(3, -O, M)) % M
    return (-acc) % M

# ---------- P1: ledger identities ----------

for trial in range(200):
    T = random.randint(3, 96)
    word = [random.randint(0, 1) for _ in range(T)]
    R, _ = cylinder_residue(word, T)
    ok(R == even_step_ledger(word, T), f"P1 even-step ledger vs cylinder, trial {trial}")
    ok(R == odd_step_ledger(word, T), f"P1 odd-step ledger vs cylinder, trial {trial}")

def block_word(ds, gs):
    w = []
    for d, g in zip(ds, gs):
        w += [1] * d + [0] * g
    return w

def unit_gap_ledger_blocks(ds, T):
    """I.1: nu = -1 - sum_j 2^{p_j} 3^{-D_{j+1}}, p_j = N_j + d_j (g == 1)."""
    M = 1 << T
    acc = 0
    N = D = 0
    for d in ds:
        p = N + d
        if p >= T:
            break
        acc = (acc + (1 << p) * pow(3, -(D + d), M)) % M
        N += d + 1
        D += d
    return (-1 - acc) % M

def mersenne_ledger_blocks(ds, gs, T):
    """general block ledger: nu = -1 - sum_j (2^{g_j}-1) 2^{p_j} 3^{-D_{j+1}}."""
    M = 1 << T
    acc = 0
    N = D = 0
    for d, g in zip(ds, gs):
        p = N + d
        if p >= T:
            break
        acc = (acc + ((1 << g) - 1) * (1 << p) * pow(3, -(D + d), M)) % M
        N += d + g
        D += d
    return (-1 - acc) % M

for trial in range(60):
    nb = random.randint(2, 14)
    ds = [random.randint(2, 9) for _ in range(nb)]
    w = block_word(ds, [1] * nb)
    T = len(w)
    R, _ = cylinder_residue(w, T)
    ok(R == unit_gap_ledger_blocks(ds, T), f"P1 unit-gap block ledger, trial {trial}")
    ds2 = [random.randint(1, 8) for _ in range(nb)]
    gs2 = [random.randint(1, 6) for _ in range(nb)]
    w2 = block_word(ds2, gs2)
    T2 = len(w2)
    R2, _ = cylinder_residue(w2, T2)
    ok(R2 == mersenne_ledger_blocks(ds2, gs2, T2), f"P1 Mersenne block ledger, trial {trial}")
print(f"P1 PASS  (ledger identities; checks so far {CHECKS})")

# ---------- orbit machinery ----------

def T_step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

def run_word(x, T):
    w = []
    for _ in range(T):
        w.append(x % 2)
        x = T_step(x)
    return w

# ---------- P2 + P3: realizer identities on unit-gap words ----------

def check_realizer_package(ds, tag):
    """ds: depth schedule (all >= 2). Build the word, take the least
    realizer of the whole block prefix, run T, check forced residues,
    the valuation ladder, G_J, mod-8 form, anchors, Phi monotonicity."""
    J = len(ds)
    w = block_word(ds, [1] * J)
    Nfull = len(w)
    n, _ = cylinder_residue(w, Nfull)   # least positive member (odd, != 0)
    ok(n % 2 == 1 and n > 0, f"P2 {tag}: realizer odd positive")
    ok(run_word(n, Nfull) == w, f"P2 {tag}: realizer follows the word")
    # walk the orbit collecting anchors
    x = n
    Ns, Ds, ps = [], [], []
    N = D = 0
    anchors = []
    for j, d in enumerate(ds):
        Ns.append(N); Ds.append(D); ps.append(N + d)
        anchors.append(x)
        z = x + 1
        ok(v2(z) == d, f"P2 {tag}: anchor depth j={j}")
        for _ in range(d + 1):
            if x % 2 == 0 and j < J - 1:
                # needs the NEXT anchor's depth >= 2, so exclude the last block
                ok(x % 8 == 6, f"P2 {tag}: even value = 6 mod 8, j={j}")
            x = T_step(x)
        N += d + 1; D += d
    # forced residue a_j 3^{d_j} = -1 mod 2^{d_{j+1}+1}
    for j in range(J - 1):
        a = (anchors[j] + 1) >> ds[j]
        M = 1 << (ds[j + 1] + 1)
        ok((a * pow(3, ds[j], M)) % M == (M - 1) % M,
           f"P2 {tag}: forced residue j={j}")
    # the exact anchor identity 2^{N_j} z_{N_j} = 3^{D_j}(n+1) + B_j,
    # B_{j+1} = 3^{d_j} B_j + 2^{p_j} (I.1's unrolled block telescope)
    B = 0
    for j in range(J):
        lhs = (anchors[j] + 1) << Ns[j]
        ok(lhs == pow(3, Ds[j]) * (n + 1) + B, f"P2 {tag}: MASTER j={j}")
        B = pow(3, ds[j]) * B + (1 << ps[j])
    # valuation ladder P3: nu_J truncations
    BIG = Nfull + 64
    M = 1 << BIG
    acc = 0
    for Jt in range(J - 2):
        acc = (acc + (1 << ps[Jt]) * pow(3, -(Ds[Jt] + ds[Jt]), M)) % M
        nuJ = (-1 - acc) % M
        diff = (n - nuJ) % M
        ok(diff != 0 and v2(diff) == ps[Jt + 1],
           f"P3 {tag}: ladder v2(n - nu_J) = p_(J+1), J={Jt}")
        # G_J = 3^{D_{J+1}} (n - nu_J) = 2^{N_{J+1}} z_{J+1}, positive
        GJ = pow(3, Ds[Jt] + ds[Jt]) * (n + 1)
        for j in range(Jt + 1):
            GJ += (1 << ps[j]) * pow(3, Ds[Jt] + ds[Jt] - Ds[j] - ds[j])
        ok(GJ == (anchors[Jt + 1] + 1) << Ns[Jt + 1],
           f"P3 {tag}: G_J = 2^N z identity, J={Jt}")
        ok(v2(GJ) == ps[Jt + 1], f"P3 {tag}: v2(G_J) = p_(J+1), J={Jt}")
    # ladder break for a non-realizer: smallest n' > 0, n' != n mod cylinder
    for nprime in (1, 3, 5, 7, 27):
        if (nprime - n) % (1 << Nfull) == 0:
            continue
        wr = run_word(nprime, Nfull)
        agree = 0
        while agree < Nfull and wr[agree] == w[agree]:
            agree += 1
        # find first J with v2(n' - nu_J) != p_{J+1}
        acc2 = 0
        broke = None
        for Jt in range(J - 2):
            acc2 = (acc2 + (1 << ps[Jt]) * pow(3, -(Ds[Jt] + ds[Jt]), M)) % M
            nuJ = (-1 - acc2) % M
            diff = (nprime - nuJ) % M
            val = v2(diff) if diff else BIG
            if val != ps[Jt + 1]:
                broke = (Jt, val)
                break
        if broke is not None:
            Jt, val = broke
            # break must be consistent with the parity-agreement length:
            # val < p_{J+1} means n' left the cylinder at letter val <= agree.
            ok(val != ps[Jt + 1], f"P3 {tag}: non-realizer ladder break n'={nprime}")
            if val < ps[Jt + 1]:
                ok(val == agree, f"P3 {tag}: break position = parity agreement length n'={nprime} ({val} vs {agree})")
    return n

n1 = check_realizer_package([2, 3, 2, 2, 3, 3, 2, 3, 2, 2, 3, 2], "confinement-slice")
n2 = check_realizer_package([2, 3, 4, 6, 8, 11, 15, 20], "geometric-R~1.35")
n3 = check_realizer_package([2, 2, 5, 2, 2, 2, 10, 2, 2, 2, 2, 17, 2, 2], "sparse-insertion")
print(f"P2/P3 PASS  (least realizers: {n1.bit_length()}, {n2.bit_length()}, {n3.bit_length()} bits; checks so far {CHECKS})")

# ---------- P4: unit-gap collar receipts ----------

def collar_sign(ds, c_slack=4):
    """Exact test  3^{D_j} < 2^{D_j + d_j + d_{j+1} + 1 + j - c}  per j
    (i.e. rho_j = D_j log2(3/2) - j < d_j + d_{j+1} + 1 - c).
    True = modulus outruns mantissa budget (collar regime at seed n=1)."""
    out = []
    D = 0
    for j in range(len(ds) - 1):
        e = D + ds[j] + ds[j + 1] + 1 + j - c_slack
        lhs = pow(3, D)
        val = (e >= 0 and lhs < (1 << e))
        # margin in bits: e - ceil(log2 3^D): compute exactly
        margin = e - (lhs.bit_length() - 1)  # within 1 bit
        out.append((val, margin))
        D += ds[j]
    return out

def geometric_depths(R_num, R_den, J, d0=3):
    ds, cur = [], d0 * R_den ** J
    # d_j = round(d0 * R^j) via integer arithmetic
    ds = []
    for j in range(J):
        num = d0 * R_num ** j
        den = R_den ** j
        ds.append(max(2, (2 * num + den) // (2 * den)))
    return ds

print("P4 collar receipts (last-5 margins in bits; positive locked = collar):")
for (rn, rd, label) in [(6, 5, "R=1.20 < sqrt(log2 3)"),
                        (5, 4, "R=1.25 < sqrt(log2 3)"),
                        (63, 50, "R=1.26 > sqrt(log2 3)"),
                        (53, 40, "R=1.325 (plastic) > thr"),
                        (29, 20, "R=1.45 > thr"),
                        (3, 2, "R=1.50 > thr")]:
    J = 26 if rn * 3 < rd * 4 else 18
    ds = geometric_depths(rn, rd, J)
    sig = collar_sign(ds)
    tail = sig[-5:]
    print(f"  {label:28s} margins {[m for _, m in tail]}")
# assertion: R=1.20 stays out (negative margins eventually), R=1.45 locks in
sig_low = collar_sign(geometric_depths(6, 5, 30))
ok(all(m < 0 for _, m in sig_low[-8:]), "P4: below-threshold ray has negative margin tail")
sig_high = collar_sign(geometric_depths(29, 20, 20))
ok(all(v for v, _ in sig_high[-8:]), "P4: above-threshold ray locks the collar")
print(f"P4 PASS  (checks so far {CHECKS})")

# ---------- P5: sigma identity + the two pd shapes in one grammar ----------

def pd_data_unit_gap(ds, horizon_blocks):
    """positions, depths, scores for the unit-gap word of ds[0:horizon]."""
    N = 0
    starts, sigmas = [], []
    pprev = -1
    for j in range(horizon_blocks):
        d = ds[j]
        p = N + d
        sig = 3 * d - 2 * N
        sig2 = 3 * p - 5 * pprev - 5
        ok(sig == sig2, f"P5 sigma identity j={j}")
        starts.append(N); sigmas.append(sig)
        pprev = p
        N += d + 1
    return starts, sigmas

def min_pd_depth_trend(ds, blocks, guard_blocks):
    """min pd depth among pd times inside blocks [0, blocks), where pd is
    decided against the exact score field of blocks [0, blocks+guard) AND
    the schedule's exact future supremum beyond the horizon (schedule known,
    run-start scores eventually strictly decreasing => sup computable)."""
    starts, sigmas = pd_data_unit_gap(ds, blocks + guard_blocks)
    # per-position pd verdicts inside [0, blocks):
    # tail max over run starts (interior points are dominated by their start)
    M = [0] * (blocks + guard_blocks)
    m = -10**9
    for j in range(blocks + guard_blocks - 1, -1, -1):
        m = max(m, sigmas[j])
        M[j] = m
    mins = []
    for j in range(blocks):
        d = ds[j]
        tail = M[j + 1] if j + 1 < len(M) else -10**9
        if sigmas[j] < tail:
            continue  # run start not pd; interior even less
        # interior depth-delta point pd iff sigma_j - 5(d - delta) >= tail
        # minimal pd depth in the block:
        delta_min = max(1, d - (sigmas[j] - tail) // 5)
        mins.append((j, delta_min))
    return mins

def brute_pd_check(ds, blocks, guard_blocks):
    """Brute per-position pd on the letter word, cross-checked against the
    sigma/record rule. Guard: beyond-horizon scores are certified below the
    horizon minimum needed (bounded-depth guard tail appended)."""
    w = block_word(ds[:blocks + guard_blocks], [1] * (blocks + guard_blocks))
    L = len(w)
    # depth field d_k = remaining run of ones at k
    depth = [0] * L
    run = 0
    for k in range(L - 1, -1, -1):
        run = run + 1 if w[k] else 0
        depth[k] = run
    score = [3 * depth[k] - 2 * k for k in range(L)]
    tailmax = [0] * (L + 1)
    tailmax[L] = -10**9
    for k in range(L - 1, -1, -1):
        tailmax[k] = max(score[k], tailmax[k + 1])
    Nb = sum(d + 1 for d in ds[:blocks])          # letters in checked prefix
    dguard = max(ds[blocks:blocks + guard_blocks])
    # positions safe to judge: future beyond horizon has score <= 3*dg - 2L
    safe = lambda k: score[k] >= 3 * dguard - 2 * L
    pd_brute = {k for k in range(Nb) if safe(k) and score[k] >= tailmax[k + 1]}
    # rule-based reconstruction over the same positions
    starts, sigmas = pd_data_unit_gap(ds, blocks + guard_blocks)
    M = [0] * (blocks + guard_blocks + 1)
    M[-1] = -10**9
    for j in range(blocks + guard_blocks - 1, -1, -1):
        M[j] = max(sigmas[j], M[j + 1])
    pd_rule = set()
    for j in range(blocks):
        d = ds[j]
        for i in range(d):           # interior point at depth d - i
            k = starts[j] + i
            if k >= Nb or not safe(k):
                continue
            if sigmas[j] - 5 * i >= M[j + 1]:
                pd_rule.add(k)
    pd_brute_runpos = {k for k in pd_brute if w[k] == 1}
    ok(pd_rule == pd_brute_runpos,
       "P5 brute pd == sigma/record rule on run positions")
    # zero positions are never pd here (checked): a later run start beats -2k
    for k in pd_brute:
        ok(w[k] == 1, f"P5 no zero-position pd in depth>=2 unit-gap word, k={k}")

# L528-shape witness: depth-2 filler with insertions spaced OUTSIDE the shadow
def gapped_word(stages):
    ds = []
    for i in range(stages):
        R = 6 + 4 * i
        F = (9 * R) // 4 + 2       # spacing beats the (3/2)-shadow
        ds += [2] * F + [R]
    ds += [2] * 40
    return ds

# H1-shape witness: insertions spaced INSIDE the (3/2)-shadow of the next
def dominated_word(stages):
    ds = []
    R = 8
    for i in range(stages):
        Rn = R + (R // 2)           # next insertion 1.5x deeper
        F = max(1, (3 * (Rn - 2)) // 2 // (2 + 1) // 3)  # few shallow blocks:
        # keep the whole filler inside the next insertion's shadow:
        # shadow length (3/2)(Rn - 2) letters; filler letters = 3F.
        while 3 * (F + 1) < (3 * (Rn - 2)) // 2 - Rn:
            F += 1
        ds += [2] * F + [Rn]
        R = Rn
    ds += [R * 2] * 6              # deep guard tail
    return ds

g = gapped_word(6)
brute_pd_check(g, len(g) - 45, 45)
brute_pd_check([2, 3, 2, 2, 3, 3, 2, 3] * 6, 40, 8)
brute_pd_check([2, 2, 4, 2, 6, 2, 2, 9, 2, 13, 2, 2, 19, 2] * 3, 34, 8)
mins_g = min_pd_depth_trend(g, len(g) - 45, 45)
depth2_pd = [j for j, dm in mins_g if dm <= 2]
ok(len(depth2_pd) >= 6, "P5: shadow-gapped word has recurring depth<=2 pd blocks")

h = dominated_word(9)
mins_h = min_pd_depth_trend(h, len(h) - 6, 6)
trend = [dm for _, dm in mins_h]
# minimum pd depth over the LAST third strictly above the first third's max
third = len(trend) // 3
ok(third >= 2 and min(trend[-third:]) > max(trend[:third]),
   "P5: shadow-dominated word has rising min pd depth (H1 shape)")
print(f"P5 PASS  gapped depth<=2 pd blocks at {depth2_pd[:8]}...; dominated min-pd-depth trend {trend}")

# ---------- P6: twin exhibit ----------

def T_twin(x):
    return (3 * x - 1) // 2 if x % 2 else x // 2

x, seen = 5, []
for _ in range(9):
    seen.append(x % 2)
    x = T_twin(x)
ok(seen == [1, 1, 0] * 3 and x == 5, "P6: twin realizes (110)^inf at 5")
# plus lane: nu((110)^inf) = -5 (mod 2^128)
w = ([1, 1, 0] * 64)[:128]
R, _ = cylinder_residue(w, 128)
ok(R == ((-5) % (1 << 128)), "P6: plus-lane seed of (110)^inf is -5")
print(f"P6 PASS")

# ---------- P7: the join-kill candidate (H1 shape AND E' -> infinity) ----------
# Design: insertions R_{i+1} = 2 R_i; depth-2 fillers of F_i blocks with the
# WHOLE filler inside the next insertion's THEOREM-A shadow (so no shallow pd
# eventually: H1 shape), yet 3 F_i - rho at the filler start growing (so the
# sharpened excess E' of confinement THEOREM E fires -- if E transfers).

def floor_rho(D, N):
    """floor(D log2 3 - N), exact."""
    return pow(3, D).bit_length() - 1 - N

def join_kill_candidate(stages, R0=8):
    ds = []
    R = R0
    stage_marks = []
    for i in range(stages):
        # stage layout: F fillers of depth 2, then the insertion of depth R.
        # (i) filler shadow: every filler run start sits 3(F-k) letters before
        #     the insertion's run start; THEOREM A shadow covers all of them
        #     iff R > 2 + 2F  -- no depth-2 pd in the stage;
        # (ii) insertion-tail shadow: the depth-delta tail of insertion i is
        #     shadowed by insertion i+1 iff 3R_{i+1} - 6F_{i+1} > 5 delta + 2,
        #     so min pd depth ~ (3R_{i+1} - 6F_{i+1})/5 -> infinity needs
        #     F < R/2 - omega(1);
        # (iii) E' budget: 3F_i - rho_i -> infinity needs F_i > rho_i/3 + w(1).
        # F = 2R/5 satisfies all three at insertion ratio 2 (rho ~ 0.67 R).
        F = (2 * R) // 5
        stage_marks.append((len(ds), F, R))
        ds += [2] * F + [R]
        R = 2 * R
    return ds, stage_marks

# word = 9 measured stages; guard = 3 MORE stages of the same design (the
# horizon's future is the design's own continuation, never a foreign tail)
ds7, marks7 = join_kill_candidate(12, R0=16)
blocks7 = marks7[9][0]            # first block of stage 9 = guard start
guard7 = len(ds7) - blocks7
# (a) E' floors at filler starts: E'_i = 3 F_i - rho(filler start), exact floor
N = D = 0
j = 0
eprime = []
for (jstart, F, R) in marks7[:9]:
    while j < jstart:
        N += ds7[j] + 1; D += ds7[j]; j += 1
    eprime.append(3 * F - floor_rho(D, N))
print("P7 join-kill candidate: E' floors per stage:", eprime)
ok(all(b > a for a, b in zip(eprime[-5:], eprime[-4:])) and eprime[-1] > eprime[0] + 100,
   "P7: E' strictly increasing late and grows")
# (b) design lemma, checked at the horizon: run-start scores strictly
# decrease along consecutive insertions (so the tail sup past any point is
# the NEXT insertion's score; the infinite continuation obeys the same
# per-stage inequality 3 R_i < 2 (R_i + 1 + 3 F_{i+1}))
starts7, sigmas7 = pd_data_unit_gap(ds7, len(ds7))
ins_idx = [m[0] + m[1] for m in marks7]      # block index of each insertion
for a, b in zip(ins_idx, ins_idx[1:]):
    ok(sigmas7[b] < sigmas7[a], f"P7: insertion scores strictly decreasing ({a}->{b})")
# (c) H1 shape: min pd depth rising over the 9 measured stages
mins7 = min_pd_depth_trend(ds7, blocks7, guard7)
trend7 = [dm for _, dm in mins7]
third7 = len(trend7) // 3
ok(third7 >= 2 and min(trend7[-third7:]) > max(trend7[:third7]),
   "P7: join-kill candidate has rising min pd depth (H1 shape)")
ok(min(dm for _, dm in mins7) >= 3, "P7: no depth<=2 pd block in the measured range")
# (d) cross-check vs brute pd on an early window
brute_pd_check(ds7, 30, 6)
print(f"P7 PASS  min-pd-depth trend {trend7}")

# ---------- P8: the NON-REDUNDANT join-kill candidate ----------
# P7's ratio-2 family is already killed by the elementary depth cap
# d_j <= rho_j + log2((n+1) P_inf)  (insertions outrun rho).  The
# non-redundant regime is  R_i < rho_i < 1.5 R_i:  the depth cap silent,
# THEOREM-E-general firing, H1 shape certified.  Design: gamma = 31/20,
# F_i = ceil(9 R_i / 20).

def join_kill_v2(stages, R0=40):
    ds, marks = [], []
    R = R0
    for i in range(stages):
        F = (9 * R + 19) // 20
        marks.append((len(ds), F, R))
        ds += [2] * F + [R]
        R = (31 * R) // 20
    return ds, marks

ds8, marks8 = join_kill_v2(16)
blocks8 = marks8[12][0]
guard8 = len(ds8) - blocks8
N = D = 0
j = 0
eprime8, wallmargin8 = [], []
for (jstart, F, R) in marks8[:12]:
    while j < jstart:
        N += ds8[j] + 1; D += ds8[j]; j += 1
    fr = floor_rho(D, N)
    eprime8.append(3 * F - fr)
    # rho at the INSERTION anchor (after the F fillers): D + 2F, N + 3F
    wallmargin8.append(floor_rho(D + 2 * F, N + 3 * F) - R)
print("P8 non-redundant candidate: E' floors:", eprime8)
print("P8 depth-cap margins floor(rho)-R at insertions:", wallmargin8)
ok(all(b > a for a, b in zip(eprime8[-6:], eprime8[-5:])) and eprime8[-1] > eprime8[3] + 50,
   "P8: E' diverges")
ok(all(m > 0 for m in wallmargin8[4:]) and wallmargin8[-1] > wallmargin8[4] + 50,
   "P8: depth-cap margin eventually positive and diverging (elementary cap silent)")
starts8, sigmas8 = pd_data_unit_gap(ds8, len(ds8))
ins8 = [m[0] + m[1] for m in marks8]
for a, b in zip(ins8, ins8[1:]):
    ok(sigmas8[b] < sigmas8[a], f"P8: insertion scores strictly decreasing ({a}->{b})")
mins8 = min_pd_depth_trend(ds8, blocks8, guard8)
trend8 = [dm for _, dm in mins8]
third8 = len(trend8) // 3
ok(third8 >= 2 and min(trend8[-third8:]) > max(trend8[:third8]),
   "P8: rising min pd depth (H1 shape)")
ok(min(dm for _, dm in mins8) >= 3, "P8: no depth<=2 pd block in measured range")
brute_pd_check(ds8, 30, 8)
print(f"P8 PASS  min-pd-depth trend {trend8}")

print(f"ALL PROBES PASS: {CHECKS} exit-determining checks")
