---
name: theory/g0_cycles/L10885_conditional_low_response_avoidance
desc: "Conditional LOW avoidance from full affine responses, fixed-dimensional S-unit bounds and actual small carriers."
tags: []
sources: []
id: L10885
statement: "Fix C>0 and the BOD law of the actual transport conventions, with K tending to infinity. Consider all nonzero ordinary pairs and canonical presentations whose presentation labels lie in [0,ceil(C log(K+2))], including reductions, inactive anchors and fallbacks. Assume SU-infinity-N and bounded ternary exponent range for minimal zero relations for every fixed arity N, exactly as stated in the proof. Assume also that for every fixed b>0 the actual contents s+log2(3)*t of all nonaligned members are at most b*floor(log2(3^(K-1)/(2^E-3^K))) with probability 1-o(1). Then the probability that two such nonaligned members have a distinct normalized gap of absolute value below two tends to zero. Under the same hypotheses a nonaligned LOW member is strict with probability o(1), uniformly over this family. No affine residual bound is assumed."
status: proved
tier: 0
depends_on: ["L8609"]
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:12:38Z
---

# theory/g0_cycles/L10885_conditional_low_response_avoidance

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10885_conditional_low_response_avoidance/_proof|_proof]]: Argument and exact qualifications for L10885.

***

Fix C>0 and the BOD law of the actual transport conventions, with K tending to infinity. Consider all nonzero ordinary pairs and canonical presentations whose presentation labels lie in [0,ceil(C log(K+2))], including reductions, inactive anchors and fallbacks. Assume SU-infinity-N and bounded ternary exponent range for minimal zero relations for every fixed arity N, exactly as stated in the proof. Assume also that for every fixed b>0 the actual contents s+log2(3)*t of all nonaligned members are at most b*floor(log2(3^(K-1)/(2^E-3^K))) with probability 1-o(1). Then the probability that two such nonaligned members have a distinct normalized gap of absolute value below two tends to zero. Under the same hypotheses a nonaligned LOW member is strict with probability o(1), uniformly over this family. No affine residual bound is assumed.

Standing: author-recorded, tier 0. No independent verification, formal
proof, complete rational supplier or integer-cycle conclusion is asserted.

The fixed-dimensional S-unit statements and the uniform actual-carrier event
remain explicit hypotheses. This is an author proof of the conditional
probability implication, not an accepted source proof. The response argument
retains every affine constant and bypasses the separate open affine residual
bound. It covers neither the full bounded triangle-plus-pair family nor an
unmatched aligned member.

**Dependency role.** [[theory/g0_cycles/L8609_conditional_low_affine_bound/_index|L8609 supplies the adaptive primitive expansion and surviving amplitude floor]];
its separate affine residual hypothesis is not used.

**Source roles.** [[../library/evertse_1984_sums_of_s_units/_index|Evertse Theorem 2 (14) supplies the stated archimedean interface]],
and its Corollary 1 supplies the assumed fixed-arity projective finiteness.
Both retain their claims-checked, proof-unverified source qualifications.

[[theory/g0_cycles/L10885_conditional_low_response_avoidance/_proof|The argument]] gives the complete proof and its retained premises.
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|The shared evidence]] gives the command, exact domains and limitations.

**Area and target.** [[theory/g0_cycles/_index|The cycle chapter]] frames this result;
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/_index|the complete supplier sketch]] states its role and the remaining gaps.

## Roadmap

The conditional LOW implication has an author argument. Establishing or
accepting its source and carrier premises is separate. Long-terminal patterns,
unmatched aligned forms, simultaneous assembly and the integral supplier remain
open in the linked complete sketch.
