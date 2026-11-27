---
name: theory/g1_tower/L3184_primitive_quotient_width/_proof
desc: Rational quotient minimization and dyadic evaluation slices prove the exact primitive-gain supremum.
tags: []
sources: []
created: 2026-10-26T15:02:16Z
updated: 2026-10-26T22:55:56Z
---

# theory/g1_tower/L3184_primitive_quotient_width/_proof

***

Use the specified rational structure $K=K_{\mathbb Q}\otimes_{\mathbb Q}
\mathbb R$ and the rational lattice
$K_{\mathbb Z}\otimes_{\mathbb Z}\mathbb Q=K_{\mathbb Q}$. Choosing a rational
basis turns the norm inequalities into finitely many rational linear
inequalities. The optimization

$$h(z)=\min_{\pi(p)=z}D(p)$$

has a minimizer: the norm is coercive on the finite-dimensional affine
fiber. For rational $z$, introduce a variable for its norm and use the
rational linear inequalities for the unit ball. A minimum face contains a
rational point (equivalently, solve the active rational linear equations
at a vertex after removing redundant free variables). Thus an optimal
$p$ can be taken in $K_{\mathbb Q}$. Its coordinates in a lattice basis
of $K_{\mathbb Z}$ are rational. Clearing their denominators gives a
positive integer $k$ with $P=kp\in K_{\mathbb Z}$.
Then $\pi(P)=kz$ and $D(P)/k=h(z)$. Conversely, every such lift has
$D(P)/k\ge h(z)$. For primitive integral $z$, the full image gcd is
exactly $k$. This proves the quotient assertion, including attainment
after clearing denominators. It does not assert a small lift in the
single integral coset $\pi(P)=z$.

Put $\ell(a,b)=Ya+b$. Surjectivity implies $b_Y>0$. For an integral
row with nonzero evaluation, write $\pi(P)=g z$ with $z$ primitive.
Here $\ell(z)$ is a **nonzero ordinary integer**, so

$$
\frac{2^{v_2(\ell(\pi(P)))}\operatorname{odd}(g)}{D(P)}
=\frac{2^{v_2(\ell(z))}}{D(P)/g}
\le\frac{|\ell(\pi(P))|}{D(P)}\le b_Y.
$$

This is the upper bound and the exact use of integrality. A two-adic
seed or an independently chosen real auxiliary value cannot replace $Y$.

Minimize $h$ on $\ell(z)=1$. Its minimum is $\eta=1/b_Y$, and the
rational optimization just proved supplies a rational optimizer
$z_*=(a_*,1-Ya_*)$. Let $h_0=h(1,-Y)$. For $j\ge0$, choose an integer
$a_j$ nearest $2^j a_*$ and put

$$z_j=(a_j,2^j-Ya_j).$$

Then $\ell(z_j)=2^j$ and $g_j=\gcd(z_j)$ divides $2^j$. The triangle
inequality and the width bound give

$$
2^j\eta\le h(z_j)\le2^j\eta+\tfrac12h_0.
$$

The primitive direction $z_j/g_j$ has nonzero evaluation
$2^{j-v_2(g_j)}$. Clear a rational optimal lift of this primitive
direction. Its normalized cost is $h(z_j)/g_j$, hence its gain is

$$
\frac{2^j}{h(z_j)}\ge
\frac{1}{\eta+2^{-j-1}h_0}\longrightarrow b_Y.
$$

The supremum is therefore $b_Y$. No assertion of attainment at one
integral row is needed. All full coefficient gcds, including odd content,
are included. If the image has rank one, the dyadic rounding in an
independent root direction is unavailable; the equality is not asserted.

For the carry kernel, take $K_{\mathbb Q}$ to be the kernel of its
integer coefficient matrix and
$K_{\mathbb Z}=K_{\mathbb Q}\cap\mathbb Z^{n+1}$. Clearing coordinates
of a rational basis proves
$K_{\mathbb Z}\otimes_{\mathbb Z}\mathbb Q=K_{\mathbb Q}$.
The norm $D(P)=\sum_i|p_i|2^i3^{n-i}$ is a rational
polyhedral norm and the evaluation map is integral. The theorem applies
whenever its image has rank two. It is valid equally for the algebraic
images of the control maps; the missing orbit-specific hypothesis is the
cofinal height supplier, not this optimization identity.
