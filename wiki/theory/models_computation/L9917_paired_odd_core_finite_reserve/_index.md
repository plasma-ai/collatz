---
name: theory/models_computation/L9917_paired_odd_core_finite_reserve
title: "A total paired-profile reserve with an exact finite test"
desc: "A 149-term signed rational profile formula is natural with quadratic floor and passes 334 declared odd-core inequalities; the specified list fails globally at 541 to 203."
tags: []
sources: []
id: "L9917"
statement: "The exact 149-term formula F defined by the coefficient list and feature rules in the proof is total and natural on positive odd integers, with F(1)=0 and H(2m)^2<=F(m)=O(H(2m)^2) for m>1. On the 334 distinct core transitions retained in joint_energies/odd_core/evidence/assets/tests.json, F(m)-F(U(m))-w(m) is at least 2, with equality somewhere. Its normalized even reserve and odd lift pay all 216 retained native source tests, including all 191 packet edges. No payment assertion is made outside that finite set, apart from the universal halving and odd-lift identities of L9916."
status: "proved"
tier: 0
depends_on: ["L9916"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T02:54:22Z
---

# A total paired-profile reserve with an exact finite test

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9917_paired_odd_core_finite_reserve/_proof|_proof]]: A 149-term signed rational profile formula is natural with quadratic floor and passes 334 declared odd-core inequalities; the specified list fails globally at 541 to 203.

***

**Statement.** The exact 149-term formula F defined by the coefficient list and feature rules in the proof is total and natural on positive odd integers, with F(1)=0 and H(2m)^2<=F(m)=O(H(2m)^2) for m>1. On the 334 distinct core transitions retained in joint_energies/odd_core/evidence/assets/tests.json, F(m)-F(U(m))-w(m) is at least 2, with equality somewhere. Its normalized even reserve and odd lift pay all 216 retained native source tests, including all 191 packet edges. No payment assertion is made outside that finite set, apart from the universal halving and odd-lift identities of L9916.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and its
finite checks have not received independent examination or Lean verification.
No all-input Collatz rank is asserted.
[[theory/models_computation/L9924_paired_reserve_counterexample/_index|L9924 refutes global payment of this list]]
without negating the stated finite result.

**Dependency roles.** [[theory/models_computation/L9916_odd_core_rank_normalization/_index|L9916 supplies the normalization and exact meaning of the unit payment test]].

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/main.py`.
The [[research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/_index|evidence contract states its exact finite scope]].

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/_index|research sketch identifies the unpaid all-input link]].
