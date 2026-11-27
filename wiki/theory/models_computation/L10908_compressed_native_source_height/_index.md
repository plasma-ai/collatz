---
name: theory/models_computation/L10908_compressed_native_source_height
title: "Uniform compressed native source height"
desc: "An effective absolute height estimate for logarithmically grouped native histories would give a common GE inverse-clock floor."
tags: []
sources: []
id: L10908
statement: |
  There is an effective absolute C>=1 such that every switched complete-root
  positive native history q t_(j+1)=p t_j-d_j, p=243,q=128,d_j in {8,9},
  with exactly the bins and full prices M,P,n,H of L10906 and L10907,
  satisfies M<=C 16^n H^2 P^(3/2). The constant is independent of the
  length, switch count, number of bins and original root.
status: open
depends_on: ["L10906", "L10907"]
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T07:29:02Z
---

# Uniform compressed native source height

[[theory/models_computation/_index|..]]

***

This is CSU-log. The definitions in
[[theory/models_computation/L10906_boundary_run_content/_index|L10906]] and
[[theory/models_computation/L10907_logarithmic_switch_compression/_index|L10907]]
retain the unchanged original, every endpoint and the full coefficient height.
No weighted grouped content is divided away.

[[theory/models_computation/L10916_sourcewise_compressed_native_height/_index|L10916]]
instead allows an arbitrary finite C_s uniform over the prefixes of each
unchanged s, with no prescribed dependence on s. It gives a per-root
floor; an absolute common floor over changing roots is not inferred.

## Roadmap

The exact failure point is a uniform native bound on
log2 M-(3/2)log2 P-2log2 H-4n. The compressed dimension satisfies the
usual necessary large-parameter cutoff at late completed prefixes of
a hypothetical fixed source, but a subspace count does not bound its
exceptional heights. The forms and weights change with the prefix.
The [[research/models_computation/source_sensitive_nonvanishing/height_compression|height analysis]]
records the conditional common clock floor, the generic ordinary-source
counterexample, and the full residual consumers. C=1 passes the retained
finite tests; no constant is proved.

## Verification

Open. The finite tests do not establish a uniform constant, and no verification tier is claimed. The [[research/models_computation/source_sensitive_nonvanishing/evidence/_index|shared evidence]] retains the finite inputs and checks. From the repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite sources at different lengths are not one infinite ordinary source.
