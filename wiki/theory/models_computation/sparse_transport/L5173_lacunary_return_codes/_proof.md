---
name: theory/models_computation/sparse_transport/L5173_lacunary_return_codes/_proof
title: "A necessary cluster bound for rational return seeds"
desc: "The literal run positions transfer the fixed-cluster theorem to closed return codes; subexponential growth alone is not its converse."
tags: []
sources: []
created: 2026-10-27T00:29:33Z
updated: 2026-10-27T00:29:33Z
---

# A necessary cluster bound for rational return seeds

This is the author proof of [[theory/models_computation/sparse_transport/L5173_lacunary_return_codes/_index|L5173]]. [[theory/models_computation/sparse_transport/L5169_closed_pair_return/_index|L5169 supplies the literal macro word]], [[theory/models_computation/sparse_transport/L5172_return_code_seed/_index|L5172 identifies its unique seed]], and [[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823 supplies the fixed-cluster necessary condition for rational literal seeds]].

The actual Y-side word is

    WY(k)=EEE O^(k-3) E O EE O EEE O EE.

It has k odd letters and eleven even letters. After deleting the first EEE,
its one-runs have lengths `(k-3,1,1,1)` and successive zero-gaps are
`(1,2,3,5)`, including the next macro's EEE. All are positive for k>=7.
The four run starts in macro n are

    M_(n-1)+{3,k_n+1,k_n+4,k_n+8}.

L823's literal seed formula applies. Removing a finite prefix is an invertible
rational affine transformation of the seed and preserves degree. A rational
macro seed therefore has, for each fixed m>=1,

    limsup_n M_(n+m)/M_n <= log2(3).                         (L)

Use the subsequence of first run starts and J=4m. The additive constants
vanish in the ratio. This excludes the stated geometrically growing centers
and every schedule with `k_(n+1)>=epsilon M_n` eventually.

The published arithmetic input enters through the retained tier-1 L823.
This application does not re-prove its external theorem or acquire its tier.

The complement cannot be described as exactly subexponential growth. (L) implies subexponential cumulative growth, by fixing a long m
before bounding growth along each residue class. The converse is false:
take k_n=19 except at n=2^j, j>=1, where k_n=M_(n-1). Then
`M_n=O(n log n)` but `M_(2^j)/M_(2^j-1)->2`. The exact surviving condition
is (L), not a general assertion about polynomial comparability.
