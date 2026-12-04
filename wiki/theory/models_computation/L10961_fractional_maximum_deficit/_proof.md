---
name: theory/models_computation/L10961_fractional_maximum_deficit/_proof
title: "Two cubic maximum counterexamples"
desc: "Finite natural constructions, exact integral identity, and matching fractional-order bounds."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T07:42:20Z
---

# Two cubic maximum counterexamples

***

**Standing.** Author-recorded, tier 0. No independent adversarial
examination or formal verification is claimed. Finite checks have exactly
the scope described on the evidence page; the asymptotic conclusions rest
on the written argument and its explicit premises.

Let U={n>1:n odd and 3 does not divide n}, and let G(L) be the
maximum of the stated reader on U with binary length at most L. Rejected
words have value zero. All asymptotics refer to integer length caps L.


### 2.1 A finite natural reader

Start with an active word v over {a,b}. Between every two different consecutive
letters insert exactly one separator #. Encode a=00, b=11, #=01, and put one
binary 1 at each end. The resulting binary word is canonical and odd. Reject
every other encoding and every multiple of 3. On an accepted encoding count
the scattered active triples aba and bab; separators do not count.

This is an N-rational binary series. The active count has registers

    1, A, B, AB, BA, ABA, BAB.

On a, simultaneously update A+=1, BA+=B, ABA+=AB. On b update B+=1,
AB+=A, BAB+=BA. On # do nothing. Output ABA+BAB. These are nonnegative
integer linear updates after the constant register is included. A finite
decoder/gate enforces the two-bit code, exactly one separator at a change,
the collars, and the residue mod 3. Their product is finite. No subtraction
is used in the representation; the subtraction below is an identity for
analyzing its count. Reversing the matrices gives the LSB-first convention
if desired.

Let N be the active length and R the number of runs. Binary length is exactly

    ell = 2(N+R).

Modulo 3, the two active codes contribute 0 and each # contributes 1, since
4=1 mod 3. Including the collars gives y=2(R-1) mod 3. The ordinary gate is
therefore exactly R != 1 mod 3. In particular the examples with odd R
divisible by 3 are positive ordinary units.

### 2.2 Integral identity and the universal upper bound

Write A=#a, B=#b, d=A-B. Parametrize the active word by t in [0,N] and let
s(t)=#a-#b along its piecewise linear path, so s'=+1 on a and -1 on b.
Counting a triple by its middle letter gives the exact identity

    F(v) = N^3/24 - (1/2) integral_0^N (s(t)-d/2)^2 dt.       (1)

For a direct derivation, with x=#a and z=#b along the path,

    F = integral x(A-x) dz + z(B-z) dx.

Substitute x=(t+s)/2, z=(t-s)/2 and integrate t*d(s^2) and t*ds.
The boundary terms give precisely (1). There is no asymptotic replacement
of the discrete count: every middle letter contributes the constant number
of opposite letters before it times the number after it.

A linear segment of slope +/-1 and length r has squared integral at least
r^3/12, for any center d/2. Jensen's inequality on the R run lengths gives

    F(v) <= N^3/24 - N^3/(24 R^2).                         (2)

Take X=L/2. For any accepted word of length at most L, N+R<=X. Hence

    X^3/24-F(v)
      >= [X^3-(X-R)^3]/24 + (X-R)^3/(24 R^2).

If R>X/2, the first term is at least 7X^3/192. If R<=X/2 and
R>=X^(1/3), it is at least X^(7/3)/24. If R<X^(1/3), the second term is
at least X^(7/3)/192. Therefore, for all sufficiently large L,

    G(L) <= L^3/192 - (L/2)^(7/3)/192.                     (3)

### 2.3 Matching order from ordinary accepted words

Choose R=3 mod 6 with R comparable to X^(1/3), and let
r=floor((X-R)/R). Use R alternating runs of equal length r, beginning with a.
Then N=Rr=X-O(R), the ordinary gate accepts, and R odd makes the squared
integral in (1) exactly R*r^3/12: the centered path oscillates between
-r/2 and r/2. Thus

    F = (N^3/24)(1-1/R^2)
      = X^3/24-O(X^2 R+X^3/R^2)
      = L^3/192-O(L^(7/3)).                              (4)

Together (3)-(4) prove the displayed asymptotic and its strictly larger than
quadratic deficit. They also prove genuine uniform polynomial degree three.
No constant c other than 1/192 could be the proposed leading coefficient,
since G(L)/L^3 tends to 1/192; for that c the O(L^2) error is impossible.

### 2.4 What fails in the continuum sketch

Every bounded-R profile has a strictly positive leading loss in (2).
The supremal leading coefficient needs R tending to infinity, while R/L
tends to zero so that separator cost disappears. A relaxed balanced mixture
can attain zero leading squared loss, but a fixed finite sequence of pure
a/b regions cannot. Separate linearity of an ordered integral therefore does
not justify the asserted finite bang-bang optimizer. The claimed polynomial
switching functions were not derived; their dependence on the evolving
profile cannot be dropped.

The counterexample refutes the unconditional next-order maximum assertion.
It supplies no refutation of that assertion conditioned on actual payment.

The reader itself fails ordinary payment at

    3041 -> 2281,  f(3041)=0,  f(2281)=1.

Both numbers are odd units and 3*3041+1=4*2281. Thus it says nothing against
the payer-conditioned degree or potential regularity theorems.


## A reader with permutation layers


There is an eight-state degree-three example with four two-state layers.
On digit 1 each layer swaps its two states. On digit 0 each layer is the
identity and there are extra edges 0->2, 3->5, 4->6, each of weight one.
Put initial weight one on states 0,1 and final weight one on states 6,7.

Equivalently, read LSB first, discard the ones, and label each zero by the
parity of the number of preceding ones. The value counts the alternating
scattered triples aba and bab in this active word. This equivalence is
also checked directly against the matrices.

If N is the number of zeros and R the number of runs in the active word,
each active change needs at least one intervening binary 1. Canonical odd
words also have a 1 at both ends, so N+R+1<=L. The integral identity proved above applies verbatim:

    f <= (N^3/24)(1-1/R^2).

It gives a deficit at least a constant times L^(7/3) from L^3/24. Conversely
take odd R divisible by 3, R comparable to L^(1/3), with R equal-length
zero runs and one binary 1 between runs and at each end. If the integer is
0 mod 3 append one more high 1, which makes it a unit and does not change
the output. Rounding the run length down costs O(R) bits. The exact count
is (N^3/24)(1-1/R^2), so the matching lower bound holds. Hence

    G_U(L)=L^3/24-Theta(L^(7/3)).

All four diagonal components are complete permutation components. Thus the
false next-order maximum principle cannot be repaired merely by excluding
rare languages or requiring complete components or finite groups. The
[[theory/models_computation/L10963_neutral_edit_payer_obstruction/_index|neutral-edit obstruction]] handles this example without such a principle.
