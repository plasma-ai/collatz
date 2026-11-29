---
name: theory/g1_tower/L3679_mixed_grid_local_multiplicity
desc: A quadratic coefficient transform preserves a weighted local norm and bounds
  the full multiplicity of two geometric source strings.
tags: []
sources: []
id: L3679
statement: Let R be the valuation ring of a finite unramified extension of Q_p for
  an odd prime p, with v(p)=1. Let q,z_0,z_1 be units, q not a root of unity, h>=1
  and m>=0 integers. Put H(v)=product_{s=0,1;k=m+1,...,m+h}(v-q^k/z_s), T_q(v^i)=q^(i(i+1)/2)x^i,
  P=T_q H, and J=(P(q^j):j>=0). If L is the residue order of q, t0=v(q^L-1), epsilon=(-1)^(L+1),
  and s_s=v(z_s^L-epsilon), then v(J)=0 when L>2h, and otherwise v(J)<=2ceil(h/L)(min(t0/2,s_0)+min(t0/2,s_1))+v((2h)!).
  Infinite s_s is permitted. The proof preserves both the weighted Gauss norm and
  its last attaining Taylor degree.
status: proved
tier: 0
lean: Collatz.L3679.claim
depends_on: []
created: '2026-10-27T21:40:00Z'
updated: 2026-11-25T01:24:40Z
---

# theory/g1_tower/L3679_mixed_grid_local_multiplicity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3679_mixed_grid_local_multiplicity/_proof|_proof]]: A quadratic coefficient transform preserves a weighted local norm and bounds the full multiplicity of two geometric source strings. Proof and exact scope.

***

**Standing and verification.** Author-recorded, tier 0. The
[proof](_proof.md) establishes exactly the displayed statement, with its
external premises and limitations. The declaration named in the `lean:`
field, `Collatz.L3679.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded (tier 0). The fixed proportional-gap tape
exclusion remains open.

**Dependency roles.** The proof is self-contained apart from elementary unramified lifting the exponent and finite Fourier inversion, both used with their hypotheses stated.

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The source-index and projective-image evidence reconstructs the finite checks and exact witnesses]].
Finite checks supplement the proof and do not establish its asymptotic claims.

## Roadmap

The stated local multiplicity estimate is complete at author standing. [[theory/g1_tower/L3680_proportional_gap_subquadratic_source_index/_index|Its source specialization converts the simultaneous resonances into fixed-base power gcds]]. It applies to unit q at odd unramified places, not directly to the dyadic q of the tape.
