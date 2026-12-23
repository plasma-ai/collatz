---
name: theory/models_computation/L14478_mahler_counts_in_rational_bases
desc: |
  For reduced bases p/q between one and two with q at least three,
  a sixth moment lowers the exponent for counting generalized Z-numbers
  in translated intervals. The bounds also count distinct floors in a
  finite test. Near one the exponent can approach half the usual
  logarithmic exponent. Existence stays open.
tags: []
sources: []
id: L14478
statement: |
  Assume the published finite-place rational Subspace Theorem.
  Fix coprime integers 3<=q<p<2q and an integer 2<=m<p.
  Write beta=p/q, alpha=log_q p,
  theta=log_q beta and h=max(1,ceil(log_q X)). For all real A>=0,
  X>=1 and epsilon>0, the number of distinct floors of real xi>0
  in [A,A+X) with fractional part of xi beta^i below 1/q for every
  integer 0<=i<=ceil(2m h/(2m-alpha)) is O(X^(gamma+epsilon)).
  The same bound counts xi themselves if the test holds forever.
  For m=3 take gamma=theta log_2(20)/(6-alpha), at most
  theta log_2(20)/(6-log_3(5)) < theta. Alternatively for any integer
  2<=m<p let K=max{j>=0 integer : (beta-1) beta^j<1}, rho>1 the
  unique root of rho^K (rho-1)=m. Take gamma=m log_q rho/(2m-alpha).
  In this formula gamma/theta tends to 1/2 as beta decreases to 1
  with m=floor(ln(1/(beta-1))). Constants may depend on p,q,m and
  epsilon and are ineffective. [map: fractional parts of rational powers]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T04:45:19Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/L14478_mahler_counts_in_rational_bases

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14478_mahler_counts_in_rational_bases/_proof|_proof]]: Separate block sums at primes dividing the numerator and denominator.
Apply a sixth moment bound on the binary cube or a weighted word count
for bases approaching one.

***

**A logarithmic number of tests already bounds the number of
distinct starting floors with a smaller exponent than
$\log_q(p/q)$ for every reduced $1<p/q<2$ with $q\ge3$.**

## Statement

Fix coprime integers $3\le q<p<2q$ and an integer $2\le m<p$.
Write $\beta=p/q$,
$\alpha=\log_q p$, $\theta=\log_q\beta$ and
$h=\max(1,\lceil\log_q X\rceil)$. For real $A\ge0$ and $X\ge1$
count distinct $\lfloor\xi\rfloor$ for $\xi>0$ in $[A,A+X)$
satisfying
$$
 \{\xi\beta^i\}<1/q\qquad
 (0\le i\le\lceil 2mh/(2m-\alpha)\rceil).
$$
Under the finite-place rational Subspace Theorem the count is
$O_{p,q,m,\epsilon}(X^{\gamma+\epsilon})$ for every $\epsilon>0$.
The same estimate counts the real numbers themselves if the
condition holds at every nonnegative integer time. We have two
choices of exponent.

For $m=3$ take
$$
 \gamma=\theta\frac{\log_2 20}{6-\alpha}
 \le\theta\frac{\log_2 20}{6-\log_3 5}<\theta .
$$
For any integer $2\le m<p$ let $K$ be the largest nonnegative
integer with $(\beta-1)\beta^K<1$ and $\rho>1$ the unique
solution of $\rho^K(\rho-1)=m$. Then one can take
$$
 \gamma=\frac{m\log_q\rho}{2m-\alpha}.
$$
As $\beta\downarrow1$ through such bases, the second formula
with $m=\lfloor\ln(1/(\beta-1))\rfloor$ gives
$\gamma/\theta\to1/2$. The second formula need not
improve on $\theta$ for every choice of $m$.

## What it says

The bound is uniform in the location of the interval.
A block of digits has to pass both a real word constraint and
a congruence on the original integer. The congruence separates
the block sums in an even moment. For bases near one the zeros
after each one give a further saving.

## What it does not give

The constants are ineffective and depend on the base. There is
no lower bound or nonexistence conclusion. The sixth moment
argument needs $3<p$. It does not treat the classical base
$3/2$, where a difference of three can survive reduction
modulo the numerator.

## What was on file and what is new

[[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_1|Flatto, Lagarias and Pollington, Theorem 1.1]]
gives the exponent $\theta$ from the origin for the infinite test
at $s=0,t=1/q$. The comparison here is with that exponent.
[[theory/models_computation/L9570_negative_cycle_z_transfer/_index|L9570]]
and [[theory/g2_divergence/L10297_bounded_run_block_z_reductions/_index|L10297]]
connect particular bases to divergent Collatz paths.
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503]]
and [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504]]
count endpoints in bands. We adapt the simultaneous separation in
[[theory/spine_potential/L13533_joint_projection_half_floor/_proof|L13533, Section 1]]
to general coprime numerator and denominator and use the digit
sums of the real expansion.

**The search behind "new".** On 2026-12-23 the ledger, problem
and research pages, library entries and proposed additions were
checked for Z-numbers, Mahler, Flatto and ceiling maps. The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/z_number_bridge|bridge to stopped maps]]
concerns a different implication. This comparison is local.
There is no claim of priority for the counts or the cube
inequality.

## Standing

Proved at tier 0 under the stated input. Working notes supplied
the counting argument and the weighted spacing bound. An earlier
Fable reader checked the sixth moment and identified the missing
separation detail. A separate reader of the working notes reported
checking the spacing argument. That report does not identify the
model. Independence from the writers is unestablished. Neither
report concerns this version. The card author derived the proof,
including the exact finite horizon and the limit for arbitrary
bases approaching one.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as printed in Corvaja and Zannier (2005), page 741, gives the
finite set of exceptional subspaces in Section 2. It is used in
$b+1$ variables with $b$ fixed at infinity and the primes
dividing $pq$. The library checked the statement on the page
image and imports the proof. The corpus comparisons supply no
additional hypotheses.

## How to verify

In the [proof](_proof.md) check the last nonzero coefficient
of a hyperplane modulo $p^{2u}$, the unused digits at both
ends and the sixth moment inequality. The spacing estimate
uses the same separation with $m$ fixed before $X$ grows.

## Roadmap

The remaining question is whether the count can be bounded
independently of $X$ from the origin. One survivor would yield
infinitely many by multiplication by the base.
