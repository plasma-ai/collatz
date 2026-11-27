---
name: theory/g1_tower/L3751_deep_return_positive_cost/_proof
desc: Exact orbit and timed-pair enumeration give a moment lower bound that forces positive normalized cost across a globally deep return.
tags: []
sources: []
created: 2026-10-28T17:43:02Z
updated: 2026-10-28T17:43:02Z
---

# theory/g1_tower/L3751_deep_return_positive_cost/_proof

***

The retained integer and all of its specified cuts belong to one ordinary
positive orbit. [The evidence](evidence/_index.md) computes that orbit until
its first repeated state using only integer arithmetic. It checks preperiod
\(1864\), period \(2\), all nine depths and the entire prescribed word
\(1^8 0\,1^{12}0\cdots1^{40}0\). It checks each anchor's score against
the whole future transient and one copy of the cycle. Every later copy of
that cycle has the same depths and strictly smaller scores, so this finite
test establishes global present domination, not just domination inside the
prescribed word. Each gap from the end of one odd run to the next anchor
has length one; its clearance \(3D_{\rm next}-2\) ranges from \(34\)
to \(118\).

For each retained cut enumerate ordered pairs of rows and group them by
\((t+r,x_t+x_r)\). Integer Fourier orthogonality gives

\[
\int |F_N|^2=N,
\qquad \int |F_N|^4=\sum_{b,z}
\#\{(t,r):t+r=b,\ x_t+x_r=z\}^2.
\tag{1}
\]

The exact counts give \(2N^2-N\) at all eight cuts. In particular they
give \(190\) at \(N=10\). There are no nontrivial timed pair collisions
at these cuts. The argument needs the count only at \(10\); the further
cuts retain a common fixture for cumulative estimates.

Here is the moment bound from
[[theory/g1_tower/L3715_lag_correlation_mass_bounds/_index|L3715]] in a
form sufficient for this fixture. Write \(X=|F_N|^2\),
\(A=\int X^2\), and \(d\eta=X\,d\mu/N\). Define

\[
g(x)=\frac{\log(1+x)}x=\int_0^1\frac{dt}{1+tx},
\qquad g(0)=1.
\]

This is convex on \([0,\infty)\). Jensen under the probability measure
\(\eta\) gives

\[
M_N=N\int g(X)\,d\eta
\ge\frac{N^2}{A}\log(1+A/N).
\tag{2}
\]

Therefore

\[
M_{10}\ge\frac{10}{19}\log20>\log4,
\tag{3}
\]

where strictness is the exact integer comparison \(20^{10}>4^{19}\).

For any correction in the statement, time Jensen gives
\(\int\log|h|\ge\int_u\log|h(0,u)|\ge0\). Then logarithmic
concavity, or its regularized version when needed, gives

\[
M_N\le\int\log\bigl(|h|^2(1+|F_N|^2)\bigr)
\le\log\bigl(\|h\|_2^2+\|hF_N\|_2^2\bigr).
\tag{4}
\]

This is the full-energy comparison of
[[theory/g1_tower/L3747_normalized_outer_prices/_index|L3747]]. Spatial
dilation by two preserves both moments and logarithmic mass. At \(N=1\)
the graph is a monomial, \(V_1=2\), and \(h=1\) attains energy \(2\).
Equations (3)--(4) show that every normalized correction at the first full
return has logarithmic energy more than \(\log2\) above that optimum.

This source eventually cycles. It supplies neither a divergent H1 orbit
nor a contradiction to any finite allowance depending on this source.
