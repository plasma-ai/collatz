---
name: theory/g0_cycles/L2833_least_cycle_jacobi_selector
desc: "A least primitive changed-forcing cycle with every forcing Jacobi symbol equal to one can still have an empty ordinary half cell."
tags: []
sources: []
id: L2833
statement: |
  For every positive odd d, suppose a positive ordinary 3x+d cycle
  has globally least primitive period among nontrivial positive
  ordinary cycles of that map. Suppose its period is 2t, its total
  exponent is 2a, with t,a positive integers and 3^t<2^a<4^t,
  its coupled height sequence is
  nonconstant, all its values x_i exceed d, gcd(d,2^a-3^t)=1,
  and every Jacobi symbol (d/x_i) is +1. Then there is a positive
  word v of length t and total a with (2^a-3^t) dividing d*rho(v).
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T10:00:13Z
updated: 2026-10-27T10:21:25Z
---

# theory/g0_cycles/L2833_least_cycle_jacobi_selector

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2833_least_cycle_jacobi_selector/_refutation|_refutation]]: An explicit forcing-1753 cycle, complete least-period bounds and an empty 126-word half cell.

***

The word numerator is
$\rho(v)=\sum_j3^{|v|-1-j}2^{\sum_{i<j}v_i}$.
Nontrivial means primitive period greater than one. Height means
$H_i=|\sum_{j=0}^{t-1}w_{i+j}-a|$ for the cycle word $w$, with cyclic
indices. The conclusion is precisely ordinary integrality of a positive
half-word cycle at the same forcing.

The [refutation](_refutation.md) uses $d=1753$, $t=6$, $a=10$. Its
primitive twelve-cycle has no shorter nontrivial positive ordinary
cycle anywhere in that changed map, and all twelve forcing symbols are
one, but all 126 half words fail divisibility. Thus adding global
leastness does not repair this quadratic-character replacement for
literal forcing one.

**Standing.** Author-recorded exact computational refutation, tier 0.
The finite leastness reduction and its integer bound are proved in the
refutation; the complete bounded enumeration is rerunnable in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/evidence/_index|retained evidence]].
From the repository root, run

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/evidence/main.py
```

This refutes the displayed changed-forcing assertion. The witness is
outside the literal-unit source domain and does not refute the unit
reconstruction target or an unspecified stronger character invariant.

## Roadmap

The selector as stated is refuted. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/_index|unit residue-count route]]
uses an arithmetic condition that depends on the literal forcing,
rather than replacing it by these characters.
