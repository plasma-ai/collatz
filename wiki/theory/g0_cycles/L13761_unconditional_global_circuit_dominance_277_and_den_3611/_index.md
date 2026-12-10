---
name: theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611
desc: |
  Unconditional global cycle floors using only L3, L328, and L13760 (zero F_71,
  F_68, Hercher, or Subspace): mod-2^15 descent certifies x > 1.45*10^9,
  reduced cell k >= 79,335 (p >= 125,743), linear DEN > 3,611 (tail > 9,408),
  base conductor 2^p - 3^k > (2N)^3610, and bounded-even-gap max d_i/K <
  0.261395; 40 rise rows yield m >= 60, universal m > 2.77 ln K (hence
  ln K < m ln(log_2 3)), and asymptotic m > 2.82 ln K - O(1).
tags: []
sources: []
id: L13761
statement: |
  Use the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on the positive
  integers, and put theta := log_2 3, beta := theta - 1 = log_2(3/2),
  L := ln 2, and W := 1,450,000,000. For any nontrivial positive integer
  T-cycle of least period N, odd-step count K >= 1, circuit count m >= 1 (with
  odd-run lengths d_i >= 1 and even-gap lengths b_i >= 1), g := gcd(N, K),
  reduced coprime cell (p, k) := (N/g, K/g), F_1 := 2^p - 3^k,
  Lambda := N L - K ln 3, and delta := Lambda / g, the following hold
  unconditionally from L3, L328, and L13760 alone (with zero external
  verification floor F_71 or F_68, zero Hercher Theorem 23, and zero Subspace
  Theorem):
  (a) SELF-CONTAINED STATE FLOOR: Every positive integer x <= W = 1,450,000,000
  reaches 1 under T (certified by the mod-2^15 affine descent sieve leaving
  1,296 surviving odd residues and 57,348,629 seeds in [3, W]). Hence every
  state of every nontrivial positive integer T-cycle satisfies x > W > 2^30.
  (b) REDUCED-CELL FLOOR, PACKING MULTIPLICITY, DEN > 3,611, AND CONDUCTOR
  F_1 > (2N)^3610: Distinct odd-state packing above W yields 0 < 3 W delta < k
  and g delta < 1/(3 W) + (1/6) ln(1 + 2 g k / W). Exhaustive scanning of
  1 <= k < 2,000,000 yields exactly 403 admissible coprime reduced cells, the
  first and tightest being (p, k) = (125743, 79335) with packing multiplicity
  ceiling g <= 120,686 (g = 120,687 excluded); on the tail k >= 2,000,000,
  L328 and packing force g < k^15 and p < 2 k (since theta + 1/(3 W L) < 2),
  giving p / log_2(2 N) > 9,408 (9408.955307...) and
  log_2(F_1) / log_2(2 N) > 9,300 (9408.052851...). Consequently, for every
  nontrivial positive integer T-cycle:
    k >= 79,335,   p >= 125,743,   K >= 79,335,   N < 2 K,
    p / log_2(2 N) > 3,611 (minimum 3611.123669... at (125743, 79335, g <= 120686)),
    F_1 = 2^p - 3^k > (2 N)^3610 (minimum log-ratio 3610.605078...).
  In particular, any proved primitive-word denominator floor
  log_2 q(w) >= c (N/g) - C log_2(2 N) with c > 0 and C/c <= 3,611
  unconditionally excludes all nontrivial positive integer T-cycles.
  (c) FORTY CERTIFIED NATURAL RISE ROWS: For every triple (r, N_0, B) in the
  40-row set -- width 2: (76, 84), (85, 91), (220, 226), (354, 362), (570, 577),
  the eleven rows B = N_0 + 24 at N_0 in {104, 179, 298, 487, 786, 1260, 2012,
  3204, 5093, 8087, 12832}, and the seven rows B = N_0 + 28 at N_0 in {2314,
  3695, 5875, 9343, 14788, 23464, 37351}; width 3: (134, 144) and the eleven
  rows B = N_0 + 24 at N_0 in {208, 214, 340, 350, 550, 566, 883, 910, 1411,
  1455, 2247}; width 4: (80, 100), (126, 146), (129, 149); width 5: (74, 97),
  (76, 98) -- every positive odd integer x with x + 1 <= 2^(N_0) has at most B
  total odd steps across its first r consecutive maximal odd runs (on arbitrary
  positive integer orbits, with zero cyclicity).
  (d) UNCONDITIONAL CIRCUIT FLOOR m >= 60 AND UNIVERSAL GLOBAL DOMINANCE:
  (d1) Using (a) (W > 2^30), (c), L3, L328, and L13760, every nontrivial
  positive integer T-cycle has at least m >= 60 circuits in one least period
  (excluding all 1 <= m <= 59 by the 2^30 lattice-and-marked-population sweep).
  (d2) Every nontrivial positive integer T-cycle satisfies m > (277/100) ln K
  (tightest finite certificate ratio 2.774174... at m = 395 over 60 <= m <= 1850;
  tail m >= 1851 closed via s := 100/277 - ln(57/40) > 0 with 1850 s =
  12.652180... > 1). Since (277/100) ln theta = 1.275753... > 1, every
  nontrivial positive integer T-cycle satisfies ln K < m ln(log_2 3) universally.
  (d3) Asymptotically, m > (ln K - ln(5 max(20000, 8 + 15 log_2 K))) / ln(57/40)
  with 1 / ln(57/40) = 2.823488... > 2.82, hence m > (282/100) ln K - O(1) on
  L3, L328, and L13760 alone.
  (e) BOUNDED EVEN GAPS: Every nontrivial positive integer T-cycle with
  b_i in {1, 2} for all 1 <= i <= m satisfies
  max_i d_i / K < 261395/10^6 = 0.261395 (certified upper bound 0.261394...,
  within 0.00028 of the asymptotic limit (beta/theta)(1 - beta/2) = 0.261124...).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L3
  - L328
  - L13760
