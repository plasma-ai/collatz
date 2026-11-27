---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/conditioning
desc: Haar coefficient estimates must charge only new ternary digits and do not imply a pointwise H1 supplier.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/conditioning

***

Group reverse letters into E^(k-1)O, k>=1. Its coefficient is 2^k/3.
A fixed q-block word is legal on one residue modulo 3^q, hence has
normalized ternary Haar measure 3^(-q). The exact block series is

```text
M(theta) = sum_(k>=1) (1/3)*(2^k/3)^(-theta)
         = 3^(theta-1)/(2^theta-1).
```

It equals one at theta=1,2 and is strictly below one between them,
by strict convexity of log M. For F>1, if N_F counts formal words
with inverse coefficient P<=1/F under an unconditioned Haar endpoint,
then, for 1<theta<2,

```text
E N_F <= F^(-theta)*M(theta)/(1-M(theta)).
```

Allowing terminal inverse evens multiplies this by
1/(1-2^(-theta)). Taking theta=2-1/log F for large F gives
O(F^(-2)log F), since M'(2)>0 follows from 27>16.
This is a coefficient count. Even 3->5 has coefficient 2/3, unequal
to source ratio 3/5. [[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924]] supplies a uniform
bounded-factor comparison on distinct positive paths, conditional on
L6000; it does not alter the probability space.

## Conditioning on the original word

Let the actual original prefix satisfy 2^b*y=3^s*n+c_w. An incoming
word of length L, with S odds and carry c_p, has full guard

```text
3^S divides 2^L*(3^s*n+c_w)-2^b*c_p.
```

For S<=s this is a fixed compatibility condition. For S>s, after
compatibility at the first s digits, it selects one residue of n
modulo 3^(S-s). A prescribed binary cylinder has ternary-unit step.
The compatible conditional density is therefore 3^(-max(S-s,0)),
as in [[theory/g1_tower/L3903_word_conditioned_conductor_measure/_index|L3903]],
not 3^(-S). The elementary family

```text
w=111100, p=11101,
n=15+64q, y=20+81q, u=7+32q, q>=0
```

has literal T^6(n)=T^5(u)=y and 0<u<n. The incoming conductor is
81 dividing 32y-73: density 1/81 unconditionally, one on that
original cylinder. It is an affine counterexample to unchanged
conditioning, not an H1 family. The lost factor can grow like 3^s;
3^s/(3^s/2^b)^2=4^b/3^s>=(4/3)^b.

## A bound after the complete matching cut

For the complete block words of
[[theory/g1_tower/L3909_deep_block_odd_budget_barrier/_index|L3909]],
the matching-odd bank has unshifted form

```text
x_B=2^j*n+C, j>=0, 0<=C<(227/115)*2^j-1.
```

At j=0 only C=0 is possible. At j>=1 the cut ends in an inverse
odd step, so C is positive odd. The number M_j of cone types is
at most 2^j, independently of the old prefix length. This is an
overcover, not a claim that every cone type is an available bank.

An extra q-odd word has k_i>=1, L=sum k_i, full price
lambda=2^(j+L)/3^q, and exact guard

```text
3^q divides 2^(L+j)*n+2^L*C-c.
```

Its coefficient of n is a ternary unit, so its density is 3^(-q).
Let N_J count all strict-price types with lambda<1 and j>=J,
under Haar measure on n, conditionally on at most a fixed original
binary cylinder. Count each bank/word type once across endpoints.
Linearity of expectation, without independence, gives

```text
E N_J <= M(theta)/(1-M(theta))
         *2^(-(theta-1)*J)/(1-2^(-(theta-1))),  1<theta<2.
```

At theta=3/2 this is strictly below (133/2)*2^(-J/2):
M(3/2)<19/20 follows from 2*1444^2<2049^2, while
1/(1-1/sqrt(2))=2+sqrt(2)<7/2. Optimizing theta towards two
gives O((J+1)*2^(-J)). Further restriction to a ternary class
modulo 3^h can cost up to 3^h. The necessary least-source condition
n!=2 mod3 costs at most 3/2. There is no uniform bound after
conditioning on all digits of one actual H1 source.

At finite q the strict-price word count for one type is
binom(floor(log2(3^q))-j,q), zero if the upper argument is below q.
This follows by summing positive compositions of L. The
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/evidence/_index|symbolic guard check]] covers 832 pairs,
j<=4 and q<=7. The partial expectations are respectively
986/729, 239/729, 31/243, 77/2187, 5/729. The infinite bound uses
the series proof, not that truncation.

## Tail summability and its limit

A divergent positive orbit has distinct values y_b. With
m_B=min_(b>=B)y_b, for m_B>=2,

```text
sum_(b>=B)(n/y_b)^2 <= n^2*sum_(r>=m_B)r^(-2)
                    <= n^2/(m_B-1) -> 0.
```

Even a valid conditional expectation estimate with vanishing tails
would not exclude earlier mergers: a countable first-event partition
can have vanishing tail probabilities and total probability one.
The least-source argument needs one donor, not infinitely many fresh
donors. Neither an averaged exponent nor this tail sum is a barrier
to all source-descent methods.

The signed 3x-1 formal coefficient series is identical, but its cycles
fail the distinctness and H1 assumptions. For multiplier five the
series is 5^(theta-1)/(2^theta-1), with roots one and another in (0,1);
the near-one formal bound is O(F^(-1)log F). A growing sequence of
distinct integers need not have a summable reciprocal series, and
L6000 supplies no multiplier-five replacement. These counts are not
pointwise orbit laws for either control.
