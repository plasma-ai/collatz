---
name: theory/models_computation/L11241_integral_quadratic_source_quotient
title: "Integral quadratic source lowering and a paid formal quotient"
desc: "Leading-cancelled quadratics lower to linear endpoint forms at polynomial cost; a 3D-1 generator quotient preserves every integer contact and source image."
tags: []
sources: []
id: "L11241"
statement: "Let p>q>0 be coprime integers, R=p-q, r=p/q, D>=2 and e_0,...,e_(D-1) in {0,1}. Define Y_0(X)=X, qY_(i+1)=pY_i+R e_i and phi_i(z)=sum_(k>=0)e_(i+k)z^k. Every integral homogeneous quadratic Q with Q(1,r,...,r^D)=0 admits an explicit integral linear form L_Q with Q(Y(X))=R L_Q(Y(X)) and norm1(L_Q)<=[2(|a|+|b|)floor(D/2)+1/R]norm1(Q), where ap+bq=1. If the prefix is nonzero, every such Q has an integral representative Q_eff in the explicit 3D-1 generators of the proof, with identical formal and source images and norm1(Q_eff)<=[2D+(p+q)/R]norm1(Q). For D=J+1 and invertible H_J, their contact-2J matrix has rank 2J and its integer kernel has rank J+2 and affine source-image rank two. Its pure toric contact-J kernel has zero formal and source image. In the native case p=243,q=128, the complete original content is explicitly paid and a useful coefficient rate epsilon<7-(1/2)log2(243/128) is sufficient at cofinal J; no such useful-height supplier is asserted."
status: "proved"
tier: 0
depends_on: ["L11240"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:31:27Z
---

# Integral quadratic source lowering and a paid formal quotient

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11241_integral_quadratic_source_quotient/_proof|_proof]]: Quadratic affine images lower to linear endpoints at polynomial cost; a small integral quotient preserves every contact and source image, but its useful minimum remains open.

[[theory/models_computation/L11241_integral_quadratic_source_quotient/evidence/_index|evidence/]]: Symbolic lowering and compression, full primitive product refunds, exact image-index failures and finite mixed-kernel rows through J=64.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives explicit
integer constructions, their norms and the complete primitive original
price. The [evidence](evidence/_index.md) checks symbolic identities,
integral images, original evaluations and the failed free-index repair.
No independent examination or Lean proof is held.

**Dependency roles.**
[[theory/models_computation/L11240_homogeneous_source_images/_index|L11240 supplies the joint contact and source ranks]]
used to calculate the mixed effective kernel. The lowering and integral
quotient constructions are explicit and do not use a height theorem.

For the native ratio, take a=59,b=-112. The linearization costs at most
342 floor(D/2)+1/115 in coefficient norm and retains one factor
y_0+1 and r^D in endpoint growth. Products of linear contacts supply
rational images, but their extra affine contact is removed with full
primitive content. Pure toric contacts at order J have zero source
image. The remaining useful direction lies in the mixed kernel, where
the Hankel inverse's integral congruences must still be paid.

The word 0110110 at J=2 gives a concrete extra image index four beyond
the necessary native congruence. Hence neither rational surjectivity nor
the paid formal quotient proves saturation of the final affine image.

**How to verify.** Run
`uv run --no-sync python wiki/theory/models_computation/L11241_integral_quadratic_source_quotient/evidence/main.py`.

## Roadmap

The constructions are proved at author standing. The
[[research/models_computation/source_arithmetic_tools/logarithms/homogeneous_contacts|useful-height sketch]]
needs a nonzero actual-source evaluation in the mixed 2J by 3J+2
integer contact kernel, with norm C(y_0)2^(epsilon*2J),
epsilon<6.537593748..., at cofinal acquired Hankel blocks. The finite
examples give basis upper bounds and do not supply this bound.
