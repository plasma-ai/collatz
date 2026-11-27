---
name: theory/models_computation/L5055_bounded_depth_rank_excursion
desc: A rank decreasing through uniformly short guarded paths must dominate every forward excursion up to the corresponding edge-growth factor.
tags: []
sources: []
id: L5055
statement: |
  Let S be the nonnegative-integer map with branches (3n+1)/2
  for odd n, 3n/4 for n=0 mod 4, and (n-2)/4 for n=2 mod 4.
  Suppose Phi:N_0->R satisfies Phi(n)>=n, and D>=0 is fixed.
  If each n>0 has an m>=0 at undirected S-graph distance at
  most D with Phi(m)<Phi(n), then every S-orbit reaches 0
  and S^i(n)+1<=4^D(Phi(n)+1) for all n,i>=0.
  More generally, a nondecreasing distance bound D(Phi(n))
  gives S^i(n)+1<=4^(D(Phi(n)))(Phi(n)+1).
  No fixed D and G>0 permit such a rank with
  n<=Phi(n)<=G*(n+1)*(3/2)^v_2(n+1) for every n>0.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T09:13:12Z
updated: 2026-10-26T09:13:12Z
---

# theory/models_computation/L5055_bounded_depth_rank_excursion

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5055_bounded_depth_rank_excursion/_proof|_proof]]: Finite rank sublevels force a walk to zero, and each edge expands height plus one by at most four.

***

The [proof](_proof.md) turns a chain of short rank decreases into a walk
to 0 that covers the actual forward orbit. The obstruction concerns the
stated distance and pointwise domination hypotheses. It says nothing
against arbitrary arithmetic ranks or unbounded search depth.

**Area frame.** The [[theory/models_computation/_index|models and computation
chapter]] supplies the setting of exact guarded paths. The
[[research/basin_section_rigidity/stateful_descent/_index|stateful search]]
has unbounded depth and hence lies outside this fixed-depth obstruction.

## Standing and evidence

Author-recorded proof, tier 0. The
[[research/basin_section_rigidity/stateful_descent/evidence/_index|finite
evidence]] realizes the delayed odd-run cylinders used in the proof with
exact integer branches. The general walk argument is noncomputational.

## Roadmap

The stated implication and obstruction have no remaining author proof
gap. A useful unbounded-distance rank still needs a termination proof.
