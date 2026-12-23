---
name: theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run/evidence
desc: |
  Check the residue restrictions, upper masses, three truncated
  renewal sums and geometric tails by integer arithmetic.
tags: []
sources: []
created: 2026-12-23T03:08:44Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run/evidence

[[theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run/_index|..]]

[[theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run/evidence/main.py|main.py]]: ...

***

Run from the repository root in the project environment.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run/evidence/main.py
~~~

Both the default and the optional `--quick` mode perform the
same check. Allow a few seconds. The program uses the shared
checker with Python integers and rational numbers.

For long weights two and three, the program constructs the
residue supports modulo 256 and 32 respectively. It verifies
the separation of orientations, the vanishing for odd shifts
and the disjoint domain and image for the two half weights.
It checks the upper masses by integer powers. For each of the
three mass pairs it rounds prefix masses up to multiples of
$10^{-24}$ at each bit length through 1000, keeps the products
exact in the kernel and checks the tail by a geometric sum.

This verifies the finite inequalities in the
[proof](../_proof.md) of
[[theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run/_index|L14444]].
The energy recurrence, the use of separation and the uniform
exceptional set require the proof. The program tests no
instance of the asymptotic cycle bounds. The final section of
the proof derives them using the separate logarithm estimate.
