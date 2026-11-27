---
name: theory/models_computation/source_elimination/L10813_growing_guarded_native_payments/_proof
title: "Growing native payment families with the original source price — proof"
desc: "A positive-cycle pump, signed suffix and three contrary-unit word families give exact guarded payments, without universal coverage."
tags: []
sources: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:00:00Z
---

# Growing native payment families with the original source price — proof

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


## Positive-cycle family

For every positive odd n=11 mod16 the following literal native bridge
holds, with common endpoint (27n+23)/16:

    T^4(n)=T^5(2n+1), source OOEO, donor OOOEE.

Its initial shifted donor 2R is unpaid. Suppose k=v3(n)>=1 and
m=n/3^k. The inverse block EO is

    H -> (4H-2)/3=(4/3)(H-2)+2.

Starting from 2R, k such blocks are native by 3^k|n and yield
H_k=2*4^k*m+2. Set t=v3(4^k*m+1), and append t O's. The rank is

    Q=2^(t+1)*(4^k*m+1)/3^t
     =lambda*n+2^(t+1)/3^t,
    lambda=2^(t+1+2k)/3^(t+k).

If lambda<1, then t>=3, the constant is <1, and 0<Q<R. Q is even
and 3-free by maximality of t. Its complete forward head word is

    O^t (OE)^k OOOEE,

of length t+2k+5, meeting the original at head clock 4. The first
O^t is native by the initial power of 2 in Q. Each OE then removes
one factor 4 and inserts one factor 3 in H_k-2; its parity is exact
until k blocks are consumed. The final five letters are the bridge.
At H0 the incoming word is W2(EO)^k O^t, W2 the retained 35-letter
rank-2R bridge
W2=OOOEEOOEOOEOOEOOEOOEOOEOOEOOEOEEOOO. Direct composition gives
W2(H0)=2R; the displayed finite word is native on the whole progression. Its odd count 23+k+t crosses the reserve.

This is an unbounded family. For each k>=1 choose the least r with
2^(r+1+2k)<3^(r+k), then m=-4^(-k) mod3^r with a lift making the
valuation exactly r. Unique ternary lifting realizes this condition
on the actual exponent progression, which already has the required
binary prefix. Each k gives an infinite ordinary source cylinder.
Exact compiler tests k=1,...,32 check canonicality, every native
prefix, price and valuation. The all-k assertion is algebraic, not
inferred from those tests. k=1,r=3 recovers the known 64/81 guard.

Universal coverage is false. The exact retained inputs give:

| Input | k | actual t | least paying t |
| --- | ---: | ---: | ---: |
| j=0 | 1 | 0 | 3 |
| j=8 | 3 | 1 | 4 |
| paid_j | 1 | 0 | 3 |
| eoe_j | 1 | 1 | 3 |
| ee_j | 2 | 3 | 4 |

The ordinary class j=3 mod9 also has k=1,t=0. A favorable unit m
cannot replace the prescribed one. No recurrence forcing that fixed
original into a paying unit class is held.

## Signed-carry family

After W2(EO)^k, use the inverse suffix

    V=OOEEOOEOOOOO=O^2 E^2 O^2 E O^5.

At comparison anchor 2 its values include 8/9,5/9,20/81,-41/81,
and -1312/19683. This sign change occurs after anchor integrality
fails. Its map is V(H)=(4096H-9504)/19683. On the actual source,

    Q=32*(256*4^k*m-41)/3^9
     =[2^(13+2k)/3^(9+k)]*n-1312/19683.

The guard is 3^9 | 256*4^k*m-41. Whole endpoint integrality implies
all intermediate O divisibility. The positive endpoint forces positivity of every inverse prefix, as shown above. Exact valuation 9 makes Q canonical.
The guard forces t=v3(4^k*m+1)=3. It pays k=1,2,3, whose ratios
are 32768/59049,131072/177147,524288/531441. Three exact
exponent-cylinder tests check these claims. The full forward donor word is
V^reverse (OE)^k OOOEE, with source clock 4.

