---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/constant_image
title: "Saturation and the constant-image quotient"
desc: "Exact integral identities and the quantitative odd-class estimate they do not supply."
tags: []
sources: []
created: 2026-10-29T00:30:00Z
updated: 2026-10-29T00:30:00Z
---

# Saturation and the constant-image quotient

***

Let $N\in\mathbb Z^{d\times r}$ have full column rank and let $H$
be the $r$ nonzero rows of its row Hermite form. Then

$$
 Z=NH^{-1}
$$

is an integral basis of the saturation
$\operatorname{span}_{\mathbb Q}(N)\cap\mathbb Z^d$.
Indeed row-lattice equality gives $N=ZH$ with integral $Z$ and
$H=VN$ with integral $V$. If $x=Ny$ is integral, then
$Hy=Vx\in\mathbb Z^r$, so $x=Z(Hy)$. This proves equality with the
saturation, not only inclusion. It avoids factoring a common denominator.
It does not bound the height of $Z$.

For a polynomial coefficient system one can first eliminate only unit
coefficients, divide primitive row contents, and solve a selected full-rank
square block. Every omitted equation must then be checked. Restricting
parameters before the rational solve can make a small exact construction
feasible; it need not retain the desired odd class. Saturation is taken
inside that selected rational subspace, not asserted to span the entire
original kernel. Basis reduction in parameter coordinates must be followed
by the full integral reconstruction and the original height check.
The [[theory/models_computation/burst_compression/L4669_balanced_pair_paid_degree400/_index|two finite strict witnesses]] pass those final
checks; they prove no bound on this procedure as the order grows.

A generic lattice estimate cannot price the specified class. For odd
$D>0$, the lattice

$$
 \Lambda_D=\{y\in\mathbb Z^r:D\mid y_1\},\qquad
 \phi(y)=y_1\bmod2
$$

has $r-1$ unit directions but every $\phi$-odd vector has height at
least $D$. This is a limitation of rank-only or unrestricted short-vector
arguments, not a counterexample from an actual binary-word matrix.

## A degree filtration that preserves the constant class

Fix an actual terminal matrix, and write $K_L$ for its integral
polynomial kernel of degree at most $L$. Let $\pi(R)=f(0)$ be the
terminal free constant vector. There is an exact sequence

$$
 0\longrightarrow YK_{L-1}\longrightarrow K_L
   \mathop{\longrightarrow}^{\pi}\pi(K_L)\longrightarrow0.
 \tag{C}
$$

Only the kernel inclusion needs proof. If $f(0)=0$, write $f=Yg$.
The integral terminal graph gives $R_{\rm piv}=-Gf$, which is also
divisible by $Y$. Hence $R/Y$ is an integral polynomial relation of
degree at most $L-1$. Conversely every $Y$ multiple has zero constant
vector. The image is a free abelian group of rank at most the number of
terminal free coordinates.

Degree shifts of lower-degree relations therefore give corrections that
preserve the odd constant. The finite partial constant frames have five
independent directions in dimension eight for Thue--Morse and seven in
nine for period ten. They are a first test of (C) with the complete price.
The missing input is a uniform bound for the heights of odd lifts and of
the corrections needed as the degree grows. Neither (C), saturation nor
image rank gives that estimate. A useful next construction would keep a
short set of representatives for $\pi(K_L)$ and explicitly bound the
successive reductions by $YK_{L-1}$.

## Additional finite checks and their scope

The retained original relations also give the following complete prices.
A positive bit length records an exact integer height; the executable
checks compare the exact integers against $R_n$.

| word | $n$ | degree | free-height bits | graph-price bits | entire-specialization bits | meets both strict selector bounds |
|---|---:|---:|---:|---:|---:|---|
| Thue--Morse | 6 | 45 | 78 | 365 | 222 | yes |
| period ten | 6 | 43 | 81 | 355 | 217 | yes |
| Thue--Morse | 12 | 216 | 1257 | 2599 | 1935 | no |

The last vector still pays the full allowance, but its free height exceeds
the sufficient strict threshold $2^{504}$. The sufficient criterion and
the actual price are distinct. An expensive chosen vector or an expensive
basis conversion supplies no lower bound for the best odd input.
