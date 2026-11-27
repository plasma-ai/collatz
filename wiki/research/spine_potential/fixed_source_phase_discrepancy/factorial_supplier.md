---
name: research/spine_potential/fixed_source_phase_discrepancy/factorial_supplier
desc: "The open factorial area budget would give a unit-logarithmic Abel bound and an explicit homogeneous supplier on each original source interval."
tags: []
sources: []
created: 2026-10-27T11:25:00Z
updated: 2026-10-27T11:25:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/factorial_supplier

***

Use $x_u=T^u(m)$, $o_u=\#\{v<u:x_v\text{ odd}\}$,
$\lambda_u=3^{o_u}/2^u$, $s_u=\log\lambda_u$,
$\sigma=\min\{u\ge1:\lambda_u<1\}$ and
$A_m(H)=\sum_{u<H}1_{\sigma>u}s_u$ for every positive integer $H$.
The source is fixed. All implications below are conditional on the named
upper bound; no arithmetic supplier is proved here.

## The sufficient estimate

[[theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer/_index|L7756 lowers the required upper estimate to logarithmic growth]]:
an infinite survivor has

$$
B_m(z)=(1-z)\sum_{u\ge0}z^u1_{\sigma>u}s_u
\ge\frac{40}{39}\log\frac1{1-z}-C_m.
$$

Thus $B_m(z)\le\theta_m\log(1/(1-z))+C'_m$ with
$\theta_m<40/39$ would suffice. The source-dependent constants are finite
but need not be uniform in $m$. This all-source obligation is equivalent
to L529 under the qualified L6001 bridge, not a weaker keystone.

The concrete open input
[[theory/models_computation/pair_trace/L7757_factorial_area_budget/_index|FACT]]
is

$$
A_m(H)\le H\log(m+1)+\log(H!),\qquad 1\le H\le\sigma. \tag{1}
$$

Equivalently $3^{\sum_{u<H}o_u}\le2^{H(H-1)/2}(m+1)^H H!$.
The [[theory/models_computation/pair_trace/L7753_coefficient_area_budget/_index|AREA input]]
implies (1). If the source dips, $A_m(H)$ is constant thereafter while the
right side increases. Hence (1) extends to all killed horizons.

Nonnegative summation gives the exact prefix identity

$$
B_m(z)=(1-z)^2\sum_{H\ge1}z^{H-1}A_m(H).
$$

The weights $w_H=(1-z)^2H z^{H-1}$ sum to one and have mean
$(1+z)/(1-z)$. Since $\log(H!)/H\le\log H$, concavity of the logarithm
therefore proves, conditionally on (1),

$$
B_m(z)\le\log(m+1)+\sum_Hw_H\log H
\le\log(m+1)+\log\frac2{1-z}. \tag{2}
$$

Equations (2) and L7756 contradict infinite coefficient survival.
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 then excludes divergent orbits when this holds for every source]].
Finite coefficient stopping for one source alone is not asserted to exclude
divergence of its later orbit.

## Explicit original-source constants

This construction uses FACT only for the original sources in question.
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the logarithmic carry of every distinct finite prefix]]
by $K/3$, where $K=8/(1-2^{-1/40})$. The integer comparison
$60^{40}<2\,59^{40}$ gives $K<480$. Every live state satisfies $x_u\ge m$,
so on a distinct live prefix

$$
\log\frac{x_u}{m\lambda_u}<160,\qquad
\Gamma_u=\frac{x_u+1}{\lambda_u}\le(m+1)e^{160}.
$$

Use the finite-prefix rank bound from L7756 with this value of $\Gamma$.
Comparison with (1), followed by $\log(H!)\ge H\log H-H$, gives

$$
\left(\frac{40}{39}-1\right)\log(H!)
\le H\left(2\log(m+1)+160+\frac{40}{39}\log8\right),
$$

and therefore $H\le e^{6241}8^{40}(m+1)^{78}$ for every distinct live
prefix. Define the symbolic integers

$$
R_m=3^{6241}8^{40}(m+1)^{78},\qquad
S_m=R_m+R_m^2 2^{R_m}. \tag{3}
$$

If $\sigma\ge R_m$, the first $R_m$ states cannot all be distinct.
The first repetition at some $j<R_m$ produces a period $p\le R_m$.
Its affine multiplier $\rho=3^a/2^p$ is less than one: the cycle has an
odd input and strictly positive additive carry. Consequently
$\rho\le1-2^{-p}\le1-2^{-R_m}$. Also $\lambda_j<2^{R_m}$.
After $R_m2^{R_m}$ further periods the coefficient is at most

$$
2^{R_m}(1-2^{-R_m})^{R_m2^{R_m}}
\le(2/e)^{R_m}<1.
$$

Thus $\sigma(m)\le S_m$. No exclusion of nontrivial cycles is used.

For $N=2^k\ge2$ and $I_N=(N,2N]$, define $R_N,S_N$ by replacing
$m+1$ in (3) by $2N+1$, and keep $t=h_N=\log_2N+2$ as in L7501.
Let $C_N(H)$ and $\mu_0$ be exactly the count and selected fair mass of
[[theory/models_computation/pair_trace/L7500_source_cylinder_boundary_identity/_index|L7500's original-source comparison]].
If $C_N(H)>0$, an actual surviving suffix is one fair admissible word
from its own selected cut $q_m$, so
$\mu_0\ge2^{-(H-q_m)}\ge2^{-H}$. For $H\le S_N$ this is at least
$2^{-S_N}$; for $H>S_N$ the count is zero. Since $C_N(H)\le N$, the
finite choice

$$
K_N=N2^{S_N}
$$

satisfies $C_N(H)-\mu_0\le K_N\sqrt{\mu_0}$ at every horizon in
L7500's range, conditional on FACT for those original sources.
No endpoint, cut or source weight is replaced. These are analytic constants;
the evidence does not materialize their enormous powers.
[[theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_index|L7501 consumes this homogeneous estimate]],
using [[theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay/_index|the killed fair-reference decay]].

## Exact failed closures and controls

The odd child $y=(3m+1)/2$ has $y+1=(3/2)(m+1)$. Applying its proposed
FACT envelope in an induction loses
$2(H-1)\log(3/2)-\log(m+1)-\log H$. This is positive on the actual
all-odd prefix $m=2^{60}-1,H=60$, since
$3^{118}>2^{118}(m+1)60$. The child is $1729382256910270463$ and its
required prefix also survives. This refutes that closure, not FACT.

Likewise, the positive increments $d_i=1/\lambda_{v_i}$ of $\Gamma$ at
the $r$ even times give only
$\prod_i\lambda_{v_i}\ge(r/(\Gamma_H-m-1))^r$ by AM--GM.
This is a lower product bound; it cannot be reversed to supply (1).

For $3x-1$, source 5 first fails FACT at $H=317$:
$3^{33496}>2^{50086}6^{317}317!$.
For $5x+1$, source 7 first fails at $H=20$:
$5^{134}>2^{190}8^{20}20!$.
These finite exact comparisons do not assume a divergent five-map orbit.
The [[research/spine_potential/fixed_source_phase_discrepancy/valuation_corrector|signed valuation construction]] retains the
missing phase; its unrestricted aggregate upper bound remains open.
