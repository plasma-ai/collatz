---
name: theory/g0_cycles/L9052_finite_boundary_coset
desc: "A complete finite search for one fixed smooth boundary-map coset on a complete binary source."
tags: []
sources: []
id: L9052
statement: |
  Fix a nonconstant binary word w=product_i 1^r_i 2^n_i with
  r_i,n_i>=1, total length K and total exponent A, and a positive
  integer p coprime to 6. Consider affine boundary maps with positive slopes
  b_i(x)=1+p 2^u_i 3^(-s_i)(x-1), u_i,s_i integers, and nonempty
  positive-exponent words Y_i satisfying
  T_(Y_i) b_i=b_(i+1) T_(1^r_i 2^n_i) cyclically in one source turn.
  Up to moving leading target twos to the preceding target piece,
  every such identity has u_i in {0,1} and 1-r_i<=s_i<=n_(i-1).
  All normalized identities are found by the finite deterministic
  algorithm in the proof, which follows each virtual trajectory for
  at most K odd steps. Every closed target has the same K,A as w.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:08:14Z
---

# theory/g0_cycles/L9052_finite_boundary_coset

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9052_finite_boundary_coset/_proof|_proof]]: Boundary normalization, exact source-dependent denominator bounds and a finite transition algorithm.

[[theory/g0_cycles/L9052_finite_boundary_coset/evidence/_index|evidence/]]: Seven complete fixed-coset searches, exact affine certificates, rotations, repetitions and native controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the normalization, finite bounds and exhaustive transition rule.
The [evidence](evidence/_index.md) replays the explicit finite instances.

The scope fixes the anchor one, the multiplier p and the source cuts.
It does not classify all affine target constructions, maps with extra
odd denominator primes, or numerical full-gcd targets. In particular,
failure in this class does not exclude an ordinary cycle or refute a
source-conditioned recursion.

For the source with run pairs (1,17),(14,20), the class p=614269 has
no closed identity, whereas p=93997 has a strict one. For the source
(1,15),(22,53),(2,15),(4,14),(3,13), p=4338091 has no closed identity.
These finite conclusions exhaust the stated classes, without a cutoff
on the original boundary-state exponents.

The [research account](../../../research/g0_cycles/recursive_denominator_targets/two_anchor_cores.md)
uses this test to distinguish a missing state from a failure of a fixed
multiplier. Arbitrary binary and nonbinary ordinary suppliers remain open.

## Roadmap

The scoped finite reduction is complete at author standing. Source-conditioned
choice of p, other anchors and direct complete-divisor targets remain outside it.
