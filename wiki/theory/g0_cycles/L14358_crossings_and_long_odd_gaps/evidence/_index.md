---
name: theory/g0_cycles/L14358_crossings_and_long_odd_gaps/evidence
desc: |
  Exact checks of the eight crossing trees, first descent below
  one million and the number of assignments to a long gap.
tags: []
sources: []
created: 2026-12-23T00:45:42Z
updated: 2026-12-23T01:03:31Z
---

# theory/g0_cycles/L14358_crossings_and_long_odd_gaps/evidence

[[theory/g0_cycles/L14358_crossings_and_long_odd_gaps/_index|..]]

[[theory/g0_cycles/L14358_crossings_and_long_odd_gaps/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14358_crossings_and_long_odd_gaps/evidence/main.py
~~~

The default and `--quick` runs are identical. Allow a few seconds
with the repository checker and the Python standard library.
All computations use integers and exact fractions.

For the [[theory/g0_cycles/L14358_crossings_and_long_odd_gaps/_proof|crossing proof]],
the program counts the open nodes and last open depth through
depth 44 in all eight cases. It compares the strings following
a common gap in both residue classes modulo three. It tests all
499999 odd starts from 3 through 999999 for first descent in at
most 176 shortcut steps and verifies the nominal spread bound.

For each gap length 3 through 7 the program tests all allowed
residues modulo 243 and four earlier gaps on each arm. For the
additional steps it stores only the smallest and largest nominal
sizes, with denominator 81 relative to the start of those steps.
The intersection of the size intervals depends only on these
extremes. The joint count checks the five maxima in Section 5.

The computation tests the finite reductions. It does not test
an instance of a nontrivial cycle or verify the rank theorem.
