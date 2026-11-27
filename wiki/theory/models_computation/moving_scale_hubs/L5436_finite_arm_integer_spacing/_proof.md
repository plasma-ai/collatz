---
name: theory/models_computation/moving_scale_hubs/L5436_finite_arm_integer_spacing/_proof
title: "Integer spacing for finite incoming arms \u2014 argument"
desc: "The short prefixes staying above a lower cutoff have a deterministic pair bound, with no branch independence or full-group minimum premise."
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T01:22:07Z
---

# Integer spacing for finite incoming arms — argument

[[theory/models_computation/moving_scale_hubs/L5436_finite_arm_integer_spacing/_index|Claim and standing]]

Put \(\eta=K/R\le1/4\). A prefix from \(b\) to \(v\), with
\(k\) odd inputs and \(s\) ordinary steps, satisfies the exact product

\[
 v=\frac{q^k}{2^s}bF_b,\qquad
 F_b=\prod_{n\text{ odd input}}\left(1+\frac{c}{qn}\right).
\]

Initial and intermediate even halvings are included. For the plus maps,
\(0\le\log F_b\le K/(qR)\). For \(3x-1\),
\(-K/(3R-1)\le\log F_b\le0\).
Two corrections for the same map have logarithmic difference at most
\(K/(2R)\) in absolute value: the common sign prevents adding two
opposite error intervals. An individual correction and the ratio of two
both lie between \(1-\eta\) and \(1/(1-\eta)\).

If \(b,c_0\) meet, then
\(c_0/b=(q^d/2^e)Q\), with \(|d|\le K\) and \(Q\) in that
interval. For fixed \(d\), the factor \(\kappa=q^d/2^e\) lies in
\(((1-\eta)/2,2/(1-\eta))\). The endpoint ratio is at most
\(64/9<8\), permitting at most three integers \(e\).

For fixed \(b,\kappa\), possible ordinary integers \(c_0\) lie in
\([\kappa b(1-\eta),\kappa b/(1-\eta)]\cap[A/4,A/2)\).
When nonempty, \(\kappa b\le2A/3\). The interval length is at most
\(16A\eta/9<2A\eta\), so it contains at most \(1+2A\eta\)
integers. Multiply by \(N\), \(2K+1\), and 3 to obtain \(Q_R\).
Multiple words, repeats or later common endpoints give the same pair and
do not enlarge the counted set. This is the integrality step.

For a fixed endpoint \(v\) and odd clock \(k\), the allowed range
of \(2^s\) has ratio at most \(2/(1-\eta)^2<4\), permitting at
most two \(s\). For each one the same integer interval estimate applies.
Summing over \(k=0,\ldots,K\) proves the fixed-endpoint bound.

For a fork whose whole incoming arms stay above \(R\),
\(\omega(v)\le2/R\). Each ordered pair has a unique first meeting,
so its weighted sum is at most \(2Q_R/R\). Complete masks are retained.
Since the source band has at most \(A/4\) integers, in the application

\[
 W_{\rm good}\le\frac{3A}{2R}(2K+1)(1+2AK/R).
\]

Finally every pair in one ordinary first-dip packet has a common endpoint
with all preceding odd inputs at least \(R\). Distinct packets are
disjoint sets of sources. Add the at-most-\(N\) diagonal pairs to
\(Q_R\), proving the packet second-moment bound. This does not give
independence between a packet and its complete future.

Exact finite evidence checks fixed exponents, source interval widths,
direct first-meeting pairs and the weighted bound on all three maps. Nine
complete sparse branching components test the thin-band scope, including
one at \(H=2^{230}\); the proof does not assume a thin component is a spine.
