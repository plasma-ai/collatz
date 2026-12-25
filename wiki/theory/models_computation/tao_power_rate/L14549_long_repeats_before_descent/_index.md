---
name: theory/models_computation/tao_power_rate/L14549_long_repeats_before_descent
desc: |
  Through the time predicted by the initial size, a long
  parity repeat costs an exponential fraction of the starts,
  including overlapping and complementary copies. On pairs
  of paths, large divisibility at fixed primes in primitive
  polynomials of two observed sites has the same cost away
  from the end. Individual exceptional starts remain possible.
tags: []
sources: []
id: L14549
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers, binary
  logs, nu=1-(log 3)/2. For a positive integer m set
  N=floor(m/nu). Use all starts x from 1 through 2^m and
  their N departure parities, continuing through repeats.
  Fix 0<epsilon,delta<1, integer d>=1 and a finite nonempty
  prime set S. For some c>0 and all large m the following
  bounds hold.
  (1) At most 2^((1-c)m) starts have two equal or bitwise
  complementary contiguous words of length >=epsilon m at
  different dates, allowing overlap. At most 2^((2-c)m)
  ordered pairs of starts x,x' have such a match between
  their records, allowing the same date.
  (2) For each pair of integer dates 0<=t,t'<=(1-delta)N
  prescribe up to 2^(c m) primitive nonzero integer
  polynomials F in two variables of total degree <=d,
  without a coefficient height restriction. At most
  2^((2-c)m) ordered pairs x,x' have any such test with
  z=F(T^t x,T^t' x') zero or sum_(p in S) v_p(z) log p
  >=epsilon m. Lists can depend on m and the dates.
  (3) For any laws on these starts with Shannon entropy
  m-o(m) bits and integer 0<=t<=(1-delta)N, the entropy
  of T^t x is m-nu t+o(m) and its log size is m-nu t+o(m)
  in probability. Given T^t x and the letters on any prescribed
  union of o(m) intervals covering r positions in the first t
  departures, the conditional entropy of the entire t-bit
  prefix is at most nu(t-r)+o(m). [map: shortcut T]
status: proved
tier: 0
depends_on: [L14301]
created: 2026-12-24T05:54:10Z
updated: 2026-12-24T07:24:58Z
---

# theory/models_computation/tao_power_rate/L14549_long_repeats_before_descent

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14549_long_repeats_before_descent/_proof|_proof]]: Count inverse words in short blocks with revealed bits fixed.
The conditional entropy loss excludes a repeated interval.
Interpolate polynomials on typical height intervals to bound
divisibility at each prime.

***

**Only an exponentially small fraction of starts can repeat
a parity word of length proportional to the input bit length
before the time predicted by the initial size.**

## Statement

Use binary logarithms, $T(2v)=v$, $T(2v+1)=3v+2$ on positive
integers and
$$
         \theta=\log 3,\qquad \nu=1-\theta/2,\qquad
         N=\lfloor m/\nu\rfloor .
$$
Take all positive integers $x\le2^m$ for an integer $m\ge1$.
Write $Y_t(x)=T^t x$ and $W_t(x)$ for the $t$ departure
parities at dates $0,\ldots,t-1$. Paths continue through
repeated sites. The deadline $N$ depends only on $m$.

Fix $0<\epsilon,\delta<1$, an integer $d\ge1$ and a nonempty
finite set of primes $S$. Some $c>0$ gives the following
bounds for all sufficiently large $m$.

**1. Long matches.** Match contiguous words of equal length
at least $\epsilon m$, wholly inside the records $W_N$.
Allow equality or flipping every bit. At most $2^{(1-c)m}$
starts have a match within one record at distinct starting
dates, including overlaps. At most $2^{(2-c)m}$ ordered pairs
of starts have a match between the two records, with no
restriction on the relative dates.

