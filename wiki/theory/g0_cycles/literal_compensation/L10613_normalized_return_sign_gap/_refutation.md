---
name: theory/g0_cycles/literal_compensation/L10613_normalized_return_sign_gap/_refutation
desc: "Normalized integer traces with unit forcing can cross the return discrepancy zero without any integer closed return."
tags: []
sources: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10613_normalized_return_sign_gap/_refutation

***

Take e=(1,1,1,2,3), H=3 and the positive odd-rational unit source

    x=(227,347,527,797,601)/13.

Every literal source row, including the seam, holds. The complete
integer traces at seeds 37 and 39 are

    37 -> 56 -> 88 -> 136 -> 104 -> 40,
    39 -> 59 -> 89 -> 134 -> 101 -> 38.

Their initial five heights are(0,3,3,3,3) and(0,0,0,1,0), respectively.
Both are normalized, have cap 3 and satisfy x_i<=r_i<=8x_i at every
initial phase. Thus F(37)-37=3 and F(39)-39=-1.

The only intervening integer 38 gives

    38 -> 58 -> 88 -> 136 -> 104 -> 40,

with initial heights(1,1,3,3,3). It is not normalized and is not fixed
even if normalization is dropped. Neither endpoint is fixed. No
integer in[37,39] is a closed return, refuting the statement.

The source is rational, not ordinary. This counterexample says exactly
that unit forcing, integer intermediate states, height normalization,
the source bounds and a sign change do not by themselves force the
seam. It does not refute a theorem that additionally uses an ordinary
source or a further rank restriction. The exact inputs and scalar
trace replay are retained with the evidence.
