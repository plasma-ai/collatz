---
name: theory/models_computation/L493_m5_survival_lower_bound
desc: |
  L493 (m5_survival_lower_bound): all-k positive survival for
  m = 5 -- the never-dip class fraction N5(k)/2^k of the shortcut
  rigs T_{5,b} is non-increasing and bounded below by an explicit
  positive rational c5 (display ~0.17319) for every k >= 1, by an
  exact weight (supermartingale) bound on the death ledger with
  jump census from the single integer inequality 2^30 < 5^13 and
  exact base point k0 = 600. b-blind: holds verbatim for 5n-1;
  bounded away from convergence. Proved.
tags: []
sources: []
id: L493
statement: |
  Fix the shortcut-form cousin family T_{m,b} (n odd -> (mn + b)/2,
  n even -> n/2; b odd) at m = 5, and the survival structure of L47
  (nu_5, driving word s, excess vectors g_j, counts N_5(k)). Let
  f(k) = N_5(k)/2^k be the never-dipped class fraction mod 2^k --
  by L48 the same rational for b = +1 and b = -1. Then f is
  non-increasing, and with D the exact rational tail bound of the
  proof (the weight-contraction bound at weight c = 17/13, jump
  census from the integer inequality 2^30 < 5^13, base point
  k0 = 600) and c5 = f(600) - D, the constant c5 is positive and
  f(k) >= c5 > 0 for EVERY k >= 1 (c5 is an explicit positive
  rational, printed exactly by the evidence; display ~0.17319).
  Labels, binding: b-blind (L48) -- holds verbatim for the 5n-1
  rig; positive survival at every fixed level is a density
  statement about classes mod 2^k and neither asserts nor implies
  that any orbit diverges. [map: shortcut cousin family T_{5,b}]
status: proved
tier: 0
depends_on: [L47, L48]
created: 2026-07-23T17:00:00Z
updated: 2026-10-07T20:32:50Z
---

# theory/models_computation/L493_m5_survival_lower_bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L493_m5_survival_lower_bound/_proof|_proof]]: Proof of L493 (m5 survival lower bound): the death ledger from
the L47 sum identities, the geometric weight at c = 17/13 with
its per-step contraction laws, the 13-per-30-window jump census
from 2^30 < 5^13, the block bound and geometric tail, and the
exact base point k0 = 600; with the remark that the mechanism
provably cannot run at m = 3 for any weight.

[[theory/models_computation/L493_m5_survival_lower_bound/evidence/_index|evidence/]]: Machine evidence for L493: the full certificate recomputed from
the definitions -- DP to k0 = 600 with the exact death ledger, the
weight laws at c = 17/13, the census (I3, the nu_5 floor identity,
the 13-per-30-window law), the tail assembly with the gate
D < f(600), exact c5, the block-bound spot check, and two mutation
legs. Exact integer and Fraction arithmetic; quick ~0.6 s, full
~0.6 s.

***

**Significance.** The lower half of the m = 3 vs m = 5 survival gap
([[theory/models_computation/L492_survival_spectral_gap/_index|L492]]): at
m = 5 a positive fraction of residue classes never dips, at every
level, forever. The proof mechanism is the interesting part: the
death ledger of
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47]] (iv)
says the never-dip decay is exactly the boundary mass g_j(0) shed at
jump levels; a geometric weight V_j = sum_e g_j(e) c^{-e} at
c = 17/13 dominates that boundary mass and contracts at non-jumps
faster than it can grow at jumps, because jumps are rare -- at most
13 per 30 consecutive levels, an exact census equivalent to the
single integer inequality 2^30 < 5^13 (log_5 2 < 13/30). The
criticality behind the census is theta_5 = log_5 2 < 1/2; the same
mechanism provably cannot certify positive survival at m = 3 for ANY
weight c > 0 (see the remark in [_proof.md](_proof.md)): for c > 1
because theta_3 = log_3 2 > 1/2, and for 0 < c <= 1 because the m = 3
upper bound
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]]
blocks the certifying gate. The gap claim consumes the floor
f(k) >= c5 > 0, not the size of c5, and reads this dichotomy as the
mechanism behind the gap. The all-k statement rests on a
per-level ledger, per-step weight inequalities, and the all-k
census; the k <= 600 table enters only as the exact base point
f(600) -- finite data feeding an all-k induction, never evidence for
one.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the survival-spectra lane this claim floors: the
m = 5 half of the area's cousin-family gap, and the criticality
dichotomy behind it]].