**2. Divisibility on two paths.** For each pair of integer
dates $0\le t,t'\le(1-\delta)N$, prescribe a list of at most
$2^{cm}$ nonzero polynomials $F\in\mathbb Z[Z,Z']$ of total
degree at most $d$ whose coefficients have greatest common
divisor one. Lists may depend on $m,t,t'$, with no height
bound. At most $2^{(2-c)m}$ ordered pairs of starts $x,x'$
satisfy any test
$$
 \begin{aligned}
 z&=F(Y_t(x),Y_{t'}(x')),\\
 z&=0\quad\text{or}\quad
             \sum_{p\in S}v_p(z)\log p\ge\epsilon m
                         \quad(z\ne0).
 \end{aligned}
$$

**3. Entropy.** Let $x$ have any distribution on the starts
with Shannon entropy $H(x)=m-o(m)$ bits. For any integer
$0\le t\le(1-\delta)N$ and any prescribed union of $o(m)$
intervals covering $r$ positions in $W_t(x)$, let $U$ record
those letters.
Allow $r=0$. Then
$$
 \begin{aligned}
 H(Y_t)&=m-\nu t+o(m),\\
 \log Y_t&=m-\nu t+o(m)\quad\text{in probability},\\
 H(W_t\mid Y_t,U)&\le\nu(t-r)+o(m).
 \end{aligned}
$$
Here $o(m)$ in probability means that the difference
divided by $m$ converges to zero in probability.

## What it says

If the later copy of length $L$ starts at date $t$, the
predicted log height $m-\nu t$ is at least $\nu L$. For a
distribution of entropy $m-o(m)$ and a fixed choice of these
dates, the actual log height differs from the prediction by
$o(m)$ in probability. The earlier copy would have to supply
an entire later word. Part 3 bounds how much entropy can
remain in the prefix given the earlier letters and the endpoint.

For example take pairs reaching an integer $1\le y\le18n+1$
in $2n$ shortcuts with $n$ odd departures on each side. For
each fixed $0<\alpha<1$, pairs with a match of length at least
$\alpha n$ in either record or across records contribute
$O(3^{-n}2^{-a n})$ for some $a>0$ when each pair has weight
$3^n/16^n$. The same estimate applies to the tests of part 2
at dates at most $(1-\delta)2n$ with threshold $\alpha n$
and sufficiently small positive list exponent in $n$. One
may choose the lists separately at each $y$.

## What it does not give

The time $N$ is not an asserted hitting time. The estimates
allow exceptional individual orbits. Divisibility on two
paths is a count over all ordered pairs. Restricting to pairs
tied by a specified relation can remove nearly all the mass.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13844_conditioning_on_initial_parities/_index|L13844 (1),(2)]]
gives the propagation law after the first $m$ bits with the
finite-place rational Subspace Theorem. Take initial length
$m$, step one, base one and the fair reference. Parity lifting
gives the required entropy deficit. Its joint entropy formula
also excludes a long repeat in a family of nearly full entropy.
Take two short disjoint copies inside the match, splitting at
date $m$ if necessary. Before $m$ use the fair reference.
After $m$ use the two future intervals. For one copy on each
side, revealing $r$ initial bits leaves the capacity in that
formula at least $(1-\nu)m-r$, sufficient for a short copy.
The positive margin before the deadline is obtained by taking
only a small initial fraction of the match after separating
overlaps as in Section 3 of the proof.

[[theory/g2_divergence/L14045_entropy_of_scheduled_affine_inputs/_index|L14045]]
gives the largest leading Shannon entropy of affine records
and [[theory/g2_divergence/L14049_renyi_entropy_at_all_dates/_index|L14049]]
treats most translations at several entropy orders.
[[theory/models_computation/tao_power_rate/L14302_entropy_at_one_target/_index|L14302]]
bounds entropy at a common target under bit frequency and
pair hypotheses.
[[theory/g2_divergence/L14402_factor_counts_and_initial_height/_index|L14402]]
bounds distinct factors on a segment of distinct sites.
Here the inverse count avoids the Subspace Theorem and allows
the revealed letters to occupy a sublinear number of intervals
anywhere in the prefix. The divisibility estimate treats
primitive polynomials without a height bound.

## Standing

Author-recorded at tier 0. The [proof](_proof.md) uses
the following input at tier 0.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
bounds inverse multiplicities with the revealed letters
fixed and the other blocks grouped by count.

## How to verify

Keep block length fixed until taking the limit in $m$.
Check that each frozen inverse block costs a factor one.
For overlapping copies check the remaining height after
the lag changes. At each prime remove any common power
after specializing the first polynomial variable.

## Roadmap

The proof gives no explicit saving exponent and leaves
open what can be said at lengths sublinear in $m$.
