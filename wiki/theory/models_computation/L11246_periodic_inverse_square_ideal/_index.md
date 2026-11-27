---
name: theory/models_computation/L11246_periodic_inverse_square_ideal
title: "Periodic product inverses pay a square ideal"
desc: "An explicit cubic periodic family refutes the word-uniform first-power Hankel-height transfer, including odd-normal blocks."
tags: []
sources: []
id: L11246
statement: "For d>=5, set J=d-1 and let the binary word be the period-d word with ones at 0,1,3. Let u,v be the primitive actual-next-moment Hankel pair defined in the proof, and let B be the whole-family payer of any integer right inverse CA=delta I from L11244. With alpha^3+alpha+1=0, I=(1-alpha^d) in Z[alpha], t=min(I intersect positive integers), and s=min(I^2 intersect positive integers), every delta is divisible by s, s>=t^2/31, norm1(u)=2 and norm1(v)<=2dt. For d>=6, t^3>(4/3)^d/16. Consequently B/(J^2 norm1(u) norm1(v)) is unbounded, also on odd-normal blocks 7 not dividing d. Thus no absolute first-power transfer B<=c J^2 norm1(u) norm1(v) holds for all normal binary words. This does not refute a source-dependent cofinal metric on one infinite native path."
status: proved
tier: 0
depends_on: [L11244]
created: 2026-10-30T01:06:39Z
updated: 2026-10-30T01:06:39Z
---

# Periodic product inverses pay a square ideal

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11246_periodic_inverse_square_ideal/_proof|_proof]]: The primitive linear inverse pays one ideal, while every complete product inverse pays its square.

[[theory/models_computation/L11246_periodic_inverse_square_ideal/evidence/_index|evidence/]]: Finite whole-image, cubic-ideal, primitive-pair and carry-correction checks.

***

**Standing.** Proved at tier 0 by the [author argument](_proof.md).
The [finite evidence](evidence/_index.md) checks the complete product image,
linear and squared ideal scalars, direct source pairs and original prices.
There is no independent review or Lean proof.

**Dependency role.**
[[theory/models_computation/L11244_cofinal_useful_contact_families/_index|L11244 supplies the exact contact matrix and whole-family payer]].
The obstruction quantifies over every integer right inverse of that matrix.

Every finite counterword has a positive native original, but those originals
vary. The period row Y_d-Y_0 is separately useful and separately priced.
The [[research/models_computation/source_arithmetic_tools/logarithms/inverse_filters|repair analysis]]
retains this exception and the source-dependent metric that stays open.

## Roadmap

The stated word-uniform transfer is refuted by the proved counterfamily.
The native cofinal exponential metric is neither proved nor refuted.
