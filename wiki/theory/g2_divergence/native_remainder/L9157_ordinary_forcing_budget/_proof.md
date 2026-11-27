---
name: theory/g2_divergence/native_remainder/L9157_ordinary_forcing_budget/_proof
title: Proof of L9157
desc: Nonrepetition bounds normalized positive forcing by the square root of the zero count and pays one initial count-cone side, without a uniform renewal budget.
tags: []
sources: []
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T20:43:00Z
---

# Proof of L9157

Each odd step contributes the multiplicative correction $1+1/Y(j)$.
Consequently
$$
G(t)=R P(t),\qquad
P(t)=\prod_{\substack{j<t\\Y(j)\ {\rm odd}}}\left(1+\frac1{Y(j)}\right).
$$
Nonrepetition makes the $q=q(t)$ odd factors distinct odd integers at
least three. In increasing order they are at least $3,5,\ldots,2q+1$.
For each $v\ge3$,
$$
\left(\frac{v+1}{v}\right)^2\le\frac{v+1}{v-1}.
$$
Replacing the ordered factors by these smallest eligible integers and
telescoping gives
$$
1\le P(t)^2\le\prod_{j=1}^q\frac{2j+2}{2j}=q+1.
$$
The normalized affine recurrence telescopes to
$G(t)-R=\sum_{j<t}e_j/M(j+1)$, proving the forcing claim.
This is the ordinary-spacing mechanism also used for record heights in
[[theory/g2_divergence/native_remainder/L9133_ordinary_record_product/_index|L9133]];
the proof here is complete and uses the number of distinct odd states.

At $t=7k$, the assumed floor gives
$$
M(7k)\ge \frac{L}{R\sqrt{7k+1}}.
$$
If $o(7k)<11k/3-c$, then
$$
M(7k)<3^{-c}\left(\frac{3^{11/3}}{128}\right)^k
<3^{-c}2^{-k}\quad(k\ge1).
$$
The two inequalities would imply
$3^c L/R<\sqrt{7k+1}/2^k\le\sqrt2$, contradicting the chosen $c$.
For $k=0$ the conclusion is immediate. The last elementary bound holds
at $k=1$ with equality and decreases thereafter; also $3^{11}<2^{18}$.

At a genuine future minimum $R$, every forcing factor is at most
$1+1/R$, so $M(7k)\ge(R/(R+1))^{7k}$. Hence
$$
3^{o(7k)}\ge\left(\frac{2R}{R+1}\right)^{7k}.
$$
For $R\ge9$,
$(2R/(R+1))^{21}\ge(9/5)^{21}\ge3^{11}$, proving the stated
$c=0$ case without a distinct-state estimate.

## Scope and sharp controls

For the initial outputs $47120$, $58100$, and
$4333054444307495012356700$, the floor $L=2$ gives $c=10,10,52$.
These allowances do not replace the independently fixed parameters
$10,10,43$ in the retained return graphs.

The budget grows with $q(t)$. After a restart, the same proof uses the new
initial value divided by its future floor; it does not give a common
original-dependent allowance. Nonrepetition also cannot be presumed for
a smaller output merely because the source is a least-H2 original.

The finite checks on $14,224,47120,58100$ and the large remainder first
violate the forcing bound after repetition at times $9,52,65,97,467$.
For the rational output $14/5$, the first four distinct states already
give $P=8/3$ and $q=3$, so $P^2>q+1$. This is why ordinary integer
spacing is essential. A corresponding spacing inequality can hold for
a plus-five map; it supplies no plus-five future-depth payment.
