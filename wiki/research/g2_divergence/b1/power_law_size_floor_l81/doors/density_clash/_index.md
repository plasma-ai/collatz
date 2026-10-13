---
name: research/g2_divergence/b1/power_law_size_floor_l81/doors/density_clash
desc: |
  Open door: push the uniform floor exponent theta to 1 (positive
  lower density of B somewhere) and pair it with a density ceiling on
  B to conclude B is empty; Mazur claims the exponent half (positive
  lower density of a nonempty B) ineffectively, and no zero-density
  statement about B is known.
  Fenced twice: counting-grade inputs alone cannot force that ceiling
  (relabeling covariance + two-track witness), and the missing
  invariant is +1-specific -- the named candidate is excursion
  control.
tags: []
sources: []
status: open
created: 2026-07-23T20:55:00Z
updated: 2026-10-07T20:39:22Z
---

# research/g2_divergence/b1/power_law_size_floor_l81/doors/density_clash

[[research/g2_divergence/b1/power_law_size_floor_l81/doors/_index|..]]

***

The terminal target this claim points at: if the floor exponent theta
could be pushed to 1 -- positive lower density of B somewhere -- then
any statement that B has density zero would make nonemptiness of B
contradictory, and B would be proved empty. No such statement is
known. The classical density results (Terras and Everett: finite
stopping time for almost all n; Allouche and Korec: almost all orbits
dip below n^theta) bound stopping times and orbit minima, not B, and
L49 shows that the axioms carrying Terras- and Korec-type consequences
prove no density bound on a bad set. Tao's almost-bounded-values
[[../library/tao_2019_almost_all_orbits/theorem_1_3|Theorem 1.3]]
(arXiv:1909.03562v7, page 3) is in logarithmic density, and Tao's Remark 1.4 on
the same page calls even a bound Col_min(N) <= C_0 for almost all N likely
almost as hard as the full conjecture, with heuristics that a single orbit
avoiding small values would be met by a positive-density set of N. A
zero-density theorem for B would say that almost all integers reach 1, which is
open. So the gap to a contradiction is two things: the exponent (L81's theta =
9/40 and the sharpened 27/64 of
[[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104]] are far
from 1) and a density ceiling on B, which is itself open.

The exponent half has a claimed answer outside the ladder.
[[../library/mazur_2026_positive_lower_density_predecessors/corollary_1_2|Mazur's
predecessor-density corollary]] (claims checked; an unrefereed preprint
whose Lean development is not built here) gives a nonempty B positive
lower natural density, with a constant that is not effective and does
not come from a uniform floor. If it holds, the clash needs only the
ceiling: any zero-density statement about B, even lower natural
density zero, would prove B empty. The ceiling is therefore as hard as
the conjecture, and the fences below, which bound what can force it,
are unchanged. A certified uniform theta still matters to the ladder
for its effective constants, not to this clash.

Two fences bound what can walk through this door:

- **Covariance fence
  ([[theory/g2_divergence/b1/L53_relabeling_covariance/_index|L53]], the
  relabeling lemma).** Uniform-theta counting floors transfer
  under strictly increasing relabelings of bounded linear
  distortion, with the exponent preserved and the constant degraded
  by at most a factor 2 lambda; L53 records the consequence below at
  inform grade, outside its claim --
  so any argument reaching a density conclusion from floor-grade
  input alone would transfer to relabeled systems where the
  conclusion is false. An exponent-only route cannot close the gap.
- **Two-track fence
  ([[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]], the
  witness construction).** A two-track witness system matches the
  counting-grade statistics while carrying a model-internal bad set
  of positive lower density -- so no argument consuming only
  counting-grade/statistics-grade inputs (L49's Ax1-Ax3, with or
  without Ax-P) can force ANY nontrivial density ceiling on the bad
  set. The missing input is +1-specific.

The named candidate for that missing +1-specific invariant is
**excursion control**: an upper bound on
#{n <= x in Pred(m) : the odd chain from n to m exceeds x} -- a
within-window bound alone is known insufficient, and the drift
identity of
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]] (parity
words above the floor)
is the natural in-corpus language for pricing an excursion, which IS a
positive-drift segment above scale. Two other faces of plausibly the
same invariant are on record: relabeling-covariance-breaking and
+1-specificity of basin-density control; whether the three faces are
one invariant is open.

This door is the mission shape the size-floor family exists to
serve, with the fences telling any entrant exactly which input
grades are already known to be insufficient.
