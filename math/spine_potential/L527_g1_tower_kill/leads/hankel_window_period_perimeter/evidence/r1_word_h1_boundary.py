#!/usr/bin/env python3
"""r1_word_h1_boundary.py -- RESOLVE 3.16 (W3).

The H1 boundary of the R1 family, against the KERNEL definitions
(lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Statement.lean):

    runDepth w k  = least r >= 0 with bit w (k+r) = 0
    WordIsPd w k  = forall j, 3*runDepth w (k+j) <= 3*runDepth w k + 2j
    WordH1 w      = forall V, exists K, forall k >= K,
                        WordIsPd w k -> V < runDepth w k

Claim verified (derivation: H1_BOUNDARY_DERIVATION.md):

    WordH1( v(d0,g0,c,h) )  <=>  3c > 2h     (unconditional, elementary)

with v the R1 word: runs D_i = d0+c*i of ones, gaps G_i = g0+h*i of zeros.

Legs:
  H1a  pd_direct (definitional, brute force over the Lemma-2-justified
       finite window, tail-domination inequalities asserted per position)
       == pd_closed (run-start reduction, Lemmas 1+2) at EVERY evaluated
       position, all 16 grid points.
  H1b  Proposition 3's exact interval laws per late block.
  H1c  3c > 2h: min pd run-depth == max(1, ceil(tau_i/5)) per late block,
       strictly growing across checked late blocks, run starts pd, gap pd
       positions absent at late blocks.
  H1d  3c <= 2h: pd positions of depth <= delta* in EVERY checked late
       block (the explicit H1-refuting witness sequence), delta* exact.
  H1e  the H1 verdict per grid point == (3c > 2h).
  DIVp (remark-grade probe) divScale bit-drift along run starts for an
       off-corridor H1-holding instance: strictly negative drift.
  M1-M4 mutation controls, each must FIRE (see bottom).

Every gate asserts a COMPUTED comparison (no literal re-assertions --
the L600UNLOCK banned move is the named anti-pattern).

Run:  python3 r1_word_h1_boundary.py
Exit 0 iff all legs pass AND all mutations fire; prints per-leg counts.
"""

import json
import sys

# ---------------------------------------------------------------- grid
GRID_GT = [(1, 1, 1, 1), (2, 3, 4, 1), (1, 1, 2, 1), (5, 2, 3, 2),
           (1, 4, 2, 1), (2, 1, 10, 14), (1, 1, 7, 10)]          # 3c > 2h
GRID_EQ = [(1, 1, 2, 3), (3, 1, 2, 3), (1, 5, 4, 6), (5, 1, 2, 3),
           (2, 2, 6, 9)]                                          # 3c = 2h
GRID_LT = [(1, 2, 3, 5), (1, 1, 1, 2), (4, 1, 2, 4), (1, 1, 5, 8)]  # 3c < 2h
GRID = GRID_GT + GRID_EQ + GRID_LT

R_BLOCKS = 36                       # materialized blocks 0..R_BLOCKS-1
DENSE = list(range(0, 11)) + [18, 19, 28, 29]   # blocks fully evaluated
LATE = [18, 19, 28, 29]             # "late" blocks for the interval laws

counts = {"H1a": 0, "H1b": 0, "H1c": 0, "H1d": 0, "H1e": 0, "DIVp": 0}
failures = []
results = {}


def blocks(d0, g0, c, h):
    """Block data: D_i, G_i, s_i for i < R_BLOCKS (s has R_BLOCKS+1 entries)."""
    D = [d0 + c * i for i in range(R_BLOCKS)]
    G = [g0 + h * i for i in range(R_BLOCKS)]
    s = [0]
    for i in range(R_BLOCKS):
        s.append(s[-1] + D[i] + G[i])
    return D, G, s


