---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/evidence
desc: Exact integer generators, retained literal witnesses and complete finite source comparisons for the proper-height and bank arguments.
tags: []
sources: []
created: 2026-10-27T10:35:00Z
updated: 2026-10-27T10:37:35Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/evidence

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/evidence/main.py|main.py]]: ...

***

From the repository root run:
```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/evidence/main.py
```

The default run is complete. It uses exact integers and fractions and
the shared checking harness; it takes seconds to minutes and less
than 2 GiB. It runs all six generators in order, regenerating every
intermediate input before consumption. All disposable products go
under ignored `output/`; cached success is never an input.
A failed guard, incomplete positive trace or mismatched finite domain
returns a nonzero exit, including under optimized Python.

The assets contain mathematical literal-word witnesses and finite
table inputs: the length-56 source-31 word, the source-32767/donor-127
pair, the length-9117 source-\(2^{997}-1\) word, the complete anchor
class table, and the stem-minimum witnesses. They are validated against
fresh generation and literal replay.

The coverage is:

- The finite signed-bank code and full ordinary CRT joins, including
  \(j=4096\); its exploratory signed-path cutoff is not a completeness
  assertion about all banks.
- All possible improving unit sources for 1000 original sources
  \(n\leq12000\) beginning with \(110\), and the separate analytically
  bounded all-odd-stem enumeration.
- Every source in the stated proper-height sublevels; complete endpoint
  clock comparisons at 67, 435, 1083, 1731 and 2379; the complete
  minus-map control and a 2000-step five-map control.
- Every formal word of length at most 16 for the numerator-minus-one
  suffix classification, and complete original-height source pools
  at Mersenne exponents 3, 7, 15, 31 and 63.
- The exact first-reset same-centre decoder for \(2\leq k\leq256\),
  every Mersenne trace \(1\leq D\leq1024\), the seven finite anchor
  domains, the stated mixed cylinders and ordinary cofactor lifts.

The written proofs of
[[theory/spine_potential/L1556_proper_height_join_consumer/_index|L1556]],
[[theory/spine_potential/L1557_finite_postburst_template_obstruction/_index|L1557]],
[[theory/spine_potential/L1558_homogeneous_mersenne_classes/_index|L1558]],
[[theory/spine_potential/L1559_guarded_proper_height_cylinders/_index|L1559]]
and [[theory/spine_potential/L1560_excess_conductor_bank_census/_index|L1560]]
state the reductions from these finite checks. L1558's exclusion
beyond the finite anchor cutoffs consumes L6000 at its retained
author standing; this driver does not reprove L6000. No evidence
here proves universal source coverage or promotes a tier.