created: 2026-12-10T07:20:00Z
updated: 2026-12-10T07:20:00Z
---

# theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_proof|_proof]]: Proof of L13761: self-contained mod-2^15 descent through 1,450,000,000, distinct-odd packing and L328 tail yielding k >= 79,335, DEN > 3,611, and F_1 > (2N)^3610, congruence verification of all 40 rise rows, unconditional m >= 60 and global dominance m > 2.77 ln K (and m > 2.82 ln K - O(1)), and bounded-even-gap concentration < 0.261395.

[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/evidence/_index|evidence/]]: Zero-assert exact integer, Fraction, and 2500-bit flint.arb verification suite for L13761 covering the mod-2^15 descent through 1,450,000,000 (1,296 residues, 57,348,629 seeds), all 403 reduced cells (DEN > 3,611, conductor > 3,610, tail > 9,408), all 40 rise rows, unconditional m >= 60, universal m > 2.77 ln K across [60, 1850] and tail, and bounded-even-gap < 0.261395.

***

**Using only `L3`, `L328`, and `L13760` (with zero $F_{71}$, zero $F_{68}$, zero Hercher, and zero Subspace Theorem), self-contained mod-$2^{15}$ descent proves unconditionally that every state of every nontrivial positive integer $T$-cycle exceeds $1{,}450{,}000{,}000$, lifting the reduced-cell floor to $k \ge 79{,}335$ ($p \ge 125{,}743$), the linear `DEN` threshold to $> 3{,}611$ (tail $> 9{,}408$), the base conductor floor to $2^p - 3^k > (2 N)^{3610}$, and the bounded-even-gap ceiling to $\max_i d_i / K < 0.261395$; forty congruence-certified rise rows plus `L13760` then exclude $m \le 59$ and prove universal global dominance $m > 2.77 \ln K$ (hence $\ln K < m \ln(\log_2 3)$ for every nontrivial cycle, plus $m > 2.82 \ln K - O(1)$).**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd) on the
positive integers, and put $\theta := \log_2 3$, $\beta := \theta - 1 = \log_2(3/2)$,
$L := \ln 2$, and $W := 1{,}450{,}000{,}000$. For any nontrivial positive
integer $T$-cycle of least period $N$, odd-step count $K \ge 1$, circuit count
$m \ge 1$ (with odd-run lengths $d_i \ge 1$ and even-gap lengths $b_i \ge 1$),
$g := \gcd(N, K)$, reduced coprime cell $(p, k) := (N/g, K/g)$,
$F_1 := 2^p - 3^k$, $\Lambda := N L - K \ln 3$, and $\delta := \Lambda / g$,
the following hold unconditionally from
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]],
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], and
[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760]]
alone (zero $F_{71}$, zero $F_{68}$, zero Hercher Theorem 23, and zero Subspace
Theorem):

