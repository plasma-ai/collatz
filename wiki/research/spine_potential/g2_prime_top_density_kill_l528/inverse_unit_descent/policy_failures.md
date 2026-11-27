---
name: research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/policy_failures
title: Complete-forest tests of inverse policies
desc: |
  Exact branch-loss witnesses, endpoint and side-aware repairs, minimum
  connecting heights, and early-arrival controls for positive inverse descent.
tags: []
sources: []
created: 2026-10-26T05:40:00Z
updated: 2026-10-26T05:40:00Z
---

# Complete-forest tests of inverse policies

***

These author-recorded finite results test the search links of the
[[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/_index|least-seed inverse sketch]].
They assert no divergent counterexample to L528. Every negative forest
statement uses completed ordinary positive orbits, not a search cutoff.

## Complete forests certify permanent branch loss

Write U_n for the union of the forward orbits of 1,...,n-1. It is
forward closed. If an inverse policy reaches z outside U_n, no
continuation of that branch can end below n: a continuation would give
a smaller start whose forward orbit contains z. Thus exact membership
in a completed finite U_n certifies permanent loss without any growth
theorem for the policy's later values.

Define the uncapped literal policy at z>=n by taking j=v3(2z+1)
and the block child I_j(z). If that child is at least n and divisible
by three, decrease j by one when j>=2; otherwise take I_0(z)=2z.
For a depth cap B first replace j by min(j,B). Retain the entire unit
quotient at every step. A multiple of three above n is a dead branch.

Define the full-inverse greedy policy R0 by taking (2z-1)/3 whenever
integral and either below n or not divisible by three; otherwise double.
All thresholds here refer to the original n.

## Original endpoint and replenishment controls

| n | y | Least ordinary ancestor below n | Least depth-two prefix ancestor |
| --- | --- | --- | --- |
| 59 | 67 | 39 | none |
| 2043 | 2299 | none | none |
| 7163 | 7651 | 3183 | none |

The exact positive paths in the two successful ordinary cases are

```text
39,59,89,134,67;
3183,4775,7163,10745,16118,8059,12089,18134,9067,
13601,20402,10201,15302,7651.
```

Their maximum depths are 3 and 4. Thus the prefix cap can block a
merger that the H2 transport interface allows. The depth-two table
checks every vertex including the endpoint; these three endpoints
themselves have depth at most two.

For r=1,...,4 let J be the least positive exponent with
`2^J=-5 mod 3^(2r+1)`, put `V=(2^J+5)/3^(2r+1)` and
`n=4*8^r*V-7`. The retained checker replays `10(110)^r` to 2^J and
runs the literal policy at each block endpoint in both capped and
ordinary modes. All succeed. The first `10` block already descends
below n, so these examples do not supply a least-divergent-seed theorem.

## Literal and full greedy failures

For n=15, y=T^6(n)=20 has the smaller ancestor 7 along
`7,11,17,26,13,20`. The literal policy doubles to 40, outside U_15,
whose maximum is 26. This illustrates its even-final grammar limitation.

There is also a failure within that grammar. For n=159 and
y=T^12(n)=2308,

```text
2y+1=4617=3^5*19,       I_5(y)=607.
```

The complete forest U_159 contains 2308 with least ancestor 27, but
not the ternary unit 607. The path from 27 ends in an even step and
therefore decomposes into the allowed blocks. The literal policy
nevertheless commits to a permanently losing branch.

The same seed has its first arrival in U_159 at k=7, y=911, with
actual predecessor 607. R0 takes that predecessor and loses. U_159
has 255 values, maximum 4616, and every smaller start completes within
78 distinct values.

Running R0 at each successive endpoint does not repair it: the first
descent of 159 is at sigma=21, every endpoint k=7,...,20 is available,
and each greedy run loses. Runs at k=7,...,12 reach 607; runs at
k=13,...,20 reach 769. Both values are outside U_159. The true pd
indices of depth at most two before sigma are
`9,10,11,12,14,16,18,19,20`, so selection of the next shallow pd point
fails as well on this finite control.

## Using the actual preceding edge

The first-arrival lemma
[[theory/g2_divergence/L4200_first_arrival_side_branch/_index|L4200]]
motivates R3: start R0 at each side root instead of retracing the
original predecessor. It repairs 159 at k=7: the side root 1822 has
a greedy path to 111<159.

It fails at n=511, k=1, y=767. The side root 1534 is available from
447, but the inverse greedy trace is

```text
1534,3068,2045,1363,
```

with 1363 outside U_511. For n=807 it loses every possible side root
between first arrival K=5 and first descent sigma=8:

| k | y_k | Side root | Exact failure |
| --- | --- | --- | --- |
| 5 | 2045 | 4090 | R0 reaches 1435 outside U_807 |
| 6 | 3068 | 6136 | The side root is outside U_807 |
| 7 | 1534 | none | No alternate predecessor |

The available ordinary path to the first of these endpoints is

```text
447,671,1007,1511,2267,3401,5102,2551,3827,5741,8612,
4306,2153,3230,1615,2423,3635,5453,8180,4090,2045.
```

Starting from 4090, the greedy inverse path reaches 2153 and takes
1435, while the displayed successful continuation passes through 4306.
Thus the side-root information alone does not make greed complete.

## Unbounded backtracking and exact connecting heights

Complete inverse search under increasing height ceilings repairs the
branch losses conditionally on a witness existing. These are exact
minimum peaks among all paths from smaller positive starts:

| n | y | Minimum connecting peak | A successful start |
| --- | --- | --- | --- |
| 159 | 911 | 3644 | 111 |
| 807 | 2045 | 8612 | 671 |
| 54399 | 81599 | 5501708 | 17647 |

For each row the evidence replays a retained path and exhausts the
full inverse graph under the integer ceiling one less than its peak.
That finite graph has no smaller start. At the stated peak complete
backtracking succeeds. The exact paths are the input witnesses in
`evidence/assets/paths.json`.

For the last row y=T(n), exactly twelve smaller starts reach y.
Following every smaller start to repetition independently confirms
the least ancestor 17647 and minimum peak 5501708. Since
`64y=5222336`, a fixed 64y search ceiling misses every witness.
This refutes that ceiling, not all finite ceilings or fair unbounded
backtracking. The first row's short witness is

```text
111,167,251,377,566,283,425,638,319,479,719,1079,1619,
2429,3644,1822,911.
```

## Early endpoint availability

Let K be first membership in U_n and sigma first descent below n.
The following counts use the complete eventually periodic future to
determine pd, rather than a truncated prefix:

| n | K=sigma | True depth-at-most-two pd times before sigma | Whole-orbit maximum depth | Visits to [n,16n] before sigma |
| --- | --- | --- | --- | --- |
| 27 | 59 | 20 | 6 | 34 |
| 23547 | 18 | 13 | 2 | 18 |
| 183067 | 92 | 33 | 7 | 87 |
| 106239 | 97 | 40 | 9 | 35 |

[[theory/g2_divergence/L4201_capped_early_arrival_obstruction/_index|L4201 records the entire depth-two example precisely]].
Neither a whole depth cap nor these counts of shallow anchors or
moderate-height visits force arrival before first descent on all
convergent controls. A hypothetical divergent H2 orbit needs an
additional argument; these data do not prove its impossibility.

**Reproduction.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/evidence/_index|evidence entry point]]
recomputes every finite assertion on this page. No success log or
discovery-census count is a premise.
