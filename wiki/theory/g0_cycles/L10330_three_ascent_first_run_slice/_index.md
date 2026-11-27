---
name: theory/g0_cycles/L10330_three_ascent_first_run_slice
desc: "The three-ascent residue estimate holds for every first ascent length at most 32, with all later lengths and descent exponents unrestricted."
tags: []
sources: []
id: L10330
statement: |
  For every 1<=a<=32, all positive integers b,c and all integers e,f>=2
  with b+c>2a, the least positive residue v of
  -[3^(b+1)(2^(e-1)-1)+(2^(f-1)-1)2^(b+e)]/3^(a+b+2)
  modulo 2^(b+c+e+f) satisfies 3^(b+c-2a)<=2^(b+c-2a)*v^2.
status: proved
tier: 0
depends_on: [L10329]
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10330_three_ascent_first_run_slice

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10330_three_ascent_first_run_slice/_proof|_proof]]: The three-ascent residue estimate holds for every first ascent length at most 32, with all later lengths and descent exponents unrestricted.

***

**Standing.** Author-recorded proof, tier 0. No independent verification is claimed.

[[theory/g0_cycles/L10330_three_ascent_first_run_slice/_proof|The argument]] gives the full scope and proof.

This is an author-recorded computational proof of a complete
first-run slice, using [[theory/g0_cycles/L10329_three_ascent_counterexample_cone/_index|the proved counterexample cone]].
It leaves $a>32$ open.

## Roadmap

Use the [[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|tail-valuation reduction]] to address unbounded
$a$, rather than infer a universal result from this finite slice.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence/_index|shared exact evidence]] states the command, full finite domains and limitations. It recomputes the retained witnesses without reading cached results.
