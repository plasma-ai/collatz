---
name: theory/g0_cycles/L14495_odd_occupation_in_moving_bands
desc: |
  On long odd paths staying at least M for large M, more than one
  millionth of the sites lie outside each band [X,2.821X] with
  M <= X <= M^1.00002. One exceptional set works for all bands
  on logarithmic windows. Repeated sites require two analytic
  estimates. This gives no upper bound on the peaks.
tags: []
sources:
- Qiang Wu and Lihong Wang, On the irrationality measure of log 3, Journal of Number Theory 142 (2014), 264-273, Theorem 1
- Carbery, Li, Pang and Yung, Journal of Geometric Analysis 36 (2026), article 48, Theorem 6.1, equation (33)
id: L14495
statement: |
  On positive odd integers put g(y)=v_2(3y+1), S(y)=(3y+1)/2^(g(y)).
  Let d=1.00002, zeta=0.000001 and M be sufficiently large and real.
  For each row (R,w,u) in
    (2.821,0.000001,0.00000102), (2.800,0.000050,0.00005100),
    (2.780,0.000100,0.00010500), (2.760,0.000200,0.00020500),
    (2.720,0.000400,0.00040500), (2.680,0.000500,0.00050100)
  set n=ceil(d log_3(1024 M)), m=ceil(u n), L=n+2m+1.
  Consider K>=M^0.3131 successive S-sites all >=M, initially
  assumed distinct. For every row and every real X in [M,M^d]
  more than w K sites lie outside [X,R X]. Except at O(K M^(-zeta))
  starting dates, simultaneously for all rows and all such X, every
  length L window beginning there and contained in the segment has
  more than w L sites outside [X,R X].
  Assume now (1) |a ln 2 - q ln 3| >= H^(-4.1263051) for all integers
  a,q with H=max(|a|,|q|) sufficiently large (Wu and Wang, Theorem 1
  with zero constant term), and (2) for every epsilon>0, positive
  integer q and (k,h)=(3,6),(4,10), writing
  Phi_q(t)=q^(-1) sum_(0<=j<q) exp(2 pi i t 2^(j/q)),
    integral_(-q^k)^(q^k) |Phi_q(t)|^(2h) dt = O_epsilon(q^epsilon)
  (scalar estimates from Carbery, Li, Pang and Yung, Theorem 6.1).
  Then both conclusions hold without distinctness. They also hold
  with K=q in every circular q-block of an S-cycle all of whose
  sites are >=M, where q is the reduced denominator of the mean
  of g over a lap, without the length restriction and with windows
  continued periodically. All bounds are uniform. [map: odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T07:34:29Z
updated: 2026-12-23T07:34:29Z
---

# theory/g0_cycles/L14495_odd_occupation_in_moving_bands

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14495_odd_occupation_in_moving_bands/_proof|_proof]]: Record both upward and downward excursions. A common phase cell
lets each origin choose its own band. On cycles, compare sums of
the resulting words with moments on the reduced grid.

***

**A sufficiently long odd path staying at least $M$ spends more
than one millionth of its dates outside each $[X,2.821X]$ for
$M\le X\le M^{1.00002}$.**
The estimate is elementary for distinct sites. Two analytic
assumptions cover repeated sites.

## Statement

On positive odd integers put $g(y)=v_2(3y+1)$ and
$S(y)=(3y+1)/2^{g(y)}$. Fix $d=1.00002$ and $\zeta=10^{-6}$.
Let $M$ be a sufficiently large real number. Take $K\ge M^{0.3131}$
successive sites $y_0,\ldots,y_{K-1}$ of $S$, all at least $M$.
For each row define
$$
 n=\lceil d\log_3(1024M)\rceil,\qquad
 m=\lceil un\rceil,\qquad L=n+2m+1 .
$$

| $R$ | $w$ | $u$ |
| ---: | ---: | ---: |
| 2.821 | 0.000001 | 0.00000102 |
| 2.800 | 0.000050 | 0.00005100 |
| 2.780 | 0.000100 | 0.00010500 |
| 2.760 | 0.000200 | 0.00020500 |
| 2.720 | 0.000400 | 0.00040500 |
| 2.680 | 0.000500 | 0.00050100 |