- **(a) Self-contained state floor.** Every positive integer $x \le W = 1{,}450{,}000{,}000$
  reaches $1$ under $T$ (certified by the mod-$2^{15}$ affine descent sieve
  leaving $1{,}296$ surviving odd residues and $57{,}348{,}629$ seeds in
  $[3, W]$). Hence every state of every nontrivial positive integer $T$-cycle
  satisfies $x > W > 2^{30}$.
- **(b) Reduced-cell floor, packing multiplicity, `DEN > 3,611`, and conductor $F_1 > (2 N)^{3610}$.**
  Distinct odd-state packing above $W$ gives $0 < 3 W \delta < k$ and
  $g \delta < 1/(3 W) + \frac{1}{6}\ln(1 + 2 g k / W)$. Exhaustive scanning of
  $1 \le k < 2{,}000{,}000$ yields exactly $403$ admissible coprime reduced
  cells, the first and tightest being $(p, k) = (125743, 79335)$ with packing
  multiplicity ceiling $g \le 120{,}686$ ($g = 120{,}687$ excluded). On the
  tail $k \ge 2{,}000{,}000$, `L328` and packing force $g < k^{15}$ and
  $p < 2 k$ (as $\theta + 1/(3 W L) < 2$), yielding $p / \log_2(2 N) > 9{,}408$
  ($9408.955307...$) and $\log_2(F_1) / \log_2(2 N) > 9{,}300$
  ($9408.052851...$). Consequently, unconditionally for every nontrivial
  positive integer $T$-cycle:
  $k \ge 79{,}335$, $p \ge 125{,}743$, $K \ge 79{,}335$, $N < 2 K$,
  $p / \log_2(2 N) > 3{,}611$ (minimum $3611.123669...$ at $(125743, 79335, g \le 120686)$),
  and $F_1 = 2^p - 3^k > (2 N)^{3610}$ (minimum log-ratio $3610.605078...$). In
  particular, any proved primitive-word denominator floor
  $\log_2 q(w) \ge c(N/g) - C \log_2(2 N)$ with $c > 0$ and $C / c \le 3{,}611$
  unconditionally excludes all nontrivial positive integer $T$-cycles.
- **(c) Forty certified natural rise rows.** For every triple $(r, N_0, B)$ in
  the $40$-row table — width $2$: $(76, 84)$, $(85, 91)$, $(220, 226)$,
  $(354, 362)$, $(570, 577)$, the eleven rows $B = N_0 + 24$ at
  $N_0 \in \{104, 179, 298, 487, 786, 1260, 2012, 3204, 5093, 8087, 12832\}$,
  and the seven rows $B = N_0 + 28$ at
  $N_0 \in \{2314, 3695, 5875, 9343, 14788, 23464, 37351\}$; width $3$:
  $(134, 144)$ and the eleven rows $B = N_0 + 24$ at
  $N_0 \in \{208, 214, 340, 350, 550, 566, 883, 910, 1411, 1455, 2247\}$;
  width $4$: $(80, 100)$, $(126, 146)$, $(129, 149)$; width $5$: $(74, 97)$,
  $(76, 98)$ — every positive odd integer $x$ with $x + 1 \le 2^{N_0}$ has at
  most $B$ total odd steps across its first $r$ consecutive maximal odd runs
  (on arbitrary positive integer orbits, with zero cyclicity).
