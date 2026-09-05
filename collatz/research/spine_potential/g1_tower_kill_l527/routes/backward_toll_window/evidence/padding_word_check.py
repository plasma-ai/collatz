#!/usr/bin/env python3
"""Exact-integer check of the pd-saturated padding word (the clock-dilution witness).

Construction: g == 1 word  w = 1^{D_0} 0 (1 0)^{s_0} 1^{D_1} 0 (1 0)^{s_1} ...
  spikes   D_k = D0 + k
  padding  s_k = floor((3*D_{k+1} - q_k)/4),  q_k = 8 + k//6  (slow -> inf)
so the predicted clearance at spike k is Q_k = 3*D_{k+1} - 4*s_k - 2 in [q_k-2, q_k+1]
(elapsed from spike k's exit to spike k+1's anchor is 1 + 2*s_k: the spike's own
gap step plus two steps per shallow block).

Checks (exact integers throughout; survived-probe language only):
  1. truncation-stable D3/pd computation on the time level (two build lengths agree
     on the evaluated region);
  2. pd anchors = exactly the spikes (evaluated region, past the first block);
     pd times = run points with 5a >= Q_block; min pd depth per spike = ceil(Q/5);
  3. Q at spikes equals the predicted 3*D_{k+1} - 4*s_k (tends to infinity);
     Q at every shallow block > 5 in the evaluated region;
  4. padding saturation: anchors between consecutive pd anchors / d_i -> 3/4;
  5. DIV* mass: endpoint mass exponent lam = bitlen(3^O) - 1 - t rises, including
     at the pre-spike within-period minima; delta-hat = floor(O*alpha) - t - d -> inf
     at spikes (quadratic in D);
  6. THE POINT: window depth-sums at spike (pd) anchors for the anchor-count law
     m = ceil(c*d_i), c in {21/100, 1/4, 1/2, 3/4, 9/10}: D_win <= (c+3)*d_i (linear),
     and the BW' pinch margin floor(D_win*alpha) - delta_i -> -infinity (exact via
     bit_length and the cylinder carry Lambda_i = 3^{O_i} + C_{t_i});
  7. realized-prefix leg: build an integer seed realizing the first PREFIX_BLOCKS
     blocks (cylinder congruence), simulate exactly, confirm anchors/depths/gaps
     match the design and that at each tested spike the true mantissa satisfies
     m_i >= 3^{D_win} for every tested c (the pinch's big branch is live: no pinning).
Exit 0 iff all checks pass.
"""

import sys
from math import gcd

# ---------- construction ----------
D0 = 16
K_SPIKES = 64          # spikes 0..K_SPIKES built
K_EXTRA = 12           # extra spikes for the truncation-stability rebuild

def build_blocks(n_spikes):
    """Return list of block depths (g == 1 everywhere)."""
    blocks = []
    for k in range(n_spikes):
        Dk = D0 + k
        blocks.append(Dk)
        if k < n_spikes - 1:
            Dk1 = D0 + k + 1
            qk = 8 + k // 6
            sk = (3 * Dk1 - qk) // 4
            assert sk >= 1
            blocks.extend([1] * sk)
    return blocks

def word_from_blocks(blocks):
    """Parity word: 1^d 0 per block."""
    w = []
    for d in blocks:
        w.extend([1] * d)
        w.append(0)
    return w

def depths_along(word):
    """Checkpoint depth a_t at each time: for the word level, a_t = remaining run length
    at t if w_t = 1 else 0 (run law: depth decrements by one through an odd run)."""
    n = len(word)
    a = [0] * n
    run = 0
    for t in range(n - 1, -1, -1):
        if word[t] == 1:
            run += 1
        else:
            run = 0
        a[t] = run
    return a

def d3_profile(a):
    """D3_t = max(3 a_t, D3_{t+1} - 2), computed backward; truncation at the end."""
    n = len(a)
    d3 = [0] * n
    d3[n - 1] = 3 * a[n - 1]
    for t in range(n - 2, -1, -1):
        d3[t] = max(3 * a[t], d3[t + 1] - 2)
    return d3

