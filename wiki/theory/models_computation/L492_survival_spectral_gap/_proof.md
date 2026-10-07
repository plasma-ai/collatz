---
name: theory/models_computation/L492_survival_spectral_gap/_proof
desc: |
  Proof of L492 (survival spectral gap): assembly of the four
  displayed bounds from L493, subset counting, and the sibling
  m = 3 upper bound; the separation as one exact rational
  comparison; b-blindness of every object via L48; and the
  criticality dichotomy locating the mechanism.
tags: []
sources: []
created: 2026-07-23T17:00:00Z
updated: 2026-10-07T19:26:17Z
---

# theory/models_computation/L492_survival_spectral_gap/_proof

[[theory/models_computation/L492_survival_spectral_gap/_index|..]]

***

**The four bounds.** N5(k) >= c5 2^k is
[[theory/models_computation/L493_m5_survival_lower_bound/_index|L493]].
N5(k) <= 2^k is subset counting: survivor classes are a subset of
all classes mod 2^k. N3(k)^65 <= R^k with R = 65^65/(24^24 41^41)
is L498 (m3_survival_upper_bound, sibling cluster); its
skeleton, for the reader locating the constants: the survival
condition forces a_k >= nu_3(k), the integer inequality
I1: 3^41 < 2^65 gives 41/65 < log_3 2 and hence
65 nu_3(k) >= 41 k + 1, the binomial tail
N3(k) <= sum_{a >= nu_3(k)} C(k, a) is bounded through the
weighted-norm identity at the tail's critical ratio, and the
integer inequality I2: 65^65 < 2^65 24^24 41^41 (equivalently
R < 2^65) closes the 65th-power form. This page consumes the
sibling claim as a dependency; the evidence here re-verifies the
inequality directly at every computed level.

**The separation.** (2^65 / R) > (6721/6500)^65 is one exact
rational comparison -- as integers,
2^65 24^24 41^41 6500^65 > 65^65 6721^65 -- verified by the
evidence by direct cross-multiplication. Raising both sides to the
1/65 power (both positive) gives the display form
(2^65/R)^(1/65) > 6721/6500, i.e. 2/r3 > 6721/6500: at each level
the m = 5 survivor count outgrows the m = 3 bound by more than
~3.5 percent, compounding.

**b-blindness of every object.** N_m, nu_m, the cocycle, R, and c5
are all derived from the L47 structure, so
[[theory/models_computation/L48_b_blindness_theorem/_index|L48]] (i)
applies to each: the entire gap statement holds verbatim with
(3,+1) replaced by (3,-1) and (5,+1) by (5,-1). No object consumes
threshold data, so no step needs a sign annotation.

**The criticality dichotomy (what drives the gap).** The remark in
L493's proof: the weight mechanism certifies positive survival when
the jump density of the driving word stays below 1/2 in the census
sense -- theta_5 = log_5 2 < 13/30 < 1/2 (I3: 2^30 < 5^13) lets it
run at m = 5 -- and cannot run at m = 3 for any weight c > 0:
theta_3 = log_3 2 > 41/65 > 1/2 (I1) defeats every weight c > 1,
and for 0 < c <= 1 the certifying gate fails because the sibling
m = 3 upper bound (L498) forces N3(k)/2^k -> 0. The gap is
m-driven: the multiplier selects the Sturmian slope, the slope's
position against 1/2 selects the regime. No "iff" over general rigs
is claimed -- the dichotomy is proved for this mechanism at these
two multipliers. QED.

**What this page does not assert.** No exact m = 3 rate (the rate
is pinned two-sidedly only through sibling claims); no limit
existence; no periodic-vs-aperiodic comparison; and -- per the
fence on the claim page -- nothing about the convergence of any orbit of any
rig.
