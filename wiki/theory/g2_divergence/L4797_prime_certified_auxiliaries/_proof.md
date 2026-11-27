---
name: theory/g2_divergence/L4797_prime_certified_auxiliaries/_proof
desc: "Complete author proof of L4797, with its exact scope and integrality requirements."
tags: []
sources: []
created: 2026-10-28T20:30:00Z
updated: 2026-10-28T20:37:26Z
---

# theory/g2_divergence/L4797_prime_certified_auxiliaries/_proof

[[theory/g2_divergence/L4797_prime_certified_auxiliaries/_index|L4797]]

***

Work first over $\mathbb F_p$. Define a linear functional $\mathcal L$ by
$\mathcal L(T^k)=e_k$ and principal Hankel determinants

$$
D_n=\det(e_{i+j})_{0\le i,j<n},\qquad D_0=1.
$$

Whenever $D_n\ne0$, a unique monic polynomial $\pi_n$ of degree $n$
satisfies $\mathcal L(\pi_nT^i)=0$ for $0\le i<n$. If these pairings
vanish for every $i\ge0$, the monic relation gives a finite linear
recurrence for the coefficient sequence. Its finite state set makes it
eventually periodic over $\mathbb F_p$, hence literally eventually
periodic because the binary alphabet embeds injectively. This contradicts
the hypothesis. Thus there is a first nonzero pairing at an index $\nu\ge n$.

Consider the monic basis

$$
1,T,\ldots,T^{n-1},\pi_n,T\pi_n,\ldots,T^{\nu-n}\pi_n
$$

of polynomials of degree at most $\nu$. In the Gram matrix for
$(f,g)\mapsto\mathcal L(fg)$ the two blocks are orthogonal: every cross
pairing has index at most $\nu-1$. In the new block,
$\mathcal L(\pi_n^2T^{i+j})$ vanishes when $i+j<\nu-n$, and equals
$\lambda=\mathcal L(\pi_nT^\nu)\ne0$ on its opposite diagonal.
The monic basis change has determinant one, so

$$
D_{\nu+1}=D_n(-1)^{(\nu-n)(\nu-n+1)/2}\lambda^{\nu-n+1}\ne0.
$$

Starting with $D_0$, this constructs unbounded nonsingular orders.

For one such $n>0$, let $h=n-1$. Reverse the columns of the Hankel matrix
to get $(e_{h+r-i})_{0\le r,i\le h}$, and remove its first row. The
remaining integer matrix $H$ has rank $h$ modulo $p$ and over $\mathbb Q$.
Let its signed cofactor vector be $g\beta$, where $\beta\in\mathbb Z^{h+1}$
is primitive. It generates the entire integer kernel. Put

$$
B(X)=\sum_{i=0}^h\beta_iX^i,\qquad A=(BF)_{\le h}.
$$

The kernel equations give the required contact order. Expansion along
the removed row gives $D_n=\pm gA_h$. Since $D_n$ is a unit modulo $p$,
$A_h$ is a unit as well. This also proves that the integer pair is
primitive; its denominator coefficients already have gcd one.

Every evaluated coefficient is an integer. Reducing the full original
value modulo $p$ gives

$$
J\equiv M b^h A_h\not\equiv0\pmod p.
$$

This uses $y\in\mathbb Z$. An arbitrary 2-adic state cannot be reduced
modulo the odd prime in this way. No source height or source residue is
optimized. The pair need not be coprime over $\mathbb Q[X]$; any shift
factor remains with its evaluated $b$-power and degree.

For a hypothetical positive ordinary path $by_{n+1}=ay_n+Me_n$ with
$a>b=2^t$ and $a,M$ odd, eventual periodicity is impossible. The two-adic
recurrence gives $y_n=-(M/a)F_n(b/a)$. An eventually periodic tail makes
the right side rational and nonpositive in the real embedding, contrary
to $y_n>0$. Thus the premise holds for such a path. It also holds for
the complete-digit control with $(a,b,M)=(3,2,1)$; the theorem supplies
nonzero values there without making their prices small.
