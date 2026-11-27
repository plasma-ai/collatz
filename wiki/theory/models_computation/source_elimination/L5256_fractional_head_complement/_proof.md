---
name: theory/models_computation/source_elimination/L5256_fractional_head_complement/_proof
desc: Compatible integer progressions evade both fractional heads and any prescribed finite packet window. The argument retains its exact scope.
tags: []
sources: []
created: '2026-10-26T20:00:00Z'
updated: '2026-10-26T20:00:00Z'
---

# theory/models_computation/source_elimination/L5256_fractional_head_complement/_proof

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

Choose B=3L+5 and take

    C=-9^(-ell) mod2^B,
    u=3^(-d)(2^(3ell+1)C-5) mod2^(3ell+1+B).       (10)

This forces U=-1 mod2^B and at least L following complete OOE bursts
from Y. The two candidate heads are those of [[theory/models_computation/source_elimination/L5255_two_fractional_head_families/_index|L5255 the guarded incoming families]].

Fix ell>=3,
d>=1, L>=0, use the binary guard above, and impose

    u=-2*4^(-(d+2)) mod9.                            (11)

Then u=1 mod3 and v3(4^(d+2)u+5)=1 exactly. Also
v3(96*4^d u+33)=1. Both heads have rank greater than n+1, so
neither can be used at the original state. CRT gives infinitely many
positive such units while preserving the entire prescribed binary window.

The intermediate actual odd values before the packet exit have form
9^i(n+5)/8^i-5. For i>=1 they equal 1 modulo 3, have no ternary
factor in their value plus one, and hence are their canonical representatives.
The transient A state 2U-5 and the exit Y are likewise 1 modulo 3;
the following L forced OOE returns remain so. The d>=1 heads are
therefore unavailable at every later meeting in this window. Even the
natural d=0 extension of the M head cannot help: v3(16m+5)=1 for
each such later m. Before the exit this follows from
16m+5=16*9^i(n+5)/8^i-75; at Y it is 24U-51; after Y the same
OOE formula again has a first term of ternary valuation at least three
and the constant -75 of valuation one. Its putative rank is larger than m.

All these forward ranks remain larger than the original rank. Thus adding
these two heads, even at the displayed forward meetings, does not make a
fixed-depth catalogue complete. This says nothing against an adaptive
catalogue with a proved recursion beyond the forced window. It supplies
the precise complement on which such a recursion must act.

Four exact first tests used (ell,d,L)=(3,1,1),(3,1,4),(4,3,16),(3,2,64).
They retain 4,7,20,67 expanding induced returns and 5,8,21,68 actual Q
steps without either new head or forward rank reduction. For example
n=1317690363 has seven such induced returns. The finite sources vary
with L. No infinite avoiding positive integer is constructed or inferred
from their binary/ternary compatible limits.