**How to verify.** Run `evidence/main.py` (`--quick` ~0.6 s, full
~0.6 s; exact integer and Fraction arithmetic only). It recomputes the
DP to k0 = 600, verifies the death ledger and monotonicity at every
level, verifies the exact weight laws per level (equality at
non-jumps, the bound at jumps, g_j(0) <= V_j), certifies the census
identity nu_5(k) = floor(k log_5 2) + 1 by integer comparisons and
the 13-per-30-window bound on the computed range plus the integer
inequality 2^30 < 5^13, assembles X, B(r), S13, and D exactly,
checks the gate D < f(600), prints exact c5, checks f(k) >= c5 for
every k <= 600 and the block bound on a spot range, and runs
mutation legs (a tightened census threshold must be violated on
range; a sub-unit weight must fail the gate).

**Standing.** Proved (see [_proof.md](_proof.md)). Machine evidence green in
quick and full modes; quick mode runs the full k0 = 600 pipeline (the
statement's base point is not negotiable) and reduces only auxiliary sweep
ranges. The constant c5 is not sharp: the limit of f(k), which exists because f
is non-increasing and bounded below, is not pinned by this page, and the
verifier's deep-k estimates place it near 0.176026, about 1.6 percent above c5;
sharpening lives behind the
[[research/models_computation/m5_survival_lower_bound_l493/doors/c5_sharpness/_index|c5_sharpness]]
door and is not needed by any consumer in this tree. Author-recorded (tier 0):
the retained verification material is a reviewer harness -- the
statement-driven checker `iv_l433.py`, committed verbatim, with its gate
wrapper `run.py` and a provenance note -- kept under
[[theory/models_computation/L493_m5_survival_lower_bound/evidence/verify/_index|evidence/verify/]]
as a runnable second-route leg without a report, grade or subject revision, so
it confers no tier; the consumed premises L47 and L48 read tier 1 in the live
ledger, each on the refutation review filed under its own
`evidence/verify/refutation_review/` (both promoted from tier 0 to tier 1 on
2026-09-18).
This card describes the fresh-context refutation review that produced that
harness:
the review re-implemented the survival machinery from the statement text alone
(frozen before any author surface was opened), re-derived the drop identity
f(j+1) = f(j) - [s_{j+1} = 1] g_j(0)/2^{j+1} exactly to k <= 3000 with its own
g-recursion, computed f(600) exactly and independently, and closed the every-k
quantifier without the proof's own constant D: the census hinge 2^30 < 5^13, a
cap of 13 jumps per 30-window (proved from floor((j+30) theta') -
floor(j theta') <= ceil(30 theta') = 13), and its own reciprocal-weight
potential with the exact window contraction 30^30 < 2^30 13^13 17^17 bound the
total tail beyond k = 3000 by 2.1e-12, giving f(k) >= c5 + 2.834e-3 there, while
exact arithmetic pins f(k) >= c5 at every k <= 3000. The statement-fidelity
delta (the m = 3 mechanism remark demoted from statement to proof) was re-judged
and loses no strength any consumer relies on; the author evidence ran green in
both modes and the b-blind label was confirmed within
[[theory/models_computation/L48_b_blindness_theorem/_index|L48's clause-(i)
scope, the theorem that lets the statement name both signs of b at once]] --
nothing refuted. No record of that review (revision, scope, verdict, grade) is
retained. No Lean declaration exists for this claim in this tree.

## Roadmap

- [x] Proved: f is non-increasing and f(k) >= c5 > 0 for every k >= 1,
  with c5 an explicit positive rational (display ~0.17319); b-blind per
  L48; author-recorded (tier 0).
- [x] The described fresh-context review re-derived the survival
  machinery from the frozen statement and closed the every-k quantifier
  with its own reciprocal-weight potential; no record of that review is
  retained.
- [x] Evidence green in quick and full modes; the independent second
  route is preserved runnable under evidence/verify (a leg, not a
  record).
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The retained
  checker and gate wrapper there are a leg, not a report.
- [ ] Sharpen c5 toward the limiting fraction (the verifier's deep-k estimates
  place the limit near 0.176026) --
  [[research/models_computation/m5_survival_lower_bound_l493/doors/c5_sharpness/_index|c5_sharpness]]
  (dormant; open only with a named consumer).

**Next:**

1. Nothing until a consumer needs a sharper constant; then enter through
   the c5_sharpness door, census slack first (the door ranks it the
   largest).

## Research

Approaches and exploratory work concerning L493 are collected in
[[research/models_computation/m5_survival_lower_bound_l493/_index|its research collection]].
