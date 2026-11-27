---
name: theory/g1_tower/L3666_proportional_gap_newton_products/_proof
desc: Complete primitive Newton products have a negative cubic value-height margin at multipliers
  three and five. Proof and scope.
tags: []
sources: []
created: 2026-10-27T12:29:05Z
updated: 2026-10-27T12:29:05Z
---

# theory/g1_tower/L3666_proportional_gap_newton_products/_proof

***

Let $\sigma_t=-B_t/A_t$, with $S_t=t(t+19)/2$, $R_t=S_t+G_t$ as in
L3650. From the original reset recurrence,

$$\sigma_{t+1}-\sigma_t
=-\eta\,(2^{g_t}-1)2^{R_t+t}/a^{S_{t+1}}.$$

The first omitted increment has uniquely least dyadic order, so

$$v_2(\rho-\sigma_t)=R_t+t,\qquad
v_2(\rho-\sigma_{10j})=65j^2+141j. \tag{1}$$

In particular $\sigma_0=0$ and $v_2(\rho)=0$. All nonzero nodes are
of one ordinary sign, since every increment has sign $-\eta$.
They are bounded in the ordinary absolute value: the ratio of consecutive
increment magnitudes tends to zero because $a^{10}>2^{13}$.

For $t=10j>0$, the reduced denominator $D_t$ of $\sigma_t$ is a power
of $a$. In the numerator after multiplication by $a^{S_t}$, the last
carry has order $v_a(2^{g_{t-1}}-1)$, while every previous carry has at
least the additional exponent $d_{t-1}=t+9$.
Here $g_{t-1}=3(j+1)$; elementary lifting of powers gives the exact loss

$$
\begin{array}{ll}
a=3:&0\ (j\text{ even}),\quad 2+v_3((j+1)/2)\ (j\text{ odd}),\\
a=5:&0\ (4\nmid3(j+1)),\quad 1+v_5(3(j+1)/4)\ (4\mid3(j+1)).
\end{array}
$$

These losses are strictly below $t+9$, so the last carry is uniquely
least and no additional cancellation is possible. Consequently

$$\log_2D_{10j}=\log_2(a)(50j^2+95j)+O_a(j). \tag{2}$$

The primitive factor is $D_t(x-\sigma_t)$ up to sign. Its leading
coefficient is odd, so its dyadic value is still (1), and its norm is
$D_t(1+|\sigma_t|)$. Gauss's lemma makes the product of these
primitive linear factors primitive. Because all roots have one sign,
its coefficient norm is exactly the product of the factor norms:
there is no coefficient cancellation, including when signs alternate.
Summing (1) and (2), with the bounded nodes contributing $O(n)$, gives

$$
v_2(F_n(\rho))=\frac{65}{3}n^3+O(n^2),\qquad
\log_2\|F_n\|_1=\frac{50}{3}\log_2(a)n^3+O_a(n^2).
$$

The difference has coefficient $(65-50\log_2a)/3<0$, since
$3^{10}>2^{13}$. Repeating zero and deleting the final factor changes
both sums only by $O(n^2)$. No conclusion about other combinations
follows from this product computation.

On the actual constant-depth cycles, the nodes instead obey
$\sigma_t=1-h^{-t}$, $h=a^d/2^{d+g}$; they are distinct, not all equal
to the bank $1$. Their primitive products have value
$2^{(d+g)n(n-1)/2}$ at $1$, and norm at least that value. The growing-tape
bounded-root estimate is not used for these cycles. In particular the
multiplier-five cyclic nodes are unbounded in the ordinary absolute value.
