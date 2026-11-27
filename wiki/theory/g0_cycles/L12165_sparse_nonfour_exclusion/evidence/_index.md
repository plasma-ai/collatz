---
name: theory/g0_cycles/L12165_sparse_nonfour_exclusion/evidence
desc: "Exact signed-source compositions, whole-conductor cuts, logarithmic specialization constants and the dense macro repair."
tags: []
sources: []
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:12:34Z
---

# theory/g0_cycles/L12165_sparse_nonfour_exclusion/evidence

[[theory/g0_cycles/L12165_sparse_nonfour_exclusion/_index|..]]

[[theory/g0_cycles/L12165_sparse_nonfour_exclusion/evidence/main.py|main.py]]: ...

***

The entry point checks the algebra and constants used in L12165 and
L12166. Its signed examples include labels below four; it reconstructs
complete rational cycles, removes a maximal cyclic four-run, and compares
the exact numerator with the signed word-weighted majorant. It checks
the single-exception formula and an ordinary changed-forcing control.
The dense-macro checks recompute the affine coefficients, commutator,
first positive conductor and monotone-growth inequality.

From the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L12165_sparse_nonfour_exclusion/evidence/main.py

All arithmetic is in integers and exact fractions; there are no external
data inputs. Runtime is normally a few seconds, under 0.1 GiB. `--quick`
has the same scope. Generated reports go only to ignored `output/` or
`--outdir`. The unbounded reductions are proved in the mathematical pages.
Matveev's published additive corollary is an explicit premise of L12165,
not a theorem verified by this driver; L12166 does not use that premise.
