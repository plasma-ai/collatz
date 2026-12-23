---
name: theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths
desc: |
  A positive continuation of a smaller odd-return histogram
  approximates the original in total mass error and scaled
  maximum error. Its scaled cube sum measures the escaping
  component densities even in the presence of other cycles.
  The rate compares finite computations only.
tags: []
sources: []
id: L14365
statement: |
  On positive odd integers put g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x),
  G_j(x)=sum_(0<=i<j) g(S^i x), theta=log_2 3 and c=ln(4/3)/2.
  For each integer b>=1 put h=5b and F_b(z)=1 if S^a z!=z
  for every 1<=a<=h, zero otherwise. Let W_b(z) be F_b(z)
  times the sum of 1/y over S^h y=z with
  2^b<2^G_h(y) z/3^h<=2^(b+1).
  Let p_n(t) be the probability that n independent gaps of law
  Pr(g=a)=2^(-a), a>=1, sum to t, including the empty sum.
  For integer s>=1 put r_s(n)=p_n(floor(s+theta n)+1) for
  0<=n<=5s, zero elsewhere, R_s=sum_n r_s(n). Set
  K_(s,b) delta_x=sum_(j=0)^(5s) r_s(5s-j) F_b(S^j x) delta_(S^j x).
  Uniformly for integers 1<=m<=b/2, V=K_(b-m,b) W_m/R_m satisfies
  ||W_b-V||_1+sqrt(b)||W_b-V||_infinity+
  b abs(sum_z W_b(z)^3-sum_z V(z)^3) = O(m^(-1/2)).
  As b tends to infinity, b sum_z W_b(z)^3 tends to
  c^3 sum_E rho_E^3/(4 pi sqrt(3)), also when retaining only
  ordered triples of distinct starts in the cube expansion.
  Here E runs over escaping components under eventual meeting
  at possibly different times and rho_E is the natural density
  of E among odds. The limit is zero iff no positive orbit escapes.
  [map: positive odd return S]
status: proved
tier: 0
depends_on: [L13782, L13783, L13784]
created: 2026-12-23T00:44:00Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_proof|_proof]]: Select one total per terminal in the signed source expansion.
The return test keeps the retained sites distinct and permits
convolution at two widths. A sampled Gaussian gives the finite
error and the limiting cubic integral.

***

**The histogram at $5b$ odd returns admits a positive approximation
using only $2^m$ initial odd integers, for any $1\le m\le b/2$.**
At half width the total absolute error is $O(b^{-1/2})$.
The scaled sum of cubes detects escape even if additional cycles exist.

## Statement

On positive odd integers put
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)/2^{g(x)},\qquad
 G_j(x)=\sum_{0\le i<j}g(S^ix).
$$
Write $\theta=\log_2 3$, $q=2-\theta$ and $c=\ln(4/3)/2$.
For integer $b\ge1$ put $h=5b$ and let $F_b(z)$ indicate that
$S^a z\ne z$ for $1\le a\le h$. Define the histogram
$$
 W_b(z)=F_b(z)\!
        \sum_{\substack{S^h y=z\\2^b<2^{G_h(y)}z/3^h\le 2^{b+1}}}
        \frac1y .                                                \tag{1}
$$
The window concerns the corrected size $2^{G_h(y)}z/3^h$.
It implies $y\le 2^{b+1}$. For fixed $z$ it selects exactly one
possible integer total, $\lfloor b+\theta h-\log_2 z\rfloor+1$.
Thus the cube expansion counts ordered triples arriving at the
same terminal with the same odd count and the same total number
of halvings, weighted by the product of the three reciprocals.

Let $p_n(t)$ be the law of the sum of $n$ independent gaps with
masses $2^{-a}$ at integers $a\ge1$. Thus $p_0$ is the point
mass at zero and $p_n(t)=2^{-t}\binom{t-1}{n-1}$ for $t\ge n\ge1$,
zero for $t<n$. For an integer $s\ge1$ put
$$
 r_s(n)=p_n(\lfloor s+\theta n\rfloor+1)\quad(0\le n\le5s),
 \qquad R_s=\sum_n r_s(n),
