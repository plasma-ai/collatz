---
name: theory/models_computation/L10916_sourcewise_compressed_native_height
title: "Sourcewise compressed native height"
desc: "A finite constant for each unchanged native root would exclude GE survivors; no absolute dependence on the root is required."
tags: []
sources: []
id: L10916
statement: |
  For every positive complete native inverse root s of the partial map
  128t_next=243t-d, d in {8,9}, there is a finite C_s>=1 such that every
  switched valid prefix from this same root, with the exact primitive
  endpoints and logarithmic bins M,P,n,H of L10906 and L10907, satisfies
  M<=C_s 16^n H^2 P^(3/2). No prescribed dependence of C_s on s is required.
status: open
depends_on: ["L10906", "L10907"]
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:23:06Z
---

# Sourcewise compressed native height

[[theory/models_computation/_index|..]]

***

This is CSU-root. The full endpoints, coefficient heights and all original
coordinate costs are retained. Different roots at different prefix lengths
do not satisfy its source condition.

## Roadmap

The [[research/models_computation/source_sensitive_nonvanishing/sourcewise_height|sourcewise argument]] proves the logical
implications C=>CSU-root and CSU-root<=>RC, where RC is native GE exclusion.
It uses the pointwise conditional clock consumer and L9907's edge drop;
the converse is a finite maximum after termination. These implications
do not prove this open statement. The stronger absolute L10908 remains
separate; no C-implication for its absolute rate is asserted.
The missing link is height control across the changing systems of one root.
All L527, C, other-block and population suppliers remain open as recorded
in the linked research.

## Verification

Open; no tier is claimed. The finite calibration retains all 277 prefixes
of three unchanged ordinary roots, with 270 switched systems. Run from
the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py --part sourcewise_height
```

These checks establish no infinite-source bound.
