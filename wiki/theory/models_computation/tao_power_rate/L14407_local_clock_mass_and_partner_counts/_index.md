---
name: theory/models_computation/tao_power_rate/L14407_local_clock_mass_and_partner_counts
desc: |
  The phase mass near a sampled tilted minimum has a Maxwell
  limit. At the corresponding pool size the count of partners
  has a mixed Poisson limit, with a separate atom for starts
  reaching one in the shared-site test. For partners sharing
  a left site a covariance formula gives the exact condition
  on deterministic weights for mean square convergence.
tags: []
sources:
  - "Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem."
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)."
id: L14407
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2 and 3. On positive integers take T(2u)=u, T(2u+1)=3u+2.
  Write c=log_2 3, theta=1/c, gamma=1-c/2, beta=gamma^(3/2)/c,
  b=r sqrt(log_2(1/r)), 0<r<1/4. Let h(x) be the earliest date
  minimizing 2^(t/128) T^t x for integers t>=0, P(x)=T^(h(x)) x.
  For uniform x through X let mu_v be the weak limit on P(x)=v
  of the unnormalized law of log_3 x-theta h(x) mod one, of
  mass pi_v. For each fixed v with pi_v>0 draw U from mu_v/pi_v.
  As r decreases to zero, mu_v(B(U,r))/b for open circular balls
  converges in law and all positive integer moments to Y of
  density beta^3 y^2 exp(-beta^2 y^2/4)/(2 sqrt(pi)) on y>0.
  For n uniform through X compare x_i=5^i n, 1<=i<=M, separately
  with x_0=n at dates 0 through floor(5 log_2 X). Count i with
  dist(theta(D_i-a)-i log_3 5,Z)<r for a fixed integer a, using
  either (i) all partners with D_i the difference of earliest
  tilted minimum dates on the lists, or (ii) pairs with a
  common value and least common value greater than one, with
  D_i the difference of first dates at that value. Subtract
  the reference date from the partner date in both cases.
  First let X tend to infinity at fixed r,M, then let r decrease
  to zero with M b tending to lambda in (0,infinity).
  At a=0 in (i), also given any fixed supported reference head,
  the count tends in law to Poisson(lambda Y) mixed over Y.
  In (ii) this law has weight p, the natural density missing one,
  with remaining weight 1-p at zero. In both tests the count at
  a!=0 tends in probability to zero and at a=0 the chance
  of counting a different head tends to zero. At a=0 when M b
  tends to zero or infinity the chance of any match tends to zero
  or respectively to 1 in (i) and p in (ii). At any one positive
  finite lambda the limiting chance in (ii) at a=0 vanishes iff
  every start hits one.
  Separately fix epsilon>0 and let integers L tend to infinity.
  Use one uniform integer z in [Z,2Z), Z=2^floor(epsilon L).
  For L-floor(L^(3/5))<=i<=L put
  y_i=6(2^(39+3i) 3^(2L+2-2i) z-241)+1 and R=(3c+epsilon)L.
  For each fixed bounded real f invariant under T except at
  finitely many sites, with ordinary mean rho and variance V,
  uniformly over deterministic probability weights w_i,
  E_z (sum_i w_i f(y_i)-rho)^2 equals
  V sum_(i,j) w_i w_j erfc(sqrt(gamma/R) |i-j|)+o(1).
  For V>0 this tends to zero iff the greatest weight of any
  interval of length sqrt(R) tends to zero. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L14031, L14125, L14131, L14135, L14137, L14200, L14216]
created: 2026-12-23T03:00:12Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14407_local_clock_mass_and_partner_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14407_local_clock_mass_and_partner_counts/_proof|_proof]]: Compare two first entrance clocks on one real argument,
then integrate their coincidence probability over the span
of the prescribed delays. Two stops on the integer inverse
walk transfer shrinking balls. Truncation in probability
permits all heads in the partner counts.

***

