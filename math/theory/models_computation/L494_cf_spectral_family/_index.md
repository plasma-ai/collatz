---
name: theory/models_computation/L494_cf_spectral_family
desc: |
  L494 (CF spectral family): for each continued-fraction convergent
  p/q of log_m 2 (m in {3, 5}) the slope-p/q periodic rig's
  truncated block transfer product Q(p/q, E) has exact algebraic
  Perron data -- monic integer char poly, Sturm-isolated dominant
  root r_E, certified primitivity -- and the all-heights bracket
  r_E <= rho(Q(p/q, E')) <= R(p,q) = q^q/(p^p (q-p)^(q-p)) with R
  exactly rational. Slope-only layer: no m, no b in the matrices.
tags: []
sources: []
id: L494
statement: |
  Fix the T-form shortcut maps T_{m,b}(n) = n/2 for even n,
  (m n + b)/2 for odd n, at odd m >= 3 (every object below is
  b-blind, L48), write theta' = log_m 2, and take the survival
  vocabulary of L47: the excess ladder with step matrices M_0
  (g'(e) = g(e) + g(e-1)) and M_1 (g'(e) = g(e+1) + g(e), mass at
  excess 0 shed). For a truncation height E let M_0^(E), M_1^(E) be
  their compressions to excess states {0..E} (the flow E -> E+1
  dropped in M_0; the excess-0 down-flow dies in M_1 as always).
  For a rational slope 0 < p/q < 1 in lowest terms let w(p/q) in
  {0,1}^q be the canonical Beatty block
  w_i = floor(ip/q) - floor((i-1)p/q), and let
  Q(p/q, E) = M_(w_q)^(E) ... M_(w_1)^(E) (w_1 applied first).
  Then: (i) the continued fraction of theta' is computed exactly
  (digits by integer power comparisons; no floats), giving the
  convergents with 0 < p/q < 1 -- for m = 3 (CF [0;1,1,1,2,2,3,...])
  the list 1/2, 2/3, 5/8, 12/19, 41/65 up to q <= 65, for m = 5
  (CF [0;2,3,9,...]) the list 1/2, 3/7 up to q <= 7 -- and this
  selection is independently re-characterized as the best rational
  approximations of the second kind; (ii) for each listed p/q and
  each E in {16, 20}, the characteristic polynomial chi of
  Q(p/q, E) is monic integer of degree E+1, a dyadic interval
  [lo, hi] isolates its largest real root r_E (Sturm count exactly
  1), and Q(p/q, E)^t is entrywise positive at a certified exponent
  t, so by Perron-Frobenius r_E is the simple dominant eigenvalue
  and equals rho(Q(p/q, E)); (iii) for every truncation height
  E' >= E, r_E <= rho(Q(p/q, E')) <= R(p,q) :=
  q^q / (p^p (q-p)^(q-p)), with R exactly rational and the upper
  half uniform in E' (weighted-operator-norm mechanism, not finite
  verification); (iv) M_0, M_1, hence Q(p/q, E), chi, and R(p,q)
  depend only on the slope p/q -- not on m and not on b; m enters
  the family exclusively through which slopes arise as convergents
  of log_m 2. Boundary: the aperiodic m = 3 survival growth is a
  cocycle Lyapunov quantity, not the Perron root of any single
  finite matrix in this construction, and NO inequality between any
  periodic r_E or envelope R(p,q) and the aperiodic growth rate is
  claimed in either direction. [map: T-form shortcut; b-blind]
status: proved
tier: 0
depends_on: [L47, L48]
created: 2026-07-23T17:20:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L494_cf_spectral_family

[[theory/models_computation/_index|..]]

[[theory/models_computation/L494_cf_spectral_family/_proof|_proof]]: Proof of L494: exact CF digit extraction by integer power
comparisons (Lemma A), compression domination of truncated block
products (Lemma B), the weighted-operator-norm identity that makes
the all-heights envelope R(p,q) exactly rational (Lemma C), and
Sturm isolation plus Perron-Frobenius primitivity for the simple
dominant root (Lemma D); slope-only dependence by inspection.

[[theory/models_computation/L494_cf_spectral_family/evidence/_index|evidence/]]: Machine evidence for L494: CF digits against a known prefix plus
an independent best-approximation sweep, Beatty blocks, char
polys by two independent routes (Bareiss interpolation vs
Faddeev-LeVerrier), Sturm isolation of the largest root,
primitivity with a minimality guard, strict hi < R envelope
comparisons, the exact norm identity behind R, E-monotonicity,
m-independence of the shared slope, and a letter-swap mutation
leg. Exact arithmetic; quick ~0.3 s, full ~33 s.

***

**Significance.** The only honest form in which "the dominant
eigenvalue" of the survival transfer structure exists. The m = 3
survival counts are driven by an aperiodic Sturmian word, so their
growth is a Lyapunov-type cocycle exponent with no single-matrix
Perron root; what IS exactly algebraic is this family of periodic
rational-slope approximants, whose truncated transfer products carry
explicit integer characteristic polynomials, isolating intervals,
and primitivity certificates, with an exactly rational all-heights
envelope. The claim also pins the shared spectral framework of the
cluster -- the truncated step matrices, the Beatty block, the block
product convention, and the envelope R(p,q) -- which
[[theory/models_computation/L495_truncated_spectral_ladder/_index|L495]] and
[[theory/models_computation/L496_first_dip_automata/_index|L496]]
consume.

