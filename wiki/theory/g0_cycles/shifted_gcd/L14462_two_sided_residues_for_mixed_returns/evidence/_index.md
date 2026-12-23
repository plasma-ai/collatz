---
name: theory/g0_cycles/shifted_gcd/L14462_two_sided_residues_for_mixed_returns/evidence
desc: |
  Construct the binary and ternary lists, enumerate small
  positive lifts and test exact ordinary returns.
tags: []
sources: []
created: 2026-12-23T04:45:34Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/shifted_gcd/L14462_two_sided_residues_for_mixed_returns/evidence

[[theory/g0_cycles/shifted_gcd/L14462_two_sided_residues_for_mixed_returns/_index|..]]

[[theory/g0_cycles/shifted_gcd/L14462_two_sided_residues_for_mixed_returns/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L14462_two_sided_residues_for_mixed_returns/evidence/main.py
~~~

Both modes run the full calculation in about a second using
Python integers, fractions and the repository checker.
The optional `--quick` flag gives the same coverage.

The two lists are checked for size and distinctness.
Binary searches in the sorted ternary lifts and their
translates test every representative in the interval of
Section 1 of the [proof](../_proof.md). A cutoff of ten
returns includes every representative completing six.
The program checks the whole histogram and the geometric
and logarithmic constants. Coverage of cycles by the lists
and the applications of the approximation bounds are on paper.
