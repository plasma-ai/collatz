---
name: theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence
desc: |
  One-edge run-graph linear component mass (>= a_y 2^k sources for every fixed
  fertile odd y already at budget B(k) = 1, via Lau Thm 1.3 + Inselmann Thm
  1.9/3.7 or L13709(c1)), so cofinal s_2(2^k, B(k)) = o(2^k) implies full
  Collatz; exact simultaneous-time pair-fusion bound O(sqrt((1 + ln(1+h))/k))
  on c = +-1 from L1000, equivalence of block/global/pool-entrance full-family
  gates (via L13734(c1)), and s14 omitted-branch-13 obstruction.
tags: []
sources:
  - "K. Lau, Explicit positive lower density for the Collatz Conjecture, Hexagon preprint hexagon:2610.00249, version 2, Theorem 1.3 (library/lau_2026_explicit_positive_lower_density/theorem_1_3)"
  - "M. Inselmann, An approximation of the Collatz map and a lower bound for the average total stopping time, arXiv:2402.03276, version 3 (2024), Theorem 1.9 and Theorem 3.7 (library/inselmann_2024_approximation_collatz_map/theorem_3_7)"
id: L13744
statement: |
  Write C for the ordinary 3x + 1 map, T_c(x) = x/2 (x even), (3 x + c)/2
  (x odd) for the shortcut map (c in {1, -1}, T = T_1), and F(z) =
  odd(3^d (z + 1)/2^d - 1) (d = v_2(z + 1)) for the odd-run-plus-even-run edge
  map on positive odd integers. A fertile root is a positive odd integer prime
  to 3.
  (a) ONE-EDGE COMPONENT-MASS FULL-COLLATZ REDUCTION (relative to Lau (2026)
  Theorem 1.3 and Inselmann (2024) Theorem 1.9/3.7, or alternatively L13709(c1)):
  Fix X = 2^k (k >= 1) and any integer budget B(k) >= 1. Retain from every
  positive odd source z < X the first B(k) consecutive F-edges of its positive
  3x + 1 orbit (including vertices above X, and optionally one extra genuine
  F-edge at pure-bank terminals z + 1 = 2^d). Form weak components of the union
  of retained edges, counting each original odd source in {1, 3, ..., X - 1}
  once, and let s_2(2^k, B(k)) be the second-largest component source count
  (0 if at most one component exists).
  (a1) For every fixed fertile odd y, there exist a_y > 0 and k_y >= 1 such
  that for all k >= k_y and every budget B(k) >= 1, the observed weak component
  of y contains at least a_y 2^k original odd sources (attaining the optimal
  exponent 1).
  (a2) Consequently, for every sequence of integer budgets B(k) >= 1,
      liminf_(k -> infinity) s_2(2^k, B(k)) / 2^k = 0
          ==>  every positive integer reaches 1
  (simultaneously excluding nontrivial positive cycles and divergent orbits;
  the premise is open).
  (b) SIMULTANEOUS-TIME PAIR FUSION, FULL-FAMILY GATE EQUIVALENCE, AND
  OMITTED-BRANCH-13 OBSTRUCTION (relative to L1000, L13709(c1), and L13734(c1)):
  (b1) For c in {1, -1}, using the L1000 fair primitive-pair kernel s = (d, I)
  with G(s) = sqrt(|I| / (1 + 3^|d|)) and absorption time tau at (0, 0), one
  has Pr_s(tau > t) << (1 + |d| + G(s)) / sqrt(1 + t) uniformly in s and t >= 0.
  Consequently, for all integers h >= 1 and k >= 1, on a complete period of
  2^k consecutive integers the probability that (n, n + h) have not reached
  the same integer at the same shortcut time with the same cumulative odd
  counts by step k is at most
      C min{1, sqrt((1 + ln(1 + h)) / k)}
  with an absolute constant C > 0. For positive endpoints below R = 2^k, this
  bounds the failure count divided by R (conditioning on 1 <= n < n + h < R
  uses denominator R - h - 1 when positive). Independently resampling the
  lowest s bits of a uniform start in [0, R) (with 0 padded) fails to
  balanced-fuse by step k with probability eps_(k, s) = O(sqrt((1 + s)/k) + 1/R).
  (b2) For c = 1, set s = floor(sqrt(k)), L = 2^s, eta = k^(-1/8), and tile
  [0, R) into aligned blocks of width L. Mark every positive start < R hitting
  1 by step 6 k within H = R^3 (the box condition is automatic on T_1), with 0
  unmarked; let p_k be the total marked fraction and d_k the fraction of blocks
  with mark density < eta. Then d_k = 1 - p_k + O(k^(-1/8)). Fixing C_0 > 0 and
  sufficiently large D = D(C_0) from Step 1 of L13734(c1)'s proof, putting
  M = floor(k^D), and letting J_k(z, t) count positive starts < R whose first
  entry into [1, M] occurs at z at shortcut time t >= 0, along any sequence
  k -> infinity the three conditions
      d_k -> 0,    p_k -> 1,    (1 / R) sum_(t = 0)^(5 k) sum_(z <= M) J_k(z, t) 1_(tau_1(z) > 6 k - t) -> 0
  are equivalent, and holding on a cofinal sequence implies every positive
  integer reaches 1 via the fixed-target predecessor floor (the full-family
  coverage limit is open).
  (b3) For any fixed fertile odd vertex v on T_1, writing
  A(v) = {n >= 1 : T_1^j(n) = v for some j >= 0}, at most O((sqrt(3))^k)
  starts hit v by step k, so any witness catalogue W_k omitting A(v) (or
  having overlap o(eta R)) obeys
      Pr_I(|W_k cap I| / L < eta) >= |A(v) cap [1, R)| / R - (eps_(k, s) + O((sqrt(3)/2)^k)) / (2 eta) - o(1),
  which has strictly positive liminf by L13709(c1) (>= c_ann / v). In
  particular, every start visiting v = 13 enters 1 along
  13 -> 20 -> 10 -> 5 -> 8 -> 4 -> 2 -> 1 with reverse first-hit odd gaps
  (4, 3) summing to 7 (preserved by initial dyadic dilations), whereas every
  selected word of entropy_route s14 (85)-(91) (using s09 Section 9.1's
  two-gap blocks of odd total 1 + 2 * 3^327501 and s14 Section 14.5's
  first-hit property) is a first-hit word whose last-two-gap sum is
  1 + 2 * 3^327501 != 7. Hence the selected s14 family (with all initial
  dyadic dilations) omits A(13) and cannot satisfy d_k -> 0 cofinally.
  [map: ordinary C, run map F, and shortcut T_c (c in {1, -1})]