- **(d) Unconditional circuit floor $m \ge 60$ and universal global dominance.**
  - **(d1) Unconditional $m \ge 60$:** Combining `(a)` ($W > 2^{30}$), `(c)`,
    `L3`, `L328`, and `L13760`, every nontrivial positive integer $T$-cycle has
    at least $m \ge 60$ circuits in one least period.
  - **(d2) Universal $m > 2.77 \ln K$ and $\ln K < m \ln(\log_2 3)$:** Every
    nontrivial positive integer $T$-cycle satisfies $m > (277/100)\ln K$
    (tightest finite ratio $2.774174...$ at $m = 395$ on $60 \le m \le 1850$;
    infinite tail $m \ge 1851$ closed via $s := 100/277 - \ln(57/40) > 0$ with
    $1850 s = 12.652180... > 1$). Because $(277/100)\ln\theta = 1.275753... > 1$,
    $\ln K < m \ln(\log_2 3)$ holds universally for every nontrivial positive
    integer $T$-cycle.
  - **(d3) Elementary asymptotic slope $> 2.82$:** From `L3`, `L328`, and
    `L13760` alone,
    $m > \bigl(\ln K - \ln(5 \max(20000, 8 + 15 \log_2 K))\bigr) / \ln(57/40)$
    with $1 / \ln(57/40) = 2.823488... > 2.82$, hence
    $m > (282/100)\ln K - O(1)$.
- **(e) Bounded even gaps.** Every nontrivial positive integer $T$-cycle with
  $b_i \in \{1, 2\}$ for all $1 \le i \le m$ satisfies
  $\max_i d_i / K < 261395 / 10^6 = 0.261395$ (certified upper bound
  $0.261394...$, approaching $(\beta/\theta)(1 - \beta/2) = 0.261124...$).

The complete proof is on [the proof page](_proof.md).

## What it says

1. **Universal global circuit dominance without Hercher, $F_{71}$, or the Subspace Theorem.**
   In
   [[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_index|L13750 (b)]],
   $\ln K < m \ln(\log_2 3)$ required Evertse–Ferretti Theorem 8.1 and held
   only for $m \ge 9{,}547{,}073{,}247$; in
   [[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|L13749 (a)]],
   $m > (21/10)\ln K$ required $m \ge 92$ unconditionally or Hercher Theorem 23
   for all $m$. Clause `(d)` removes both restrictions completely: $m > 2.77\ln K$
   (beating the rational `(V2)` limit $1/\ln\theta = 2.171266...$ of
   [[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]
   universally) holds for **every** nontrivial positive integer $T$-cycle using
   only `L3`, `L328`, and `L13760`.
2. **Multi-fold unconditional jump in state, reduced-cell, conductor, and `DEN` floors.**
   Compared with
   [[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_index|L13745]]
   and `L13749`, the self-contained mod-$2^{15}$ descent and distinct-odd
   packing lift the unconditional state floor $60\times$ (from $24{,}117{,}248$
   to $1{,}450{,}000{,}000$), the reduced-cell floor $5.5\times$ (from
   $(22619, 14271)$ to $(125743, 79335)$), the linear `DEN` threshold
   $4.2\times$ (from $> 850$ to $> 3{,}611$), and the base conductor floor
   $4.5\times$ (from $(2 N)^{802}$ to $(2 N)^{3610}$), while tightening the
   bounded-even-gap concentration from $< 0.263154$ to $< 0.261395$.
3. **Reusable 40-row natural rise library.** Clause `(c)` subsumes all eleven
   two-run cutoffs of
   [[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (a)]]
   and extends them across widths $2$–$5$ and heights up to $37{,}351$ bits,
   providing the shared local engine consumed by
   [[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_index|L13762]].

## What it does not give

- **No proof of `L526` or any general denominator floor `DEN(c, C)`.** Clause
  `(b)` raises the acceptance threshold to $C / c \le 3{,}611$, but proving a
  primitive-word denominator floor $\log_2 q(w) \ge c(N/g) - C \log_2(2 N)$
  remains open;
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] remains
  open.
