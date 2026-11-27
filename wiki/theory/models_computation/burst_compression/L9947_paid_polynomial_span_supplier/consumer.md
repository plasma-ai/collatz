---
name: theory/models_computation/burst_compression/L9947_paid_polynomial_span_supplier/consumer
title: "A paid full span excludes one fixed rational source"
desc: "Rank-two evaluation and full original-prefix prices consume a rationally independent integral family; a basis of the complete integer lattice is unnecessary."
tags: []
sources: []
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T17:29:40Z
---

# A paid full span excludes one fixed rational source

***

Fix one infinite binary word, and use

$$
q=8/9,\quad z=128/243,\quad
F(X)=\sum_{j\ge0}q^{j(j-1)/2+C_j}X^j,\quad M=8n.
$$

For an integral vector $r$ in the original coefficient kernel put

$$
Q(X)=\sum_{k=0}^{2n}r_kq^{kM}X^k,\qquad
P=[QF]_{\le M}.
$$

[[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 supplies the original integral evaluations and precision]]

$$
A=3^EP(z),\quad B=3^EQ(z),\quad
E=68n^2+46n,\quad V=120n^2+75n+7,
$$

$$
\max(|A|,|B|)\le5\|r\|_\infty3^E,\qquad
v_2(BF_2(z)-A)\ge V. \tag{1}
$$

[[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_index|L4471 proves that the pair-evaluation map has rational rank two for $n\ge2$]].
Therefore any $n+1$ rationally independent vectors of this kernel contain
two whose pairs are independent.

Suppose such a full family has norms at most $2^{c_n-\omega_n}$, where
$c_n=V-E\log_2 3-\log_2 5$, along unbounded orders with $\omega_n\to\infty$.
If $F_2(z)=u/v$, choose integers $u,v$ with odd $v>0$; the odd denominator
is possible because this value lies in $\mathbb Z_2$. At sufficiently large
selected orders, $|u|+|v|<2^{\omega_n}$. Equation (1) then makes every
integer $vA-uB$ both divisible by $2^V$ and of absolute value less than
$2^V$. All vanish, contradicting two independent pairs. This excludes
every fixed rational value.

## Paying the open polynomial supplier

Assume [L9947](_index.md). For a selected polynomial row of degree $d_i$
and height at most $2^{h_n}$, use the complete homogenization

$$
r_i=9^{d_i}R_i(8/9)\in\mathbb Z^{2n+1},\qquad
\|r_i\|_\infty\le 2^{h_n}\sum_{j=0}^{d_i}8^j9^{d_i-j}
<2^{h_n}9^{d_i+1}.
$$

The normalized equations are the original equations up to nonzero row
scalars, so each $r_i$ is in the original integral kernel. They remain
rationally independent. No evaluated coordinate gcd is removed.
As $d_i\le2n^2$, the available margin is bounded below by

$$
(120-72\log_2 3)n^2+(75-46\log_2 3)n
+7-\log_2 45-h_n.
$$

Its leading coefficient exceeds $5.88$, while $h_n=o(n^2)$. It tends to
infinity, proving the conditional exclusion above. More generally the
cutoff $D=\theta n^2+O(n)$ works with subquadratic height whenever

$$\theta<\frac{120-68\log_2 3}{\log_2 9}=3.855\ldots.$$

For an actual binary-ramp source, L4467's identity $F_2(z)=1+b_0$,
or its reflected version $1-b_0$, supplies the one fixed ordinary integer.
The argument never substitutes another start or identifies a real infinite
sum with its two-adic value. It proves no bridge from arbitrary no33 or
actual H2 schedules to this family.

## Why an image index is not silently discarded

Let $M_D$ be the full integer coefficient kernel at cutoff $D$ and
$S_D=\{9^DR(q):R\in M_D\}$. An integer-scaled reduced polynomial basis
$N_i$ of degrees $d_i\le D$ has independent values at $q$, since the
polynomial kernel is a direct summand. Its individually homogenized rows
actually belong to $S_D$:

$$
9^D(1-q)^{D-d_i}N_i(q)=9^{d_i}N_i(q).
$$

Thus $S_D$ has full rank and is contained in the full original lattice.
Its index may be nonunit. Neither this inclusion nor even equality with
the full lattice supplies a small representative; the
[[theory/models_computation/burst_compression/L9946_degree_cutoff_integral_specialization/_index|exact degree-cutoff counterexamples distinguish these costs]].

The sign and multiplier controls retain this distinction. The quinary
specialization denominator is $25^D$; its complete original factor
$5^E$ already exceeds $2^V$ for $n\ge1$. Hence the same algebra does not
give a quinary exclusion. Native signed cycles have bounded run patterns,
outside the increasing binary-ramp family. All these statements are
author-recorded conditional arguments, not a proof of L9947 or L528.
