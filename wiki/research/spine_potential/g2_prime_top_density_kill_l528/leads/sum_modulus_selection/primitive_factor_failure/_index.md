---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_factor_failure
title: Primitive factor height and first-discrepancy exclusion
desc: |
  A short multiple gives an exponential bound for its primitive factor.
  A first discrepancy not divisible by 256 then excludes a fixed rational
  value along unbounded exact prefixes. Source occurrence remains open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Primitive factor height and first-discrepancy exclusion

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

***

**Standing.** Author-recorded argument by Plasma AI, tier 0 through
[[theory/g2_divergence/L806_primitive_factor_first_failure/_index|L806]].
It pays the primitive-factor height in the principal branch of the
division-at-one reduction. It does not supply that reduction's short subspace or
the required first-discrepancy condition for every residual source.

## The precise supplied object

Let a_j be signs, F(X)=sum a_j X^j, alpha=128/243 and
F_2=sum a_j alpha^j in Z_2. A sufficient input at level r is a
primitive integer polynomial G with

```text
1<=deg G<=r+1, G(0)!=0, G(1)=0,
[GF]_j=0 for r+2<=j<=3r,
0!=q in G Q[X], deg q<=2r, ||q||_infinity<=2^r,
N=min{j>=3r+1:[GF]_j!=0} finite,
256 does not divide delta=[GF]_N.                         (1)
```

For a source that is not eventually periodic, the finite failure
follows from the preceding exact recurrence: otherwise a finite
sign state determines its successor forever and eventually repeats.
The divisibility condition in (1) does not follow from that argument.

One proposed source of G is a short integral rational spanning
family of the entire space

```text
S_0={q:deg q<=2r, M_r q=0, q(1)=0},
M_r[i,k]=a_(2r+1+i-k).
```

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evaluation_division/_index|division-at-one
argument]] starts with r independent integral vectors spanning all S_0,
of height at most H. It either completes the full kernel at height
4r^3H^2 or proves S_0=G Q[X]_(<=r-1) with exactly the degree,
sum-zero and zero-interval conditions in (1). At an actual qualifying
jump with E_r<r/10 it also proves that G(0) is a unit at the same
prime, hence is nonzero. Any nonzero supplied vector is then the
required short multiple. No coefficient elimination or change-of-basis
height is needed. The complete short S_0 remains a supplied hypothesis;
large dimension alone or a modular recurrence does not provide it.

## The factor budget is exponential

Write q=Gf. Primitivity makes f an integer polynomial. Multiplicativity
of Mahler measure, M(f)>=1, expansion by roots, and the circle
root-mean-square bound give

```text
W=||G||_1 <= 2^(deg G) M(G)
          <= 2^(r+1) M(q)
          <= 2^(r+1) sqrt(2r+1) ||q||_infinity.             (2)
```

The [[theory/g2_divergence/L806_primitive_factor_first_failure/_proof|proof]]
derives every inequality needed here. This is the classical factor
bound recorded in [[../library/abbott_2009_bounds_factors_zx/_index|Abbott,
section 3.2, page 7]]. The source's statement is checked; its original
proof is not used as a premise here.
Its use is an upper bound for the primitive factor, not a claim that
factors are no taller than their multiples. A Cramer estimate with
quadratic logarithm therefore does not describe the necessary cost
of this extraction.

## A different consumer from the modular first-failure selector

Use the relation with weight g_k at position r+2-k. Its length of
exact agreement is R=N-r-2>=2r-1, its last position is r+2 and its
first discrepancy is delta. Every later discrepancy is even because
G(1)=0. Consequently 256 not dividing delta gives
1<=v_2(delta)<=7 and a unique least-valuation term in the 2-adic
relation value.

If F_2=u/v with integers u,v and v!=0, the integral peeled tails
of that rational value then give

```text
2^(7R+v_2(delta))
 < W(243/128)^(r+2)(|u|+(243/115)|v|),
|u|+(243/115)|v| > 2^(12r-9)/(sqrt(2r+1)||q||_infinity).
                                                               (3)
```

With ||q||_infinity<=2^r, the lower bound tends to infinity at
unbounded r of one fixed source. This proves conditional irrationality.
If complete short S_0 spaces are supplied at unbounded eligible levels,
the division construction either gives SM(b) at unbounded levels or
has the principal form at all sufficiently large supplied levels.
In the latter case, (3) applies if the first-discrepancy guard holds
at unbounded principal levels. Neither the short-space supply nor
that occurrence of the guard has been proved.
In the original-sign application the candidate U/I.5/SM0 interface
would assign a rational F_2 to a positive realizer, so (1) at
unbounded levels would exclude that realizer. Those candidate
premises retain their own standing.

L805 has a different output: an integral selector at a new actual
full/untrapped 5-or-23 jump, with height and modular escape together.
It needs the first discrepancy to be a unit at that prime and its
whole W/T16 bound. Equation (3) supplies neither that jump nor that
selector. Its first-discrepancy test is 2-adic, and its factor budget
allows exponentially growing W. A checked control has W=2^17 and
fails the first T16 inequality while satisfying the new test; it
is only a control of the two interfaces, not a qualifying source.

The retained literal long prefix from L805 has r=8192, degree G=8192,
height one, W=8, N=24577 and delta=2. The new evidence reconstructs
that word and checks the entire zero interval. It does not replay
its separate modular ranks or collision certificate.

## What remains and what the tests decide

The surviving sufficient input is unbounded supply of (1) for each
source in the low-collision residual. Two obligations remain: obtain
the short full S_0 family or another short multiple with its exact
prefix, and prove noncancellation at suitable first failures. A
5-or-23 unit is not a bound on the 2-adic valuation. Primitivity of
G and finiteness of N are also insufficient as algebraic arguments.

The guard has a real purpose. For the rational sign source with one
flipped coefficient, G=(243X-128)(1-X) has a first discrepancy of
valuation eight, but the entire evaluated relation is zero. This
source has long collisions and its displayed G is not a generator
of the complete principal space. It is not a counterexample to (1)
on the qualifying class. It only prevents dropping the guard from
the stated relation theorem.

The next source test must preserve the complete principal space,
the short-multiple height and actual low-collision qualifications.
A proof can instead supply a later finite block whose 2-adic sum
has a uniquely determined finite valuation, but that is a new
noncancellation obligation. No such source-uniform argument is
established here. The original selector, the extension beyond pair
balance, P5 and full L528 remain open.
