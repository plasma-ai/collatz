---
name: theory/models_computation/annular_gluing/L9288_cubic_excursion_consumer/_proof
title: "Cubic finite-excursion consumer"
desc: "The mass-times-duration premise pays all finite-excursion prefixes and transports a single cubic original bank."
tags: []
sources: []
created: 2026-10-28T05:27:32Z
updated: 2026-10-28T05:27:32Z
---

# Cubic finite-excursion consumer

***

Let p>1 be positive odd and let sigma be its finite first-descent time,
with endpoint q<p. Write z_s=2^B_s/3^s for its local ratio. Assume

\[
p^3-z_\sigma q^3\ge p\sigma. \tag{CP}
\]

Keep a scale lambda>0 with S=lambda*p>=3 and P=lambda*p^3.
The premise implies sigma<p^2. Monotonicity of the local mass gives

\[
z_sn_s\le z_\sigma q
 \le(p^3-p\sigma)/q^2\le p^3-p\sigma.
\]

Since n_s>=1, z_s(n_s+1)<=2z_sn_s. Iteration of
n_next<=(3n+1)/2 gives n_s<2^(s+1)p and
j(n_s)-j(p)<=s+1. For every 0<=s<=sigma, including the terminal endpoint,

\[
\begin{aligned}
s+8(j(n_s)-j(p))+\lambda z_s(n_s+1)
&\le 9s+8+2P-2S\sigma\\
&\le 2P+(9-2S)\sigma+8\le4P.
\end{aligned} \tag{1}
\]

For the final comparison, if S>=9/2 the duration coefficient is
nonpositive. Otherwise it is at most 3, and 3sigma<3p^2<=P.
In either case P>=27 pays the remaining 8. No scale is independently
optimized, and no bound on the maximum height is required as a separate
input.

The boundary interaction decreases by

\[
4\lambda(p^3-z_\sigma q^3)\ge4S\sigma\ge\sigma.
\]

Since q<p, the integer potential ceil(4lambda*p^3)+8j(p) therefore
decreases by at least sigma. The integer rounding preserves this
inequality because the loss is at least the integer sigma. Together with
(1), induction over consecutive finite first descents pays every prefix
from the single original value 4m^3+8j(m). Equivalently,

\[
H_t=4m^3-t-8(j(n_t)-j(m))\ge x_t(n_t+1).
\]

At each boundary lambda is the actual carried x. The value q=1 is
included in (1); no terminal liability is omitted. The
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|integral net-reserve consumer]]
then supplies compatible centers, matched liabilities, and signed chart
payment on every funded prefix.

The premise is exactly the open
[[theory/models_computation/annular_gluing/L9292_finite_cubic_price/_index|finite cubic price]].
It does not assert existence of a first descent. An infinite censored
excursion remains outside this consumer unless an additional premise,
such as [[theory/models_computation/annular_gluing/L9289_censored_cubic_price/_index|CCP]], rules it out.
