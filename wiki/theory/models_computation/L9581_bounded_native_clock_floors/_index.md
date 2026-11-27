---
name: theory/models_computation/L9581_bounded_native_clock_floors
desc: "A positive lower bound on all intermediate inverse slopes and a bounded native block length bound every endpoint-ancestry floor."
tags: []
sources: []
id: L9581
statement: |
  Let qY'=pY+D_e, p>q>0, D_e>=0, and Y=A g+C with A>0.
  Starting from F_0(Y)=Y, form F_(j+1)=T_w^{-1} composed with F_j
  composed with (pY+D_e)/q, where w is a native shortcut word of
  length n<=N. Write F_j(Y)=a_j Y+c_j. If every intermediate
  a_j>=eta>0, then every terminal positivity floor on g is at most
  [eta^(-1)-C+2^N/(6 eta (1-q/p))]/A.
  For the E_9 comparison q=8,p=9,D_e=5+2e,Y=2g-5 and length-three
  native blocks, a_j=3^s_j with s_j>=-K implies the bound
  (13*3^K+5)/2. If a whole-cylinder certificate has s_j>=0 at every
  three-step boundary, its floor is at most 3. No bound is asserted
  when intermediate slopes tend to zero or block lengths grow.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:56:33Z
updated: 2026-10-28T23:07:01Z
---

# theory/models_computation/L9581_bounded_native_clock_floors

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9581_bounded_native_clock_floors/_proof|_proof]]: A positive lower bound on all intermediate inverse slopes and a bounded native block length bound every endpoint-ancestry floor.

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
