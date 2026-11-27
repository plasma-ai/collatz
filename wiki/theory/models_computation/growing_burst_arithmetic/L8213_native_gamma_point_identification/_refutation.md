---
name: theory/models_computation/growing_burst_arithmetic/L8213_native_gamma_point_identification/_refutation
title: "Identifying the native Gamma kernel with a polynomial root"
desc: "The refutation at the stated finite or conditional scope."
tags: []
sources: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# Identifying the native Gamma kernel with a polynomial root

***

At original27,N=24,L=18, the exact integer row

    (0,0,-2,4,-2,1,0,9,9,-27,-6,27,-27,-27,54,-216,
     243,324,-243,-891,-486,1701,-2187,0,3402)

annihilates every required d value and has Gamma=0, but

    A(1/3)=-105241558/1162261467,
    A(2/3)=-1645240/1162261467.

Its source evaluation is also zero. This already refutes the equivalence and the alternate attempt with point2/3. A second retained row at the same original and scale has A(1/3)=0 but Gamma=162; its source evaluation is -2144600064. Both rows are primitive integers, and all exact coordinates are retained in `native_rows.json` in the linked evidence.

At original837799,N=80,L=60 the replay gives the same failures in both directions. The first point value is -17058154288277967537418492182458/4710128697246244834921603689 with Gamma=0; the second has point value zero and Gamma=86093442.

The actual 3x-1 cycles from5 and17 and 5x+1 cycles from1 and13 are also replayed using g_next=a g-(a-1)d and 2Y_next=aY+c d. Each supplies a Gamma-zero row with nonzero evaluation at1/a. These controls do not establish a quinary divergent path.

The functional sum a_i g_(b-i) depends on the actual parity prefix, not only on a polynomial point. The refutation does not rule out a useful native direction obtained by joint saturation; it prevents substituting the binary root-removal result for that construction.
