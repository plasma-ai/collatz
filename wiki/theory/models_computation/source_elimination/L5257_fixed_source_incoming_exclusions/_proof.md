---
name: theory/models_computation/source_elimination/L5257_fixed_source_incoming_exclusions/_proof
desc: Complete finite incoming searches exclude specified original-rank reductions at large trunks and later meetings. The argument retains its exact scope.
tags: []
sources: []
created: '2026-10-26T20:00:00Z'
updated: '2026-10-26T20:00:00Z'
---

# theory/models_computation/source_elimination/L5257_fixed_source_incoming_exclusions/_proof

***

Author-recorded proof; no independent verification is claimed.

For the shortcut map T(n)=n/2 on even n and (3n+1)/2 on odd n,
write n+1=2^i3^s v for a positive odd integer, with gcd(v,6)=1, and put

    pi(n)=(i+s,v), Q(j,v)=pi(oddpart(3^j v-1)), rho(j,v)=2^j v.

The fiber of (j,v) is {2^i3^(j-i)v-1:1<=i<=j}, and rho is its least
positive representative plus one. Unless a paragraph states a weaker guard,
the packet input is ell>=3, d>=1, n=3^d u, gcd(u,6)=1,

    n+5=2^(3ell+1)C, C positive odd, U=9^ell C=31 mod32,
    t=3ell+2, q=2ell+1, Y=(3U-7)/2, Yprime=(3Y+1)/2.

The actual forward word w=(OOE)^ell OE sends n to Y. The original rank
is rho(pi(n))=n+1. Odd inverse letters always mean the literal map
(2m-1)/3 on positive integers m=2 mod3; E means m -> 2m.

The two fixed benchmarks are n=3^5643 at ell=3 and n=3^50443 at ell=4.
Their ranks have 8944 and 79951 bits. In this section put

    R=n+1, X_j=3^j4^(d+1-j)+1 (0<=j<=d), M=X_0.
 In both, the two formulas of [[theory/models_computation/source_elimination/L5255_two_fractional_head_families/_index|L5255 the guarded head construction]] have S=1
and do not contract. For the M-head formula, paddings 0,2,4,6 give valuations
(1,1,5,1) and (2,1,1,3), respectively; none contracts. A literal
three-extra-O, padding-at-most-six check also gives no new reducer.
That finite check is superseded at its budget by [[theory/models_computation/source_elimination/L5254_bounded_fractional_excess/_index|L5254 the bounded-excess theorem]], not mistaken
for an arbitrary-padding exclusion.

Arbitrary padding CAN be decided for fixed small quotient depth. If a
target has fiber roots r and a canonical Q parent of rank below R, then

    N=2^a r+1=3^s v, a>=1, s>=1,
    parent=(s,v), rho(parent)=2^s v<R.

Put L_R=ceil(log2 R). Since s<=L_R-1, necessarily N<3^L_R. Thus
a<=floor(log2((3^L_R-2)/r)); this is a proved finite bound, not a cap.
To find a high-valuation candidate, choose K so that the order
2*3^(K-1) of 2 modulo 3^K exceeds the padding bound. The congruence
2^a=-r^(-1) mod3^K then has at most one candidate in the required
range. Test the few low paddings where s<K could still contract
separately, then test that candidate with exact integers. Roots divisible
by 3 have no parents. Small complete parent sets were compared against
brute enumeration to check this implementation.

For two Q steps, every intermediate z=Qp from rho(p)<R satisfies
rho(z)<3^L_R. Stream all parents of the target below that intermediate
bound, and apply the complete low-rank selector to each. This gives:

| original d | target | one-Q parents below original rank | two-Q parents below original rank | intermediate parents examined |
| --- | --- | --- | --- | --- |
| 5643 | pi(4^(d+1)+1) | none | none | 1444 |
| 50443 | pi(4^(d+1)+1) | none | none | 25831 |

The calculation streams integer data without storing its full inverse tree. It rules out all one/two-Q ancestors at this M, including
unbounded incoming valuations, not all inverse paths to Y.

