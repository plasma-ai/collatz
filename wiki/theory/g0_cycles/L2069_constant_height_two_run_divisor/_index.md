---
name: theory/g0_cycles/L2069_constant_height_two_run_divisor
desc: "Actual cyclic order yields a divisor for two equal normal runs separated by adjacent return counts."
tags: []
sources: []
id: L2069
statement: |
  Use the fixed affine words and positive parameters of L2068.
  For m,n>=1, let P=p^m, Q=q^m, R=r^n, S=s^n,
  D=Q^2 S^2 s-P^2 R^2 r and
  Theta=PRr T_n+QS T_(n+1).
  A positive ordinary integer source for C^m Q0^n C^m Q0^(n+1)
  has D>0, Z=JQ Theta/D and D | J(s-r)(p^m-q^m).
  In particular all m,n in this family are excluded for the forcing-31
  control of L2068, using L328 with its published-source qualification.
  Its diagonal m=n also has an elementary exclusion without L328.
  Equal normal counts are a hypothesis; arbitrary interleavings and
  unit-forcing source exclusion are not conclusions.
status: proved
tier: 0
depends_on: [L2068, L328]
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:12:26Z
---

# theory/g0_cycles/L2069_constant_height_two_run_divisor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2069_constant_height_two_run_divisor/_proof|_proof]]: Proof of L2069: two exact eliminations preserve the cyclic order and cancel only powers of two and three.

***

The [proof](_proof.md) uses the actual order of the four runs.
[[theory/g0_cycles/L2068_constant_height_grouped_winding_divisor/_index|L2068 supplies the affine setting and explicit control words]].
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the tail cutoff]],
with its independently reviewed normalization and unverified-in-corpus
published source proof.

**Verification.** Author-recorded, tier 0; no independent review or formal
verification is asserted. The
[[research/g0_cycles/global_large_reversal_returns/winding_order/evidence/_index|exact evidence]]
checks both elimination identities and the all-count certificates.

## Roadmap

The stated family is proved. The
[[research/g0_cycles/global_large_reversal_returns/winding_order/_index|research sketch]]
keeps the independent-count and arbitrary-alternation complements open.
