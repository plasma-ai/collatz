---
name: theory/models_computation/L5215_cyclic_block_moment
title: "L5215: cyclic block moments and exchange defects"
desc: "Equal-type block exchanges preserve a cyclic position moment through arbitrary layers and powers; unequal lengths have an explicit moment and numerator defect."
tags: []
sources: []
id: L5215
statement: "For a binary word w of length p>=1 with k ones put S(w)=sum_i i*w_i and g=gcd(p,k). Swapping disjoint equal-length equal-odd-count blocks preserves S, and cyclic rotation preserves S modulo g. Therefore arbitrary such swaps and cuts preserve S modulo g. A residue mismatch between two equal-type words persists after any positive common repetition. For a swap P U R V S to P V R U S, the position change is k_U(l_R+l_V)-k_V(l_U+l_R)+(l_V-l_U)k_R; for balanced U,V of lengths 2h_U,2h_V it equals (h_V-h_U)(2k_R-l_R). If (a_X,b_X,q_X) is unit affine data for each factor, its full numerator change is a_S q_P [b_V(a_U a_R-q_R q_U)-b_U(a_V a_R-q_R q_V)+b_R(a_U q_V-a_V q_U)]. Empty factors are allowed."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:30:00Z
updated: 2026-10-27T13:43:36Z
---

# L5215: cyclic block moments and exchange defects

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5215_cyclic_block_moment/_proof|_proof]]: Equal-type block exchanges preserve a cyclic position moment through arbitrary layers and powers; unequal lengths have an explicit moment and numerator defect.

***

**Standing.** Author-recorded tier 0. The [proof](_proof.md) is a
direct position count and exact affine composition, with no statistical
assumption on the residues.

[[research/models_computation/finite_binary_carry_surgery/source_block_relocations|The full-height finite tests]]
use the moment to exclude every equal-type swap descent from one integer
source, including arbitrary layers and repetitions. Unequal lengths and
simultaneous relocations escape that obstruction, with exact final integer
outputs at unchanged offsets.

## Verification

The identities have the written proof. Complete finite move classes and
the retained simultaneous certificates are checked by

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

## Roadmap

The invariance excludes only its specified class. Unequal balanced
lengths, empty partners, and changes of total type remain available;
none yet forces a unit integer output.
