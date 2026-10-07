---
name: research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_a_canonical_availability
desc: |
  The (R-a) residual: C_canon(b0), rung availability beyond the
  certified ladder -- an explicit CF-growth condition on L3 (a
  recurring lower bound on successor word-lengths against the
  constant budget). What no irrationality measure can supply, why
  the sibling A = 3 budget collapses the multiplicative term to
  additive form, and what a G2'-Z-type growth certification would
  close. Open.
tags: []
sources: []
status: open
created: 2026-07-24T01:05:00Z
updated: 2026-10-07T22:34:36Z
---

# research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_a_canonical_availability

[[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/_index|..]]

***

**The exact open statement.** C_canon(b0) for b0 > 23683: some
supercritical rung (h, q) with successor (h', q') satisfies
h' - 2 >= bits(D 2^{b0} + c_max) + 2 -- equivalently, Theorem L's
window is long enough to price the scale. The recorded sufficient
form is h' >= max(h + b0 + 6 - floor(log2 q'), 2h - q + 6). The
first (additive-in-b0) term is served for every b0 by the CF
recursion h_{k+1} - h_k >= h_{k-1} -> infinity; the entire content
of the door is the SECOND term: a recurring multiplicative lower
bound (h' >~ 1.37 h at supercritical rungs) that no in-tree
statement forces at uncertified rungs.

**The measure correction (carried, never silent).** An earlier line
of the source record claimed any finite irrationality measure for
L3 satisfies this condition. That is false as stated, and the
correction is part of this claim's record: a finite-measure UPPER
bound on convergent growth serves rung AVAILABILITY in the weak
sense (no giant gaps -- rungs exist near every scale) but bounds
how LARGE successor denominators can be, never how large they must
recurringly BE; it supplies neither the second term above nor the
timing lemma of the sibling door. The refined question is exactly
(R-a) + (R-b), and at Theorem L's window h' - 2 both branches are
live: (I) if a recurring growth certification holds (e.g. infinitely
many partial quotients >= 2 at supercritical positions, with scale
coverage), C_canon holds for all b0 and the canonical core closes at
all scales; (II) absent it, Theorem L closes the canonical core
exactly to b0 = 23683, with (R-a) the named open inequality.

**Dissolved in the values form.**
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583
(tier 0) records (R-a) as dissolved, not proved: its long plateau raises
the shifted window from h' - 2 to h + h' - 2 at every supercritical rung,
both terms of the sufficient form above are artifacts of the shorter
window, and the requirement collapses to h' >= max(B + 2, 8), served at
every value scale with no CF-growth hypothesis]]. The inequality at
window h' - 2 stays open as stated; the canonical kill at every scale
no longer waits on it, at L583's author-recorded standing.

**The budget refinement (cross-claim, load-bearing for the splice
route).** The multiplicative term exists because the crude in-claim
bound bits(c_max) <= 2h - q + 1 (~1.37 h) ties the constant budget
to the rung scale. The sibling claim
[[theory/g2_divergence/z/L363_rotation_constant_budget/_index|L363]]
(rotation-constant budget, A = 3 strict) proves c_w <= 3q 3^{q-1}
for EVERY rotation, i.e. bits(c_max) <= h + ceil(log2(3q)) + 1 --
under it the second term collapses to an additive form served, like
the first, by the CF recursion alone. What remains open under the
budget is not growth but CERTIFICATION: producing the rungs beyond
the ten certified terms at registry grade (the CF of L3 is
computable, so this is per-scale effective work, not a Diophantine
unknown -- exactly how the splice program prices the composed
canonical-core closure, conditional on the verification of this
claim's lemma package). The pre-budget form of the door (genuine
recurring-growth condition) is retained above because this claim's
own proof consumes only the crude bound.

**What closing yields.** C_canon(all b0) plus Theorem L extends the
canonical kill to every value scale: the zero-entropy face of the
divergence problem closes for the canonical intercept
unconditionally. The full family (all intercepts) additionally
needs the sibling door's timing lemma and, since (R-b)'s defect
count makes the serving window at least (F0+1) times the bit length
priced here, more than this door's additive availability: the
[[research/g2_divergence/z/rotation_constant_budget_l363/doors/m3_full_family/_index|m3_full_family]]
door prices it as M3-a's multiplicative growth clause or M3-b's run
form. L583 (tier 0) records (R-b) as dissolved in the values form as
well, through classical Sturmian occurrence at one bit of ceiling.
(Corrected 2026-10-07: this paragraph formerly read the full family
as closing on the timing lemma alone, and the page did not record
L583's dissolution of (R-a).)
