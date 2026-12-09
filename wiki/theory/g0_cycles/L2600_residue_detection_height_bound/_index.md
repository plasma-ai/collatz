---
name: theory/g0_cycles/L2600_residue_detection_height_bound
desc: 'L2600: a nonintegral positive affine cycle violates a single residue floor at every admissible modulus larger than m times its height plus the positive forcing.'
tags: []
sources: []
id: L2600
statement: >-
  Let m>=3 be odd, c a positive integer, and e_i positive integers.
  Suppose the positive rational vector y satisfies
  2^e_i*y_(i+1)=m*y_i+c cyclically. Put E=sum e_i,
  D=2^E-m^K>0, H=max_i y_i, and let q be the common reduced
  denominator. For any positive integer M coprime to q with
  M>m*H+c, let r_i in {0,...,M-1} represent y_i modulo M.
  If r_i<=y_i for every i, then r=y and y is integral.
  Consequently q>1 forces r_i>y_i for at least one i at every
  such M. The bound is independent of q. It detects assumed
  nonintegrality and does not prove that q>1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2600_residue_detection_height_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2600_residue_detection_height_bound/_proof|_proof]]: A residue row is a multiple of the modulus above its negative range, and positivity of the inverse forces every surviving residue to be the actual integer value.

***

The [proof](_proof.md) uses positivity of the inverse closed-row
operator and the least nonnegative residues. It does not enumerate
candidate denominators. For ordinary unit rows, a dyadic modulus
above 3*H+1 suffices to detect a nonintegral source.

**Verification record.** Complete author-recorded proof, tier 0.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/evidence/_index|exact
checker]] reconstructs the retained finite sources and checks the
resulting single-floor failures. It does not independently verify
the universal theorem or certify nonintegrality of every nontrivial
ordinary source.

The theorem also holds for positive multiplier-five sources; its
integer cycles take the allowed integral alternative. Negative-unit
controls have D<0 and do not satisfy the inverse-positivity premise.
The remaining [[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/_index|rank-lift
problem]] is to exclude the integral alternative specifically for
nontrivial positive multiplier-three unit sources.

## Roadmap

The stated residue-detection height bound is closed at author standing (tier 0; no independent review or Lean formalization). Excluding the integral alternative specifically for nontrivial positive multiplier-three unit sources in [[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/_index|the rank-lift sketch]] remains open.
