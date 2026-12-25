---
name: theory/models_computation/L15055_limit_interval_for_the_real_map
desc: |
  Almost every start above three quarters enters the
  rotation interval of the real map. The proof needs an
  integer count and does not cover exceptional starts.
tags: []
sources: []
id: L15055
statement: |
  Write [x] for the nearest integer, ties down. Set
  F(x)=3^([x] mod 2) x/2. For Lebesgue almost every x>3/4
  the orbit enters (3/4,9/4], has limit set [3/4,9/4]
  and visits each (a,b] in that range with frequency
  log_3(b/a). [map: nearest integer real map F]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T22:55:16Z
updated: 2026-12-24T22:55:16Z
---

# theory/models_computation/L15055_limit_interval_for_the_real_map

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15055_limit_interval_for_the_real_map/_proof|_proof]]: On dyadic rays a first failure would have an invariant
law. The implied upper bound on entry conflicts with a
certified covering.

***

**The rotation interval attracts almost every start above its lower end.**

## Statement

For $x>0$ put $F(x)=3^{[x]\bmod2}x/2$, with $[x]$ the
nearest integer and ties rounded down. For Lebesgue almost
every $x>3/4$ there is a visit to $J=(3/4,9/4]$.
The set of subsequential limits is $[3/4,9/4]$ and the
frequency of visits to $(a,b]$ is $\log_3(b/a)$ for every
$3/4\le a<b\le9/4$.

## What it says

The lower limit equals $3/4$ almost everywhere on this
domain, as asked in
[[../library/inselmann_2024_real_collatz/conjecture_1_4|Inselmann's Conjecture 1.4]].
Halving the coordinates gives the case $c=1/2$ of
[[../library/vasilyev_2026_real_steps/conjecture_5_5|Vasilyev's Conjecture 5.5]].
In those coordinates starts below $3/8$ are already
below $9/8$.

## What it does not give

The argument uses the specific arc of odd decisions.
It makes no assertion about all shifts, all real orbits
or the integer Collatz map.

## What was on file and what is new

The search for real step maps and Inselmann in the theory
pages found no entry proof of this kind. The
[[../library/inselmann_2024_real_collatz/proposition_2_1|rotation on the interval]]
is known. The work is to force entry.

## Standing

The proof derives the
[[../library/vasilyev_2026_real_steps/lemma_2_2|order property]]
and uses the argument for
[[../library/vasilyev_2026_real_steps/proposition_5_3|the phase alternative]].
It constructs a second section on dyadic rays and compares
two bounds for the same integral. A separate reader checked
the argument and another checked the finite computation.

## How to verify

Read `real_entry` through the end of its proof in
`paper/parts/p02_two_starts/pair_law.tex`. From the root run
`python3 -I -B paper/checks/entry.py`. The check uses exact
fractions and bounded integers for the upper sum and
covering, with a C++17 compiler supporting 128-bit integers
and little-endian storage. Allow 15 minutes with six workers
and 1 GiB of memory. It does not prove the reduction to
these comparisons.

## Roadmap

Uniqueness in the associated graph requires additional
control of paths arriving from arbitrarily early rows.
