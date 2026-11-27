---
name: theory/g1_tower/L3188_primitive_gain_rationality/_proof
desc: Dyadic collisions prove the irrational case and integral slices recover the rational evaluation width.
tags: []
sources: []
created: 2026-10-26T18:10:00Z
updated: 2026-10-26T18:10:00Z
---

# theory/g1_tower/L3188_primitive_gain_rationality/_proof

***

For $k\ge3$ put $H=2^{\lceil k/2\rceil}$. The $(H+1)^2$ pairs
$(a,b)$ in $\{0,\ldots,H\}^2$ have only $2^k$ residues $a\rho+b$.
A collision gives a nonzero difference $z=(u,v)$ with coordinates of
absolute value at most $H$ and $v_2(u\rho+v)\ge k$. Irrationality makes
this evaluation nonzero. If $g=\gcd(u,v)>0$, division to $z'=z/g$ gives

$$
\frac{2^{v_2(u'\rho+v')}}{h(z')}
\ge\frac{2^k\operatorname{odd}(g)}{h(z)}
\ge\frac{2^{\lfloor k/2\rfloor}}{h(1,0)+h(0,1)}.
$$

The last expression tends to infinity, proving the irrational case.

For $\rho=p/q$ in lowest terms with $q>0$ odd, set
$\ell(u,v)=pu+qv$ and $b=\max_{h(z)\le1}|\ell(z)|>0$.
The valuation of $u\rho+v$ is that of the nonzero ordinary integer
$\ell(z)$, so every admissible gain is at most $b$.

Let $z_*$ minimize $h$ on $\ell=1$; compactness gives a minimum
$\eta=1/b$. Since $p,q$ are coprime, the integral solutions of
$\ell(z)=2^j$ are a translate of $\mathbb Z(q,-p)$. Choose a solution
$z_j$ within half a step of $2^jz_*$. Then

$$2^j\eta\le h(z_j)\le2^j\eta+\tfrac12h(q,-p).$$

Every common coordinate divisor of $z_j$ divides $2^j$. Division to a
primitive pair therefore preserves the ratio $2^j/h(z_j)$, which tends
to $b$. This gives the opposite bound and proves the equality.

For nonattainment take $h(u,v)=|u|+|v|$ and $\rho=3$. The width is
three. Equality in $|3u+v|\le3(|u|+|v|)$ requires $v=0$; its only
primitive pairs are $(\pm1,0)$, whose gain is one. Every other pair has
gain strictly below three, although the preceding slices approach three.

The proof uses no H1 property. In particular nonrationality of a formal
series does not suffice: $(3q-2)\sum_{j\ge0}q^{2^j}$ is nonrational
and converges two-adically to zero at $q=2/3$. It is not a positive carry
series; it only separates the formal-series and value assertions.