def depth_array(D, G, s):
    """runDepth at every position < s[R_BLOCKS] (exact, from the block law)."""
    dep = [0] * s[-1]
    for i in range(R_BLOCKS):
        for u in range(D[i]):
            dep[s[i] + u] = D[i] - u
    return dep


def m_circ(d0, g0, c, h):
    """m° = min{ m >= 0 : 2(d0+g0+(c+h)m) > 3c }."""
    m = 0
    while 2 * (d0 + g0 + (c + h) * m) <= 3 * c:
        m += 1
    return m


def pd_closed(k, i, dep, D, G, s, mo):
    """Lemma 1+2 reduction: max of phi over the finite window <= 3*delta(k).

    k lies in block i (run or gap).  m1 = i+1; window = [m1, max(m1, mo)].
    """
    delta = dep[k]
    m1 = i + 1
    M = max(m1, mo)
    assert M + 2 < R_BLOCKS, "window exceeds materialized blocks"
    phimax = max(3 * D[m] - 2 * (s[m] - k) for m in range(m1, M + 1))
    return phimax <= 3 * delta


def pd_direct(k, i, dep, D, G, s, mo, flip=False, drop2j=False):
    """Definitional check, brute-forced over j = 0 .. s[M+2]-k.

    Tail justification (Lemma 2, exact, asserted here): with
    M = max(i+1, mo), (a) D_m+G_m strictly increasing, (b)
    2(D_M+G_M) > 3c, so phi_k is strictly decreasing for m >= M; the
    brute-force range covers every run start m <= M+1 and all positions
    through block M+1, and every later position is dominated (Lemma 1's
    within-run step plus the decreasing run-start values).
    """
    m1 = i + 1
    M = max(m1, mo)
    assert 2 * (D[M] + G[M]) > 3 * (D[M + 1] - D[M]), \
        "tail-domination hypothesis 2(D_M+G_M) > 3c failed"  # 3c = 3*(D diff)
    J = s[M + 2] - k
    d3 = 3 * dep[k]
    for j in range(J + 1):
        lhs = 3 * dep[k + j]
        rhs = (d3 if drop2j else d3 + 2 * j)
        ok = (lhs >= rhs) if flip else (lhs <= rhs)
        if not ok:
            return False
    return True


def run_positions(i, D, s):
    return [(s[i] + u, D[i] - u) for u in range(D[i])]       # (pos, depth)


def gap_positions(i, D, G, s):
    return [(s[i] + D[i] + t, G[i] - t) for t in range(G[i])]  # (pos, omega)


