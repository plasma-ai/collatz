---
name: theory/models_computation/tao_power_rate/L1163_column_cancellation_countermodel/_proof
title: Proof of the column-cancellation countermodel
desc: Two adjacent depths cancel at every height while their individual norms have stretched-exponential decay.
tags: []
sources: []
created: '2026-10-24T15:42:17Z'
updated: '2026-10-24T15:42:17Z'
---

# Proof of the column-cancellation countermodel

***

Set

    b_j=exp(-sqrt(j))/(8j^2),
    G_1(z)=-z/2+b_1z^2,
    G_j(z)=b_jz^(2j)-b_(j-1)z^(2j-2),       j>=2,
    F_j(z)=E_jG_j(z)=sum_A c_j(A)z^A.

Every nonzero coefficient has `A>=j`. The finite telescope is

    sum_(j=1)^N F_j(z)/E_j=-z/2+b_Nz^(2N).

It proves the exact column rule. Since `b_N` tends to zero, the infinite
identity also holds uniformly on the closed unit disk.

The rows sharing height `2j` have equal available geometric probability

    p_j=binom(2j-1,j-1)2^(-2j)
       =binom(2j-1,j)2^(-2j).

The central binomial coefficient is the largest of `2j+1` coefficients
whose sum is `4^j`, so `p_j>=1/(4j+2)>1/(8j^2)>=b_j`.
The remaining degree-one coefficient has magnitude exactly `1/2`.
This verifies the pointwise probability envelope.

For every `j>=2`,

    sum_A|c_j(A)|=b_j+b_(j-1)=|F_j(i)|.

This tends to zero faster than every inverse power of `j`, uniformly
bounding every size twist, but its logarithm divided by `j` tends to
zero. Thus it admits no bound `C exp(-c j)` with `c>0`.
The exact compatible phases of the Syracuse words were not imposed;
their quantitative use is precisely the input this model omits.
