---
name: theory/g0_cycles/L10888_unit_relaxed_carry_sign
desc: "Actual primitive geometry and arbitrary signed 2,3-unit amplitudes do not force the local carry target to be negative."
tags: []
sources: []
id: L10888
statement: "Let two genuine three-height canonical triangles on one literal BOD source have labels (a,b,c),(a',b',c'), widths (m,d),(m',d'), and actual primitive divisors g,g'. Choose signed 2,3-units u,u' without requiring them to be the actual normalizers, and put U=u/g,U'=u'/g'. If the triples (U*2^(m+d)*mu_b,U*2^(m+d)*mu_c,U*2^m*mu_c) and their primed versions agree, d'=d, and delta=m'-m is nonzero, then R=-(mu_a-mu_a'/P_w)/(1-2^(-delta)), where P_w=mu_b'/mu_b, is negative."
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:12:38Z
---

# theory/g0_cycles/L10888_unit_relaxed_carry_sign

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10888_unit_relaxed_carry_sign/_refutation|_refutation]]: Argument and exact qualifications for L10888.

***

Let two genuine three-height canonical triangles on one literal BOD source have labels (a,b,c),(a',b',c'), widths (m,d),(m',d'), and actual primitive divisors g,g'. Choose signed 2,3-units u,u' without requiring them to be the actual normalizers, and put U=u/g,U'=u'/g'. If the triples (U*2^(m+d)*mu_b,U*2^(m+d)*mu_c,U*2^m*mu_c) and their primed versions agree, d'=d, and delta=m'-m is nonzero, then R=-(mu_a-mu_a'/P_w)/(1-2^(-delta)), where P_w=mu_b'/mu_b, is negative.

Standing: author-recorded, tier 0. No independent verification, formal
proof, complete rational supplier or integer-cycle conclusion is asserted.

The universal statement is refuted by one exact literal K=306 source.
This refutes the relaxation allowing arbitrary signed units. This witness does not
refute the corresponding assertion with both actual normalizers retained;
[[theory/g0_cycles/L10889_actual_carry_sign/_index|L10889]] supplies a separate actual witness.

The presentations are (3,145,279) and (11,146,280), with actual primitive
divisors 1,1 and actual units 1/1944,1/48. Keep the first unit and replace
only the second by 1/5832. All three displayed leading amplitudes match,
delta=1, beta=-3753/16384 and R=3753/8192>0. The actual second normalization
rejects this recipe. The exact source, labels and units are reconstructed by
sign_relaxation.py from the retained input assets.

[[theory/g0_cycles/L10888_unit_relaxed_carry_sign/_refutation|The argument]] gives the complete proof and its retained premises.
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|The shared evidence]] gives the command, exact domains and limitations.

**Area and target.** [[theory/g0_cycles/_index|The cycle chapter]] frames this result;
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/_index|the complete supplier sketch]] states its role and the remaining gaps.

## Roadmap

The relaxed assertion is refuted at author scope. The actual-normalizer assertion is also refuted by L10889, at the same
bare algebraic scope. Neither witness refutes the quiet-close conclusion.
The complete residual proof in L10890 eliminates the sign premise entirely.
