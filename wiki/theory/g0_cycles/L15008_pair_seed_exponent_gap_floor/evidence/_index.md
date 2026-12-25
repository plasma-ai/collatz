---
name: theory/g0_cycles/L15008_pair_seed_exponent_gap_floor/evidence
desc: |
  Recompute the certificate modulo 186793, both arc tables,
  all 220 orbits at gap 1550 and both floors on every source.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/g0_cycles/L15008_pair_seed_exponent_gap_floor/evidence

[[theory/g0_cycles/L15008_pair_seed_exponent_gap_floor/_index|..]]

[[theory/g0_cycles/L15008_pair_seed_exponent_gap_floor/evidence/main.py|main.py]]: Check the exponent-gap floors with exact integers.

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15008_pair_seed_exponent_gap_floor/evidence/main.py
~~~

The full run takes about fifteen seconds. With `--quick` it takes
about five and omits only the list of all sources. The program uses
Python integers, the standard library and the repository checker.
All phases are multiplied by $2^{24}-3^{15}$, so every state is an
integer.

**Checked in both modes.**

- The primality of 186793, the order 46698 of 2, the logarithms of 3
  and of $-1$, and the inequalities behind the period floor of the
  [[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_index|conductor obstruction L2392]].
- The 140 arc residues for sums and for differences, and that each
  $A_r-s$ and $B_r-s$ is its own least representative, with largest
  absolute value 21799.
- On three words, among them the source of L2392 and the word of
  L11645, every seed below the two least gaps by direct reduction
  modulo 186793, and the least gaps by discrete logarithms.
- On the source $(1^{12},2,3,7)$, the cycles entered by the 105 pairs
  $i<j$ at sum gaps 0, 1, 1549 and difference gaps 0, 1, 3108. All
  keep 186793 and have period at least 15.
- The four seeds of part (d), and for part (c) all 220 words, their
  seeds and the cycles entered. Each orbit runs to its first repeated
  state. A step limit raises an error and is not reached.

**Checked in the full run only.** All 817190 words of length 15 and sum
24. Both least gaps are found from discrete logarithms, without arcs,
and compared with the formulas $1563-S$ and $3102+R$ on every source.
The counts of Section 6 of the [proof](../_proof.md) are compared
exactly.

**Not checked.** Part (b) for all chains, all seeds and all
transients: the proof carries these quantifiers, and the program tests
only the finite sample above. No check concerns an integer cycle.
