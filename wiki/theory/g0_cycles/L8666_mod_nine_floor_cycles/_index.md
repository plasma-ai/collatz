---
name: theory/g0_cycles/L8666_mod_nine_floor_cycles
desc: "L8666: Positive-gap cycle exclusion for the full integer floor graph with remainders divisible by nine remains open."
id: L8666
statement: >-
  On odd integers n>=5 prime to three, permit an edge n to m with label
  e>=1 when 3n+1=2^e m+R, 0<=R<2^e and 9 divides R. There is no
  finite directed closed walk of length K>=1 whose exponent total E
  satisfies 2^E>3^K.
status: open
depends_on: []
created: 2026-10-28T05:01:44Z
updated: 2026-10-28T05:01:44Z
---

# theory/g0_cycles/L8666_mod_nine_floor_cycles

[[theory/g0_cycles/_index|..]]

***

Call this assertion N9. Its permitted remainders are multiples of 18.
Every nontrivial ordinary unit cycle would be a forbidden walk with
all remainders zero, so N9 implies L526. It is a stronger sufficient
supplier, with no claim of strictness or independently confirmed
keystone status.

**Standing.** Open. The corresponding condition modulo three has an
explicit integer floor cycle. The mod-nine graph passes the retained
finite tests, including its entire reachable closure from every domain
vertex below 2^20. These calculations prove no assertion for arbitrary
starting values.

## How to verify the finite evidence

The
[[research/g0_cycles/shared_integer_values/literal_matching/evidence/_index|evidence entry point]]
reconstructs 566621 reachable vertices and audits a decreasing integer
rank on all 999977 edges. It fails on resource exhaustion. This is a
finite certificate construction, not a uniform rank formula.

## Roadmap

The
[[theory/g0_cycles/L8662_matched_remainder_criteria/_index|exact remainder criteria]]
characterize the full cyclic matching. Excluding positive multiples
of D in the bounded remainder box remains open, including its
zero-remainder branch. The stronger
[[theory/g0_cycles/L8667_capped_floor_descent/_index|capped-path assertion R9]]
is a live supplier. See the
[[research/g0_cycles/shared_integer_values/literal_matching/failures|failed local suppliers]]
before seeking a rank or deleting remainders.
