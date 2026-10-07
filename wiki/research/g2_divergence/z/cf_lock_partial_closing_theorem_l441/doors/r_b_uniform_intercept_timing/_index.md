---
name: research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_b_uniform_intercept_timing
desc: |
  The (R-b) residual: the uniform-intercept timing lemma -- for
  every intercept gamma and every certified supercritical rung,
  some rotation of the rung profile tracks W_gamma with defect
  count <= F0 + 2(L+1)^2/(h h'), F0 absolute. The three-distance
  shape, the engineered 12-cell intercept battery (best-rotation
  defects <= 4, zero ambiguous letters), and what a proof closes:
  the full family only with a multiplicative window demand. Open.
tags: []
sources: []
status: open
created: 2026-07-24T01:05:00Z
updated: 2026-10-07T20:30:51Z
---

# research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_b_uniform_intercept_timing

[[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/_index|..]]

***

**The exact open statement.** For every gamma in [0,1) and every
certified supercritical rung (h, q) with successor (h', q'), SOME
rotation of the rung profile has defect count <= F0 +
2(L+1)^2/(h h') on [0, L) against W_gamma(n) = floor((n+1) beta +
gamma) - floor(n beta + gamma), with an absolute constant F0. This
is the full-family supply lemma. The claim's Lemma S is its
gamma = 0 analog with the aligned rotation, but not an instance of the
displayed bound: Lemma S proves d(L) <= 2(L+1)^2/(h h') + 4(L+1)/h' + 2,
whose linear term no absolute F0 absorbs for all L, so Lemma S does
not supply even the gamma = 0 case of the displayed form. Since
every tail of a slope-beta mechanical word is again one (shifting
by s sends gamma to {gamma + s beta}), uniformity in gamma subsumes
all orbit tails.

**Why it should be true (shape, not proof).** The statement is
three-distance-shaped: the orbit {n beta + gamma} visits the h
cells cut by the rung's lattice with gap structure governed by the
three-distance theorem, and the aligned-phase argument of the
claim's Lemma S is the gamma = 0 case of a rotation-selection
argument (choose the rotation whose cut phase best matches gamma).
Classical machinery for statements of exactly this shape exists in
the literature; it is NOT consumed in-tree -- this door is a fence,
not a citation.

**Battery evidence (engineered, exact).** Twelve (gamma, rung)
cells: gamma in {0, 1/2, 1/3, 5/8, (h-q)/h - 2^-20,
(h-q)/h + 2^-20} at (19, 12) on [0, 63) and (84, 53) on [0, 483).
Letters of W_gamma are computed with the two-sided certified
bracket 665/1054 < beta < 15601/24727 (an exact-rational
enclosure); a letter is ambiguous if the bracket floors disagree.
Realized: best-rotation defects <= 4 in every cell, ZERO ambiguous
letters -- the (h - q)/h +- 2^-20 cells are engineered to sit at
the profile's phase boundary, and even there a rotation tracks.
Re-verified in this claim's `evidence/main.py` (S6). Unmeasured:
the longest-defect-free-run form of the statement (a run-length
rather than defect-count timing lemma), flagged as an alternative
formulation no battery has probed.

**Cross-claim edge.** The splice program prices the same gap as its M3 leg
(growth clause / run form) on the sibling budget claim's
[[research/g2_divergence/z/rotation_constant_budget_l363/doors/m3_full_family/_index|m3_full_family]]
door -- that door carries the composition-side pricing (what the composed
closure needs from M3), this one carries the lock-side mathematics (the exact
lemma shape Theorem L would consume); cross-linked, not duplicated.

**What closing yields.** With (R-b) at an absolute F0, the chained
defect floor (the same wall supplier, pinned on the claim page)
kills a slope-beta mechanical word on any window [0, L) whose defect
count d satisfies 2^{L-d} > (D 2^{b0} + c_max)^{d+1} -- all
intercepts, hence all orbit tails, at every scale where such a
window fits below the successor. Since d may reach
F0 + 2(L+1)^2/(h h'), such a window is at least (F0+1) times the
bit length bits(D 2^{b0} + c_max) that (R-a) prices at zero defects,
so the sibling door's additive availability is not enough by itself:
the
[[research/g2_divergence/z/rotation_constant_budget_l363/doors/m3_full_family/_index|m3_full_family]]
door prices the gap as M3-a's recurring multiplicative growth
clause, which no effective irrationality measure supplies, or as
M3-b's defect-free run form, and records the F0-offset quadratic
supply route as infeasible on the whole certified ladder. (Corrected
2026-10-07: this paragraph and the gloss on Lemma S above formerly
read the face as closing in full on (R-a) alone and Lemma S as the
F0 = 2 instance of the displayed bound.)
