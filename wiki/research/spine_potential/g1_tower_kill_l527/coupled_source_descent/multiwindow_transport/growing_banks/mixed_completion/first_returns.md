---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/first_returns
desc: Full mixed-head transport and a complete numerical first-return representation with unbounded odd counts.
tags: []
sources: []
created: 2026-10-28T01:15:06Z
updated: 2026-10-28T01:15:06Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/first_returns

***

## Whole-head state

Use Y=n+1 and shifted branches F_1(Y)=3Y/2, F_0(Y)=(Y+1)/2.
For an actual original word w of length t and odd count s, and an
incoming word v of length L and odd count S, retain

```text
2^t F_w(Y)=3^s Y+C_w,
2^L F_v(U)=3^S U+C_v,
U=[2^(L-t)*(3^s Y+C_w)-C_v]/3^S,
lambda=2^(L-t)*3^(s-S).
```

Every state must satisfy full divisibility and literal positive integer
guards. Numerical descent is 2<=U<Y; the separate completion-price
consumer asks lambda<1, or lambda=1 with U<Y. Neither an affine shadow
nor a local price replaces these tests.

Prepending a word h with length ell, odd count q and shifted carry C_h
gives the exact transition

```text
L' = L+ell,              S' = S+q,
C_v' = 2^ell*C_v+3^S*C_h,
U' = (2^ell*U-C_h)/3^q,
lambda' = lambda*2^ell/3^q.
```

This follows by substituting F_h into F_v. The complete incoming odd
denominator remains 3^(S+q). An integral endpoint and an integral
source force intermediate integrality through the intersection of
Z[1/2] and Z[1/3]; the individual branch congruences then force the
literal word. Positivity must still be retained.

At any matching cut p of the original, let s_p count original odds
before the cut and let Y_p=F_(w[0:p])(Y). An equal-odd suffix bank
B=2^j Y_p+b followed backward by the mixed prefix h has

```text
U=(2^ell*B-C_h)/3^q,
lambda=2^(ell+j-p)*3^(s_p-q),
S=s-s_p+q.
```

Stopping at every cut includes S<s as well as positive excess. At p=t
the initial bank is the actual endpoint itself, so arbitrary mixed
prefixes already contain all incoming heads. Appending a common future
to both words preserves U, lambda and the excluded guard; passive
continuation supplies no new admission.

## Complete numerical returns

In ordinary coordinates, reverse an endpoint x using

```text
x -> 2x,
x -> (2x-1)/3  when x=2 mod3.
```

Group a reverse chain of a even steps and one odd step into
(2^(a+1)x-1)/3. For x=2 mod3 the exponent a is even; for
x=1 mod3 it is odd. A multiple of three has only doubling
predecessors and cannot reach a smaller positive source.

A first numerical return from x ends at y<x, with every previous
reverse state at least x. Its final inverse step must be odd. A
finite legal inverse path to u<n<=x factors at its successive new
minima into such returns, stopping once it crosses n. Conversely,
concatenating literal return words gives a full incoming word. This
proves completeness for numerical descent while keeping all branches.
Each path has finitely many record minima because they are decreasing
positive integers. It need not have a bounded number of odd steps
between consecutive records.

For a declared remaining odd budget r, shifted values contract by at
most (2/3)^r: even inverse steps only increase them. Thus a state z
cannot reach ordinary y<n if

```text
2^r*(z+1) >= 3^r*(n+1).
```

This inequality also bounds the even padding a before each inverse
odd step, since its new value increases with a. It makes each fixed
odd-budget search finite without imposing a clock or height cutoff.
An initial chronological even prefix can be removed: its image is an
even smaller positive source with the same remaining odd count. Hence
this enumeration loses no witness to numerical descent.

Keeping all first-return destinations of odd budget at most Q gives
a finite decreasing graph. Its minimum is nonincreasing as Q grows
and eventually equals the true minimum ancestor: the latter has one
finite incoming word. This is a non-effective stabilization statement.
No failed finite Q certifies the absence of all returns.
For numerical existence, paths reaching the same returned value can be
identified. A completion-price search must instead keep their full
word and price states; the numerical graph alone does not certify a
minimum completion price.
[[theory/g1_tower/L3914_unbounded_inverse_return_budget/_index|L3914 disproves a universal cap Q]] even when a smaller positive
ancestor exists. It does not disprove a bound using additional H1
structure.

## Branching and native controls

The inverse blocks 1 and 110 contract respectively x=2 mod3 and
x=4 mod9, giving (2x-1)/3 and (8x-5)/9. They reduce the ordinary
bank 319 to 111 but stall at 91. The extra block 111010 on
x=10 mod81 gives (64x-73)/81; at 91 its reverse trace is
91,182,121,242,161,107,71. It then reaches 27 through 47 and 31.

At 167 the immediate return to 111 dies because 3 divides 111.
The distinct return to 155, with word 11011110100 and price
2048/2187, continues through 103,91,71,47,31,27. Thus greedily
retaining only the smallest returned integer loses a successful branch.
The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/finite_controls|finite controls]] retain the complete words, long-return example,
original-source mergers and all declared search bounds.

For 3x-1 the native shift is Y=x-1. Its cycle 5,7,10 has word
110 and inverse (8x+5)/9, fixing x=5 although its price is 8/9.
The +1 map's implication from inverse price below one to numerical
decrease uses the sign of the ordinary affine toll. First numerical
returns still require a strict decrease and do not remove this cycle.
For 5x+1 use Z=3x+1 and retain Z=1 mod3. The odd inverse is
(2x-1)/5; the cycle through 1 has word 11000 and price 32/25.
These controls preserve native divisibility rather than importing a
ternary guard. The admissible seed-seven value 9*(7-7)/4096 remains zero.

All statements here are author-recorded. Completeness of the
representation supplies no forcing theorem on a fixed H1 orbit.
