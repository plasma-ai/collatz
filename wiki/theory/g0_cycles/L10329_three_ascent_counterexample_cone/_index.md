---
name: theory/g0_cycles/L10329_three_ascent_counterexample_cone
desc: "Any counterexample to the three-ascent residue estimate lies in an explicit finite cone over its first ascent length."
tags: []
sources: []
id: L10329
statement: |
  Let a,b,c>=1, e,f>=2 and v be the least source residue of L10318.
  If d=b+c-2a>0 and R=(3/2)^d/v^2>1, then
  7b-3c<10a, 7c-9b<10a,
  10e<10a-7b+3c+20, 10(e+f)<10a+9b-7c+40.
  In particular b<50a/11, c<80a/11, e+f<16a/7+4 and v<2^(3a).
  If h=v_3(v), the tuple (a+h,b,c,e,f,v/3^h) is also a counterexample,
  has the same first summit and a smaller ordinary source when h>0.
status: proved
tier: 0
depends_on: [L10328]
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10329_three_ascent_counterexample_cone

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10329_three_ascent_counterexample_cone/_proof|_proof]]: Any counterexample to the three-ascent residue estimate lies in an explicit finite cone over its first ascent length.

***

**Standing.** Author-recorded proof, tier 0. No independent verification is claimed.

[[theory/g0_cycles/L10329_three_ascent_counterexample_cone/_proof|The argument]] gives the full scope and proof.

The cone is a necessary condition for a failure, not a range
in which failure is asserted. [[theory/g0_cycles/L10330_three_ascent_first_run_slice/_index|The complete first-run slice]]
uses it to check all parameters with $a\le32$.

## Roadmap

The first-run parameter remains unbounded. The [[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|canonical tail valuation]]
is the remaining arithmetic input; enlarging a finite cutoff does not
prove its uniform bound.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence/_index|shared exact evidence]] states the command, full finite domains and limitations. It recomputes the retained witnesses without reading cached results.
