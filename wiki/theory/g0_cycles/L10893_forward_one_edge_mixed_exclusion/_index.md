---
name: theory/g0_cycles/L10893_forward_one_edge_mixed_exclusion
desc: "Actual content and the residual amplitude exclude the forward exponent-one H/L class."
tags: []
sources: []
id: L10893
statement: "On a literal BOD source with minimum state greater than 2048, let a genuine H triangle have initial label a and upper labels b,c=b+1 with e_b=1 and h_c-h_a>=4. Let a genuine L triangle have initial labels A,B ordered by h_A<h_B and upper label C>=c. Assume b-to-C is nonclosing, and whenever its first exponent 3 is preceded by r ones, the a-prefix of length r+2 is nonclosing. Require x_b>=252 and use positive-top actual normalizers u_H,u_L>0. Define D0=2^(h_B-h_A), q_H=2^(h_c-h_a), q_L=2^(h_C-h_B), U_L=u_L/g_L, P_C=mu_C/mu_b and B0=(D0 z_B-z_A)/(D0-1). If u_H q_H/2=U_L q_L(D0-1)P_C and B0=T_(b->C)(-1), then the complete normalized difference Z=N(H)-N(L) satisfies Z<-u_H x_b/2. Consequently |Z|<2 is impossible whenever u_H x_b>=4, in particular on the actual nonaligned content carrier with sufficiently separated clusters."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:48:18Z
updated: 2026-10-29T00:48:18Z
---

# theory/g0_cycles/L10893_forward_one_edge_mixed_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10893_forward_one_edge_mixed_exclusion/_proof|_proof]]: Argument and exact qualifications for L10893.

***

On a literal BOD source with minimum state greater than 2048, let a genuine H triangle have initial label a and upper labels b,c=b+1 with e_b=1 and h_c-h_a>=4. Let a genuine L triangle have initial labels A,B ordered by h_A<h_B and upper label C>=c. Assume b-to-C is nonclosing, and whenever its first exponent 3 is preceded by r ones, the a-prefix of length r+2 is nonclosing. Require x_b>=252 and use positive-top actual normalizers u_H,u_L>0. Define D0=2^(h_B-h_A), q_H=2^(h_c-h_a), q_L=2^(h_C-h_B), U_L=u_L/g_L, P_C=mu_C/mu_b and B0=(D0 z_B-z_A)/(D0-1). If u_H q_H/2=U_L q_L(D0-1)P_C and B0=T_(b->C)(-1), then the complete normalized difference Z=N(H)-N(L) satisfies Z<-u_H x_b/2. Consequently |Z|<2 is impossible whenever u_H x_b>=4, in particular on the actual nonaligned content carrier with sufficiently separated clusters.

Standing: author-recorded, tier 0. No independent verification, formal proof, complete rational supplier or integer-cycle conclusion is asserted.

The lower intercept cannot be -1 or -1/4 with actual heights. At the first 3 after the H edge, sufficiently large H content would force a forbidden exponent 2 at the actual initial label. The resulting content bound controls the entire residual gap.

[[theory/g0_cycles/L10893_forward_one_edge_mixed_exclusion/_proof|The argument]] identifies the proof and exact qualifications. The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|runnable evidence]] gives the command, fixed inputs and domains.

**Area and target.** [[theory/g0_cycles/_index|The cycle chapter]] frames this result; [[research/g0_cycles/dyadic_hole_lifting/actual_transport/_index|the complete supplier sketch]] states its role and remaining gaps.

## Roadmap

[[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/remaining_patterns|The residual classification]] keeps quietness, closeness and actual units together. The integral full-return supplier remains open and equivalent to L526.
