---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate
desc: |
  Dormant door: what "the dominant eigenvalue of the survival
  structure" can honestly mean. The transfer structure is an
  aperiodic two-matrix cocycle, not a single matrix; the growth
  rate of N_m(k) is a Lyapunov quantity. Holds the C-finiteness
  question for N_3, the entropy-form rate conjecture, and the
  periodic-approximant program (owned by sibling claims), with the
  effective-Diophantine input named as the missing ingredient.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:00:00Z
updated: 2026-09-15T01:59:40Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate

[[research/models_computation/survival_sturmian_cocycle_l47/doors/_index|..]]

[[research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/mather_language_lift|mather_language_lift]]: Finite-memory language lift for the Morris variational interface: a
first-letter-labelled higher-block graph with one matrix block per edge
reproduces the constrained finite-length norm suprema of the memory-m
outer language exactly. Morris Theorem 2.1 applies, and the outer rates
decrease to the constrained rate. Records the zero-growth case, the
absence of a uniform memory bound over all languages, and the periodic
comparison and consumer identifications still missing for L47.

***

**Dormant** (nothing wrong; the honest algebraic results live in
sibling claims, and nobody is pushing the questions below).

**The obstruction.** The driving word s is the characteristic
Sturmian word of slope log_m 2, which is irrational -- so the
transfer structure is a genuine COCYCLE: products
M_{s_k} ... M_{s_2} along an aperiodic word. No fixed finite matrix
generates the sequence N_m(k) by its powers, and the growth rate of
N_m(k) is a Lyapunov/large-deviation quantity of the cocycle, not
any single matrix's Perron root.

**Open questions this door holds.**

- **C-finiteness of N_3.** Whether ANY fixed matrix or linear
  recurrence with constant coefficients generates the exact
  sequence N_3(k) is open in both directions -- nonexistence is NOT
  asserted; the aperiodicity of s blocks only the transfer-matrix
  construction above, not every conceivable recurrence.
- **Entropy-form rate conjecture (working heuristic, not a
  claim).** For m = 3 the expected rate is 2^{H(log_3 2)} with H
  the binary entropy in log_2 units -- an entropy, not an algebraic
  number; for m = 5 the rate is exactly 2 with positive surviving
  fraction
  ([[theory/models_computation/L493_m5_survival_lower_bound/_index|L493]]).
  The dichotomy is the criticality of log_m 2 vs 1/2 (subcritical
  needed-ones-density at m = 5, supercritical at m = 3).
- **Periodic-vs-aperiodic comparison.** The rational-slope periodic
  approximants (continued-fraction convergents of log_m 2) have
  genuine Perron data converging to the true rate; certified
  two-sided brackets and the approximant family are sibling-cluster
  claims (the CF spectral family and truncated ladder pages, with
  the m = 3 rate pinned two-sidedly by the growth floor and upper
  bound claims). No inequality between any periodic root and the
  aperiodic rate is proved anywhere in the corpus. The missing
  input has a name: effective Diophantine control on the slope --
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
  (held in g1_tower) bounds every CF-denominator step of
  log_2 3 effectively -- control that transfers elementarily to
  the slope log_m 2 at m = 3, the reciprocal of log2 3, whose CF
  prepends a zero to log2 3's -- which is the shape of ingredient an
  effective periodic-vs-aperiodic comparison would consume. Caveat
  from the reopening record on
  [[theory/models_computation/L492_survival_spectral_gap/_index|L492]]:
  Lyapunov-rate effectivity for non-commuting Sturmian-driven
  cocycles demands more than discrepancy control -- there is no
  effective Kingman theorem to lean on.

**What opening it would take.** Either a proof or refutation of
C-finiteness for N_3 (pure combinatorics on words is the likely
terrain), or an effective comparison mechanism consuming L328, which
L492's reopening record gates behind its own cheap kill computation.
