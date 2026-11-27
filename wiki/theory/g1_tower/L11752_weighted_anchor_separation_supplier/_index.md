---
name: theory/g1_tower/L11752_weighted_anchor_separation_supplier
desc: "A sublinear logarithmic evaluated-anchor loss supplies paid separation; a weighted integer-image or continued-fraction bound suffices."
tags: []
sources: []
id: L11752
statement: |
  For the one-flip source of L11745 let T=4^k-1,h=(T-1)/2+2k+21,
  A=2^(2k+25),B=a^(2k+18), a in {3,5}, and w=A/B. Use the full-triple
  norm N, evaluation maximum M and content g_U of L11751. Suppose along
  an unbounded set of k there is U_k in K_h with U_k(w)!=0,
  log2 N(U_k)=o(kT) and log2^+(g_U N(U_k)/M(U_k))=o(kT).
  Then there are two complete integer contact pairs of log pair norm o(kT)
  with independent evaluations at w. In particular this proves L11749 for a=3.
  It suffices that lambda_Omega=min_(0!=P in Omega)max(|x|,B|y|,B|z|)
  satisfy log2^+(B^h/lambda_Omega)=o(kT), where
  Omega={(x,y,z) in Z^3:x N_G=A^T y+B^T z}, N_G=B^(T-1)G(w).
  Writing mu=N_G A^(-T) modulo B^T, it further suffices that the maximum
  regular continued-fraction quotient a_max of mu/B^T satisfy
  log2(a_max+2)=o(kT). Indeed lambda_Omega>=sqrt(B^(T+1)/(a_max+2)).
  These are sufficient implications only; their antecedents are unproved.
status: proved
tier: 0
depends_on: [L11744, L11745, L11751]
created: 2026-10-29T09:45:00Z
updated: 2026-10-29T10:08:48Z
---

# theory/g1_tower/L11752_weighted_anchor_separation_supplier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11752_weighted_anchor_separation_supplier/_proof|_proof]]: A sublinear logarithmic evaluated-anchor loss supplies paid separation; a weighted integer-image or continued-fraction bound suffices.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete for the stated implication. No independent examination is claimed.

**Dependency roles.** [[theory/g1_tower/L11744_cheap_trace_contact_space/_index|L11744 supplies many cheap contacts and the common residual degree budget]]; [[theory/g1_tower/L11745_one_flip_partner_defect/_index|L11745 supplies a cheap shortest anchor]]; [[theory/g1_tower/L11751_triple_content_confluent_quotient/_index|L11751 pays the entire confluent repair]].

The weighted integer-image hypothesis is [[theory/g1_tower/L11753_trace_weighted_image_height/_index|an explicit open sufficient input]].
No converse or strictly weaker keystone standing is asserted.

## Roadmap

The conditional chain is proved. Bound the evaluated-anchor loss or the
relevant central Euclidean jump for the actual one-flip source; finite
examples and the full evaluated-image index do not bound a lift's height.

**How to verify.** Read the stated scope and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/_index|exact finite evidence with its limitations]]. From the repository root run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py`. Finite checks do not certify an asymptotic bound.
