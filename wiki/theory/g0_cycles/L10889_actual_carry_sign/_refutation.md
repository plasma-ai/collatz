---
name: theory/g0_cycles/L10889_actual_carry_sign/_refutation
desc: "Argument and exact qualifications for L10889."
tags: []
sources: []
created: 2026-10-29T00:48:18Z
updated: 2026-12-04T04:12:38Z
---

# theory/g0_cycles/L10889_actual_carry_sign/_refutation

***

The complete author argument follows the summary below. Its names EL, AMP and beta are defined in sections 3 and 4 of [[theory/g0_cycles/L10887_strongly_separated_three_cluster_projection/_proof|the proof of L10887]]. [[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/constant_transport|Constant transport]] keeps the three-triangle control that follows this witness there.

The K=306 witness (5,145,269)/(2,146,270) has primitive divisors 1,3, actual units 1/216,1/54 and R=51/128>0. It is not close and supplies no counterexample to a quiet-close implication.

**EL+AMP => R<0 is FALSE.** The retained K306 word and triangles
(5,145,269)/(2,146,270) have actual contents (3,3)/(1,3), divisors (1,3),
U1=1/216, U2=1/162, P_w=3/2, delta=-1, beta=51/128 and R=51/128>0.
They satisfy the full leading equalities. Their gap is large and they
are not quiet, so this refutes only the sign implication. Both units and the target are recomputed from the retained literal word by `wiki/research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/util/transport_checks.py`.

Verification record: author derivation and exact rerunnable evidence only. The finite local cover used by L10894 is exhaustively checked by the owning entry point; it is not an independent review or ordinary integer coverage. No external source proof is accepted or promoted.
