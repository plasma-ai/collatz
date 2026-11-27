---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/state_height
title: "State pairing, normal chains and cofactor height"
desc: "Exact state and determinant identities distinguish nonzero supply from the unresolved weighted coefficient estimate."
tags: []
sources: []
created: 2026-10-28T20:30:00Z
updated: 2026-10-28T20:30:00Z
---

# State pairing, normal chains and cofactor height

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/_index|..]]

***

Use the [original coordinates](degree_filtration.md). Put
$\xi=y_0+(M/a)F_0(x)>0$ and take $B=\sum_{i=0}^d\beta_iX^i$,
$A=(BF_0)_{\le d}$. The exact construction is

$$
E_n=\sum_i\beta_i e_{n-i},\quad S_n=\sum_i\beta_i y_{n-i},\quad
J=a^d(MA(x)+ay_0B(x))=b^{d+1}S_{d+1}.
$$

For the lattice $\Gamma_{m,d}$ defined by $E_n=0$ for $d<n<m$,
[[theory/g2_divergence/L4796_original_state_pairing/_index|L4796]] proves
$b^{m-d-1}\mid S_{d+1}$ and the sufficient prices

$$
\begin{aligned}
\operatorname{CA}(B)&=\xi r^{d+1}|B(x)|+c\|B\|_1,\\
\operatorname{CA}_c(B)&=|\xi r^{d+1}B(x)-(c/2)B(1)|+(c/2)\|B\|_1,\\
|S_{d+1}|&\le\operatorname{CA}_c(B)\le\operatorname{CA}(B).
\end{aligned}
$$

A below-modulus price implies membership in the source-zero lattice
$R_{m,d}=\ker(S_{d+1}|_{\Gamma_{m,d}})$, not equality of the paid set with
that lattice. On T1 at $y_0=1,d=4,m=9$, the pair

$$
B=-1+X+X^2-X^3+X^4,\qquad A=-1+X-X^3+3X^4
$$

has $J=0$. Its multiple $4B$ remains in $R$ but has norm 20, greater than
$2^{m-d-1}=16$, so is unpaid. The exact $S$-slab inside $\Gamma$ equals $R$;
the CA body is only a sufficient smaller region.

The evidence uses certified real-center intervals, including $cx^L$ for the
omitted tail. On T1 at $(m,d)=(64,38),(96,57),(128,76)$ the returned paid
rows number 13,19,25, and their spans equal $R$ by exact HNF. At $y_0=81$
rows of $R$ remain unpaid. These finite basis observations give no universal
successive-minimum estimate. At $(24,12)$ one CA-paid row improves on the
old absolute norm price without escaping $R$.

## Correlation and guards

Keeping a common future $Z=F_L(x)$ does not create a free cancellation bound.
Writing $F_k(x)=F_{[k,L)}(x)+x^{L-k}Z$ makes both appearances of $Z$ in

$$
\xi r^{d+1}B(x)-(M/a)\sum_i\beta_iF_{d+1-i}(x)
$$

cancel exactly. The remainder is precisely the original integer pairing.
At higher $Y$-degree the identity $F_0(x)-a\xi/M=-ay_0/M$ has the same
consequence. Choosing the real center and future tails independently is invalid.
This calculation leaves open bounds using additional digit structure.

The multi-step defect in L4796 gives a complete, possibly long nonzero
certificate along an actual integral extension. The next guard is essential:
T1 starting at 2 has states $2,3,5$ and digits 0,1. At $d=1,m=2$,
$B=3-5X$ gives $S_2=0$. Appending a fictitious zero digit would give odd
$E_2=-5$ but the next state $15/2$, violating the certificate's premise.

If $0<\|B\|_1<b$, a zero pairing on an infinite positive ordinary path
would propagate forever: integrality gives $b\mid E_n$ while $|E_n|<b$.
Then the binary sequence satisfies a fixed recurrence and is eventually
periodic, contradicting the two-adic/real sign argument. Thus this small-norm
regime already certifies nonzero values. It does not construct such norms.

## An unbounded rational normal chain

For any nonrational formal power series $F$ over $\mathbb Q$, there are primitive integer pairs
$V_j=(A_j,B_j)$ with maximum degree $h_j$, polynomial gcd one, and

$$
\ell_j=\operatorname{ord}_X(B_jF-A_j)\ge2h_j+1,\qquad
h_{j+1}=\ell_j-h_j>h_j.
$$

