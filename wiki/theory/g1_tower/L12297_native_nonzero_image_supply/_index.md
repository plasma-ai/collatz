---
name: theory/g1_tower/L12297_native_nonzero_image_supply
title: Short native contacts supply nonzero original images
desc: Division by 3z-2 preserves the complete contact order and strictly lowers coefficient cost, so elementary counting supplies cheap nonzero images without supplying a nonroot value.
tags: []
sources: []
id: L12297
statement: |
  Let F be an integral formal power series and n>=3. Let K_n consist
  of integral P(z,Y)=sum_(j=0)^4 Q_j(z)Y^j with deg Q_0<=n-1,
  deg Q_j<=n-2 for j>=1, and P(z,F)=O(z^(2n-2)). Count only the
  coefficient 1-norm of Q_1,...,Q_4 and set
  J_P(X)=3^(n-1)P(2/3,-X). The minimum nonzero coefficient cost
  in K_n equals the minimum cost with J_P not the zero polynomial.
  Every zero-image nonzero P can be divided integrally by 3z-2,
  at the same contact order and within the same native caps, with
  strictly smaller counted cost. If F has nonnegative coefficients
  and sum_(l<2n-2)c_l(2/3)^l=O_F(n^a) for a fixed a>=0, then at
  every sufficiently large n there is such a nonzero-image P with
  log2||q||_1 <= ((log2(3)-1)/2)n+O_F,a(log n).
  On any fixed divergent positive shortcut source this price is below
  the L12288 coefficient allowance for all sufficiently large n.
  This does not assert J_P(C)!=0: the integer consumer forces these
  nonzero images to vanish at that same source C.
status: proved
tier: 0
depends_on: [L11053, L12288, L12290]
created: 2026-10-29T17:24:00Z
updated: 2026-10-29T17:28:23Z
---

# Short native contacts supply nonzero original images

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12297_native_nonzero_image_supply/_proof|_proof]]: Exact integral division contracts the counted norm at unchanged contact order; a finite box count then gives the native coefficient exponent.

***

**Standing.** Author-recorded proof, tier 0. No independent verification
or solution of L527 is asserted.

The [proof](_proof.md) removes the zero-polynomial-image obstruction to
homogeneous short-vector existence. It does not remove the fixed-source
root obstruction. The image is selected jointly with its representative;
no bound is asserted for a prescribed full image fiber.

**Dependency roles.**
[[theory/g1_tower/L12290_native_image_jet_cokernel/_index|L12290 identifies the exact same-order zero-image kernel]].
[[theory/g1_tower/L11053_distinct_odd_source_price/_index|L11053 supplies the polynomial real prefix bound on one divergent positive orbit]].
[[theory/g1_tower/L12288_native_dyadic_profile_content/_index|L12288 supplies the original value divisor, complete head price and integer capture below the allowance]].
The coefficient existence proof is an elementary box count and needs no
independent-vector or kernel-basis version of Siegel's lemma.

## Roadmap

The stated supply result is established at author standing. Selecting a
nonroot among inexpensive original images remains the open link in
[[research/spine_potential/g1_tower_kill_l527/native_image_fibers|the complete native-image argument]].
