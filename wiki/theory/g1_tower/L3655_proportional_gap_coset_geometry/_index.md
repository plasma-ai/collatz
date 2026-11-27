---
name: theory/g1_tower/L3655_proportional_gap_coset_geometry
desc: Taylor profiles and lattice indices do not determine the exact-evaluation coset norm.
tags: []
sources: []
id: L3655
statement: |
  At rho=0, Taylor profile and full coefficient-lattice index do not
  determine the minimum coefficient one-norm among polynomials with
  evaluation valuation o_0. For odd positive D the lattices
  <2,D X> and <2D,X> have profile (1,0), index 2D, and minima
  2 and 2D. Even among lattices with power-of-two index, for t>=3,
  D=2^t and odd u the lattices C_u=<2+uX,D X> have profile (1,0)
  and index 2D, whereas h(C_1)=3 and h(C_(D/2-1))=D/2+1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T01:52:51Z
---

# theory/g1_tower/L3655_proportional_gap_coset_geometry

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3655_proportional_gap_coset_geometry/_proof|_proof]]: Explicit coset minima and the precise Taylor-envelope statement.

***

For a full-rank lattice $\Lambda\subset\mathbb Z[X]_{\le n}$ and
$\rho\in\mathbb Z_2$, write
$o_k=\min_{P\in\Lambda}v_2(P^{[k]}(\rho))$, where $P^{[k]}$ is the
$k$th Taylor coefficient, and
$h(\Lambda)=\min\{\|P\|_1:P\in\Lambda,\ v_2(P(\rho))=o_0\}$.
The statement's counterexamples show that these data do not determine
the position of a short vector in the evaluation coset.

**Standing.** Author-recorded proof, tier 0; no independent examination.
The [proof](_proof.md) also states the correct Taylor-envelope lemma
and its residue dependence. No arithmetic assertion about the specific
proportional-gap bank is assumed.

**Use.**
[[theory/g1_tower/L3654_proportional_gap_coset_norm/_index|L3654 asks for the actual minor lattice's coset norm]];
the counterexamples prevent replacing it by profile and index alone.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/coset_geometry|The research discussion separates this source-sensitive problem from the plain congruence envelope]].

## Roadmap

The counterexamples and envelope identities are proved at author standing.
They neither prove nor refute L3654 or the fixed-tape exclusion.
