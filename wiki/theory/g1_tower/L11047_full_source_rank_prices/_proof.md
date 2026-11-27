---
name: theory/g1_tower/L11047_full_source_rank_prices/_proof
desc: "Exact finite certificate reduction and regeneration domain."
tags: []
sources: []
created: 2026-10-28T23:02:30Z
updated: 2026-10-28T23:02:30Z
---

# theory/g1_tower/L11047_full_source_rank_prices/_proof

The exact input domain is
`research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/assets/finite_cases.json`.
Every row names its family, order, start or contact, actual degree, exact
valuation, and full norm bit length. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/finite_prices|finite-price
tables and scope]] describe the construction. This is a finite computational
proposition, whose certificate reduction is as follows.

1. Form each entry as a rational polynomial in the original X using the
   explicit formulas of L11045-L11046, or the exact head/rank replacements
   of L11049 and L11051. Clear each entire row with its positive common
   denominator. Fraction-free Bareiss polynomial elimination checks every
   exact division. The rank-one affine family also has a direct cofactor
   calculation, and the replay checks its full coefficient pair.
2. Divide the gcd of all integer coefficients, choose positive leading
   sign, and compute the degree and the sum of their absolute values.
   No subset of coefficient content or projected norm is substituted.
3. Independently compose the literal prefix1110 and every complete block
   1^(7+5j+epsilon_j)0(11010)^(5+j), through the required binary precision.
   The tail valuation bound makes the residue exact. A fresh valuation
   precision beyond each claimed V gives a nonzero residue with exactly
   that valuation. Compare it with the explicit series residue.
4. For the signed rows, rebuild the full two-dimensional source congruence
   lattice, apply exact Gauss operations, check its determinant, and examine
   exactly the stated coprime reduced coordinates in [-4,4]. Reconstruct
   each retained output from its two original polynomial vectors and its
   complete gcd. There is no assertion of a global optimum outside this
   finite strip.
5. The replay proves each root guard by positive coefficients or an exact
   Sturm chain and includes polynomials with positive or repeated roots
   as negative controls. The current 58 retained rows all have positive
   coefficients. The sign-conjugate head determinants and literal signed
   and quinary cycles are separate controls, not members of the claim's
   formal source family.

The entry point freshly generates all polynomials and signed witnesses
before reading them back. It compares every stated finite field with the
compact input table and checks all58 rows. Generated success output is not
an input or a certificate retained in place of the calculation. All checks
use explicit failure paths, including under Python optimization.

If H is an integer norm bit length and the valuation is V, then

    (V-H)/degree < gain <= (V-H+1)/degree.

The non-power-of-two norms in the four displayed signed examples give
the weaker closed-open intervals in the statement. The exact replay also
retains the full integer norms, so these intervals do not depend on a
floating-point logarithm. Repeated constructions may yield the same
polynomial; the count is not a count of distinct auxiliary polynomials.