status: proved
tier: 0
depends_on:
  - L1000
  - L13709
  - L13734
created: 2026-12-10T00:54:00Z
updated: 2026-12-10T00:54:00Z
---

# theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|_proof]]: Complete self-contained proof of L13744 given Lau Thm 1.3 + Inselmann Thm 1.9/3.7, L1000, L13709(c1), and L13734(c1): one-edge linear component mass per fertile root and cofinal s_2 = o(X) full-Collatz reduction, uniform log-free pair-fusion tail and O(sqrt((1 + ln(1+h))/k)) bound, equivalence of block/global/pool-entrance full-family gates, and s14 omitted-branch-13 obstruction.

[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/evidence/_index|evidence/]]: Zero-assert exact integer, Fraction, and 256-bit flint.arb verification for L13744 covering boxing/contraction constants, aligned fertile parents up to 500, exact one-edge run-graph weak-component ranks for 3x+1/3x-1/3x+5 through k = 16, exact fair-kernel vs complete-period balanced fusion across all four maps (including 3x+5 mod-5 veto), and branch-13 deficient-block censuses at k = 16 and k = 18.

***

**Proves that every fixed fertile odd root $y$ already captures linear source
mass $\ge a_y 2^k$ in the one-edge run graph $G(2^k, 1)$ (so cofinal
$s_2(2^k, B(k)) = o(2^k)$ for any budgets $B(k) \ge 1$ implies full Collatz),
establishes the exact simultaneous-time pair-fusion bound
$O(\min\{1, \sqrt{(1 + \ln(1 + h))/k}\})$ for $c = \pm 1$ with full-family
equivalence of the block-coverage, global-$6 k$-hit, and pool-entrance gates,
and proves the omitted-branch-$13$ obstruction ruling out cofinal coverage for
the selected `s14` family.**

## Statement

