---
name: theory/models_computation/source_elimination/L10812_positive_anchor_inverse_reserve/_proof
title: "All-word positive-anchor reserve at the compressed source entrance — proof"
desc: "Every paying incoming word at the fixed compressed entrance needs at least 25 plus the original ternary valuation odd letters."
tags: []
sources: []
created: 2026-10-28T19:00:00Z
updated: 2026-11-26T21:53:56Z
---

# All-word positive-anchor reserve at the compressed source entrance — proof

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


## Positive-anchor reserve obstruction

Put c=383742806391/2^34, a0=2^34/3^23. As a function of n,

    H0=(3^23/2^34)*n+c.

Evaluate an inverse word at the ternary comparison anchor n=0:

    Z=(u*c-b)/d, lambda=(u/d)/a0, Q=lambda*n+Z.

The anchor is not an ordinary counterexample. At real shadow H=-4
the same inverse word gives -B, B=(4u+b)/d>0, hence

    Z+B=lambda*C0, C0=452462283127/3^23, 4<C0<5.

Call a word anchor-native when each O is legal in Z_3. Its first
34 anchor values have exact denominators 2^(34-ell). A complete
finite calculation, checked in two arithmetic representations, gives:

- All anchor values through depth 34 are >=1, and all lambda>=1.
- There are 154214 states through depth 34, with 38567 at depth 34.
- The minimum lambda over all finite anchor-native continuations
  ending at Z=1,2,3,4,5,6,7 respectively is
  1,2,3,16/3,6,8,32/3.

The unbounded continuation assertion reduces to the finite frontier.
At depth 34 every anchor is a positive integer. Reverse a continuation
ending at small Z=a: it is the unique actual forward orbit of head a-1.
For a=2,...,7 these orbits enter the known positive 1,2 cycle. Enumerate
all first visits to a depth-34 anchor. Each later visit adds a cycle
and multiplies lambda by 4/3, so it cannot improve the minimum.
For a=1, head 0 only has E repetitions, multiplying lambda by 2.
The five candidates for endpoints 2 and 4 have ratios
2,16/3,6,3,32/3. No omitted cycle improves them.

`util/anchor_frontier.py` uses rational affine triples. The separate
integer replay uses Z=z/2^(34-ell) and, for ell<34,

    E:z -> z-2^(33-ell),
    O:z -> z/3 when 3 divides z.

Both give identical complete counts and minima. Positive integer
anchors thereafter stay >=1 under every legal inverse move.

Suppose an anchor-native word pays a positive even Q<R. If lambda>=1,
then Q=lambda*n+Z>=n+1, contradiction. Thus lambda<1, impossible
through depth 34. At a greater depth lambda is an even 2-adic number;
evenness of the actual Q forces the integer Z to be even. Since
Z+B=lambda*C0<C0<5, Z is 2 or 4. Their exact minima contradict
lambda<1. No anchor-native inverse word can pay an even Q<R; the
canonical case is included and 3-freeness was not needed in this step.

Now let k=v3(n). If an actual word has o<=23+k, then
v3(lambda*n)=23-o+k>=0. Its integral Q implies that Z is 3-adically
integral. Final anchor integrality forces every earlier O to be legal:
once a denominator 3 appears, neither 2z-1 nor 2z/3 can remove it.
The word is therefore anchor-native and unpaid. This proves, with no
inverse-E budget, that a paying word has o>23+k.

In fact the first anchor-illegal O cannot itself pay. Just before it,
o=23+k and the length exceeds 34; the anchor Z is a positive integer.
A payment on that next O would require lambda<3/2: otherwise its
positive anchor contribution and the integral endpoint give Q>=n+1.
Then Z<(3/2)C0<8, so Z is one of 1,...,7. The minima at 2,...,7
are >=2. Endpoint 1 can follow a depth-34 endpoint 1 only by E's,
and so has at most 23 O's, impossible for k>=1. After that first
illegal O, E's increase the actual positive endpoint. Another O is
necessary before payment. Thus

    **Every paying canonical word at H0 has o>=25+v3(n).**

Given any finite catalogue, choose an actual j whose v3(n) is at least
its largest odd count. Each catalogue word is nonnative or unpaid.
Hence no finite catalogue of such paying words covers this actual
progression. The proof does not exclude input-dependent growing words,
unbounded normalization macros, or later actual cuts.
It specializes the product-adic obstruction idea; no priority over L5483
or earlier reserve barriers is asserted.

## Evidence and scope

The required complete rational frontier and separate integer recurrence
are regenerated by the core group of the shared source-selected evidence.
The finite reduction, including why positive cycles cannot lower the
coefficient, is part of this proof. The n=0 comparison is not a positive
ordinary source or a counterexample. This excludes a finite catalogue
at one specified cut, not growing words, other cuts or Collatz.

For 3x-1 the shifted inverse odd rule and anchor change; the positive
frontier used here is not transported. The 5x+1 odd inverse has divisor
5 instead of 3. The literal positive control cycles remain untouched.

## Reproduction

The entry `evidence/main.py` runs the required core of
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_selected/`.
All required finite inputs are regenerated or read from the
retained sibling native_exit assets; ignored output is not a
premise without fresh production. This remains author evidence.
