---
name: theory/g2_divergence/L14543_duration_near_the_centered_arc_threshold
desc: |
  For q<p<q^2 a normalized distance to the nearest integer
  exceeds the Thue-Morse threshold by a shrinking power
  margin within logarithmic time. Below the threshold even
  intervals of length N^beta need a squared logarithmic
  count for fixed beta below one. No fixed excess follows.
tags: []
sources: []
id: L14543
statement: |
  Fix coprime integers 2<=q<p<q^2. Put rho=p/q, s=q/p,
  g=ln rho, w=ln(q^2/p), t_j the binary digit sum of j
  modulo two, H=(1-s) sum_(j>=1) t_j s^(j-1). For nonzero
  real eta let A_i=p times the distance of eta rho^i to
  the nearest integer, i>=0. For each tau>3g/w there is
  C=C(p,q,tau) such that if |eta|>=1 and N>C(1+ln|eta|)
  then max_(0<=i<N) A_i>H+N^(-tau). There is B=B(p,q,tau)
  such that for each fixed eta and all large n some
  n<=i<Bn has A_i>H+n^(-tau).
  For fixed eta and 0<=beta<1, covering the dates i<N with
  A_i>a by intervals of length N^beta needs at least a
  positive constant times (ln N)^2 intervals for fixed a<H,
  and a positive constant times (ln N)^2/ln ln N for
  a=H-exp(-(ln N)^d), fixed d>0, for all sufficiently large N.
  The constants may depend on all fixed parameters.
  At p/q=9/8 let a positive integer x have N consecutive
  shortcut parity blocks starting at date zero, each 110
  (label 0) or 101 (label 1), with one for odd. For every
  tau>3g/w, if N>C_tau(1+ln x), then for some 1<=i<N/2
  the sum of (1-s)s^(j-1) over 1<=j<N-i with labels at
  i and i+j different exceeds H+N^(-tau). This holds even
  counting only j<=ceil((tau+1) ln N/g). Times and lengths
  n,N are positive integers. [map: rational powers and shortcut T]
status: proved
tier: 0
depends_on: [L13753, L14404]
created: 2026-12-24T05:46:32Z
updated: 2026-12-24T07:24:58Z
---

# theory/g2_divergence/L14543_duration_near_the_centered_arc_threshold

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14543_duration_near_the_centered_arc_threshold/_proof|_proof]]: Align the defects of one lag difference on two rounded
grids. Bound the initial periodic pieces jointly, then use
a finite Hankel determinant test on the remaining blocks.
Below the threshold count covering intervals on disjoint
geometric windows.

***

**A logarithmic observation time forces a shrinking positive
excess above the Thue-Morse threshold. Below the threshold,
many separated intervals contain exceedances.**

## Statement

Fix coprime integers $2\le q<p<q^2$. Put
$$
 \rho=p/q,\qquad s=q/p,\qquad g=\ln\rho,\qquad
 l=\ln q,\qquad w=l-g .
$$
Let $t_j$ be the binary digit sum of $j$ modulo two. Put
$$
 H=(1-s)\sum_{j\ge1}t_j s^{j-1},\qquad m_0=1-2sH .
$$
For real $\eta\ne0$ let $A_i=p\|\eta\rho^i\|$ at integers
$i\ge0$, where the norm denotes distance to the nearest integer.
Take $n,N$ positive integers.

**Duration.** For every $\tau>3g/w$ there is $C=C(p,q,\tau)$
such that for $|\eta|\ge1$ and $N>C(1+\ln|\eta|)$,
$$
                 \max_{0\le i<N} A_i> H+N^{-\tau}.            \tag{1}
$$
There is $B=B(p,q,\tau)>1$ such that for each fixed $\eta\ne0$
and every sufficiently large $n$ some $n\le i<Bn$ has
$A_i>H+n^{-\tau}$.

**Covering.** Fix $\eta\ne0$ and $0\le\beta<1$. Let $K_N(a)$
be the least number of real intervals of length $N^\beta$
covering all $0\le i<N$ with $A_i>a$. For all sufficiently
large $N$,
$$
 \begin{aligned}
 K_N(a)&\gg(\ln N)^2 &&\text{for fixed }a<H,\\
 K_N\big(H-\exp(-(\ln N)^d)\big)&\gg
    \frac{(\ln N)^2}{\ln\ln N} &&\text{for fixed }d>0 .
 \end{aligned}                                                \tag{2}
