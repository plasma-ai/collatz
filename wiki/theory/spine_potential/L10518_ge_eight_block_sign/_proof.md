---
name: theory/spine_potential/L10518_ge_eight_block_sign/_proof
title: "A dominant sign form from eight dependent blocks"
desc: "A dominant sign form from eight dependent blocks."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A dominant sign form from eight dependent blocks

Select $k\le7$ independent rows and $k$ pivot columns, and use one
additional column. The cofactor construction in
[[theory/spine_potential/L10513_ge_span_excess_exclusion/_index|L10513 supplies the binary-minor bound]]
and an integer kernel vector $c$ with height at most
$(k+1)^{(k+1)/2}/2^k\le32$. For rank zero take a coordinate vector.
The selected rows span all rows, so the relation holds on $D$.

Orient the last nonzero coefficient $c_m$ positively. Positive plus
growth gives $y_{ir}\le\rho^{-(m-i)r}y_{mr}$ for $i<m$. Since
$\rho^r\ge\rho^6>33$,

$$Y\ge y_{mr}\left(1-\frac{32}{\rho^r-1}\right)>0.$$

The polynomial $P(X)=\sum_i c_iX^{ir}$ fits $r$ residuals, so recurrence
subtraction and coprimality give $q^r\mid Y$. Also
$Y\le32(y_0+1)\sum_{i=0}^7\rho^{ir}$. This proves the finite bound.
The source lower bound grows without bound because $p^7<q^8$; its binary
exponential rate is $\log_2(q^8/p^7)=0.526312\ldots$ per $r$.

The form has precision $r$ and degree at most $7r$, with its entire
source price. Eight distinct binary blocks can have rank seven: rows
satisfying $v_0+v_1+v_2+v_3=v_4+v_5+v_6+v_7$ give an explicit example.
The retained words at $r=16,31,64$ have eight distinct columns and
primitive relation $(-1,-1,-1,-1,1,1,1,1)$. Their full finite lifts
give positive divisible values but unpaid prices.

For $3/2$ and $3125/128$, $p^7<q^8$ fails. Under sign reversal the
positive-growth inequality used for domination fails; the constant-one
source $y=1$ gives zero for every fitted block relation. The plus
controls $y=0,-1$ also give zero and are outside the positive hypothesis.
Full block rank is compatible with the target's hypothetical survivor;
this theorem supplies no contradiction without an additional input.

**Verification.** Author-recorded argument; finite checks do not constitute independent verification.
