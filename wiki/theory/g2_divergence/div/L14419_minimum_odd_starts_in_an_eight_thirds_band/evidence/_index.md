---
name: theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band/evidence
desc: |
  Check twelve minima by exact iteration and modular subset
  sums. Verify the overlapping ranges through 136 and the
  largest circular gap ratio for the first 53 phases.
tags: []
sources: []
created: 2026-12-23T03:05:22Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band/evidence

[[theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band/_index|..]]

[[theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band/evidence/main.py
~~~

Both modes take a few seconds and use the standard library
and repository checker. The optional `--quick` flag runs the same
checks. All arithmetic uses integers or exact fractions.

For each row of the [table](../_proof.md) the program
tests every odd start from $3$ through $6700$. It checks
the cutoff through length $92$. In the seven rows without
a small solution, it computes the minimum over the possible
last halving totals using two full lists of subset sums.
It checks each displayed witness separately by forward
iteration, brackets its square by powers of three and
checks that the ranges cover all lengths through $136$.

The program also sorts the $53$ fractions of Section 4,
including the gap across the endpoint, and checks the two
bounds involving $H$. The reduction to subset sums, the
cycle exclusion and the use of a repeated word at every
possible failure length are proved on paper. The check
gives no bound on the minimum beyond the stated range.