**Conventions.** T-form shortcut map throughout; survival, the
excess ladder, the driving word, and the step matrices M_0, M_1 are
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47's,
whose cocycle this family truncates and periodizes]], and
b-blindness is
[[theory/models_computation/L48_b_blindness_theorem/_index|L48, the scope
under which the statement names every odd b at once]]. The
truncation convention is part of
the statement: M_0^(E) drops the flow E -> E+1, M_1^(E) keeps the
excess-0 death. Blocks act with w_1 applied first (rightmost factor
in the product). All spectral data is exact: integer char polys,
dyadic isolating intervals, rational envelopes; decimal renderings
anywhere in this folder are labeled displays, never inputs.

**Scope.** The claim covers the periodic approximant family only.
The numeric proximity of the 12/19 and 41/65 brackets to the
aperiodic two-sided window certified by
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]] and
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]] is
exact data, not a limit theorem: no interlacing or
continuity-in-slope statement is proved here, and any future use of
this family to pin the aperiodic rate must supply the missing
comparison mechanism explicitly (see the doors). The minimal
polynomial of r_E is not factored out of chi: an explicitly
annihilated, Sturm-isolated algebraic number is what dependent
claims consume.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the survival-spectra lane this claim equips: the
exact periodic-approximant spectral data standing in for the
dominant eigenvalue the aperiodic cocycle does not have]].

**How to verify.** Run `evidence/main.py` (quick ~0.3 s at heights
{8, 10} and q <= 8; full ~33 s at the statement's heights {16, 20}
and full convergent lists): CF digits against a hard-coded known
prefix plus the independent best-approximation sweep, Beatty
blocks, characteristic polynomials by two independent routes
(Bareiss-determinant interpolation vs Faddeev-LeVerrier), Sturm
isolation of the largest root, primitivity exponents with a
minimality guard, the strict hi < R envelope comparisons, the exact
norm identity behind R, E-monotonicity of lower endpoints, the
m-independence of the shared slope 1/2, and a mutation leg
(non-rotation letter swap changes the char poly). The all-heights
quantifier in (iii) is carried by the proof's norm and domination
lemmas, not by the finite sweep; see [_proof.md](_proof.md).

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is four short
lemmas -- exact CF digit extraction, compression domination, the weighted-norm
envelope identity, and Sturm-plus-Perron-Frobenius isolation -- with all
arithmetic reduced to integer comparisons. Machine evidence green in quick and
full modes. Author-recorded (tier 0): the retained evidence is the author's
`evidence/main.py` and, under
[[theory/models_computation/L494_cf_spectral_family/evidence/verify/_index|evidence/verify]],
the checker of a fresh-context verification pass with its provenance page -- a
reviewer leg without a report or grade, so it confers no tier. This card
describes that pass, its checker written from the statement text alone and
frozen before any author surface was opened: it re-derived the CF digits by its
own power-comparison state machine and the best-approximation
re-characterization by exact multiplicative distance, recomputed every
characteristic polynomial by Berkowitz (a third route against this page's two)
with entrywise matrix diffs and its own Sturm chains and primitivity
certificates at every statement cell, re-proved the envelope lemma on paper and
spot-verified the all-heights mechanism at heights beyond the grid, ran both
readings of the one textual ambiguity (the excess-0 shed convention) through
every clause — the claim holds under both — extended all clauses to the next
convergents 53/84 and 28/65, and certified chi squarefree at every cell, new
data for the
[[research/models_computation/cf_spectral_family_l494/doors/factor_the_perron_polynomials/_index|factor_the_perron_polynomials]]
door. Its one precision note (the L48 b-blindness citation missing from
depends_on) is folded in. No record of that pass (subject revision, scope,
verdict, grade) is retained; both dependencies, L47 and L48, read tier 1 in the
live ledger, each on the refutation review filed under its own
`evidence/verify/refutation_review/` (both read tier 0 as of
2026-09-18T06:56:03Z). As of 2026-09-18T00:26:09Z the card read tier 1 on that
description alone. No Lean declaration exists for this claim in this tree.

## Roadmap

- [x] Proved: exact CF convergents, per-cell Perron data (monic integer
  chi, Sturm-isolated dominant root, certified primitivity), the exactly
  rational all-heights envelope R(p,q), and slope-only dependence.
- [x] A fresh-context verification pass, described in Standing,
  recomputed every characteristic polynomial by a third route, extended
  all clauses to the next convergents 53/84 and 28/65, and certified chi
  squarefree at every statement cell; its precision note is folded in and
  its checker is retained runnable under `evidence/verify/`, without a
  report or grade.
- [x] Evidence green in quick and full modes; second route preserved
  runnable under evidence/verify.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader, with the
  dependencies L47 and L48 reading tier at least 1 at filing (both read
  tier 1 in the live ledger). The pass described above has none; the
  retained checker is a leg, not a report.
- [ ] Supply the missing periodic-vs-aperiodic comparison mechanism --
  [[research/models_computation/cf_spectral_family_l494/doors/pin_the_aperiodic_rate/_index|pin_the_aperiodic_rate]]
  (dormant); the [[../library/hare_morris_sidorov_theys_2011_finiteness_counterexample/_index|matrix-cocycles shelf
  holds the JSR finiteness counterexample as that door's exact-shape input]],
  unconsumed here.
- [ ] Certified factorization of chi and the minimal polynomial of each r_E --
  [[research/models_computation/cf_spectral_family_l494/doors/factor_the_perron_polynomials/_index|factor_the_perron_polynomials]]
  (dormant; nothing downstream consumes the degree).

**Next:**

1. Of the comparison routes, price common window refinement first: it
   ties the periodic per-window Perron data to L497's column-sum floors
   without needing a limit theorem.
2. Factor chi only when a comparison argument needs conjugate layouts;
   squarefreeness is already settled, so the remaining work is pure
   factoring engineering.

## Research

Approaches and exploratory work concerning L494 are collected in
[[research/models_computation/cf_spectral_family_l494/_index|its research collection]].
