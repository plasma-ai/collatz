---
name: theory/g0_cycles/L2918_unbounded_post_cut_paths
desc: "Ordinary W paths can remain disjoint for arbitrarily many returns after a separate normalization cut; finite clock and popcount constraints do not force bounded exit."
tags: []
sources: []
id: L2918
statement: |
  For every positive integer M there are a dyadic height H and two
  positive ordinary literal W paths, each containing M+1 complete
  returns with odd terminal coordinate, whose full integral expansions
  are internally distinct and mutually disjoint. Their first returns
  have (q,s)=(2,3) and (2,4); their normalized bulk paths straddle
  the cut 4*2^H at the third bulk step, when the first clock expires
  and the second has one step remaining. Both then continue through
  M further legal returns. Thus no height-independent bound on forced
  exit or coalescence after that event holds for ordinary W paths.
  Separately, every ordinary W return with odd terminal coordinate
  ends with a division-by-four homogeneous row, every even expanded
  vertex is divisible by four, and its carry reset reduces binary
  popcount by exactly s, the number of its homogeneous rows.
status: proved
tier: 0
depends_on: [L2915]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:12:49Z
---

# theory/g0_cycles/L2918_unbounded_post_cut_paths

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2918_unbounded_post_cut_paths/_proof|_proof]]: An all-length ordinary CRT construction after a separate cut, together with exact clock, gap and popcount constraints.

[[theory/g0_cycles/L2918_unbounded_post_cut_paths/evidence/_index|evidence/]]: Exact constructive post-cut paths, all literal valuations and first-return guards, final-row and popcount identities, and comparison-map controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
an ordinary Chinese-remainder construction for every finite M,
including all first-return guards and disjointness. The
[evidence](evidence/_index.md) reconstructs its exact physical paths.
No rational or 2-adic cycle is substituted for an ordinary path.

The theorem refutes a proposed bounded continuation repair for the
[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/_index|W
carry expansion]]. It neither constructs a positive cycle nor rules
out a bound depending on H, a rank on an entire closed source, or
a different complete-context argument.

The proof also gives the exact exceptional gap laws and two signs
of the defect produced by dropping the division-count guard.
Popcount conservation around a putative cycle remains an identity,
with no strict inequality. No result about L526's truth follows.

## Roadmap

The bounded post-cut claim is false at the stated pathwise scope.
A replacement must exploit regeneration of all guides around the
same closed ordinary source, beyond any fixed continuation length.
