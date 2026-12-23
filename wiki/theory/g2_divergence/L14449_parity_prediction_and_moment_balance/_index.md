---
name: theory/g2_divergence/L14449_parity_prediction_and_moment_balance
desc: |
  On a fixed escape, eventual exact parity prediction by a finite
  machine reading algebraic polynomial signs forces uniform expansion.
  Balance of all fixed orders of mixed moments on finite prefixes
  characterizes escapes without uniform expansion. Both tests use
  the same two real coordinates. No general predictor is supplied.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1) and Theorem 3.1.
- Wu and Wang, On the irrationality measure of log 3, Journal of Number Theory 142 (2014), 264-273, Theorem 1.
id: L14449
statement: |
  On positive integers put T(2v)=v, T(2v+1)=3v+2, x_i=T^i x,
  e_i=x_i mod 2, J_i=sum_(j<i) e_j, f_i=2^i/3^J_i, z_i=f_i x_i.
  Logs are binary, theta=log 3. Uniform expansion means some integer
  m>=1 gives f_(i+m)<f_i at every i>=0. On escape x_i tends to infinity,
  L=lim z_i is finite and R_i=(L-z_i)/f_i. A deterministic machine of
  S>=1 states predicts e_i from its state and the signs (including zero)
  of a finite list of real polynomials in (f_i,1/x_i), then updates
  from these data and e_i. The list, coefficients and rules are fixed
  for the sample. There is no external clock.
  (1) On one fixed escape, eventual exactness implies L is algebraic
  over the coefficient field. Use the rational finite-place Subspace
  Theorem. Then v_-=liminf (log x_i)/i is positive. Without uniform
  expansion, S>=2, the largest original total degree is at least
  4[F(L):F]+3 for F generated over Q by the coefficients, and
  limsup (log x_i)/i>v_-.
  With the finite-place Subspace Theorem allowing real algebraic forms
  at infinity, algebraic L on any escape implies, uniformly in 0<=i<j,
  v_2(d)+theta v_3(d)<=log(1+abs(R_j-R_i))+o(j), d=x_j-x_i.
  If L is algebraic and R_i=2^o(i) then the longest repeat wholly
  in the first N bits is o(N), overlaps allowed. Existence of the
  limit of (log x_i)/i suffices for R_i=2^o(i).
  For algebraic L eventual exactness
  forces uniform expansion and this repeat bound. This applies in
  particular to algebraic test coefficients.
  (2) For fixed integers h,K>=1 separate the coordinates f_i^a x_i^(-b),
  0<=a,b<=K, a+b>0, by the next h bits starting at i, to form U_i
  (zero off this label). For one fixed positive x, existence for every
  h,K and arbitrarily large N of rational 0<=c_i<=1 satisfying
  sum_(i<N) c_i(U_i-U_(i+1))=U_0 is equivalent to escape without
  uniform expansion. Then at each fixed h,K all large N work with
  max_(i<N)(1-c_i)=O(f_N), either changing only dates before a fixed
  M or using one fraction per word at a fixed larger width, with
  the table allowed to depend on N. In the first version the least
  common denominator needed has order 3^(K J_N) x_N^K. The least
  maximum spread within tested labels has order f_N even allowing
  signed real solutions. One fraction in [0,1] per tested label never
  works for any x,N>=1. For distinct x_0,...,x_N any feasible fractions
  satisfy c_(N-1)<<h x_N/2^h. For every h=K>=2 arbitrarily large
  varying starts reaching one have distinct states through
  N=36K^2+44K and feasible fractions with 1-c_i<=16(8/9)^(N/6)
  and c_i=1 for N/2<=i<N.
  (3) On N pairwise distinct positive departures allow fitting the
  machine to the sample. Let D sum the total degrees after replacing
  1/x_i by f_i/z_i and clearing denominators by powers of z_i, omitting
  constants. For integers k>=1 and 0<=r<=k put B=sum_(j=0..r) binom(k,j).
  The number G of complete k-bit windows starting below 2^k with at
  most r mistakes is O((D+1)^3 S 3^D k^16.3 B) and also
  O_D(k^15.3+S k^4 B). Assuming Wu and Wang Theorem 1 the two exponents
  16.3 and 15.3 can be 7.117 and 6.117 respectively. If all departures
  are at most N^(A+o(1)), D+log S=o(log N), then at least (delta-o(1))N
  mistakes are necessary for every fixed 0<delta<1/2 with A times
  the binary entropy of delta less than one. On one primitive lap
  of shortcut length P, comparisons of x_i to d fixed thresholds as
  the only tests and E errors imply log P=O(1+d+E+log S).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328, L6000]