Here is a complete author proof. Start with $h_0=0$ and
$(A_0,B_0)=(F(0),1)$, clearing its scalar denominator. Given a coprime pair
$V=(A,B)$ of degree $h$ and finite error $\ell$, put $k=\ell-h$.
A nonzero pair $W=(C,D)$ of degree less than $k$ and error at least $2k$
would have $AD-CB$ of order at least $\ell$ and degree below $\ell$, hence
zero. Coprimality forces $W=QV$; the order requires
$\operatorname{ord}Q\ge k-h$, contradicting $\deg W<k$.

The degree-$k$, order-$2k$ space has dimension two: it has $2k+2$
coefficients and $2k$ equations, while its two leading coefficients determine
the row injectively by the preceding exclusion. Imposing one more order
leaves at least one dimension and cannot leave two. Otherwise two such rows
would have zero determinant (order $2k+1$ exceeds degree $2k$); cancellation
of their proportional leading coefficient pairs would give a forbidden
lower-degree row. Take the primitive integer generator. It has degree $k$
and is coprime: dividing a common factor with nonzero constant preserves
order; dividing by $X$ loses at most one order. Either gives a forbidden
lower-degree order-$2k$ row. Nonrationality makes its error finite and
completes the induction.

The adjacent determinant is exactly

$$
A_jB_{j+1}-A_{j+1}B_j=c_jX^{h_j+h_{j+1}},\qquad c_j\in\mathbb Z\setminus\{0\}.
$$

Its order and maximum degree coincide. It cannot vanish identically: a
multiple of the old pair of the available degree cannot achieve the new
order. Hence, at $x=b/a$, with $p_j=a^{h_j}A_j(x)$ and
$q_j=a^{h_j}B_j(x)$,

$$
p_jq_{j+1}-p_{j+1}q_j=c_jb^{h_j+h_{j+1}}\ne0.
$$

The original values $I_j=Mp_j+ay_0q_j$ cannot both vanish at adjacent
indices. They are nonzero at unbounded degrees, but this gives no smallness.
The actual precision is $\ell_j$, so the relevant normalized price is

$$
T_j=\frac{\operatorname{CA}(B_j)}{b^{\ell_j-h_j-1}}
=\frac{\operatorname{CA}(B_j)}{b^{h_{j+1}-1}}.
$$

A sufficient supplier would make two adjacent prices strictly below one,
or one such price at a separately certified nonzero index. No such estimate
is supplied. One certified row and two independent rows are different
construction requirements, even when each can yield a contradiction.

## Cofactor transfer and its exact cost

For a rank-one degree-$h$ row of order $\ell\ge2h+1$, set
$H_{r,i}=e_{h+1+r-i}$ for $0\le r<h,0\le i\le h$, and let its signed
cofactors be $g\beta_i$, where $\beta$ is primitive. With
$V_{r,i}=y_{h+1+r-i}$ for $0\le r,i\le h$ and $\Delta=\det V$,

$$
b^{2h+1}\Delta=gM^hJ,\qquad
\frac{\Delta}{gM^hb^{\ell-2h-1}}=\frac{J}{b^\ell}\in\mathbb Z.
$$

To prove the first identity, replace rows bottom upward by
$bR_r-aR_{r-1}$. This multiplies the determinant by $b^h$ and makes the
lower rows $M$ times the digit rows. Expanding the remaining first row
gives $gM^hS_{h+1}$; use $b^{h+1}S_{h+1}=J$. The second identity follows
from the ordinary-source modulus. No extra divisibility can be spent twice.

The zero-one determinant bound gives

$$
\|B\|_1\le\frac{(h+1)^{(h+3)/2}}{2^h|g|}.
$$

Indeed each of the $h+1$ cofactors is a zero-one $h$-square determinant,
whose bordered sign-matrix Hadamard bound is
$(h+1)^{(h+1)/2}/2^h$; divide by the exact content $|g|$.
Using only $|g|\ge1$ and $\ell=2h+1$ repeats the finite insufficient
[generic height window](binary_price.md), below 5000 source bits at 243/128.
It is a limitation of that upper estimate, not an optimal-row lower bound.
A useful repair must exploit actual content, weighted evaluation or extra order.

The replay checks 12 actual state determinants and six symbolic original-source
affine identities. The symbolic $y_0$ contribution has rank one, so evaluations
at formal 0 and 1 identify its constant and linear coefficients; the actual
$N$ and formula are then kept. These formal evaluations never replace the
original in a height comparison. [Prime-certified rows](prime_rows.md) give a
stronger qualitative nonzero certificate while leaving this quantitative gap.
