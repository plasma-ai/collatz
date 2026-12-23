---
name: theory/g2_divergence/L14369_rational_valuation_rank_in_short_intervals
desc: |
  On a fixed orbit missing one, shifted corrections at unit
  gaps have rational valuation rank of order N/sqrt(log N)
  in one short interval. Odd inputs leading to a large endpoint
  satisfy the analogous bound in terms of its binary height.
  The bounds do not establish the same ranks modulo each prime.
tags: []
sources: []
id: L14369
statement: |
  Use T(y)=y/2 for even y and (3y+1)/2 for odd y on positive
  integers. Logs are binary. For a list Z of nonzero integers
  let r be the rank over Q of (v_p(abs(z))) with columns z in Z
  and rows indexed by primes p>3. Let R be the product of the
  primes with nonzero rows, each taken once. Put w(D)=D/sqrt(log D).
  In both cases below r >> w(D) and log R >> D sqrt(log D),
  with absolute constants, even after deleting any o(w(D)) prime
  rows and omitting those primes from R.
  (1) Fix a positive odd x never reaching one. Put x_0=x,
  g_i=v_2(3x_i+1), 2^g_i x_(i+1)=3x_i+1, h_i=sum_(j<i) g_j,
  E_i=2^h_i (x_i-1)-3^i x. For every sufficiently large integer
  N depending on x, take D=N. Some interval I of O(w(N)) consecutive
  shortcut dates in [0,h_N) gives the bounds for the list of E_i
  with N/8<=i<N, g_i=1 and h_i in I.
  For any fixed positive odd x let R_N(x) use all E_i with
  0<=i<N and g_i=1, with no prime deletions. Then x reaches one
  iff liminf_(N->infinity) log R_N(x)/(N sqrt(log N))=0.
  (2) For all sufficiently large integers M take D=log M and
  W=floor(w(D)). For any positive start y<=M with T^W y=M the
  bounds hold for the list of odd inputs among T^t y, 0<=t<W.
  No intermediate upper bound is required.
  [map: positive shortcut T and its odd returns]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:34:36Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14369_rational_valuation_rank_in_short_intervals

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14369_rational_valuation_rank_in_short_intervals/_proof|_proof]]: Recover power sums from equal products by reduction modulo
a power of two or by a real logarithm. Interpolation at the
next few dates separates multiplicities. Count products using
a basis of prime valuation rows.

***

**One short interval supplies a rational valuation rank comparable
to its length.** The integers counted are shifted corrections on a
fixed orbit missing one, or the odd inputs themselves on the way
to a large endpoint.

## Statement

Use $T(y)=y/2$ for even $y$ and $T(y)=(3y+1)/2$ for odd $y$ on
positive integers. Logs are binary. For a list $Z$ of nonzero integers
form the matrix with one column $(v_p(|z|))_{p>3}$ per entry $z$,
where $p$ runs over primes. Let $r$ be its rank over $\mathbb Q$
and $R$ the product of the primes with nonzero rows, each taken once.
Put $w(D)=D/\sqrt{\log D}$. In both settings below,
$$
                 r\gg w(D),\qquad \log R\gg D\sqrt{\log D}.       \tag{1}
$$
The implied constants are absolute. Both bounds persist after
deleting any $o(w(D))$ prime rows, even chosen after seeing the
list, with $R$ formed from the remaining rows.

**Shifted corrections.** Fix a positive odd $x$ never reaching one.
Write
$$
 x_0=x,\qquad g_i=v_2(3x_i+1),\qquad 2^{g_i}x_{i+1}=3x_i+1,
$$
$$
 h_i=\sum_{j<i}g_j,\qquad E_i=2^{h_i}(x_i-1)-3^i x.
$$
Thus $x_i=T^{h_i}x$ and $g_i$ is the gap **out of** $x_i$.
For every sufficiently large integer $N$ depending on $x$, take
$D=N$. There is an interval $I$ of $O(w(N))$ consecutive shortcut
dates in $[0,h_N)$ such that (1) holds for
$$
                  Z=(E_i)_{N/8\le i<N,\ g_i=1,\ h_i\in I}.
$$
This includes paths entering an additional cycle and requires no
rate of growth.

**Odd inputs.** For every sufficiently large integer $M$ take
$D=H=\log M$ and $W=\lfloor w(H)\rfloor$. If $1\le y\le M$ and
$T^W y=M$, then (1) holds for
$$
                   Z=(T^t y)_{0\le t<W,\ T^t y\ {\rm odd}}.
$$
Values inside the interval may exceed $M$. This applies at a large
cycle maximum and at all sufficiently high records from a fixed start.

## What it says

For any fixed positive odd $x$, take $R_N(x)$ to be $R$ for all
$E_i$ with $0\le i<N$ and $g_i=1$, without deleting any prime
rows. The empty product is one. Then
$$
 x\ \text{reaches one}\quad\Longleftrightarrow\quad
 \liminf_{N\to\infty}\frac{\log R_N(x)}{N\sqrt{\log N}}=0.        \tag{2}
$$
Once the orbit reaches one, every subsequent odd gap is two.
Otherwise the single interval in (1) gives a positive lower bound
on the quotient for all large $N$.

## What it does not give

The prime product is over the entire list. The proof gives no
comparable radical bound for an individual entry. Rational rank
alone gives neither rank of the same order modulo each prime
nor an integer right inverse for a basis of rows. The shifted
corrections on an additional cycle still depend on the date,
even when the odd inputs repeat.

## Comparison

[[theory/g2_divergence/L13895_odd_return_square_classes/_index|L13895]]
gives a square-root scale lower bound for binary rank using the
square classes of $|xE_i|$ away from three.
[[theory/g2_divergence/L14110_simultaneous_ranks_of_odd_return_corrections/_index|L14110]]
controls prime field ranks on groups of $O(\sqrt N)$ nearby
unit gaps and obtains unit Smith factors under gap hypotheses.
Ranks of separate groups need not add. Here the rational rank
bound comes from counting products on a single larger group.

[[theory/g2_divergence/L13900_integral_visitor_records/_index|L13900]]
compares a fixed number of visitors to a common target under
arithmetic hypotheses. The first bound here varies the date for
one start. [[theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_index|L14036]]
relates the number of odd sites in a least period to their prime
support. The second bound here uses only the final $W$ steps and
allows a nonperiodic segment.

## Standing

Author-recorded at tier 0. The statement and argument come from
working notes on products along odd returns. Two Astra readers,
independent of the writer of the notes and the author of this
card, each checked both cases. The author derived both product
tests, the rank count and both interval estimates here. No
independent verification record is filed.

**Dependency roles.** The proof is elementary and self-contained.
The four claims above serve only for comparison.

## How to verify

In the [[theory/g2_divergence/L14369_rational_valuation_rank_in_short_intervals/_proof|proof]],
check separation at equal total degree, then retain the product
sign and valuations at two and three in the count. In the first
application check the gap at the earlier of two dates. In the
second check the odd count on the entire interval before choosing
a shorter block.

## Roadmap

An upper estimate giving the right side of (2) for every fixed
odd start would suffice for convergence. The rank bounds give no
such estimate.
