---
name: research/g0_cycles/t_equals_f_l371/leads/schedule_deviation_form
desc: |
  Lead (exact reformulation + sharp vacuity): in schedule-deviation
  coordinates d_j = i_j - c(j-1), c = log_{3/2} 3, the corner budget
  functional is B_k = sum (2/3)^{d_j} identically, no-descent is the
  ballot floor d_j > c - 1, and (3/2)^{c-1} = 2 EXACTLY -- the T = F
  window pinch can never bound a terminal even-step run (weight decay
  and maximal deviation descent cancel identically). The mechanism
  behind the census route's residue-decidable inventory. Tier 0; lead
  language, no claim row.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T05:41:06Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/t_equals_f_l371/leads/schedule_deviation_form

[[research/g0_cycles/t_equals_f_l371/leads/_index|..]]

[[research/g0_cycles/t_equals_f_l371/leads/schedule_deviation_form/evidence/_index|evidence/]]: Exact-integer checks for the schedule-deviation lead: the even-step
count identity f_{i_j} = i_j - (j-1) on all odd starts below 2^12 to
depth 40, the D = 100 window-pinch tail count
(119,663,505,913,402,451,337 even steps lag by > 100), and the
forced-lag integer certificate pair at D = 112 / 113. The identity
(3/2)^{c-1} = 2 needs no computation (algebra, stated on the lead).

***

**Statement (lead).** Let a shortcut word's even-step times be
i_1 < i_2 < …, let c := log_{3/2} 3 = 2.709511291351455…, and define the
schedule deviation d_j := i_j − c(j−1). Then, identically,

    B_k = sum_{j : i_j < k} (2/3)^{d_j}        for every prefix length k,

by pure algebra: f_{i_j} = i_j − (j−1) (the j-th even step has seen j−1
evens), so 2^{i_j}/3^{f_{i_j}} = 3^{j−1}(2/3)^{i_j} = (2/3)^{i_j − c(j−1)}
since (3/2)^c = 3 by definition of c. Consequences at the
[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/_index|corner cell]],
all exact:

- **Ballot floor.** "No prefix descent" ⟺ e_k < k/c at every k ⟺
  d_j > c − 1 = 1.709511… at every j (the binding checks sit right after
  each even step; odd steps only relax 2^k vs 3^{f_k}).
- **Window pinch.** B_A = (x+1)/T with x ∈ (T, X*] gives
  B_A ∈ (1, (X*+1)/t_0], so #{j : d_j ≤ D} ≤ ((X*+1)/t_0)·(3/2)^D for
  every D ≥ 0, with (X*+1)/t_0 = 1.5339169160… Exact-integer corollaries
  at the cell's E = A − K = 120287136981023372109 even steps, both
  certified by pure integer arithmetic (no floating point): at least
  119,663,505,913,402,451,337 ≥ 1.196635e20 of the E even steps have
  d_j > 100 (⌊(X*+1)·3^100/(t_0·2^100)⌋ = 623,631,067,620,920,772 bounds
  #{j : d_j ≤ 100}, and E minus that bound is the count displayed);
  and some even step has d_j > 112 (certificate:
  (X*+1)·3^112/(t_0·2^112) < E exactly; at D = 113 the inequality
  fails). Float display of the true crossover:
  log_{3/2}(E·t_0/(X*+1)) = 112.9778812…, so "some d_j > 112.97" — NOT
  "≥ 112.98".
- **The exact cancellation (the point of the lead).** Even-step gaps
  are ≥ 1, so d_j ≤ d_{j+1} + (c−1) (backward Lipschitz). A terminal
  run of m even steps therefore has all d ≤ d_E + (c−1)m, and the pinch
  gives m ≤ 1.534·(3/2)^{d_E}·(3/2)^{(c−1)m} = 1.534·(3/2)^{d_E}·2^m,
  because **(3/2)^{c−1} = 2 exactly** ((3/2)^c = 3, divide by 3/2).
  Satisfied for every m: the weight decay and the maximal
  deviation-descent rate cancel identically, so **the window pinch
  cannot bound the length of a terminal even-step run**. That is the
  exact scope — one deduction forbidden — and it is the mechanism
  behind the
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/_index|census
  route]]'s "residue-decidable inventory" observation.

**Scope (binding).**

- It does NOT say the budget cut is powerless: the ballot condition
  alone leaves ≈ 2^{0.9500h} words (binary entropy at even-step density
  1/c = 0.3690) against the measured 2^{0.857h} surviving classes — the
  budget cut buys ≈ 2^{−0.093h}, which is what the certified 150×
  window reduction is made of.
- NOT claimed: that the cancellation explains the measured growth rate
  (1.8113, drifting to 1.82306) or the cost exponent; whether the 2 in
  (3/2)^{c−1} = 2 and the binary tree's branching 2 are the same 2 is
  an OPEN question, recorded as such.
- What it points at: the next ingredient is integrality-grade —
  Δ | b_A is not a prefix predicate at any depth (mod 3 it is fixed by
  the trailing even-step pattern) — the sibling
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/corner_integrality_path/_index|corner_integrality_path]]'s
  g1.
