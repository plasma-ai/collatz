---
name: theory/g1_tower/L11760_trace_pencil_arithmetic_estimates
desc: "Cofinal metric distortion and complete dual recurrence bounds remain open sufficient inputs to paid trace separation."
tags: []
sources: []
id: L11760
statement: |
  For the prescribed central one-flip trace source of L11745, T=4^k-1,c=(T-1)/2,b=2k+21,h=c+b, there exists an unbounded set of k on which K_c=0, the top parity and cyclic first-block hypotheses of L11757 hold, and for a Gauss-reduced basis U_1,U_2 of K_(c+1), delta=Delta(U_1,U_2),d=|delta|/2,t=||U_2||/||U_1||, both estimates hold:
  (A) log2(covol(K_(c+1))/|delta|)=o(kT);
  (D) lambda_1(D_b^(1/t))>=t^(-1/2)d^((b-1)/(2b))2^-o(kT), with the COMPLETE dual recurrence and both endpoints of L11757.
  These hypotheses suffice for cofinal paid separation by L11755 and L11757. They are not asserted equivalent to L11749, to the weak-anchor supplier, or to arbitrary-H1 acquisition. The version using a reduced unequal-grade rational basis removes diagonal normality structurally but retains its own unpaid distortion and balance estimates.
status: open
depends_on: [L11755, L11757]
created: 2026-10-29T13:35:00Z
updated: 2026-10-29T13:37:15Z
---

# theory/g1_tower/L11760_trace_pencil_arithmetic_estimates

[[theory/g1_tower/_index|..]]

***

**Standing.** Open. No proof of these cofinal antecedents is claimed.

**Dependency roles.** [[theory/g1_tower/L11755_pade_contact_metric_transport/_index|L11755]] proves the conditional transport to cheap full contacts; [[theory/g1_tower/L11757_complete_pencil_dual/_index|L11757]] identifies the exact complete dual form of the balance input.

The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/_index|shared argument places this result in the calibrated separation sketch]] and keeps all unproved implications explicit.

## Roadmap

The first tests at k=3,4,5 verify the complete code and metric, not cofinal bounds. Attack the source-specific compressed determinant and every short solution of the dual recurrence. Fixed-scalar reciprocal selection has the low-grade reduction L11759; variable-scalar output selection and the weak-anchor estimate are still live alternatives.

**How to verify.** Read the complete argument and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/_index|exact evidence coverage and limitations]]. From the repository root run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/main.py`. Finite checks do not certify a cofinal bound.
