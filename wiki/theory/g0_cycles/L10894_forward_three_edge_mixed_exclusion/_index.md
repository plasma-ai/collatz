---
name: theory/g0_cycles/L10894_forward_three_edge_mixed_exclusion
desc: "A complete local prefix certificate bounds exponent-three H content and excludes a forward mixed class."
tags: []
sources: []
id: L10894
statement: "On a literal BOD source with minimum state greater than 2048, let a genuine H triangle have initial label a and upper labels b,c=b+1 with e_b=3, m=h_b-h_c in {1,2}, and h_b-h_a>=22. Assume its b-prefix of length 15 and a-prefix of length 11 are nonclosing. Then its actual binary content satisfies s_H<=6 for m=1 and s_H<=21 for m=2. Let a genuine L triangle have initial labels A,B ordered by h_A<h_B and upper label C>=c with nonclosing b-to-C word and F=S_C-S_b>=26. Put M0=2^m, q_H=2^(h_b-h_a), U_H=u_H/g_H, D0=2^(h_B-h_A), q_L=2^(h_C-h_B), U_L=u_L/g_L, P_C=mu_C/mu_b and B0=(D0 z_B-z_A)/(D0-1), using positive-top actual normalizers u_H,u_L>0. If U_H q_H(5/8)=U_L q_L(D0-1)P_C and B0=T_(b->C)(1/5), then Z=N(H)-N(L)<-U_H x_b/2. Thus |Z|<2 is impossible whenever U_H x_b>=4."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:48:18Z
updated: 2026-10-29T00:48:18Z
---

# theory/g0_cycles/L10894_forward_three_edge_mixed_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10894_forward_three_edge_mixed_exclusion/_proof|_proof]]: Argument and exact qualifications for L10894.

***

On a literal BOD source with minimum state greater than 2048, let a genuine H triangle have initial label a and upper labels b,c=b+1 with e_b=3, m=h_b-h_c in {1,2}, and h_b-h_a>=22. Assume its b-prefix of length 15 and a-prefix of length 11 are nonclosing. Then its actual binary content satisfies s_H<=6 for m=1 and s_H<=21 for m=2. Let a genuine L triangle have initial labels A,B ordered by h_A<h_B and upper label C>=c with nonclosing b-to-C word and F=S_C-S_b>=26. Put M0=2^m, q_H=2^(h_b-h_a), U_H=u_H/g_H, D0=2^(h_B-h_A), q_L=2^(h_C-h_B), U_L=u_L/g_L, P_C=mu_C/mu_b and B0=(D0 z_B-z_A)/(D0-1), using positive-top actual normalizers u_H,u_L>0. If U_H q_H(5/8)=U_L q_L(D0-1)P_C and B0=T_(b->C)(1/5), then Z=N(H)-N(L)<-U_H x_b/2. Thus |Z|<2 is impossible whenever U_H x_b>=4.

Standing: author-recorded, tier 0. No independent verification, formal proof, complete rational supplier or integer-cycle conclusion is asserted.

The proof-bearing finite cover has 4 leaves covering 5 admissible upper words for m=1, and 24 leaves covering 490 for m=2. Every forced bit lies inside the exact residue precision. Shorter terminal words, preceding upper labels and longer H words remain outside the conclusion.

[[theory/g0_cycles/L10894_forward_three_edge_mixed_exclusion/_proof|The argument]] identifies the proof and exact qualifications. The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|runnable evidence]] gives the command, fixed inputs and domains.

**Area and target.** [[theory/g0_cycles/_index|The cycle chapter]] frames this result; [[research/g0_cycles/dyadic_hole_lifting/actual_transport/_index|the complete supplier sketch]] states its role and remaining gaps.

## Roadmap

[[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/remaining_patterns|The residual classification]] keeps quietness, closeness and actual units together. The integral full-return supplier remains open and equivalent to L526.
