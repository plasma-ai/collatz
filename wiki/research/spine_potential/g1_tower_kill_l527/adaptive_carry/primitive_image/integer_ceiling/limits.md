---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/limits
desc: Precise remaining inputs for individual-entry, analytic-radius and two-place alternatives to the primitive-height supplier.
tags: []
sources: []
created: 2026-10-26T20:10:00Z
updated: 2026-10-26T20:10:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/limits

## Individual entries and their replacement

Distinct even states of an integer divergent orbit have distinct odd
$y=x+1\ge3$. If $E$ such states have occurred, sorting gives
$\Omega\le\prod_{j=1}^E(2j+2)/(2j+1)\le\sqrt{E+1}$.
The last inequality follows from
$((2j+2)/(2j+1))^2\le(j+1)/j$ and telescoping.

A completed even run of length $g$, ending at odd $z\ge3$, has
carry factor $2^g(z+1)/(2^gz+1)\le(z+1)/z$.
For endpoints with $v_2(z+1)\ge s$, put $q=2^s$.
Their distinct values $z+1$ are multiples of $q$, giving a product
bound $\prod_{j=1}^D qj/(qj-1)\le C_q(D+1)^{1/q}$.
For example, taking logarithms and separating the first term allows
$C_q=\exp(1/(q-1)+1/q)$.
Splitting shallow and deep endpoints gives

$$
\Omega\le C_q\sqrt{S+1}(D+1)^{1/q},
$$

up to a fixed initial factor. This does not alone prove the all-H1
subpolynomial result: H1 controls pd times, not every entry.
In the retained burst $1^{16+i}0(10)^{b_i}$, where
$b_i=\lfloor(3(i+17)-\lfloor\sqrt{i+15}\rfloor-3)/4\rfloor$,
the shallow-entry proportion tends to one. After 256 deep blocks there
are 26752 shallow entries out of 27008 and the last clearance is 18.
Grouping complete pd gaps, as in
[[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195]], repairs precisely this omission.

## Analytic radii do not supply the missing saving

For a hypothetical divergent integer orbit, the original-prefix bound
gives $Y\le S_j=Y+f_{\le j}(2/3)\le C_Y(j+1)$ and
$G_j=(3/2)^jS_j/2$. Thus the complex Taylor radius of $G$ is $2/3$.
Write $e_- =\liminf E_j/j$ and $e_+=\limsup E_j/j$.
The identity $G_j=2^{E_j-1}(x_{t_j}+1)$ makes its two-adic Taylor
radius $2^{e_-}$: within each odd run the minimum ratio is at its last
odd state, where the remaining depth is one.

At a nonzero deposit $2^{E_j-1}\le c_j<2^{E_j}$. Between deposits
$E_j/j$ decreases. Hence the complex radius of $f$ is $2^{-e_+}$,
and the prefix bound gives $e_+\le\log_2(3/2)$.
The identity $G=(f+Y)/(2-3q)$ supplies meromorphic continuation to
that disk. It gives a simple pole at $2/3$ when the inequality is
strict, because the numerator is finite and positive there. At equality
it supplies neither continuation across $2/3$ nor a proof of a simple
pole. A claim of an automatic one-pole continuation is therefore
unproved at this boundary.

The supplied meromorphic disk radius times the two-adic Taylor radius
is $2^{e_- - e_+}\le1$. This is not the product of the two Taylor
radii of $G$, and it is not a claim about the largest possible
continuation domain. H1 provides no uniform normalized depth surplus;
the increasing ramp has depth divided by its odd index tending to zero.
No algebraization theorem is invoked. Such a route would need a precise
applicable theorem and an extra capacity or determinant saving; neither
is supplied by this radius calculation or the finite Hankel sample.

## A single anchor and a leading-digit perturbation

The congruence from $3^kY+A=2^{s+d}m$ modulo $3^k$ simply rewrites
the original realizer class modulo $2^{s+d}$. If $m_0$ is the least
solution of $2^{s+d}m\equiv A\pmod{3^k}$, substituting
$m=m_0+3^k\ell$ yields precisely one class
$Y=Y_0+2^{s+d}\ell$. It is not an additional restriction. Correlations
between several anchors could supply more structure, but no such
theorem follows from this single congruence.

Replacing an original $Y$ by $Y+6^L$ makes the two branch sequences
agree for exactly the first $L$ steps. Before they separate the
difference is $a^{o_t}6^L/2^t$, with dyadic valuation $L-t$ for every
odd multiplier $a$. At time $L$ their parities differ. Twenty exact
tests include both long positive seeds and the plus, minus and five
cycle controls. Thus this leading-digit delay is parity-prefix
continuity, not an H1 separator. A further invariant would require a
separate construction.

These failures constrain the stated mechanisms only. They do not
exclude a quantitative theorem on the complete primitive image or
another argument using one fixed positive integer.
