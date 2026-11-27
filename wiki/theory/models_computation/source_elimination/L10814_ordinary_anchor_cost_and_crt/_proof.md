---
name: theory/models_computation/source_elimination/L10814_ordinary_anchor_cost_and_crt/_proof
title: "Ordinary-anchor inverse cost and the exact CRT coverage complement — proof"
desc: "An ordinary anchor forces unbounded local inverse cost at fixed coarse valuations, while late guarded payment and an explicit contrary family coexist."
tags: []
sources: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:00:00Z
---

# Ordinary-anchor inverse cost and the exact CRT coverage complement — proof

***

## Original source and exact inverse grammar

Use T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x. A canonical rank is a positive even integer not divisible by 3; its head is one less. Put:

    N=N0+P*j, N0=181549864782, P=188286357654=2*3^23, j>=0,
    X=2^N, n=(2^36*X-452462283127)/3^23,
    R=n+1, A=2N/3+2.

For shifted H=x+1, inverse E is H->2H-1 and inverse O is
H->2H/3, allowed only if 3 divides H. A word has Hout=(uH-b)/d,
starting (u,b,d)=(1,0,1), with updates E:(2u,2b+d,d) and
O:(2u,2b,3d). Thus u=2^ell and d=3^o, with nonnegative b.
An integral endpoint forces every earlier O to be integral: once a
reduced factor 3 enters a denominator, neither rule removes it.
A positive endpoint likewise forces every earlier endpoint positive,
since the nonpositive half-line is invariant under both inverse rules.

Every n is positive, odd and divisible by 3; R is canonical.
Since 2^37>3^23 and 4<452462283127/3^23<5,
R>2^(N-1)-4>2^(N-3).
The native source word W0=(OOE)^10 EOOO has length 34 and 23 O's,
and H0=T^34(n)+1=4X-4. An inverse word at H0 gives

    Q=(4uX-4u-b)/d,
    3^23*d*(R-Q)=L*X+K,
    L=d*2^36-4u*3^23,
    K=d*(17*2^30-4*3^23)+(4u+b)*3^23.

For the finite replay inputs, explicit bit-length bounds decide positivity and price without constructing X. The symbolic families below instead use their stated affine inequalities. At another
cut use S=dR-uH+b, with E:S->2S-d(R-1), O:S->2S+dR, using old d.
This is accounting, not a monotone potential.

One fixed word integral for every j must have o<=24: subtracting its
numerators at j+1 and j gives exactly 24 factors of 3. Strict leading
gain then forces ell<=35 and E count<=11, and is covered by the complete finite test recorded with the source-selected construction.
For o>24 the whole-divisor guard, if compatible in low digits, selects
one j modulo 3^(o-24). This follows from v3(2^P-1)=24 and unique
successive ternary lifts. Moreover n modulo 3^r runs bijectively
through the multiples of 3 as j runs modulo 3^(r-1). Arbitrarily
large finite v3(n) therefore occur on actual positive integer sources.

The arithmetic progression and its native entrance agree with
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511, which supplies the original source family]].
The displayed short entrance and the ternary lifting are also checked
directly by the evidence. To see the lifting algebraically, write
2^P=1+3^24*u with 3 not dividing u. Then
v3(n(j+3^r)-n(j))=r+1. At each successive ternary digit the three
values j,j+3^r,j+2*3^r therefore give the three distinct next digits.
The base value n(0)=0 mod3 starts the bijection claimed above.


## Ordinary-anchor lower bound

The natural next claim, that the required inverse work is bounded by
the coarse state (k,t), is false even on the actual exponent family.
The proof uses an ordinary comparison anchor, not an infinite 3-adic
source.

First, finite complete positive-orbit checks establish two facts:

1. Every head1,...,54 reaches1 without visiting55. Hence every positive
   integer ancestor of55 is at least55.
2. No canonical rank below28 meets the source27 before source clock59.
   The first common state is23, reached from the rank16 head15 in one
   step. In particular no smaller rank meets T^4(27)=47.

The checks finish the small orbits, including the cycle1,2; they do
not truncate an inverse tree. All nine canonical donors below28 and
all54 heads below55 are regenerated and separately replayed by the shared evidence. The second fact refutes a universal clock4 supplier on
all n=11 mod16. The source27 is **not** in the exponential family,
so it is not a counterexample to a family-specific clock4 supplier.

Now take an actual family source n>27 with K=v3(n-27). Start an
inverse word at its bridge rank2n+2 and compare it with rank56,
whose ordinary head is55. If the word has length ell, o odd letters,
and usual nonnegative carry B, its actual and comparison endpoints are

    Q=lambda*(n-27)+q, lambda=2^(ell+1)/3^o,
    q=(56*2^ell-B)/3^o <=28*lambda.

For every actual native prefix with o<=K, q is integral. All earlier
comparison letters are therefore native, and their endpoints positive.
By fact1, q>=56, so lambda>=2. Consequently Q>=2n+2=2R.
At the first further O, both bounds are multiplied by2/3, leaving
Q>=4R/3>R. Any subsequent E increases Q. Hence a paying word must
have at least K+2 odd letters.

