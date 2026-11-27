---
name: theory/models_computation/L9582_native_nine_eighths_pump
desc: "An explicit E_9 native ancestry family has floor (8^k+1)/2, with no uniform occurrence on all formal nonperiodic codes."
tags: []
sources: []
id: L9582
statement: |
  For qg'=9g+epsilon with q=8, use the comparison Y=2g-5 and
  native blocks 0->110, 1->101. Put S=0001111111110011 and
  V=111111111101110001111011100011110111011100001100.
  For k>=0 let h_k=0^(3k)S and v_k=0^(3k)1^(6k)V. Writing T_(h_k)
  for its native block expansion, the exact affine identity is
  T_(v_k)(Y+5-8^k)=T_(h_k)(Y). Both native words have length
  3(3k+16) and 2(3k+16) odd symbols. On the whole prescribed input
  cylinder this gives the integral native predecessor F(g)=2g-8^k;
  if its comparison endpoint is positive, g>=(8^k+1)/2.
  For k>=1 the factors h_k are absent from the nonperiodic Thue-Morse
  binary code, so they have no finite uniform recurrence length on
  all formal nonperiodic codes. No infinite positive-integer source
  or actual-source recurrence theorem is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:56:33Z
updated: 2026-10-28T23:07:01Z
---

# theory/models_computation/L9582_native_nine_eighths_pump

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9582_native_nine_eighths_pump/_proof|_proof]]: An explicit E_9 native ancestry family has floor (8^k+1)/2, with no uniform occurrence on all formal nonperiodic codes.

***

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md); there is no independent verification or Lean proof.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/endpoint_ancestry|The endpoint-ancestry sketch]] explains the
certificate class and the unresolved original-integer exclusion.
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/evidence/_index|Exact executable evidence]] reconstructs the
finite witnesses and checks their original source guards. Finite checks
do not establish the all-scale conclusion; the written proof does.

## Roadmap

The stated result is closed at author standing. It does not settle any
of the three native exclusions or the full boundedness target.
