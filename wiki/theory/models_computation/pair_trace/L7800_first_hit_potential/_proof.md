---
name: theory/models_computation/pair_trace/L7800_first_hit_potential/_proof
desc: "Proof of L7800: An all-source first-hit clock potential satisfies the exact trace Bellman inequality; its coercivity is equivalent to no divergence."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7800_first_hit_potential/_proof

***

## First hits and positive carry

Write \(x_m=T^m(y)\), \(c_m=3^{O_m(y)}/2^m\), and
\(L_m(y)=x_m/c_m\). Positive affine carry gives \(L_m(y)\ge y\),
with \(L_m\) nondecreasing. At the first hit of \(x\), therefore,
\(h_x(y)/x\le1/y\). The self-source has \(h_x(x)=1\), so

\[
1\le F_p(x)\le\zeta(p)x^p,\qquad
\sum_{y>Y}(h_x(y)/x)^p\le\frac{Y^{1-p}}{p-1}.                 \tag{1}
\]

A positive cycle has affine return \(x=Ax+B\), with \(B>0\),
and hence \(A<1\). Repeated hits of an endpoint multiply the clock
by powers of \(A\); the first hit has the largest clock. Transferring
the hit of \(x\) one step forward thus gives
\(h_{Tx}(y)\ge c(x)h_x(y)\), even when the first hit of \(Tx\)
was earlier. Sum its \(p\)-th power and divide by \((Tx)^p\):

\[
f_p(Tx)\ge g(x)^p f_p(x),\qquad
g(x)=\begin{cases}1&x\text{ even},\\3x/(3x+1)&x\text{ odd}.\end{cases}  \tag{2}
\]

For \(p=3/2\), \(\Phi=f_p^{-1/3}\) obeys
\(g^2\Phi(Tx)\le g^{3/2}\Phi(x)\le\Phi(x)\).
The self-source also gives \(\Phi(x)\le\sqrt{x}\). Thus the
initial charge for the prescribed measure \(\mu_0(y)=y^{-2}\)
is at most \(\zeta(3/2)\). This is an all-source construction,
without a depth cutoff or replacement of the initial measure.

## Exact remaining gap

If every positive orbit is bounded, for each fixed finite set of sources
their first-hit terms vanish at all sufficiently large endpoints. The
uniform tail (1) then gives \(f_p(x)\to0\).

Conversely, on a hypothetical divergent orbit from a fixed positive integer
\(n\), all endpoints are noncyclic and the hit at time \(m\) is the
first hit. The one source \(n\) gives
\(f_p(x_m)\ge L_m(n)^{-p}\).
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 makes the divergent source's completion finite]],
so this is at least \(L(n)^{-p}>0\). Coercivity fails.
No converse premise stronger than the retained finite-completion result is
being used, and no coercivity assertion is proved here.

The same comparison for \(\kappa(x)=\max_y h_x(y)\) is
\(\kappa(Tx)/(Tx)\ge g(x)\kappa(x)/x\). Ordinary monotonicity
is false: along \(1,2,1\), \(\kappa(x)/x\) is \(1,3/4,1\).
Consequently \((x/\kappa(x))^\theta\) is a supersolution for
\(0<\theta\le2\), with finite initial charge when \(\theta<1\),
but its coercivity has the same fixed-source obstruction.
