---
name: theory/models_computation/pair_trace/L6076_guarded_two_block_trigger
desc: "A 72-symbol two-block cylinder has a literal gain-four joining head, and every pure-110 prehistory has an explicit stronger head."
tags: []
sources: []
id: L6076
statement: |
  Let T(n)=n/2 for even n and (3n+1)/2 for odd n. Let w and v be
  respectively the 72- and 67-symbol words displayed in the proof.
  Every positive integer whose initial parity word is w has incoming
  source m=(27n+103)/32 with T^67(m)=T^72(n), and source b=(n+1)/4
  with T^70(b)=T^72(n). Both are positive and below n; their clock gains
  are 32/27 and 4. More generally, for every k>=0 and every positive
  source n with prefix (110)^k w, the full incoming word 1^(3+2k)v
  has source b_k=(n+5)/2^(k+2)-1, joins the original endpoint,
  has the same odd count 48+2k and clock gain 2^(k+2), and satisfies
  0<b_k<n. Every nonempty original prefix has clock at least one.
  This is a cylinder family, not an all-start supplier.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:46:53Z
---

# theory/models_computation/pair_trace/L6076_guarded_two_block_trigger

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6076_guarded_two_block_trigger/_proof|_proof]]: Proof with full integer guards and the exact scope of the construction.

[[theory/models_computation/pair_trace/L6076_guarded_two_block_trigger/evidence/_index|evidence/]]: Exact arithmetic checks of the retained words, guards, constants and controls.

***

The [proof](_proof.md) gives the stated construction with the complete
positive-integer source guard.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/_index|two-block transport sketch]] places this
result in the original-completion argument and keeps its missing coverage
input explicit.

## Verification

Author-recorded, tier 0; no independent review or formal verification.
The [evidence](evidence/_index.md) checks the exact trigger carries, five positive source lifts, all incoming parities,
eight members of the proved pure-run family, twenty mixed-prefix prices,
and rejection by both native control maps.
Finite checks do not establish a universal source supplier.

## Roadmap

The stated result is proved at author standing. Fixed-source coverage,
the original signed occupation bound, and all-start JOIN remain open.
