---
name: theory/models_computation/non_well_founded_loop_exclusion/L5350_affine_arctic_dimension_obstruction
desc: "A finite orbit-comparison graph excludes affine max-plus Lyapunov interpretations in dimensions one, two and three."
tags: []
sources: []
id: L5350
statement: |
  Let T(n)=n/2 for even positive n and T(n)=(3n+1)/2 for odd positive n.
  Let 1<=d<=3. Over R union {-infinity}, with max-plus arithmetic, choose
  an initial vector a of dimension d, two affine maps F_b(x)=M_b tensor x
  max c_b for b=0,1, and an affine scalar output r tensor x max r0.
  Evaluate the binary digits below the leading 1 of n from left to right,
  starting at a, to obtain g(n). There is no such choice with every g(n)
  finite, g(n)>=g(T(n)) for every integer n>=2, and either g(n)>g(T(n))
  for every even n>=2 or g(n)>g(T(n)) for every odd n>=3. Coefficients may
  be arbitrary signed real numbers or -infinity, with arbitrary sparse
  support. No lower bound on the interpretation domain is assumed.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T19:56:43Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5350_affine_arctic_dimension_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5350_affine_arctic_dimension_obstruction/_proof|_proof]]: Suffix factorization, exclusion of its constant term, and a graph requiring four maximizing coordinates.

[[theory/models_computation/non_well_founded_loop_exclusion/L5350_affine_arctic_dimension_obstruction/evidence/_index|evidence/]]: Exact positive-integer paths, suffix comparisons and a solver-free exhaustive check of the 35-vertex distinct-state graph.

***

The [proof](_proof.md) reduces the statement to a finite graph whose vertices
must be assigned distinct maximizing coordinates across each edge. Its
35 vertices and 78 edges admit no three-coloring. Every edge is justified by
two retained, exact positive-integer Collatz paths, each containing both
parities. A same-suffix comparison at each vertex excludes the affine
constant from attaining that vertex's value.

For dimensions at most two, the proof also gives a direct three-cell
argument using only short paths through numbers at most 26.

This rules out the corresponding dimensions of the
[[research/models_computation/non_well_founded_loop_exclusion/_index|mixed-base loop-exclusion certificate]],
even with restricted reachable domains or only one strict dynamic rule.
It does not exclude dimensions four and above, ordinary real matrix
interpretations, or arbitrary partial orders. It establishes no exclusion
of a Collatz cycle.

## Verification

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5350_affine_arctic_dimension_obstruction/evidence/main.py
```

The checker verifies every cell, path, endpoint pairing and constant
exclusion, then exhausts the finite three-coloring problem with integer
arithmetic and no optimization solver. A four-coloring calibrates the
opposite outcome. The retained witness is the input; discovery searches
are not required.

## Standing

Proved, tier 0: author-recorded mathematical reduction and executable finite
certificate. No independent review or Lean proof is asserted. The finite
checker does not by itself verify the general interpretation-to-coloring
argument; that argument is written in the proof.

## Roadmap

The stated finite-dimensional obstruction has no remaining obligation.
[[theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/_index|L5355 supplies a different obstruction in every finite dimension when a uniform positive margin is present]].
The present graph result also allows irrational weights and pointwise
strictness with no uniform margin; that broader margin convention in
dimensions at least four remains outside both statements.
