---
name: theory/models_computation/L11243_integral_source_zero_division
title: "Integral source-zero division and polynomial-height quadratic images"
desc: "Universal source zeros divide out integrally at unchanged contact, giving a polynomial coefficient bound for a nonzero source polynomial; actual-source nonvanishing remains separate."
tags: []
sources: []
id: "L11243"
statement: "Let p>q>0 be coprime integers, R=p-q, J>=1, D=J+1 and K=2J. Let e be binary, with a one among e_0,...,e_(D-1), and define qY_(i+1)=pY_i+R e_i, Y_0=X, and phi_i(z)=sum_(k>=0)e_(i+k)z^k. In the integral formal image V_D of homogeneous quadratics in phi_0,...,phi_D, every universally source-zero element divides by q-pz inside V_D with unchanged contact and triple coefficient norm contracted by at least p-q. There exists an integral homogeneous quadratic Q of contact at least K, with Q(Y(X)) a nonzero polynomial and norm1(Q)<=6(J+1)(J+2)^2(4J+5)[12J(J+1)+1]^2; no Hankel assumption is required. This does not assert Q(Y(y_0))!=0. Under invertible H_J, the common polynomial divisor of all once-divided source-zero contact-K images divides the product of two independent adjacent contact-J and contact-(J+1) affine source filters, as specified in the proof. No positive-root exclusion or affordable useful family is asserted."
status: "proved"
tier: 0
depends_on: ["L11240", "L11241"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:25:28Z
---

# Integral source-zero division and polynomial-height quadratic images

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11243_integral_source_zero_division/_proof|_proof]]: An integral formal basis survives removal of the universal factor q-pz; a pigeonhole argument bounds a surviving polynomial without supplying its actual nonvanishing.

[[theory/models_computation/L11243_integral_source_zero_division/evidence/_index|evidence/]]: Forty integral divisions, native and fixed-source zero witnesses, 6793 finite root guards, ten adjacent products and 3057 recurrence continuations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
integral division, finite pigeonhole bound and adjacent-root reduction.
The [evidence](evidence/_index.md) checks division identities and exact
counterexamples to identifying polynomial survival with usefulness.
No independent examination or Lean proof is held.

**Dependency roles.**
[[theory/models_computation/L11241_integral_quadratic_source_quotient/_index|L11241 supplies the saturated integral toric coordinates]]
used to reconstruct the quotient without losing a denominator.
[[theory/models_computation/L11240_homogeneous_source_images/_index|L11240 supplies the linear source-image isomorphism at an invertible Hankel block]]
used only in the adjacent-root reduction. The polynomial-height existence
statement itself does not require such a block.

The coefficient bound is polynomial in J. Its source image may still
vanish at the fixed positive original. A retained native quadratic has
contact four, no remaining universal factor, a nonzero source polynomial
and value zero at n=9195131161000615. Short nonzero polynomials on the
fixed ceiling-3/2 source 7 also vanish there.

The
[[research/models_computation/source_arithmetic_tools/logarithms/homogeneous_contacts|useful-height sketch]]
therefore retains a separate nonvanishing obligation. A family whose
images have no common zero at the actual native source would repair it
only after its integer coefficient costs have also been paid.

## Roadmap

[[theory/models_computation/L11244_cofinal_useful_contact_families/_index|L11244 supplies such a whole useful family at contact 2J-1]]
on every normal H_J, with all integer inverse costs explicit. Its
cofinal affordable coefficient bound remains open. At the original
contact 2J, the stronger common-root exclusion is not asserted here.
