---
name: theory/g1_tower/L10463_finite_real_source_mass/_proof
title: Proof of the finite real source-mass bound
desc: A uniform reciprocal bound controls the increasing exact source product, including every even letter and every suffix.
created: 2026-10-29T07:20:00Z
updated: 2026-10-29T07:20:00Z
---

# Proof of the finite real source-mass bound

A divergent deterministic orbit has no repeated state: a repetition
would make its future periodic. The finite-prefix theorem L6000 applies
to every finite segment of this one positive integer trajectory. With
$K=8/(1-2^{-1/40})$, it gives

$$
 \sum_{u=t}^{L}\frac1{x_u}\leq K H_t^{-1/40},
 \qquad H_t=\min_{u\geq t}x_u.
$$

The minimum exists because the states are positive integers. Divergence
implies $H_t\to\infty$. Taking suprema of the finite sums proves the
same bound for the infinite suffix. In particular the full reciprocal
sum is at most $K$. No endpoint outside a finite segment is required
by L6000, and no density statement is being applied to a single orbit.

For $C=x_0+1$ and $\rho=2/3$, the complete source identity is

$$
 V_t=C+F_t(\rho)
   =2^{E_t}\rho^{O_t}(x_t+1)
   =C\prod_{\substack{u<t\\x_u\text{ even}}}
        \left(1+\frac1{x_u+1}\right).
$$

It follows directly by checking one odd and one even step. An odd
step leaves the normalized value unchanged; an even step multiplies
it by the displayed factor. Thus $V_t$ increases, and

$$
 C\leq V_t\leq C\exp\left(\sum_{u<t}\frac1{x_u}\right)
       \leq C e^K.
$$

Its finite limit $V_\infty$ exists. Applying the suffix reciprocal
bound to the quotient of products gives

$$
 1\leq\frac{V_\infty}{V_t}
    \leq \exp(KH_t^{-1/40}).
$$

A divergent positive orbit has infinitely many odd steps: otherwise
successive halvings would contradict divergence. Every even block is
finite. Grouping the nonnegative even-letter terms by their odd count
therefore gives exactly the full series $F=\sum c_lz^l$, with
$F_{\mathbb R}(\rho)=V_\infty-C<\infty$. For every fixed integer
$j\geq1$, nonnegative convolution and monotone summation give

$$
 \sum_l [F^j]_l\rho^l=F_{\mathbb R}(\rho)^j<\infty.
$$

In particular the weighted coefficients, their tails, and their late
maxima tend to zero. A polynomial upper bound and divergence alone
would not justify that inference.

For the block assertion, an even block of length $r$ at odd count $l$
has coefficient $c_l=2^E(2^r-1)$. If its last state is the odd input
$x'$, then

$$
 c_l\rho^l
  =V_{\mathrm{after}}\frac{1-2^{-r}}{x'+1}
  \leq V_\infty 2^{-d},
 \qquad d=v_2(x'+1),
$$

because $x'+1=2^dm$ with $m$ a positive odd integer.

## Scope and controls

The integer parity census, distinct integer endpoints, and fixed source
in L6000 are essential. Separately chosen finite realizers or a positive
real branch trajectory do not supply its uniform bound. The native
cycle repeats states and its real series $1/(1-2z)$ diverges at $\rho$.
L6000's compression threshold requires $p>1/2$ and $3^p<2$; replacing
three by five admits no such threshold. A signed comparison does not
remove the positive toll and source assumptions used here. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/affine_selection_obstructions|formal H1 control]]
explains why literal coefficients and positional H1 alone do not suffice.
