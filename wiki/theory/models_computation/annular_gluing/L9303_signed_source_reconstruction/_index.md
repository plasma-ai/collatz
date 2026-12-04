---
name: theory/models_computation/annular_gluing/L9303_signed_source_reconstruction
title: "Signed reconstruction and the nonzero source dividend"
desc: "Integer separation yields a source lower bound; the proposed short-vector condition is equivalent to the mixed clock."
tags: []
sources: []
id: L9303
statement: "Let M be a positive even integer, Y>5 an even integer, and a,d integers with d>0, |a|<M and dY-a in MZ. If a/d is not an even integer greater than 5 congruent to Y modulo M, then dY-a>=M and Y>=(M+a)/d. Further, for h>=1, k=2^h, M=2k^3, H=2k^2 and Y the least member greater than 5 of any even residue class modulo M, Y>=k is equivalent to existence of integers a,d with 1<=d<=H, |a|<=H, a congruent to dY modulo M and the same excluded-source condition."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T12:12:59Z
---

# Signed reconstruction and the nonzero source dividend

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9303_signed_source_reconstruction/_proof|_proof]]: A coefficient-cleared dividend, even-integer rounding, and the exact converse identify the remaining source exclusion.

[[theory/models_computation/annular_gluing/L9303_signed_source_reconstruction/evidence/_index|evidence/]]: Exact retained checks with the finite domain and conditional scope stated on the owning claim.

***

The [proof](_proof.md) keeps both the numerator bound and the nonvanishing
condition. A small lattice vector may lie on the actual integer source
direction and supply no positive dividend. Even d is allowed in the
coefficient argument; it is not necessarily a native rational comparison
center. No chosen vector replaces the actual positive integer source.

The equivalence applies to arbitrary even residue classes. For mixed-word
classes it reformulates, but does not prove,
[[theory/models_computation/annular_gluing/L9302_mixed_motif_clock/_index|the open MC2 bound]].
The [[research/models_computation/annular_gluing/coupled_payment/mixed_motifs|construction and its failed predecessors]]
show why the zero direction is the remaining input.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant.
From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9303_signed_source_reconstruction/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]]
separates finite checks from the elementary argument.

## Roadmap

The stated reconstruction theorem and equivalence are complete. Producing
the excluded-source vector for every sparse mixed-word lattice remains open;
a generic short-vector existence theorem does not exclude that direction.
