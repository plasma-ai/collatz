---
name: theory/g2_divergence/L4536_paid_reset_edge_obstruction/_proof
title: "The four-step obstruction and finite repair — argument"
desc: "A complete-edge odd-run inequality excludes the small clock bound; exact literal replay establishes the larger finite certificate."
tags: []
sources: []
created: 2026-10-27T15:55:00Z
updated: 2026-10-27T15:55:00Z
---

# The four-step obstruction and finite repair — argument

***

Write $D=-\delta\in[\epsilon,M]$. An input edge in shifted
coordinates is $z'=Pz+e$ with $P>0$ and $e\ge0$. A complete
output edge of $\ell$ odd steps has multiplier $(3/2)^\ell$ and
zero shifted deposit. Exact propagation followed by a reset $g\le0$
therefore gives

\[
 D_{\rm next}\ge (3/2)^\ell D.
\]

In an output odd run of length $R$, beyond the exceptional first
edge, at most $L-1$ steps precede the first interior anchor and at
most $L-1$ follow the last one. Thus a necessary condition is

\[
 (3/2)^{R-2(L-1)}\le M/\epsilon.
\]

For $R=16$, $L=4$, $M=12$ and $\epsilon=1/4$, the left side
is $59049/1024>48=M/\epsilon$. The retained output's first
sixteen consecutive odd steps starting at time $1156$ suffice; its
actual depth there is nineteen. The first output edge ends by $32$,
so it cannot cover this run. There is no bound on the coefficient
height or on the input clocks in this inequality.

The finite construction is checked directly by the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_transport/evidence/_index|exact reconstruction and replay]].
The asset has $1172$ return depths summing to $3682$ steps. CRT
constructs the least positive $n$ and the formula constructs its
positive integral $m$. The checker verifies both initial depths,
the strict odd-part price, and the actual output depth at time $1156$.

For the larger clock bound, sum the asset's output advances and match
them to the input return times, starting with $(0,0)$. At each anchor
take the maximum of the preceding normalized slope and the current
strip interval's lower endpoint. Exact rational arithmetic verifies
that this lies below both its upper endpoint and $1088/6561$.
All $1173$ anchors satisfy the strip, each permitted output increment
is at most eight after the first, and all $540$ nonzero resets are
negative. This is a finite certificate on the same ordinary pair,
not a change of source with the desired conclusion assumed.

The inequality uses the nonnegative deposits specific to the positive
ternary shift $x+1$. Signed ternary and positive quinary odd branches
have deposit $-1$, so the same exclusion is not claimed for them.
