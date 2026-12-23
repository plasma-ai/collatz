---
name: theory/g2_divergence/L14337_sparse_arrivals_at_ternary_pairs
desc: |
  Only polynomially many pairs in a ternary band can receive
  both members of a source pair within a given time,
  uniformly over all source levels. At each fixed positive
  ternary valuation the meeting test is equivalent to full
  convergence, yet no tested pair admits any such arrival.
tags: []
sources: []
id: L14337
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. A level m
  pair is (z,z+A) with A=3^m and A<=z<2A, m>=0 integral.
  Let N(A,K) count distinct z for which some level n pair,
  n>=0 arbitrary, reaches these two sites in either order at
  integer dates 0<=i,j<=K with i+j>0. The source may be the
  target. For integer K>=0 put Q=1440(2K+1)^15. Under the
  effective measure of L328,
  N(A,K)<=8(2K+1)(K+1)^6(72KQ+2K+1), and N(A,0)=0.
  Put h=H_2(log_3 2) for binary entropy. Uniformly for all
  these A and K>=1, N(A,K)<<K^(1+s h) min(K,1+log_2 A)
  with s=13.3 under L328. The same estimate with s=7.616
  assumes separately Rhin's 1987 Proposition, display (8),
  with no numerical threshold specified.
  Independently of those inputs, for each fixed integer e>=1,
  all positive starts reach one iff for every pair with m>e
  and v_3(z)=e the paths from z and z+A meet at some two
  nonnegative dates. No pair in this test admits a source
  as above at any finite dates. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-23T00:43:15Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14337_sparse_arrivals_at_ternary_pairs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14337_sparse_arrivals_at_ternary_pairs/_proof|_proof]]: Encode the least site for an explicit cap. For the entropy
bound weight all occurrences by reciprocal size, locate them
using the two slopes and count forward words. An elementary
descent within each valuation class proves the meeting test.

***

**The number of targets reached from ternary pairs by a fixed
deadline has a bound independent of the target level.** Unlimited time
leaves out a family of pairs whose meetings would suffice for
convergence.

## Statement

On positive integers use $T(2x)=x$, $T(2x+1)=3x+2$. For an
integer $m\ge0$ put $A=3^m$. A level $m$ pair is $(z,z+A)$
with $A\le z<2A$. Count $z$ once in $N(A,K)$ if there is
a level $n$ pair $(u,u+3^n)$, $n\ge0$, with
$$
 \{T^i u,T^j(u+3^n)\}=\{z,z+A\},\qquad
 0\le i,j\le K,\qquad i+j>0 .
$$
The dates and $K$ are integers. Both orders are allowed. A
genuine return from the same pair qualifies.

**Explicit bound.** $N(A,0)=0$. For $K\ge0$, under L328 set
$Q=1440(2K+1)^{15}$. Then
$$
 N(A,K)\le8(2K+1)(K+1)^6(72KQ+2K+1).                     \tag{1}
$$

**Entropy bound.** Put $\beta=\log_3 2$ and
$h=-\beta\log_2\beta-(1-\beta)\log_2(1-\beta)$.
Uniformly in $m\ge0$ and $K\ge1$,
$$
 N(A,K)\ll K^{1+sh}\min(K,1+\log_2 A).                   \tag{2}
$$
One can take $s=13.3$ under L328. Taking $s=7.616$ instead
uses the separate asymptotic bound in display (8) of Rhin's
1987 Proposition. Its threshold is unspecified. The implied
constant in each case is independent of $A,K$.

**Meeting test.** Fix any integer $e\ge1$. Without any
Diophantine input, every positive start reaches one if and
only if for every level $m>e$ and every pair with $v_3(z)=e$,
there exist $a,b\ge0$ with $T^a z=T^b(z+A)$. None of these
pairs contributes to $N(A,K)$ for any $K$.

## What it says

If a source pair reaches a target pair then their meeting
questions have the same answer, since removing finite initial
segments preserves intersection of the forward paths.
For $K\le A^\rho$ with $0\le\rho<1/(1+sh)$ fixed, (2) gives
a power saving over the $A$ possible targets. A failure of
convergence would force nonmeeting pairs at arbitrarily high
levels that no source pair can reach.

## What it does not give

The bounds count targets whether or not their paths meet.
They give no lower bound for the number of nonmeeting targets
prime to three that would admit incoming pairs. In particular,
a lower bound on the number of nonmeeting pairs alone cannot
be compared directly with (2).

## Comparison

[[theory/g2_divergence/L14042_ternary_displacements_at_short_clocks/_index|L14042]]
counts residues of input displacements under a lag and size
bound. [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
compares the sites and adjusted odd counts of affine starts
at one common date. Here the two dates may differ and the
count takes the union over all source bands. The parity count
in [[theory/models_computation/tao_power_rate/L13904_matching_two_intervals/_proof|L13904, Section 4]]
uses distinct sites of one path. The weighted count here
allows repeated sites on both paths.

## Standing

Author-recorded at tier 0. The statement and arguments come
from working notes on arrivals at ternary pairs. Two Astra
readers independent of the writer and of the author of this
card checked the scope of the explicit bound, the entropy
argument and the fixed valuation test. The author derived
both counts and the meeting test here. The logarithm estimates
are imported. No independent verification record is filed.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
at tier 1 gives the effective measure for $\log_2 3$ used in
(1) and in (2) with $s=13.3$. Its derivation uses display (7)
of [[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition on page 160]].
Only the alternative $s=7.616$ uses display (8), with
coefficients zero, minus a nearest integer to $r\log_2 3$,
and $r$. The library checked the statements and did not
verify the source proofs.

## How to verify

In the [[theory/g2_divergence/L14337_sparse_arrivals_at_ternary_pairs/_proof|proof]],
check the two eliminations when one date is zero. For (2)
count one witness per target, keeping the remaining duration
and landing side of each occurrence. Measure the short
window forward from that occurrence. For the meeting test
check both halves of the band and the exact valuation after
halving.

## Roadmap

For a contradiction from (2) it would suffice to force
$A^{1-o(1)}$ distinct nonmeeting targets with incoming paths
by $A^\rho$ at arbitrarily large levels on failure of
convergence, for some fixed $\rho<1/(1+sh)$. The valuation
test shows why requiring an incoming pair for every failure
would lose necessary cases.
