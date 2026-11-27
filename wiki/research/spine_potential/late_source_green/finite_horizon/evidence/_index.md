---
name: research/spine_potential/late_source_green/finite_horizon/evidence
desc: "Exact first-exit and flat-fraction witnesses, finite-boundary and carry checks, and explicitly bounded native diagnostics."
tags: []
sources: []
created: 2026-10-29T01:24:48Z
updated: 2026-10-29T01:33:51Z
---

# research/spine_potential/late_source_green/finite_horizon/evidence

[[research/spine_potential/late_source_green/finite_horizon/_index|..]]

[[research/spine_potential/late_source_green/finite_horizon/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/finite_horizon/evidence/main.py
```

The entry point uses Python's standard library and the shared Checker.
It normally takes a few seconds, single threaded and well below 1 GiB.
The default and --quick run the same small domain. Every failure exits
nonzero, including under python -O. All products go to ignored output/;
there are no private inputs or cached-success premises.

The exact leg reconstructs 81809->8191->1062881 with both window clocks
and odd counts. It enumerates all 4096 originals in B_12, requires their
complete heads to terminate before age 200, and encloses the full shifted
flat fraction using rational eightieth-root intervals of width 2^-64.
Both power inequalities are checked for each root interval. Flat-set
membership is an integer power comparison. The interval endpoints prove
the stated counterexample without relying on floating sums.

The finite-boundary check compares coefficients for N=0,...,79, including
the two outgoing terms. Exact endpoint-floor and reciprocal-carry checks
replay the fixed controls 13,20,27,31,703,8191,81809,63728127 and the moving
all-odd sources at H=4,8,12,20,40,80,160. Rational inequalities certify the
horizon and first-two-window exponent margins. These checks support the
written infinite derivations; they are not an independent proof review.

Floating diagnostics use the complete plus-map bands B_4 and B_8,...,B_12;
all their heads exit before the guards. Native minus B_8 is complete.
Native five B_8 is truncated at eight sampled ages, with 132 unresolved
heads and only six fully observed two-age defects. Its value at N_H=32
is explicitly unknown, not filled with zero. The cycle controls at 10
and 208 also retain their finite observation caps. No finite growth or
passing diagnostic is claimed to prove a uniform bound or divergence.
