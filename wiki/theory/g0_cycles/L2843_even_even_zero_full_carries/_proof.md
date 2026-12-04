---
name: theory/g0_cycles/L2843_even_even_zero_full_carries/_proof
desc: "The square conductor bounds every rational full candidate and forces every ordinary unit source to have zero full canonical carries."
tags: []
sources: []
created: 2026-10-27T15:58:34Z
updated: 2026-10-27T15:58:34Z
---

# theory/g0_cycles/L2843_even_even_zero_full_carries/_proof

***

Set $A=3^t$, $T=2^a$, $D=T-A$, $M=T+A$. If the last $r$
letters of a positive word are considered, their sum is at least $r$.
Consequently

$$\frac{\rho(w)}{T^2}
\le\sum_{r=1}^{2t}\frac{3^{r-1}}{2^r}
=\left(\frac32\right)^{2t}-1.$$

The integers $T>A$ give $D\ge1$ and
$\Delta=T^2-A^2\ge2A+1$. Hence

$$0<\frac{x^*}{L}
\le\frac{d((9/4)^t-1)}{2\Delta}
<\frac d4\left(\frac34\right)^t. \tag{1}$$

The same argument applies to each rotation. At $d=1$, the right
side is below $1/4$. An ordinary source value is positive, below $L$
and in its full itinerary residue class. It therefore equals the
least positive representative $r_i$ of that class. Substitution
in the literal equation makes every displayed carry zero. This
identification uses full ordinary integrality of one connected
source; (1) alone is also true of nonintegral rational words.

Under ordinary sum closure,
[[theory/g0_cycles/L2840_cyclic_residue_phase_identity/_index|L2840 supplies the exact phase identity]]

$$x^*=r_0+L\lambda/M,\qquad \lambda\in\mathbb Z,$$

and its source criterion $M\mid\lambda$. Since $0<r_0/L<1$,
(1) at $d=1$ gives

$$-M<\lambda<\frac M4\left(\frac34\right)^t<M.$$

Thus $M\mid\lambda$ is equivalent to $\lambda=0$. It does not
exclude that value. Leastness, nonconstant height and primitivity
are unnecessary for this bound.

Every function of the full carry array alone is evaluated at the
zero array on a unit source. In particular a polynomial with zero
constant term, including the squared norm, cannot provide a nonzero
source contribution. A nonzero constant gives a constant source
weight, not a source-to-target identity. This restriction does not
cover half-word digits, the residues themselves or additional
arithmetic information. The square estimate uses multiplier three;
the corresponding factor for multiplier five would be $(5/4)^t$.
