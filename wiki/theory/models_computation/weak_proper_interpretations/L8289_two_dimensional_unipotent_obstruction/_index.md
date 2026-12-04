---
name: theory/models_computation/weak_proper_interpretations/L8289_two_dimensional_unipotent_obstruction
desc: "No two-dimensional affine binary state with unipotent odd linear part has a weak length-plus-positive-quadratic value."
tags: []
sources: []
id: L8289
statement: |
  Let J,A be arbitrary real two-by-two matrices with J unipotent.
  For arbitrary s,c0,c1 in R^2 define z(1)=s,
  z(2m)=A z(m)+c0, z(2m+1)=J z(m)+c1. For every positive definite
  quadratic form Q, the value W(n)=floor(log_2 n)+Q(z(n)) fails
  W(n)>=W(C(n)) for some integer n>=2, where C is shortcut 3x+1.
status: proved
tier: 0
depends_on: [L8283, L8288]
created: 2026-10-27T21:24:36Z
updated: 2026-10-27T21:24:36Z
---

# theory/models_computation/weak_proper_interpretations/L8289_two_dimensional_unipotent_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8289_two_dimensional_unipotent_obstruction/_proof|_proof]]: Periodic spectral transfer and scalar drift tails exclude every two-dimensional unipotent odd map.

[[theory/models_computation/weak_proper_interpretations/L8289_two_dimensional_unipotent_obstruction/evidence/_index|evidence/]]: Exact exceptional-block traces, scalar tail counts, and the two-cycle coordinate change.

***

The [proof](_proof.md) excludes an invertible zero map that mixes the
two Jordan directions by comparing exact periodic-block spectral radii.
Long blocks leave one conjugacy class, and the five-bit transition
00101 -> 01111 contradicts it. For triangular zero maps, scalar tail
inequalities either contradict the second coordinate directly or force
its odd drift onto a fixed point or a two-cycle. An explicit change of
state then reduces the remaining case to the translation obstruction.

The [evidence](evidence/_index.md) checks the exceptional matrices,
digit-count interfaces and the state change exactly. This is an author
proof, tier 0. It is not an independent examination or a boundedness proof.

[[theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/_index|The rank-one result]]
handles every singular zero map in this dimension, and also applies in
higher dimension. Nonunipotent odd maps and higher-dimensional invertible
or higher-rank zero maps remain outside this claim. The four invariant
sets in the
[[research/models_computation/weak_proper_interpretations/signed_affine_construction|whole-target construction]]
remain unsupplied.

## Roadmap

The stated exclusion has no remaining mathematical gap; the cases it leaves out are named above.
