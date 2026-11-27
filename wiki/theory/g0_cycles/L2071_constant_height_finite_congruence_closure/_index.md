---
name: theory/g0_cycles/L2071_constant_height_finite_congruence_closure
desc: "Every finite ordinary-value modulus admits an odd repeated paired lift of a rational closed integer-difference word."
tags: []
sources: []
id: L2071
statement: |
  Let H>=1, B=2^H and d be odd. Let W be a nonempty actual closed
  integer-difference word U' = epsilon(3U-d(B-1))/2^e, with
  e=nu_2(3U-d(B-1)) and reversals permitted only for e>H.
  Suppose W has odd reversal parity and a rational closed ordinary pair
  satisfying 0<Y<X<B^2Y at every phase. Write its ordinary return
  f(Y)=(NY+K)/Q, N=3^t, Q=2^a, K integral, D=Q-N.
  For every positive integer L there is an odd j and an exact positive
  integer paired trajectory following W^j, with all literal valuations,
  whose final pair is congruent to its initial pair modulo L.
  The two labels are not asserted to lie on one closed orbit.
  If Q>N, the lift can be chosen with its final smaller value strictly
  below its initial one. For an odd prime p|D with v_p(K)<v_p(D),
  the fixed congruence for f^j modulo p^k is solvable exactly when
  v_p(j)+v_p(K)>=k.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:12:26Z
---

# theory/g0_cycles/L2071_constant_height_finite_congruence_closure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2071_constant_height_finite_congruence_closure/_proof|_proof]]: Proof of L2071: integer ordinary affine maps, odd prime-power repetition, and a positive CRT lift with sufficient binary precision.

***

The [proof](_proof.md) retains exact difference states, common positive
paired segments and every literal branch. The repetition count may depend
on the modulus. Endpoint equality and membership in one closed ordinary
orbit are not supplied.

**Verification.** Author-recorded, tier 0; no independent review or formal
verification is asserted. The
[[research/g0_cycles/global_large_reversal_returns/winding_order/evidence/_index|exact evidence]]
checks positive paired lifts of up to 49923 letters, the denominator-prime
threshold and the signed and multiplier-five controls.

## Roadmap

The theorem is proved. It obstructs finite residue-only repairs with
unrestricted period. It does not obstruct
[[theory/g0_cycles/L2063_constant_height_contracting_lattice_reduction/_index|the finite graph of bounded actual ordinary values]],
an exact minimum condition on a closed orbit, or unbounded divisibility
arguments in the
[[research/g0_cycles/global_large_reversal_returns/winding_order/_index|complete-return sketch]].
