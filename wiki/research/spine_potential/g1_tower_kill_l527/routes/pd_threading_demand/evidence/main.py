#!/usr/bin/env python3
"""Exact screens for the pd-threading demand route, not a divergence verdict.

From the repository root, run:
  uv run --no-sync python \
    wiki/research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/evidence/main.py

Legs, all in exact integer arithmetic:
  1. the persistent-clock witnesses: seed 3831 refutes the trial range
     C < 6 of the coefficient-5 clock law at threshold V0 = 10, and a
     464-bit seed refutes C < 319, including the trial C = 32, at
     threshold V0 = 60, with pd anchors and
     clearances computed twice (suffix maxima, and L577's positional and
     closed anchor forms);
  2. the scaled clock scan over seeds below 20000 (below 4000 with
     --quick), reporting the largest excess at each threshold;
  3. the block-grammar word count behind the 3/5 entropy lemma, with
     the grammar's pd structure replayed on explicit words;
  4. the uniform-model calculation locating where the threshold-60
     clock law is predicted to fail (a model computation only);
  5. the two-place pin and canonical-passage identities on every
     consecutive anchor and consecutive pd-anchor pair, with mutations;
  6. the exact pd-window threading series;
  7. canonical-return tuples in the stated bounded depth-ratio domain;
  8. Lemma R's carry bound and Proposition H's floor on every pair of
     anchors in a gap-one run on the orbits of seeds below 5000 (below
     1000 with --quick), with the margin condition (M) at eta = 1/3, and
     the decimal bracket of sqrt(log2 3) - 1.
  9. integer quotient transport and the general long-window margin on
     every passage from the first anchor to a later anchor, through the
     first 1, for the named seeds 5, 7, 13, 17, 25, 27, 3831 and the
     retained threshold-60 witness. No infinite-tail claim is tested.
  10. growing shift annihilators on two formal depth lists, at orders
      8 and 12: exact coefficient valuations, uniform collapse, common
      content and exhaustive adaptive truncation choices in the stated box.
  11. the reach of term-count statements: greedy double-base sums of
      2^P - 3^R as primitive nondegenerate unit equations with pinned
      term counts at P = 16, ..., 2048 and a term-splitting step; the
      eps = 1/16 instance of the smooth-density lemma (q = 12, at most
      52 steps) on 400 integers above 2^990, with a too-few-steps
      mutation; and the orbit-segment lemma on every word of length at
      most 9 (at most 7 with --quick) that begins and ends with an even
      step, every d <= 5 and every odd m < 256 (< 64 with --quick), with
      a mutation counting earlier odd steps instead of later ones.
  12. literal positive-entropy TENDING block prefixes, and lacunary
      carry absorption at every cut of four finite positive gap-one
      realizers. These verify formulas, not infinite realizability.
  13. bank-moment summation by parts and seed-affine determinants at
      h = 2, 3, 4, 6, 8, 10 on linear, fluctuating and quadratic formal
      depth lists: exact tail valuations, primitive coefficient heights,
      and the effect of omitting common-content normalization.
  14. Siegel kernel lattices of the gap-one seed series in q = 2/3 on
      the linear and fluctuating lists at levels L = 40, 80, 160 (40 and
      80 with --quick), M = 2L - floor(L/10): kernel identity, the
      2^(M+1) divisibility of the certificate at the seed residue with
      a seed mutation, rank-two nondegeneracy, the real witness bound,
      certified floors, and two degenerate rational periodic controls.
  15. the sparse non-word control through degree 768: exact integral
      recursion, triangular support, positive coefficients, the fixed seed
      N = 2, failure of the dyadic prefix-sum rule, and kernel certificate
      checks at L = 20, 40. These are finite checks of a proved control,
      not a search for a Collatz counterexample.
  16. 34 literal gap-one blocks with H1 at the formal-word level and
      positive even density: counts, scores, clearances and interior pd
      depths through block 32; unique marked-run factors at K = 128, 192,
      256; and the exact factor-three transport of a certificate under
      the summation transform to power-of-two coefficients at L = 20.
  17. orbit-value certificates on seven actual orbits at L = 12, 20, 40
      (12 and 20 with --quick): the series W_n = 2^E_n Y_n/2 and its
      product formula, the identity Lambda_A(N) = 2^(L+1) X_L, the
      divisibility of X_L by 2^(L - s + E_(L-s)), the size bound and the
      floor (1), with a neighbouring-seed mutation; the full-rank
      congruence lattices Gamma_T at (L, T) = (20, 24), (40, 50), (60, 80)
      (the last omitted with --quick): rank, index bound, divisibility by
      2^T, floor, containment of the exact kernel and the same mutation;
      and the slack-one kernel on the formal depth lists at L = 40, 80, 120
      (40 and 80 with --quick), whose floor (1) is below one at L = 120.
  18. endpoint-preserving rearrangements: all gap-one words of lengths
      through 16 (12 with --quick), their exact binomial counts and
      distinct carries modulo 3^O at each odd count; all disjoint
      adjacent swaps on words through length 9 (7 with --quick), with
      their exact nonintegral source displacement; a mixed-gap positive
      collision; and the finite larger-carry screen through that same
      length 16 (12). No maximality theorem is inferred from the screen.
  19. the minimal Pade pair of the word series on the linear, fluctuating
      and periodic depth-3 lists at L = 40, 80: the pair recursion at every
      order (approximation, monomial determinant, degree sum), admission,
      the raw pair's heights against 3^L H <= 2^(37L/20), the every-order
      witness and Cramer identity at four rational seeds, and at L = 40 the
      shift span, the saturation kappa Lambda_L in P_L with its index, the
      rank-two evaluation and Z_L = (3q-2) Lambda(L-1, M); and at L = 40, 80
      the collinearity of the pair modulo every odd prime of kappa; and at
      L = 30, 40, 50, 60, 80, 100 the largest saturated height against
      v2(kappa) and E_M. The domain is unchanged under --quick.
  20. exact unimodular Hermite forms distinguish the Toeplitz and shift
      determinantal contents on the existing L = 40 controls; their Gram
      determinants check the covolume identities. Integer row reduction
      of the linear word's unsaturated shift lattice already meets the
      height budget. The second evaluation at one is checked on both
      word kernels. Two retained coprime recurrence polynomials on the
      orbit of 27 check the exact overlap deficit and a false boundary
      extension. The domain is unchanged under --quick.
  21. the quadratic certificate in f and f^2 with L+1 constraints, on the
      dense H1 control and a deterministic formal block word with
      3d' - 2tau >= V_j, at L = 20, 30, 40, 60 (20 and 30 with --quick):
      exact integral kernels, the row-content bound of Theorem Q2 on the
      covolume, the intermediate inequalities of Corollary Q3, every LLL
      row below the seed-free budget, rank-three evaluation and a sign-cone
      row; the planning parameter K = 2L - floor(L/10) and the linear
      kernel at L = 20, both above their budgets per unit rank; on the
      actual orbits of 27 and 31, the certificate congruence on every
      basis row, the realizer relation and evaluation rank at most two on
      every affordable row, and a seed mutation; the evaluation kernel
      (3q-2) Lambda(L-1, K+1); and the suffix transport of the word
      series. Finite checks only; no balance theorem is tested.
  22. retained sign-cone witnesses on the four mandatory finite schedule
      types, with exact positive prefix realizers, seed floors and height
      arrival; six integer separation witnesses excluding a coefficientwise
      positive linear specialization; its exact orbit-value identity; and
      residue lower bounds for the normalized evaluation at L=20, K=38.
      The domain is unchanged under --quick. These finite checks provide
      neither an asymptotic selection law nor a divergent-orbit conclusion.
  23. two-window progress orders on seeds below 2000 (500 with --quick):
      the recursion with the cap 2^q <= y_e^3, propagated from a far
      anchor, returns every true clearance beyond the clock horizon, with
      an uncapped mutation; the D3 maximum before 15 bitlength(y_0); the
      bound D3 >= 3Q/5 between consecutive pd anchors; the binary-weight
      ledger and its mutation; and the zero-tail control with four pd
      anchors at d = 4..200 (4..60 with --quick), on which depth, bank,
      clearance and record margin all rise, and the anchor binary weight
      rises at the two ends. Finite controls only; no count law is tested.
  24. binary subsequence simulation: symbolic carry and exponent-lifting
      certificates at d=4,8,16,32,64,128 for the every-threshold family;
      four direct pairs of positive zero-tail realizers with ordered source
      tapes and unordered two-window targets; and exact-prefix antichains
      at d=4,16, marker positions j=2..9. All pd flags have the zero-tail
      whole-future certificate. Huge symbolic seeds are not materialized.
      The domain is unchanged under --quick; no finite-return law follows.
No output file is written and no cached result is read.
"""

from __future__ import annotations

import json
import math
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

from tools.core.harness import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def depth(x):
    y = x + 1
    return (y & -y).bit_length() - 1


def orbit(seed):
    """Orbit through its first 1, then six steps of the 1,2 cycle."""
    values = [seed]
    while values[-1] != 1:
        if len(values) >= 100000:
            raise RuntimeError(f"orbit of {seed} did not reach 1 within the evidence cap")
        values.append(step(values[-1]))
    values += [2, 1, 2, 1, 2, 1]
    return values


def anchors_of(values):
    """Canonical anchors (maximal odd-run starts) of the finite list."""
    return [t for t, x in enumerate(values)
            if x & 1 and (t == 0 or not values[t - 1] & 1)]


def pd_by_suffix(values, last):
    """Pd anchors with clearance, from suffix maxima of B_t = 3a_t - 2t.

    Only anchors t <= last are reported; the appended cycle makes every
    reported exit and suffix maximum exact for the infinite orbit.
    """
    score = [3 * depth(x) - 2 * t for t, x in enumerate(values)]
    suffix = score[:]
    for t in range(len(values) - 2, -1, -1):
        suffix[t] = max(score[t], suffix[t + 1])
    out = []
    for t in anchors_of(values):
        if t <= last and score[t] == suffix[t]:
            e = t + depth(values[t])
            out.append((t, depth(values[t]), suffix[e] + 2 * e))
    return out


def pd_by_closed_form(values, last):
    """Pd anchors with clearance from L577(B): positional pd, anchor Q."""
    anchor_list = anchors_of(values)
    a = {t: depth(values[t]) for t in anchor_list}
    out = []
    for i, r in enumerate(anchor_list):
        if r > last:
            break
        later = anchor_list[i + 1:]
        if all(3 * a[rho] - 3 * a[r] <= 2 * (rho - r) for rho in later):
            e = r + a[r]
            q = max([0] + [3 * a[rho] - 2 * (rho - e) for rho in later if rho > e])
            out.append((r, a[r], q))
    return out


def first_one(values):
    return values.index(1)


# Leg 1 -------------------------------------------------------------------

WITNESS = {"seed": 3831, "bits": 12, "anchors": [(0, 3, 15), (12, 11, 10), (27, 6, 7)],
           "values": [3831, 2047, 33215]}


def leg_witness(checker):
    values = orbit(WITNESS["seed"])
    last = first_one(values)
    by_suffix = pd_by_suffix(values, last)
    by_closed = pd_by_closed_form(values, last)
    checker.check("witness: suffix and closed-form pd anchors agree", by_suffix == by_closed,
                  f"{by_suffix[:5]} vs {by_closed[:5]}")
    head = by_suffix[:3]
    checker.check("witness: first three pd anchors pinned", head == WITNESS["anchors"], str(head))
    checker.check("witness: pd anchor values pinned",
                  [values[t] for t, _, _ in head] == WITNESS["values"],
                  str([values[t] for t, _, _ in head]))
    b = values[0].bit_length()
    checker.check("witness: start bit length is 12", b == WITNESS["bits"], str(b))
    v0, n_hops, clock = 10, 2, head[2][0] - head[0][0]
    antecedent = all(q >= v0 for _, _, q in head[:n_hops])
    checker.check("witness: both pd intervals have clearance >= 10", antecedent, str(head))
    # The original trial range is C < 3*V0/5 = 6. TENDING composition
    # itself permits any fixed finite C by using a larger eventual floor.
    c_valid = [c for c in range(0, 6) if 5 * c < 3 * v0]
    refuted = all(3 * clock > 5 * b + c * n_hops for c in c_valid)
    checker.check("witness: 3L > 5b + C*N throughout the integer trial range C < 6",
                  refuted and c_valid == [0, 1, 2, 3, 4, 5], f"L={clock} b={b}")
    # The ratio (3L - 5b)/N = 21/2 exceeds the trial ceiling 3*V0/5 = 6.
    checker.check("witness: (3L - 5b)/N = 21/2 > 6",
                  2 * (3 * clock - 5 * b) == 21 * n_hops and 21 * 5 > 6 * 2 * 5, str(clock))
    # Mutation: the antecedent at V0 = 11 fails, so the witness is threshold-exact.
    checker.check("witness mutation: antecedent fails at V0 = 11",
                  not all(q >= 11 for _, _, q in head[:n_hops]), str(head))


# The threshold-60 witness was found by an inverse search from a prescribed
# depth-400 tower; only the seed is retained, and every property is recomputed.
WITNESS_60 = {
    "seed": int("239313515063445638653237078553303864073191014118641756191484282844451677"
                "41283159291280217477770790810285274045612044473871335720651551252479"),
    "bits": 464, "anchors": [(0, 13, 60), (583, 400, 60), (986, 22, 4)],
    "tower_bank": 355169465}


def leg_witness_60(checker):
    values = orbit(WITNESS_60["seed"])
    last = first_one(values)
    by_suffix = pd_by_suffix(values, last)
    by_closed = pd_by_closed_form(values, last)
    checker.check("witness 60: suffix and closed-form pd anchors agree", by_suffix == by_closed,
                  f"{by_suffix[:5]} vs {by_closed[:5]}")
    head = by_suffix[:3]
    checker.check("witness 60: first three pd anchors pinned", head == WITNESS_60["anchors"],
                  str(head))
    b = values[0].bit_length()
    checker.check("witness 60: start bit length is 464 and the orbit first reaches 1 at 4375",
                  b == WITNESS_60["bits"] and last == 4375, f"{b} {last}")
    checker.check("witness 60: the prescribed tower 2^400 * 355169465 - 1 is reached at 583",
                  values[583] == (WITNESS_60["tower_bank"] << 400) - 1)
    v0, n_hops, clock = 60, 2, head[2][0] - head[0][0]
    checker.check("witness 60: both pd intervals have clearance >= 60",
                  all(q >= v0 for _, _, q in head[:n_hops]), str(head))
    # 3L - 5b = 638 = 319 N: every constant C < 319 fails, in particular every
    # original trial constant C < 3*V0/5 = 36 and C = 32.
    excess = 3 * clock - 5 * b
    checker.check("witness 60: 3L - 5b = 638 = 319 N", excess == 638 and excess == 319 * n_hops,
                  f"L={clock} b={b}")
    c_valid = [c for c in range(0, 36) if 5 * c < 3 * v0]
    checker.check("witness 60: 3L > 5b + C*N throughout the integer trial range C < 36",
                  all(3 * clock > 5 * b + c * n_hops for c in c_valid) and len(c_valid) == 36
                  and 3 * clock - 5 * b - 32 * n_hops == 574, str(excess))
    checker.check("witness 60 mutation: antecedent fails at V0 = 61",
                  not all(q >= 61 for _, _, q in head[:n_hops]), str(head))
    # The multiplier 3^O_t / 2^t stays below 2^200 through time 986 (its maximum
    # is at t = 983), while C = 32 demands b >= (3L - 32N)/5 > 578 seed bits.
    odd, peak, peak_t = 0, (1, 1), 0
    for t in range(clock + 1):
        if 3 ** odd * peak[1] > peak[0] * 2 ** t:
            peak, peak_t = (3 ** odd, 2 ** t), t
        odd += values[t] & 1
    checker.check("witness 60: multiplier peak below 2^200 at t = 983; C = 32 demands > 578 bits",
                  peak[0] < peak[1] << 200 and peak[0] >= peak[1] << 199 and peak_t == 983
                  and 3 * clock - 32 * n_hops > 5 * 578, str(peak_t))


# Leg 2 -------------------------------------------------------------------

THRESHOLDS = (10, 15, 20, 25, 30, 40, 60)


def leg_scan(checker, seed_max):
    best = {v: None for v in THRESHOLDS}
    for seed in range(1, seed_max):
        values = orbit(seed)
        history = pd_by_suffix(values, first_one(values))
        for i, (p0, _, _) in enumerate(history):
            b = values[p0].bit_length()
            min_q = None
            for j in range(i + 1, len(history)):
                q = history[j - 1][2]
                min_q = q if min_q is None else min(min_q, q)
                if min_q < THRESHOLDS[0]:
                    break
                n_hops, clock = j - i, history[j][0] - p0
                for v in THRESHOLDS:
                    if min_q < v:
                        break
                    c_max = math.ceil(3 * v / 5) - 1
                    excess = 3 * clock - 5 * b - c_max * n_hops
                    if best[v] is None or excess > best[v][0]:
                        best[v] = (excess, seed, p0, b, n_hops, clock, min_q)
    for v in THRESHOLDS:
        print(f"  scan V0={v}: best (excess, seed, start, bits, N, L, minQ) = {best[v]}")
    top = best[10]
    checker.check("scan: threshold 10 has a positive excess at seed 3831",
                  top is not None and top[0] == 11 and top[1] == 3831, str(top))
    # The scan's role is falsification only; larger thresholds are reported, not asserted.
    checker.check("scan: every reported excess has a pd interval count >= 1",
                  all(r is None or r[4] >= 1 for r in best.values()), str(best))


# Leg 3 -------------------------------------------------------------------

def words_without_run(length, run):
    """Number of binary words of the given length with no run of `run` ones."""
    counts = [0] * run          # counts[k]: words ending in exactly k ones
    counts[0] = 1
    for _ in range(length):
        total = sum(counts)
        counts = [total] + counts[:-1]
    return sum(counts)


