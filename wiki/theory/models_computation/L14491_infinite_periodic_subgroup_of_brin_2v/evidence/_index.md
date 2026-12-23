---
name: theory/models_computation/L14491_infinite_periodic_subgroup_of_brin_2v/evidence
desc: |
  Check the machine, the two rectangle partitions, local
  translations, tree relations and an eight-point component.
tags: []
sources: []
created: 2026-12-23T06:28:49Z
updated: 2026-12-23T06:31:38Z
---

# theory/models_computation/L14491_infinite_periodic_subgroup_of_brin_2v/evidence

[[theory/models_computation/L14491_infinite_periodic_subgroup_of_brin_2v/_index|..]]

[[theory/models_computation/L14491_infinite_periodic_subgroup_of_brin_2v/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/L14491_infinite_periodic_subgroup_of_brin_2v/evidence/main.py
~~~

Both modes take a few seconds on a single processor. The
optional `--quick` flag runs the same checks. The program
uses exact arithmetic, the standard library and the repository
checker. The transition rules in the [proof](../_proof.md)
are the only input.

The program inverts the twelve entries and checks the phase
and section on 1,296 local patterns. It derives the induced
steps from individual ticks, tests insertion in both directions
and checks first visits for two left zeros. It tests the color
equations on all 2,916 local inputs. For rightward moves the
nine choices for the next cell are separate rectangles. A common
grid verifies that the 10,692 inputs and the 10,692 outputs
each partition the square.

For particular tree words, close their sections recursively.
Section lengths cannot grow. Trivial permutations at the root
of every section prove the identity on all levels. The order
tests also check the powers with each prime factor removed.
An eight-point component shows that a tree relation can fail
on the full tape space.

The induction for long zero strings, the transfer of words
and the order argument for arbitrary group elements remain
mathematical proofs.
