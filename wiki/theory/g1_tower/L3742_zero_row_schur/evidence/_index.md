---
name: theory/g1_tower/L3742_zero_row_schur/evidence
desc: Fixed rational full-support and zero-row certificates checked by complete integer convolution and an exact residual enclosure.
tags: []
sources: []
created: 2026-10-28T08:09:37Z
updated: 2026-10-28T08:09:37Z
---

# theory/g1_tower/L3742_zero_row_schur/evidence

[[theory/g1_tower/L3742_zero_row_schur/_index|..]]

[[theory/g1_tower/L3742_zero_row_schur/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3742_zero_row_schur/evidence/main.py`.
Default and `--quick` perform the same checks. The installed `numpy`,
`scipy` and shared `tools` packages are required. Use single-threaded
BLAS and allow a 4 GiB memory ceiling. The checker writes nothing and
does not run a numerical optimizer or sample a Haar integral.

`assets/return_trials.json` retains the old rational polynomials and
the fixed coefficient vectors for three same-source cut comparisons.
The support of each large trial is rebuilt from the entire new-metric
gradient and old support. Sparse integer convolution retains every
product location, checks overflow bounds before arithmetic, and sums
squares using unbounded integers. The residual identity for `I+B*B`
encloses each finite-space minimum. The entire forced positive spatial
zero row is also eliminated and its gradient checked to vanish exactly.
Small rational joint Grams and full-gradient line searches are recomputed.

`assets/spatial_trials.json` retains input polynomials and exact expected
values for multiplicative spatial updates. All multiplier and product
rows enter the spatial profile. The small source-3 Schur polynomial,
the spatial-Laurent scope witness at source 4, and the signed and quinary
periodic controls are checked directly. The source-3 cut five ends at
the last even state 2; the source-65535 cut 26 and source-27 cut four
also include the following odd state.

These are finite certificates with explicit declared spaces, not a
cofinal mass estimate. The infinite-dimensional identities are proved
in [[theory/g1_tower/L3742_zero_row_schur/_proof|the proof]].