For **distinct sites** both conclusions hold unconditionally.

- For every row and every $X\in[M,M^d]$, more than $wK$ sites
  lie outside the closed interval $[X,RX]$.
- There is one set of $O(KM^{-\zeta})$ exceptional starting
  dates. At any other date $i$, take any row with $i+L\le K$.
  For every $X\in[M,M^d]$, more than $wL$ sites among
  $y_i,\ldots,y_{i+L-1}$ lie outside $[X,RX]$.

For **arbitrary paths**, assume the following two estimates.

1. For integers $a,q$ with $H=\max(|a|,|q|)$ sufficiently large,
   $|a\ln 2-q\ln 3|\ge H^{-4.1263051}$.
2. For $\Phi_q(t)=q^{-1}\sum_{j=0}^{q-1}\exp(2\pi\mathrm i t2^{j/q})$,
   every $\epsilon>0$ and $(k,h)=(3,6),(4,10)$, uniformly over
   positive integers $q$, assume
   $\int_{-q^k}^{q^k}|\Phi_q(t)|^{2h}\,dt\ll_\epsilon q^\epsilon$.

Then both conclusions hold with repetitions counted by date.
They also hold on each circular block of $K=q$ sites of a cycle
staying at least $M$, even when $q<M^{0.3131}$. Here $q$ is the
reduced denominator of the mean of $g$ over a lap. Test every
starting date in the block by continuing the cycle past the end.
All estimates are uniform over the indicated choices.

## What it says

A band can be chosen after seeing the window. Its lower endpoint
can change from window to window. The exception count covers
every such choice at once. Visits below $X$ and above $RX$ both
count. The six bounds can count the same visits.

## What it does not give

The band is fixed within each test window. The estimate allows
arbitrarily high excursions and gives no numerical cutoff for $M$.
It excludes neither additional cycles nor escape.

## What was on file and what is new

[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_index|L14196]]
uses the cycle minimum for the lower endpoint and counts high
sites in blocks of the reduced period. Here the lower endpoint
may exceed the minimum. The proof also treats finite paths and
makes the local exception set uniform in that endpoint.
[[theory/g0_cycles/L14412_odd_cycle_sites_outside_a_widened_octave/_index|L14412]]
concerns a ratio tending to two over a lap.
[[theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band/_index|L14419]]
tests uninterrupted stays measured from the starting site.

**Scope of the comparison.** The ledger and nearby cycle cards
were checked for $2.821$, moving bands, reduced periods and
occupation bounds. This comparison is confined to the corpus.

## Standing

Proved at tier 0 by Plasma AI, with the stated assumptions for
repetitions and circular blocks. The finite path argument and the
two-sided count come from work on cycle occupation. The proof
below derives the simultaneous bound by allowing a separate
witness $X$ at each exceptional date. No formal verification is
claimed.

**Dependency roles.** For the two conditional cases,
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang, Theorem 1]]
with coefficients $(0,a,-q)$ and slack $1/100$ gives (1), hence
$M\ll q^{5.13}$. In (2) the twelfth moment cuts down the range
of $q$ and the twentieth rules out the remaining range under an
excess of exceptions. The
[[../library/carbery_li_pang_yung_2026_refined_decoupling/theorem_6_1|decoupling inequality in Carbery, Li, Pang and Yung, Theorem 6.1, (33)]]
gives (2) in dimensions three and four at the respective endpoint
exponents, as derived in
[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_proof|L14196, Section 8]].
The library records both statements as checked. Their proofs
are assumed. The argument here starts from (1) and (2) and
derives the counting estimates directly.

## How to verify

In the [proof](_proof.md), check the terminal restriction on a
run outside the band, the range of the phase cells when $X$
varies, and the two integer endpoints in the sum comparison.
Check that a failed window supplies many exceptional origins
even if it starts outside the band. Section 6 gives the finite
comparisons, including the rescaling of the
[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/evidence/_index|L14196 numerical bounds]].
The arithmetic checks cover only the constants.

## Roadmap

The estimates hold for the six fixed ratios and the stated
range of lower endpoints. The comparison $B_6/3+B_{10}<1$
in Section 4 limits how far this argument can raise $d$.
