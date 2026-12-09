---
name: theory/models_computation/L11242_lift_index_and_useful_quotient
title: "Toric lift indices and a complete useful source quotient"
desc: "The exact toric saturation index pays elimination; a rank-two quotient gives useful integer lifts with the full covering and source costs."
tags: []
sources: []
id: "L11242"
statement: "For the native mixed contact matrix of L11241 at D=J+1, K=2J and invertible H_J, write A=[T U;V W]=[B C] with J toric columns B and invertible T. The projection Gamma of ker_Z(A) onto the adjacent coordinates has finite index in Gamma_0=ker_Z(W-VT^(-1)U), and [Gamma_0:Gamma] divides D_B=[span_Q(B) intersect Z^(2J):BZ^J], which divides |det T|. Both indices equal three for J=5 and word 0010110111000101. In the whole mixed lattice Lambda, let Z be the rank-J kernel of the affine source map, pi orthogonal projection off span(Z), lambda_2 the second minimum of pi(Lambda), and R_Z^2=(1/4)sum_i norm2(z_i^*)^2 for any basis of Z. There are two lifts generating Lambda/Z with mixed coefficient norm2 at most sqrt(lambda_2^2+R_Z^2), hence quadratic norm1 at most 371 sqrt(3J+2)sqrt(lambda_2^2+R_Z^2). Their affine images are independent, so at least one is nonzero at each unchanged source. A uniform cofinal upper bound on this paid metric is not asserted."
status: "proved"
tier: 0
depends_on: ["L11241"]
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Toric lift indices and a complete useful source quotient

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11242_lift_index_and_useful_quotient/_proof|_proof]]: An exact sequence pays toric elimination; Gauss reduction and nearest-plane lifting price the entire rank-two source quotient.

[[theory/models_computation/L11242_lift_index_and_useful_quotient/evidence/_index|evidence/]]: Complete indices, full integer left inverses, two nontrivial-index witnesses, and seven useful quotient lifts with original prices.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
the exact lattice index and a conditional metric supplier. The
[evidence](evidence/_index.md) checks complete integer kernels, native
endpoints and primitive original prices. No independent review or Lean
proof is held.

**Dependency role.**
[[theory/models_computation/L11241_integral_quadratic_source_quotient/_index|L11241 supplies the integral mixed generators, source ranks and primitive original price]].
The present index and quotient arguments retain the whole integer lattice;
neither rational elimination nor saturation is free.

The odd index-three example rules out treating a binary unit determinant
as an integral inverse. Conversely, the quotient construction works even
when that index is nontrivial. It needs no cofinal primitivity hypothesis.
The remaining input is quantitative: the second quotient minimum and
the cost of lifting through the entire source-zero lattice.

The
[[research/models_computation/source_arithmetic_tools/logarithms/homogeneous_contacts|cofinal useful-height sketch]]
states the exact sufficient native rate. Finite changing-source rows do
not establish it.

## Roadmap

The stated toric saturation index and rank-two quotient lift theorem are closed at author standing (tier 0; no independent review or Lean formalization). Bounding the second quotient minimum and source-zero lifting cost in [[research/models_computation/source_arithmetic_tools/logarithms/homogeneous_contacts|the cofinal useful-height sketch]] remains open.
