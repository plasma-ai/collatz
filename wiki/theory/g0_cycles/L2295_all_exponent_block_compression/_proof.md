---
name: theory/g0_cycles/L2295_all_exponent_block_compression/_proof
desc: "Every constant-exponent block compresses to an adjacent pair; two consecutive exponent-one rows repair annular balance over Z[1/6]."
tags: []
sources: []
created: "2026-10-27T01:45:38Z"
updated: 2026-10-27T01:54:05Z
---

# theory/g0_cycles/L2295_all_exponent_block_compression/_proof

***

This proves [[theory/g0_cycles/L2295_all_exponent_block_compression/_index|the stated result]] at author scope.

## All exponents

For nonzero rational $z$, put $N(z)=|z||z|_2|z|_3$. Set
$\rho=q/2^a$ and $\Delta=x_1-x_0$. Subtracting adjacent literal rows gives

$$
x_j=x_0+B_j\Delta,\qquad
B_0=0,\quad B_j=1+\rho+\cdots+\rho^{j-1}\in\mathbb Z[1/2].
$$

If $\sum b_j=0$, then $\sum b_jx_j=\Delta\sum b_jB_j$.
Every nonzero element of $\mathbb Z[1/2]$ has norm at least one, and $N$
is multiplicative. This proves the lower bound. The adjacent difference
realizes equality. If $\Delta=0$, there are no nonzero zero-sum values in
the block; no norm is assigned to zero.

For a cyclic partition into maximal constant-row blocks, assign each state
to the block of its outgoing row. Replace $x_{i+j}$ by
$(1-B_j)x_i+B_jx_{i+1}$. The two coefficients sum to one. Thus coefficient
sum and value are preserved. Clearing a common power of two gives an
integer vector with the same norm. Each block retains at most its first
two states, even when the second state is a neighboring block's source.
The cyclic seam is included. There is no bound on the resulting coefficient
height. These identities also hold for the two comparison maps.

## The annular equation

Write $l_i=2^{H-\lfloor\log_2x_i\rfloor}$ and $u_i=l_ix_i$ with
$H=\max\lfloor\log_2x_i\rfloor$. An annular vector $c$ obeys
$\sum c_i=\sum l_ic_i=0$. In odd coordinates $b_i=l_ic_i$ these become
$\sum b_i=0$ and $\mu(b)=\sum b_i/l_i=0$.

Block compression need not preserve $\mu$. For the held four-point
certificates on W1 and W2, the exact compressed defects are $-3$ and
$-185/32$, respectively. This is a failure of the second equation,
not of value preservation.

If $a_i=a_{i+1}=1$, the odd-coordinate vector
$Z=3e_i-5e_{i+1}+2e_{i+2}$ has coefficient sum and value zero identically
before imposing closure. Let $d_i,d_{i+1}\in\{1,2\}$ be the literal
binade normalization exponents. For $x_i>1$ the two-step ratio
$(9x_i+5)/(4x_i)$ is strictly between two and four. Consequently
$(d_i,d_{i+1})$ is one of $(1,2),(2,1),(2,2)$; $(1,1)$ is impossible.
Since $l_{i+1}=2^{1-d_i}l_i$, direct substitution gives

$$
\mu(Z)=2/l_i,\quad -3/l_i,\quad 1/l_i,
$$

respectively. These are units of $R=\mathbb Z[1/6]$. For any zero-sum
vector $b$ over $R$, put
$b'=b-\mu(b)Z/\mu(Z)$. Then $b'$ has the same value, zero sum and zero
$\mu$. Dividing its coordinates by $l_i$ gives an annular vector over
$R$. Clearing unit denominators preserves norm. Dividing the actual
integer coefficients by their gcd decreases norm by the two-prime-free
part of that gcd and cannot make a nonzero value zero.

Every annular value is already an ordinary zero-sum value, so this
construction proves equality of the two localized ideals under the stated
hypothesis. It uses neither $d>1$ nor the assumption that a strict value
exists. The literal rows and heights are retained throughout.

## Evidence and controls

The replay checks all 83 and 87 maximal blocks of W1 and W2, the displayed
defects and corrections, and repeated blocks with exponents 3, 4, 5 and 7.
It reconstructs the 3x-1 cycles through 5 and 17 and 5x+1 cycles through
13 and 17. Their nonzero integer values remain noncertifying. Therefore
the compression identity itself is not a sign-specific cycle exclusion.
