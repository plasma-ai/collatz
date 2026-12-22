---
name: theory/g2_divergence/L14043_relative_descent_on_translated_intervals
desc: |
  On any interval of consecutive starts, the width controls the
  multiplicities of endpoints and the time to a relative drop.
  The estimates allow sparse corrections and arbitrary translations.
tags: []
sources: []
id: L14043
statement: |
  Let y_0=x and y_(i+1)=T(y_i)+c_i on the integers, where
  T(2v)=v, T(2v+1)=3v+2. Put a=0.90679804 and let J_r count
  odd departures through r steps. All logs are binary.
  Fix epsilon>0. There are A integral and delta,eta>0 such that
  on any interval of V>=2 consecutive integers the following holds
  at n=ceil(A log V). Take any family of at most V^delta schedules
  each supported on at most delta log V dates. Let M(j,y) count
  start and schedule pairs giving (J_n,y_n)=(j,y). Put
  L_r=3^J_r/2^r and mu=min_{0<=r<=n} L_r on each path.
  The sum of M(j,y)^a over j,y plus the sum of mu^(1-a) over
  start and schedule pairs is O_epsilon(V^(a+epsilon)).
  For each 0<=u<=1 all but O_epsilon(V^(1-(1-a)u+epsilon))
  starts have mu<V^(u-1) on every path in the family.
  For paths in the family with sum |c_i|<=V^(au+epsilon) one
  also has |y_r|<|x| V^(u-1) at a minimizing date for L_r.
  This power is sharp for 0<epsilon<(1-a)u.
  For all paths with sum_{i<n} log(1+|c_i|)<=eta log V one can
  require both L_r<V^(u-1) and |y_r|<|x| V^(u-1) at some 1<=r<=n
  with the same exceptional count. Use the finite-place rational
  Subspace Theorem and the integer vector checks in L13886.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13884, L13886]
created: 2026-12-17T09:40:37Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14043_relative_descent_on_translated_intervals

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_proof|_proof]]: Cancel the interval origin in signed combinations, count starts
at multiplier minima and translate sparse schedules into ordinary
parity words.

***

All logarithms are binary. Put $a=0.90679804$. For integer starts
and integer corrections write
$$
 y_0=x,\quad y_{i+1}=T(y_i)+c_i,\quad
 T(2v)=v,\quad T(2v+1)=3v+2,\qquad
 J_r=\sum_{i<r}(y_i\bmod 2),\quad L_r=3^{J_r}2^{-r}.
$$
A schedule is a vector of corrections, with support the set of its
nonzero positions. Count all paths whose schedules belong to the
given family. This allows a different choice at each start.

## Images and multiplicities

Fix $\epsilon>0$. There are a positive integer $A$ and constants
$\delta,\eta>0$ with the following properties. Let $I$ be any
interval of $V\ge2$ consecutive integers and $n=\lceil A\log V\rceil$.
Take any family $\mathcal F$ of at most $V^\delta$ schedules of
length $n$, each supported on at most $\delta\log V$ dates.
Write $M(j,y)$ for the number of pairs $(x,c)\in I\times\mathcal F$
giving $(J_n,y_n)=(j,y)$, and $\mu(x,c)=\min_{0\le r\le n}L_r$.
Then
$$
 \sum_{j,y}M(j,y)^a+
 \sum_{(x,c)\in I\times\mathcal F}\mu(x,c)^{1-a}
 \ll_\epsilon V^{a+\epsilon}.
$$
In particular the count of distinct pairs $(J_n,y_n)$ has the same
bound. There is no amplitude restriction here. The multiplicity
bound persists at any later common date when each schedule is
continued by a fixed suffix.

## Relative descent

For each $0\le u\le1$, outside $O_\epsilon(V^{1-(1-a)u+\epsilon})$
starts in $I$, every path in the given family has some date
$1\le r\le n$ with $L_r<V^{u-1}$. The exceptional set can depend
on the family and $u$.

At the same date one can require $|y_r|<|x|V^{u-1}$ with the
same exceptional count for paths in the family satisfying
$\sum_{i<n}|c_i|\le V^{au+\epsilon}$. For fixed $u>0$ and
$0<\epsilon<(1-a)u$ any larger power fails, even with
a single schedule.

The family can consist of all schedules with
$C_n=\sum_{i<n}\log(1+|c_i|)\le\eta\log V$. In this case, with the
same exceptional count, each path has a date $1\le r\le n$ with
$$
 L_r<V^{u-1},\qquad |y_r|<|x|V^{u-1}.
$$

For the cost bound, the same parameters give a moment estimate.
Write $I$ for the interval, $C_n$ for the cost and
$$
 D(x)=\max_{C_n\le\eta\log V}
  \min\left(1,\min_{1\le r\le n}
    \max\{L_r,|y_r|/\max(1,|x|)\}\right).
$$
Then $\sum_{x\in I} D(x)^{1-a}\ll_\epsilon V^{a+\epsilon}$.

Thus at most $O_s(V^s)$ positive starts in any such interval never
fall below their initial value, for every $s>a$. A floor of $V^u$
in place of $xV^{u-1}$ would fail on distant intervals. Even without
corrections all starts above $2^nV^u$ stay above $V^u$ through $n$.

## Occupation

Every segment of distinct uncorrected states visits any interval of
$V\ge2$ consecutive integers at most $O_s(V^s)$ times for each $s>a$.
The same bound holds for the intersection with any set on which
each iterate of $T$ is injective. In particular for every $p>a$,
uniformly in such a segment or set $B$,
$$
 \sup_{b\in\mathbb R}\sum_{x\in B}(1+|x-b|)^{-p}\ll_p 1.
$$

## Roadmap

The constants are ineffective. The argument uses the matching proof
and numerical inputs of
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]].
Compare the several affine inputs and finite edits of
[[theory/g2_divergence/L13884_joint_images_of_affine_inputs/_index|L13884]].