blocks = build_blocks(K_SPIKES)
blocks_long = build_blocks(K_SPIKES + K_EXTRA)
w = word_from_blocks(blocks)
w_long = word_from_blocks(blocks_long)
a = depths_along(w)
a_long = depths_along(w_long)
d3 = d3_profile(a)
d3_long = d3_profile(a_long)

# evaluated region: all times up to the exit of spike K_EVAL
K_EVAL = 52
# anchor bookkeeping
anchor_times, anchor_depths = [], []
t = 0
for d in blocks:
    anchor_times.append(t)
    anchor_depths.append(d)
    t += d + 1
total_time = t
spike_anchor_idx = []   # index into anchor list of spike k
idx = 0
for k in range(K_SPIKES):
    spike_anchor_idx.append(idx)
    qk = 8 + k // 6
    sk = (3 * (D0 + k + 1) - qk) // 4 if k < K_SPIKES - 1 else 0
    idx += 1 + sk
eval_end_time = anchor_times[spike_anchor_idx[K_EVAL]] + blocks[spike_anchor_idx[K_EVAL]] + 1

fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (" :: " + detail if detail else ""))
    if not cond:
        fails.append(name)

# ---------- 1. truncation stability ----------
check("truncation_stability_D3",
      d3[:eval_end_time] == d3_long[:eval_end_time],
      "D3 agrees on evaluated region between builds K=%d and K=%d" % (K_SPIKES, K_SPIKES + K_EXTRA))

# ---------- 2/3. pd structure, Q values ----------
pd_time = [d3[t] == 3 * a[t] and a[t] >= 1 for t in range(len(w))]  # pd times with positive depth
# (depth-0 pd times cannot occur past the first anchor here: D3 > 0 everywhere in region -- checked below)
d3_pos = all(d3[t] > 0 for t in range(eval_end_time))
check("D3_positive_in_region", d3_pos)

# clearance per block: Q_r = D3 at block's even exit
Q = []
for j, (tau, d) in enumerate(zip(anchor_times, anchor_depths)):
    e = tau + d
    Q.append(d3[e] if e < len(d3) else None)

# pd anchors: anchor is pd iff pd_time at its start
pd_anchor = [pd_time[tau] for tau in anchor_times]
spikes_set = set(spike_anchor_idx[:K_EVAL + 1])
ok_pd = True
detail = ""
for j in range(1, spike_anchor_idx[K_EVAL] + 1):
    is_spike = j in spikes_set
    if pd_anchor[j] != is_spike:
        ok_pd = False
        detail = "anchor %d (depth %d): pd=%s expected %s" % (j, anchor_depths[j], pd_anchor[j], is_spike)
        break
check("pd_anchors_are_exactly_spikes", ok_pd, detail)

ok_q, detail = True, ""
q_vals = []
for k in range(K_EVAL):
    j = spike_anchor_idx[k]
    Dk1 = D0 + k + 1
    qk = 8 + k // 6
    sk = (3 * Dk1 - qk) // 4
    pred = 3 * Dk1 - 4 * sk - 2
    q_vals.append((k, Q[j], pred, qk))
    if Q[j] != pred or not (qk - 2 <= pred <= qk + 1):
        ok_q, detail = False, "spike %d: Q=%s pred=%s" % (k, Q[j], pred)
        break
check("Q_at_spikes_equals_prediction", ok_q, detail or "e.g. " + str(q_vals[:3]) + " ... " + str(q_vals[-3:]))
# Q_k >= q_k - 2 with q_k -> infinity: the clearance floor tends up
check("Q_floor_tends_up", all(v[1] >= v[3] - 2 for v in q_vals) and q_vals[-1][3] > q_vals[0][3])

ok_shal = True
for j in range(1, spike_anchor_idx[K_EVAL]):
    if j not in spikes_set and anchor_depths[j] == 1:
        if Q[j] <= 5:
            ok_shal = False
            break
