---
name: g0_cycles/L337_necklace_gcd_package/leads/perpetuity_quasimorphism_direction
desc: |
  Open lead: the stationary real primitive is a Kesten perpetuity
  with E[A] = 1 -- Cauchy-type 1/t tails make logarithmic density
  the natural scale -- and the twin's primitive is -X in law, so
  the Bernoulli-generic layer is odd under the sign flip;
  sign-seeing instruments must be cone-sensitive: quasimorphisms.
  The (rho, D) package and ladder Wronskian are the Collatz analog
  of the Rademacher/Dedekind reciprocity data. Files beside the
  dead Hecke-Mahler route, not a reopening.
tags: []
sources: []
status: open
created: 2026-07-27T00:00:00Z
updated: 2026-07-27T00:00:00Z
---

# g0_cycles/L337_necklace_gcd_package/leads/perpetuity_quasimorphism_direction

[[g0_cycles/L337_necklace_gcd_package/leads/_index|..]]

***

**Status: open.**

**Mechanism.** The stationary real primitive of the size cocycle is
a Kesten perpetuity X = AX + B with
E[A] = (1/2)(3/2) + (1/2)(1/2) = 1 exactly, so the Kesten-Goldie
tail exponent is kappa = 1: Cauchy-type 1/t tails, infinite mean.
Two consequences.

(a) Consonance: 1/t tails make logarithmic density the natural
scale -- a mechanism-level account, held nowhere else in this tree,
of why Tao's almost-all theorem (arXiv:1909.03562, in-library)
lands in logarithmic density.

(b) Refutation: the recursion is linear, so the twin's primitive
(B -> -B) is exactly -X in law -- the entire Bernoulli-generic
layer is odd under the sign flip. No stationary, measure-theoretic,
or generic-cocycle instrument sees the sign-site; a sign-seeing
instrument must be cone-sensitive -- positivity, bounded/ordered
cohomology, quasimorphisms. Cone data in the sense of
[[wall/sign_datum/L146_additive_sign_datum/_index|L146]] and
[[wall/sign_datum/L154_signed_term_stress_test/_index|L154]],
distinct from the letter-order "order data" of
[[wall/wallk/L273_anchored_census_transport/_index|L273]], which is
proved sign-blind.

**Precedent.** The Rademacher quasimorphism on PSL(2, Z), whose
periodic data are the Dedekind sums with a reciprocity law along
the Euclid/CF ladder (Barge-Ghys) -- the one classical
bounded-cohomology object over a shift-like flow with arithmetic
periodic data.

**The observation.** The host package is already the Collatz analog
of that reciprocity data. The mediant covariance
D(uv) = 3^{|v|} D(u) + 2^{E_u} D(v) is the identical bilinear law
as rho's concatenation, so (rho, D) are twin 1-cocycles with the
same twist -- one GL(2) cocycle whose determinant is {2,3}-smooth
-- and the ladder Wronskian
rho_j D_{j-1} - rho_{j-1} D_j = (-1)^j 2^{p_j + p_{j-1} - 2} is a
Dedekind-sum-shaped reciprocity along the CF ladder of log2 3. The
periodic data a candidate quasimorphism must reproduce are
[[wall/wallb/d1/L261_cf_ladder/_index|L261]] Theorem B's cycle
cores with their sign law.

**Relation to the dead route.** The
[[g0_cycles/L337_necklace_gcd_package/routes/critical_hecke_mahler_cocycle/_index|critical_hecke_mahler_cocycle]]
grave killed the CF-lane consumer: coefficient-size rewrites of
rho_j supply neither the (R-a) rung-availability nor the (R-b)
timing data L261's open leg asks for, and the deviation-block
structure is held by
[[g2_divergence/z/L363_rotation_constant_budget/_index|L363]]. Its
recorded obstruction and reopening condition do not price the
bounded-cohomology reading of the same package: this entry files
beside the grave, not as a reopening, and the instrument category
it names -- quasimorphisms on the word monoid -- is not the
consumer the grave buried.

**Upgrade condition.** First verify Kesten-Goldie applicability at
the E[A] = 1 boundary: the precedent literature is published
theory, but the boundary application is unchecked here and is the
first thing to pin. Then define the candidate quasimorphism on the
word monoid from (rho, D), compute its defect against the ladder
Wronskian, and test sign-sensitivity on the twin cycle words. Kill
test, recorded in advance: if the defect is a coboundary in the
bounded cohomology of the shift, this entry dies and its grave
files beside critical_hecke_mahler_cocycle.
