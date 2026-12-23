---
name: theory/g0_cycles/L14196_occupation_on_reduced_period_blocks
desc: |
  Assuming two analytic estimates, every block of q odd sites
  in a sufficiently long positive cycle has more than q/10^6 sites
  above 2.821 times the minimum. Here q is the reduced denominator
  of the mean halving count. Five lower thresholds give higher
  fractions. There is no numerical period cutoff.
tags: []
sources:
- Qiang Wu and Lihong Wang, On the irrationality measure of log 3, Journal of Number Theory 142 (2014), 264-273, Theorem 1
- Carbery, Li, Pang and Yung, Journal of Geometric Analysis 36 (2026), article 48, Theorem 6.1, equation (33)
id: L14196
statement: |
  Assume (1) |a ln 2 - q ln 3| >= H^(-4.1163051-0.01) for all
  integers a,q with H=max(|a|,|q|) sufficiently large (Wu and
  Wang, Theorem 1 with zero constant coefficient), and (2) for
  Phi_q(t)=q^(-1) sum_(0<=j<q) exp(2 pi i t 2^(j/q)), every
  epsilon>0 and (k,h)=(3,6),(4,10),
    integral_(-q^k)^(q^k) |Phi_q(t)|^(2h) dt = O_epsilon(q^epsilon)
  over positive integers q (scalar consequences of Carbery, Li,
  Pang and Yung, Theorem 6.1). On positive odd integers put
  g(y)=v_2(3y+1) and S(y)=(3y+1)/2^(g(y)). Let (y_i) be a cycle
  of S with least period P, M=min y_i and a/q the reduced fraction
  (sum_(0<=i<P) g(y_i))/P, q>0. For all sufficiently large P the
  following hold uniformly in the cycle and in every circular block
  of q consecutive sites, for each (R,w,u) in
    (2.821,0.000001,0.00000102), (2.800,0.000050,0.00005100),
    (2.780,0.000100,0.00010500), (2.760,0.000200,0.00020500),
    (2.720,0.000400,0.00040500), (2.680,0.000500,0.00050100).
  Call a site high if it exceeds R M and low otherwise. The block
  contains more than w q high sites. Put n=ceil(log_3(1024 M)),
  N=n+ceil(u n). Except for O(q M^(-0.000001)) low origins i in
  the block, every low origin has at least ceil(u n) high sites
  among y_i,...,y_(i+N), continuing periodically past the block.
  For R=2.821 the first ceil(u n) such sites from each low origin
  with at least that many are all less than M^1.000001.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T21:32:07Z
updated: 2026-12-22T23:17:52Z
---

# theory/g0_cycles/L14196_occupation_on_reduced_period_blocks

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_proof|_proof]]: Count low origins with few high visits twice. The first count
makes the error on a whole block small. The second places many
origins on one exponential grid. Equal sums of adjacent pairs
then contradict the twelfth and twentieth moment bounds.

[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/evidence/_index|evidence/]]: Integer polynomial coefficients and rational logarithm bounds
for the two moment orders and all six occupation thresholds.

***

**More than a millionth of the odd sites in every block of length
$q$ exceed $2.821$ times the cycle minimum.** This holds for
sufficiently large least period under the two estimates below.

## Statement

Write $g(y)=v_2(3y+1)$ for the exponent of two in $3y+1$ and
$S(y)=(3y+1)/2^{g(y)}$ for the next positive odd site. Take a
cycle $y_{i+1}=S(y_i)$ of least period $P$, continued periodically.
Put
$$
 M=\min_{0\le i<P}y_i,\qquad G_t=\sum_{0\le i<t}g(y_i),\qquad
 \omega=\frac{G_P}{P}=\frac aq,\qquad q>0,\quad\gcd(a,q)=1.
$$
The block length $q=P/\gcd(P,G_P)$ divides $P$. A block consists
of $q$ consecutive sites starting anywhere on the cycle. It can
cross the end of a lap.

Assume the following two estimates.

1. For integers $a,q$ with $H=\max(|a|,|q|)$ sufficiently large,
   $|a\ln 2-q\ln 3|\ge H^{-4.1163051-0.01}$.
2. Write $\Phi_q(t)=q^{-1}\sum_{j=0}^{q-1}\exp(2\pi\mathrm i t2^{j/q})$.
   For every $\epsilon>0$ and $(k,h)=(3,6),(4,10)$, uniformly in
   positive integers $q$, assume
   $\int_{-q^k}^{q^k}|\Phi_q(t)|^{2h}\,dt\ll_\epsilon q^\epsilon$.

