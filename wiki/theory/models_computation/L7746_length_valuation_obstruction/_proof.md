---
name: theory/models_computation/L7746_length_valuation_obstruction/_proof
title: "No fixed length-plus-valuation weight pays every edge: proof"
desc: "An explicit expanding edge and all-parameter halving ancestors refute every real fixed weight."
tags: []
sources: []
created: "2026-10-28T09:30:00Z"
updated: "2026-10-28T09:30:00Z"
---

# No fixed length-plus-valuation weight pays every edge: proof

***

Write v(A)=v2(17A+65). For w<=0, use the enabled edge 15->g20.
Here v(15)=6, v(20)=0, while both bit length and log2 increase.
Thus the potential increases, rather than strictly decreases.

For w>0, choose k>=1 with 6kw>=1 and let A_k be the positive residue
solving 17A_k+65=0 modulo 2^(6k). This residue exists because 17 is odd
and is odd itself. Hence v(2A_k)=v2(34A_k+65)=0, while v(A_k)>=6k.
Both specified length functions drop exactly one on 2A_k->h A_k, so
the potential change is at least -1+6kw>=0. This defeats strict descent.

Every witness is an ordinary positive integer and the relevant guard is
literal. The obstruction does not concern arbitrary source-dependent,
nonlinear or paired readouts. It is not a proof about all finite comparisons.
The rational and bit-length diagnostics retain examples at k=1,2,4,8,16.
