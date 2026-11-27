---
name: theory/g1_tower/L3192_integer_gain_saturation/_proof
desc: An integer evaluation line supplies primitive exact-bit directions approaching the complete real quotient width.
tags: []
sources: []
created: 2026-10-26T20:10:00Z
updated: 2026-10-26T20:10:00Z
---

# theory/g1_tower/L3192_integer_gain_saturation/_proof

***

For every eligible vector, the exact valuation at $\rho$ agrees with the
valuation of the nonzero integer $\ell_Y(z)$. Thus
$2^{v_2\ell_Y(z)}\le|\ell_Y(z)|\le b h(z)$, proving the upper bound.

Choose $p\in C$ with $\ell_Y(p)=b$, and put $s=r/h(r)$. The diamond
with vertices $\pm p,\pm s$ is contained in $C$ and has area
$2b/h(r)$. Conversely choose a supporting functional $\mu$ at $s$,
normalized by $\mu(s)=1$. The polygon lies in
$|\ell_Y|\le b$, $|\mu|\le1$. The absolute determinant of these two
functionals is $h(r)$, so this parallelogram has area $4b/h(r)$.
This proves the two area bounds.

Set $V=H-1$ and $x=2^V p/b$. Choose an odd integer $z_1$ nearest to
$x_1$, and set $z_2=2^V-Yz_1$. Then $z-x$ is a multiple of $r$ of
absolute coefficient at most one. Also $\gcd(z_1,z_2)=\gcd(z_1,2^V)=1$.
Consequently

$$
h(z)\le 2^V/b+h(r),\qquad
\frac{2^V}{h(z)}\ge\frac{b}{1+b h(r)2^{1-H}}.
$$

Its evaluation at every compatible integer is $2^V$ modulo $2^H$,
so the valuation is exactly $V$. Finally use $h(r)\le4b/A$ and
$1/(1+x)\ge1-x$ for $x\ge0$.

The maximum defining $S$ exists: each of its finitely many nonempty
valuation classes has a minimum positive gauge on the discrete integer
lattice. The conclusion supplies a nonzero direction relative to $b$;
it supplies no cofinal lower growth of $b$.

## Controls and integrality

This is a planar statement for an ordinary integer $Y$. Its nonzero
integer evaluation and primitive rounding steps are not valid for an
arbitrary two-adic parameter in place of $Y$. It also holds for cycle
quotients and asserts no contradiction there. An actual root remains
excluded from the exact-bit classes.
