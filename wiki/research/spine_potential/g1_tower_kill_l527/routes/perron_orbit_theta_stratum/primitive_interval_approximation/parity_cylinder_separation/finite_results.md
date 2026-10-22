---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/finite_results
title: Exact finite minima and literal controls
desc: |
  Exhaustive minima at four plateau lengths retain every minimizing
  word and its endpoint qualifications. Complete height-constrained
  searches extend the finite test to length 128 without an
  asymptotic conclusion.
tags: []
sources: []
created: 2026-10-21T17:26:23Z
updated: 2026-10-21T17:26:23Z
---

# Exact finite minima and literal controls

This is finite author evidence by Plasma AI for the
[parity-cylinder sketch](_index.md). The [entry point](evidence/_index.md)
recomputes every stated domain and checks the retained exact inputs.
No finite minimum is used as evidence of a cofinal conclusion.

## Exhaustive domain

For each M=2,4,8,16, use d=log_2(M)+6 and every word in
{0,1}^M, separately for each fixed B=1,3,5,7. Bits are written
in time order; 0 is the shorter gap and 1 the longer gap.
This is 263248 word-denominator pairs. All raw minima exceed
2^(6M), an exact finite inequality checked by integer arithmetic.

The table gives floor(log_2(min_b Delta_b(B))). The exact integer
minimum, every tied word's T, modulus, residue, centered numerator,
all intermediate anchors, and terminal qualification are retained
in [cylinder_minima.json](evidence/assets/cylinder_minima.json).
The last column is v_2(Y_terminal+B), in the order of the displayed
words. Depth zero means an even terminal numerator.

| M | B | Floor of log minimum | All minimizing words | Terminal depths |
|---|---|---|---|---|
| 2 | 1 | 16 | `00` | 1 |
| 2 | 3 | 15 | `10`, `11` | 0, 2 |
| 2 | 5 | 15 | `00` | 2 |
| 2 | 7 | 12 | `00`, `01` | 0, 3 |
| 4 | 1 | 37 | `0010`, `0011` | 0, 0 |
| 4 | 3 | 37 | `0000` | 2 |
| 4 | 5 | 34 | `0000`, `0001` | 0, 0 |
| 4 | 7 | 37 | `0000` | 1 |
| 8 | 1 | 90 | `10000010` | 3 |
| 8 | 3 | 91 | `00101010` | 6 |
| 8 | 5 | 92 | `10000010` | 3 |
| 8 | 7 | 90 | `10000000` | 1 |
| 16 | 1 | 198 | `0000001100110000`, `0000001100110001` | 0, 1 |
| 16 | 3 | 197 | `0000100100001000` | 3 |
| 16 | 5 | 199 | `1000000001001000`, `1000000001001001` | 0, 0 |
| 16 | 7 | 198 | `0100010111110100` | 1 |

Every raw minimizer realizes its stated finite parity prefix over B.
None of these raw minimizers has the required next plateau depth
d+1. This observation does not remove it from the raw minimum.
The asset separately retains all minima for the terminal-odd
refinement and the next-depth refinement, with their larger moduli.
Neither refinement imposes a global past or an infinite future.

For example, at M=2 and B=7 the raw minimum is 4217. Both
words `00` and `01` have T=2699 and residue 4217, with moduli
262144 and 524288 respectively. Their anchor numerators are

```text
00: 4217, 18041, 77090;
01: 4217, 18041, 38545.
```

The second terminal value is odd but has depth 3, not the next
plateau's depth 8. The next-depth minimum instead has word `00`,
modulus 134217728, residue 121376889 and centered numerator
-12840839. Its last numerator is -234288391, of depth 8 over B=7.
This distinguishes a raw cylinder, a maximal final gap, and an
exact next depth without conflating any of them with an infinite
realizer.

## Actual finite trajectories from the beginning

The [global controls](evidence/assets/global_controls.json) contain
64 rational seeds p/B in lowest terms, with both signs, for each
scale M=2,4,8,16 and B=1,3,5,7. The two global choice patterns
are all-short and alternating. Each control starts at global run
zero, uses the actual changing depths, and covers the first 2M
prescribed run-and-gap blocks. Every interior gap ends at an odd
anchor; the last gap is only a finite prefix and need not be maximal.
The seeds were constructed from the full finite parity congruence;
the checker iterates the shortcut map step by step from each p/B.

These controls check that runs k=M-1 through 2M-2 have depth d,
the next run has depth d+1, and the cleared identity and fixed-seed
height hold on that actual plateau. A replacement of y by y+1 is
detected, as is reversal of the bit/gap convention. The seeds are
finite controls, chosen separately at different scales. They are
not one fixed seed realizing the infinite logarithmic family.

## Complete bounded-height searches

The [two-prefix construction](height_search.md) exhausts
|Y|<=2^(floor(25M/8)) for each tested B without scanning every
integer. It enumerates all prefix hits and follows their exact
forced continuations. The four entries in each hit column below
are ordered by B=1,3,5,7. A hit counts a (Y, prefix-word) pair;
different final-gap choices can describe the same integer.

| M | Prefix length j | Short target J | Prefix hits | Distinct integers |
|---|---|---|---|---|
| 2 | 1 | 1 | 0, 0, 0, 0 | 0, 0, 0, 0 |
| 4 | 2 | 2 | 0, 0, 0, 0 | 0, 0, 0, 0 |
| 8 | 3 | 3 | 0, 0, 0, 0 | 0, 0, 0, 0 |
| 16 | 4 | 5 | 2, 2, 2, 7 | 1, 1, 1, 5 |
| 32 | 7 | 9 | 1, 1, 0, 0 | 1, 1, 0, 0 |
| 64 | 12 | 16 | 18, 12, 16, 9 | 11, 10, 9, 6 |
| 128 | 23 | 29 | 1, 1, 3, 3 | 1, 1, 3, 2 |

No integer in these complete hit lists survives to J=ceil(4M/a),
hence none survives to M. The [height-search asset](evidence/assets/height_search.json)
retains every signed candidate, prefix word, successful forced
prefix and precise failure endpoint. The checker reconstructs
the joins and checks each failure by direct shortcut iteration.
At the original four scales it also matches the exhaustive minima
at the exact height boundary, with no hits one unit below it.

This is a finite separation certificate for 28 height domains.
There is no reduction from these domains to all n or all fixed B.
The open obligation is the uniform arithmetic separation stated in
the sketch, with its original quantifiers and compatibility.
