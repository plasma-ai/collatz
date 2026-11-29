---
name: theory/g1_tower/L11745_one_flip_partner_defect
desc: Exact one-flip autocorrelation pays the complete covolume and exhibits the full T=255 reflected-partner defect.
tags: []
sources: []
id: L11745
statement: |
  For the central one-flip source of L11743, use h=c+2k+21,
   rho=T-h and R_k=4k+42. In Z[X]/(X^T-1), with star(X)=X^(-1),
   G G^*=T+1+K, where K=4-Phi-2s_c(X^(-c)G_0+X^c G_0^*)
   and Phi=sum_(i=0)^(T-1)X^i. The complete pair lattice satisfies
   log2 covol(K_h)<=1+rho log2(2^(k-1)+1)
   +(R_k/2)log2(1+(h+1)^2), whose quotient by R_k is (T/8)(1+o(1)).
   For Q in K_h's Q-coordinate lattice, let Y=GQ mod (X^T-1)
   and T_h(Q)=rev_(h-1)Y. Then G T_h(Q)=(T+1+K)X^(-1)rev_h Q
   in the cyclic ring, including the forbidden term (T+1)q_h X^(T-1).
   If g=h-e and 0<=j<=e, X^j T_g(Q)=T_h(X^(e-j)Q).
   For the retained trace realization at T=255, the forbidden-row map
   Q -> [G T_h(Q)/2]_[h,T-1] has rank 58 on the complete rank-58
   contact kernel. Its rational partner image has zero intersection with
   the Q-coordinate contact space.
status: proved
tier: 0
lean: Collatz.L11745.claim
depends_on: [L10758]
created: 2026-10-29T06:20:51Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L11745_one_flip_partner_defect

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11745_one_flip_partner_defect/_proof|_proof]]: Exact one-flip autocorrelation pays the complete covolume and exhibits the full T=255 reflected-partner defect.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the stated scope. No independent examination is claimed. The declaration named in the `lean:` field, `Collatz.L11745.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); its statement includes the finite T=255 clauses, proved there by kernel-checked certificates modulo 3. No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the tier stays as recorded (tier 0).

**Dependency roles.** [[theory/g1_tower/L10758_one_flip_contact_border/_index|L10758 supplies full contact-row rank]]; the Lean proof uses its contact-rank and kernel-rank results. Character summation and complete metric costs are proved here.

**How to verify.** Read the [proof](_proof.md) and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/_index|finite evidence and its declared limitations]]. Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py` from the repository root. Finite evidence does not establish a cofinal assertion.

## Roadmap

The covolume input feeds [[theory/g1_tower/L11744_cheap_trace_contact_space/_index|L11744]]. The failed reflection requires a repair outside its rational image; the retained [[theory/g1_tower/L11746_subfield_contact_transport/_index|subfield construction]] is one such different coordinate mechanism.