Write $C$ for the ordinary $3 x + 1$ map, $T_c(x) = x/2$ ($x$ even),
$(3 x + c)/2$ ($x$ odd) for the shortcut map ($c \in \{1, -1\}$, $T := T_1$),
and $F(z) := \mathrm{odd}(3^d(z + 1)/2^d - 1)$ ($d = v_2(z + 1)$) for the
odd-run-plus-even-run edge map on positive odd integers. A *fertile root* is a
positive odd integer prime to $3$.

- **(a) One-edge component-mass full-Collatz reduction**
  *(relative to
  [[../library/lau_2026_explicit_positive_lower_density/theorem_1_3|Lau (2026), Theorem 1.3]]
  and
  [[../library/inselmann_2024_approximation_collatz_map/theorem_3_7|Inselmann (2024), Theorem 1.9 / Theorem 3.7]],
  or alternatively
  [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709(c1)]])*.
  Fix $X = 2^k$ ($k \ge 1$) and any integer budget $B(k) \ge 1$. Retain from
  every positive odd source $z < X$ the first $B(k)$ consecutive $F$-edges of
  its positive $3 x + 1$ orbit (including vertices above $X$, and optionally
  one extra genuine $F$-edge at pure-bank terminals $z + 1 = 2^d$). Form weak
  components of the union of retained edges, counting each original odd source
  in $\{1, 3, \dots, X - 1\}$ once, and let $s_2(2^k, B(k))$ be the
  second-largest component source count ($0$ if at most one component exists).
  1. For every fixed fertile odd $y$, there exist $a_y > 0$ and $k_y \ge 1$
     such that for all $k \ge k_y$ and every budget $B(k) \ge 1$, the observed
     weak component of $y$ contains at least $a_y 2^k$ original odd sources
     (attaining the optimal exponent $1$).
  2. Consequently, for every sequence of integer budgets $B(k) \ge 1$,
     $\liminf_{k \to \infty} s_2(2^k, B(k)) / 2^k = 0$ implies that every
     positive integer reaches $1$ (excluding both nontrivial positive cycles
     and divergent orbits; the premise is open).

