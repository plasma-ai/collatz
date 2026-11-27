---
name: theory/g1_tower/L3593_sparse_weighted_root_control
desc: Growing zero gaps and subexponential normalized entries coexist with a rational dyadic value and exponentially costly rank-two escape.
tags: []
sources: []
id: L3593
statement: |
  Put B_j=j(j+1)/2, u_0=-7, a_j=u_j mod 8^(j+1) in [0,8^(j+1)),
  u_(j+1)=9^(j+1)(u_j-a_j)/8^(j+1), and
  Phi(X)=sum_(j>=0)2^B_j a_j X^(2B_j). Then all u_j are negative integers,
  Phi_2(2/3)=-7, the real series is positive and convergent, and Phi is
  formally nonrational with arbitrarily long late zero strings.
  For sigma=1/2, L=floor(19D/10)+1, the normalized lattice of L3447 has
  K=0, entries with logarithm O(sqrt D), and cofinally full evaluation rank two.
  Every normalized rank-two family has
  H>=2^(L+floor(L/2))/(120*3^D), although a nonzero normalized kernel vector
  exists with log H=O(sqrt D+log D). Every vector below this height threshold
  lies on the evaluated rational-value root line. The coefficients c_0=1,
  c_2=110 violate the exact reset rule; no integer H1 orbit is constructed.
status: proved
tier: 0
depends_on: [L3446, L3447, L3592]
created: 2026-10-27T03:17:04Z
updated: 2026-10-27T03:30:17Z
---

# theory/g1_tower/L3593_sparse_weighted_root_control

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3593_sparse_weighted_root_control/_proof|_proof]]: A variable-block rational carry gives sparse positive coefficients but forces an exponentially large escaping direction.

***

**Standing.** Author-recorded proof, tier 0. The stated finite-dimensional or explicitly constructed conclusion is proved here; no independent review or solution of L527 is claimed.

**Dependency roles.** [[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/_index|L3446 supplies cofinal full-space rank from formal nonrationality]], [[theory/g1_tower/L3447_weighted_parameter_norm/_index|L3447 supplies the actual normalized integer sublattice and precision]], and [[theory/g1_tower/L3592_direct_weighted_height/_index|L3592 supplies the necessary weighted size of an escaping evaluation]].

The complete construction and proof are in [_proof.md](_proof.md). [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/weighted_height/_index|The weighted-height research argument distinguishes this generic obstruction from the actual reset-coefficient gap]].

**How to verify.** Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/weighted_height/evidence/main.py`. It checks four retained sparse kernels and the exact rational carry, along with the actual parameter windows and cyclic controls. Returned basis heights are upper certificates, never asserted to be exact last minima.

## Roadmap

The stated counterexample to a generic short-spanning inference is complete. It leaves an arithmetic theorem using the actual reset coefficients and a paid H1 selector open.