- **No improvement to `L13627`'s asymptotic crossing order or local valley rigidity.**
  A linear bound $m > 2.77 \ln K$ does not supersede
  [[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|L13627]]'s
  asymptotic $O(m / \ln m)$ order, nor does it strengthen `L13749(c)`'s
  nonbase stratum maxima or `L13750(c)`'s double-spike valley rigidity.
- **Global dominance alone does not exclude old reduced cells.** For instance,
  $p = N = 22619$, $k = K = 14271$, $m = 92$ already satisfy $m > 2.77 \ln K$;
  the reduced-cell and `DEN` gains come from the self-contained descent floor
  and odd-state packing in Clauses `(a)`–`(b)`.

## What was on file and what is new

- **On file:** `L13510(a)` certified eleven two-run rows through $12{,}832$ bits;
  `L13745` proved $x > 24{,}117{,}248$, $k \ge 14{,}271$, $p \ge 22{,}619$;
  `L13749` proved $m > (21/10)\ln K$ for $m \ge 92$ (all $m$ conditional on
  Hercher Theorem 23), bounded-even-gap `< 0.263154`, $F_1 > (2 N)^{802}$, and
  `DEN > 850`; `L13750(b)` proved $\ln K < m \ln(\log_2 3)$ for
  $m \ge 9{,}547{,}073{,}247$ via Evertse–Ferretti Theorem 8.1.
- **New here:** Self-contained mod-$2^{15}$ descent through $1{,}450{,}000{,}000$;
  reduced-cell floor $(125743, 79335)$, linear `DEN > 3,611` (tail $> 9{,}408$),
  and conductor $F_1 > (2 N)^{3610}$; forty congruence-certified natural rise
  rows across widths $2$–$5$ through $37{,}351$ bits; unconditional $m \ge 60$
  and universal global dominance $m > 2.77 \ln K$ (plus $m > 2.82 \ln K - O(1)$)
  without Hercher, $F_{71}$, or the Subspace Theorem; and bounded-even-gap
  concentration $< 0.261395$.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review record is
filed under the verification contract, and no Lean declaration covers this
claim.

**Dependency roles.**

- [[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (tier 0)]] supplies
  the cycle product identity $\Lambda = \sum_{\text{odd}} \ln(1 + 1/(3 x))$ in
  Clauses `(b)`, `(d)`, and `(e)`.
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
  supplies $|\theta - N/K| > (360 K^{143/10})^{-1}$ for all $K \ge 1$ in
  Clauses `(b)`, `(d)`, and `(e)`.
- [[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760 (tier 0)]]
  supplies the elementary four-circuit $57/40$ transport certificate, potential
  weights, and all-distance height envelope used in Clause `(d)`. Clauses `(a)`,
  `(b)`, `(c)`, and `(e)` do not require `L13760`.

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/evidence/main.py
```

Default (full) mode finishes in about forty seconds (regenerating all $40$ rise
rows, running the full $57{,}348{,}629$-seed mod-$2^{15}$ descent through
$1{,}450{,}000{,}000$, scanning all $403$ reduced cells, certifying $m \ge 60$
and $m > 2.77 \ln K$ through $m = 1850$ and the infinite tail, and certifying
the bounded-even-gap ceiling). Pass `--quick` for a check in under five seconds
covering all $403$ reduced cells, `DEN > 3,611`, bounded even gaps, universal
$m > 2.77 \ln K$ (assuming the $40$ rise rows and $W$ floor), the mod-$2^{15}$
residue table ($1{,}296$ survivors, exact count $57{,}348{,}629$), and a fast
subset of the rise rows.

## Roadmap

- [ ] File an independent fresh-context review under `docs/verification.md` to
  promote to tier 1.
- [ ] Establish an unconditional primitive-word denominator floor within the
  `DEN > 3,611` or $F_1 > (2 N)^{3610}$ acceptance thresholds toward
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
- [ ] Combine the `L13760` transport and `L13761(c)` rise rows with higher
  state floors (as in
  [[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_index|L13762]])
  to push circuit-count exclusions further.
