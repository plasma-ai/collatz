---
name: theory/models_computation/L14514_two_generators_in_brin_2v/evidence
desc: |
  Compute the two level signs, trace the eight-point and
  ten-point witnesses and check the fourth-power partitions
  for the separate example on eight leaves.
tags: []
sources: []
created: 2026-12-24T01:20:24Z
updated: 2026-12-24T01:20:33Z
---

# theory/models_computation/L14514_two_generators_in_brin_2v/evidence

[[theory/models_computation/L14514_two_generators_in_brin_2v/_index|..]]

[[theory/models_computation/L14514_two_generators_in_brin_2v/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/L14514_two_generators_in_brin_2v/evidence/main.py
~~~

Allow a second in either mode. The optional `--quick` flag
omits only the enumeration of the group on eight leaves.
The [program](main.py) contains all inputs and uses exact
integers and strings, the standard library and the repository
checker.

For Sections 1 and 2 of the [proof](../_proof.md), the program
builds the ternary permutations from the sections in
[L14491, Theorem 4A](../../L14491_infinite_periodic_subgroup_of_brin_2v/_proof.md).
It counts transpositions at depths two and three and checks
the orders of $X,Y,XY$ at depth three. It tests all nine
starting residues for the two run bounds, leaving the label
at multiples of nine free. It checks the product cycle on
each path shape with one through six sheet pairs.

For Section 3 it runs four ticks per date using the transition
table in L14491, Section 2. It translates the colors even at
a wall $W$. The two tapes must give the tags `W020W` and
`10000W`. On sheet zero it checks the two date-one stream
pairs and distinguishes the dates in each component by their
binary encodings with infinite zero tails. The cycles of
lengths eight, ten and twelve give the same least common
multiple as the six possible lengths.

Section 4 uses the first written factor first. The program
keeps the children of each unsplit cylinder in order, so
an interchange inside such a cylinder would fail the
partition check. It tests the product sources, all four
successive targets in each order, the valid cancellation
and the two unequal images. Full mode closes the eight-leaf
permutations under both generators and checks the size 192.

The index argument, the transfer between legal words and
tapes, and the assertions about arbitrary group elements
remain mathematical proofs.
