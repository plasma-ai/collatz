---
name: theory/models_computation/pair_trace/L6040_dense_boundary_joins
desc: "Two full-conductor unequal-count families join dense positive-integer prefixes from smaller sources; a complete source pool refutes universal coverage by doubled boundaries."
tags: []
sources: []
id: L6040
statement: |
  For the shortcut positive 3x+1 map and d>=2, let a positive integer n
  have the actual word w=1^d01, and put v=1^(d+1)00.
  Then F_v(2n+1)=F_w(n). If n=60 mod81,
  the incoming word 11110v starts at m=(64n-33)/81 with relative
  clock 81/64. If n=159 mod729, the incoming word 11110110v
  starts at m=(512n-489)/729 with relative clock 729/512.
  In both cases 0<m<n and the entire incoming parity word is actual.
  These families do not cover all starts: for n=27, every j>=1
  satisfies kappa(2^j*(n+1)-1)<=2^j, where kappa is the supremum
  of clocks of actual positive-integer incoming heads, including empty.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:59:44Z
---

# theory/models_computation/pair_trace/L6040_dense_boundary_joins

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6040_dense_boundary_joins/_proof|_proof]]: Explicit whole-head affine equations give two smaller-source families; complete first-hit and cycle enumeration limits the doubled-source repair.

[[theory/models_computation/pair_trace/L6040_dense_boundary_joins/evidence/_index|evidence/]]: Actual parity replay and full conductors check the two joining families, while complete small-source trajectories decide all doubled boundaries for the retained counterexample.

***

The [proof](_proof.md) retains the entire conductor in each
constructed word. The tail uses the actually reachable boundary
$2n+1$, with relative clock $1/2$; its prepended head pays that loss.
[[theory/models_computation/pair_trace/L6038_dense_word_geodesics/_index|The general discrepancy boundary]]
provides context but is not needed to verify these two literal families.

The counterexample concerns the restricted family
$2^j(n+1)-1$, not every reachable discrepancy. In particular it does
not refute the smaller-source join of 27 at time 59. The claimed
inequality $\kappa(2n+1)\leq2\kappa(n)$ is false as well:
at $n=159$, source 111 reaches 319 with clock $729/256>2$,
while $\kappa(159)=1$.

## Verification

Author-recorded, tier 0. The [evidence](evidence/_index.md) checks
sixteen CRT-compatible actual family members, the complete source
pool for the doubled-family counterexample, and both literal controls.
The formulas prove each family for every stated $d,n$; the finite
checks are not a coverage proof.

## Roadmap

A supplier forcing one of these
classes, or another paid reachable boundary, remains unknown.