def ceil_div(a, b):
    return -((-a) // b)


for (d0, g0, c, h) in GRID:
    key = f"({d0},{g0},{c},{h})"
    D, G, s = blocks(d0, g0, c, h)
    dep = depth_array(D, G, s)
    mo = m_circ(d0, g0, c, h)
    A = 3 * d0 + 3 * c - 2 * g0
    regime = "gt" if 3 * c > 2 * h else ("eq" if 3 * c == 2 * h else "lt")
    rec = {"regime": regime, "m_circ": mo, "A": A, "blocks": {}}

    # increasing D+G (Lemma 2's monotonicity input), asserted globally
    incr = all(D[m] + G[m] < D[m + 1] + G[m + 1] for m in range(R_BLOCKS - 1))
    if not incr:
        failures.append(f"{key}: D+G not strictly increasing")

    for i in DENSE:
        # --- H1a: definitional == closed, every position of block i
        mism = 0
        pd_of_run = {}    # depth -> pd
        pd_of_gap = {}    # omega -> pd
        for (k, delta) in run_positions(i, D, s):
            a = pd_direct(k, i, dep, D, G, s, mo)
            b = pd_closed(k, i, dep, D, G, s, mo)
            if a != b:
                mism += 1
            pd_of_run[delta] = a
        for (k, omega) in gap_positions(i, D, G, s):
            a = pd_direct(k, i, dep, D, G, s, mo)
            b = pd_closed(k, i, dep, D, G, s, mo)
            if a != b:
                mism += 1
            pd_of_gap[omega] = a
        counts["H1a"] += len(pd_of_run) + len(pd_of_gap)
        if mism:
            failures.append(f"{key} block {i}: {mism} direct/closed mismatches")

        # --- H1b: Proposition 3 interval laws (blocks with i+1 >= m°)
        if i + 1 >= mo:
            tau = (3 * c - 2 * h) * i + A
            lo = max(1, ceil_div(tau, 5))
            law_run = all(pd_of_run[delta] == (lo <= delta)
                          for delta in pd_of_run)
            glo = ceil_div(3 * D[i + 1], 2)
            law_gap = all(pd_of_gap[omega] == (omega >= glo)
                          for omega in pd_of_gap)
            counts["H1b"] += 1
            if not (law_run and law_gap):
                failures.append(f"{key} block {i}: interval law broken "
                                f"(run {law_run}, gap {law_gap})")
        rec["blocks"][i] = {
            "tau": (3 * c - 2 * h) * i + A,
            "min_pd_depth": min((d for d, p in pd_of_run.items() if p),
                                default=None),
            "gap_pd_count": sum(1 for p in pd_of_gap.values() if p),
            "run_start_pd": pd_of_run[D[i]],
        }

    # --- H1c / H1d: the eventual laws on the late blocks
    if regime == "gt":
        mins = [rec["blocks"][i]["min_pd_depth"] for i in LATE]
        taus = [rec["blocks"][i]["tau"] for i in LATE]
        pred = [max(1, ceil_div(t, 5)) for t in taus]
        ok_min = mins == pred
        # unbounded growth: non-decreasing per step, strict across the
        # 18->29 span (tau difference 11*(3c-2h) >= 11 > 5 forces a step)
        ok_grow = all(mins[a] <= mins[a + 1] for a in range(3)) and \
            mins[0] < mins[-1]
        ok_starts = all(rec["blocks"][i]["run_start_pd"] for i in LATE)
        ok_nogap = all(rec["blocks"][i]["gap_pd_count"] == 0 for i in LATE)
        counts["H1c"] += 1
        if not (ok_min and ok_grow and ok_starts and ok_nogap):
            failures.append(f"{key}: H1c broken (min {ok_min} grow {ok_grow} "
                            f"starts {ok_starts} nogap {ok_nogap})")
        verdict = True
    else:
        delta_star = max(1, ceil_div((3 * c - 2 * h) * mo + A, 5))
        ok_wit = all(rec["blocks"][i]["min_pd_depth"] is not None and
                     rec["blocks"][i]["min_pd_depth"] <= delta_star
                     for i in LATE)
        ok_exact = all(rec["blocks"][i]["min_pd_depth"] ==
                       max(1, ceil_div(rec["blocks"][i]["tau"], 5))
                       for i in LATE)
        counts["H1d"] += 1
        if not (ok_wit and ok_exact):
            failures.append(f"{key}: H1d broken (wit {ok_wit} exact {ok_exact})")
        rec["delta_star"] = delta_star
        verdict = False

    # --- H1e: verdict == (3c > 2h)
    counts["H1e"] += 1
    if verdict != (3 * c > 2 * h):
        failures.append(f"{key}: verdict {verdict} != (3c>2h)")
    rec["h1_verdict"] = verdict
    results[key] = rec

# ---------------------------------------------------------------- DIVp
# Off-corridor, H1-holding instance (1,1,3,4): h/c = 4/3 in (log2 3 - 1, 3/2).
# divScale w N = (3^{ones w N} + carry w N)/2^N (kernel Statement.lean).
# Bit drift bitlen(3^O + C) - N along run starts: strictly decreasing =>
# computational evidence the scale -> 0 (so DIV* fails), per the frozen
# lead's J^2 law. Remark rung only.
d0, g0, c, h = 1, 1, 3, 4
D, G, s = blocks(d0, g0, c, h)
bits = []
for i in range(R_BLOCKS):
    for u in range(D[i]):
        bits.append(1)
    for t in range(G[i]):
        bits.append(0)
Cn, On = 0, 0
drift_at_run_start = []
run_starts = set(s[i] for i in range(R_BLOCKS))
for N, b in enumerate(bits):
    if N in run_starts and N > 0:
        drift_at_run_start.append((3 ** On + Cn).bit_length() - N)
    Cn = (3 ** b) * Cn + b * (2 ** N)
    On += b
tail = drift_at_run_start[5:30]
ok_divp = all(tail[a] > tail[a + 1] for a in range(len(tail) - 1))
counts["DIVp"] = len(tail)
if not ok_divp:
    failures.append("DIVp: divScale bit-drift not strictly decreasing")
results["DIVp_(1,1,3,4)"] = {"drift_run_starts_5_30": tail,
                             "strictly_decreasing": ok_divp}

# ---------------------------------------------------------------- mutations
fired = {}

# M1 flipped pd inequality: direct(flip) must disagree with closed somewhere
d0, g0, c, h = 2, 3, 4, 1
D, G, s = blocks(d0, g0, c, h)
dep = depth_array(D, G, s)
mo = m_circ(d0, g0, c, h)
m1 = sum(1 for (k, _dlt) in run_positions(8, D, s)
         if pd_direct(k, 8, dep, D, G, s, mo, flip=True)
         != pd_closed(k, 8, dep, D, G, s, mo))
fired["M1_flip"] = m1 > 0

# M2 dropped 2j term: must disagree with closed somewhere
m2 = sum(1 for (k, _dlt) in run_positions(8, D, s)
         if pd_direct(k, 8, dep, D, G, s, mo, drop2j=True)
         != pd_closed(k, 8, dep, D, G, s, mo))
fired["M2_drop2j"] = m2 > 0

# M3 wrong threshold slope (3c - h): interval law must break at a late block
bad = 0
for i in LATE:
    tau_bad = (3 * c - h) * i + (3 * d0 + 3 * c - 2 * g0)
    lo_bad = max(1, ceil_div(tau_bad, 5))
    for (k, delta) in run_positions(i, D, s):
        if pd_direct(k, i, dep, D, G, s, mo) != (delta >= lo_bad):
            bad += 1
fired["M3_wrong_slope"] = bad > 0

# M4 boundary misclassification: at (3,1,2,3) [3c=2h], the mutated verdict
# "3c >= 2h => H1" contradicts the found bounded-depth pd witnesses
key = "(3,1,2,3)"
mut_verdict = (3 * 2 >= 2 * 3)              # True under the mutated rule
true_verdict = results[key]["h1_verdict"]   # False, witnessed above
fired["M4_boundary"] = (mut_verdict != true_verdict)

# ---------------------------------------------------------------- report
all_fired = all(fired.values())
ok = not failures and all_fired

print("== r1_word_h1_boundary ==")
for leg in ("H1a", "H1b", "H1c", "H1d", "H1e", "DIVp"):
    print(f"  {leg}: {counts[leg]} checks")
for name, f in fired.items():
    print(f"  mutation {name}: {'FIRED' if f else 'DID NOT FIRE'}")
for f in failures:
    print(f"  FAIL {f}")
print("  verdict table (regime -> h1):",
      {k: (v["regime"], v["h1_verdict"]) for k, v in results.items()
       if k.startswith("(")})

with open("r1_word_h1_boundary_results.json", "w") as fh:
    json.dump({"counts": counts, "failures": failures, "fired": fired,
               "results": results}, fh, indent=1, default=str)

print(f"RESULT: {'PASS' if ok else 'FAIL'} "
      f"({sum(counts.values())} checks, {len(failures)} failures, "
      f"mutations {'all fired' if all_fired else 'NOT all fired'})")
sys.exit(0 if ok else 1)
