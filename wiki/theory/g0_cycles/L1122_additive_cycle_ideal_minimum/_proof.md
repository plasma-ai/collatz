---
name: theory/g0_cycles/L1122_additive_cycle_ideal_minimum/_proof
desc: "Evaluation and determinant-index proof of the additive ideal minimum, with the sufficient divisor construction and product-order scope."
tags: []
sources: []
created: 2026-10-25T00:42:30Z
updated: 2026-10-25T00:42:30Z
---

# theory/g0_cycles/L1122_additive_cycle_ideal_minimum/_proof

***

Use the notation of the claim. For a nonzero dyadic rational, its absolute
odd part is the unique positive odd integer obtained by removing its power
of two. All indices below are cardinalities of finite quotient modules.

## Full conductor and ideal

Evaluation at $z=3$ gives

$$
B/\beta B=R/(3^K-2^A)R=\mathbb Z/\Delta\mathbb Z.
$$

It sends $P$ to $\rho$. Thus $P\in\beta B$ is exactly the full
closure condition $\Delta\mid\rho$. Also

$$
P-\rho\in\beta B,\qquad
\Delta=\beta\sum_{j=0}^{K-1}3^jz^{K-1-j}\quad\hbox{in }B.
$$

Integer Bezout coefficients for $G=\gcd(\Delta,\rho)$ now give

$$
I=(\beta,P)=(\beta,\rho)=(\beta,G),\qquad
B/I=\mathbb Z/G\mathbb Z.
$$

No prime factor of the conductor has been cancelled.

## Determinant and minimum

Multiplication by a regular $y$ is an injective endomorphism of the free
$R$-module $B$ of rank $K$. Smith reduction over $R=\mathbb Z[1/2]$
gives

$$
[B:yB]=\operatorname{odd}(N(y)).
$$

One may equivalently clear powers of two in its matrix, perform integer
Smith reduction, and remove powers of two from the diagonal indices.
For $y\in I$, the chain $yB\subset I\subset B$ therefore gives

$$
\operatorname{odd}(N(y))=[B:I][I:yB]=G[I:yB].
$$

The admissible norms are positive integers, and the set is nonempty:
$\beta\in I$ has $|N(\beta)|=\Delta$. Hence its minimum satisfies
$G\le\mu_B\le\Delta$. Equality with $G$ holds precisely when
$[I:yB]=1$ for some regular $y$, which is precisely principality of $I$.
If $I$ is principal, its generator is regular because $I$ contains the
regular element $\beta$. A scalar $G$ has norm $G^K$, not $G$.

If closure holds, $G=\Delta$ and $I=\beta B$, so the minimum is
exactly $\Delta$. Directly, $y=\beta u$ gives
$N(y)=N(\beta)N(u)$, and the second factor is dyadic. This also proves
the same obstruction whenever $P\in\beta C$ in a finite dyadic
overorder $C$ inside the same rational algebra: compute the determinant
of $u$ on the free module $C$. Its rational determinant is the same norm.

## A sufficient construction, not an equivalence

If $P=\pi y$ with $y\in B$ and $u\pi+v\beta=1$ in $B$, then

$$
y=uP+\beta(vy).
$$

For regular $\pi$ the determinant norms divide multiplicatively. This
supplies additive representatives, but it does not characterize them.
In the reducible $(K,A)=(6,10)$
[[research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/_index|fixture]],
$N(P)=0$ and a regular small additive representative exists. Division by
any regular factor leaves norm zero. Necessity of such a construction
in the field case is not proved here.

## Product orders and the lifting obligation

Suppose $z^K-2^A$ is a product of monic factors in $R[z]$ that are
pairwise coprime over $\mathbb Q$, each defining a dyadic order $B_i$, and put
$O=\prod_iB_i$. The natural inclusion $B\subset O$ has finite index.
Set $\Delta_i=|N_i(\beta_i)|$, so
$\prod_i\Delta_i=\Delta$. The ideal $IO$ is the product of its
component ideals, and its regular norm minimum is the product of their
minima. Every component minimum is at most $\Delta_i$, since
$\beta_i$ is available. Thus a strict certificate in $O$ exists iff
one component has a strict certificate: use $\beta_i$ on the others.

A certificate in $B$ remains one in $O$. The reverse direction needs
a lift with its norm intact. Factors comaximal over $R$ give $B=O$;
clearing an odd index in general can destroy strict smallness.

For a repeated word $w=v^m$ with base totals $(k,a)$,

$$
P_w=P_v\Psi,\qquad
\Psi=\sum_{i=0}^{m-1}2^{ia}z^{(m-1-i)k},\qquad
z^{mk}-2^{ma}=(z^k-2^a)\Psi.
$$

In the two-factor product order, $\Psi=m2^{(m-1)a}$ on the base
factor and $P_w=0$ on the other factor. The base ideal is therefore
$(\beta,mP_v)$, with gcd $\gcd(\Delta_v,m\rho_v)$; the other
ideal is $(\beta)$. This is a product-order statement. The factors
are comaximal over $R$ when $m$ is a power of two. No unrestricted
original-order converse is used.
