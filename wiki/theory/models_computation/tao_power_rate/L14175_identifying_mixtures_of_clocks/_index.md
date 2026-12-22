---
name: theory/models_computation/tao_power_rate/L14175_identifying_mixtures_of_clocks
desc: |
  Distinct phases at one clock give mutually singular laws.
  A finite moment of 2^P/P identifies a countable mixture of
  clocks and phases. Two mixtures on disjoint clocks can agree
  even with finite moments of 2^P/P^sigma for every sigma > 1.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L14175
statement: |
  On positive integers take T(2n)=n, T(2n+1)=3n+2. Fix a
  positive integer y prime to three. For each visitor x let
  t be the first time T^t x=y, allowing t=0, and j the number
  of odd T^i x for 0<=i<t. Let mu_y be the weak limit as real
  X tends to infinity of the sum of unit atoms at x 3^j/(2^t y)
  over visitors through X, divided by X. Let lambda_y be mu_y
  divided by its positive mass. A clock charges relatively prime
  nonnegative integers a,b per even and odd departure respectively.
  Put P=b+a(log_2 3-1), [r]_P=r-P floor(r/P) and
  Omega_(y,P)(r)=(P ln 2)/(2^P-1) times the integral of
  2^([r+log_2 u]_P) against lambda_y(du). For each phase
  0<=z<P let F_(P,z) be the probability on (0,1] with
  distribution function c Omega_(y,P)(z-log_2 c)/Omega_(y,P)(z)
  for 0<c<=1. For a countably supported probability w on these
  pairs put M_w=sum_(P,z) w(P,z) F_(P,z) and
  I_sigma(w)=sum_(P,z) 2^P w(P,z)/P^sigma for real sigma.
  In (1) and (2) assume the finite-place rational Subspace Theorem.
  (1) At any fixed clock distinct phases give mutually singular
  laws F_(P,z).
  (2) If I_1(w)<infinity then M_w=M_(w') implies w=w' for every
  countably supported probability w' on the pairs.
  (3) There exist two countably supported probabilities w,w' on
  the pairs with disjoint sets of positive-weight periods such
  that M_w=M_(w') and both I_sigma(w) and I_sigma(w') are finite
  for every real sigma>1. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14158, L14174]
created: 2026-12-22T07:31:07Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14175_identifying_mixtures_of_clocks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14175_identifying_mixtures_of_clocks/_proof|_proof]]: Express each law by a progression of scales. Isolate each
scale and average over a proposed progression to recover its
weight. For sharpness use the Möbius function to cancel signed
progressions with relatively prime clock costs.

***

**A finite $2^P/P$ moment on one side identifies a countable
mixture of first-visit laws. The power of $P$ is sharp.**

## Statement

Use $T(2n)=n$, $T(2n+1)=3n+2$ on the positive integers.
Fix a positive integer $y$ prime to three. Let $t_y(x)$ be
the least $t\ge0$ with $T^tx=y$, with value $\infty$ on a miss.
For $t=t_y(x)<\infty$ let $j$ count the odd $T^ix$ for
$0\le i<t$ and put $D_x^{(y)}=x3^j/(2^t y)$. Use the weak limit
as real $X\to\infty$,
$$
 \frac1X\sum_{\substack{1\le x\le X\\ t_y(x)<\infty}}
     \delta_{D_x^{(y)}}\ \Longrightarrow\ \mu_y,\qquad
 d(y)=\mu_y(\mathbb R)>0,\qquad \lambda_y=\frac{\mu_y}{d(y)} .
$$
Here $\delta_u$ is a unit atom at $u$.

A clock charges relatively prime nonnegative integers $a,b$
for each even and odd departure respectively, up to the first
visit. Its date is $a(t-j)+bj$. Put
$$
 \theta=\log_2 3,\qquad P=b+a(\theta-1),\qquad
 [r]_P=r-P\lfloor r/P\rfloor .
$$
The period $P$ determines the clock. Use the profile
$$
 \Omega_{y,P}(r)=\frac{P\ln 2}{2^P-1}
          \int 2^{[r+\log_2 u]_P}\,d\lambda_y(u).
