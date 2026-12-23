---
name: theory/g2_divergence/L14482_polynomial_measure_for_tschakaloff_values
desc: |
  A polynomial irrationality measure at a finite place for
  Tschakaloff values at rational points. The exponent is below 5.54
  for each arithmetic ramp with fixed even gaps. The proof
  estimates all Taylor coefficients of a shifted Hankel
  determinant. It does not treat arbitrary schedules.
tags: []
sources: []
id: L14482
statement: |
  Let p be prime and q,alpha nonzero rationals with M=-v_p(q)>0
  and v_p(p)=1. Set theta=sum_(j>=0)
  q^(-j(j+1)/2) alpha^j, lambda=log_p H(q)/M with H(q) the
  maximum absolute reduced numerator or denominator. For b=2,3
  put Z_b=sum_(j>=0)(3j+b)^(-2)/(6 sum_(j>=1)j^(-2)).
  For 0<=t<=1, 0<u<1 put F(v)=7v^3/6+3tv^2/2+t^2v/2,
  E=F(u)+(1-u)F'(u), B=lambda(t^2/2+t+2/3-(1+t)^2/4+
  (1+t)^3/24-Z_2-Z_3). If E>B then theta is irrational
  and for every eps>0 and all integers a,r with r>0 and
  H=max(abs(a),r) sufficiently large, v_p(r theta-a)<
  (F'(u)/(E-B)+eps) log_p H. Parameters exist if lambda<
  (7/6)/(11/24-Z_2-Z_3). At lambda=log_2 3, t=1/25,
  u=819/1000 the ratio is below 5.53981. For every finite
  binary w and fixed integers D,h,G>=1 the 2-adic start xi
  with parities w followed by runs 1^(D+hj) 0^G for j>=0
  is irrational and v_2(r xi-a)<5.53981 log_2 H for all
  sufficiently large H. [map: shortcut T on Z_2]
status: proved
tier: 0
depends_on: [L30]
created: 2026-12-23T04:43:19Z
updated: 2026-12-23T04:56:43Z
---

# theory/g2_divergence/L14482_polynomial_measure_for_tschakaloff_values

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14482_polynomial_measure_for_tschakaloff_values/_proof|_proof]]: Shift the Hankel determinant and translate at the series
value. A unique minimum in each coefficient gives its
valuation. Dividing by monic factors and balancing the
height against the tangent to a cubic gives the bound.

***

**A polynomial lower bound for rational approximation holds
throughout the one-point Tschakaloff range of Rochev's
Theorem 1.1 over the rationals at a finite place.**

## Statement

Let $p$ be prime, $v_p(p)=1$, $q,\alpha$ nonzero rationals,
and $M=-v_p(q)>0$. Let $H$ of a rational
be the maximum of its absolute reduced numerator and positive
denominator. Put
$$
 \theta=\sum_{j\ge0}q^{-j(j+1)/2}\alpha^j,\quad
 \lambda=\frac{\log_p H(q)}M,\quad
 Z_b=\frac{\sum_{j\ge0}(3j+b)^{-2}}{6\sum_{j\ge1}j^{-2}}.
$$
For $0\le\tau\le1$ and $0<u<1$ define
$$
\begin{aligned}
 F(v)&=\tfrac76 v^3+\tfrac32\tau v^2+\tfrac12\tau^2 v,\\
 E&=F(u)+(1-u)F'(u),\\
 B&=\lambda\left(\tfrac12\tau^2+\tau+\tfrac23
 -\tfrac14(1+\tau)^2+\tfrac1{24}(1+\tau)^3-Z_2-Z_3\right).
\end{aligned}
$$
If $E>B$, then $\theta$ is irrational and for every
$\varepsilon>0$ and all integers $a,r$ with $r>0$ and
$H=\max(|a|,r)$ sufficiently large,
$$
 v_p(r\theta-a)<\left(\frac{F'(u)}{E-B}+\varepsilon\right)\log_p H.
$$
Such parameters exist for
$\lambda<(7/6)/(11/24-Z_2-Z_3)$ by taking $\tau=0$ and
$u$ close to one. At $\lambda=\log_2 3$ the ratio is less
than $5.53981$ for $\tau=1/25$, $u=819/1000$.

In particular let $T$ on $\mathbb Z_2$ send $x$ to $x/2$
if even and $(3x+1)/2$ if odd. For any finite binary word
$w$ and fixed positive integers $D,h,G$, the unique start
$\xi$ with departure parities
$$
 w\prod_{j\ge0}1^{D+hj}0^G
$$
is irrational and satisfies $v_2(r\xi-a)<5.53981\log_2 H$
for all sufficiently large $H$ as above.

## What it says

For each fixed word of this form, matching $L$ bits with a
reduced odd-denominator rational requires more than
$L/5.53981$ bits of log height for large $L$. The argument
bounds each series separately. Section 2 of the proof gives
the finite Taylor coefficient formula used for short prefixes.

## What it does not give

The height threshold can depend on every fixed word parameter.
There is no estimate for an arbitrary sequence of gaps, no
multi-point independence claim and no solution of
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]].

## What was on file and what is new

[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432]]
and [[theory/g1_tower/L3964_rectangular_single_component_certificates/_index|L3964]]
already give irrationality for arithmetic runs at fixed gap.
The optimized ratio of degrees in
[[theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/_index|L13592]]
gives a limiting height coefficient $1-(\log_2 3)/\phi$
here, with $\phi=(1+\sqrt5)/2$. Indeed the maximum of
$(s^2+2s)/(s^2+1)$ for $s\ge1$ is $\phi$.
The present coefficient exceeds $1/5.54$.

The [[research/spine_potential/g1_tower_kill_l527/routes/cyclotomic_hankel_2adic_window/_index|cyclotomic Hankel route]]
uses [[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Rochev (2011), Theorem 1.1]].
For $P(y)=y$, $Q=1$, one point and no derivatives, that
theorem has the threshold above and a lower bound with
$(\log H)^{3/2}$ in the exponent. We use the auxiliary
polynomials, factors and nonvanishing argument of §§3 and 4
of the same paper. Estimating every coefficient after
translation by the series value gives a bound with $\log H$
in the exponent, including for the shifted matrices.

**The search behind "new".** On 2026-12-23 the ledger and
claim titles were searched for Rochev, Tschakaloff, partial
theta, Hankel and ramps. The comparison included the library
theorem, the route above and the
[[research/g2_divergence/growth_ceiling_l984/_index|growth ceiling survey]].
This is a corpus comparison only.

## Standing

Proved at tier 0. The statement and determinant argument
come from working notes. A Fable 5.2 reader separate from the
card author checked the source argument, flagging the
leading coefficient and
height exposition and leaving the numerical margin and word
conversion unchecked. This reading preceded the present
derivation. Independence from the original writer is unknown.
The card author derived all steps of the proof, including the
rational bound for the margin.

**Dependency roles.** The proof derives the determinant
estimates directly. Rochev's theorem is a comparison only.
The tier 1 [[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30(ii)]]
identifies parity prefixes with binary residue classes in
the last application.

## How to verify

In the [proof](_proof.md) check the two different order
choices at one fixed shift, the unique cheapest permutation
for each coefficient, and the available indices for the
cyclotomic factors. The numerical comparison uses two
ten-term rational sums.

## Roadmap

A comparable bound for several points would need joint
control of the translated coefficients when distinct tails
occur in the same row.