**A window of radius $r$ on the clock phase needs a pool
of order $1/(r\sqrt{\log_2(1/r)})$ to give a nondegenerate
chance of a match at a fixed supported head.**

## Statement

Assume the finite-place rational Subspace Theorem at
$\infty,2,3$. Use $T(2u)=u$, $T(2u+1)=3u+2$ on the positive
integers. Set
$$
 c=\log_2 3,\qquad \theta=1/c,\qquad \gamma=1-c/2,\qquad
 \beta=\gamma^{3/2}/c,\qquad b=r\sqrt{\log_2(1/r)}
$$
for $0<r<1/4$. Write $\|s\|$ for distance to the nearest integer.

**Local law.** Let $h(x)$ be the first minimizing date of
$2^{t/128}T^t x$ over integers $t\ge0$, and call $P(x)=T^{h(x)}x$
the head. Let $\mu_v$ be the weak limit, for uniform positive
integers $x\le X$ as $X\to\infty$, of the law of
$\log_3 x-\theta h(x)\bmod1$ restricted to $P(x)=v$.
Keep its full limiting mass $\pi_v$. For each fixed $v$
with $\pi_v>0$ draw $U$ from $\mu_v/\pi_v$. For the open
circular ball $B(U,r)$, as $r\downarrow0$,
$$
 \frac{\mu_v(B(U,r))}{b}\ \Longrightarrow\ Y,\qquad
 f_Y(y)=\frac{\beta^3 y^2}{2\sqrt\pi}
               \exp(-\beta^2 y^2/4)\quad(y>0).                 \tag{1}
$$
All positive integer moments converge as well.

**Partner counts.** Draw a uniform positive integer $n\le X$.
List the paths from $x_i=5^i n$ for $0\le i\le M$ at the
integer dates from zero through $\lfloor5\log_2 X\rfloor$.
For a fixed integer $a$ count indices $1\le i\le M$ satisfying
$$
                \|\theta(D_i-a)-i\log_3 5\|<r.                \tag{2}
$$
Use two separate rules for the dates. In both rules subtract
the date on list zero from that on list $i$.

1. Use the earliest tilted minimum dates on the finite lists.
   Include every pair in the test.
2. Take the least value shared by lists zero and $i$, separately
   for each $i$. Skip disjoint lists and pairs sharing one.
   Use the first dates at that least value.

Take $X\to\infty$ first at fixed $M,r$, then $r\downarrow0$
with $Mb\to\lambda\in(0,\infty)$. Write $p$ for the natural
density of starts never visiting one. Write $Q_\lambda$ for
the law of a variable that given $Y$ is Poisson of mean
$\lambda Y$. At $a=0$ the respective count laws tend to
$$
                  Q_\lambda,\qquad (1-p)\delta_0+pQ_\lambda.   \tag{3}
$$
The first limit holds also given any fixed supported reference
head. In both rules the probability of counting any partner
with a different head tends to zero. For any fixed $a\ne0$
both counts tend in probability to zero.

At $a=0$ the limiting chances of any match are both zero if
$Mb\to0$, and respectively $1,p$ if $Mb\to\infty$, in the same
order of limits. For any one positive finite $\lambda$ the chance
in the second rule tends to $p(1-\mathbb E e^{-\lambda Y})$.
It vanishes exactly when every positive start hits one.

**Weighted averages on a different list.** Fix $\epsilon>0$.
As positive integers $L\to\infty$, use one uniform integer
$z\in[Z,2Z)$, $Z=2^{\lfloor\epsilon L\rfloor}$. Put
$$
 \begin{aligned}
 W&=\lfloor L^{3/5}\rfloor,\qquad R=(3c+\epsilon)L,\\
 y_i&=6(2^{39+3i}3^{2L+2-2i}z-241)+1\qquad(L-W\le i\le L).
 \end{aligned}
