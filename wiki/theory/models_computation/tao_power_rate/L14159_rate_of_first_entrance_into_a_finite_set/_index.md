---
name: theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set
desc: |
  A series in the distances of multiples of log_2 3 to the
  integers gives the order of the uniform error for first
  entrance into an interval. The upper bound holds for any
  finite target of the same or smaller size. The lower bound
  uses growing intervals.
tags: []
sources: []
id: L14159
statement: |
  Use T(2x)=x and T(2x+1)=3x+2 on the positive integers. For
  each finite set F of positive integers let Lambda_F(x) be
  the first T^t x in F at an integer time t>=0, or none if
  there is no visit. Write mu_F(X) for its law on uniform
  integers in [1,X] for real X>=2, and varpi_F for its limit
  in total variation as X tends to infinity, as in L14130.
  Use d_TV equal to half the sum of absolute mass differences
  on F union {none}. For integer R>=1 and real h>=1 put
  F_R={1,...,R}, alpha_(R,h)=mu_(F_R)(R 2^h), pi_R=varpi_(F_R)
  and Delta(h)=sup_(R>=1) d_TV(alpha_(R,h),pi_R). Write
  theta=log_2 3, gamma=1-theta/2, ||u||=min_(m in Z)|u-m| and
  D(h)=(sum_(k>=1) exp(-pi^2 h ||k theta||^2/gamma^3)/k^2)^(1/2).
  The sum over positive integers converges and D(h)>0.
  There are absolute c,C>0 such that for every real h>=1,
  c D(h)<=liminf_(R->infinity) d_TV(alpha_(R,h),pi_R)
  <=Delta(h)<=C D(h), with R ranging over positive integers.
  For every such R,h and every F with |F|<=R,
  d_TV(mu_F(R 2^h),varpi_F)<=C D(h). For every real tau>=1,
  (there exists C_tau>0 such that Delta(h)<=C_tau h^(-1/(2 tau))
  for all real h>=1) if and only if inf_(k>=1) k^tau ||k theta||>0
  over positive integers k. There are absolute c',C'>0 such that
  c' h^(-1/2)<=Delta(h)<=C' h^(-25/206) for all real h>=1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14130]
created: 2026-12-22T05:53:30Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_proof|_proof]]: Average the first site law over two changes of height.
Renewal gives a bound in terms of rotation frequencies.
Combine harmonic powers of the limiting walk in one
bounded test to recover the same order from below.

***

**Rational approximations to $\log_2 3$ determine the rate at
which the first entrance law approaches its limit uniformly
over interval cutoffs.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers. For
each finite set $F$ of positive integers take the first site
$\Lambda_F(x)=T^t x$ in $F$, allowing integer times $t\ge0$.
Write $\Lambda_F(x)=\mathrm{none}$ if the orbit misses $F$.
For real $X\ge2$ let $\mu_F(X)$ be its law on a uniform
start in $\{1,\ldots,\lfloor X\rfloor\}$. Let $\varpi_F$ be
the limit of this law as $X\to\infty$ through the reals. Use
total variation distance $d_{\rm TV}$, half the sum of the
absolute mass differences on $F\cup\{\mathrm{none}\}$.

For positive integers $R$ and real $h\ge1$ put
$$
 F_R=\{1,\ldots,R\},\qquad \alpha_{R,h}=\mu_{F_R}(R2^h),
 \qquad \pi_R=\varpi_{F_R}=\lim_{t\to\infty}\alpha_{R,t}.
$$
Write $\theta=\log_2 3$, $\gamma=1-\theta/2$ and
$\|u\|=\min_{m\in\mathbb Z}|u-m|$. Define
$$
 \Delta(h)=\sup_{R\ge1}d_{\rm TV}(\alpha_{R,h},\pi_R),\qquad
 D(h)=\left(\sum_{k\ge1}
   \frac{\exp(-\pi^2 h\|k\theta\|^2/\gamma^3)}{k^2}\right)^{1/2}.
$$
The series over positive integers converges and $D(h)>0$.
There are absolute constants $c,C>0$ such that for every
real $h\ge1$, with $R$ ranging over positive integers,
$$
 cD(h)\le\liminf_{R\to\infty}d_{\rm TV}(\alpha_{R,h},\pi_R)
       \le\Delta(h)\le C D(h).
$$
For all such $R,h$ and every finite $F$ of size at most $R$,
with the same $C$,
$$
 d_{\rm TV}\bigl(\mu_F(R2^h),\varpi_F\bigr)\le C D(h).
$$

For every real $\tau\ge1$,
$$
 \Delta(h)\ll_\tau h^{-1/(2\tau)}\quad(h\ge1)
 \quad\Longleftrightarrow\quad
 \inf_{k\in\mathbb Z_{\ge1}}k^\tau\|k\theta\|>0.
$$
In particular, with absolute implied constants,
$$
 h^{-1/2}\ll\Delta(h)\ll h^{-25/206}\qquad(h\ge1).
$$

## What it says

The gap $h$ is the binary logarithm of the ratio of the
sampling endpoint to $R$. In the upper estimate only the
number of targets matters. They may all lie above the sample.
For the empty set both laws put mass one at $\mathrm{none}$.

## What it does not give

The lower estimate takes $R$ to infinity at fixed $h$ for
intervals. It gives no matching lower bound at any fixed
cutoff. In particular it gives no lower rate for the error
in the density of visitors to one.

## What was on file and what is new

The ledger entries for first targets and defects include the
convergence criterion with dyadic quotas in L13806 and the
joint arrival estimates in L13807 and L14114. L14130 gives the
limit for each fixed finite set. Here the error for the whole
site law has a uniform upper bound and intervals attain its
order as the cutoff grows.

## Standing

Proved, tier 0. This is `theorem_entrance_rate` and the power
criterion following it in `paper/parts/front_matter/introduction.tex`.
The [proof](_proof.md) derives the bounds and equivalence from
the accompanying paper's renewal and residue estimates. The
definitions `Collatz.Paper.Entrance.EntranceRate` and
`Collatz.Paper.Entrance.PowerCriterion` state the propositions
only.

**Dependency roles.** The finite-set part of
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
supplies the probability limits $\varpi_F$, including misses.
The estimate modulo three gives one step of averaging with
an error uniform in the locations of the targets. Renewal
controls both this average and tests on the limiting walk.
The two-logarithm bound `lem_irrationality_log3_2` is used
only for the exponent $25/206$.

## How to verify

Check the delay in the comparison modulo three against the
gap $h$, and the coefficient of $h\|k\theta\|^2$ before
squaring the Fourier weights. In the lower bound check the
order of the limits and the loss from truncating the test.
For the numerical power check the nearest integer to
$k\theta$ against the denominator in the two-logarithm bound.

## Roadmap

The two bounds, the power criterion and the explicit exponents are proved.