$$
extending $r_s$ by zero. For $s\le b$ define the positive linear
operator on point masses by
$$
 K_{s,b}\delta_x=\sum_{j=0}^{5s} r_s(5s-j) F_b(S^j x)\delta_{S^j x}.
$$
Write $\|u\|_{*,b}=\|u\|_1+\sqrt b\|u\|_\infty$.

**Finite comparison.** Uniformly for integers $1\le m\le b/2$,
put $\ell=b-m$ and $V=K_{\ell,b}W_m/R_m$. Then
$$
 \|W_b-V\|_{*,b}+b\left|\sum_z W_b(z)^3-\sum_z V(z)^3\right|
 \ll m^{-1/2}.                                                  \tag{2}
$$
The second run uses $5\ell$ returns. Its filter still checks
the next $5b$ returns at each terminal. The first run uses its
own $5m$ filter.

**Limit.** Group orbits tending to infinity into components
$E$ by eventual meeting, allowing different times. Write $\rho_E$
for the natural density of $E$ among odd integers. Then
$$
        \lim_{b\to\infty} b\sum_z W_b(z)^3
          =\frac{c^3}{4\pi\sqrt3}\sum_E\rho_E^3.                 \tag{3}
$$
The same limit holds with only triples of distinct starts in
(1)'s cube expansion. It is zero exactly when no positive orbit
escapes. By (2) the statistic formed from $V$ has this limit for
every permitted choice $m=m(b)\to\infty$.

## What it says

Compute (1) first at width $m$, using only the $2^m$ odd starts
up to $2^{m+1}$. Continue each retained endpoint for $5\ell$
steps, testing the full filter along the continuation. All
weights are rational. The kernel argument is $s$ plus the binary
length of $3^n$. At $m=\lfloor b/2\rfloor$ the error in the scaled
cube sum is $O(b^{-1/2})$.

## What it does not give

There is no rate here for (3). The filter can retain starts that
later reach one. For instance $193,195,199$ contribute a distinct
triple at $b=7$ and reach one eight returns after their common
terminal. The [proof](_proof.md) gives the gap lists. A vanishing
limit would leave additional cycles to be addressed separately.

## Comparison

[[theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_index|L13800]]
counts first passages at a prescribed odd return.
[[theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram/_index|L14079]]
sorts endpoint probabilities at a common shortcut date and
[[theory/models_computation/tao_power_rate/L14082_one_histogram_for_repetitions_and_meetings/_index|L14082]]
uses a clipped power at such a date.
[[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_index|L14192]]
continues exit labels between height cutoffs. Here a moving size
window fixes the halving count per terminal at fixed odd depth.
The final return test allows two shorter kernels to compose
without losing any retained site.

## Standing

Author-recorded at tier 0. The result combines working arguments
on odd-return triples and the division of the clock into two
parts. Two Astra readers separate from the writers and the card
author checked the finite comparison and the limiting argument.
The card author derived the selected source estimate, the kernel
comparison and the component limit from the inputs below.
The readings confer no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_index|L13783]]
supplies the signed decomposition, the shell bound and the
invariant density formula in Sections 1 to 3 of its proof.
[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|L13784]]
supplies the third absolute source moment in (4) of its proof.
The argument for (5) there is applied below to distinct paths.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at zero prescribed digits gives positivity for each escaping
component. These inputs are used at tier 0 without rederiving
the underlying density and mixing estimates.

## How to verify

Check the half-open endpoints in (1), the subtraction of the
actual halving count at a source atom and the two adjacent
probability ratios. In (2) check the intermediate filter and the
mass $1/q$ of the continuous kernel. For (3) first compare two
fixed sources that eventually meet, then sum by absolute
convergence. No numerical approximation is needed.

## Roadmap

A subsequence on which the positive approximation has vanishing
scaled cube sum, with $m\to\infty$, would exclude escape. Neither
the finite comparison nor the limit supplies such a subsequence.