$$
The implied constants can depend on all fixed parameters.

**Three-step words.** Take $p/q=9/8$. Use $T(2u)=u$,
$T(2u+1)=3u+2$ on positive integers. Suppose the first $3N$
departure parities from $x$ form $N$ consecutive blocks, each
$110$ or $101$, with one for odd. Give these blocks labels zero
and one respectively, writing $e_i$ for the label at block $i$
starting with $i=0$. For each $\tau>3g/w$ there is $C_\tau$
such that if $N>C_\tau(1+\ln x)$, some $1\le i<N/2$ satisfies
$$
 (1-s)\sum_{j=1}^{N-1-i}s^{j-1}
                \mathbf 1_{\{e_{i+j}\ne e_i\}}>H+N^{-\tau}.   \tag{3}
$$
This holds even restricting to $j\le\lceil(\tau+1)\ln N/g\rceil$.

## What it says

The example $\eta=q^{N-1}$ gives $N$ zero distances, so the
logarithmic order in (1) is necessary. In (2) a long cluster
of nearby dates may count just once. In (3) one can check
the disagreement from a logarithmic number of future blocks
without specifying any infinite continuation.

## What it does not give

There is no fixed positive margin above $H$ here. At $9/8$,
[[theory/g2_divergence/L10265_ordinary_rational_power_bridge/_index|L10265]]
equates the exclusion in
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]]
with a strict exit above normalized radius one for every
nonzero real start. Since $H<1$, this remains open.

## What was on file and what is new

[[../library/dubickas_2006_distance_rational_power_nearest_integer/_index|Dubickas (2006), Theorem 3]]
gives $\limsup_i A_i\ge H$. At $9/8$ the unscaled threshold is
$H/9=B_D$. For that base
[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|L13722(d)]]
gives a larger margin infinitely often.
[[theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/_index|L13746(b)]]
and L13753(a3) give bounds on waiting time, the latter in a
window of ratio $\exp(O(\log^*\log n))$. Here the ratio is
fixed and the margin is positive for every such window.
L14404 reports a logarithmic bound at equality for $9/8$ from
rStation preprint 409. That comparison is secondhand.
L14404 itself gives the sharp leading coefficient below $H$
for boundedly many exceptions and all coprime $p>q\ge2$.
Here (2) allows the number and lengths of intervals to grow.

[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|L13719(a)]]
counts intervals covering rounding defects at $3/2$ or even
dates of shortcut paths. A rounding defect need not give an
exceedance near $H$. The separate roundings in
[[theory/g2_divergence/L14385_even_runs_and_sums_of_even_dates/_proof|L14385, proof §§4 and 5]]
motivate the grid argument for signed defects below. The
propagation of equal integer sums follows Rahil Banthia,
*How fast can one Collatz orbit grow?*, §§2–4, as in
[[theory/g2_divergence/L13809_interruptions_of_periodic_parity/_index|L13809]].
[[theory/models_computation/L14499_coupled_mahler_count/_index|L14499]]
and [[theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases/_index|L14517]]
bound counts of integer parts passing one-sided tests on
translated intervals. The individual bounds here give no
improvement to those counts.

**The search behind "new".** The comparison covered theory
titles and related proofs for centered arcs, Dubickas bounds,
Mahler counts, Hankel determinants and interruptions of periodic
parity, and the held text of Dubickas. There was no wider
literature search.

## Standing

Author-recorded at tier 0. The argument comes from working
notes on rational powers. A separate reader checked both bounds
and the finite application. Independence from the writers and
the card author is unverified. The [proof](_proof.md) uses
only the elementary parts of two tier 0 inputs.

**Dependency roles.**
[[theory/g2_divergence/L14404_sharp_duration_in_a_centered_arc/_proof|L14404, proof §§1 to 3]]
gives the Thue-Morse sign inequality, rounding identity and
finite pairing argument.
[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753(a1)]]
excludes the sampled signed recurrence by four finite
determinant inequalities.

## How to verify

Check that each shift of the rounded grid is common to all
rows. Check the final observation in the sign comparison and
the loss of at most one final letter per level. Verify the
four strict inequalities with the actual sampled height. In
the covering argument keep the original intervals when
enlarging the exceptional set.

## Roadmap

For a fixed block length the row bound in the first determinant
inequality grows with the number of observations. A bound on
the duration of the sampled recurrence at fixed block length
and arbitrary signs would address this obstacle. Even a fixed
small margin would leave the larger radius in L9960 open.
