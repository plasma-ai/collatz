---
name: theory/models_computation/L11200_finite_paired_correction_images
title: "Useful finite images of the complete paired correction"
desc: "Integral combinations of exact rational corrections recover two guarded primitive source pairs in eight retained shapes, with positive-integer controls."
tags: []
sources: []
id: L11200
statement: |
  Use the actual paired source of L11198. Let n be 2,4,6 or 8,
  d=ceil(5n/3), J=floor(12n/5), A_(tj)=Q^(tj)g_(J+t+j), and
  E_(tj)=Q^(tj)(g-b)_(J+t+j). For I the leftmost or rightmost n
  columns, define Pi_I(v)=v+delta for v in ker_Z(E), where delta
  is supported on I and delta_I=-A_I^(-1)(A-E)v. Clear and divide
  the entire coordinate-vector content before forming each complete
  original primitive pair (a,b). The rational corrected image has
  two independent directions with primitive valuation-minus-height
  margins (356,354),(1275,1273),(2496,2496),(4434,4432) for the
  left block at increasing n, and (324,327),(1217,1211),
  (2410,2409),(4369,4372) for the right block. Each has either ab>0
  or v3(a)>v3(b)=0. Here height is bit_length(max(|a|,|b|)) and
  valuation is v2(a*xi+b) at the same infinite complete source.
  At n=8 for the left block the valuation/height pairs are
  (32489,28055),(32487,28055). On the fixed-1895 profile control
  of L11184 in each of the same eight shapes, the retained image
  basis instead gives one zero pair proportional to (1,-1895)
  and one nonzero primitive pair with margin at most 10.
status: proved
tier: 0
depends_on: [L11198, L11184]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:23:08Z
---

# Useful finite images of the complete paired correction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11200_finite_paired_correction_images/_proof|_proof]]: An entire rational kernel correction is normalized globally, then each independent image direction is lifted and priced individually.

***

**Standing.** Author-recorded exact finite computation, tier 0.
[[theory/models_computation/L11198_paired_quadratic_conductor/_index|The paired source and its conductor]]
supply the complete heads and the lower valuation bound.
[[theory/models_computation/L11184_positive_integer_profile_control/_index|The fixed positive original control]]
supplies the comparison source at the same original at every horizon.

The [[theory/models_computation/L11200_finite_paired_correction_images/_proof|construction and replay argument]]
defines the full corrected image and reconstructs each output preimage.
Its large denominators are paid, and no equality with the entire integral
full-kernel image is assumed. The retained directions are not certified
height optimizers, nor do eight shapes imply a uniform estimate.

**Integrality and controls.** For any one positive integer M, either
guard makes aM+b nonzero. Under xi=M, the finite left n=8 pair with
margin 4432 excludes M+1<=2^4432 after paying M+1. This is a finite
calibration of the construction, not an acquisition of a native family.
The positive control's zero form has no margin; its other form satisfies
|1895a+b|>=2^v2(1895a+b). The periodic signed and quinary native cycles
do not satisfy any proved representation by this paired source.

**How to verify.** Run

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part paired_images
```

The [[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|shared evidence inputs]]
retain sixteen complete even-kernel bases, both original image coordinates,
normalized image bases and all 32 primitive output pairs. Exact HNF
transformations reconstruct the full preimages without lattice reduction.

## Roadmap

The retained finite pairs and their prices are proved computationally.
The [[research/models_computation/source_arithmetic_tools/mahler/paired_corrections|uniform quotient-image problem]]
remains open, including useful direction, anisotropy and individual content.