- **(b) Simultaneous-time pair fusion, full-family gate equivalence, and
  omitted-branch-$13$ obstruction**
  *(relative to
  [[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]],
  [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709(c1)]],
  and
  [[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_index|L13734(c1)]])*.
  1. *(Simultaneous-time pair-fusion bound)* For $c \in \{1, -1\}$, on the
     `L1000` fair primitive-pair kernel $s = (d, I)$ with
     $G(s) = \sqrt{|I|/(1 + 3^{|d|})}$ and absorption time $\tau$ at $(0, 0)$,
     $\Pr_s(\tau > t) \ll (1 + |d| + G(s))/\sqrt{1 + t}$ uniformly in $s$ and
     $t \ge 0$. Consequently, for all integers $h \ge 1$ and $k \ge 1$, on a
     complete period of $2^k$ consecutive integers the probability that
     $(n, n + h)$ have not reached the same integer at the same shortcut time
     with the same cumulative odd counts by step $k$ is at most
     $C \min\{1, \sqrt{(1 + \ln(1 + h))/k}\}$ with an absolute constant
     $C > 0$. On positive endpoints below $R = 2^k$, this bounds the failure
     count divided by $R$ (conditioning uses denominator $R - h - 1$ when
     positive). Independently resampling the lowest $s$ bits of a uniform start
     in $[0, R)$ (with $0$ padded) fails to balanced-fuse by step $k$ with
     probability $\varepsilon_{k, s} = O(\sqrt{(1 + s)/k} + 1/R)$.
  2. *(Full-family gate equivalence)* For $c = 1$, put
     $s := \lfloor \sqrt{k} \rfloor$, $L := 2^s$, $\eta := k^{-1/8}$, and tile
     $[0, R)$ into aligned blocks of width $L$. Mark every positive start $< R$
     hitting $1$ by step $6 k$ within $H = R^3$ (automatic on $T_1$), with $0$
     unmarked; write $p_k$ for the total marked fraction and $d_k$ for the
     fraction of blocks with mark density $< \eta$. Then
     $d_k = 1 - p_k + O(k^{-1/8})$. Fixing $C_0 > 0$ and sufficiently large
     $D = D(C_0)$ from Step 1 of `L13734(c1)`'s proof, putting
     $M := \lfloor k^D \rfloor$, and letting $J_k(z, t)$ count positive starts
     $< R$ whose first entry into $[1, M]$ occurs at $z$ at shortcut time
     $t \ge 0$, along any sequence $k \to \infty$ the three conditions
     $d_k \to 0$, $p_k \to 1$, and
     $R^{-1}\sum_{t=0}^{5 k}\sum_{z \le M} J_k(z, t)\mathbf{1}_{\{\tau_1(z) > 6 k - t\}} \to 0$
     are equivalent; holding on any cofinal sequence implies every positive
     integer reaches $1$ via the fixed-target predecessor floor (the
     full-family coverage limit is open).
  3. *(Omitted-branch-$13$ obstruction)* For any fixed fertile odd vertex $v$
     on $T_1$, writing $A(v) := \{n \ge 1 : T_1^j(n) = v\text{ for some }j \ge 0\}$,
     at most $O((\sqrt{3})^k)$ starts hit $v$ by step $k$, so any witness
     catalogue $W_k$ omitting $A(v)$ (or overlapping $A(v)$ in $o(\eta R)$
     starts) satisfies
     $\Pr_I(|W_k \cap I|/L < \eta) \ge |A(v) \cap [1, R)|/R - (\varepsilon_{k, s} + O((\sqrt{3}/2)^k))/(2\eta) - o(1)$,
     whose $\liminf$ is strictly positive by `L13709(c1)` ($\ge c_{\mathrm{ann}}/v$).
     In particular, every start visiting $v = 13$ enters $1$ along
     $13 \to 20 \to 10 \to 5 \to 8 \to 4 \to 2 \to 1$ with reverse first-hit
     odd gaps $(4, 3)$ summing to $7$ (preserved by initial dyadic dilations),
     whereas every selected word of
     [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
     (85)–(91) (built from
     [[research/g2_divergence/positive_density_constant/entropy_route/s09_common_total_routing|s09]]
     §9.1's two-gap blocks of odd total $1 + 2 \cdot 3^{327501}$ and `s14`
     §14.5's first-hit proof) is a first-hit word whose last-two-gap sum is
     $1 + 2 \cdot 3^{327501} \ne 7$. Hence the selected `s14` family (with all
     initial dyadic dilations) omits $A(13)$ and cannot satisfy $d_k \to 0$
     cofinally.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) establishes the exact optimal exponent $1$ for observed weak-component
source mass per fixed fertile root $y$ already at budget $B(k) = 1$: every
intermediate odd run boundary staying below $X$ pays its own outgoing $F$-edge
independently, so boxed linear predecessor counts concatenate into a single
observed component of size $\ge a_y X$ without any personal-deadline
requirement. Consequently, even a cofinal $o(X)$ upper bound on the runner-up
component $s_2(2^k, 1)$ suffices for the full Collatz conjecture (both
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] and
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]).

