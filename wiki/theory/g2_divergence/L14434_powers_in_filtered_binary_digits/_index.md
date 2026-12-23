---
name: theory/g2_divergence/L14434_powers_in_filtered_binary_digits
desc: |
  In the two-block interval at 9/8, take any nonzero signed
  filter with coefficients of magnitude at most eight. Beyond
  a length threshold depending on its width, any decomposition
  of its output into a fixed number of word powers needs linear
  total base length. The threshold leaves full width untreated.
tags: []
sources: []
id: L14434
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2 and 3. Fix an integer R>=1 and a real epsilon>0. There exist
  delta>0 and k_0>=1 such that the following holds for all integers
  k>=k_0. Put lambda=9/8, L_k=1+(64/9)^k/72 and
  U_k=8^k/(64(lambda^k-1)). Start from any integer L_k<X<U_k,
  put X_0=X, X_(i+1)=X_i+floor(X_i/8) and require w_i=X_i mod 8
  in {0,1} for 0<=i<2k-1. For integers 0<=h<k and 1<=n<=2k-1-h
  with n ln 8 >= k ln(64/9)+h ln(lambda)+epsilon k take any
  nonzero integer vector b in [-8,8]^(h+1). Put d_i=sum_(j=0..h)
  b_j w_(i+j) for 0<=i<n. If d_0 ... d_(n-1) is the concatenation
  of V_1^a_1,...,V_s^a_s with 1<=s<=R, nonempty integer words
  V_i and positive integer exponents a_i, then the sum of the
  lengths of the V_i is at least delta k. [map: X -> X+floor(X/8)]
status: proved
tier: 0
depends_on: [L13773]
created: 2026-12-23T03:05:31Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14434_powers_in_filtered_binary_digits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14434_powers_in_filtered_binary_digits/_proof|_proof]]: Growth at the terminal site excludes fixed points on long
powers. Group terms at comparable cumulative lengths and
apply the rational Subspace Theorem. The valuation at three
rules out a relation involving any positive limiting length.

***

**For binary digits from an integer in the two-block interval,
any nonzero signed filter in the coefficient box with width at
most $(1-\eta)k$ for fixed $0<\eta<1$ needs linear total base
length to describe its first $k$ outputs by a fixed number of
word powers.**

## Statement

Assume the finite-place rational Subspace Theorem at $\infty,2,3$.
Fix an integer $R\ge1$ and a real $\epsilon>0$. For an integer
$k\ge1$ put
$$
 \lambda=9/8,\qquad L_k=1+(64/9)^k/72,\qquad
 U_k=\frac{8^k}{64(\lambda^k-1)} .
$$
Take any integer $L_k<X<U_k$. Starting at $X_0=X$, set
$X_{i+1}=X_i+\lfloor X_i/8\rfloor$ and require
$w_i=X_i\bmod 8\in\{0,1\}$ for $0\le i<2k-1$.

For integers $0\le h<k$ and $1\le n\le 2k-1-h$ suppose
$$
 n\ln 8\ \ge\ k\ln(64/9)+h\ln\lambda+\epsilon k .             \tag{1}
$$
Choose any nonzero filter $b\in\{-8,\ldots,8\}^{h+1}$ of width
$h+1$ and form the output
$$
 d_i=\sum_{j=0}^h b_j w_{i+j}\qquad(0\le i<n).
$$
Suppose the output word is $V_1^{a_1}\cdots V_s^{a_s}$ with
$1\le s\le R$, nonempty words $V_i$ over the integers and positive
integer exponents $a_i$. Count the base once per piece, including
each occurrence of a base used in several pieces.

There are $\delta>0$ and $k_0\ge1$ depending only on $R,\epsilon$
such that for every $k\ge k_0$ and all the choices above,
$$
                       \sum_{i=1}^s |V_i|\ge\delta k .          \tag{2}
$$

## What it says

For the first $k$ outputs the difference
$n\ln8-k\ln(64/9)-h\ln\lambda$ is $(k-h)\ln\lambda$.
For all $2k-1-h$ outputs it is $(k-h)\ln9-\ln8$.
Thus for every fixed $0<\eta<1$, both choices satisfy (1)
for $h\le(1-\eta)k$ and large $k$, taking
$\epsilon=\eta\ln\lambda$. Taking $h=0$, $b_0=1$ includes the
first $k$ input digits themselves.

## What it does not give

At full width $h=k-1$ the largest difference is just
$\ln\lambda$. The proof gives no effective threshold, no bound
uniform in growing $R$ and no reason that a hypothetical integer
in the interval must admit a filter with a short description.

## What was on file and what is new

In the coordinates $g_i=X_i-1$, $e_i=1-w_i$ one has
$8g_{i+1}=9g_i+e_i$ and filtered outputs $\sum_j b_j-d_i$.
This change of letters preserves powers.
[[theory/models_computation/L11858_paid_native_filter_certificate/_index|L11858]]
bounds the start from one pair of equal filtered words, with
an affine root exception.
[[theory/models_computation/L11859_positive_native_filter_price/_index|L11859]]
dispenses with that exception for constant output and
nonnegative coefficients. Here the lengths of several consecutive
powers contribute together, even with signed coefficients.

[[theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/_index|L13776]]
tests copies within the input digits.
[[theory/g2_divergence/L14201_total_period_cost_of_distinct_departures/_index|L14201]]
bounds total period length from below for shortcut parities
on distinct departures. The signed output need not be binary.
The edited periods in
[[theory/g2_divergence/L14380_collisions_for_edited_rotations/_index|L14380]]
and [[theory/g2_divergence/L14381_collision_spread_on_edited_words/_index|L14381]]
give tests on collisions. Here the word comes from an integer in
the indicated interval and the filter need satisfy no collision
congruence.

**The search behind "new".** A search on 2026-12-23 of the ledger,
theory, research and library pages covered L11858, L13773,
filtered digits, filtered repetitions, signed filters, $9/8$
with filters and $9^k-8^k$. The comparison concerns the results
above. No outside literature search was made.

## Standing

Proved at tier 0 on the stated input. The statement and argument
come from working notes on signed sums of windows. Two readers
(Astra) distinct from the card author checked the finite argument,
including cancellation in the grouped sums. No independence from
the original writer is assumed. The [proof](_proof.md) derives
the endpoint bounds, the reduction to fixed dimension and the
exclusion of each possible relation. It uses the Subspace Theorem
as stated. No independent verification record is filed.

**Dependency roles.**
[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773]]
at tier 0 supplies the interval and digit conventions. The proof
repeats its nonvanishing argument and finite digit expansion.
The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at $\infty,2,3$ supplies a fixed rational relation for the grouped
terms. The library records the statement on printed page 741 as
checked and imports the theorem without verifying its proof.

## How to verify

Check the terminal estimate using $|8^h b(\lambda)|\ge1$ and the
lower endpoint of the interval. Work back through each power
before forming the vector. Split each difference in the telescoping
sum before grouping. Check the effect of clearing denominators at
all three places and the case when every group cancels.

## Roadmap

To use this test for
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960 on infinite concatenations of 110 and 101]],
one would need to force short descriptions satisfying (1) along
unbounded widths. The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/filtered_repetitions|analysis of filtered repetitions]]
distinguishes bounds for each fixed filter on random words from
the question of finding filters on actual integer orbits.
