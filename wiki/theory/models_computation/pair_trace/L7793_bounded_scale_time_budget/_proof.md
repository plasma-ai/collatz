---
name: theory/models_computation/pair_trace/L7793_bounded_scale_time_budget/_proof
desc: "Proof of L7793, including the bridge to every horizon and the precise remaining scale boundary."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# theory/models_computation/pair_trace/L7793_bounded_scale_time_budget/_proof

Fix $J\ge1$ and $X=J2^J$. Every window of scale $j\le J$ has
$R=j3^h/2^n\le X$. All suprema over absent windows are zero.

## The true mass

For one fixed ordinary positive integer $m$, a nonzero window term has
$x_n<X$ and is at most $\lambda_n^\alpha$, since $U>1$.
Positive carry gives $\lambda_n=x_n/\theta_n\le X/m$ there.

If the orbit never repeats, it visits at most $X$ positive integer
values below $X$. This includes a possible divergent orbit. Its total
over the sector suprema is at most $X(X/m)^\alpha$.

Otherwise separate the transient and the eventual cycle. There are at
most $X$ small transient visits and at most $X$ small phases of the cycle.
The cycle has an odd input, and its affine carry is positive. If $\rho$
is its homogeneous coefficient, the return identity gives $0<\rho<1$.
A cycle meeting $[1,X]$ has an odd input at most $X$: keep halving an
even small member until its first odd successor. The product identity
around that cycle gives
$$
\rho^{-1}
=\prod_{\text{odd cycle inputs }x}\left(1+\frac1{3x}\right)
\ge1+\frac1{3X},
\qquad
\rho\le\frac{3X}{3X+1}.
$$
At a fixed small phase, the successive coefficients are the first such
coefficient times $\rho^k$. That first coefficient is at most $X/m$.
Since $\alpha>1$, summing the geometric series bounds its total by
$(X/m)^\alpha(3X+1)$. Including the transient bounds the total for this
source by
$$
X(X/m)^\alpha(3X+2).
$$
The supremum of a sum is at most the sum of the suprema, and every term
is nonnegative. Sum the displayed bound over $m\ge1$ to obtain
$$
\sum_{n\ge1}\sup_{h:1\le j\le J}N_n(h)
\le\zeta(\alpha)X^{\alpha+1}(3X+2).
$$
Finally $\zeta(\alpha)\le\alpha/(\alpha-1)<3$ and $\alpha<2$ give the
strict integer upper bound in the statement.

## The source price

Use the notation of
[[theory/models_computation/pair_trace/L7792_ordered_source_slot_price/_index|the explicit price]].
A positive price at child time $N$ implies $y=T^{N-2}(m)<4R\le4X$:
each of the two virtual steps sends its input to at least half of it.
Its normalized value is at most
$$
36\,6^{p-h}
=\frac{36}{4^\alpha}\left(\frac{\lambda_{N-2}}{U}\right)^\alpha
\le\frac{36}{4^\alpha}\lambda_{N-2}^\alpha.
$$
Repeat the previous sourcewise argument with endpoint cutoff $4X$.
The relevant cycle multiplier is at most $12X/(12X+1)$ and the first
coefficient at a small phase is at most $4X/m$. The resulting bound per
source is
$$
36(X/m)^\alpha(4X)(12X+2).
$$
It also bounds the contribution when the source is included only for
windows whose head contains it. Summing over every fixed $m$ therefore
bounds the changing heads $m\le j^3$ and proves
$$
\sum_{N\ge11}\sup_{h:1\le j\le J}\mathcal U_{N,h}(j^3)
\le144\zeta(\alpha)X^{\alpha+1}(12X+2)
<432X^3(12X+2).
$$

Both nonnegative series are finite, so their terms tend to zero.
Adding the cubic tail, at most $5/16$, shows that the price supplier is
eventually true on every bounded scale sector. No effective last
exceptional horizon follows from this proof.

The proof uses distinct integer states and one fixed original source
through all times. For the $3x-1$ cycle $5,7,10$, the coefficient is
$9/8$, so the cycle contraction and positive realizer bound fail.
For positive $5x+1$ the time-budget argument has counterparts with
changed constants; that fact cannot close the growing-scale gap for
either map. These bounds grow exponentially in $J$ and do not prevent
large terms at a sequence of increasing scales.
