---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/modular_remainder_selection/height_test
title: A necessary remainder direction at a qualifying window
desc: |
  Complete constant-remainder planes at one low-score surplus jump
  exceed the rate-five budget over both 5 and 23. A linear remainder
  over 5 repairs the same window with three paid independent integral
  vectors. These are finite family tests, not an asymptotic obstruction.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# A necessary remainder direction at a qualifying window

**Standing.** Author argument and exact finite computation by Plasma AI.
The [construction](construction.md) gives the entire integral family
being tested. The [checker](evidence/_index.md) reconstructs its lattice
and checks the original equations and height inequalities. Its finite
scope does not give an eventual height law.

The hypothesis tested is that a constant remainder R=t in
Q=R-GV always pays a selector at actual low-score surplus jumps.
This has a full legal correction degree and does not assume an exact
integer recurrence. It nevertheless fails even if either of the
required primes may be chosen at the same tested level. A linear
remainder repairs that window, so the failure does not extend to the
whole sign kernel or to the full modular correction construction.

## Literal inputs and their qualifications

The input `evidence/assets/source.json` contains 9217 literal signs,
including a_0. Its first 1711 signs are those of the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/_index|primitive
order-basis control]]. The remaining signs were produced by the stated
64-bit SplitMix recipe; the checker consumes the literal signs, not
a random model or a claim about the generator. The r=570 and r=3072
windows are prefixes of this single input.

At the large window the two primes have the SAME actual jump index.
The complete finite qualifications are:

| r | p | Pre-jump length n | L_p(n) | L_p(n+1) | L_p(3r-1) | Ranks of M_r and its augmentation |
| --- | --- | --- | --- | --- | --- | --- |
| 570 | 5 | 1139 | 569 | 571 | 855 | 570,571 |
| 570 | 23 | 1138 | 569 | 570 | 855 | 570,571 |
| 3072 | 5 | 6142 | 3071 | 3072 | 4608 | 3072,3073 |
| 3072 | 23 | 6142 | 3071 | 3072 | 4608 | 3072,3073 |

For every consumed minimal order L on N terms, the checker supplies
an actual normalized connection C and its numerator P, verifies all
recurrence equations, gcd(C,P)=1, N>=2L-1, and
max(deg C,deg P+1)=L. These facts certify minimality: a smaller
pair would have a cross polynomial of degree below N and order at
least N, hence zero, contradicting coprimality and the displayed
order. The next nonzero discrepancy and (1) of the construction
certify the post-jump lower bound; an explicit connection gives the
matching upper bound. Thus a synthesis algorithm's reported length
is not the sole minimality evidence.

The modular triangular pivot in (3) proves both ranks at the same
prime. At r=3072 the leading coefficients of G are -1 over 5 and
-4 over 23, and the integer first discrepancies are 8 and 526.
At r=570 the corresponding pairs are (-2,-52) and (5,96).
Nonunit leading coefficients and nonzero integer prefix errors are
retained by the construction.

The exact inequality 243^250>2^1981 gives
beta=log_2(243/128)>231/250. For every maximal signed comparison
run, the checker computes the upper numerator
1750R-231(i+k). Its maximum is 14035 at both windows, after scanning
731867 and 21238215 maximal runs respectively. Every subrun has
no larger score than its containing maximal run. Consequently

```text
250 E_r < 14035 < 25r,                r in {570,3072}.
```

The first inequality can be non-strict for the rational upper
numerator but is strict for the actual score, since i+k>0 and
the lower bound on beta is strict. Both windows also satisfy
5 L_p(3r-1)>=6r-5.

The [[theory/g2_divergence/L809_principal_block_certificate/bounded_score_extension|author-proved
bounded-score continuation]] completes this prescribed prefix to one
computable aperiodic source with bounded complete signed scores.
Thus the finite failures are compatible with the eventual low-score
class. That extension supplies no unbounded sequence of bad planes.

## A fixed section fails before the plane does

At r=570 over 5, first set R=t and set the one nonpivot coefficient
of V to zero. Here s=0, so this is deg V<r. Clearing the least
common denominator and primitively normalizing the ORIGINAL Q gives
content 1, coefficient height of 4466 bits, and Q(1)=2 modulo 5.
Therefore its height is at least 2^4465, exceeding 2^(5r)=2^2850.
Every integer point in this one-dimensional section is a multiple of
that primitive generator, so this is a failure of the complete section.

Retaining the legal boundary coefficient v_r gives the complete
rank-two constant-remainder family. An exact integral basis reduction
produces original vectors of respective height bit lengths 2236 and
2237, each with sum 4 modulo 5. Both heights are below 2^2237 and
satisfy H^2<=2^(9r). The one-dimensional failure was caused by
discarding a cancellation variable; it was not a lower bound for
the full plane.