created: 2026-12-23T02:48:32Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14449_parity_prediction_and_moment_balance

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14449_parity_prediction_and_moment_balance/_proof|_proof]]: Compare two dates by a real linear form. Bound the periodic
parts of excursions between changes of sign. Separate a
finite set of moment differences on a tail and count sign
patterns on the finite path.

***

**An escape on which every fixed moment test balances must defeat
every fixed finite-state parity predictor with algebraic polynomial
tests. The same holds for real tests of degree at most six.**

## Statement

Use positive shortcut states $x_i=T^i x$, where $T(2v)=v$ and
$T(2v+1)=3v+2$. Set
$$
 e_i=x_i\bmod 2,\quad J_i=\sum_{j<i}e_j,\quad
 f_i=2^i3^{-J_i},\quad z_i=f_i x_i,\quad\theta=\log 3
$$
with binary logs. Call the path uniformly expanding if
$f_{i+m}<f_i$ for every $i\ge0$ at one fixed integer $m\ge1$.
On escape $x_i\to\infty$, put $L=\lim z_i$ and
$R_i=(L-z_i)/f_i$. The limit is finite.

A deterministic predictor has $S$ states. It sees its state and
the signs, including exact zeros, of finitely many real polynomials
in $(f_i,1/x_i)$. It predicts $e_i$ and may use the same data and
the true bit to update. The initial state, rules and tests can be
chosen after seeing the sample, then stay fixed. It has no other
input or clock.

### 1. Exact prediction on one escape

Take one machine for the whole path. If it makes only finitely
many errors, $L$ is algebraic over the field $F$ generated by the
coefficients over $\mathbb Q$. Under the rational finite-place
Subspace Theorem,
$$
 v_-=\liminf_i\frac{\log x_i}{i}>0.
$$
If expansion is not uniform, the machine needs at least two states
and some test of original total degree at least $4[F(L):F]+3$.
Also $v_+=\limsup_i(\log x_i)/i>v_-$, so the odd frequency oscillates.

Use the finite-place Subspace Theorem allowing algebraic forms at
infinity for the next assertion. On **any** escape with $L$ algebraic
over $\mathbb Q$, even without a predictor, for $d=x_j-x_i$,
$$
 v_2(d)+\theta v_3(d)\le\log(1+|R_j-R_i|)+o(j)
                  \quad(0\le i<j) .                            \tag{1}
$$
The error is uniform in $i$. If also $R_i=2^{o(i)}$, the longest
repeated factor contained in the first $N$ parity bits has length
$o(N)$, with arbitrary separation and overlap. Existence of the
growth rate $v_-=v_+$ suffices for this bound on $R_i$.

For algebraic $L$, eventual exactness forces uniform expansion,
hence bounded $R_i$ and the repeat bound. Algebraic coefficients
suffice since then $L$ must itself be algebraic.

### 2. A test for the complementary case

Take integers $h,K\ge1$. Let $v_i$ be the next $h$ bits beginning
at $i$ and $\mathbf e_v$ the corresponding coordinate vector.
Use a single fraction at each date for all entries of
$$
 U_i=\mathbf e_{v_i}\otimes
       (f_i^a x_i^{-b})_{0\le a,b\le K,\ a+b>0}.
$$
For a fixed positive $x$, the path escapes without uniform expansion
if and only if for every fixed $h,K$ there are arbitrarily large
$N$ admitting the balance
$$
 \sum_{i<N}c_i(U_i-U_{i+1})=U_0,\qquad
                 c_i\in\mathbb Q\cap[0,1].                     \tag{2}
$$
In that case all sufficiently large $N$ work with
$\max_{i<N}(1-c_i)=O(f_N)$. One may restrict changes to dates
$i<M$ for some fixed $M$. With this restriction the minimum common
denominator has order $3^{KJ_N}x_N^K$. Alternatively one may use
a single fraction per word at a fixed larger width $H>h$, allowing
the table to depend on $N$. The minimum possible value of
$$
 \max_{i,j<N,\ v_i=v_j}|c_i-c_j|
$$
has order $f_N$, even for signed real solutions of the equality.
Constants and cutoffs here may depend on the path and the fixed tests.

For every finite sample with $N\ge1$, one fraction in $[0,1]$
per tested label fails. When $x_0,\ldots,x_N$ are distinct,
(2) requires $c_{N-1}\ll h x_N/2^h$ with an absolute constant.
Yet for each $h=K\ge2$ arbitrarily large **varying** starts that
reach one have distinct states through $N=36K^2+44K$ and solve (2)
with $1-c_i\le16(8/9)^{N/6}$ and $c_i=1$ for $N/2\le i<N$.

