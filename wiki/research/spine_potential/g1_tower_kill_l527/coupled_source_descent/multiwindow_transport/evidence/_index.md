---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/evidence
desc: Exact source floors, variable-clock bank states, complete companion controls, a finite-price counterexample and rational conductor-tail enclosures.
tags: []
sources: []
created: 2026-10-27T16:10:00Z
updated: 2026-10-27T17:50:30Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/evidence

[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/evidence/main.py
```

The deterministic driver uses Python integers and rational fractions and
the repository's Checker. It requires no external data and takes a few
seconds. It checks every word of length at most eight for the normalized
carry bound; inverse trees at d=1..5,m=1..15 through length d+7 for the
source floor and equality case; and the entire companion state on the
specified ramp and shallow-burst prefixes. Each finite prefix uses one
ordinary original and its same smaller source throughout. The general
reset relation is also tested on explicit exact bank inputs, including
different toll valuations and post-clearance offsets.

The variable-clock test uses 400 bank inputs from a fixed deterministic
generator. It checks all 2685 available intermediate states, with a=0..4,
r=-2..5, D=1..5 and K=1..6, including the opposite next parity at the
precision boundary. For ramp realizers 103,19559,1952871 and shallow-burst
realizers 1351,910663,359523655 it traces the entire companion orbit of
n-1 until repetition. None meets its original's declared finite prefix at
any companion clock. This does not exclude another donor or a later
original endpoint.

An ascending-source orbit union resolves every positive source through
216367. It establishes that the latter has no smaller-source merger
through clock81, where its normalized completion excess is greater than
five. Its first smaller-source entry is at clock82. This refutes a proposed
upper bound of four before such an entry; it asserts no general ordering
between source size and clock price. The union retains 343998 states and
is regenerated without cached data.

The driver also checks the rational upper expression
ceil(sqrt(8^t/3^s))*(19/20)^(s+K) for the conductor-tail calculation.
On ramp block counts 2,3,4,8, the first K making this expression less
than 1/100 is respectively 191,254,325,698. These numerical checks
do not establish source admission or positive measure of an infinite
survival set.

Literal pairs 159/27, 108/111 and 615/519 test clock transfer and original
price. The cycles through 1,5,17 for 3x-1 and 1,13,17 for 5x+1 use their
native shifted coordinates. The seed-seven zero is preserved.

The all-length minimum and all-parameter transport follow from the written
proofs of L3900 and L3901. These finite checks prove neither an infinite
H1 realization nor eventual conductor growth or cofinal source selection.
