---
name: theory/models_computation/L495_truncated_spectral_ladder/_proof
desc: |
  Proof of L495: each per-rung assertion reduces to a finite family
  of exact integer or rational comparisons -- Sturm isolation and
  primitivity give the simple dominant root (L494's Lemma D), zero
  Sturm count above R gives the strict envelope, interval separation
  gives strict rung monotonicity, cross-multiplied interval powers
  give the per-rung gap, and the placement rows are exact 65th-power
  comparisons of certified data.
tags: []
sources: []
created: 2026-07-23T17:40:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L495_truncated_spectral_ladder/_proof

[[theory/models_computation/L495_truncated_spectral_ladder/_index|..]]

***

Throughout, [[theory/models_computation/L494_cf_spectral_family/_index|L494]]
supplies the framework and four lemmas: exact CF digit extraction
(its Lemma A), compression domination of truncated products (its
Lemma B), the envelope identity making R(p,q) exactly rational (its
Lemma C), and Sturm-plus-Perron-Frobenius isolation of the simple
dominant root (its Lemma D). Everything below is a finite
computation whose every comparison is between integers or exact
rationals; the evidence executes all of it in full, so the proof
obligations here are only that each certificate implies the claimed
per-rung assertion.

**(i) Exact spectral data.** For each listed (p/q, E) the block
product Q(p/q, E) is a nonnegative integer matrix. Its
characteristic polynomial is computed by fraction-free Bareiss
determinants at E+2 integer points followed by exact Lagrange
interpolation, and independently by Faddeev-LeVerrier over
Fractions; agreement of the two routes guards each against the
other, and monicity with degree E+1 is asserted directly. The
isolating interval [lo, hi] carries Sturm count exactly 1 on
(lo, hi] with no roots above hi below the row-sum bound (which
dominates the spectral radius, hence every positive real root), so
it contains precisely the largest real root r_E. A primitivity
exponent t with Q^t entrywise positive is certified at every listed
rung by exact powering of the support pattern (with a minimality
guard Q^(t-1) not positive on the first rung of each ladder);
Perron-Frobenius then makes r_E the simple dominant eigenvalue,
r_E = rho(Q(p/q, E)). This tightens the source material of this
claim, which asserted primitivity only where an exponent had been
recorded: the certified runs produce one at every rung.

**(ii) Strict envelope.** R(p,q) is exactly rational (L494 Lemma C)
and hi < R is a rational comparison, so r_E <= hi < R would already
suffice; the certificate additionally verifies chi(R) != 0 and that
the Sturm count on (R, hi0] is zero for the Cauchy bound
hi0 = 1 + sum |coeffs| >= every real root. Hence no root of chi lies
in [R, hi0], and r_E < R strictly. (The non-strict all-heights
bracket rho(Q(p/q, E')) <= R for every E' is L494's; strictness per
rung is what this claim adds.)

**(iii) Strict rung monotonicity.** For consecutive rungs E < E' of
a ladder, L494's compression domination gives r_E <= r_{E'}
structurally (the E-truncated flows are a subflow of the
E'-truncated ones). The certificate refines both isolating
intervals by Sturm-guided bisection until hi_E < lo_{E'}; since
r_E <= hi_E and lo_{E'} <= r_{E'} with r_{E'} in (lo_{E'}, hi_{E'}],
separation certifies r_E < r_{E'} strictly. Separation was reached
at every consecutive pair of every listed ladder; the reversed-order
comparison fails everywhere, guarding the comparison's direction.

**(iv) Per-rung gap.** For positive reals,
r_{3,E}^(1/65) < r_{5,E}^(1/7) iff r_{3,E}^7 < r_{5,E}^65 (raise
both sides to the 455th power, the lcm of the periods). Since
r_{3,E} <= hi_{3,E} and lo_{5,E} <= r_{5,E}, the verified rational
inequality hi_{3,E}^7 < lo_{5,E}^65 (cross-multiplied big integers)
suffices; the intervals refine until it holds, and it held at every
shared rung E of the flagship ladders. The exponent-swap guard
(hi_{3,E}^65 < lo_{5,E}^7 is false at every rung) certifies the
comparison is not an artifact of mixed powers. The truncated family
thus reproduces the direction of the full m = 3 vs m = 5 survival
gap at every truncation height with exact per-rung constants.

**(v) Slope-only.** The constructor consumes (p, q, E) only: the
step matrices depend on E, the Beatty block and the product on
(p, q). Neither m nor b appears (b-blindness is L494's convention,
from L48). The shared spot convergent 1/2 is accordingly built once
and its rung data serve both rigs -- executable witness in the
evidence, inspection of the constructor for the general assertion.

**(vi) Placement rows.** Each row is a finite set of exact rational
comparisons: a per-step bracket endpoint num/den placed against the
period-65 interval via (num/den)^65 versus lo and hi. The bracket
values are certified data of the bounded-excess fragment family
(carried in the statement; their derivation is that claim's, not
this one's), and the rows assert only where those endpoints fall
relative to the periodic intervals: strictly below for every lower
endpoint, strictly above for every upper endpoint, at every shared
E. No aperiodic-vs-periodic rate inequality follows or is claimed.

Together (i)-(vi) are the full statement; every quantifier in it
ranges over the finite listed sets, so the executed certificates
constitute the proof.
