---
name: theory/wall/smooth_flow
desc: |
  The smooth-flow family: the Chamberland-extension rigidity kill —
  the non-constant connection cocycle with its certified oscillation
  floor, the flow-embedding criterion it feeds (no interpolating
  semiflow), and the stage-2 annihilation test showing the connection
  modulus is interpolation decoration; smooth-level rigidity reads
  exactly the sign of 2^A - 3^m and nothing more.
tags: []
sources: []
created: 2026-07-23T21:45:00Z
updated: 2026-12-15T07:15:39Z
---

# theory/wall/smooth_flow

[[theory/wall/_index|..]]

[[theory/wall/smooth_flow/L13887_zero_infimum_of_the_connection_modulus/_index|L13887_zero_infimum_of_the_connection_modulus/]]: The connection modulus on the negative unit interval has
infimum zero for polynomial deformations preserving all integer
values and slopes. The bound decreases geometrically in degree.

[[theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_index|L171_connection_cocycle_nonconstant/]]: L171 (connection cocycle non-constant): on Chamberland's extension
f_C of the shortcut map T, on the heteroclinic interval [-1, 0]
(multipliers exactly 1/2 at 0, 3/2 at -1), the connection cocycle
E = s0 - s1 of the two Koenigs clocks is NOT constant: certified
osc(E) >= 0.00398479854300 > 3.984e-3 (time units), with the strict
dip chain E(X_LO) < E(-1/2) < E(X_HI) putting both signs on the
anchored modulus. Proved; map: shortcut T via f_C.

[[theory/wall/smooth_flow/L177_flow_embedding_criterion/_index|L177_flow_embedding_criterion/]]: L177 (flow-embedding criterion): for any real-analytic f on
[-1, 0] with the connection data (endpoints fixed, multipliers
exactly 1/2 at 0 and 3/2 at -1, f' > 0, f > id inside), the
connection cocycle E = s0 - s1 is constant iff f embeds in a
real-analytic multiplier-faithful flow iff f embeds in a merely
endpoint-differentiable interpolating semiflow. Corollary with
L171's certified floor: Chamberland's f_C admits NO interpolating
semiflow. Proved; map: shortcut T via f_C.

[[theory/wall/smooth_flow/L178_stage2_annihilation_test/_index|L178_stage2_annihilation_test/]]: L178 (stage-2 annihilation test): explicit quadratic slope-faithful
deformation f_h* = f_C + h* sin^2(pi x) (exact dyadic Chebyshev coefficients
n_k/2^40) has certified connection modulus osc(E_h*) <= 0.000249547,
strictly below L171's certified floor for f_C in both unit conventions. Thus
the modulus is annihilable interpolation decoration; the interpretation that
smooth rigidity sees only sign(2^A - 3^m) is uncertified. Proved; map:
shortcut T via f_C.

***

The smooth-flow family holds the wall's analytic-rigidity kill: on
Chamberland's real extension the Koenigs connection cocycle is
provably non-constant, so the map embeds in no multiplier-faithful
flow and admits no interpolating semiflow; and an explicit
slope-faithful deformation drives the connection modulus below the
certified floor, proving the modulus is annihilable interpolation
decoration rather than integer-data content. What survives of any
smooth-rigidity route is exactly the sign of 2^A - 3^m.

One named object of the prior registry's glossary died with its
route and is recorded here: O1–O8, the global-flow obstruction
table — eight walls killing global smooth/holomorphic flow
constructions for both signs, each with a two-integer death
certificate, used to reject flow proposals by lookup. The table
itself is not filed in the corpus; the family's claims above carry the
rigidity kills that survive, and any revived flow proposal is
priced against them, not against the table.