### 3. Fitted predictors on finite paths

Use $N$ distinct departures, allowing $x_N$ to repeat. Let $D$
sum the total degrees in $f,z$ after substituting $1/x=f/z$
and clearing powers of $z$ by positive factors. Ignore constant
tests. For integers $k\ge1$, $0\le r\le k$ set
$B=\sum_{j=0}^r\binom{k}{j}$. Count in $G$ the complete
length-$k$ windows starting at $x_i<2^k$ with at most $r$ errors.
There is no height restriction between these starts. We have
$$
 G\ll (D+1)^3 S3^D k^{16.3}B,\qquad
 G\ll_D k^{15.3}+S k^4 B.                                     \tag{3}
$$
With Wu and Wang's Theorem 1 one may use $7.117$ and $6.117$
in place of $16.3$ and $15.3$ respectively.

If the maximum departure is at most $N^{A+o(1)}$ and
$D+\log S=o(\log N)$, at least $(\delta-o(1))N$ errors are
necessary for each fixed $0<\delta<1/2$ with $A H_2(\delta)<1$,
where $H_2$ is binary entropy. On a primitive shortcut lap of
length $P$, using only comparisons of $x_i$ to $d$ fixed real
thresholds, $E$ errors imply $\log P=O(1+d+E+\log S)$.

## What it says

Both tests use the same real coordinates. An escape passing (2)
at all fixed orders forces infinitely many prediction errors
under the restrictions above. This includes any escape with
zero lower logarithmic growth rate. The finite bound (3)
applies even when the predictor changes between samples.

## What it does not give

The fractions may depend on the horizon and on future bits.
They supply no predictor. The test gives no uniform onset as the
width or order grows. The lap bound requires height comparisons
alone. None of the assertions excludes general escape or
additional cycles.

## What was on file and what is new

[[theory/g1_tower/L3756_frozen_shifted_limit/_index|L3756]]
uses the same limit via $f_i(x_i+1)$.
The [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/algebraic_centres|algebraic center argument]]
uses periodic prefix approximants with conditions on both tails.
Here (1) compares arbitrary dates directly.
[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796]]
and [[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151]]
bound factor counts. A single long duplicate is a different test.
[[theory/g2_divergence/div/L13874_several_moving_intervals/_index|L13874]]
treats intervals in moving bands.
[[theory/g2_divergence/L14201_total_period_cost_of_distinct_departures/_index|L14201]]
charges a partition by its periods. Here separated periodic
intervals share a single initial height allowance and the gaps
cost only their largest suffix gains.

[[theory/models_computation/L9649_distinct_native_moment_flow/_index|L9649]]
uses four disjoint paths for two moments and a product.
[[theory/models_computation/L9894_window_moment_balance/_index|L9894]]
uses 21 paths for guarded moments. In (2) all occurrences lie on
one orbit, with an upper bound on each fraction. The distinction
between the tested labels and the labels used to assign fractions
has a sharp cost on that orbit.

## Standing

Proved at tier 0 under the stated inputs. The argument comes from
working notes on sign prediction, repeated parity factors and
fractional moment balance. Two readers (Astra) separate from the
card author examined the excursion estimates, the two-date
comparison and the balance constructions. No independence from
the authors of the notes is assumed. The [proof](_proof.md)
derives these steps and the finite bounds, taking the following
inputs at their recorded scope.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
at tier 0 bounds the reciprocal sum on distinct states. It controls
$z_i$, the tail on an escape and the loss at growing width.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
at tier 1 separates multipliers in (3) and bounds the cycle minimum.
The optional exponents use
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang, Theorem 1]]
with zero constant coefficient and slack $1/2000$.

For the growth bound, the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1)]]
applies over $\mathbb Q$ at $\infty,2,3$ to rational forms
in the periodic interval estimate. For (1) the proof gives
the reduction with algebraic coefficients at infinity to
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Theorem 3.1]]
in dimensions two and three at the same places. Only the finite
union conclusion is needed. All three library inputs are checked
at statement level. The balance equivalence needs neither
Diophantine input.

## How to verify

Check the total periodic length across both legs of each excursion,
including the cost of all intervening gaps. In (1) separate bounded
and growing lags. In (2) stabilize the tail span before separating
and drop transient labels before taking limits. Check the signs of
the interpolation coefficients and the direction of the terminal
correction. In (3) count windows crossing a cut separately and
include zeros of specialized tests.

## Roadmap

Excluding an escape by incompatibility would require a reason
that the same fixed path both passes (2) and admits one of the
excluded predictors. The finite constructions give neither
implication.
