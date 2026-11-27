---
name: theory/g1_tower/L11754_one_anchor_contact_contraction
desc: "A strict evaluated-content contraction for one full contact forces a cheap transverse contact to evaluate independently."
tags: []
sources: []
id: L11754
statement: |
  For the one-flip K_h of L11745 and coprime positive A,B with w=A/B<1/8,
  let U in K_h have nonzero evaluation, S_U=(Q_U G-R_U)/X^T,
  g_U=gcd(B^h Q_U(w),B^(h-1)S_U(w),B^(h-1)R_U(w)) and
  M_pair(U)=max(|Q_U(w)|,|R_U(w)|). If
  g_U[1+(8/7)||U||_pair/M_pair(U)]<B-A, there is V in K_h with
  ||V||_pair<=2^H(k,k+19) and det(U,V)(w)!=0, where H is L11744's bound.
  Also, if g_U=1, the full integer lattice {V in K_h:det(U,V)(w)=0}
  is Z U direct-sum D K_(h-1), D=BX-A. For general g_U its quotient
  by this subgroup has order dividing g_U.
status: proved
tier: 0
depends_on: [L11743, L11744]
created: 2026-10-29T09:45:00Z
updated: 2026-10-29T10:08:48Z
---

# theory/g1_tower/L11754_one_anchor_contact_contraction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11754_one_anchor_contact_contraction/_proof|_proof]]: A strict evaluated-content contraction for one full contact forces a cheap transverse contact to evaluate independently.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete for the stated implication. No independent examination is claimed.

**Dependency roles.** [[theory/g1_tower/L11743_two_window_contact_grade/_index|L11743 bounds the dimension of the rational-function line through U]]; [[theory/g1_tower/L11744_cheap_trace_contact_space/_index|L11744 bounds the shortest contact outside that line]].

## Roadmap

The implication and root-line identity are proved. Cofinal selection of a
cheap anchor satisfying the strict guard is open. [[theory/g1_tower/L11752_weighted_anchor_separation_supplier/_index|The confluent supplier]]
permits a larger sublinear logarithmic loss, so the strict guard is optional.

**How to verify.** Read the stated scope and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/_index|exact finite evidence with its limitations]]. From the repository root run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py`. Finite checks do not certify an asymptotic bound.