At its prefix with exactly K odd letters, let e be the even count.
Comparison positivity and fact1 also give

    56 <= q <=56*2^e*(2/3)^K,
    therefore 2^(e+K)>=3^K.

Thus **every paying inverse word from the bridge has total E count
at least ceil(K*log2(3/2))**, stated exactly by the displayed integer
inequality. This covers all partial O runs and unbounded odd counts.
It is not a claim about branches of the H0 tree that avoid W2, nor
about later actual meeting points.

For each K>=4, impose

    n=27+3^K mod3^(K+1).

Unique ternary lifting gives an actual infinite j cylinder. Every
source in it has k=v3(n)=3 and t=v3(4^k*m+1)=0, while the required
inverse E budget grows without bound as K grows. Therefore **no
budget depending only on (k,t) covers this bridge supplier**. The
zero-anchor reserve k misses an unbounded ordinary-anchor reserve K.
An adaptive repair must retain more than that coarse quotient state.

## Later payment and a contrary combined guard

The preceding obstruction does not justify forcing the early bridge
to pay. Combine its ternary cylinder with the L5514
binary guard j=0 mod2^222. These moduli are coprime, so the CRT gives
actual positive family sources for every K>=4 satisfying both.

The source reaches 3^A-10 at head clock N+36. This compression can
be checked directly: W0 gives4*2^N-5, the next OO gives9*2^N-10,
and each native EOO multiplies the positive power coefficient by9
while removing three factors of2, preserving offset-10. Since3|N,
the N/3 such blocks give 3^(2N/3+2)-10.

On the L5514 guard, the226-letter native source word and the
226-letter word from 3^(A-3)-1 have respectively110 and113 O's.
Their affine constants agree and 3^110=3^113/27. Both words and
their equality were regenerated exactly for the CRT test inputs.
The canonical donor is Q=2^(A-3); its head reaches3^(A-3)-1 after
A-3 native O's. Thus the **canonical head clocks** are

    source N+262, donor A+223.

The shorter clock227 in L5514 is from its noncanonical label b,
not from Q-1. These clock conventions must not be interchanged.
Since R>2^(N-3), A=2N/3+2 and N>6, Q<R. No intermediate bridge
price or companion's completed clock replaces that original inequality.

Nine exact cases K=4,5,6,8,16,32,64,128,256 verify the CRT, actual
valuation, native words, canonical clocks and price. The conclusion
for every K follows from CRT and the held symbolic identity, not
from those nine cases. These are within L5514's proved guard:
the new consequence is that arbitrarily large local inverse debt
coexists with a fixed226-letter later terminal certificate.

For precision, the early supplier union consists exactly of the
positive-cycle guard 2^(t+1+2k)<3^(t+k), the signed-suffix guard
v3(256*4^k*m-41)=9 with k in{1,2,3}, and the three exact-valuation
guards for (a,b,q)=(16,11,0),(32,17,1),(8,5,1), requiring
v3(a*4^k*m+b)=s+q, 2^s*a*4^k<3^(s+q+k) and
b*2^s<3^(s+q). Their words and price statements are given by
[[theory/models_computation/source_elimination/L10813_growing_guarded_native_payments/_index|L10813's guarded constructions]].
The late supplier union is exactly the two binary guards in L5514.

This suggests advancing the actual meeting instead of requiring a
k-based bridge budget. It does **not** force the later guard. Indeed
the combined supplier has an exact infinite contrary family. For
each K>=6 combine instead

    n=27+3^K mod3^(K+1), j=1 mod2^222.

Then k=3,t=0 and v3(16*4^k*m+11)=2. The t=0 repair's leading ratio
is4096/243>1. The t=1 rows and the earlier t=3 signed suffix do not
apply; the original pump has t=0. The parameter is odd, so neither
j=0 mod2^222 nor j=8 mod2^532 holds. Seven exact CRT cases check
these facts. The family misses **this explicit early/late supplier**,
not every known or possible donor. Its members are ordinary positives,
not a limiting 3-adic point. Thus that stated union of guarded suppliers does not cover this progression.

The literal later words and exact binary guards are supplied by
[[theory/models_computation/source_elimination/L5514_terminal_window_guards/_index|L5514's two guarded terminal mergers]].
Only that scope is consumed; no global source-selection premise enters.
The all-word anchor bound uses completed ordinary trajectories of heads
below 55, not a truncated inverse search. Nine paying CRT examples and
seven contrary examples are regenerated, including full native word
checks and the canonical head clocks. The infinite CRT assertion is
the algebraic consequence of the coprime moduli and the displayed guards.

The source compression begins OO at n=3 mod4. Both 3x-1 and 5x+1
give an even first odd image there, so their positive cycles do not
satisfy this literal certificate. The ordinary comparison head 55
supplies a finite-orbit obstruction, not a proposed divergent source.

## Reproduction

The entry `evidence/main.py` runs the required core of
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_selected/`.
All required finite inputs are regenerated or read from the
retained sibling native_exit assets; ignored output is not a
premise without fresh production. This remains author evidence.