For each row call $y_i$ **high** if $y_i>RM$ and **low** otherwise.
Set $\zeta=10^{-6}$, $n=\lceil\log_3(1024M)\rceil$ and
$N=n+\lceil un\rceil$. For all sufficiently large $P$ the following
hold simultaneously for every row and every block of $q$ sites.

| $R$ | $w$ | $u$ |
| ---: | ---: | ---: |
| 2.821 | 0.000001 | 0.00000102 |
| 2.800 | 0.000050 | 0.00005100 |
| 2.780 | 0.000100 | 0.00010500 |
| 2.760 | 0.000200 | 0.00020500 |
| 2.720 | 0.000400 | 0.00040500 |
| 2.680 | 0.000500 | 0.00050100 |

- More than $wq$ sites in the block are high.
- The number of low origins $i$ in the block with fewer than
  $\lceil un\rceil$ high sites in $y_i,\ldots,y_{i+N}$ is
  $O(qM^{-\zeta})$ uniformly in the cycle and block. A window
  may extend beyond the block.
- In the first row, whenever such a window from a low origin
  contains at least $\lceil un\rceil$ high sites, its first
  $\lceil un\rceil$ high sites are all below $M^{1+\zeta}$.

## What it says

Even if $q<P$, each of the $P/q$ disjoint blocks in a lap must
meet each bound. No upper bound on the peak is assumed. The high
sets are nested, so the six counts cannot be added.

## What it does not give

There is no numerical cutoff for $P$. The result does not exclude
cycles satisfying the occupation bounds or address escaping paths.

## What was on file and what is new

Under its stated inputs,
[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|L13713(a1)]]
gives a maximum above $2.8464M$ for sufficiently large $P$.
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(c1)]]
gives a maximum above $3.83525M$ for $2\le q\le 2^{16777216}$.
Those cards use $u$ for the present $q$ and their rational state
denominator is one here. A maximum alone gives no fixed positive
fraction of visits in each block.

[[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_index|L14033]]
bounds uninterrupted stays at fixed ratios $2<R<2048/729$.
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503(a)]]
allows exceptional steps in its count of endpoints in fourfold
bands. Its exponent $0.499$ exceeds the lower exponent $1/5.13$
for $q$ used here. The present argument records the exact factors
on excursions above the threshold. It can then count equal sums
of adjacent pairs even when a few sites are arbitrarily high.

**Scope of the comparison.** A search on 2026-12-22 covered the
ledger, theory and research pages and library cards for $2.821$,
$2821/1000$, reduced period blocks, cycle occupation, visits above
a multiple of the minimum and fractions of odd sites above a
threshold. This comparison makes no priority claim and included
no outside search for prior results.

## Standing

Proved at tier 0 by Plasma AI under (1) and (2). The statement
and argument come from joint work on odd cycle occupation.
The Astra card author derived the [proof](_proof.md) from the
two estimates and (2) from the specified decoupling inequality.
An independent Astra mathematical reader, distinct from the
writers and the card author, checked the working argument,
including the deduction of (2) and the six strict bounds.
That reader extracted the pair coefficients in base $2^{820}$,
where the sum of all coefficients of each scaled power is at
most $(10^{12})^{20}<2^{820}$, so no carries occur.
The program here uses polynomial multiplication. These readings
confer no verification tier. There is no Lean proof here.

**Dependency roles.** For all six rows (1) gives $M\ll q^{5.13}$.
It is the specialization of
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang, Theorem 1, p. 266]]
to coefficients $(0,a,-q)$ and slack $1/100$. The library digest
records the claims as checked. Under the assumed excess of
exceptional origins, the twelfth moment in (2) bounds the
possible size of $q$ and the twentieth rules out the remaining
range.
The [[../library/carbery_li_pang_yung_2026_refined_decoupling/theorem_6_1|Bourgain–Demeter–Guth inequality in Carbery, Li, Pang and Yung, Theorem 6.1, (33)]]
supplies (2) in dimensions three and four at the endpoint
exponents 12 and 20. The library records the statement as
checked. Both theorem statements are assumed. The
[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_proof|equal-sum method of L13713, Lemma 1 and scalar estimate in (a), Step 2]]
are derived here in the forms used. No result or computational
certificate of another claim is required.

## How to verify

Check the count with local phases before using $q=o(M)$.
Then check the second choice of phases, cancellation of the
fixed factors and integrality at both ends of each window.
The [[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/evidence/_index|exact arithmetic checks]]
cover the pair coefficients and the strict inequalities in
all six rows. They do not test the analytic inputs or any cycle.

## Roadmap

The six occupation bounds are complete subject to (1) and (2).
