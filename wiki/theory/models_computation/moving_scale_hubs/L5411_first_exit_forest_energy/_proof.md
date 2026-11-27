---
name: theory/models_computation/moving_scale_hubs/L5411_first_exit_forest_energy/_proof
title: "First-exit energy retains branch mergers and killed mass: argument"
desc: "Exact argument and scope for the claim."
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# First-exit energy retains branch mergers and killed mass: argument

***

An exiting path has no repeated internal vertex. For a vertex \(z\)
with internal children \(u\), \(h(z)=1+\sum_u h(u)\). Expanding
\(h(z)^2-\sum_u h(u)^2\) gives
\(2h(z)-1+2h(u_1)h(u_2)\) when there are two children, with the product
zero otherwise. Sum over the forest. The left side telescopes to
\(\sum_a\Phi_A(a)^2\); each upper label has exactly one internal
predecessor. Also \(\sum_z h(z)=\sum_{n\in X}\tau(n)\). This proves
the first identity.

For the second, put \(w_b=\Phi_A(b)\), let \(\mu_b\) be its minimum,
and let \(G_a\) be the surviving old labels mapped by \(K_A\) to \(a\).
Write \(W_a=\sum_{b\in G_a}w_b\), \(\psi_a\) for new starts in
\([A,2A)\), and \(\mu'_a\) for the minimum of the whole upper fibre.
If \(G_a\ne\varnothing\), then \(\mu'_a=\min_{b\in G_a}\mu_b\),
since new starts are all at least \(A\). Define

\[
C_v=\sum_a v(\mu'_a)\left(W_a^2-\sum_{b\in G_a}w_b^2\right),
\quad J_v=\sum_a v(\mu'_a)\psi_a^2,
\quad X_v=2\sum_a v(\mu'_a)W_a\psi_a,
\]
\[
D_v=\sum_{b\text{ killed}}v(\mu_b)w_b^2,\qquad
R_v=\sum_a\sum_{b\in G_a}
\left(v(\mu_b)-v(\mu'_a)\right)w_b^2.
\]

Expand \(F_v(2A)=\sum_a v(\mu'_a)(W_a+\psi_a)^2\) and subtract
\(F_v(A)=\sum_b v(\mu_b)w_b^2\). This is precisely the stated
identity; monotonicity gives \(R_v\ge0\). No independence or average
survival rate is used. For \(v=1\), \(R_v=0\).

The source \(\psi_A\) is not a small new object: each halving ray below
\(2A\) has exactly one representative in \([A,2A)\) and exactly one
odd representative. Thus \(\psi_A=R_{2A}\) identically. A sufficient
power bound on its energy already bounds the full primitive count.
