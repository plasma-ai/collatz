---
name: theory/g1_tower/L3190_prefix_capped_primitive_selection/_proof
desc: Parity cosets, polygon line sections and a complete transverse bound give exact finite-prefix selection.
tags: []
sources: []
created: 2026-10-26T18:10:00Z
updated: 2026-10-26T18:10:00Z
---

# theory/g1_tower/L3190_prefix_capped_primitive_selection/_proof

***

For $V\ge1$, a primitive pair with exact valuation $V$ has odd first
coordinate: an even first coordinate would force both coordinates even.
Writing $r=\rho\bmod2^{V+1}$, all such pairs are precisely the primitive
members of

$$
(1,2^V-r)+\mathbb Z(2,-2r)+\mathbb Z(0,2^{V+1}).
$$

For $V=0$ use $(0,1)+\mathbb Z(1,-r)+\mathbb Z(0,2)$.
Every common coordinate divisor of a vector in these cosets is odd.
Dividing by it preserves the same congruence and, for $V\ge1$, the odd
first coordinate. It strictly lowers the norm unless the divisor is one.
Consequently a shortest vector in the full coset is automatically primitive.
Norm coercivity and discreteness give a minimum; all cosets are nonempty.

Here is a finite exact calculation of that minimum for any basis $b_1,b_2$
of the coset lattice and offset $v$. Define

$$W_1=\max_{x\in C}|\det(x,b_1)|>0.$$

On the line $v+k_2b_2+\mathbb Rb_1$ the minimum real norm is

$$\frac{|\det(v+k_2b_2,b_1)|}{W_1}.$$

Indeed the determinant functional maps $C$ onto the interval $[-W_1,W_1]$.
At this minimum, the facet inequalities give a closed interval $[L,R]$
of minimizing real $k_1$. If it contains an integer, any such integer is
optimal on the line. Otherwise the two integers adjacent to the interval
suffice: a convex function of one variable is nonincreasing before its
minimum interval and nondecreasing after it.

Given any feasible lattice candidate of norm $H$, a better one must satisfy

$$|\det(v,b_1)+k_2\det(b_2,b_1)|\le HW_1.$$

Since the lattice determinant is nonzero, this is an explicitly bounded
interval of integers $k_2$. Checking every line in it gives the global
minimum. No size or optimality property of a reduced basis is required.

To exclude $\ell_Y(z)=Yz_1+z_2=0$, remove the at most one forbidden integer
$k_1$ on each line. If that integer was among the minimizing candidates,
its two neighbors, together with any retained candidates, suffice by the
same convexity. A line on which the functional is identically zero is
skipped. A nonzero lattice vector in each coset outside this line exists,
since the coset has rank two. Use such a vector for the initial bound $H$.
Odd common-divisor removal preserves nonvanishing, so the resulting minimum
is again primitive. This proves exact finite enumeration with root exclusion.

For the frontier condition $z_1\rho+z_2\equiv0\pmod{2^B}$, primitivity
again forces $z_1$ odd. Exactly one of the two residues $\rho$ and
$\rho+2^B$ gives value $2^B\pmod{2^{B+1}}$. The two next-bit cosets
therefore partition the primitive frontier. They are formal alternatives,
not two observed continuations. Taking their minimum, with the same root
line excluded when required, gives $m_B$ or $m_B^{\rm nz}(Y)$.

Every nonzero-at-$Y$ primitive pair now lies either in one of the exact
valuation cosets $V<B$ or in that frontier. Its capped numerator is
respectively $2^V$ or $2^B$. Maximizing separately proves the stated formula.
The exact-valuation cosets already exclude zero at any compatible $Y$.
This completes both attainment and computation assertions.
