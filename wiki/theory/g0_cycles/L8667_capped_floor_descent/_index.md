---
name: theory/g0_cycles/L8667_capped_floor_descent
desc: "L8667: Uniform strict descent of capped positive-gap paths in the mod-nine floor graph remains open."
id: L8667
statement: >-
  Let x_0,...,x_K be odd integers at least five prime to three,
  with K>=1, positive integers e_j, and integers 0<=R_j<2^e_j
  divisible by nine, satisfying 3x_j+1=2^e_j x_(j+1)+R_j.
  Put S_j=sum_(i<j)e_i and E=S_K. If 2^E>3^K and
  S_j<=ceil(Ej/K) for every j, then x_K<x_0.
status: open
depends_on: []
created: 2026-10-28T05:01:44Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L8667_capped_floor_descent

[[theory/g0_cycles/_index|..]]

***

Call this assertion R9. A positive-gap closed walk can be rotated
at a maximum of S_j-Ej/K to satisfy even the floor caps. Thus R9
implies [[theory/g0_cycles/L8666_mod_nine_floor_cycles/_index|N9]] and
L526. R9 also excludes nonclosed nondecreasing transients; those
additional obligations are not consequences of cycle exclusion alone.

**Standing.** Open. Complete finite tests at eight pairs (K,E) find
no counterexample. The statement has not been proved uniformly and
is not an independently confirmed weaker keystone.

## How to verify the finite evidence

The
[[research/g0_cycles/shared_integer_values/literal_matching/transport|source bound and dominance recurrence]]
reduce each fixed cell to a complete finite test without a cutoff on
intermediate values. Run the
[[research/g0_cycles/shared_integer_values/literal_matching/evidence/_index|full evidence]]
to reproduce all eight cells. The quick invocation omits this census.

## Roadmap

Use the ordered bounded cost in
[[theory/g0_cycles/L8662_matched_remainder_criteria/_index|L8662]] to
bound the least feasible source above its endpoint, uniformly in the
word and cell. A full matched transient counterexample would refute
R9 but still leave the closed supplier N9 open. Fixed-period shifts,
blockwise compensation and greedy remainder removal cannot supply
this missing comparison at their tested scopes.
