---
name: theory/models_computation/L12892_reset_padding_bound
title: "L12892: Exact padding reduction for reset decoding"
desc: "A signed inverse-path bound makes all outer padding at a fixed reset slope and core finitely decidable."
tags: []
sources: []
id: L12892
statement: |
  For a positive exponent word b of excess e=sum(b)-len(b)>0 ending in a letter other than 1, let N(b)=c(b)+2^sum(b)-3^len(b) and h=v_3(N(b)). If h>=1 then 3*9^(h-1)<=2^e*7^(h-1). Let B_e be the largest such h, or zero. For a fixed positive kappa in Z[1/6] and a positive core w of excess e>0, existence of a same-type reset target for any padding 1^j w 1^k is equivalent to existence with j=max(0,1-v_2(kappa*N(w))) and max(0,-v)<=k<=max(0,B_e-v), where v=v_3(kappa*N(w)). This is a decoder-existence reduction, not a height reduction. Complete finite decoding proves no padded target for (kappa,w)=(2029/3888,55),(49/72,5),(167/96,555),(379/648,5),(379/648,55), and for each of these four slopes on w=5^r, 4<=r<=16. For w=5 1^g 555, 0<=g<=64, the admissible g values under arbitrary outer padding are exactly {2,3,4,6,7} at 49/72, {3} at 95/144 and 95/96, and the empty set at 683/864.
status: proved
tier: 0
depends_on: [L12891]
created: 2026-10-30T00:29:22Z
updated: 2026-10-30T00:40:51Z
---

# L12892: Exact padding reduction for reset decoding

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12892_reset_padding_bound/_proof|_proof]]: Signed inverse paths bound the triadic valuation and reduce all outer padding.

[[theory/models_computation/L12892_reset_padding_bound/evidence/_index|evidence/]]: Complete reduced padding domains and unique numerator decoding.

***

**Statement.** For a positive exponent word b of excess e=sum(b)-len(b)>0
ending in a letter other than 1, let N(b)=c(b)+2^sum(b)-3^len(b) and
h=v_3(N(b)). If h>=1 then 3*9^(h-1)<=2^e*7^(h-1). Let B_e be the largest such
h, or zero. For a fixed positive kappa in Z[1/6] and a positive core w of
excess e>0, existence of a same-type reset target for any padding 1^j w 1^k is
equivalent to existence with j=max(0,1-v_2(kappa*N(w))) and
max(0,-v)<=k<=max(0,B_e-v), where v=v_3(kappa*N(w)). This is a
decoder-existence reduction, not a height reduction. Complete finite decoding
proves no padded target for
(kappa,w)=(2029/3888,55),(49/72,5),(167/96,555),(379/648,5),(379/648,55), and
for each of these four slopes on w=5^r, 4<=r<=16. For w=5 1^g 555, 0<=g<=64,
the admissible g values under arbitrary outer padding are exactly {2,3,4,6,7}
at 49/72, {3} at 95/144 and 95/96, and the empty set at 683/864.

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md); the [evidence description](evidence/_index.md)
states the exact executable scope. No independent review or formal
verification is asserted.

**Dependency role.** [[theory/models_computation/L12891_reset_core_suppliers/_index|L12891 supplies the exact reset-word identity whose decoder is reduced here]].

**Application.** [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/kernel_smoothing|The ordinary-source selector sketch]]
uses this result at its stated scope. The complete L526 supplier remains open.

## Roadmap

The displayed statement is proved at author-recorded standing. The open
extension is a source-forced choice on the remaining ordinary cycles,
with native closure and strict complete-height decrease simultaneously.