check("Q_at_shallow_blocks_gt_5", ok_shal)

# min pd depth per spike block = ceil(Q/5)
ok_min, detail = True, ""
for k in range(1, K_EVAL):
    j = spike_anchor_idx[k]
    tau, d = anchor_times[j], anchor_depths[j]
    pdd = [a[u] for u in range(tau, tau + d) if pd_time[u]]
    want = -(-Q[j] // 5)
    if not pdd or min(pdd) != want or max(pdd) != d:
        ok_min, detail = False, "spike %d: pd depths %s..%s want min %d" % (
            k, min(pdd) if pdd else None, max(pdd) if pdd else None, want)
        break
check("min_pd_depth_is_ceil_Q_over_5", ok_min, detail)

# H1 tending on the region: min pd depth among pd times at/after spike k rises past every bound
mins = []
for k in range(1, K_EVAL):
    t0 = anchor_times[spike_anchor_idx[k]]
    m = min(a[u] for u in range(t0, eval_end_time) if pd_time[u])
    mins.append(m)
check("H1_tending_min_pd_depth_rises", all(mins[i + 1] >= mins[i] for i in range(len(mins) - 1))
      and mins[-1] > mins[0], "min pd depth from spike k: %s" % mins[::5])

# ---------- 4. padding saturation ----------
# exact identity: 4*s_k = 3*D_{k+1} - Q_k - 2 (the pd-recency cap, saturated at the
# chosen clearance floor); ratio s_k/D_{k+1} = 3/4 - (Q_k+2)/(4 D_{k+1}) -> 3/4 as
# the clearance floor is taken to infinity arbitrarily slowly.
ratios = []
sat_ok = True
for k in range(K_EVAL - 1):
    j0, j1 = spike_anchor_idx[k], spike_anchor_idx[k + 1]
    n_between = j1 - j0 - 1
    d1 = anchor_depths[j1]
    if 4 * n_between != 3 * d1 - Q[j0] - 2:
        sat_ok = False
    ratios.append((n_between, d1))
last = ratios[-5:]
check("padding_saturates_pd_recency_cap",
      sat_ok and all(nb * 100 >= 67 * d for nb, d in last),
      "exact 4s = 3d' - Q - 2 everywhere; last (n_between, d): %s" % last)

# ---------- 5. DIV* mass ----------
# cylinder carry C_N and O_N, t running over the word
def carries(word):
    C, O = 0, 0
    Cs, Os = [0], [0]
    for N, om in enumerate(word):
        C = (3 * C + 2 ** N) if om == 1 else C
        O += om
        Cs.append(C)
        Os.append(O)
    return Cs, Os
Cs, Os = carries(w)

def bl(x):  # floor(log2 x) for x >= 1
    return x.bit_length() - 1

# endpoint mass exponent lam_t = floor(log2(3^{O_t}/2^t)) at block-boundary times
lam_at = {}
for j, tau in enumerate(anchor_times):
    lam_at[j] = bl(3 ** Os[tau]) - tau
# per-period minimum = at the spike anchor time (end of padding)
period_mins = [lam_at[spike_anchor_idx[k]] for k in range(K_EVAL)]
check("DIV_star_period_min_mass_rises",
      all(period_mins[i + 1] > period_mins[i] for i in range(2, len(period_mins) - 1)),
      "period min mass: %s" % period_mins[::5])

dhat = []
for k in range(K_EVAL):
    j = spike_anchor_idx[k]
    tau, d = anchor_times[j], anchor_depths[j]
    dhat.append(bl(3 ** Os[tau]) - tau - d)
check("delta_hat_at_spikes_grows", all(dhat[i + 1] > dhat[i] for i in range(2, len(dhat) - 1)),
      "delta_hat: %s" % dhat[::5])

# ---------- 6. window sums and the pinch margin ----------
CS = [21, 25, 50, 75, 90]  # c*100
print("\nwindow law m = ceil(c*d_i) at spike (pd) anchors: D_win and pinch margin")
print("k  d_i  delta_i   " + "  ".join("c=.%02d: D_win  margin" % c for c in CS))
lin_ok, margin_ok = True, True
rows = []
for k in range(6, K_EVAL):
    j = spike_anchor_idx[k]
    tau, d = anchor_times[j], anchor_depths[j]
    Lam = 3 ** Os[tau] + Cs[tau]
    delta = bl(Lam) - tau - d
    row = [k, d, delta]
    for c in CS:
        m = -(-c * d // 100)
        m = min(m, j)
        Dwin = sum(anchor_depths[j - m:j])
        margin = bl(3 ** Dwin) - delta
        row.append((Dwin, margin))
        if Dwin > (c / 100 + 3) * d + 8:
            lin_ok = False
    rows.append(row)
for row in rows[::6] + [rows[-1]]:
    print("%2d %4d %7d   " % tuple(row[:3]) + "  ".join("%5d %7d" % dw for dw in row[3:]))
# margins must be eventually strictly decreasing and deeply negative for every c
for ci in range(len(CS)):
    seq = [r[3 + ci][1] for r in rows]
    tail = seq[10:]
    if not (seq[-1] < -80 and all(tail[i + 2] < tail[i] for i in range(len(tail) - 2))):
        margin_ok = False
check("window_sums_linear_in_d_i", lin_ok)
check("pinch_margin_to_minus_infinity_every_c", margin_ok,
      "final margins: %s" % str([rows[-1][3 + ci][1] for ci in range(len(CS))]))

# ---------- 7. realized-prefix leg ----------
PREFIX_SPIKES = 10
pblocks = []
for k in range(PREFIX_SPIKES):
    Dk = D0 + k
    pblocks.append(Dk)
    Dk1 = D0 + k + 1
    qk = 8 + k // 6
    sk = (3 * Dk1 - qk) // 4
    if k < PREFIX_SPIKES - 1:
        pblocks.extend([1] * sk)
pword = word_from_blocks(pblocks)
N = len(pword)
CsP, OsP = carries(pword)
# seed class: 3^{O_{N-1}} x + C_{N-1} == w_{N-1} 2^{N-1}  (mod 2^N)
# take the constraint at every level implicitly: last-level lift then verify by simulation
inv3 = pow(3, -OsP[N - 1], 2 ** N)
x0 = ((pword[N - 1] * 2 ** (N - 1) - CsP[N - 1]) * inv3) % (2 ** N)
if x0 == 0:
    x0 = 2 ** N
# simulate exactly and check the parity word + anchor data
x = x0
ok_sim = True
sim_anchors = []  # (time, depth, mantissa)
prev_even = True
for tt in range(N):
    odd = x & 1
    if odd != pword[tt]:
        ok_sim = False
        break
    if odd and prev_even:
        d = ((x + 1) & -(x + 1)).bit_length() - 1  # v2(x+1)
        m = (x + 1) >> d
        sim_anchors.append((tt, d, m))
    prev_even = not odd
    x = (3 * x + 1) // 2 if odd else x // 2
check("realized_prefix_parity_word_matches", ok_sim, "seed bitlength %d" % x0.bit_length())

# anchors/depths/gaps match the design
design = [(anchor_times[j], pblocks[j]) for j in range(len(pblocks))]
got = [(tt, d) for (tt, d, m) in sim_anchors]
check("realized_prefix_anchor_depths_match", got == design[:len(got)] and len(got) == len(pblocks))

# at tested spikes, true mantissa >= 3^{D_win} for every tested c (no pinning)
ok_big = True
for k in range(4, PREFIX_SPIKES - 1):
    j = spike_anchor_idx[k]
    tt, d, m = sim_anchors[j]
    for c in CS:
        mm = min(-(-c * d // 100), j)
        Dwin = sum(pblocks[j - mm:j])
        if m < 3 ** Dwin:
            ok_big = False
check("realized_prefix_mantissa_exceeds_window_modulus", ok_big)

print("\n%d checks failed" % len(fails))
sys.exit(1 if fails else 0)
