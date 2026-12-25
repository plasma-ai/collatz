---
name: theory/models_computation/tao_power_rate/L14556_parity_intervals_and_a_final_site
desc: |
  The endpoint and parities in a bounded number of intervals
  leave exponentially many compatible starts when a prefix
  contains a linear shortfall of observations. The largest
  shortfall gives the logarithm of the count to first order.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients (1976), p. 395, Theorem 4.1, (4.1)"
id: L14556
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  For positive integers m use the starts 1 through 2^m,
  T(2x)=x, T(2x+1)=3x+2, binary logs, gamma=1-(log 3)/2,
  N=floor(m/gamma). Continue through repetitions. For integer
  t>=0 record T^t x and the parities of T^i x at the dates
  i in I contained in [0,t). Also allow t=infinity, omitting
  the endpoint. Call the record R_t(I) and let M_t(x,I) count
  the starts with that record. Let D_t(I) be the maximum of
  gamma s - #(I intersect [0,s)) over integers 0<=s<=min(t,N).
  Fix epsilon>0 and integer k>=1. For some c>0 and all large m:
  (1) Outside at most 2^((1-c)m) starts,
  |log M_t(x,I)-D_t(I)|<=epsilon m simultaneously for all t
  and all I that are unions of at most k intervals.
  (2) For each I contained in J with both such sets, put
  h=D_t(I)-D_t(J). For a uniform start any rule predicting
  R_t(J) from R_t(I) with a list of at most 2^(h-epsilon m)
  possibilities per record succeeds with probability at most
  2^(-c m). Some rule with at most 2^(h+epsilon m) possibilities
  per record succeeds with probability at least 1-2^(-c m).
  For any laws supported on 1 through 2^m of entropy m-o(m) bits,
  H(x | R_t(I))=D_t(I)+o(m) and H(R_t(J) | R_t(I))=h+o(m)
  uniformly in the same range.
  For k=1 neither assertion needs the Subspace Theorem.
  (3) For a uniform start, equal or bitwise complementary
  parity blocks of length at least epsilon m at distinct dates
  in the first N letters, allowing overlap, occur with
  probability at most 2^(-c m). This also holds for a block
  in each of two independent uniform starts, allowing the
  same date. This assertion is elementary. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T08:23:56Z
updated: 2026-12-24T08:32:19Z
---

# theory/models_computation/tao_power_rate/L14556_parity_intervals_and_a_final_site

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14556_parity_intervals_and_a_final_site/_proof|_proof]]: Count records through each earlier date. One interval
requires one congruence. For several intervals, prescribe
more parities and separate the runs of agreement.

***

Observe a start $x$ in $[1,2^m]$ through its shortcut orbit,
where $T(2v)=v$ and $T(2v+1)=3v+2$. Write

$$
  Y_i=T^ix,\qquad \gamma=1-\tfrac12\log_2 3,\qquad
  N=\lfloor m/\gamma\rfloor .
$$

At date $t$ keep $Y_t$ and the departure parities at the dates
in $I\subseteq[0,t)$. For $t=\infty$ keep only these parities.
We allow repetitions in the orbit. How many starts give the same
record $R_t(I)$?

## The least informative prefix

For $I$ a union of a bounded number of intervals, the number
$M_t(x,I)$ of compatible starts satisfies

$$
   \log_2 M_t(x,I)=D_t(I)+o(m),\qquad
   D_t(I)=\max_{0\le s\le\min(t,N)}
                  \{\gamma s-\#(I\cap[0,s))\}
$$

in probability for a uniform start. For each positive linear
error tolerance only an exponentially small fraction of starts
are exceptional, simultaneously over all the dates and sets.

For a single interval $[u,u+r)$ before $t\le N$ the maximum is
$\max(\gamma u,\gamma t-r)$. Thus the first $r$ parities reduce
the logarithm of the count by $\min(r,\gamma t)+o(m)$, the last
$r$ by $\gamma r+o(m)$. Without the endpoint an interval ending
by $N$ leaves $\max(\gamma u,m-r)+o(m)$ bits.

## Prediction

To refine the record from $I$ to $J\supseteq I$, the first-order
logarithmic cost of listing the possibilities is $D_t(I)-D_t(J)$.
The probability of success is exponentially small below this
cost by a positive multiple of $m$. Above it with that margin
one can make failure exponentially rare. The bound below the
threshold holds separately for each rule. This same cost gives
the conditional entropy up to $o(m)$ for every start law of
entropy $m-o(m)$ bits.

[[theory/models_computation/tao_power_rate/L14549_long_repeats_before_descent/_index|L14549]]
gives an upper bound on the conditional entropy for $o(m)$
intervals at dates bounded away from $N$. It also treats long
repetitions, with an inverse count. Here the number of intervals
stays bounded. We obtain an equality to first order, including
dates at and beyond $N$. One interval suffices for the proof
about repetitions.
