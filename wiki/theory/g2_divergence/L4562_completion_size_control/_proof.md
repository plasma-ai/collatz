---
name: theory/g2_divergence/L4562_completion_size_control/_proof
title: "An all-stage size-admissible formal control"
desc: "Finite completion and strict source ratio coexist with opposite formal horns."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# An all-stage size-admissible formal control

***

Use L4551's paired stage words in the statement. Their finite-horizon
count discrepancy is zero or minus one, and L4551 proves that the
input is H2 whereas the output is H1. L4559 proves

$$
\sum_{t\ge0}\frac1{P_Y(t)}<10,\qquad
\sum_{t\ge0}\frac1{P_X(t)}<30
$$

for these stages starting at $u=68$.
Prescribe the affine branches on positive real values, using shifted
starts $4M,M$, with $M=2^{4304}$. The even-branch increment of
the completion coordinate is $1/P_t$, and the odd increment is
zero. Thus both completions are finite and

$$
\frac{K_Y(t)}{K_X(t)}
<\frac{M+10}{4M}<\frac9{10}
\tag{1}
$$

at every time.

The exact inequality $3^{112}>2^{177}$ gives
$3^{56}/2^{88}>\sqrt2$. At the start of stage $u$ put

$$
S_u=\sum_{v=68}^{u-1}v=\frac{(u-68)(u+67)}2.
$$

Within that output stage, its multiplier is never below its starting
value, since all the ones precede the zeros and the total multiplier
exceeds one. Hence $P_Y\ge2^{S_u/2}$ throughout, and count
discrepancy gives $P_X\ge P_Y/3$. Both real histories tend to
infinity.

Every formal depth in stage $u$ is at most $56u$. This includes
the input run crossing into stage $u+1$, whose length is
$21(u+1)+1\le56u$ for $u\ge68$. The exact identity

$$
56u-\frac{S_u}{2}
=4303-\frac{(u-112)(u-113)}4\le4303
\tag{2}
$$

holds for every integer $u$. Therefore
$\log_2(Y_t+1)\ge4304+S_u/2\ge56u+1$.
For the input there is the additional factor $4/3$, so the same
margin holds. This proves the all-stage depth-versus-size claim;
it is not extrapolated from a finite sample.

Whole-history literal parity is missing. The starting unshifted
values $4M-1$ and $M-1$ are positive integers, but their initial
ordinary odd runs last respectively $4306$ and $4304$ steps.
The formal input first requests zero at $21\cdot68=1428$,
and the formal output at $56\cdot68=3808$. Both are still odd
under ordinary iteration then, giving the asserted first failures.

The obstruction is to a relaxed implication from (1), finite completion
and the size inequalities. It neither constructs a divergent integer
orbit nor excludes a source-selected theorem using literal admissibility.
It strengthens the formal controls of L4551/L4559; it is not an additional
premise about actual H2 histories.
