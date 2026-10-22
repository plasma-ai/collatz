---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/evidence
desc: |
  Exact deterministic checks of 300 positive-conductor parses, two parse
  bases at four named cells, the area-6 witness, the function-field domain
  comparison, a bounded-height block schedule, and the K=2 gcd formulas.
tags: []
sources: []
created: 2026-10-20T01:20:58Z
updated: 2026-10-20T01:20:58Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/evidence/main.py
```

[main.py](main.py) uses Python integers, exact rational numbers and polynomial
coefficient bitmasks over \(\mathbb F_2\). Its only repository dependency
is the shared `Checker` and argument parser. The default is the complete
check, expected to take a few seconds; there is no reduced mode. It writes
no output files. Every failed obligation exits nonzero under ordinary or
optimized Python.

The exact input words, continued-fraction digits and four cell definitions
are constants in the script. The 300-case population is defined by its
deterministic enumeration rule, not by a saved success report. The driver
checks direct letter sums against independently assembled block sums,
conductor telescoping, the Wronskian and every applicable exclusion. Wrong
Wronskian sign and a shifted block sum are rejected by explicit controls.

The four-cell table counts all linear block permutations at depths 4 and 5.
The area-6 witness uses every relative rotation and every common cut, with
the median reduction first checked against the definition at length 5.
The two function-field witnesses have their gcd degrees recomputed, while
the all-2 controls expose the failed degree corridor. The \(K=2\) grid
contains all 32640 pairs \(2\le A\le256\), \(1\le b<A\), including
128 diagonal cases. The finite positive-cycle remainder
\(4\le A\le17\) is included in that full grid.

These computations check the named finite statements and witnesses. The
unbounded-factor and omitted-family conclusions, the polynomial identity,
and the effective \(K=2\) tail have written proofs on the owning pages.
No sampling result supplies their universal quantifiers or an independent
verification tier. The unnamed historical 119/119 population remains
unidentified and is not claimed as reproduced.