The retained EE source has k=2 and exactly this suffix. Its donor
clock is 21 and Q=(131072*n-11808)/177147. Direct replay verifies
the native, canonical, unchanged-price certificate. This repairs the
pump's guard on a concrete contrary branch, but that input's later
convergence payment was already retained.

The fixed suffix fails as an all-k repair: at k=4 the leading ratio
2097152/1594323 exceeds 1, and its small negative constant cannot
offset that loss on the huge progression. A periodic inverse pump at
the fractional negative anchor cannot fix it. Once a reduced factor 3
occurs in that denominator, E preserves it and O increases it; no
nontrivial inverse cycle with O can return to the same rational value.
The needed extension must genuinely change numerator and denominator.


## Three contrary-unit families

Keep the same original R=n+1. Write
n=3^k*m, 3 not dividing m, y=4^k*m and t=v3(y+1). The original
rank-2R bridge has source clock4 and donor clock5.

If t=0, the maximal positive-cycle pump ends at H=2y+2=1 mod3.
Every subsequent inverse E preserves residue1, and inverse O is
unavailable. E strictly increases a positive H>1. Thus **no suffix
at that endpoint pays**: this is a complete branch obstruction, not
a bounded search. The repair must depart earlier in the inverse tree.

The following three growing inverse words do that. These words start
at the bridge rank2n+2, not at H0; prepend W2 when using the H0 decoder.
For a row (a,b,q), put r=s+q and require v3(a*y+b)=r exactly.

| Branch | Inverse word w | (a,b,q) | Q |
| --- | --- | --- | --- |
| t=0 | (EO)^(k-1) EEEO E O^s | (16,11,0) | 2^s(16y+11)/3^s |
| t=1, y=2 mod9 | (EO)^k EE O E O^s | (32,17,1) | 2^s(32y+17)/3^(s+1) |
| t=1, y=5 mod9 | (EO)^k O E O^s | (8,5,1) | 2^s(8y+5)/3^(s+1) |

Direct composition gives Q=lambda*n+c, where

    lambda=2^s*a*4^k/3^(s+q+k), c=b*2^s/3^(s+q).

Choose s so lambda<1 and c<1. Then 0<Q<n+1. The exact valuation
makes Q even and 3-free. The whole-divisor test gives every native
inverse letter; the positive endpoint forces positivity of every inverse prefix.
The full forward donor word is reverse(w) OOOEE, so its canonical
head clock is |w|+5, and the original head clock remains4.

For every k>=1 each row gives an infinite ordinary exponent cylinder:
choose the unit m=-b/(a*4^k) mod3^r and a lift giving exact valuation r,
then use the proved bijection from j modulo3^(k+r) to n modulo3^(k+r+1).
The roots respectively force y=1 mod3, y=2 mod9 and y=5 mod9, so these
are genuinely the contrary branches, not a relabeling of t>=3.
The all-k existence follows algebraically; 96 exact tests cover k=1..32.
The s values for k=1 are respectively8,7,4; for k=3 they are9,8,5.

This repairs specified unit classes, not their coverage. On the fixed
j=0 source, the first row has actual s=2, giving lambda=256/27>1.
On j=8 and the EOE source the second row has actual s=1, likewise
unpaid. A selected high valuation cannot replace those actual digits.

## Evidence, controls and limitations

The shared evidence regenerates 32 positive-cycle cylinders, the three
signed-suffix cylinders and 96 contrary-unit cylinders; it independently
recomposes their forward words, both clocks and strict original prices.
These finite tests support algebraic all-k constructions, not an inference
that every actual input satisfies one of their valuation guards.

The literal bridge uses 3x+1. Under 3x-1 it instead uses donor 2n-1
and unit expression 4^k*m-1. Its cycle source 5 has k=0 and that unit
valuation zero, hence remains unpaid. Under 5x+1 the same words require
donor 2n+47/125, which is not an integer. All four stipulated positive
control cycles are replayed. One actual positive original, its whole
divisors, native words, positive canonical donor and Q<R are essential.

## Reproduction

The entry `evidence/main.py` runs the required core of
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_selected/`.
All required finite inputs are regenerated or read from the
retained sibling native_exit assets; ignored output is not a
premise without fresh production. This remains author evidence.
