---
name: theory/g1_tower/L11759_signed_reciprocal_low_grade_reduction
desc: "Fixed-scalar reciprocal contact separation is equivalent, with explicit distortion, to separation in the four-dimensional low-grade lattice."
tags: []
sources: []
id: L11759
statement: |
  Assume (PC) of L11757, use tau of L11758, and let b=2m+1>=3. The full signed lattices S_b^epsilon={v in L_b:tau(v)=epsilon v modulo d}, epsilon in{1,-1}, are integrally isomorphic to (L_2)^m direct-sum dZ^2. Explicitly every corresponding contact is uniquely U=sum_(i=0)^(m-1)(X^i+epsilon X^(b-2-i))V_i+X^m Z, with V_i in K_(c+2), Z in K_(c+1). Their determinants are d^((3b+1)/2). Set D_t=t sigma_t^2/|delta| as in L11755 and F_b=sqrt(2b)D_t. Every extracted piece has full pair norm <=F_b||U||.
  For 0<w<1 let M_2(w) be the minimum maximal norm of two contacts in K_(c+2) with independent evaluations, and M_rec(w) the analogous minimum in K_(c+b), subject to v(W)=tau(v(U)) modulo d. Then M_2(w)/(2F_b)<=M_rec(w)<=4M_2(w). This concerns the actual pair before content division changes its class. For the trace b=2k+21, if log2 D_t=o(kT), fixed-scalar reciprocal paid separation is equivalent up to o(kT) logarithmic cost to low-grade paid separation; no equivalence to unrestricted cofinal separation is asserted.
  If instead v(W)=s tau(v(U)) with s a unit, and p,q are nonzero coprime integers with gcd(q,d)=1 and p=qs modulo d, then M_2(w)<=2F_b max(|p|,|q|) max(||U||,||W||). The complete content of pU+qW or pU-qW divides the gcd of all coefficient two-by-two minors of(U,W), which is at most||U||||W||. A large scalar lift is not a lower bound on the already primitive W.
status: proved
tier: 0
depends_on: [L11755, L11757, L11758]
created: 2026-10-29T13:35:00Z
updated: 2026-10-29T13:37:15Z
---

# theory/g1_tower/L11759_signed_reciprocal_low_grade_reduction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11759_signed_reciprocal_low_grade_reduction/_proof|_proof]]: Fixed-scalar reciprocal contact separation is equivalent, with explicit distortion, to separation in the four-dimensional low-grade lattice.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) covers the stated scope. No independent examination is claimed.

**Dependency roles.** [[theory/g1_tower/L11755_pade_contact_metric_transport/_index|L11755]] controls metric distortion; [[theory/g1_tower/L11757_complete_pencil_dual/_index|L11757]] supplies the full pencil; [[theory/g1_tower/L11758_reciprocal_contact_content/_index|L11758]] supplies its reciprocal congruence and distinguishes raw from primitive outputs.

The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/_index|shared argument places this result in the calibrated separation sketch]] and keeps all unproved implications explicit.

## Roadmap

Fixed-scalar growing-degree averaging reduces to a rank-four problem. The tested remaining repair allows variable scalars and bounds the actual primitive output; full-dual balance and the weak-anchor route remain separate alternatives.

**How to verify.** Read the complete argument and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/_index|exact evidence coverage and limitations]]. From the repository root run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/main.py`. Finite checks do not certify a cofinal bound.