$$
For each fixed bounded real $f$ satisfying $f(Tx)=f(x)$
outside a finite set, write $\rho,V$ for its limiting mean
and variance on uniform integers $1,\ldots,N$ as $N\to\infty$.
Uniformly over deterministic probability weights on the indices,
$$
 \mathbb E_z\left(\sum_i w_i f(y_i)-\rho\right)^2
 =V\sum_{i,j} w_iw_j
       \operatorname{erfc}\left(\sqrt{\gamma/R}\,|i-j|\right)+o(1). \tag{4}
$$
Here $\operatorname{erfc}(x)=(2/\sqrt\pi)\int_x^\infty e^{-t^2}\,dt$.
If $V>0$, the left side tends to zero exactly when the largest
weight of an interval of length $\sqrt R$ tends to zero.

## What it says

The mass in (1) uses the radius of the window. Only the law
sampling its center is normalized. A partner on another head
can affect a mean even if seeing one is unlikely. The counts
in (3) need no test for equality of heads. The second count
uses no tilted minimum in its definition. In (4) the same
two-path probability that enters the moments of (1) determines
which concentrations of weight prevent averaging.

## What it does not give

There is no limit here for $M$ growing with $X$, no convergence
of moments for the unrestricted counts and no upper bound
forcing $p=0$. Formula (4) uses weights chosen independently
of the observations, a fixed bounded mark and the stated width.

## What was on file and what is new

The comparison of clock selection, common visits and weighted
marks uses the claims on tilted minima and the two-start
estimates in the accompanying paper. L14200 optimizes output
entropy with a finite pool at each stage. It supplies the
independent limiting phases but leaves the local mass scale
undetermined. Here (1) gives that distribution and (3) counts
matches at its reciprocal scale. L14216 proves averaging on
fixed relative subintervals for uniform weights. Formula (4)
retains the covariance at distances of order $\sqrt R$ and
tests all deterministic weights. This comparison concerns the
corpus only.

## Standing

Proved at tier 0 on the stated input, recorded by Plasma AI.
The results come from arguments on local clock mass, separate
partner tests and deterministic averages. Separate Astra
readers examined the local law and partner counts. A separate
Astra reading checked the weighted formula at this width.
These readings were independent of the card author. The
[[theory/models_computation/tao_power_rate/L14407_local_clock_mass_and_partner_counts/_proof|proof]]
derives the clock comparison, the transfer to shrinking balls,
the moments and both applications using the following results
and the paper estimates without rederiving their proofs.
No independent verification record is filed.

**Dependency roles.** The following claims are used at tier 0.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the head masses and invariant densities.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
counts strict arrivals in classes modulo three.
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031, proof §1]]
provides the integer walk, its duration rows and the martingale
before the ternary limit.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
bounds first times on hits of a fixed finite set.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
controls displacement errors in both samples.
[[theory/models_computation/tao_power_rate/L14200_selecting_partners_by_clock_differences/_index|L14200, proof §§1 and 2]]
gives independent phases for the finite list and time to reach
fixed downstream sites.
[[theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/_index|L14216]]
gives the exact right prefixes with a common left site.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
removes a power-of-three progression for each pair.
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]]
gives the law of a bounded mark and its completed labels.

The [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in Evertse and Ferretti (1.1)]]
enters the frequency separation for the restart, the independent
phase law and the separated scales estimate. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|form on p. 741 of Corvaja and Zannier]]
enters the progression comparison. Both use fixed systems over
$\mathbb Q$ at $\infty,2,3$. The library checked the statements
against the print and takes the theorem without proof.

## How to verify

Check the mass of odd cuts away from the initial head. In the
restart keep the same real point for the two clocks. Check
the order of the two cutoffs on duration and the order of the
two sampling limits. For (4) compare the progression only two
indices at a time. No finite computation is required.

## Roadmap

It remains open whether the chance of a match in the
second rule of (2) at zero shift vanishes at even one positive
finite $\lambda$. Such an estimate would exclude both escape
and additional cycles.
