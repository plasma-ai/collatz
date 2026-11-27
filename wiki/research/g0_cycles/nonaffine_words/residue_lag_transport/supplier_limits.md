---
name: research/g0_cycles/nonaffine_words/residue_lag_transport/supplier_limits
desc: "Exact limits of supplier classifications, product identities, finite spacing tests and the ordinary period window."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/residue_lag_transport/supplier_limits

***

Necessary fixed-point identities do not classify every possible constructor.
At odd forcing d prime to 3,
gcd(U_d(z),d)=gcd(z,d), and every returned word f satisfies q(f)|d.
This proves full admission is necessary. It does not require a constructor
to prescribe f before examining the source, nor prove every nondyadic
operation circular. The count-derived odd denominator in
[[research/g0_cycles/nonaffine_words/residue_lag_transport/resonance|adjacent interpolation]]
is one constructive counterexample to that classification.

## Product closure and a false converse

In the [[research/g0_cycles/nonaffine_words/source_admission/product_graph|source-relative product graph]],
a closed unordered state of length ell satisfies
{U^ell(a),U^ell(b)}={a,b}. Hence both factors are periodic under U^(2ell).
If a,b>=3 and ab<=5x/3 at every row, both factor maxima are at most
5M/9. But their actual periods need not be at most the original source
period K. Closed-state existence and this period guard are separate open
inputs. Local row abundance supplies neither.

The converse that existence of a lower-ranked cycle supplies this graph
closure is false outside the least-source domain. For the 3x-1 source
through 17, the complete unclocked theta=2/3 graph has 140 vertices,
23 edges and no cycle, although the lower cycle (5,7) exists. The replay
builds that graph directly from all unordered factors a,b>=3 with
x/3<=ab<=5x/3 and phase advance by two. This does not refute an
ordinary-only sufficient supplier.

## Twisted products: one step and the missing chaining input

For odd x,y,d1,d2 with 3x+d1 and 3y+d2 nonzero, put
z=3xy+d2*x+d1*y. Then

\[
 3z+d1d2=(3x+d1)(3y+d2),\qquad
 U_{d1d2}(z)=U_{d1}(x)U_{d2}(y).
\]

Signed odd-part multiplicativity proves this literal identity; the exact
replay checks 8000 signed and changed-forcing rows. Chaining the same
selected factors would require their images X,Y to satisfy
2XY+d2 X+d1 Y=0, impossible if X,Y>=3 and |d_i|<min(X,Y).
Fresh refactorization does not automatically preserve a selected factor's
literal trajectory. That bridge is open.

If R_n denotes odd starts reaching 1 in at most n accelerated steps,
the proposed R_n twisted-product R_n subset R_(n+1) is false:
x=y=3 reach 1 in two steps, while z=33 takes eight. Unbounded product
convergence is not refuted by this example.

## Numerical determinants need not be cyclotomic factors

D(3,5)=5 divides D(17,27)=5077565 although gcd(17,27)=1 and
(3,5) is not a proportional divisor class. The forcing-5 word

```text
(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5)
```

has actual period seventeen, minimum 187 and maximum 2773. Its phases
187 and 283 have difference with odd part 3; after four literal steps
at forcing 5 this seed reaches the period-three cycle (19,31,49).
Thus native numerical divisor transfer can genuinely change coprime
counts. Neither this transfer nor determinant divisibility supplies the
ordinary source selector.

## Exact spacing repairs and bounded searches

[[theory/g0_cycles/L11652_universal_guarded_convolution/_index|The universal-word guard assertion is refuted]]
by a complete seven-necklace cell, not a failed search. On other words
the old spacing bound can be crude. Writing delta_actual=M-average in
the exact crossing identity gives

\[
 E_j-\delta_{actual,j}=Y_{\sigma(j)}-M.
\]

Its sharpened guard is exactly max Y<M+2. This helps assess rank but
does not add an admission theorem. Three deterministic samples at counts
(17,27), seeds 1,2,3 in the retained generator, have respectively
1204,1128,1016 nonnegative D-unit certificates to the balanced target.
All fail the old guards and satisfy the actual-spacing guard. Seed 29
has none in its 1951 proposals. These are rational samples and bounded
proposal lists, not ordinary coverage or absence theorems.

The two/three-tap dyadic test uses shifts 0 through 4, includes shift 0,
normalizes its coefficient to 1, and takes all other relative powers
2^b with -6<=b<=6: 1066 rules per word. It finds no new target on
twenty deterministically sampled words at each of (20,32),(29,46),(41,65).
It succeeds on the retained odd-denominator-13 control, but fails on the
prime control and one eight-letter binary control. The latter already
has a verified full-support dyadic certificate with carries
(14,11,7,12,11,0,10,15), replayed here. Thus the small-tap absence
does not classify full-support dyadic operations.

The full-support logarithmic proposal test on two further samples per
count cell rejects every proposal at its exact dyadic-denominator test.
Its finite proposal counts are 2660,2665; 5774,5762; and 11589,11589.
These counts describe the tested generator, not all carries or coefficients.

Exhaustion of primitive necklaces in cells (6,10),(10,16),(12,20)
gives 20,497,6288 words. Cancellation of the upper half factor
E=2^(A/2)+3^(K/2) occurs on zero, zero and two respectively. Neither
of the latter two has full ordinary admission, constant odd mass, or a
success in the 1066-rule test. A single factor's cancellation is not the
two full source cancellations.

The 164 retained native sources also pass 656 full-modulus reindexing
checks using four coefficient vectors per source, including nondyadic
units. These checks construct no new target word and claim none.

## Passive padding and the ordinary finite floor

For components following fixed phase schedules, with weights transported
solely by relative prefix-clock increments and never reset, traversing
a common period changes a weight ratio by the power of two given by the
difference of accumulated clocks. Periodic nonzero ratios therefore
require equal slopes A_i/K_i. The ordinary fixed point has slope 2.
For a negative unit cycle write x=-u; multiplying its literal equations
gives 2^A=product(3-1/u)<3^K. Such cycles have slope below log2(3).
Neither passively pads the slope of a nontrivial positive ordinary cycle.
This argument does not cover state-dependent resets or forcing corrections.
Similarly, a repeated affine multiplier comparison requires the same
nonzero slope at both occurrences; distinct residue pieces need not
have that slope.

The finite ordinary floor is replayed directly: all 165375 odd starts
below B=330750 reach 1. A nontrivial ordinary cycle must therefore have
every phase at least B. Multiplication of its equations gives

\[
 3^K<2^A\le(3+1/B)^K.
\]

For each 1<=K<=1635 let a=bit_length(3^K), the smallest integer with
2^a>3^K. Exact integer arithmetic verifies
(3B+1)^K<2^a B^K, contradicting the product window. The first K
where this particular comparison fails is 1636, with a=2593. Thus the
finite input gives K>=1636, without an external logarithmic-form theorem.
It does not select a word or a transformation at that period.
