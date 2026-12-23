---
name: theory/g1_tower/L14384_even_departures_above_a_floor/evidence
desc: |
  Enumerate possible odd counts at floor 2^71 and compare the
  three drift tests with rational intervals. Check the quadratic
  cutoff on both adjacent integers.
tags: []
sources: []
created: 2026-12-23T00:40:05Z
updated: 2026-12-23T01:03:31Z
---

# theory/g1_tower/L14384_even_departures_above_a_floor/evidence

[[theory/g1_tower/L14384_even_departures_above_a_floor/_index|..]]

[[theory/g1_tower/L14384_even_departures_above_a_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L14384_even_departures_above_a_floor/evidence/main.py
uv run --no-sync python wiki/theory/g1_tower/L14384_even_departures_above_a_floor/evidence/main.py --quick
~~~

Both modes run the full census in about a second with Python
integers and fractions, the standard library and the repository
checker. The input is the floor $2^{71}$, the range of odd counts
$1$ through $10^{12}$, $q=79335$ and $w=10^{-7}$ from
[[theory/g1_tower/L14384_even_departures_above_a_floor/_index|L14384]].

The program checks the rotation grid and zero slack conditions,
the determinant and the bound on the second coordinate in
[[theory/g1_tower/L14384_even_departures_above_a_floor/_proof|Sections 4 and 5]].
It computes the range of the first coordinate for each second
coordinate. Logarithms use the 80 terms and remainder of Section 5.
An ambiguous interval comparison fails the run.

The program checks the counts 485, 178 and 73, containment of
the last set in the middle one, the least remaining count
$72\,057\,431\,991$ and the forced depth drop for
$85\,231\,069\,331$ from
[[theory/g1_tower/L377_u1_residual_collapse/census|the worked example of L377]].
It checks the quadratic inequality at $10\,927\,363\,979$ and
its failure at the next integer. It does not test the rotation
argument, limiting construction, continued fraction bound of
L376 or existence of a segment realizing any row.
