---
name: theory/spine_potential/paid_excursion/L9012_fixed_feature_rank_potential_barrier
desc: "A fixed residue and arbitrary functions of the two shifted valuations cannot pay every primitive edge."
tags: []
sources: []
id: L9012
statement: |
  Fix q>9/8 and an integer M>=1. For every real-valued function h
  of a residue modulo M and two nonnegative integers, the potential
  F(x)=log_q(x+1)+h(x mod M,v2(x+1),v3(x+1)) fails the inequality
  F(z)>=F(n)+1 on some positive literal primitive edge n->z of
  L9003. The conclusion holds without any boundedness assumption on h.
status: proved
tier: 0
depends_on: [L9003]
created: 2026-10-28T07:52:00Z
updated: 2026-10-28T07:56:22Z
---

# theory/spine_potential/paid_excursion/L9012_fixed_feature_rank_potential_barrier

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9012_fixed_feature_rank_potential_barrier/_proof|_proof]]: Proof of L9012.

***

**Dependency role.** [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 defines literal primitive edges]].
The correction h can be unbounded and nonlinear in the valuations, so this
is separate from the specified finite linear banks of L9008. Neither
barrier refutes the uniform endpoint-height price L9005.

## Verification

Author-recorded proof; no independent verification tier is asserted.
Read [the argument](_proof.md). The
[[research/spine_potential/paid_excursion/primitive_rank/evidence/_index|exact evidence]]
replays the positive 110 family, preserves both valuations and the residue,
and checks the strict height inequality. Run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/main.py`.
The optional `--quick` keeps all these witnesses.

## Roadmap

The proposition has no open proof obligation at author standing. Growing
moduli, full ordered history and direct least-representative estimates lie
outside its hypotheses; the
[[research/spine_potential/paid_excursion/primitive_rank/_index|rank price]] remains open.