def grammar_parameters(v, k):
    d = -(-(v + 2 * k) // 3)
    r = v // 3
    return d, r


def grammar_word(v, k, windows):
    d, _ = grammar_parameters(v, k)
    word = []
    for u in windows:
        word += [1] * d + [0] + u + [0]
    return word + [1] * d + [0] * (4 * (d + k))


def word_pd_history(word):
    """Pd anchors and clearances of a finite word followed by zeros."""
    n = len(word)
    run = [0] * (n + 1)
    for t in range(n - 1, -1, -1):
        run[t] = run[t + 1] + 1 if word[t] else 0
    score = [3 * run[t] - 2 * t for t in range(n)]
    suffix = score[:]
    for t in range(n - 2, -1, -1):
        suffix[t] = max(score[t], suffix[t + 1])
    out = []
    for t in range(n):
        if word[t] and (t == 0 or not word[t - 1]) and score[t] == suffix[t]:
            e = t + run[t]
            out.append((t, run[t], suffix[e] + 2 * e if e < n else 0))
    return out


def leg_grammar(checker):
    # Explicit words: every block anchor is pd with clearance in [V, V+2];
    # window anchors are not pd.  Windows include worst cases.
    import random
    rng = random.Random(20261020)
    replayed = 0
    for v, k in ((15, 20), (30, 40), (60, 90)):
        d, r = grammar_parameters(v, k)
        cases = [[[0] * (k - 2)] * 3,
                 [([1] * (r - 1) + [0]) * ((k - 2) // r) + [0] * ((k - 2) % r)] * 3,
                 [[0] * (k - 2 - (r - 1)) + [1] * (r - 1)] * 3]
        for _ in range(20):
            windows = []
            for _ in range(3):
                while True:
                    u = [rng.randint(0, 1) for _ in range(k - 2)]
                    if "1" * r not in "".join(map(str, u)):
                        break
                windows.append(u)
            cases.append(windows)
        for windows in cases:
            history = word_pd_history(grammar_word(v, k, windows))
            starts = [j * (d + k) for j in range(len(windows) + 1)]
            ok = [t for t, _, _ in history][:len(starts)] == starts
            ok = ok and all(v <= q <= v + 2 for _, _, q in history[:len(windows)])
            checker.check(f"grammar V={v} K={k}: pd anchors are exactly the block starts", ok,
                          str(history[:5]))
            replayed += 1
    print(f"  grammar: {replayed} explicit words replayed")
    # Exact lower bounds W(K-2, r)^20 > 2^(20*(K+d)*rho) for rational rho.
    table = []
    for v, k, num, den in ((60, 300, 1, 2), (120, 600, 11, 20), (240, 2400, 23, 40)):
        d, r = grammar_parameters(v, k)
        w = words_without_run(k - 2, r)
        holds = w ** den > 2 ** ((k + d) * num)
        table.append((v, k, d, r, f"{num}/{den}", holds))
        checker.check(f"grammar V={v}: entropy lower bound exceeds {num}/{den}", holds, str(table[-1]))
    print(f"  grammar bounds (V, K, d, r, rho, holds): {table}")
    # The forced fraction ceiling: tau <= (3/5)(tau + delta') - V/5 when 3 delta' >= V + 2 tau.
    ceiling_ok = all(5 * tau <= 3 * (tau + -(-(v + 2 * tau) // 3)) - v
                     for v in range(1, 200) for tau in range(1, 400))
    checker.check("grammar: free window bits <= (3/5)(window + next run) - V/5", ceiling_ok)


# Leg 4 -------------------------------------------------------------------

def leg_model(checker):
    """Uniform model: least b with predicted N = 2 violations at V0 = 60, C = 32.

    A pattern with forced bits F is predicted at 2^(b - 1 - F) starting
    values of bit length b.  Forced bits: the three runs, the exit zero of
    the last run, and the two zeros framing each window.
    """
    v0, c = 60, 32

    def best_slack(b):
        # The clock grows with tau0 while the forced count grows by about
        # (2/3)tau0, so for each (delta0, tau1) the least violating tau0 is best.
        best = None
        for delta0 in range(12, 40):
            for tau1 in (2, 3, 4):
                delta2 = -(-(v0 + 2 * tau1) // 3)
                tau0 = max(2, (5 * b + 2 * c - 3 * (delta0 + tau1 + v0 // 3)) // 5 - 3)
                while True:
                    delta1 = -(-(v0 + 2 * tau0) // 3)
                    if 3 * (delta0 + tau0 + delta1 + tau1) > 5 * b + 2 * c:
                        break
                    tau0 += 1
                if 3 * delta1 - 2 * tau0 > 5 * delta0 or 3 * delta2 - 2 * tau1 > 5 * delta1:
                    continue
                clock = delta0 + tau0 + delta1 + tau1
                slack = b - 1 - (delta0 + delta1 + delta2 + 5)
                if best is None or slack > best[0]:
                    best = (slack, delta0, tau0, delta1, tau1, delta2, clock)
        return best

    least = None
    for b in range(100, 400):
        slack = best_slack(b)
        if slack is not None and slack[0] >= 0:
            least = (b, slack)
            break
    print(f"  model: least b with predicted violation, (b, (slack, d0, t0, d1, t1, d2, L))"
          f" = {least}")
    checker.check("model: a predicted threshold-60 violation appears below 400 bits",
                  least is not None, str(least))
    if least is not None:
        b, (slack, *_rest) = least
        checker.check("model: slack grows like b/3 beyond the onset",
                      best_slack(b + 90)[0] >= slack + 29, str(best_slack(b + 90)))


# Leg 5 -------------------------------------------------------------------

def window_carry(bits):
    """Carry c of a window word: x_end * 2^tau = 3^O * x_start + c."""
    c, o_after = 0, 0
    for i in range(len(bits) - 1, -1, -1):
        if bits[i]:
            c += 3 ** o_after * 2 ** i
            o_after += 1
    return c, o_after


def crt_least(r2, mod2, r3, mod3):
    return (r2 + mod2 * ((r3 - r2) * pow(mod2, -1, mod3) % mod3)) % (mod2 * mod3)


def leg_pin(checker, seed_max):
    # Two pair families: consecutive anchors (all-even windows, THEOREM U)
    # and consecutive pd anchors (windows that carry intermediate odd runs).
    stats = {"anchor": [0, 0, 0], "pd": [0, 0, 0]}    # pairs, canonical, odd windows
    pin_ok = identity_ok = least_ok = equiv_ok = kappa_ok = True
    mutation_fired = False
    first_bad = None
    for seed in range(1, seed_max):
        values = orbit(seed)
        last = first_one(values)
        anchor_list = [t for t in anchors_of(values) if t <= last]
        pd_list = [t for t, _, _ in pd_by_suffix(values, last)]
        for family, chain in (("anchor", anchor_list), ("pd", pd_list)):
            for r, r2 in zip(chain, chain[1:]):
                d, d2 = depth(values[r]), depth(values[r2])
                e = r + d
                bits = [values[t] & 1 for t in range(e, r2)]
                tau = r2 - e
                c, o = window_carry(bits)
                m, m2 = (values[r] + 1) >> d, (values[r2] + 1) >> d2
                big_r, big_p = d + o, tau + d2
                kappa = c - 3 ** o + 2 ** tau
                stats[family][0] += 1
                stats[family][2] += o > 0
                # The y = x + 1 window carry: 0 < kappa < 2^tau 3^O.
                if not 0 < kappa < 2 ** tau * 3 ** o:
                    kappa_ok = False
                    first_bad = first_bad or ("kappa", seed, r, family)
                # Window identity from the word alone: 2^P m' = 3^R m + kappa.
                if 2 ** big_p * m2 != 3 ** big_r * m + kappa:
                    identity_ok = False
                    first_bad = first_bad or ("identity", seed, r, family)
                # Two-place pin: x' = -1 mod 2^d', and 2^tau x' = c - 3^O mod 3^R.
                x2 = values[r2]
                if (x2 + 1) % 2 ** d2 or (2 ** tau * x2 - (c - 3 ** o)) % 3 ** big_r:
                    pin_ok = False
                    first_bad = first_bad or ("pin", seed, r, family)
                if (2 ** tau * x2 - (c - 3 ** o)) % 3 ** (big_r + 1):
                    mutation_fired = True
                # Canonical passage: x' < 2^d' 3^R iff x' is the CRT least residue.
                psi = (c - 3 ** o) * pow(2 ** tau, -1, 3 ** big_r) % 3 ** big_r
                least = crt_least(2 ** d2 - 1, 2 ** d2, psi, 3 ** big_r)
                is_canonical = x2 < 2 ** d2 * 3 ** big_r
                if is_canonical != (x2 == least):
                    least_ok = False
                    first_bad = first_bad or ("least", seed, r, family)
                # Equivalent bank form: canonical iff 3^R m + kappa <= 2^P 3^R.
                if is_canonical != (3 ** big_r * m + kappa <= 2 ** big_p * 3 ** big_r):
                    equiv_ok = False
                    first_bad = first_bad or ("equiv", seed, r, family)
                stats[family][1] += is_canonical
    print(f"  pin (pairs, canonical passages, windows with odd steps): {stats}")
    checker.check("pin: 0 < kappa < 2^tau 3^O for the window carry", kappa_ok, str(first_bad))
    checker.check("pin: window identity 2^P m' = 3^R m + kappa from the word", identity_ok, str(first_bad))
    checker.check("pin: x' = -1 mod 2^d' and x' = psi_w mod 3^R", pin_ok, str(first_bad))
    checker.check("pin: canonical passage iff x' is the CRT least residue", least_ok, str(first_bad))
    checker.check("pin: canonical iff 3^R m + kappa <= 2^P 3^R", equiv_ok, str(first_bad))
    checker.check("pin mutation: precision 3^(R+1) fails somewhere", mutation_fired)
    for family, (pairs, canonical, odd_windows) in stats.items():
        checker.check(f"pin: both passage types occur ({family} pairs)", 0 < canonical < pairs,
                      f"{canonical}/{pairs}")
    checker.check("pin: pd-to-pd windows with odd steps are exercised", stats["pd"][2] > 0,
                  str(stats["pd"]))


# Leg 6 -------------------------------------------------------------------

def leg_threading(checker, seed_max):
    """Lemma T: Y_J = (n+1) + sum_(j<J) kappa_j 2^(e_j) 3^(-O(p_(j+1))) equals
    y(p_J) 2^(p_J) 3^(-O(p_J)), with 2-adic valuation p_J + delta_J."""
    from fractions import Fraction
    checked = 0
    identity_ok = valuation_ok = gap_one_ok = True
    gap_one_seen = 0
    first_bad = None
    for seed in range(1, seed_max):
        values = orbit(seed)
        last = first_one(values)
        pd_list = [t for t, _, _ in pd_by_suffix(values, last)]
        for start_index, p0 in enumerate(pd_list[:-1]):
            odd_before = 0          # odd steps from p0 to the current pd anchor
            total = Fraction(values[p0] + 1)
            chain = pd_list[start_index:]
            gap_one_hops = 0        # leading pd intervals whose window is one even step
            for p, p2 in zip(chain, chain[1:]):
                d = depth(values[p])
                e = p + d
                bits = [values[t] & 1 for t in range(e, p2)]
                c, o = window_carry(bits)
                kappa = c - 3 ** o + 2 ** (p2 - e)
                if gap_one_hops == chain.index(p) and p2 - e == 1:
                    gap_one_hops += 1
                odd_next = odd_before + d + o
                total += Fraction(kappa * 2 ** (e - p0), 3 ** odd_next)
                odd_before = odd_next
                expected = Fraction((values[p2] + 1) * 2 ** (p2 - p0), 3 ** odd_before)
                if total != expected:
                    identity_ok = False
                    first_bad = first_bad or ("identity", seed, p0, p2)
                num = total.numerator
                if (num & -num).bit_length() - 1 != (p2 - p0) + depth(values[p2]):
                    valuation_ok = False
                    first_bad = first_bad or ("valuation", seed, p0, p2)
                checked += 1
            # Gap-one chains: n + 1 = -sum 2^(j-1) (2/3)^(D_j) modulo 2^(p_J).
            if gap_one_hops >= 2:
                gap_one_seen += 1
                chain = chain[:gap_one_hops + 1]
                depths = [depth(values[p]) for p in chain]
                modulus = 2 ** (chain[-1] - p0)
                series, cum = 0, 0
                for j in range(1, len(chain)):
                    cum += depths[j - 1]
                    series += 2 ** (j - 1 + cum) * pow(3, -cum, modulus)
                if (values[p0] + 1 + series) % modulus:
                    gap_one_ok = False
                    first_bad = first_bad or ("gap-one", seed, p0)
    print(f"  threading: {checked} pd-interval partial sums; {gap_one_seen} gap-one chains")
    checker.check("threading: partial sums equal y(p_J) 2^(p_J) 3^(-O(p_J))", identity_ok, str(first_bad))
    checker.check("threading: 2-adic valuation of the partial sum is p_J + delta_J",
                  valuation_ok, str(first_bad))
    checker.check("threading: gap-one chains obey the (2/3)-series congruence",
                  gap_one_ok and gap_one_seen > 0, f"{first_bad} {gap_one_seen}")


# Leg 7 -------------------------------------------------------------------

# Non-cycle tuples (k, depths d_0..d_k, m_0, m_k) found by the exhaustive search.
CANONICAL_PAIRS = [(4, (4, 1, 2, 3, 4), 3, 11), (2, (4, 2, 6), 7, 5), (4, (5, 1, 2, 3, 4), 1, 11)]


def canonical_chains(d_max, k_max, need_last=True):
    """Every gap-one stretch from a canonical first landing, by (d_0, d_1).

    The first landing is canonical iff m_0 < 2^(d_1+1); with
    v2(3^(d_0) m_0 + 1) = d_1 + 1 this fixes m_0 as the least residue of
    (2^(d_1+1) - 1) 3^(-d_0) modulo 2^(d_1+2).  The stretch is followed while
    every hop has exit gap one; the ratio 3 d_(l+1) <= 5 d_l + 2 is required
    only to continue past an anchor.
    """
    found, starts = [], 0
    for d0 in range(1, d_max + 1):
        for d1 in range(1, (5 * d0 + 2) // 3 + 1):
            mod = 2 ** (d1 + 2)
            m0 = (2 ** (d1 + 1) - 1) * pow(3, -d0, mod) % mod
            if m0 >= 2 ** (d1 + 1):
                continue
            starts += 1
            depths, banks = [d0, d1], [m0, (3 ** d0 * m0 + 1) >> (d1 + 1)]
            for k in range(2, k_max + 1):
                d, m = depths[-1], banks[-1]
                if 3 * d > 5 * depths[-2] + 2 or (3 ** d * m) % 4 != 3:
                    break
                z = 3 ** d * m + 1
                dn = (z & -z).bit_length() - 2
                depths.append(dn)
                banks.append(z >> (dn + 1))
                if not need_last or banks[-1] <= 3 ** depths[-2]:
                    found.append((k, tuple(depths), m0, banks[-1]))
    return starts, found


def evertse_left_and_norm(depths, m0, mk):
    """The (12) left side bound m0*mk and the norm max|x_i| of the tuple."""
    k = len(depths) - 1
    big_d = sum(depths[:k])
    big_a = sum(d + 1 for d in depths[1:])
    terms = [2 ** big_a * mk, 3 ** big_d * m0]
    for i in range(k):
        a_i = sum(d + 1 for d in depths[1:i + 1])
        terms.append(2 ** a_i * 3 ** (big_d - sum(depths[:i + 1])))
    # vanishing sum: x_0 = 3^D m_0 + sum of the S-unit terms
    assert_sum = terms[0] == sum(terms[1:])
    return m0 * mk, max(terms), assert_sum


def leg_returns(checker, d_max, seed_max):
    starts, found = canonical_chains(d_max, 60)
    cycle = [row for row in found if set(row[1]) == {1}]
    others = [row for row in found if set(row[1]) != {1}]
    print(f"  returns: {starts} canonical first landings with d_0 <= {d_max};"
          f" {len(cycle)} cycle tuples, others {others}")
    checker.check("returns: non-cycle bounded-distance canonical pairs are exactly the pinned three",
                  others == CANONICAL_PAIRS, str(others))
    checker.check("returns: cycle tuples are the all-ones stretches of the 1,2 cycle",
                  all(row[2] == row[3] == 1 for row in cycle) and len(cycle) == 59, str(len(cycle)))
    # Evertse (12) with c = 1 and d = 17/20 (K = 7/3): (m0 mk)^20 <= norm^17.
    ok = True
    for row in found:
        left, norm, sums = evertse_left_and_norm(row[1], row[2], row[3])
        ok = ok and sums and left ** 20 <= norm ** 17
    checker.check("returns: every found tuple has a vanishing sum and meets (12) at d = 17/20", ok)
    # Mutation: without the last canonical bound, (12) fails for some tuple.
    _, loose = canonical_chains(min(d_max, 60), 6, need_last=False)
    fails = sum(1 for row in loose
                if evertse_left_and_norm(row[1], row[2], row[3])[0] ** 20
                > evertse_left_and_norm(row[1], row[2], row[3])[1] ** 17)
    checker.check("returns mutation: dropping the last canonical bound breaks (12)", fails > 0,
                  str(fails))
    # Orbit cross-check: every qualifying stretch on actual orbits is in the list.
    pinned = {(row[1], row[2]) for row in found}
    seen, missing = 0, []
    for seed in range(1, seed_max):
        values = orbit(seed)
        anchor_list = [t for t in anchors_of(values) if t <= first_one(values)]
        for i in range(len(anchor_list) - 2):
            depths = [depth(values[anchor_list[i]])]
            banks = [(values[anchor_list[i]] + 1) >> depths[0]]
            for j in range(i + 1, len(anchor_list)):
                prev_end = anchor_list[j - 1] + depths[-1]
                if anchor_list[j] - prev_end != 1:
                    break
                if len(depths) >= 2 and 3 * depths[-1] > 5 * depths[-2] + 2:
                    break
                depths.append(depth(values[anchor_list[j]]))
                banks.append((values[anchor_list[j]] + 1) >> depths[-1])
                if (len(depths) >= 3 and banks[0] < 2 ** (depths[1] + 1)
                        and banks[-1] <= 3 ** depths[-2] and depths[1] <= (5 * depths[0] + 2) // 3):
                    seen += 1
                    if (tuple(depths), banks[0]) not in pinned:
                        missing.append((seed, tuple(depths), banks[0]))
    checker.check("returns: orbit stretches with two canonical passages are all in the list",
                  not missing and seen > 0, f"{seen} {missing[:3]}")


# Leg 8 -------------------------------------------------------------------

def gap_one_runs(values, last):
    """Maximal runs of consecutive anchors joined by gap-one hops."""
    times = [t for t in anchors_of(values) if t <= last]
    runs, i = [], 0
    while i < len(times):
        k = i
        while k + 1 < len(times) and times[k + 1] == times[k] + depth(values[times[k]]) + 1:
            k += 1
        runs.append(times[i:k + 1])
        i = k + 1
    return runs


def leg_merged(checker, seed_max):
    pairs, by_span, free_pairs = 0, {}, 0
    carry_ok, floor_ok = True, True
    for seed in range(1, seed_max):
        values = orbit(seed)
        for run in gap_one_runs(values, first_one(values)):
            ds = [depth(values[t]) for t in run]
            ms = [(values[t] + 1) >> d for t, d in zip(run, ds)]
            for j in range(len(run)):
                big_a = sum(d + 1 for d in ds[1:j + 1])
                big_d = sum(ds[:j])
                for h in range(1, len(run) - j):
                    s_mass = sum(ds[j:j + h])
                    p = sum(d + 1 for d in ds[j + 1:j + h + 1])
                    pairs += 1
                    # Lemma R: the carry 2^P m_(j+h) - 3^S m_j is positive and at most
                    # h 2^(P-2) 3^(S-1); it is also the sum of the h even-step unit terms.
                    carry = (ms[j + h] << p) - 3 ** s_mass * ms[j]
                    terms, odd_after = 0, 0
                    for i in range(j + h - 1, j - 1, -1):
                        u = sum(d + 1 for d in ds[j + 1:i + 1])
                        terms += 3 ** odd_after << u
                        odd_after += ds[i] if i > j else 0
                    if not (0 < carry == terms and 12 * carry <= (h * 3 ** s_mass) << p):
                        carry_ok = False
                    if ms[j] ** 3 * ms[j + h] <= 1 << (2 * p):
                        by_span[h] = by_span.get(h, 0) + 1
                        # Proposition H: m_j < 2^P, and the telescope from the run start.
                        telescope = (ms[j] << big_a) > 3 ** big_d * ms[0] if j else True
                        if not (ms[j] < 1 << p and telescope):
                            floor_ok = False
                    elif ms[j] >= 1 << p:
                        free_pairs += 1
    spans = sorted(by_span.items())
    print(f"  gap-one pairs {pairs}; condition (M) at eta = 1/3 by span {spans[:8]}; "
          f"source bank >= 2^P without (M): {free_pairs}")
    checker.check("merged: Lemma R's carry bound on every gap-one pair", carry_ok and pairs > 0)
    checker.check("merged: every (M) pair has m_j < 2^P and the telescope floor", floor_ok)
    checker.check("merged: (M) holds at spans h >= 2 as well as h = 1",
                  by_span.get(1, 0) > 0 and sum(c for h, c in spans if h >= 2) > 0, str(spans[:4]))
    checker.check("merged: some pairs have source bank >= 2^P, outside (M)", free_pairs > 0)
    # sqrt(log2 3) - 1 lies in (0.2589, 0.2590): 1.2589^2 < 1.5849 < log2 3 < 1.585 < 1.259^2.
    checker.check("merged: 0.2589 < sqrt(log2 3) - 1 < 0.2590 by 2^15849 < 3^10000 and 3^1000 < 2^1585",
                  2 ** 15849 < 3 ** 10000 and 3 ** 1000 < 2 ** 1585
                  and 12589 ** 2 < 15849 * 10 ** 4 and 15850 * 10 ** 4 < 12590 ** 2)


def leg_quotient(checker):
    pairs, long_pairs = 0, 0
    bad_rank, bad_margin = None, None
    positive_quotient, zero_quotient = False, False
    boundary = None
    for seed in (5, 7, 13, 17, 25, 27, 3831, WITNESS_60["seed"]):
        values = orbit(seed)
        end = first_one(values)
        times = [t for t in anchors_of(values) if t <= end]
        r = times[0]
        d = depth(values[r])
        m = (values[r] + 1) >> d
        e = r + d
        odds = [0]
        for x in values:
            odds.append(odds[-1] + (x & 1))
        previous_q = None
        for r2 in times[1:]:
            d2 = depth(values[r2])
            m2 = (values[r2] + 1) >> d2
            tau = r2 - e
            p = tau + d2
            mass = d + odds[r2] - odds[e]
            q = m // (1 << p)
            pairs += 1
            ok = (q == (m2 - 1) // 3 ** mass
                  and (m < 1 << p) == (m2 <= 3 ** mass)
                  and (previous_q is None or q <= previous_q))
            if not ok and bad_rank is None:
                bad_rank = (seed, r, r2)
            previous_q = q
            positive_quotient |= q > 0
            zero_quotient |= q == 0
            if tau >= 4 * m.bit_length() + 2 * d:
                long_pairs += 1
                if m ** 3 * m2 > 1 << (2 * p) and bad_margin is None:
                    bad_margin = (seed, r, r2)
            if seed == 13 and r2 == 3:
                boundary = (m, p, m2, mass, q, m2 // 3 ** mass)
    checker.check("quotient: exact rank and canonical criterion on all named merged passages",
                  bad_rank is None and pairs > 0, str((pairs, bad_rank)))
    checker.check("quotient: both positive and zero original-source quotients occur",
                  positive_quotient and zero_quotient)
    checker.check("quotient mutation: omitting terminal minus one fails at seed 13",
                  boundary == (7, 3, 3, 1, 0, 1), str(boundary))
    checker.check("long margin: every eligible named passage satisfies m^3 m' <= 2^(2P)",
                  bad_margin is None and long_pairs > 0, str((long_pairs, bad_margin)))


def leg_growing_shift(checker):
    """Formal words only; exact finite discrimination, not integer realization."""
    expected = {
        (False, 8): (60, 85, 80, 8),
        (False, 12): (114, 165, 142, 216),
        (True, 8): (64, 89, 85, 8),
        (True, 12): (120, 171, 148, 216),
    }
    coefficient_ok = collapse_ok = content_ok = True
    denominator_ok = optimal_ok = True
    for (fluctuating, h), pin in expected.items():
        ds = [i + 4 + (i.bit_count() % 2 if fluctuating else 0) for i in range(h + 2)]
        sums = [0]
        for d in ds:
            sums.append(sums[-1] + d)
        coeff = [1]
        for s in range(h):
            nxt = [0] * (len(coeff) + 1)
            for i, a in enumerate(coeff):
                nxt[i] -= a * 2 ** s
                nxt[i + 1] += a * 3 ** s
            coeff = nxt
        sh = h * (h - 1) // 2
        for ell, a in enumerate(coeff):
            a2 = (abs(a) & -abs(a)).bit_length() - 1
            a3, reduced = 0, abs(a)
            while reduced % 3 == 0:
                a3 += 1
                reduced //= 3
            coefficient_ok &= (a2 == (h - ell) * (h - ell - 1) // 2
                               and a3 == ell * (ell - 1) // 2)
        coefficient_ok &= (sum(abs(a) for a in coeff)
                           == math.prod(3 ** s + 2 ** s for s in range(h)))
        target = sums[h + 1] + h + sh

        def partial(ell, length):
            return sum((Fraction(2 ** (sums[k + 1] + (ell + 1) * k),
                                 3 ** (sums[k + 1] + ell * k))
                        for k in range(length)), Fraction(0))

        uniform = sum((coeff[ell] * partial(ell, h)
                       for ell in range(1, h + 1)), Fraction(0))
        collapse_ok &= uniform == -coeff[0] * partial(0, h)
        choices = []
        for ell in range(1, h + 1):
            length = 0
            a2 = (h - ell) * (h - ell - 1) // 2
            while sums[length + 1] + (ell + 1) * length + a2 <= target:
                length += 1
            choices.append([coeff[ell] * partial(ell, cut)
                            for cut in range(length, h + 1)])
        least = sum((parts[0] for parts in choices), Fraction(0))
        den, exp3 = least.denominator, 0
        while den > 1 and den % 3 == 0:
            den //= 3
            exp3 += 1
        denominator_ok &= den == 1 and (sums[h], exp3, target - sh) == pin[:3]
        best, count = None, 0
        for terms in product(*choices):
            total = sum(terms, Fraction(0))
            a, b = -coeff[0] * total.denominator, total.numerator
            common = math.gcd(a, b)
            content_ok &= common == 2 ** sh
            height = max(abs(a // common), abs(b // common))
            best = height if best is None else min(best, height)
            count += 1
        optimal_ok &= count == pin[3] and best == 3 ** sums[h]
        print(f"  shift h={h}, fluctuating={fluctuating}: D_h={sums[h]}, "
              f"least-cut N_h={exp3}, precision={target - sh}, choices={count}, "
              f"minimum height equals 3^D_h: {best == 3 ** sums[h]}")
    checker.check("shift: coefficient valuations and absolute sum are exact", coefficient_ok)
    checker.check("shift: uniform truncation is the original partial sum times -a_0", collapse_ok)
    checker.check("shift: every tested cut vector has common content exactly 2^S_h", content_ok)
    checker.check("shift: least-cut denominator exponents and primitive precision pinned", denominator_ok)
    checker.check("shift: all 448 cut vectors have minimum height exactly 3^D_h", optimal_ok)


def largest_smooth(n):
    """Largest 2^a 3^b <= n for n >= 1, with its exponents (a, b)."""
    best = (0, 0, 0)
    p3, b = 1, 0
    while p3 <= n:
        a = (n // p3).bit_length() - 1
        if p3 << a > best[0]:
            best = (p3 << a, a, b)
        p3 *= 3
        b += 1
    return best


def double_base(n):
    """Greedy decomposition of n >= 0 into numbers 2^a 3^b, as exponent pairs."""
    terms = []
    while n:
        t, a, b = largest_smooth(n)
        terms.append((a, b))
        n -= t
    return terms


def unit_equation_ok(p_exp, r_exp, terms):
    """2^P = 3^R + sum of the terms, with gcd 1 and every term positive."""
    values = [(1 << a) * 3 ** b for a, b in terms]
    common = math.gcd(2 ** p_exp, 3 ** r_exp)
    for value in values:
        common = math.gcd(common, value)
    return (p_exp >= 1 and r_exp >= 1 and min(values) > 0 and common == 1
            and 2 ** p_exp == 3 ** r_exp + sum(values))


def y_carry(bits, odd_before=False):
    """Carry k of a parity word in y = x + 1: 2^tau y_end = 3^O y_start + k.

    With odd_before the exponent of 3 counts odd steps before u instead of
    after it, a deliberately wrong carry for the mutation control.
    """
    carry, o_after = 0, 0
    total_odd = sum(bits)
    for u in range(len(bits) - 1, -1, -1):
        if bits[u]:
            o_after += 1
        else:
            exponent = total_odd - o_after if odd_before else o_after
            carry += 2 ** u * 3 ** exponent
    return carry, o_after


def segment_cases(tau_max, m_max, lead_even=True, odd_before=False):
    """Solutions of 2^P m' = 3^R m + k_w and whether each is an orbit segment.

    Words end with an even step; lead_even selects whether they begin with
    an even step (True) or an odd one (False).
    """
    total = followed = 0
    for tau in range(1, tau_max + 1):
        for code in range(2 ** tau):
            bits = [(code >> i) & 1 for i in range(tau)]
            if bits[-1] or bits[0] == lead_even:
                continue
            carry, odd = y_carry(bits, odd_before)
            for d in range(1, 6):
                for m in range(1, m_max, 2):
                    value = 3 ** (d + odd) * m + carry
                    shift = (value & -value).bit_length() - 1
                    if shift <= tau:
                        continue
                    target = (value >> shift) * 2 ** (shift - tau) - 1
                    x, word = 2 ** d * m - 1, []
                    for _ in range(d + tau):
                        word.append(x & 1)
                        x = step(x)
                    total += 1
                    followed += (word == [1] * d + bits and x == target
                                 and depth(x) == shift - tau)
    return total, followed


def leg_term_reach(checker, tau_max, m_max):
    pins = {16: 4, 32: 6, 64: 12, 128: 19, 256: 34, 512: 58, 1024: 108, 2048: 197}
    equation_ok, halving_ok, counts = True, True, {}
    for p_exp in pins:
        r_exp = max(r for r in range(p_exp) if 3 ** r < 2 ** p_exp)
        n_value = 2 ** p_exp - 3 ** r_exp
        terms = double_base(n_value)
        equation_ok &= unit_equation_ok(p_exp, r_exp, terms)
        remaining = n_value
        for a, b in terms:
            term = (1 << a) * 3 ** b
            halving_ok &= 0 <= remaining - term and 2 * (remaining - term) < remaining
            remaining -= term
        halving_ok &= remaining == 0 and len(terms) <= n_value.bit_length()
        counts[p_exp] = len(terms)
        print(f"  double base P={p_exp}: R={r_exp}, terms={len(terms)}, "
              f"binary terms={bin(n_value).count('1')}")
    checker.check("reach: greedy double-base sums give primitive nondegenerate unit equations",
                  equation_ok)
    checker.check("reach: each greedy step more than halves the remainder", halving_ok)
    checker.check("reach: double-base term counts pinned at P = 16, ..., 2048",
                  counts == pins, str(counts))
    terms = double_base(2 ** 64 - 3 ** 40)
    split_ok = True
    for index, (a, b) in enumerate(terms):
        parts = [(a - 1, b), (a - 1, b)] if a else [(1, b - 1), (0, b - 1)]
        longer = terms[:index] + parts + terms[index + 1:]
        split_ok &= unit_equation_ok(64, 40, longer) and len(longer) == len(terms) + 1
    checker.check("reach: splitting any one term adds exactly one term and keeps the equation",
                  split_ok)

    # eps = 1/16: 3^192 < 2^305 puts 12 log2(3) - 19 below 1/16, while
    # 3^624 > 2^989 puts it above 1/52 > 0, so the downward walk needs j <= 51.
    instance_ok = 2 ** 303 < 3 ** 192 < 2 ** 305 and 3 ** 624 > 2 ** 989
    found_ok, mutation_fired, seed = True, False, 1
    for _ in range(400):
        seed = (seed * 6364136223846793005 + 1442695040888963407) % 2 ** 64
        n_value = 2 ** 990 + seed * 2 ** 926 + seed
        hits = []
        for j in range(52):
            b = 12 * j
            a = (n_value // 3 ** b).bit_length() - 1
            t = 2 ** a * 3 ** b
            hits.append(a >= 0 and t <= n_value and 2 * t ** 16 > n_value ** 16)
        found_ok &= any(hits)
        mutation_fired |= not any(hits[:10])
    checker.check("reach: eps = 1/16 smooth density at 400 integers above 2^990 within 52 steps",
                  instance_ok and found_ok)
    checker.check("reach mutation: ten steps miss the 1/16 window somewhere", mutation_fired)

    total, followed = segment_cases(tau_max, m_max)
    checker.check("reach: every word-structured solution is an actual orbit segment",
                  total > 0 and followed == total, f"{followed}/{total}")
    odd_lead, _ = segment_cases(tau_max, m_max, lead_even=False)
    checker.check("reach: a word beginning with an odd step admits no solution", odd_lead == 0,
                  str(odd_lead))
    bad_total, bad_followed = segment_cases(min(tau_max, 6), min(m_max, 64), odd_before=True)
    checker.check("reach mutation: a carry counting earlier odd steps yields non-segments",
                  bad_total > 0 and bad_followed < bad_total, f"{bad_followed}/{bad_total}")
    print(f"  orbit-segment lemma: {followed} of {total} solutions are segments; "
          f"mutation: {bad_followed} of {bad_total}")


def gap_one_completion(ds):
    """Positive finite realization, including the exact depth of the final anchor.

    Force the final bank odd modulo 2^(A_h+1), rather than merely force
    divisibility by 2^A_h. Return the source, all actual banks and a
    literal-step verification of the complete prescribed prefix.
    """
    big_a, big_d = [0], [0]
    for i in range(len(ds) - 1):
        big_a.append(big_a[-1] + ds[i + 1] + 1)
        big_d.append(big_d[-1] + ds[i])
    carry = sum((1 << big_a[i]) * 3 ** (big_d[-1] - big_d[i + 1])
                for i in range(len(ds) - 1))
    modulus = 1 << (big_a[-1] + 1)
    m0 = (((1 << big_a[-1]) - carry) * pow(3 ** big_d[-1], -1, modulus)) % modulus
    seed, banks = (m0 << ds[0]) - 1, []
    x, follows = seed, seed > 0 and m0 % 2 == 1
    for i, d in enumerate(ds):
        follows &= depth(x) == d and x % 2 == 1
        banks.append((x + 1) >> d)
        for _ in range(d):
            follows &= x % 2 == 1
            x = step(x)
        follows &= x % 2 == 0
        if i + 1 < len(ds):
            x = step(x)
            follows &= x % 2 == 1
    return seed, banks, follows, big_a, big_d


def leg_ordered_carries(checker):
    block_ok, ratio_ok, factor_ok = True, True, True
    for mode in range(3):
        word, starts, expected = [], [], []
        for s in range(1, 25):
            a = math.isqrt(s - 1) + 1
            d = 10 * s + a
            starts.append(len(word))
            expected.append((len(word), d, 30 + 3 * (math.isqrt(s) + 1)))
            window = [0, 1, 0, 1, 0]
            for j in range(1, 3 * s):
                choose = mode == 1 or (mode == 2 and (j + s).bit_count() % 2)
                window += [1, 0, 0, 1, 0] if choose else [0, 1, 0, 1, 0]
            block_ok &= (len(window) == 15 * s and sum(window) == 6 * s
                         and not window[0] and not window[-1]
                         and all(not (x and y) for x, y in zip(window, window[1:])))
            ratio_ok &= 3 ** (3 * (16 * s + a)) > 2 ** (3 * (25 * s + a) + s)
            word += [1] * d + window
        history = word_pd_history(word + [0] * 1000)
        # The final window has no next block in this finite replay. Only
        # earlier anchors are compared with the infinite-family formulas.
        block_ok &= [row for row in history if row[0] < starts[-1]] == expected[:-1]
        encoded = bytes(word)
        for length in (240, 320, 480):
            s = length // 40 - 2
            horizon = starts[s - 1]
            factors = {encoded[t:t + length] for t in range(horizon)}
            factor_ok &= len(factors) == horizon and 1024 * horizon >= length * length
    checker.check("ordered: three literal block prefixes have the claimed pd anchors and Q",
                  block_ok)
    checker.check("ordered: each tested block multiplier exceeds 2^(s/3)", ratio_ok)
    checker.check("ordered: early marked-run factors are distinct at K = 240, 320, 480",
                  factor_ok)

    staircase = [3]
    for _ in range(8):
        staircase.append((3 ** staircase[-1]).bit_length())
    cases = ([4, 2, 6], [i + 4 for i in range(12)],
             [i + 4 + i.bit_count() % 2 for i in range(12)], staircase)
    cuts, exact, bounds, ratios, remainders, mutation = 0, True, True, True, True, False
    for ds in cases:
        seed, ms, follows, aa, dd = gap_one_completion(ds)
        exact &= follows
        if ds == [4, 2, 6]:
            exact &= seed == 111 and ms == [7, 71, 5]
        for h in range(1, len(ds)):
            terms = [(1 << aa[i]) * 3 ** (dd[h] - dd[i + 1]) for i in range(h)]
            exact &= (ms[h] << aa[h]) == 3 ** dd[h] * ms[0] + sum(terms)
            for i in range(h - 1):
                ratios &= terms[i + 1] * 3 ** ds[i + 1] == terms[i] * 2 ** (ds[i + 1] + 1)
            for ell in range(h):
                cuts += 1
                head = 3 ** dd[h] * ms[0] + sum(terms[:ell])
                exact_head = (ms[ell] << aa[ell]) * 3 ** (dd[h] - dd[ell])
                exact &= head == exact_head
                tail = sum(terms[ell:])
                d_floor = min(ds[ell:h])
                rho = Fraction(2 ** (d_floor + 1), 3 ** d_floor)
                theta = Fraction(tail, head)
                low = Fraction(1, 3 ** ds[ell] * ms[ell])
                bounds &= low <= theta < low / (1 - rho) <= 1
                remainders &= tail >= 1 << aa[h - 1]
                if ell > 0:
                    mutation |= head != (ms[0] << aa[ell]) * 3 ** (dd[h] - dd[ell])
        print(f"  ordered carry list {tuple(ds)}: source has {seed.bit_length()} bits")
    checker.check("ordered: every finite completion and every absorbed prefix is exact",
                  exact and cuts == 171, str(cuts))
    checker.check("ordered: successive carry ratios retain the correct depth", ratios)
    checker.check("ordered: every cut satisfies both relative-error bounds", bounds)
    checker.check("ordered: every proper integer remainder is nonzero", remainders)
    checker.check("ordered mutation: keeping the old bank after absorption fails", mutation)


def rational_det(matrix):
    """Exact Gaussian elimination with row swaps; zero determinant allowed."""
    data = [list(map(Fraction, row)) for row in matrix]
    result = Fraction(1)
    for k in range(len(data)):
        pivot = next((j for j in range(k, len(data)) if data[j][k]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != k:
            data[k], data[pivot] = data[pivot], data[k]
            result = -result
        p = data[k][k]
        result *= p
        for i in range(k + 1, len(data)):
            factor = data[i][k] / p
            for j in range(k + 1, len(data)):
                data[i][j] -= factor * data[k][j]
    return result


def rational_v2(value):
    value = Fraction(value)
    if not value:
        raise ValueError("finite valuation requested at zero")
    num, den = abs(value.numerator), value.denominator
    return (num & -num).bit_length() - (den & -den).bit_length()


def leg_bank_determinants(checker):
    orders = (2, 3, 4, 6, 8, 10)
    pins = {
        "linear": [(16, 8, 1), (31, 19, 1), (49, 34, 3),
                   (94, 70, 24), (151, 120, 74), (220, 179, 173)],
        "fluctuating": [(18, 10, 1), (35, 18, 1), (51, 36, 3),
                        (96, 91, 3), (162, 214, 1), (225, 361, 1)],
        "quadratic": [(16, 8, 1), (37, 33, 1), (75, 97, 10),
                      (234, 538, 41), (557, 1803, 118), (1108, 4547, 281)],
    }
    moments, affine, tails, convex, normalization, seen = True, True, True, True, False, {}
    for name, d_at in (("linear", lambda k: k + 4),
                       ("fluctuating", lambda k: k + 4 + k.bit_count() % 2),
                       ("quadratic", lambda k: k * k + 4)):
        seen[name] = []
        for h in orders:
            length, dd = 4 * h, [0]
            for k in range(length + 1):
                dd.append(dd[-1] + d_at(k))
            ts = [Fraction(1 << (k + dd[k + 1]), 3 ** dd[k + 1])
                  for k in range(length + 1)]
            sums = [Fraction(0)]
            for t in ts:
                sums.append(sums[-1] + t)
            lower = [[ts[i + j - 1] for j in range(h)] for i in range(1, h)]
            a = rational_det([[1] * h] + lower)
            b = rational_det([sums[:h]] + lower)
            affine &= rational_det([[2 + sums[i + j] for j in range(h)]
                                    for i in range(h)]) == 2 * a + b
            denominator = math.lcm(a.denominator, b.denominator)
            ai, bi = int(a * denominator), int(b * denominator)
            content = math.gcd(abs(ai), abs(bi))
            if not content or not a:
                raise RuntimeError("unexpected zero determinant coefficient")
            raw_precision = rational_v2(-a * sums[length] + b)
            tails &= raw_precision < rational_v2(a) + length + dd[length + 1]
            primitive_precision = raw_precision - rational_v2(content)
            size = abs(ai // content) + abs(bi // content)
            seen[name].append((primitive_precision, size.bit_length(),
                               (content >> rational_v2(content)).bit_length()))
            normalization |= raw_precision != primitive_precision
            if name != "fluctuating":
                convex &= raw_precision == h * (h - 1 + dd[h])
            for ell in (0, 1, 2):
                z = Fraction(2, 3) ** ell
                lhs = sum(ts[k] * z ** k for k in range(length))
                moment = sum((2 + sums[k]) * z ** (k - 1) for k in range(1, length + 1))
                moments &= lhs == -2 + (1 - z) * moment + z ** length * (2 + sums[length])
        print(f"  bank determinants {name}: (primitive K, height bits, odd gcd bits) {seen[name]}")
    checker.check("moments: finite summation by parts retains the boundary term", moments)
    checker.check("determinants: row differences give the seed-affine polynomial", affine)
    checker.check("determinants: all 18 finite tails determine a nonzero exact valuation", tails)
    checker.check("determinants: strictly convex valuation formula on its two controls", convex)
    checker.check("determinants: primitive heights and valuations match all 18 pins", seen == pins)
    checker.check("determinant mutation: raw precision changes when common content is removed",
                  normalization)


def word_series(odd_before_even, count):
    """Coefficients c_n of f(q) = sum_k 2^k q^(o_k), indexed by o_k."""
    out = {}
    for k, o in enumerate(odd_before_even[:count]):
        out[o] = out.get(o, 0) + (1 << k)
    return out


def gap_one_odd_counts(d_at, count):
    """o_k = d_0 + ... + d_k for the gap-one word 1^d_0 0 1^d_1 0 ..."""
    total, out = 0, []
    for k in range(count):
        total += d_at(k)
        out.append(total)
    return out


def kernel_lattice(c, L, M):
    """LLL candidates for an integral basis of the Toeplitz nullspace.

    Callers check the equations and rational rank. A missed direction is
    an exhausted embedding, never a certificate of a smaller nullspace.
    """
    import flint
    weight = 1 << 256
    rows = []
    for i in range(L + 1):
        row = [weight * c.get(n - i, 0) for n in range(L + 1, M + 1)]
        rows.append(row + [int(j == i) for j in range(L + 1)])
    toeplitz = flint.fmpz_mat([[c.get(n - i, 0) for i in range(L + 1)]
                               for n in range(L + 1, M + 1)])
    reduced = flint.fmpz_mat(rows).lll().tolist()
    width = M - L
    basis = [[int(x) for x in r[width:]] for r in reduced
             if all(int(x) == 0 for x in r[:width])]
    if basis and flint.fmpz_mat(basis).rank() != len(basis):
        raise RuntimeError("LLL supplied dependent kernel candidates")
    return basis, L + 1 - toeplitz.rank()


def poly_at(a, x):
    total = Fraction(0)
    for coefficient in reversed(a):
        total = total * x + coefficient
    return total


def siegel_data(c, L, M, a):
    """A(2/3), B_A(2/3) and an exact upper bound for |R_A(2/3)|."""
    q0 = Fraction(2, 3)
    b = [sum(a[i] * c.get(n - i, 0) for i in range(n + 1)) for n in range(L + 1)]
    tail_terms = [Fraction(2, 3) ** n * abs(sum(a[i] * c.get(n - i, 0)
                                                for i in range(L + 1) if n - i >= 0))
                  for n in range(M + 1, M + L + 1)]
    return poly_at(a, q0), poly_at(b, q0), tail_terms


def leg_siegel_lattices(checker, levels):
    q0 = Fraction(2, 3)
    count = 400
    identity, mutated, nondegenerate, witnesses, ranks = True, True, True, True, True
    floors = {}
    for name, d_at in (("linear", lambda k: k + 4),
                       ("fluctuating", lambda k: k + 4 + k.bit_count() % 2)):
        odd = gap_one_odd_counts(d_at, count)
        c = word_series(odd, count)
        precision = 4 * max(levels) + 64
        modulus = 1 << precision
        inverse3 = pow(3, -1, modulus)
        seed = 0
        for k, o in enumerate(odd):
            if k + o >= precision:
                break
            seed = (seed + pow(2, k + o, modulus) * pow(inverse3, o, modulus)) % modulus
        seed = (-seed) % modulus              # N = n + 1 = -f(2/3) in Z_2, mod 2^precision
        floors[name] = []
        for L in levels:
            M = 2 * L - L // 10
            basis, nullity = kernel_lattice(c, L, M)
            ranks &= len(basis) == nullity
            # f beyond degree M: terms 2^k (2/3)^(o_k) with successive ratio
            # 2 (2/3)^d <= 2 (2/3)^4 < 1/2, so the tail is below twice its first term
            first = min(k for k, o in enumerate(odd) if o > M)
            tail_beyond = 2 * (1 << first) * q0 ** odd[first]
            alphas, betas, best = [], [], None
            for a in basis:
                identity &= all(sum(a[i] * c.get(n - i, 0) for i in range(L + 1)) == 0
                                for n in range(L + 1, M + 1))
                alpha, beta, tail_terms = siegel_data(c, L, M, a)
                lam = 3 ** L * (seed * alpha + beta)
                identity &= lam.denominator == 1 and lam.numerator % (1 << (M + 1)) == 0
                alphas.append(alpha)
                betas.append(beta)
                height = max(abs(x) for x in a)
                r_bound = sum(tail_terms) + 3 * height * tail_beyond
                witness = alpha != 0 and 2 * abs(alpha) > r_bound
                witnesses &= witness
                if witness:
                    floor = (Fraction(1 << (M + 1), 3 ** L) - abs(beta)) / abs(alpha)
                    best = floor if best is None else max(best, floor)
            mutated &= any((3 ** L * ((seed + (1 << M)) * al + be)).numerator % (1 << (M + 1))
                           for al, be in zip(alphas, betas))
            nondegenerate &= any(alphas[0] * betas[j] != alphas[j] * betas[0]
                                 for j in range(1, len(basis)))
            heights = [max(abs(x) for x in a).bit_length() for a in basis]
            floor_bits = best.numerator.bit_length() - best.denominator.bit_length() if best and best > 1 else 0
            floors[name].append((L, M, len(basis), min(heights), max(heights), floor_bits))
        print(f"  Siegel lattices {name}: (L, M, rank, min/max height bits, floor bits) {floors[name]}")
    checker.check("Siegel: LLL kernel vectors solve the Toeplitz system and span the kernel",
                  identity and ranks)
    checker.check("Siegel: 3^L(N A(2/3) + B_A(2/3)) is divisible by 2^(M+1) at the seed residue",
                  identity)
    checker.check("Siegel mutation: changing the seed at bit M breaks the divisibility", mutated)
    checker.check("Siegel: the reduced bases are nondegenerate (rank two) at every tested level",
                  nondegenerate)
    checker.check("Siegel: every reduced vector passes the real witness bound 2|A(2/3)| > |R_A(2/3)|",
                  witnesses)
    top = max(levels)
    threshold = 30 if top >= 160 else 10
    checker.check(f"Siegel: certified positive-realizer floors exceed 2^{threshold} at L = {top}",
                  all(entry[-1][-1] > threshold for entry in floors.values()))
    # degenerate periodic controls: bounded runs and a rational series
    controls = {"constant depth 3": ([3 * (k + 1) for k in range(count)], Fraction(-8, 11)),
                "cycle -5, word (110)": ([2 * (k + 1) for k in range(count)], Fraction(-4))}
    degenerate, shadow, rank_one = True, True, True
    for name, (odd, value) in controls.items():
        c = word_series(odd, count)
        ratio = 2 * q0 ** odd[0]
        f_at = q0 ** odd[0] / (1 - ratio)
        shadow &= ratio < 1 and value + f_at == 0
        for L in levels[:2]:
            M = 2 * L - L // 10
            basis, _ = kernel_lattice(c, L, M)
            pairs = [siegel_data(c, L, M, a)[:2] for a in basis]
            degenerate &= all(value * alpha + beta == 0 for alpha, beta in pairs)
            rank_one &= not any(pairs[0][0] * be != al * pairs[0][1] for al, be in pairs[1:])
    checker.check("Siegel controls: rational periodic series are degenerate at every tested level",
                  degenerate)
    checker.check("Siegel control mutation: the rank-two test fails on both periodic controls",
                  rank_one)
    checker.check("Siegel controls: their real shadow N + f(2/3) vanishes", shadow)


def sparse_nonword_control(stop):
    """The positive integral recursion (C) on triangular injection times."""
    u, j = 1, 1
    states, coefficients = [u], {0: 0}
    for n in range(1, stop + 1):
        if n == j * (j + 1) // 2:
            modulus = 1 << (j + 1)
            carry = modulus * (3 * u // modulus + 1) - 3 * u
            j += 1
        else:
            carry = 0
        if (3 * u + carry) % 2:
            raise RuntimeError("nonintegral sparse-control state")
        u = (3 * u + carry) // 2
        coefficients[n] = carry
        states.append(u)
    return coefficients, states


def leg_sparse_nonword(checker):
    stop = 768
    c, states = sparse_nonword_control(stop)
    recurrence, support, blocks = True, True, True
    triangular = {j * (j + 1) // 2: j for j in range(1, 40)
                  if j * (j + 1) // 2 <= stop}
    for n in range(1, stop + 1):
        recurrence &= states[n] > 0 and 2 * states[n] == 3 * states[n - 1] + c[n]
        support &= (c[n] > 0) == (n in triangular)
        if n in triangular:
            j = triangular[n]
            blocks &= 1 <= c[n] <= 1 << (j + 1) and states[n] % (1 << j) == 0
            blocks &= all(c[t] == 0 for t in range(n + 1, min(stop, n + j) + 1))
    modulus = 1 << (stop + 1)
    q_mod = 2 * pow(3, -1, modulus) % modulus
    seed_sum = (2 + sum(c[n] * pow(q_mod, n, modulus) for n in range(1, stop + 1))) % modulus
    # All omitted terms have valuation at least stop+1.
    checker.check("non-word control: integral recursion and strictly positive triangular carries",
                  recurrence and support and blocks)
    checker.check("non-word control: seed 2 satisfies the prefix identity modulo 2^769", seed_sum == 0)
    prefix = [c[n] for n in (1, 3, 6, 10)]
    checker.check("non-word control: pinned carries are 1, 7, 10, 28", prefix == [1, 7, 10, 28])
    total = 1 + sum(c[n] for n in range(4))
    checker.check("non-word control: actual-word prefix-power test fails at degree 3",
                  total == 9 and total & (total - 1) != 0)
    checker.check("non-word mutation: replacing c_3 by the word coefficient 2 breaks integrality",
                  (3 * states[2] + 2) % 2 == 1)
    identities, nonzero, lower_bounds = True, True, True
    for L in (20, 40):
        M = 2 * L - L // 10
        basis, nullity = kernel_lattice(c, L, M)
        if len(basis) != nullity:
            raise RuntimeError("sparse-control embedding did not recover every kernel direction")
        has_nonzero = False
        max_c = max(1, *(c[n] for n in range(L + 1)))
        heights = []
        for a in basis:
            identities &= all(sum(a[i] * c.get(n - i, 0) for i in range(L + 1)) == 0
                              for n in range(L + 1, M + 1))
            alpha, beta, _ = siegel_data(c, L, M, a)
            lam = 3 ** L * (2 * alpha + beta)
            identities &= lam.denominator == 1 and lam.numerator % (1 << (M + 1)) == 0
            height = max(abs(x) for x in a)
            heights.append(height.bit_length())
            if lam:
                has_nonzero = True
                lower_bounds &= 3 ** (L + 1) * height * (2 + (L + 1) * max_c) >= 1 << (M + 1)
        nonzero &= has_nonzero
        print(f"  sparse non-word L={L}: rank={nullity}, candidate height bits={min(heights), max(heights)}")
    checker.check("non-word control: exact kernel and fixed-seed certificate identities", identities)
    checker.check("non-word control: full spaces are nondegenerate at the two tested levels", nonzero)
    checker.check("non-word control: every tested nonzero certificate pays its required height", lower_bounds)


def gap_one_density_word(blocks):
    """Literal blocks 1^(4s) 0 (10)^(3s-ceil(sqrt(s)))."""
    word, starts = [], []
    for s in range(1, blocks + 1):
        a = math.isqrt(s - 1) + 1
        starts.append(len(word))
        word.extend([1] * (4 * s) + [0] + [1, 0] * (3 * s - a))
    return word, starts


def leg_carry_coupling(checker):
    word, starts = gap_one_density_word(34)
    depths = [0] * (len(word) + 1)
    for t in range(len(word) - 1, -1, -1):
        depths[t] = 1 + depths[t + 1] if word[t] else 0
    score = [3 * depths[t] - 2 * t for t in range(len(word))]
    suffix = score[:]
    for t in range(len(word) - 2, -1, -1):
        suffix[t] = max(score[t], suffix[t + 1])
    formulas, interior, density = True, True, True
    for s in range(1, 33):
        r, nxt = starts[s - 1:s + 1]
        a = math.isqrt(s - 1) + 1
        segment = word[r:nxt]
        odd_count = sum(segment)
        density &= odd_count == 7 * s - a and len(segment) - odd_count == 3 * s + 1 - a
        q = suffix[r + 4 * s] + 2 * (r + 4 * s)
        formulas &= score[r] == suffix[r] and q == 10 + 4 * a
        formulas &= score[nxt] - score[r] == 10 - 20 * s + 4 * a
        formulas &= all(word[t] or word[t + 1] for t in range(r, nxt - 1))
        pd_depths = [depths[t] for t in range(r, nxt) if score[t] == suffix[t]]
        interior &= min(pd_depths) == (q + 4) // 5
        formulas &= all(score[t] < suffix[t] for t in range(r + 4 * s + 1, nxt)
                        if word[t] and not word[t - 1])
    checker.check("gap-one density word: exact block counts and no adjacent even steps", density and formulas)
    checker.check("gap-one density word: pd clearances and interior minimum depths through block 32",
                  formulas and interior)
    checker.check("gap-one density word: gamma=3/7 exceeds the Theorem 6 budget 2-log2(3)", 3 ** 7 > 2 ** 11)
    marked = True
    for K in (128, 192, 256):
        s = K // 16 - 2
        endpoint = starts[s - 1]
        factors = {tuple(word[t:t + K]) for t in range(endpoint)}
        marked &= len(factors) == endpoint and 512 * endpoint >= K * K
    checker.check("gap-one density word: all prefix factors in the marked-run bound are distinct", marked)

    odd = gap_one_odd_counts(lambda k: k + 4 + k.bit_count() % 2, 200)
    c = word_series(odd, len(odd))
    L, M = 20, 38
    cumulative, G, powers = 1, {}, True
    for n in range(M + 1):
        cumulative += c.get(n, 0)
        G[n] = cumulative
        powers &= cumulative & (cumulative - 1) == 0
    basis, nullity = kernel_lattice(c, L, M)
    if len(basis) != nullity:
        raise RuntimeError("summation-transform embedding missed a kernel direction")
    transport, matrix = True, True
    for a in basis:
        alpha, beta, _ = siegel_data(c, L, M, a)
        aa = [a[0]] + [a[i] - a[i - 1] for i in range(1, L + 1)] + [-a[-1]]
        al2, be2, _ = siegel_data(G, L + 1, M, aa)
        matrix &= all(sum(aa[i] * G.get(n - i, 0) for i in range(L + 2)) == 0
                      for n in range(L + 2, M + 1))
        transport &= 3 ** (L + 1) * 3 * al2 == 3 * (3 ** L * alpha)
        transport &= 3 ** (L + 1) * (be2 - 3 * al2) == 3 * (3 ** L * beta)
    checker.check("carry dictionary: actual word prefix sums plus one are powers of two", powers)
    checker.check("positive-moment repair: the first carry event has Hankel minor -2",
                  G[3] * G[5] - G[4] ** 2 == -2)
    checker.check("carry transform: the transported polynomials keep the middle gap", matrix)
    checker.check("carry transform: both seed coefficients gain exactly the common odd factor 3", transport)



# Leg 17 ------------------------------------------------------------------

ORBIT_FORM_SEEDS = (27, 703, 77031, 837799, 3 ** 251, 5 ** 170, 7 ** 140)


def odd_step_data(x0, odd_needed):
    """c_n, E_n, Y_n = y at the odd step numbered n, t_n and the y-values.

    Follows the actual T-orbit of x0 (through the 1, 2 cycle if reached)
    until odd_needed + 1 odd steps have occurred.
    """
    c, E, Y, t, ys = [], [], [], [], []
    x, evens, pending, time = x0, 0, 0, 0
    while len(c) <= odd_needed:
        ys.append(x + 1)
        if x & 1:
            c.append(pending)
            E.append(evens)
            Y.append(x + 1)
            t.append(time)
            pending = 0
        else:
            pending += 1 << evens
            evens += 1
        x = step(x)
        time += 1
    return c, E, Y, t, ys


def v2_int(z):
    return (z & -z).bit_length() - 1


def leg_orbit_values(checker, levels):
    q0 = Fraction(2, 3)
    series, identity, divisible, size, floor, product = True, True, True, True, True, True
    foreign, nonzero_count, floor_count = False, 0, 0
    for x0 in ORBIT_FORM_SEEDS:
        N = x0 + 1
        top = max(levels)
        c, E, Y, t, ys = odd_step_data(x0, 2 * top + 1)
        W = [(1 << E[n]) * Y[n] // 2 for n in range(len(c))]
        # mutation input: the orbit values of the neighbouring seed x0 + 2
        cm, Em, Ym, _, _ = odd_step_data(x0 + 2, 2 * top + 1)
        Wm = [(1 << Em[n]) * Ym[n] // 2 for n in range(len(cm))]
        # Lemma O1(1)-(3): divisibility, recursion and the truncated seed sum
        series &= all(Y[n] % 2 == 0 for n in range(len(c)))
        series &= 2 * W[0] == N + c[0]
        series &= all(2 * W[n] == 3 * W[n - 1] + c[n] for n in range(1, len(c)))
        partial = Fraction(N)
        for n in range(len(c)):
            partial += c[n] * q0 ** n
            series &= partial == 2 * q0 ** n * W[n]
        # Lemma O1(4): the product over even times before t_n
        for n in (1, top, 2 * top):
            prod = Fraction(N)
            for s in range(t[n]):
                if ys[s] % 2:          # y odd <=> x even <=> even step
                    prod *= Fraction(ys[s] + 1, ys[s])
            product &= prod == Fraction(N) + sum(c[m] * q0 ** m for m in range(n + 1))
        c_map = dict(enumerate(c))
        for L in levels:
            s = max(1, L // 10)
            M = 2 * L - s
            basis, nullity = kernel_lattice(c_map, L, M)
            if len(basis) != nullity:
                raise RuntimeError("orbit-form embedding missed a kernel direction")
            distinct = len(set(ys[:t[L] + 1])) == t[L] + 1
            for a in basis:
                identity &= all(sum(a[i] * c[n - i] for i in range(L + 1)) == 0
                                for n in range(L + 1, M + 1))
                alpha, beta, _ = siegel_data(c_map, L, M, a)
                lam = 3 ** L * (N * alpha + beta)
                X = sum(a[i] * W[L - i] for i in range(L + 1))
                identity &= lam == 2 ** (L + 1) * X
                divisible &= X % (1 << (L - s + E[L - s])) == 0
                height = max(abs(z) for z in a)
                size &= abs(X) < 3 * height * W[L]
                other = sum(a[i] * Wm[L - i] for i in range(L + 1))
                foreign |= other % (1 << (L - s + E[L - s])) != 0
                if X:
                    nonzero_count += 1
                    if distinct:
                        floor_count += 1
                        rhs = Fraction(2 ** (2 * L - s + 1 + E[L - s]), 3 ** (L + 1) * height)
                        floor &= N * (t[L] + 1) > rhs
                        # the orbit-value form of the same floor
                        floor &= (3 * height * Y[L] * (1 << (E[L] - E[L - s]))
                                  > 1 << (L - s + 1))
    print(f"  orbit values: {len(ORBIT_FORM_SEEDS)} seeds, levels {levels}, "
          f"{nonzero_count} nonzero certificates, {floor_count} with distinct values")
    checker.check("orbit values: W_n = 2^E_n Y_n/2 is integral and (2 - 3q)W = N + f", series)
    checker.check("orbit values: N + f_(<=n)(2/3) equals N times the product over even times", product)
    checker.check("orbit values: Lambda_A(N) = 2^(L+1) X_L for every reduced kernel vector", identity)
    checker.check("orbit values: 2^(L - s + E_(L-s)) divides X_L", divisible)
    checker.check("orbit values: |X_L| < 3 H(A) W_L", size)
    checker.check("orbit values: every nonzero certificate with distinct values obeys the floor (1)",
                  floor and floor_count > 0)
    checker.check("orbit-value mutation: the orbit values of seed x0 + 2 break the divisibility",
                  foreign)



def congruence_lattice(c, E, L, T):
    """LLL candidates for a basis of Gamma_T and the bound B(T) on its index."""
    import flint
    rows_j = [j for j in range(1, T + 1) if j - 1 + E[j - 1] < T]
    weight = 1 << (4 * T + 64)
    rows = []
    for i in range(L + 1):
        rows.append([weight * c[L + j - i] for j in rows_j] + [int(k == i) for k in range(L + 1)])
    for u, j in enumerate(rows_j):
        rows.append([weight << (T - j + 1) if v == u else 0 for v in range(len(rows_j))]
                    + [0] * (L + 1))
    reduced = flint.fmpz_mat(rows).lll().tolist()
    width = len(rows_j)
    basis = [[int(x) for x in r[width:]] for r in reduced if all(int(x) == 0 for x in r[:width])]
    bound = sum(max(0, T - i - E[i]) for i in range(T))
    return basis, rows_j, bound


def leg_congruence_lattice(checker, pairs):
    import flint
    full, divisible, members, floor, contains = True, True, True, True, True
    foreign, illustration = False, {}
    for x0 in ORBIT_FORM_SEEDS:
        N = x0 + 1
        top = max(L + T for L, T in pairs)
        c, E, Y, t, ys = odd_step_data(x0, top + 1)
        W = [(1 << E[n]) * Y[n] // 2 for n in range(len(c))]
        cm, Em, Ym, _, _ = odd_step_data(x0 + 2, top + 1)
        Wm = [(1 << Em[n]) * Ym[n] // 2 for n in range(len(cm))]
        distinct_all = True
        for L, T in pairs:
            basis, rows_j, bound = congruence_lattice(c, E, L, T)
            full &= len(basis) == L + 1
            if len(basis) == L + 1:
                index = abs(int(flint.fmpz_mat(basis).det()))
                full &= 0 < index <= 1 << bound
            distinct = len(set(ys[:t[L] + 1])) == t[L] + 1
            distinct_all &= distinct
            heights, values = [], []
            for a in basis:
                members &= all(sum(a[i] * c[L + j - i] for i in range(L + 1)) % (1 << (T - j + 1)) == 0
                               for j in rows_j)
                X = sum(a[i] * W[L - i] for i in range(L + 1))
                divisible &= X % (1 << T) == 0
                foreign |= sum(a[i] * Wm[L - i] for i in range(L + 1)) % (1 << T) != 0
                height = max(abs(z) for z in a)
                heights.append(height)
                values.append(X)
                if X and distinct:
                    floor &= N * (t[L] + 1) * 3 ** (L + 1) * height > 2 ** (T + L + 1)
            illustration[(x0, L, T)] = (sum(1 for X in values if X), len(basis))
        # containment of the exact kernel at T = L - s + E_(L-s)
        L = pairs[0][0]
        s = max(1, L // 10)
        T = L - s + E[L - s]
        exact, _ = kernel_lattice(dict(enumerate(c)), L, 2 * L - s)
        rows_j = [j for j in range(1, T + 1) if j - 1 + E[j - 1] < T]
        contains &= bool(exact) and all(
            sum(a[i] * c[L + j - i] for i in range(L + 1)) % (1 << (T - j + 1)) == 0
            for a in exact for j in rows_j)
    print("  congruence lattices: (seed bits, L, T) -> (nonzero X_L, rank) "
          + str({(x.bit_length(), L, T): v for (x, L, T), v in illustration.items()}))
    checker.check("congruence lattice: full rank, index at most 2^B(T), defining congruences hold",
                  full and members)
    checker.check("congruence lattice: 2^T divides X_L for every reduced vector", divisible)
    checker.check("congruence lattice: nonzero X_L with distinct orbit values obeys the floor at precision T",
                  floor)
    checker.check("congruence lattice: it contains the exact kernel at T = L - s + E_(L-s)", contains)
    checker.check("congruence mutation: the orbit values of seed x0 + 2 break the divisibility", foreign)
    big = max(pairs)
    checker.check(f"congruence lattice at (L, T) = {big}: one reduced vector of seed 27 has "
                  "X_L != 0, and every reduced vector of seed 3^251 does",
                  illustration[(27, *big)][0] == 1
                  and illustration[(3 ** 251, *big)][0] == big[0] + 1)


def leg_slack_one(checker, levels):
    count = 400
    rank_two, identity = True, True
    rows = {}
    for name, d_at in (("linear", lambda k: k + 4),
                       ("fluctuating", lambda k: k + 4 + k.bit_count() % 2)):
        odd = gap_one_odd_counts(d_at, count)
        c = word_series(odd, count)
        rows[name] = []
        for L in levels:
            M = 2 * L - 1
            basis, nullity = kernel_lattice(c, L, M)
            rank_two &= nullity == 2 and len(basis) == 2
            pairs = []
            for a in basis:
                identity &= all(sum(a[i] * c.get(n - i, 0) for i in range(L + 1)) == 0
                                for n in range(L + 1, M + 1))
                pairs.append(siegel_data(c, L, M, a)[:2])
            rank_two &= pairs[0][0] * pairs[1][1] != pairs[1][0] * pairs[0][1]
            e_left = sum(1 for o in odd if o <= L - 1)
            e_right = sum(1 for o in odd if o <= L)
            height = max(max(abs(z) for z in a) for a in basis)
            floor = Fraction(2 ** (2 * L + e_left), 3 ** (L + 1) * height * (L + e_right + 1))
            heights = [max(abs(z) for z in a).bit_length() for a in basis]
            rows[name].append((L, heights, e_left, floor))
        displayed = [(L, h, e, round(math.log2(f), 1)) for L, h, e, f in rows[name]]
        print(f"  slack one {name}: (L, height bits, E_(L-1), floor bits) {displayed}")
    checker.check("slack one: nullity two, kernel identity and rank-two evaluation at every level",
                  rank_two and identity)
    top = max(levels)
    if top >= 120:
        checker.check(f"slack one: the floor (1) is below 1 at L = {top} on both depth lists",
                      all(entry[-1][-1] < 1 for entry in rows.values()))
    else:
        checker.check(f"slack one: the floor (1) is below 1 at L = {top} on the fluctuating list",
                      rows["fluctuating"][-1][-1] < 1)


def word_carry(word):
    """The y=x+1 affine carry, with one for an odd shortcut step."""
    value = 0
    for j, letter in enumerate(word):
        value = 3 * value if letter else value + (1 << j)
    return value


def leg_predecessor_rearrangement(checker, word_limit, swap_limit):
    identity, injection, counts, screen = True, True, True, True
    swapped, swap_formula, swap_noninteger = 0, True, True
    mixed_collisions = 0
    for length in range(1, word_limit + 1):
        cells = {}
        by_odd = [0] * (length + 1)
        for word in product((0, 1), repeat=length):
            odd = sum(word)
            carry = word_carry(word)
            prefix_odd = 0
            zero_counts = []
            for letter in word:
                if letter:
                    prefix_odd += 1
                else:
                    zero_counts.append(prefix_odd)
            identity &= carry == sum((1 << (k + o)) * 3 ** (odd - o)
                                     for k, o in enumerate(zero_counts))
            if all(a or b for a, b in zip(word, word[1:])):
                key = odd, carry % 3**odd
                injection &= key not in cells
                cells[key] = carry, word
                by_odd[odd] += 1
        for odd, number in enumerate(by_odd):
            even = length - odd
            expected = math.comb(odd + 1, even) if even <= odd + 1 else 0
            counts &= number == expected
        # Test the proposed mixed-gap repair, without extrapolating the outcome.
        for word in product((0, 1), repeat=length):
            odd, carry = sum(word), word_carry(word)
            entry = cells.get((odd, carry % 3**odd))
            if entry is not None and word != entry[1]:
                mixed_collisions += 1
                screen &= carry < entry[0]
        if length > swap_limit:
            continue
        for word in product((0, 1), repeat=length):
            eligible = [j for j in range(length - 1) if word[j] != word[j + 1]]
            for mask in range(1, 1 << len(eligible)):
                sites = [j for k, j in enumerate(eligible) if (mask >> k) & 1]
                if any(b == a + 1 for a, b in zip(sites, sites[1:])):
                    continue
                other = list(word)
                predicted = Fraction(0)
                for j in sites:
                    sign = 1 if word[j] else -1
                    predicted += Fraction(sign * (1 << j), 3 ** (sum(word[:j]) + 1))
                    other[j], other[j + 1] = other[j + 1], other[j]
                actual = Fraction(word_carry(other) - word_carry(word), 3 ** sum(word))
                swap_formula &= actual == predicted
                swap_noninteger &= actual.denominator > 1
                swapped += 1
    w, v = (0, 1, 0, 1), (1, 1, 0, 0)
    x, z = 2, 3
    valid = True
    for a, b in zip(w, v):
        valid &= (x & 1) == a and (z & 1) == b
        x, z = step(x), step(z)
    print(f"  rearrangements: words through {word_limit}, {swapped} disjoint swap sets, "
          f"{mixed_collisions} mixed-gap collisions in gap-one cells")
    checker.check("rearrangements: the even-position formula reproduces every affine carry", identity)
    checker.check("rearrangements: gap-one carries are distinct modulo 3^O at fixed counts", injection)
    checker.check("rearrangements: gap-one word counts equal binomial(O+1,E)", counts)
    checker.check("rearrangements: disjoint swap displacements equal the signed rational sum",
                  swap_formula and swapped > 0)
    checker.check("rearrangements: every nonempty disjoint swap set has nonintegral displacement",
                  swap_noninteger)
    checker.check("rearrangements: the mixed-gap 2/3 seed pair reaches the common endpoint 2",
                  valid and x == z == 2 and word_carry(w) - word_carry(v) == 3**2)
    checker.check(f"rearrangements: no larger-carry competitor in gap-one cells through {word_limit}",
                  screen and mixed_collisions > 0)
    checker.check("rearrangement mutation: removing the gap-one hypothesis admits a residue collision",
                  word_carry(w) != word_carry(v)
                  and (word_carry(w) - word_carry(v)) % 3**2 == 0)


def pade_trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def pade_degree(pair):
    return max(len(pair[0]), len(pair[1])) - 1


def pade_combine(a, b, x, y):
    size = max(len(a), len(b))
    return pade_trim([(x * a[i] if i < len(a) else 0) + (y * b[i] if i < len(b) else 0)
                      for i in range(size)])


def pade_mul(a, b):
    out = [0] * max(0, len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return pade_trim(out)


def pade_det(p, q):
    return pade_combine(pade_mul(p[0], q[1]), pade_mul(q[0], p[1]), 1, -1)


def pade_discrepancy(pair, c, h):
    a, b = pair
    return (sum(v * c.get(h - i, 0) for i, v in enumerate(a) if i <= h)
            - (b[h] if h < len(b) else 0))


def minimal_pade_pairs(c, order, at_each=None):
    """The primitive pair recursion (P) through the given order.

    Checks at every order: approximation, monomial determinant, degree sum
    and leading-vector independence (the determinant has full degree).
    at_each(h, pairs, kappa) is called with the pair basis of S_h.
    """
    pairs = [([1], []), ([], [1])]
    ok = True
    for h in range(order):
        if at_each is not None:
            at_each(h, pairs, 1 if h == 0 else pade_det(*pairs)[-1])
        ds = [pade_discrepancy(p, c, h) for p in pairs]
        pivots = [i for i in range(2) if ds[i]]
        if not pivots:
            return None, False
        p = min(pivots, key=lambda i: (pade_degree(pairs[i]), i))
        j = 1 - p
        new = [pade_combine(pairs[j][k], pairs[p][k], ds[p], -ds[j]) for k in range(2)]
        content = 0
        for poly in new:
            for v in poly:
                content = math.gcd(content, abs(v))
        pairs[j] = tuple([v // content for v in poly] for poly in new)
        pairs[p] = tuple(([0] + poly if poly else []) for poly in pairs[p])
        det = pade_det(*pairs)
        ok &= len(det) == h + 2 and det[-1] != 0 and not any(det[:-1])
        ok &= sum(map(pade_degree, pairs)) == h + 1
        ok &= all(pade_discrepancy(pr, c, n) == 0 for pr in pairs for n in range(h + 1))
    return pairs, ok


def integral_kernel(rows, width_cols, weight_bits=300):
    """Integer basis of {x in Z^r : x . col = 0 for every column}.

    rows are r integer vectors; columns are the constraint values of each row.
    The zero rows of the reduced embedding span the whole integer kernel when
    the constraint parts of the other rows are independent; that is checked.
    """
    import flint
    weight = 1 << weight_bits
    r = len(rows)
    embed = flint.fmpz_mat([[weight * v for v in width_cols[i]] + [int(j == i) for j in range(r)]
                            for i in range(r)])
    reduced, transform = embed.lll(transform=True)
    exact = transform * embed == reduced and abs(int(transform.det())) == 1
    w = len(width_cols[0])
    out = reduced.tolist()
    zero = [[int(x) for x in row[w:]] for row in out if all(int(x) == 0 for x in row[:w])]
    rest = [[int(x) for x in row[:w]] for row in out if any(int(x) != 0 for x in row[:w])]
    exact &= not rest or flint.fmpz_mat(rest).rank() == len(rest)
    return zero, exact


def gram_det(vectors):
    import flint
    m = flint.fmpz_mat(vectors)
    return int((m * m.transpose()).det())


def leg_minimal_pade(checker):
    import flint
    q0 = Fraction(2, 3)
    count = 400
    lists = (("linear", lambda k: k + 4),
             ("fluctuating", lambda k: k + 4 + k.bit_count() % 2),
             ("periodic depth 3", lambda k: 3))
    structure, admitted_ok, raw_fail, periodic_ok = True, True, True, True
    table = []
    for name, d_at in lists:
        c = word_series(gap_one_odd_counts(d_at, count), count)
        for L in (40, 80):
            M = 2 * L - L // 10
            pairs, ok = minimal_pade_pairs(c, M + 1)
            structure &= ok
            degrees = [pade_degree(p) for p in pairs]
            heights = [max(map(abs, p[0])) for p in pairs]
            admitted = max(degrees) <= L
            affordable = all(3 ** L * h <= 1 << (37 * L // 20) for h in heights)
            table.append((name, L, degrees, [h.bit_length() for h in heights], admitted, affordable))
            if name == "periodic depth 3":
                periodic_ok &= not admitted and affordable
            else:
                admitted_ok &= admitted
                raw_fail &= not affordable
    print("  minimal pairs (list, L, degrees, A-height bits, admitted, affordable):")
    for row in table:
        print(f"    {row}")
    checker.check("minimal pairs: approximation order, monomial determinant and degree sum at every order",
                  structure)
    checker.check("minimal pairs: both pairs are admitted at L = 40, 80 on the two nonperiodic lists",
                  admitted_ok)
    checker.check("minimal pairs: the raw primitive pair exceeds 3^L H <= 2^(37L/20) on both nonperiodic lists",
                  raw_fail)
    checker.check("minimal pairs control: periodic depth 3 is affordable but not admitted", periodic_ok)

    # every-order witness and the Cramer identity, linear list through order 77
    c = word_series(gap_one_odd_counts(lambda k: k + 4, count), count)
    seeds = (Fraction(2), Fraction(7), Fraction(-8, 11), Fraction(5, 3))
    witness, cramer = True, True

    def at_each(h, prs, kappa):
        nonlocal witness, cramer
        if h == 0:
            return
        ev = [(poly_at(a, q0), poly_at(b, q0)) for a, b in prs]
        for n in seeds:
            phi = [n * al + be for al, be in ev]
            witness &= phi[0] != 0 or phi[1] != 0
            cramer &= kappa * q0 ** h == ev[0][0] * phi[1] - ev[1][0] * phi[0]

    _, ok = minimal_pade_pairs(c, 77, at_each)
    checker.check("every-order witness: the two minimal pairs never both vanish at the test seeds, h < 77",
                  ok and witness)
    checker.check("Cramer identity: kappa_h q0^h = A_1(q0) phi(P_2) - A_2(q0) phi(P_1), h < 77", cramer)

    # structure of the kernel at L = 40 on the linear and fluctuating lists
    shifts_ok, saturation_ok, zero_ok, height_ok, evaluation_ok = True, True, True, True, True
    report = []
    for name, d_at in lists[:2]:
        c = word_series(gap_one_odd_counts(d_at, count), count)
        L, M = 40, 76
        pairs, _ = minimal_pade_pairs(c, M + 1)
        kappa = pade_det(*pairs)[-1]
        shifted = []
        for a, b in pairs:
            for j in range(L - pade_degree((a, b)) + 1):
                row = [0] * j + a
                shifted.append(row + [0] * (L + 1 - len(row)))
        identity_rows = [[int(i == j) for j in range(L + 1)] for i in range(L + 1)]
        cons = [[c.get(n - i, 0) for n in range(L + 1, M + 1)] for i in range(L + 1)]
        kernel, exact = integral_kernel(identity_rows, cons)
        shifts_ok &= exact and len(kernel) == len(shifted) == 2 * L - M + 1
        shifts_ok &= all(sum(r[i] * c.get(n - i, 0) for i in range(L + 1)) == 0
                         for r in shifted for n in range(L + 1, M + 1))
        S = flint.fmpz_mat(shifted)
        gram = flint.fmpq_mat(S * S.transpose())
        for v in kernel:
            target = flint.fmpz_mat([[kappa * x for x in v]])
            sol = gram.solve(flint.fmpq_mat(S * target.transpose()))
            coords = [sol[i, 0] for i in range(sol.nrows())]
            saturation_ok &= all(z.q == 1 for z in coords)
            back = flint.fmpz_mat([[int(z.p) for z in coords]]) * S
            saturation_ok &= back == target
        index_sq = Fraction(gram_det(shifted), gram_det(kernel))
        index = math.isqrt(index_sq.numerator)
        saturation_ok &= index_sq.denominator == 1 and index * index == index_sq.numerator
        # evaluations of the kernel basis, then its zero-evaluation sublattice
        evals = []
        for v in kernel:
            alpha, beta, _ = siegel_data(c, L, M, v)
            evals.append([int(3 ** L * alpha), int(3 ** L * beta)])
        evaluation_ok &= flint.fmpz_mat(evals).rank() == 2
        coeffs, exact = integral_kernel(kernel, evals)
        zero_direct = [[sum(x * v[i] for x, v in zip(co, kernel)) for i in range(L + 1)]
                       for co in coeffs]
        lower, exact2 = integral_kernel(identity_rows[:L],
                                        [[c.get(n - i, 0) for n in range(L, M + 1)] for i in range(L)])
        times = [pade_combine([0] + cc, cc + [0], 3, -2) for cc in lower]
        times = [t + [0] * (L + 1 - len(t)) for t in times]
        zero_ok &= exact and exact2 and len(zero_direct) == len(times) == len(kernel) - 2
        zero_ok &= all(siegel_data(c, L, M, t)[:2] == (0, 0) for t in times)
        zero_ok &= gram_det(zero_direct) == gram_det(times)
        for cc, t in zip(lower, times):
            height_ok &= max(map(abs, cc)) < max(map(abs, t)) <= 5 * max(map(abs, cc))
        report.append((name, kappa, index, [p for p, _ in flint.fmpz(index).factor()],
                       [max(map(abs, v)).bit_length() for v in kernel]))
    print(f"  kernel at L = 40 (list, kappa, [Lambda:P], primes, saturated height bits): {report}")
    checker.check("shift span: the shifted pairs solve the window and have the kernel's rank", shifts_ok)
    checker.check("saturation: kappa Lambda_L lies in the shift lattice; the index is a square integer",
                  saturation_ok)
    checker.check("evaluation: the kernel's evaluation image has rank two at L = 40", evaluation_ok)
    checker.check("zero evaluation: Z_L = (3q-2) Lambda(L-1, M) as lattices, at L = 40", zero_ok)
    checker.check("zero evaluation: H(C) < H((3q-2)C) <= 5H(C) on the basis of Lambda(L-1, M)",
                  height_ok)
    checker.check("saturation at L = 40, linear: [Lambda_L : P_L] = 96100 = 2^2 5^2 31^2",
                  report[0][2] == 96100)
    odd_square = True
    for name, kappa, index, _, _ in report:
        odd = abs(kappa)
        while odd % 2 == 0:
            odd //= 2
        odd_square &= index == 4 * odd * odd
    checker.check("saturation at L = 40: the index is 4 times the square of the odd part of kappa",
                  odd_square)

    # local saturation: at every odd prime of kappa the minimal pair is collinear modulo p
    collinear, small, boxed, simple = True, True, True, True
    local = []
    for name, d_at in lists[:2]:
        c = word_series(gap_one_odd_counts(d_at, count), count)
        for L in (40, 80):
            M = 2 * L - L // 10
            pairs, _ = minimal_pade_pairs(c, M + 1)
            p1, p2 = sorted(pairs, key=pade_degree)
            d1, d2 = pade_degree(p1), pade_degree(p2)
            kappa = pade_det(p1, p2)[-1]
            for prime, power in flint.fmpz(abs(kappa)).factor():
                prime = int(prime)
                if prime == 2:
                    continue
                simple &= int(power) == 1
                red = [flint.nmod_poly([x % prime for x in poly] or [0], prime)
                       for poly in (p1[0], p1[1], p2[0], p2[1])]
                common = red[0].gcd(red[2])
                hbar, gbar = red[0] // common, red[2] // common
                collinear &= hbar * red[3] == gbar * red[1]
                small &= gbar.degree() <= 1 and hbar.degree() <= 1
                relations = min(L - d1 - gbar.degree(), L - d2 - hbar.degree()) + 1
                boxed &= relations >= 1
                local.append((name, L, prime.bit_length(), gbar.degree(), hbar.degree(), relations))
    print(f"  odd primes of kappa (list, L, prime bits, deg g, deg h, relations in box): {local}")
    checker.check("local saturation: the minimal pair is collinear modulo every odd prime of kappa",
                  collinear)
    checker.check("local saturation: the collinearity multipliers have degree at most one", small)
    checker.check("local saturation: every odd prime of kappa has a relation inside the shift box",
                  boxed)
    checker.check("local saturation: the odd primes of kappa are simple on the four controls", simple)

    # an exploratory comparison found after observation: saturated heights and v2(kappa)
    tracked = True
    tracking = []
    for name, d_at in lists[:2]:
        c = word_series(gap_one_odd_counts(d_at, count), count)
        for L in (30, 40, 50, 60, 80, 100):
            M = 2 * L - L // 10
            pairs, _ = minimal_pade_pairs(c, M + 1)
            kappa = abs(pade_det(*pairs)[-1])
            v2k = (kappa & -kappa).bit_length() - 1
            identity_rows = [[int(i == j) for j in range(L + 1)] for i in range(L + 1)]
            cons = [[c.get(n - i, 0) for n in range(L + 1, M + 1)] for i in range(L + 1)]
            kernel, exact = integral_kernel(identity_rows, cons)
            top = max(max(map(abs, v)) for v in kernel).bit_length()
            e_m = sum(1 for n in range(M + 1) if c.get(n, 0))
            tracked &= exact and top <= v2k and abs(v2k - e_m) <= 4
            tracking.append((name, L, top, v2k, e_m))
    print(f"  (list, L, largest saturated height bits, v2(kappa), E_M): {tracking}")
    checker.check("tracking: saturated heights have at most v2(kappa) bits and |v2(kappa) - E_M| <= 4",
                  tracked)


def determinantal_content(matrix):
    """Gcd of maximal minors of a full-row-rank matrix, with HNF checks."""
    import flint
    transposed = matrix.transpose()
    hnf, transform = transposed.hnf(transform=True)
    exact = transform * transposed == hnf and abs(int(transform.det())) == 1
    nonzero = [row for row in hnf.tolist() if any(row)]
    if len(nonzero) != matrix.nrows():
        raise RuntimeError("determinantal content requires full row rank")
    return abs(int(flint.fmpz_mat(nonzero).det())), exact


def leg_recurrence_gluing(checker):
    """Two existing word matrices and fixed local recurrences on seed 27.

    No height law or divergent-side conclusion is tested. All matrices
    and witnesses are constructed from these exact in-tree inputs.
    """
    import flint
    contents_ok, grams_ok, separated, inside_ok = True, True, True, True
    endpoint_ok, endpoint_boundary = True, False
    report = []
    for name, d_at, expected in (("linear", lambda k: k + 4, 158),
                                 ("fluctuating", lambda k: k + 4 + k.bit_count() % 2, 148)):
        c = word_series(gap_one_odd_counts(d_at, 100), 100)
        L, M = 40, 76
        T = flint.fmpz_mat([[c.get(n - i, 0) for i in range(L + 1)]
                            for n in range(L + 1, M + 1)])
        content_t, exact_t = determinantal_content(T)
        pairs, exact_pair = minimal_pade_pairs(c, M + 1)
        if pairs is None:
            raise RuntimeError("minimal pair unavailable")
        shifted = []
        for a, b in pairs:
            for j in range(L - pade_degree((a, b)) + 1):
                row = [0] * j + a
                shifted.append(row + [0] * (L + 1 - len(row)))
        S = flint.fmpz_mat(shifted)
        content_s, exact_s = determinantal_content(S)
        identity = [[int(i == j) for j in range(L + 1)] for i in range(L + 1)]
        constraints = [[c.get(n - i, 0) for n in range(L + 1, M + 1)]
                       for i in range(L + 1)]
        kernel, exact_kernel = integral_kernel(identity, constraints)
        contents_ok &= (exact_t and exact_s and exact_pair and exact_kernel
                        and content_t == 1 << expected)
        gram_t = int((T * T.transpose()).det())
        gram_k = gram_det(kernel)
        gram_s = gram_det(shifted)
        grams_ok &= gram_t == content_t ** 2 * gram_k
        grams_ok &= gram_s == content_s ** 2 * gram_k
        kappa = abs(pade_det(*pairs)[-1])
        odd_k = kappa >> v2_int(kappa)
        separated &= content_t >> v2_int(content_t) == 1 and odd_k > 1
        separated &= content_s == 4 * odd_k ** 2
        reduced, transform = S.lll(transform=True)
        exact_reduction = transform * S == reduced and abs(int(transform.det())) == 1
        heights = [max(abs(int(x)) for x in row) for row in reduced.tolist()]
        if name == "linear":
            inside_ok &= exact_reduction and all(3 ** L * h <= 1 << 74 for h in heights)
            evals = [siegel_data(c, L, M, [int(x) for x in row])[:2]
                     for row in reduced.tolist()]
            inside_ok &= any(a * d != b * e for a, b in evals for e, d in evals)

        G, total = [], 1
        for n in range(M + 2):
            total += c.get(n, 0)
            G.append(total)
        endpoint_ok &= all(g > 0 and g & (g - 1) == 0 for g in G)
        for a in kernel:
            z = [sum(a[i] * G[n - i] for i in range(L + 1))
                 for n in range(L, M + 2)]
            b = [sum(a[i] * c.get(n - i, 0) for i in range(n + 1))
                 for n in range(L + 1)]
            height = max(map(abs, a))
            endpoint_ok &= all(v == z[0] for v in z[:-1])
            endpoint_ok &= z[0] == sum(a) + sum(b)
            endpoint_ok &= z[0] % G[M - L] == 0
            endpoint_ok &= abs(z[0]) <= (L + 1) * height * G[L]
            endpoint_ok &= G[M - L] <= G[L]
            endpoint_boundary |= z[-1] != z[0]
        report.append((name, expected, kappa, content_s, heights))
    print("  constraint/shift contents (word, v2(D_T), kappa, D_S, shift-reduced heights):", report)
    checker.check("contents: exact unimodular HNF gives D_T = 2^158 and 2^148", contents_ok)
    checker.check("contents: kernel and shift Gram determinants obey the two content formulas", grams_ok)
    checker.check("content mutation: odd pair/shift content is not odd Toeplitz-minor content", separated)
    checker.check("linear L=40: the unsaturated shift lattice already has affordable rank-two evaluation",
                  inside_ok)
    checker.check("second endpoint: constant A*G, evaluation at one, divisibility and size", endpoint_ok)
    checker.check("second endpoint mutation: constancy fails beyond the constrained window", endpoint_boundary)

    # Retained exact witnesses; their discovery search is not rerun.
    a = [-1680, 17705, -69686, 24248, 3884, 90328, 73712, -298840,
         137632, 263040, -614592, 1375744, -436736, 1280608, -2247936,
         5037440, -10781568, 9617792, 7937536, -18184448, -9966592]
    b = [-36839, 14842, -134827, 546146, 341492, 1300108, -241960,
         1098976, -5637032, -17283680, 86784, -1497024, -3302112,
         45195008, -6990880, -7059968, -49422208, 70722432, -111292544,
         570180608, 234069760, -424365056]
    _, E, Y, _, _ = odd_step_data(27, 41)
    W = [(1 << e) * y // 2 for e, y in zip(E, Y)]
    def recurrence(poly, n):
        return sum(coefficient * W[n - i] for i, coefficient in enumerate(poly))
    pa, pb = flint.fmpq_poly(a), flint.fmpq_poly(b)
    gcd, u, v = pa.xgcd(pb)
    checker.check("gluing control: two exact recurrences on the positive orbit of 27",
                  all(w > 0 for w in W)
                  and all(recurrence(a, n) == 0 for n in range(20, 39))
                  and all(recurrence(b, n) == 0 for n in range(21, 41)))
    checker.check("gluing control: coprime polynomials with Bezout degrees 20 and 19",
                  gcd == 1 and u * pa + v * pb == 1
                  and (pa.degree(), pb.degree(), u.degree(), v.degree()) == (20, 21, 20, 19))
    checker.check("gluing mutation: extending the first recurrence to 39 is false",
                  recurrence(a, 39) == -98506932224)
    checker.check("gluing control: the elimination interval is empty, starting at 40 and ending at 38",
                  max(20 + u.degree(), 21 + v.degree()) == 40
                  and min(38, 40) == 38)


def lcg_tending_word(blocks):
    """Formal block words 1^d 0 w with deterministic windows.

    Block j has a run of d_j odd steps, then a window of tau_j = 4 + j
    letters that starts with an even step, ends with one and has no odd
    run longer than three; d_(j+1) = ceil((2 tau_j + V_j)/3) with
    V_j = 2 + isqrt(j), so 3 d_(j+1) - 2 tau_j >= V_j. The window bits
    come from a fixed linear congruential generator. No realizer or pd
    structure beyond these block inequalities is asserted.
    """
    state, word, records, delta = 1, [], [], 6
    for j in range(1, blocks + 1):
        bound, tau = 2 + math.isqrt(j), 4 + j
        word.extend([1] * delta)
        window, run = [0], 0
        while len(window) < tau:
            state = (1103515245 * state + 12345) % (1 << 31)
            bit = (state >> 16) & 1 if run < 3 else 0
            run = run + 1 if bit else 0
            window.append(bit)
        window[-1] = 0
        word.extend(window)
        following = -(-(2 * tau + bound) // 3)
        records.append((delta, tau, following, bound))
        delta = following
    return word, records


def word_coefficients(word, count):
    """c_n and E_n for n < count; E_n counts even steps before odd step n."""
    c, E, odds, evens = [0] * count, [], 0, 0
    for letter in word:
        if letter:
            if odds < count:
                E.append(evens)
            odds += 1
            if odds >= count:
                break
        elif odds < count:
            c[odds] += 1 << evens
            evens += 1
    if len(E) < count:
        raise RuntimeError("word too short for the requested coefficients")
    return c, E


def quadratic_rows(c, L, K):
    """Unknown-indexed columns of the constraints [A f^2 + B f]_n, L < n <= L+K."""
    M = L + K
    c2 = [sum(c[i] * c[m - i] for i in range(m + 1)) for m in range(len(c))]
    rows = []
    for series in (c2, c):
        for i in range(L + 1):
            rows.append([series[n - i] for n in range(L + 1, M + 1)])
    return rows, c2


def quadratic_kernel(c, L, K):
    import flint
    rows, c2 = quadratic_rows(c, L, K)
    bits = 64 + 2 * max(x.bit_length() for r in rows for x in r)
    basis, exact = integral_kernel(rows, rows, weight_bits=bits)
    rank_t = int(flint.fmpz_mat(rows).rank())
    exact &= len(basis) == 2 * (L + 1) - rank_t
    exact &= all(sum(v[i] * rows[i][j] for i in range(len(v))) == 0
                 for v in basis for j in range(K))
    return basis, rows, c2, exact


def tail_valuation(E, K):
    """beta = min(E_K, E_(a-1) + E_(K-a) for 1 <= a <= K).

    Every nonzero c_m or [f^2]_m with m > K has 2-adic valuation at least beta.
    """
    return min([E[K]] + [E[a - 1] + E[K - a] for a in range(1, K + 1)])


def evaluation_triple(v, c, c2, L):
    a, b = v[:L + 1], v[L + 1:]
    cp = [-sum(a[i] * c2[n - i] + b[i] * c[n - i] for i in range(n + 1)) for n in range(L + 1)]
    scale = lambda p: sum(x * 2 ** i * 3 ** (L - i) for i, x in enumerate(p))
    return scale(a), scale(b), scale(cp)


def in_cone(t):
    if t == (0, 0, 0):
        return False
    return (t[0] >= 0 and t[1] <= 0 and t[2] >= 0) or (t[0] <= 0 and t[1] >= 0 and t[2] <= 0)


def row_content_sum(rows, K):
    """Integer upper bound for sum_n (log2 ||r_n||_1 - v_n) over nonzero rows."""
    total = 0
    for j in range(K):
        column = [r[j] for r in rows if r[j]]
        if column:
            total += sum(abs(x) for x in column).bit_length() - min(v2_int(x) for x in column)
    return total


def leg_quadratic_certificate(checker, levels):
    """Quadratic certificates with L+1 constraints: covolume, controls, realizers.

    Formal words are lattice controls only. Actual orbits test the exact
    certificate congruence, its size bound and the realizer hyperplane.
    """
    import flint
    words = {"dense": gap_one_density_word(30)[0], "lcg": lcg_tending_word(40)[0]}
    _, records = lcg_tending_word(40)
    checker.check("lcg control: every block has 3 d' - 2 tau >= V_j, and V_j grows",
                  all(3 * nxt - 2 * tau >= bound for _, tau, nxt, bound in records)
                  and records[-1][3] > records[0][3])
    cov_ok, regular_ok, afford_ok, rank_ok, cone_ok, level_ok = True, True, True, True, True, True
    report = []
    for name, word in words.items():
        for L in levels:
            K, M = L + 1, 2 * L + 1
            c, E = word_coefficients(word, M + L + 2)
            basis, rows, c2, exact = quadratic_kernel(c, L, K)
            k = len(basis)
            gram = gram_det(basis)
            content = row_content_sum(rows, K)
            beta = tail_valuation(E, K)
            cov_ok &= exact and k >= L + 1 and 0 < gram <= 1 << (2 * content)
            # Corollary Q3's exact intermediate inequalities, kappa = E_M / M.
            kappa = Fraction(E[M], M)
            delta = max(abs(E[j] - kappa * j) for j in range(M + 1))
            for n in range(L + 1, M + 1):
                column = [r[n - L - 1] for r in rows]
                norm1 = sum(abs(x) for x in column)
                sigma = max(E[a] + E[n - a] for a in range(n + 1))
                vmin = min(v2_int(x) for x in column if x)
                regular_ok &= norm1 <= (1 << E[n]) + (n + 1) * (1 << sigma)
                regular_ok &= sigma - E[n] <= 3 * delta
                regular_ok &= vmin >= E[n - L - 1] - 2 * kappa - 3 * delta
            regular_ok &= beta >= kappa * L - 2 * delta
            # N-free budget: 6 * 3^L * H < 2^(2L+2+beta).
            heights = [max(abs(x) for x in v) for v in basis]
            budget = 2 * L + 2 + beta - math.log2(6 * 3 ** L)
            afford_ok &= all(6 * 3 ** L * h < 1 << (2 * L + 2 + beta) for h in heights)
            triples = [evaluation_triple(v, c, c2, L) for v in basis]
            rank_ok &= int(flint.fmpz_mat([list(t) for t in triples]).rank()) == 3
            pairs = [triples[i] for i in range(k)]
            pairs += [tuple(x + s * y for x, y in zip(triples[i], triples[j]))
                      for i in range(k) for j in range(i + 1, k) for s in (1, -1)
                      if 6 * 3 ** L * (heights[i] + heights[j]) < 1 << (2 * L + 2 + beta)]
            cone_ok &= any(in_cone(t) for t in pairs)
            if L == levels[-1]:
                # content / k < 2L + 2 + beta - log2(6 * 3^L), as integers.
                level_ok &= (1 << content) * (6 * 3 ** L) ** k < 1 << (k * (2 * L + 2 + beta))
            report.append((name, L, k, round(math.log2(gram) / (2 * k), 1), round(content / k, 1),
                           round(budget, 1), round(math.log2(max(heights)), 1),
                           round(math.log2(min(heights)), 1), float(round(delta, 1))))
    print("  (word, L, rank, log2 covolume/rank, row-content bound/rank, N-free budget,"
          " log2 max/min LLL height, Delta):", report)
    checker.check("Theorem Q2 bound: exact kernels at K = L+1 and covolume <= 2^(row-content sum)", cov_ok)
    checker.check("Corollary Q3: row norms, row valuations and tail valuation obey the stated bounds",
                  regular_ok)
    checker.check("finite screen: every LLL basis row of both controls lies below the N-free budget",
                  afford_ok)
    checker.check("finite screen: the affordable evaluation triples have rank three", rank_ok)
    checker.check("finite screen: an affordable row or two-row sum meets the sign cone", cone_ok)
    checker.check("Theorem Q2 at the top level: row-content bound per rank below the N-free budget",
                  level_ok)

    # The planning parameter and the linear certificate on the dense control at L = 20.
    L = 20
    c, E = word_coefficients(words["dense"], 3 * L + 4)
    K = 2 * L - L // 10
    basis, _, c2, exact = quadratic_kernel(c, L, K)
    beta = tail_valuation(E, K)
    gram, k = gram_det(basis), len(basis)
    per_rank = math.log2(gram) / (2 * k)
    # covolume per rank above L + K + 1 + beta - log2(6 * 3^L), as integers.
    plan_ok = exact and gram * (6 * 3 ** L) ** (2 * k) > 1 << (2 * k * (L + K + 1 + beta))
    linear_ok, linear_report = True, []
    for K in (10, 12, 14, 16, 18):
        M = L + K
        identity = [[int(i == j) for j in range(L + 1)] for i in range(L + 1)]
        constraints = [[c[n - i] for n in range(L + 1, M + 1)] for i in range(L + 1)]
        kernel, exact_k = integral_kernel(identity, constraints)
        gram, rank = gram_det(kernel), len(kernel)
        per = math.log2(gram) / (2 * rank)
        floor = M + 1 + E[K] - (L + 1) * math.log2(3)
        # per > floor, as integers: gram * 3^(2 rank (L+1)) > 2^(2 rank (M+1+E_K)).
        linear_ok &= (exact_k and rank == L + 1 - K
                      and gram * 3 ** (2 * rank * (L + 1)) > 1 << (2 * rank * (M + 1 + E[K])))
        linear_report.append((K, round(per, 1), round(floor, 1)))
    print(f"  dense control at L = 20: planning K = 38 covolume/rank {per_rank:.1f};"
          f" linear (K, covolume/rank, budget): {linear_report}")
    checker.check("contrast: at K = 2L - floor(L/10) the quadratic covolume per rank exceeds the budget",
                  plan_ok)
    checker.check("contrast: the linear kernel's covolume per rank exceeds its budget at every tested K",
                  linear_ok)

    # Actual orbits: certificate congruence, exact size budget and realizer hyperplane.
    congruence_ok, flat_ok, mutation_ok, control_report = True, True, False, []
    for x0, L in ((27, 45), (31, 45), (27, 50)):
        K, M = L + 1, 2 * L + 1
        c, E, Y, t, ys = odd_step_data(x0, M + L + 2)
        c = c[:M + L + 2]
        N = x0 + 1
        basis, rows, c2, exact = quadratic_kernel(c, L, K)
        beta = tail_valuation(E, K)
        S = sum(Fraction(c[n] * 2 ** n, 3 ** n) for n in range(L + 1))
        size = 3 ** (L + 1) * ((N + S) ** 2 + N + S)
        triples = [evaluation_triple(v, c, c2, L) for v in basis]
        heights = [max(abs(x) for x in v) for v in basis]
        values = [N * N * a - N * b + g for a, b, g in triples]
        congruence_ok &= exact and all(v % (1 << (M + 1 + beta)) == 0 for v in values)
        affordable = [i for i, h in enumerate(heights) if h * size < 1 << (M + 1 + beta)]
        flat_ok &= all(values[i] == 0 for i in affordable)
        aff_rank = int(flint.fmpz_mat([list(triples[i]) for i in affordable]).rank()) if affordable else 0
        flat_ok &= aff_rank <= 2 and not any(in_cone(triples[i]) for i in affordable)
        shifted = [(N + 2) ** 2 * a - (N + 2) * b + g for a, b, g in triples]
        mutation_ok |= any(v % (1 << (M + 1 + beta)) for v in shifted)
        control_report.append((x0, L, len(basis), len(affordable), aff_rank,
                               round(math.log2(max(heights)), 1), round(math.log2(min(heights)), 1)))
    print("  realizer controls (seed, L, rank, affordable rows, their evaluation rank,"
          " log2 max/min height):", control_report)
    checker.check("Lemma Q1: 2^(M+1+beta) divides every basis certificate on the actual orbits",
                  congruence_ok)
    checker.check("Proposition Q4: affordable rows satisfy the realizer relation, rank <= 2, no cone row",
                  flat_ok)
    checker.check("Lemma Q1 mutation: seed N + 2 breaks the congruence on some basis row", mutation_ok)

    # Proposition Q4(2): the evaluation kernel is (3q - 2) Lambda(L-1, K+1).
    L, K = 20, 21
    c, _ = word_coefficients(words["dense"], 2 * L + 2 + L + 2)
    basis, rows, c2, exact = quadratic_kernel(c, L, K)
    inner, _, _, exact_inner = quadratic_kernel(c, L - 1, K + 1)
    triples = [evaluation_triple(v, c, c2, L) for v in basis]
    ev_rank = int(flint.fmpz_mat([list(t) for t in triples]).rank())
    lifted_ok = True
    for v in inner:
        a, b = v[:L], v[L:]
        lift = ([3 * (a[i - 1] if i else 0) - 2 * (a[i] if i < L else 0) for i in range(L + 1)]
                + [3 * (b[i - 1] if i else 0) - 2 * (b[i] if i < L else 0) for i in range(L + 1)])
        lifted_ok &= all(sum(lift[i] * rows[i][j] for i in range(len(lift))) == 0 for j in range(K))
        lifted_ok &= evaluation_triple(lift, c, c2, L) == (0, 0, 0)
        lifted_ok &= max(map(abs, v)) < max(map(abs, lift))
    checker.check("Proposition Q4(2): (3q-2) Lambda(L-1, K+1) lies in the evaluation kernel, with"
                  " rank difference equal to the evaluation rank and strictly cheaper exact division",
                  exact and exact_inner and lifted_ok and ev_rank == len(basis) - len(inner) == 3)

    # The word transport f = f_(<=j) + 2^(E_j) q^j f^(j) on the orbit of 27.
    c, E, Y, t, _ = odd_step_data(27, 30)
    transport_ok = True
    for j in (3, 7, 12):
        cs, Es, _, _, _ = odd_step_data(Y[j] - 1, 30 - j)
        transport_ok &= all(cs[n] << E[j] == c[n + j] for n in range(1, 30 - j)) and cs[0] == 0
        transport_ok &= (28 + sum(Fraction(c[n] * 2 ** n, 3 ** n) for n in range(j + 1))
                         == Fraction(2 ** t[j] * Y[j], 3 ** j))
    checker.check("transport: the suffix series is 2^(-E_j) q^(-j) (f - f_(<=j)), and (2/3, -28)"
                  " maps to (2/3, -Y_j)", transport_ok)


def quadratic_schedules():
    """Finite mandatory schedule types; each last run includes its even exit."""
    stairs = [3]
    for _ in range(8):
        stairs.append((3 ** stairs[-1]).bit_length())
    return {
        "backward": (list(range(1, 35)), [2 * i for i in range(1, 35)]),
        "forward": ([i if i % 2 else 1 for i in range(1, 50)], [1] * 49),
        "escape": (list(range(2, 36)), [1] * 34),
        "staircase": (stairs, [1] * len(stairs)),
    }


def specialization_columns(c, c2, L, K):
    """Unknown-indexed constraints on U,B for A=(2-3q)U."""
    return ([[2 * c2[n - i] - 3 * c2[n - i - 1]
              for n in range(L + 1, L + K + 1)] for i in range(L)]
            + [[c[n - i] for n in range(L + 1, L + K + 1)] for i in range(L + 1)])


def leg_quadratic_specialization(checker):
    """Exact retained witnesses for the timing ceiling and failed selectors.

    Replays finite prefixes, not their convergent continuations. No optimization
    solver is needed: the sign obstructions are strictly positive dual products.
    """
    import flint

    schedules = quadratic_schedules()
    asset = Path(__file__).with_name("assets") / "quadratic_schedule_witnesses.json"
    witnesses = json.loads(asset.read_text())["witnesses"]
    coverage = [(row["schedule"], row["L"]) for row in witnesses]
    checker.check("finite floor asset: exactly the four schedules at L=20,40",
                  len(coverage) == 8
                  and set(coverage) == {(name, L) for name in schedules for L in (20, 40)})
    prefix_ok, history_ok, kernel_ok, floor_ok, arrival_ok, mutation_ok = True, True, True, True, True, False
    inputs = {}
    seed_bits = {"backward": 1785, "forward": 695, "escape": 663, "staircase": 369}
    for name, (ds, gs) in schedules.items():
        word, starts = [], []
        for d, g in zip(ds, gs):
            starts.append(len(word))
            word.extend([1] * d + [0] * g)
        modulus = 1 << len(word)
        N = (-word_carry(word) * pow(3 ** sum(word), -1, modulus)) % modulus
        x = N - 1
        depths_at_start = {}
        for t, letter in enumerate(word):
            prefix_ok &= x > 0 and x % 2 == letter
            if t in starts:
                depths_at_start[t] = depth(x)
            x = step(x)
        prefix_ok &= N.bit_length() == seed_bits[name]
        prefix_ok &= [depths_at_start[t] for t in starts] == ds
        hist = {t: (d, q) for t, d, q in word_pd_history(word)}
        if name == "backward":
            history_ok &= all(hist[t] == (d, 0) for t, d in zip(starts[2:-1], ds[2:-1]))
        elif name == "forward":
            history_ok &= all(starts[i] not in hist for i in range(1, len(starts), 2))
            history_ok &= all(hist[starts[i]] == (ds[i], 3 * ds[i])
                              for i in range(0, len(starts) - 1, 2))
        elif name == "escape":
            history_ok &= all(hist[t] == (d, 3 * d + 1) for t, d in zip(starts[:-1], ds[:-1]))
        else:
            history_ok &= all(hist[starts[i]] == (ds[i], 3 * ds[i + 1] - 2)
                              for i in range(len(starts) - 1))
        inputs[name] = word, N
    checker.check("four schedules: exact positive prefix realizers, every parity and anchor depth", prefix_ok)
    checker.check("formal zero-tail controls: backward zero clearance, forward shallow non-pd anchors,"
                  " escape and staircase clearances", history_ok)
    report = []
    for row in witnesses:
        name, L = row["schedule"], row["L"]
        word, N = inputs[name]
        K, M = L + 1, 2 * L + 1
        c, E = word_coefficients(word, M + 2)
        cols, c2 = quadratic_rows(c, L, K)
        v = row["A"] + row["B"]
        kernel_ok &= len(row["A"]) == len(row["B"]) == L + 1
        kernel_ok &= all(sum(v[i] * cols[i][j] for i in range(len(v))) == 0 for j in range(K))
        a, b, g = evaluation_triple(v, c, c2, L)
        if a <= 0 and b >= 0 and g <= 0:
            a, b, g = -a, -b, -g
        b = -b
        p = M + 1 + tail_valuation(E, K)
        target = 1 << p
        value = a * N * N + b * N + g
        kernel_ok &= a > 0 and b >= 0 and g >= 0 and value % target == 0
        H = max(map(abs, v))
        S = sum(Fraction(c[n] * 2 ** n, 3 ** n) for n in range(L + 1))
        kernel_ok &= value < 3 ** (L + 1) * H * ((N + S) ** 2 + N + S)
        psi = row["N_floor"]
        root = math.isqrt(target)
        ceiling = root + (root * root < target)
        floor_ok &= 1 < psi <= min(N, ceiling)
        floor_ok &= a * (psi - 1) ** 2 + b * (psi - 1) + g < target <= a * psi ** 2 + b * psi + g
        horizon = M + E[M]
        scale = (psi - 1).bit_length() - 1
        arrival, numerator = None, 1
        for t in range(horizon + 1):
            if numerator >= 1 << (t + scale):
                arrival = t
                break
            if word[t]:
                numerator *= 3
        arrival_ok &= (horizon, scale, arrival) == (row["horizon"], row["scale"], row["first_height_arrival"])
        mutation_ok |= (a * (N + 2) ** 2 + b * (N + 2) + g) % target != 0
        report.append((name, L, psi, horizon, scale, arrival))
    print("  sign floors (schedule, L, N floor, data horizon, scale, first arrival):", report)
    checker.check("retained sign witnesses: kernel equations, cone, Q1 congruence and size bound", kernel_ok)
    checker.check("finite seed floors: exact minimal root, below actual seed and Q5 square-root ceiling", floor_ok)
    checker.check("height-arrival table: exact first crossing within the stated data horizon", arrival_ok)
    checker.check("finite sign-witness mutation: changing N to N+2 breaks a certificate congruence", mutation_ok)

    duals = {
        ("escape", 10): ([12, 29, 22, 21, 8, 0, -7, -10, -9, -6, -3], 8),
        ("escape", 20): ([23, 40, 63, 75, 60, 36, 12, -6, -18, -27, -25, -19, -14,
                          -9, -5, -2, 0, 0, 0, 0, 0], 16),
        ("escape", 40): ([166, 463, 292, 345, 439, 477, 311, 265, 37, 42, -75, -156,
                          -53, -88, 0, 0, 61, 34, 51, 0, 0, 16, 0, 0, -9, -37, -8,
                          -20, 0, -10, -3, -28, -4, -4, -7, -13, -16, -14, -7, -16, -3], 81),
        ("dense", 10): ([283, 0, -23, 26, 22, -4, 3, 6, -1, 0, 1], 8),
        ("dense", 20): ([5846, -139, 17574, 0, -4515, 2233, -996, 743, 229, -178,
                         100, 21, -95, 15, -274, 12, 71, -3, 15, -29, 1], 82),
        ("dense", 40): ([5167135, -291212, 206240, -252501, 28702, 330989, -134254,
                         770572, -60898, 53449, 46359, -11413, -42345, -3581, 111220,
                         -3156, 61, -2718, -146, -13926, -516, 2699, 253, -20, -1,
                         55, -2524, 143, -102, 124, -20, -102, 38, -327, 46, -6, -13,
                         3, 15, 4, -38], 218020),
    }
    sign_words = {"escape": inputs["escape"][0], "dense": gap_one_density_word(30)[0]}
    separation_ok = True
    for (name, L), (lam, minimum) in duals.items():
        K = L + 1
        c, _ = word_coefficients(sign_words[name], L + K + 2)
        _, c2 = quadratic_rows(c, L, K)
        cols = specialization_columns(c, c2, L, K)
        products = [sum(a * b for a, b in zip(col, lam)) for col in cols]
        separation_ok &= len(lam) == K and min(products) == minimum > 0
    checker.check("six exact separating vectors: no nonzero coefficientwise nonnegative (U,B) kernel vector",
                  separation_ok)

    identity_ok, positivity_ok = True, True
    for x0 in (27, 31):
        for L in (12, 20):
            c, E, Y, _, _ = odd_step_data(x0, 2 * L + 2)
            _, c2 = quadratic_rows(c, L, L + 1)
            W = [(1 << E[i]) * Y[i] // 2 for i in range(L + 1)]
            for signed in (False, True):
                U = [(-1 if signed and i % 2 else 1) * (i % 3 + 1) for i in range(L)]
                B = [(-1 if signed and i % 3 else 1) * (i % 2 + 1) for i in range(L + 1)]
                A = [2 * (U[i] if i < L else 0) - 3 * (U[i - 1] if i else 0) for i in range(L + 1)]
                a, b, g = evaluation_triple(A + B, c, c2, L)
                X = sum(U[i] * c2[L - i] for i in range(L)) + sum(B[i] * W[L - i] for i in range(L + 1))
                value = (x0 + 1) ** 2 * a - (x0 + 1) * b + g
                identity_ok &= a == 0 and value == -(1 << (L + 1)) * X
                if not signed:
                    positivity_ok &= X > 0 and value < 0
    checker.check("Q6 specialization identity on actual values, including signed U,B outside the kernel", identity_ok)
    checker.check("Q6 positivity: nonnegative U,B with nonzero B give strictly negative I_N", positivity_ok)

    normalization_ok, normalization_report = True, []
    for name, d_at, expected_g in (("escape", lambda j: j + 2, 4),
                                    ("fluctuating", lambda j: j + 4 + j.bit_count() % 2, 1)):
        word = [letter for j in range(34) for letter in [1] * d_at(j) + [0]]
        L, K, M = 20, 38, 58
        c, E = word_coefficients(word, M + 2)
        _, c2 = quadratic_rows(c, L, K)
        cols = specialization_columns(c, c2, L, K)
        bits = 64 + 2 * max(abs(x).bit_length() for col in cols for x in col)
        basis, exact = integral_kernel(cols, cols, weight_bits=bits)
        evaluations = [sum(v[L + i] * 2 ** i * 3 ** (L - i) for i in range(L + 1)) for v in basis]
        g = math.gcd(*evaluations)
        p = M + 1 + tail_valuation(E, K)
        modulus = 1 << p
        nu = -sum(c[n] * 2 ** n * pow(3 ** n, -1, modulus) for n in range(M + 1)) % modulus
        residue = g * nu % modulus
        r = min(residue, modulus - residue)
        S = sum(Fraction(c[n] * 2 ** n, 3 ** n) for n in range(L + 1))
        lower = Fraction(r, 3 ** (L + 1)) / (S * S + S)
        allowance = Fraction(3 ** (M - L), 2 ** M)
        normalization_ok &= exact and len(basis) == 2 * L + 1 - int(flint.fmpz_mat(cols).rank())
        normalization_ok &= g == expected_g and lower > allowance
        for v in basis:
            U, B = v[:L], v[L:]
            A = [2 * (U[i] if i < L else 0) - 3 * (U[i - 1] if i else 0) for i in range(L + 1)]
            a, b, const = evaluation_triple(A + B, c, c2, L)
            normalization_ok &= a == 0 and (const - b * nu) % modulus == 0
        normalization_report.append((name, L, K, g, p, round(math.log2(lower), 2),
                                     round(math.log2(allowance), 2)))
    print("  normalization (word, L, K, image gcd, precision, log2 lower height/allowance):", normalization_report)
    checker.check("Q7 normalized lift: exact image ideal, residue congruences, lower height exceeds allowance",
                  normalization_ok)


def increasing_depth_word(d, runs):
    """Runs of depths d, d+1, ... separated by single even steps."""
    word = []
    for i in range(runs):
        word += [1] * (d + i) + ([0] if i + 1 < runs else [])
    return word


def zero_tail_realizer(word, tail_length=None):
    """Least positive realizer of word followed by even steps (default 3*O)."""
    odd = sum(word)
    full = list(word) + [0] * (3 * odd if tail_length is None else tail_length)
    carry = 0
    for k, letter in enumerate(full):
        if letter:
            carry = 3 * carry + (1 << k)
    modulus = 1 << len(full)
    return (-carry * pow(3, -odd, modulus)) % modulus, full, odd


def leg_progress_order(checker, seed_max, d_max):
    """Exact state, the all-times form of H1, and two failed progress orders."""
    labels, horizon, cap_needed, tested = True, True, False, 0
    interval, ledger, weight_floor, ledger_mutation = True, True, True, False
    for seed in range(1, seed_max):
        values = orbit(seed)
        last = first_one(values)
        values = values[:last + 1] + [2, 1] * (13 * max(values).bit_length() + 20)
        score = [3 * depth(x) - 2 * t for t, x in enumerate(values)]
        suffix = score[:]
        for t in range(len(values) - 2, -1, -1):
            suffix[t] = max(score[t], suffix[t + 1])
        horizon &= max(score[:15 * (seed + 1).bit_length()]) == suffix[0]
        anchors = [r for r in anchors_of(values) if r < len(values) - 4]
        exits = [r + depth(values[r]) for r in anchors]
        truth = [suffix[e] + 2 * e for e in exits]

        def propagate(terminal):
            q = [0] * len(anchors)
            q[-1] = terminal
            for i in range(len(anchors) - 2, -1, -1):
                g, dn = anchors[i + 1] - exits[i], depth(values[anchors[i + 1]])
                q[i] = max(0, 3 * dn - 2 * g, q[i + 1] - 2 * (dn + g))
            return q

        for i, e in enumerate(exits):
            labels &= (1 << truth[i]) <= (values[e] + 1) ** 3
        y_last = values[exits[-1]] + 1
        cap = 0
        while 1 << (cap + 1) <= y_last ** 3:
            cap += 1
        capped = propagate(cap)
        for i, e in enumerate(exits):
            if exits[-1] - e >= 15 * (values[e] + 1).bit_length():
                labels &= capped[i] == truth[i]
                tested += 1
        cap_needed |= propagate(cap + 2 * (exits[-1] - exits[0]) + 5)[0] != truth[0]
        pds = [t for t in anchors if score[t] == suffix[t]]
        for p, p_next in zip(pds, pds[1:]):
            e = p + depth(values[p])
            clearance = suffix[e] + 2 * e
            interval &= all(5 * (suffix[k] + 2 * k) >= 3 * clearance for k in range(p, p_next))
        for x, x_next in zip(values[:last], values[1:last + 1]):
            change = x_next.bit_count() - x.bit_count()
            if x & 1:
                mu = (x + 1) >> depth(x)
                gain = (3 * mu).bit_count() - mu.bit_count()
                ledger &= change == gain - 1
                ledger_mutation |= change != gain
            else:
                ledger &= change == 0
        weight_floor &= all(values[r].bit_count() >= depth(values[r]) for r in anchors)
    print(f"  seeds below {seed_max}: {tested} labels beyond the clock horizon")
    checker.check("exact labels: the recursion with the cap 2^q <= y_e^3, propagated from a far "
                  "anchor, returns every true clearance", labels and tested > 0)
    checker.check("exact labels: the D3 maximum is attained before 15 bitlength(y_0)", horizon)
    checker.check("exact labels mutation: an uncapped terminal label changes an early label",
                  cap_needed)
    checker.check("all times: D3 >= 3Q/5 on every interval between consecutive pd anchors",
                  interval)
    checker.check("binary weight: each odd step changes s2(x) by s2(3mu)-s2(mu)-1, each even "
                  "step by 0", ledger)
    checker.check("binary weight: an anchor of depth d has weight at least d", weight_floor)
    checker.check("binary weight mutation: omitting the -1 per tripling breaks the ledger",
                  ledger_mutation)
    family, coordinates, ups = True, True, []
    for d in range(4, d_max + 1):
        word = increasing_depth_word(d, 4)
        n, full, odd = zero_tail_realizer(word)
        values = [n]
        for _ in full:
            values.append(step(values[-1]))
        z, L = values[-1], len(word)
        family &= ([x & 1 for x in values[:-1]] == full and n & 1 == 1 and 1 <= z < 3**odd
                   and (z + 1) ** 3 < 64**odd)
        score = [3 * depth(x) - 2 * t for t, x in enumerate(values)]
        anchors = [t for t in range(L) if values[t] & 1 and (t == 0 or not values[t - 1] & 1)]
        family &= anchors == [0, d + 1, 2 * d + 3, 3 * d + 6]
        rows = []
        for r in anchors:
            a = depth(values[r])
            family &= score[r] >= max(score[r + 1:]) and score[r] > -2 * L
            clearance = max(score[r + a:]) + 2 * (r + a)
            rows.append((a, (values[r] + 1) >> a, clearance, 5 * a - clearance,
                         values[r].bit_count()))
        family &= [row[0] for row in rows] == [d, d + 1, d + 2, d + 3]
        family &= [row[2] for row in rows] == [3 * d + 1, 3 * d + 4, 3 * d + 7, 0]
        coordinates &= all(rows[2][k] > rows[0][k] for k in range(4))
        coordinates &= rows[0][1] < rows[1][1] < rows[2][1]
        if rows[2][4] > rows[0][4]:
            ups.append(d)
    print(f"  weight rises across two windows at {len(ups)} of {d_max - 3} controls")
    checker.check(f"monotone control: four whole-future pd anchors with the stated depths and "
                  f"clearances, d = 4..{d_max}", family)
    checker.check("monotone control: depth, bank, clearance and record margin all rise from the "
                  "first pd anchor to the third", coordinates)
    checker.check(f"weight control: the anchor weight rises at d = 4 and at d = {d_max}, so no "
                  f"threshold below {3 * d_max + 1} forces a two-window weight decrease",
                  4 in ups and d_max in ups)


def binary_subsequence(left, right):
    """Subsequence comparison of ordinary binary expansions, no leading zeros."""
    needle = bin(left)[2:]
    matched = 0
    for digit in bin(right)[2:]:
        if matched < len(needle) and digit == needle[matched]:
            matched += 1
    return matched == len(needle)


def x_word_carry(word):
    """The x-coordinate carry in 2^len(word) T^len(word)(x)=3^O x+A."""
    carry = 0
    for time, letter in enumerate(word):
        if letter:
            carry = 3 * carry + (1 << time)
    return carry


def exponent_mod_ternary_power(target, exponent):
    """Lift 2^e=target modulo 3^exponent, checking all three next exponents."""
    if exponent < 1 or target % 3 == 0:
        raise ValueError("a positive ternary exponent and a unit are required")
    e = 0 if target % 3 == 1 else 1
    period, modulus = 2, 3
    for _ in range(1, exponent):
        modulus *= 3
        choices = [e + digit * period for digit in range(3)
                   if pow(2, e + digit * period, modulus) == target % modulus]
        if len(choices) != 1:
            raise RuntimeError("ternary exponent lift is not unique")
        e = choices[0]
        period *= 3
    return e, period


def certified_zero_control(word, tail_length, first_d):
    """Return the actual trace and a whole-future certificate for its first four anchors."""
    seed, full, odd = zero_tail_realizer(word, tail_length)
    values = [seed]
    for _ in full:
        values.append(step(values[-1]))
    z, length = values[-1], len(word)
    ok = ([x & 1 for x in values[:-1]] == full and 0 < seed < 1 << len(full)
          and 1 <= z < 3**odd and (z + 1)**3 < 1 << (2 * tail_length))
    score = [3 * depth(x) - 2 * time for time, x in enumerate(values)]
    anchors = [0, first_d + 1, 2 * first_d + 3, 3 * first_d + 6]
    clearances = [3 * first_d + 1, 3 * first_d + 4, 3 * first_d + 7, 0]
    for i, r in enumerate(anchors):
        d = depth(values[r])
        e = r + d
        ok &= (d == first_d + i and (r == 0 or not values[r - 1] & 1)
               and score[r] >= max(score[r:]) and score[r] > -2 * length
               and max(score[e:]) + 2 * e == clearances[i])
    return seed, values, ok


def leg_order_transport(checker):
    """Proof controls for O7 and O8, with no enormous symbolic seed allocated."""
    symbolic, carry_mutation, lift_mutation, rows = True, True, True, []
    for d in (4, 8, 16, 32, 64, 128):
        word = increasing_depth_word(d, 4)
        odd, length, time = sum(word), len(word), 2 * d + 3
        R, S = 2 * d + 1, 2 * d + 5
        a, b = 3**R, 3**S
        carry, tail_carry = x_word_carry(word), x_word_carry(word[time:])
        h = a.bit_length()
        u = (1 << h) - a
        z = u * b + 2
        modulus = 3**odd
        target = carry * pow(z, -1, modulus) % modulus
        e, period = exponent_mod_ternary_power(target, odd)
        lower = length + 3 * odd
        M = e + max(0, (lower - e + period - 1) // period) * period
        H, K = M - length, M - time
        z_plus = (z + modulus) // 2
        symbolic &= (period == 2 * 3**(odd - 1) and H >= 3 * odd
                     and a * b == modulus and 3 <= u < a and u & 1 == 1
                     and u.bit_count() >= 2 and u + a == 1 << h
                     and z & 1 == 1 and z % 3 != 0 and 1 <= z < modulus
                     and 1 <= z_plus < modulus and 2 * z_plus == z + modulus
                     and (pow(2, M, modulus) * z - carry) % modulus == 0
                     and (pow(2, M + 1, modulus) * z_plus - carry) % modulus == 0
                     and carry == b * x_word_carry(word[:time]) + (1 << time) * tail_carry
                     and 0 <= carry < modulus * (1 << length)
                     and 0 <= tail_carry < b * (1 << (length - time))
                     and (1 << (3 * odd + 1)) > b
                     and (pow(2, K + 1, b) - tail_carry) % b == 0
                     and 27**odd < 1 << (6 * odd))
        carry_mutation &= (pow(2, K + 1, b) - tail_carry - 1) % b != 0
        lift_mutation &= (pow(2, M, modulus) * (z + 1) - carry) % modulus != 0
        rows.append((d, M.bit_length(), u.bit_count() - 1))
    print("  symbolic subword controls (d, bits of M, target weight loss):", rows)
    checker.check("O7 symbolic: lifted terminal residues, full carries, target split and tail bounds",
                  symbolic)
    checker.check("O7 mutation: changing the suffix carry or terminal residue breaks integrality",
                  carry_mutation and lift_mutation)

    direct, input_order, output_failure, direct_rows = True, True, True, []
    for d, h0, h1 in ((4, 66, 69), (8, 114, 121), (16, 210, 212), (32, 402, 404)):
        word = increasing_depth_word(d, 4)
        n0, v0, ok0 = certified_zero_control(word, h0, d)
        n1, v1, ok1 = certified_zero_control(word, h1, d)
        t = 2 * d + 3
        direct &= ok0 and ok1 and n0 < n1
        input_order &= binary_subsequence(n0, n1)
        output_failure &= not binary_subsequence(v0[t], v1[t])
        direct_rows.append((d, h0, h1, n0.bit_length(), n1.bit_length()))
    print("  direct subword controls (d, H0, H1, source bit lengths):", direct_rows)
    checker.check("O7 direct: both traces have the four claimed whole-future pd anchors", direct)
    checker.check("O7 direct: source subsequence order holds and two-window target order fails",
                  input_order and output_failure)

    antichain, labels, coarsening_mutation, pairs = True, True, True, 0
    for d in (4, 16):
        word = increasing_depth_word(d, 4)
        length, tail = len(word), 3 * (sum(word) + 1)
        points = []
        for j in range(2, 10):
            marked_word = word + [0] * j + [1]
            seed, _, ok = certified_zero_control(marked_word, tail, d)
            labels &= ok
            points.append((seed, length + j + 1, j))
        for i, (n, ell, j) in enumerate(points):
            for n_next, ell_next, _ in points[i + 1:]:
                pairs += 1
                antichain &= (ell < ell_next and n != n_next
                              and v2_int(abs(n_next - n)) == length + j
                              and (n_next - n) % (1 << ell) != 0)
                coarsening_mutation &= (n_next - n) % (1 << length) == 0
    checker.check("O8: all 16 positive controls have the claimed whole-future pd labels", labels)
    checker.check("O8: all 56 pairs fail exact-prefix comparison at the distinguishing parity bit",
                  antichain and pairs == 56)
    checker.check("O8 mutation: dropping precision to the common word erases every distinguishing bit",
                  coarsening_mutation)


def main():
    parser = evidence_parser(__doc__.splitlines()[0])
    args = parser.parse_args()
    seed_max = 4000 if args.quick else 20000
    pin_max = 1000 if args.quick else 5000
    checker = Checker()
    print("leg 1: persistent-clock witnesses")
    leg_witness(checker)
    leg_witness_60(checker)
    print(f"leg 2: scaled clock scan, seeds below {seed_max}")
    leg_scan(checker, seed_max)
    print("leg 3: block grammar")
    leg_grammar(checker)
    print("leg 4: uniform model at threshold 60")
    leg_model(checker)
    print(f"leg 5: two-place pin, seeds below {pin_max}")
    leg_pin(checker, pin_max)
    print(f"leg 6: pd-interval threading series, seeds below {pin_max // 5}")
    leg_threading(checker, pin_max // 5)
    d_max = 120 if args.quick else 300
    print(f"leg 7: bounded-distance canonical returns, d_0 <= {d_max}")
    leg_returns(checker, d_max, pin_max)
    print(f"leg 8: merged chains on gap-one runs, seeds below {pin_max}")
    leg_merged(checker, pin_max)
    print("leg 9: quotient transport and long-window margins on named orbits")
    leg_quotient(checker)
    print("leg 10: growing shift certificates on formal depth lists")
    leg_growing_shift(checker)
    print("leg 11: reach of term-count unit-equation statements")
    leg_term_reach(checker, 7 if args.quick else 9, 64 if args.quick else 256)
    print("leg 12: ordered carries and literal block words")
    leg_ordered_carries(checker)
    print("leg 13: bank moments and primitive seed-affine determinants")
    leg_bank_determinants(checker)
    levels = (40, 80) if args.quick else (40, 80, 160)
    print(f"leg 14: Siegel kernel lattices at levels {levels}")
    leg_siegel_lattices(checker, levels)
    print("leg 15: sparse non-word series and its fixed positive seed")
    leg_sparse_nonword(checker)
    print("leg 16: actual carry coefficients and the gap-one density control")
    leg_carry_coupling(checker)
    orbit_levels = (12, 20) if args.quick else (12, 20, 40)
    print(f"leg 17: orbit-value certificates on actual orbits at levels {orbit_levels}")
    leg_orbit_values(checker, orbit_levels)
    congruence_pairs = ((20, 24), (40, 50)) if args.quick else ((20, 24), (40, 50), (60, 80))
    print(f"leg 17: full-rank congruence lattices at (L, T) in {congruence_pairs}")
    leg_congruence_lattice(checker, congruence_pairs)
    slack_levels = (40, 80) if args.quick else (40, 80, 120)
    print(f"leg 17: slack one on the formal depth lists at levels {slack_levels}")
    leg_slack_one(checker, slack_levels)
    print("leg 18: endpoint-preserving rearrangements and ternary separation")
    leg_predecessor_rearrangement(checker, 12 if args.quick else 16, 7 if args.quick else 9)
    print("leg 19: the minimal Pade pair, its shifts and their saturation")
    leg_minimal_pade(checker)
    print("leg 20: distinct lattice contents, recurrence gluing and the second endpoint")
    leg_recurrence_gluing(checker)
    quadratic_levels = (20, 30) if args.quick else (20, 30, 40, 60)
    print(f"leg 21: quadratic certificates with L+1 constraints at levels {quadratic_levels}")
    leg_quadratic_certificate(checker, quadratic_levels)
    print("leg 22: quadratic seed floors, timing and linear-specialization selectors")
    leg_quadratic_specialization(checker)
    print("leg 23: two-window progress orders and the binary-weight ledger")
    leg_progress_order(checker, 500 if args.quick else 2000, 60 if args.quick else 200)
    leg_order_transport(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
