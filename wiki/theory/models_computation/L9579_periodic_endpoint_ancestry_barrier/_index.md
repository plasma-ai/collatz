---
name: theory/models_computation/L9579_periodic_endpoint_ancestry_barrier
desc: "A negative rational comparison cycle bounds every whole-cylinder native ancestry floor on its constant input cylinders."
tags: []
sources: []
id: L9579
statement: |
  Let p=3^h>q=2^b with 0<h<b, d>=0 integral, A>0 integral and
  3 not dividing A, and C integral. Fix e in {0,1}. Suppose
  g*=-(d+e)/(p-q) and Y*=A g*+C=-m0/(p-q)<0 is a literal rational
  shortcut periodic point with a b-step, h-odd return word. On the
  length-t input cylinder e^t of qg'=pg+d+epsilon, let Y_t=A g_t+C.
  For every native word v whose inverse F(g)=T_v^{-1}(Y_t(g))=u g+c
  is integral on that whole cylinder, u is bounded below by a positive
  constant independent of t and v, and (1-c)/u is bounded above by a
  finite constant independent of t and v. In the case (p,q,d,A,C,e)
  =(9,8,0,2,-5,0), the exact minimum slope is 2 and the exact largest
  positivity floor is 3 at every t>=1. These are certificate-class
  obstructions, not exclusions of positive infinite integer sources.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:56:33Z
updated: 2026-10-28T23:07:01Z
---

# theory/models_computation/L9579_periodic_endpoint_ancestry_barrier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9579_periodic_endpoint_ancestry_barrier/_proof|_proof]]: A negative rational comparison cycle bounds every whole-cylinder native ancestry floor on its constant input cylinders.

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