## The complete constant-remainder planes can also fail

For each of the four qualified (r,p) pairs, e=r. The construction
identifies the whole integral constant-remainder family with the
rank-two lattice Gamma_0, including saturation. The checker constructs
it by successive exact congruence intersections; every Euclidean and
Hermite change is verified to be unimodular before its stated
congruence-index scaling. It then reconstructs the ORIGINAL Q
coefficient vectors.

Let u,v be the resulting exact Gauss-reduced basis, with

```text
A=<u,u>, B=<v,v>, C=<u,v>,       A<=B, 2|C|<=A.
```

For any nonzero integer pair (x,y),

```text
||xu+yv||_2^2 >= A(x^2-|xy|+y^2) >= A.
```

Thus A is exactly the squared shortest Euclidean length. In a
coefficient space of dimension 2r+1, the exact inequality

```text
A > (2r+1) 2^(10r)                                    (8)
```

proves H(Q)>2^(5r) for EVERY nonzero Q in the family. This is
an all-vector lower bound, not the height of one chosen generator
or an approximation guarantee for lattice reduction.

| r | p | Basis height bit lengths | Does (8) hold? |
| --- | --- | --- | --- |
| 570 | 5 | 2236,2237 | No; the basis pays the stronger rate 9/2. |
| 570 | 23 | 2874,2874 | Yes. |
| 3072 | 5 | 15771,15772 | Yes. |
| 3072 | 23 | 19199,19199 | Yes. |

At r=3072, choosing between 5 and 23 therefore does not repair
constant-remainder selection: both complete planes fail at the same
actual low-score surplus level. Primitive normalization, a different
integral basis of either plane, and arbitrary integral recombination
are all covered by (8).

## A linear remainder repairs that same window

Keep the r=3072, p=5 source, connection G, pivot block, and full
correction degree. Enlarge only the remainder to R=t_0+t_1 X.
The complete integer-parameter lattice Gamma_1 has rank three.
The same exact reconstruction and a verified unimodular reduction
produce three independent ORIGINAL coefficient vectors with

```text
height bit lengths: 10514,10515,10515,
coordinate sums modulo 5: 3,3,1.
```

Every vector has degree at most 6144 and every coefficient of QF
in degrees 6145 through 9216 is zero. The original heights are
below 2^10515, while 2^((9/2)r)=2^13824. Hence each is a literal
SM(a) witness at this same prime and window. The additional remainder
coefficient pays a real integer cancellation, after reconstruction.
These three vectors do not constitute a full rational kernel span:
that kernel has dimension 3073.

Here the leading coefficient of G is -1. Thus ordinary integral
polynomial division also makes Gamma_1 the whole integral family
with rational remainder of degree at most one on THIS input.
The positive conclusion only needs the displayed integral vectors;
no general nonmonic saturation inference is used.

## Post-mortem and remaining height question

The attempt was to remove the paid exact-prefix seed from the height
supplier, then control the whole constant-remainder correction plane.
The modular construction succeeds algebraically at actual jumps.
The initial source hypothesis fails: the r=570 modular connection
has no rational lift at its pre-jump order. Retaining the modular
prefix errors removes that assumption. A fixed correction section
then fails in height; its omitted boundary coordinate repairs it.
The entire boundary plane subsequently fails at r=3072, at BOTH
primes, despite complete low-score and surplus qualification.

This last failure is the failure of the proposed constant-remainder
height mechanism, not a failure of exact integer lifting. Its complete
shortest-vector certificate rules out searching for another basis or
another point of those same planes at the rate-five price. Reopening
the same family requires a source-coherent favorable-level theorem,
not a revised reduction of the obstructed lattice.

The linear-remainder repair gives a different operation on the same
source and equations. It supports retaining the remainder coefficients
simultaneously. It supplies no reason that any fixed remainder degree
works on arbitrary sources, and increasing the degree alone is not a
height theorem. A further quantitative attack must bound the escaping
minimum in the original norm, or prove occurrence of favorable levels,
with one fixed c<5 on an unbounded subset for each source. No such
estimate is proved here. In particular, neither a determinant-root
heuristic nor a presumed distribution of congruence residues is adopted.

The source-availability and exact-family links are established at
author standing. The hardest source-uniform height link has not moved.
The strong all-level constant-remainder proposal is refuted; the
every-surplus-level assertion about the FULL kernel and the weaker
unbounded selector remain open. The latter has quantifier and rate slack
relative to the tested proposal and is not known equivalent to full
L528. Extension beyond pair balance remains a separate obligation.
