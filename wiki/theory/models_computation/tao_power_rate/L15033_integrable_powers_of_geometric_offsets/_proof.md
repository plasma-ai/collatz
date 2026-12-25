---
name: theory/models_computation/tao_power_rate/L15033_integrable_powers_of_geometric_offsets/_proof
desc: |
  Use the count estimate with binomial probabilities. Compare
  neighboring class sizes and interpolate with mass one.
tags: []
sources: []
created: 2026-12-24T19:06:43Z
updated: 2026-12-24T19:06:43Z
---

# theory/models_computation/tao_power_rate/L15033_integrable_powers_of_geometric_offsets/_proof

***

For [[theory/models_computation/tao_power_rate/L15033_integrable_powers_of_geometric_offsets/_index|L15033]]
## Overlap

The first bit gives two images, $x/2$ and $(3x+1)/2$.
If the density has positivity set of measure $m$, the two
images of that set have measures $m,m/3$ and union of measure
$m$. The weighted densities therefore overlap. Their separate
power integrals add to $b_q\int f_p^q$, strictly below the
integral of the power of their sum when finite.

## Conditional estimate

Set $\alpha=1-1/q$. For exact counts, Hölder gives
$$
  \mathbb E R_r^\alpha
  =\sum_r N_r^{1/q}p^r(1-p)^{t-r}3^{\alpha r}
  \le(t+1)^\alpha b_q^{t/q}.
$$
For a class of diameter at most $\delta t$, the largest
$R$ in the class is at most $R_r\exp(t(h(\delta)+\delta\ln3))$
for each member $r$, by comparing binomial coefficients.
Here $h$ is binary entropy in natural units. Multiply the
last bound by $\exp(\alpha t(h(\delta)+\delta\ln3))$.
It still decays exponentially for small fixed $\delta>0$.
Also $p\ln3<\ln2$ by the negative derivative of $b_q$ at one.
Take $\delta<1/4$ with $(p+\delta)\ln3<\ln2$. This verifies
the two strict bounds of `ph_paired_pressure` for the largest
count label in a class, by continuity as in L15032. Use
that estimate for the classes themselves. Averaging a
fractional moment bound for finer classes would not suffice.

Finally $\|f_p\|_q\le\mathbb E\|f\|_q\le\mathbb E\|f\|_2^{2\alpha}$.
The smoothness follows from L14506 since $b_2-1=2p(2p-1)$.
