---
name: theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors
desc: |
  Exponentially many primitive words of one weight in distinct
  rotation classes have numerators divisible by the same large
  divisor of the return denominator. The rational cycles are
  negative. The count beats the proposed polynomial allowance.
tags: []
sources:
  - "J. C. Lagarias, The set of rational cycles for the 3x+1 problem, Acta Arith. 56 (1990), p. 47, Equidistribution Conjecture (4.2a) and (4.2b)."
id: L14497
statement: |
  Put theta=log_2 3 and let p0 in (1/theta,1) solve
  H_2(p0)+2 theta p0=3 for binary entropy H_2. For each fixed
  2 theta p0/3<alpha<theta there are coprime integers b>a>=3
  and eta>max(0,1-alpha) such that for every sufficiently large
  n divisible by ab there are 1<=k<n and M prime to six with
  M dividing 3^k-2^n>0 and log_2 M=alpha n+O(1). At least
  2^(eta n) primitive binary words of length n and weight k,
  pairwise inequivalent under rotation, have distinct
  N(w)=sum_(i:w_i=1) 2^i 3^(number of later ones) divisible
  by M, indexing from zero. They give distinct negative rational
  cycles of least period n with reduced denominators exceeding
  one and dividing (3^k-2^n)/M. At alpha=1 both M<2^n and
  M>2^n are possible, allowing different k. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T07:20:02Z
updated: 2026-12-26T05:14:24Z
---

# theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_proof|_proof]]: Vary blocks on two coprime periods. Both geometric sums
contain the same divisor. Two exchanged bits identify the
block boundaries and force a factor in the reduced denominator.

***

**The zero residue class alone violates both proposed bounds
of Lagarias, even with a modulus dividing the return denominator.**

## Statement

For a binary word $w$ of length $n$ and weight $k$ put
$$
 N(w)=\sum_{0\le i<n:\,w_i=1}2^i3^{\#\{j>i:w_j=1\}},
 \qquad D=2^n-3^k.
$$
Put $\theta=\log_2 3$ and let $H_2$ denote binary entropy.
Define
$$
 H_2(p_0)+2\theta p_0=3,\qquad 1/\theta<p_0<1,\qquad
 \alpha_0=2\theta p_0/3.
$$
The root is unique and $0.689<\alpha_0<0.690$.

Fix $\alpha_0<\alpha<\theta$. There are coprime integers
$b>a\ge3$ and a constant $\eta>\max(0,1-\alpha)$ with the
following property. For every sufficiently large multiple $n$
of $ab$, some common weight $1\le k<n$ and positive modulus
$M$ satisfy
$$
 D<0,\qquad M\mid |D|,\qquad \gcd(M,6)=1,\qquad
 \log_2 M=\alpha n+O(1).
$$
At least $2^{\eta n}$ primitive words of that length and
weight, pairwise inequivalent under rotation, give **distinct**
$N(w)$ divisible by $M$. Primitive means not a proper power.
These words give distinct negative rational cycles of least
period $n$ under the shortcut map. Their reduced denominators
exceed one and divide $|D|/M$.

For $\alpha=1$ one may take any
$0<\eta<H_2(4/(3\theta))/4$. On the same lengths one may
take $M<2^n$ or $M>2^n$, choosing the weights separately.

## What it says

The [[../library/lagarias_1990_rational_cycles/_index|Equidistribution Conjecture]],
page 47, (4.2a) and (4.2b), proposes an upper bound
$n^C\max(1,2^n/M)$ on any residue class of word numerators
over all weights. Here even the count of rotation classes
exceeds that bound for every fixed $C$ along the stated
lengths. The strict inequality on $\eta$ absorbs the polynomial.

## What it does not give

The divisor $M$ need not be the full gcd. Section 5 shows how
the reduced denominator can vary even at fixed $n,k,M$.
The examples give no positive or integer cycles. For $D>0$
the rotation estimate at the end of the proof bounds the
zero class at fixed positive weight by
$n^2 2^n/(3M)$ when $M\mid D$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14300_large_classes_of_word_numerators/_index|L14300]]
already refutes both bounds over a larger exponent range
and for every sufficiently large length. Its construction
gives a nonzero residue and $M\nmid D$. Here the two extra
requirements $M\mid N(w)$ and $M\mid D$ hold together.

[[theory/g0_cycles/L1143_decorated_denominator_family/_index|L1143]]
already gives a large numerator divisor by dividing out
the least common multiple for two periods.
[[theory/g0_cycles/L13061_paired_rational_period_superposition/_index|L13061]]
superposes periodic patterns. The
[[theory/g0_cycles/L14456_critical_products_and_cancellation/_proof|L14456 proof]]
uses coprime periods for exchanges and bounds moments for
$D>0$. [[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_index|L13715(b)]]
also assumes $D>0$. Here varying the blocks in every phase
of the longer period gives the exponential count at one
prescribed modulus scale on the negative side.

**The search behind "new".** The ledger, word numerator
chapter, research pages and library were checked for the
Lagarias conjecture, zero classes, cycle divisors and
superposition of periods. This comparison is internal.
No outside priority claim is made.

## Standing

Proved at tier 0. The coprime periods and entropy threshold
come from a construction with a unique long run of zeros.
The [proof](_proof.md) detects two exchanged bits by comparing
a rotation. The remaining blocks can be any distinct words
of one weight.

**Dependency roles.** The cited results give context only.
The proof derives the divisibility and counting estimates
directly.

## How to verify

Check the gcd of the two geometric sums, compare each word
with its shift by $bm$ letters for $m=n/(ab)$, then count
ordered tuples up to cyclic shift. Section 5 gives integer
comparisons for the threshold and examples on both sides of
$2^n$.

## Roadmap

The construction leaves the endpoint $\alpha_0$ undecided.

The [[research/models_computation/tao_power_rate/exact_cycle_denominators|research note on exact denominators]]
proposes a count of classes with full gcd exactly $M$ and
a distribution for the extra cancellation in this family.
