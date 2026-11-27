---
name: theory/g0_cycles/nonlinear_supported_generation/L9088_accepted_trade_conductor_failure/_proof
desc: "Proof and precise limitations of L9088."
tags: []
sources: []
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9088_accepted_trade_conductor_failure/_proof

***

The source states are $(17,25,37,55,41,61,91)$ with exponents
$(1,1,1,2,1,1,4)$. The exact product identity is

$$
\rho(164)\rho(272)=\rho(104)\rho(5576)=45045/44608.
$$

The two new rows are $3\cdot35-1=8\cdot13$ and
$3\cdot1859-1=8\cdot697$. They use only
$S=\{2,3,5,7,11,13,17,37,41,61\}$. Relative to the removed rows,
both the product of inputs and the product of outputs are multiplied by
13, so prime balance is unchanged. All multiplicities are nonnegative
integers. The parity character $v_5+v_{11}$ vanishes on all seven original
ratios and equals one on each new ratio. This explicitly proves both
quadratic classes lie outside the original span.

For a positive exponent word $w$ of length $k$ and sum $A$, write

$$
C(w)=\sum_{i=0}^{k-1}m^{k-1-i}2^{w_0+\cdots+w_{i-1}},\qquad
D(w)=2^A-m^k.
$$

Composition gives the unique rational cyclic start $cC(w)/D(w)$.
Here $c=-1,m=3$ and every order has $D=-139$. Its integral-base
charge at 17 is $K=-C(w)+139\cdot17$. The 21 orders are exactly the
choices of two distinct positions for the threes. Their residues modulo
139, in sorted order, are

$$
11,14,21,22,29,33,61,62,67,82,86,87,93,100,101,102,112,113,133,134,135.
$$

All are nonzero. This finite reduction is exhausted by the evidence using
the 21 position pairs. For example $(3,3,1,1,1,1,1)$ gives
$C=16177$, $K=-13814$, residue 86 and start $16177/139$.
All starts have denominator 139. Thus no order is ordinary, even before
asking whether it literally joins the supplied row endpoints.

The immediate successors of the new outputs 13 and 697 are 19 and
$1045=5\cdot11\cdot19$, so literal continuation also introduces an
unpaid prime. This is an exact native control against a sign-independent
implication. An additional theorem specific to positive unit-3 periodic
sources remains open.