$$
For each phase $0\le z<P$ let $F_{P,z}$ be the probability
on $(0,1]$ given by
$$
 F_{P,z}((0,c])=c\,\frac{\Omega_{y,P}(z-\log_2 c)}
                            {\Omega_{y,P}(z)}
                  \quad(0<c\le1).
$$
For a countably supported probability $w$ on these pairs
write $w(P,z)$ for the mass of the pair and define
$$
 M_w=\sum_{P,z}w(P,z)F_{P,z},\qquad
 I_\sigma(w)=\sum_{P,z}\frac{2^P}{P^\sigma}w(P,z)
                    \quad(\sigma\in\mathbb R).
$$
In (1) and (2) assume the finite-place rational Subspace Theorem.

**(1)** At a fixed clock, if $z\ne z'$ then $F_{P,z}$ and
$F_{P,z'}$ are concentrated on disjoint Borel sets.

**(2)** If $I_1(w)<\infty$, then for every countably supported
probability $w'$ on the pairs, $M_w=M_{w'}$ implies $w=w'$.

**(3)** There exist two countably supported probabilities $w,w'$
on the pairs with $M_w=M_{w'}$ and
$$
 I_\sigma(w),\ I_\sigma(w')<\infty
                    \qquad\text{for every real }\sigma>1 .
$$
No clock has positive weight in both, even at different phases.

## What it says

By `conditional_start_law` in
`paper/parts/p04_backward_tree/conditional_starts.tex`,
$F_{P,z}$ is the limiting law of $x/X$ given a single
central date with limiting phase $z$.
We mix the laws after conditioning. Both $(0,1)$ and $(1,0)$
are allowed. In (2) the competitor needs no moment bound.
The proof even allows an arbitrary Borel probability as the
competitor. For the first probability it suffices to have
$\sum_{P\le R,z}2^P w(P,z)=o(R)$. In (3) the same pair
works for all $\sigma>1$. It can also be used at every
target prime to three.

## What it does not give

Different clocks can share a positive part of their laws at
phase zero. Part (2) uses the entire distribution of the
observation. It gives no rule to infer an unknown clock
from one observation.

## What was on file and what is new

L14158 distinguishes individual phases for the shortcut clock.
The accompanying paper's `conditional_identification` in
`paper/parts/p04_backward_tree/conditional_starts.tex` gives
linear independence for finite lists of distinct pairs $(P,z)$.
Here the test separates phases by mutual singularity and
gives a sharp moment bound for countable mixtures.

## Standing

Proved, tier 0. This is `theorem_phase_mixtures` in
`paper/parts/front_matter/introduction.tex`.
`Collatz.Paper.Mixture.PhaseMixtures` states the three parts
for a fixed target and countably supported mixtures. The
definition carries no formal proof. The [proof](_proof.md)
derives the scale decomposition and recovery of atom masses
as in `decode_phases` and `decode_weights` in
`paper/parts/p02_two_starts/clock_mixtures.tex`.
It gives a separate proof of (3) using integer shifts and
one average. The exponent written $\sigma$ here is $\alpha$
in the paper.

See `decode_target` for the classification at an unknown target
and `decode_odd_list` for finite mixtures at several odd targets.
See also `decode_one_sided` for the exact
integral test against unrestricted competitors, `decode_two_sided`
for the effect of a bound on both sides, and `decode_failure`
for equal mixtures on opposite sides of a fixed slope.
These refinements go beyond the formal statement here.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the atomless correction measure of positive mass and
the profile formula. For (1) and (2) the
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|proof of L14174]]
gives one Borel set testing every dilation. Its estimate for
two odd counts uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at $\infty,2,3$ with fixed independent forms
at each place and exponent $1/8$. The library checked the
statement against the print and imports the theorem without
verifying its proof. Part (3) uses only the scale decomposition
and a positive lower bound on the correction.

## How to verify

Check the sign of the phase and the cutoff in the geometric
sum. Average over a proposed progression even when its weight
is zero. Check which probability needs the summable bound.
In the construction recover the sign from the period alone
and fix the family of progressions before choosing an exponent.

## Roadmap

Singularity at one clock, identification and sharpness are proved.
