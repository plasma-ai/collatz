---
name: theory/models_computation/pair_trace/L10698_pointwise_density_contraction/_refutation
desc: "Pointwise two-step mean contraction fails in the complete root law."
tags: []
sources: []
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:10:00Z
---

# theory/models_computation/pair_trace/L10698_pointwise_density_contraction/_refutation

***

This is an author-recorded refutation. In the root law of L10696, take
$n=5$ and $z=128/3$. Every possible contributing original source is among
$2,5,\ldots,41$, since $\theta_n(j)\ge j$. Direct exact iteration gives
their odd-count polynomials

$$
P_5(c)=1+2c+6c^2+4c^3+c^4,\qquad
P_7(c)=c+3c^2+5c^3+4c^4+c^6,
$$

where $c=3^{1/4}$ and $A_n(z)=b^nP_n(c)$. Using $c^4=3$ and
$\kappa=b(1+c)/2$ gives

$$
A_7(128/3)-\kappa^2A_5(128/3)
=\frac{b^7}{2}(1-9c+5c^2+c^3)>\frac1{100}.             \tag{1}
$$

For the last inequality use the fourth-power bounds
$329/250<c<1317/1000$ and $b>21/25$; substituting the upper bound only
in the negative term yields a positive rational lower bound above $1/100$.
The retained checker verifies both the endpoint polynomials and this comparison.
All companions are covered because the cutoff is below both canonical periods.
The one-step version already fails at $n=1,z=8/3$.

The joint four-child identity remains exact:

$$
A_{n+2}^{2,3}(z)=b^2A_n^{2,3}(z/4)+abA_n^{2,9}(3z/4)
 +abA_n^{4,9}(3z/4)+a^2A_n^{26,27}(9z/4).
$$

The counterexample concerns contraction at a common cutoff, not a uniform
bound on the root density, a bound at a fixed source's moving center, or
signed cancellation in time. The character and mask construction of L10697
retains the mixed-order relations instead of imposing this false contraction.
