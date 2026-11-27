---
name: theory/models_computation/L5460_unit_shift_odd_residual/_proof
desc: "Parity of the full numerator, the unit translation, and its bounded exponent-one realization."
tags: []
sources: []
created: 2026-10-26T14:42:23Z
updated: 2026-10-26T14:42:23Z
---

# theory/models_computation/L5460_unit_shift_odd_residual/_proof

***

Because every $r_j$ is odd, $D(z\cdot x)$ has the parity of
$\sum_j z_j$ for every integer vector $z$. In particular
$D(u\cdot x)=D$ makes $\sum_j u_j$ odd.

Put $E=v\cdot x$ and $s=\operatorname{sign}(E)$. If
$\sum_jv_j$ is even and $0<|E|<2$, then $h=su-v$ has odd
coefficient sum and

$$
h\cdot x=s-E=s(1-|E|),\qquad |h\cdot x|<1.
$$

Its full numerator $sD-\sum_jv_jr_j$ is odd, hence nonzero.
This also excludes the otherwise possible equality $|E|=1$.
The coefficient and support bounds are the triangle inequality.

Conversely, if $h$ has odd coefficient sum and $|h\cdot x|<1$,
then $v=u-h$ has even coefficient sum and

$$
0<1-h\cdot x=v\cdot x<2.
$$

For a literal odd-step edge,

$$
2^{e_i}x_{i+1}-3x_i=1.
$$

Thus an arbitrary edge supplies a unit vector of coefficient mass
$3+2^{e_i}$. If every rotation is greater than one, the exponents
cannot all be at least two: that would give
$x_{i+1}\le(3x_i+1)/4<x_i$ around the whole cycle. Choose an
edge with $e_i=1$. Its two endpoints are distinct indices; a
one-letter positive word with exponent one has fixed point $-1$.
This gives the costs three and five in the statement. Adding block
quotients simply extends $u$ by zeros. Their full numerators are odd
because $3^{k_i}a_i=1+2^{\ell_i}x_{s_{i+1}}$ with $\ell_i\ge1$.

For odd integral coordinates, a vector of odd coefficient sum gives
an odd integer, with absolute value at least one. A vector of even
coefficient sum gives an even integer, either zero or of absolute value
at least two. This is the integrality contradiction on one orbit.

The equivalence is algebraic and also works with a unit obtained from
the $3x-1$ or $5x+1$ recurrence. Consequently the conversion is not
the map-specific exclusion input. That input must construct the
nonzero even-sum residual. An exact collision gives $E=0$ and only
returns the boundary unit, not a certificate.
