---
name: research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence
desc: "Exact literal identities, minimum comparisons, complete fixed-anchor searches and repeated-block divisors."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:36:50Z
---

# research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence

[[research/g0_cycles/recursive_denominator_targets/cyclic_anchors/_index|..]]

[[research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence/main.py
```

The arithmetic uses Python integers and exact fractions, with the repository's
Checker. Failure remains nonzero under optimization. The required inputs are
the literal sources, targets and anchors in assets/contractions.json and the
fixed defects and exact arithmetic in assets/compression.json. The former
contains four minimum-cut tests at anchor -5 and three sources at each of
nineteen stated anchors. Counts are recomputed, not accepted as cached success.
No disposable output is written.

The additional input assets/variable_defect.json specifies U=B2 A^3,V=B.
It recomputes the first positive repeat count31, the full divisor and
R=4215145908456, proving exclusion for that fixed family. It is not
a uniform test over variable r.

The check replays the 61 identities for j=2,...,30 and their common coefficients;
all 87 positive token lists of length at most eight for the 73 map; five larger
mixed and clustered sources with double and triple presentations; full gcds,
all rotations and primitive ranks; the complete three-type finite enumeration;
the 1275 initial states of each of four specified normalized intermediate-anchor tests;
all 61 fixed-anchor tests; all 141 original-turn transported anchors of the
clustered source; the four fixed-defect family reductions and their exact
counterexample; and ten native control cycles. It uses no numerical tolerance.

The source-suffix family is h=T_U(-5), where U ranges over every nonempty
suffix of the 141-letter source rotated to its minimum. Some anchors are
positive; the condition is h below that source minimum. All 6794 admissible
candidates are exhausted with the original K,A, giving no target. This is a
scoped rational representation failure. The separate determinant proof
excludes the clustered source's whole fixed-defect family from ordinarity.

The proofs, not the finite sample ranges, give the unbounded substitutions
and repeat-count exclusions. No check claims the arbitrary ordinary supplier.
Allow several minutes and less than one GiB. The implementation's candidate
guard raises an error rather than reporting an incomplete search as complete.