Clause (b) upgrades `L1000`'s fixed-state near-$1/2$ survival tail to the
log-free uniform bound $(1 + |d| + G(s))/\sqrt{1 + t}$, yielding the exact
simultaneous-time balanced-fusion bound $O(\min\{1, \sqrt{(1 + \ln(1 + h))/k}\})$
across arbitrary spatial shifts $h$ on $c = \pm 1$. Because balanced fusion
locks both endpoints to the same future (and the $H = R^3$ box is automatic on
$T_1$ for $6 k$ hits of $1$), short-block coverage ($d_k \to 0$), full global
$6 k$ density ($p_k \to 1$), and the polynomial-pool first-entry gate
(using `L13734(c1)`'s one-endpoint arrival bound) are all equivalent along any
sequence $k \to \infty$ — and each implies full Collatz on a cofinal sequence.
Simultaneously, balanced fusion turns any omitted fertile branch $A(v)$ into a
positive-density block-deficiency obstruction: because `s14` (85)–(91) fixes
its last-two-gap sum to $1 + 2 \cdot 3^{327501} \ne 7$, the entire selected
`s14` catalogue misses $A(13)$ and cannot satisfy $d_k \to 0$ cofinally, even
with the $6 k$ clock dropped.

## What it does not give

- **No unconditional proof of `L526`, `L529`, or full Collatz.** Both
  implications to full Collatz rest on open premises: cofinal
  $s_2(2^k, B(k)) = o(2^k)$ in Clause (a2), and cofinal $d_k \to 0$ / $p_k \to 1$
  / vanishing pool-entrance defect in Clause (b2).
- **No transfer of Clause (b1) to $3 x + 5$ or $5 x + 1$.** On $3 x + 5$, the
  primitive intercept is multiplied by a unit mod $5$ at every transition, so
  balanced fusion is identically impossible whenever $5 \nmid h$; on $5 x + 1$,
  the square-root contraction constant $(\sqrt{1/2} + \sqrt{5/2})/2 > 1$ breaks
  the initial moment contraction.
- **No proof of $s_2(2^k, 1)$ upper bounds from delayed-descent root counts
  alone.** On $3 x - 1$, both disjoint cycle basins $B(1)$ and $B(5)$ carry
  linear one-edge observed components (under the signed transfer of the
  selected-cylinder input via nonperiodic parents $11 \to 1$ and $107 \to 5$).

## Standing

Proved, tier 0 (author-recorded by Plasma AI). Clause (a) is proved via
[[../library/lau_2026_explicit_positive_lower_density/theorem_1_3|Lau (2026), Theorem 1.3]]
(preprint v2; claims checked against print, with an external Lean check on
record) and
[[../library/inselmann_2024_approximation_collatz_map/theorem_3_7|Inselmann (2024), Theorem 1.9 / Theorem 3.7]]
(arXiv v3; one independent proof reading on record), and alternatively via
`L13709(c1)` (relative to Vandehey-free `s02`/`s04`/`s08`/`s14.1`–`14.3`).
Clause (b1) is self-contained given `L1000`'s kernel/Lyapunov inputs; Clauses
(b2)–(b3) depend on `L1000`, `L13709(c1)`, and `L13734(c1)` (with the
omitted-suffix check in (b3) reading only the definition of `s09` §9.1 and
`s14` §§14.4–14.5).

**Dependency roles.**

- [[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]]:
  supplies the fair primitive-pair kernel $P_c$ ($c = \pm 1$), holding clock
  $h_0$, moment contraction $P G \le \kappa G + 1/\sqrt{2}$, Lyapunov function
  $V$, and finite-set accessibility used in Clause (b1).
- [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709]]:
  Clause (c1) supplies the annular boxed predecessor floor
  $\#A(v, X) \ge c_{\mathrm{ann}} X / v$ for fertile $v$ used in the alternate
  proof of Clause (a1), the full-Collatz deduction in Clause (b2), and the
  positive lower floor on $|A(v) \cap [1, R)|/R$ in Clause (b3).
- [[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_index|L13734]]:
  Step 1 of Clause (c1)'s proof supplies the one-endpoint pool-arrival bound on
  $[2^j, 2^{j+1})$ into $[1, j^D]$ by $\lfloor K_* j + C_0 \sqrt{j \ln j} \rfloor$
  used to prove equivalence with the entrance gate in Clause (b2).

## How to verify

Read [the proof page](_proof.md), then run the verification driver from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/evidence/main.py
```

Default (full) mode runs in under six seconds and verifies all 256-bit
`flint.arb` boxing/contraction inequalities, all aligned fertile parents up to
$y < 500$ plus signed $3 x - 1$ parents, exact one-edge weak-component ranks
for $3 x + 1, 3 x - 1, 3 x + 5$ at $k = 10, 14, 16$, exact fair-kernel vs.
complete-period balanced fusion across all four maps ($k = 10, 12, 14, 16$;
gaps $h = 1, 5, 15$, including the $3 x + 5$ mod-$5$ veto), the branch-$13$
suffix/predecessor bounds, and the exact branch-$13$ deficient-block censuses
at $k = 16$ and $k = 18$. Pass `--quick` (under two seconds) to run through
$k = 14$ for components/fusion and $k = 16$ for the branch-$13$ census.

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Bound either the runner-up component mass $s_2(2^k, B(k))$ (e.g., via
      second moments of last-exit loads) or the slow-head pool-entrance weight
      $R^{-1}\sum_{t \le 5 k}\sum_{z \le M} J_k(z, t)\mathbf{1}_{\{\tau_1(z) > 6 k - t\}}$
      toward
      [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] and
      [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