A different repair was to stop at ANY X_j on the whole integral trunk.
For j>=1, X_j has a single odd fiber member and X_j>=4n+1. An incoming
padding a must be odd. If a<3^(j-1), the elementary identity
v3(2^a+1)=1+v3(a) gives

    s=v3(2^a X_j+1)=1+v3(a)<j.

Using 2^a>=2a and a>=3^(s-1),

    2^a(2/3)^s >=4/3.

Its parent rank therefore exceeds (4/3)X_j>n+1. The global padding
bound A=floor(log2(3^L_R-2)) makes this apply to every
j>=1+ceil(log_3(A+1)). Only the earlier trunk indices need exact modular
testing. For the two benchmarks it excludes j>=10 and j>=12
respectively; complete checks on indices 0..9 and 0..11 find no parent.
Thus NO one-Q branch at ANY X_j of either fixed trunk reduces the
original rank. This does not exclude multi-branch paths away from the trunk.

Finally the two formulas were applied at later actual Q meetings,
using their sufficient merger guards d>=1 and canonical n=3 mod8.
Neither benchmark has a new eligible reducing meeting before ordinary
forward eta-descent: the first such forward contractions occur at Q
clocks 6 and 8. These benchmarks are hard instances for the first-exit
supplier, not unresolved original sources in the increasing catalogue and
certainly not nonterminating examples.

## Later fixed meetings

For the later fixed-source tests take (n,ell) equal to
(1203195,3), (1317690363,3), (15392350127833709010939,4),
(198634294985275900836265141378665081534267155247949283915881467,3),
and (196950514683,3). From that same n compute C=(n+5)/2^(3ell+1),
U=9^ell C, H=v2(U+1), r=floor((H-2)/3), e=H-1-3r,
w=(U+1)/2^H and Z=2^e3^(2r+1)w-5. The two target states are
pi(Z) and Q(pi(Z)). These definitions, including the original n,
are part of the finite statement rather than inputs chosen by a search.

To decide whether merely adding a second Q parent would repair the
selection on the retained integer inputs, test the entire incoming set through
two Q steps at Z and at its first unforced complete-burst endpoint. The
search compares with R=n+1, not the increased current rank, and includes
EVERY root of each target fiber. This is separate from the actual-root
scope of [[theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_index|L5258 the shifted-reserve bound]].

The finite bound is elementary. If rho(p)<R and L=ceil(log2 R), then
its complete-burst numerator N=3^j v satisfies

    N=(3/2)^j rho(p)<3^L.

For a target fiber root z, all such incoming heads must have

    1<=a<=floor(log2((3^L-2)/z)),
    N=2^a z+1, S=v3(N), rho(p)=2^S N/3^S<R.

Moreover rho(Qp)<3^L. Hence the two-parent test first enumerates
intermediate parents below 3^L, then uses the original bound R at their
parents. The retained `util/parents.py` in the shared fractional evidence supplies this exact
enumerator and its small exhaustive comparisons. This is a complete
finite decision at the stated depth, not a truncated literal clock.

| original | r,e | intermediates at Z | at first unforced endpoint | any parent below R at depth <=2? |
| --- | --- | --- | --- | --- |
| 1203195 | 2,2 | 19 | 12 | no at either meeting |
| 1317690363 | 5,1 | 10 | 36 | no at either meeting |
| 15392350127833709010939 | 17,1 | 21 | 82 | no at either meeting |
| 198634294985275900836265141378665081534267155247949283915881467 | 67,1 | 55 | 56 | no at either meeting |
| 196950514683 | 3,1 | 11 | 23 | no at either meeting |

Thus the direct-head constructor in [[theory/models_computation/source_elimination/L5260_shifted_reserve_crossing_heads/_index|L5260 the shifted-reserve crossing construction]] is not a cover of these
unchanged sources, even when enlarged to all incoming words of two
complete bursts at these two meetings. These sources are not asserted to
be nonterminating. More incoming depth and genuinely later meetings lie
outside the exclusion. No global result follows from their finite list.
