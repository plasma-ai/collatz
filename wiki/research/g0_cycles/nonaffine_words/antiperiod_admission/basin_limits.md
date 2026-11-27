---
name: research/g0_cycles/nonaffine_words/antiperiod_admission/basin_limits
desc: "Exact reversal, merging and rank failures; conductor preservation and useful native basin returns with ordinary coverage left open."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/antiperiod_admission/basin_limits

***

## Literal realization and the broad consumer

For a positive word W and a positive odd integer y, C(W)=yD(W) if and
only if its accelerated orbit follows W and returns after its length.
The forward implication follows by affine composition. Conversely each
rotated fixed point has odd reduced denominator; a successor from an
integer has only a power-of-two denominator. It is therefore integral,
and the odd rotated numerator forces the prescribed valuation. This is
the classical cycle equation, not a new theorem.

If any source-computed positive integer reaches a nonconstant ordinary
cycle of lower original rank, least-source descent follows. The
transient may be long or exceed the source maximum. A fixed bounded
state set Y=(2^aX_i-c)/2^b does not automatically contain arbitrary
multi-phase or nonlinear consumers. Such containment needs a separate
representation theorem. With unrestricted c it is tautological, not
a bounded transducer.

The source (1,2,2,2,2,2,2), at forcing 6005, has phases
7463,14197,12149,10613,9461,8597,7949. Its target (1,2,2) has phases
27623,44437,34829. Every target phase exceeds the source maximum, but
the primitive period decreases from seven to three. This is why a
smaller seed is not necessary for period-first descent. This native
example does not refute an ordinary-only supplier with an extra guard.

## Reversal and pairing

The word 11125 has conductor 781=11*71; its reversal and every rotation
of that reversal have conductor 71. Rotation preserves the full
conductor by 2^e C(rot W)=3C(W)+D and gcd(D,6)=1. Sign conjugacy does
not repair this gcd change either.

Even a conductor-preserving fixed-point-free involution need not lower
rank. At counts (3,5) and conductor 5, words 122 and 113 have respective
phase sets {23,37,29} and {19,31,49}. Exchanging the necklaces sends
maximum 37 to 49. A separate directional result would be required.

A non-wrapping clock transfer (e_i,e_(i+1)) to
(e_i+delta,e_(i+1)-delta), delta>0 and positive letters retained, changes
the carry by exactly

    3^(K-2-i)2^(P_i+e_i)(2^delta-1).

Only prefix P_(i+1) changes, proving the formula. For an ordinary old
word, the new one at the same counts is ordinary exactly when
D|(2^delta-1). This leaves coordinated nonlocal changes outside the
obstruction and supplies no useful rank by itself.

## The coalescence sign and missing closing edge

The literal identity is T_d(4z+d)=T_d(z), since
3(4z+d)+d=4(3z+d). If y=(x+d)/4, however, x=4y-d, with the opposite
sign. At d=1, x=11 gives y=3, but T(11)=17 and T(3)=5. At native
forcing 7, the source {5,11} has plus-coupled seed 3, which follows
3,1,5,11; it merges but does not satisfy the claimed first-edge identity.

The corrected inverse seed (x-d)/4 shares the next point with x.
Replacing x by that seed does not redirect the predecessor edge of the
source cycle. A deterministic functional graph cannot acquire a new
cycle by splicing only forward edges that already enter the old cycle.

The exact mixed-loop equation can still be written. If a source path U
of counts (j,H) from x and a path V of counts (ell,B) from (x+d)/4
meet, then

    (2^(B+2)3^j-2^H3^ell)x
      =d[2^H(3^ell+4C(V))-2^(B+2)C(U)].

It is a true affine equality, but no positive ordinary word closing a
smaller cycle follows from it. The missing input is a new literal
predecessor or closing identity, not merely a common future point.

## The finite basin tests

[[theory/g0_cycles/L11670_single_phase_conductor_invariant/_index|Single-phase signed seeds preserve the full native conductor]],
without bounds on coefficients or transient length. This does not
guarantee a useful return. The replay tests every phase of twelve
specified source/control cycles, using the eight signed states and
then their six distinct (a,b) pairs with every odd c between -63 and
63. Each trace has cap 20000 odd steps or absolute height 2^512.
A cap is unclassified, never a proof of escape or divergence.

| Source/control | Lower nonconstant slots, eight states | Lower nonconstant slots, wider bank |
| --- | --- | --- |
| Ordinary base | 0 | 0 |
| Native 5 | 0 | 0 |
| Balanced native 13 | 0 | 0 |
| Native 13*186793 | 1 | 2101 |
| Positive 3x-1 through 5 | 0 | 0 |
| Positive 3x-1 through 17 | 14 | 518 |
| Negative unit through -5 | 0 | 0 |
| Negative unit through -17 | 14 | 518 |
| 5x+1 through 13 | 1 | 22 |
| 5x+1 through 17 | 0 | 0 |
| First native 29, period 41 | 111 | 9293 |
| Second native 29, period 41 | 90 | 8018 |

Slots are anchor/state pairs, not independent samples. For the negative
controls the maximum is compared after sign conjugacy. The ordinary
base and multiplier-five base {1,3} are excluded from useful targets.
The height-capped multiplier-five traces remain unclassified.

The native large-prime source has word 1^[12],2,3,7, conductor
2428309=13*186793, period 15 and maximum 2188171493. Its eight-state
witness uses anchor 615954425, state (1,0,-1), seed 1234337159. After
922 transient steps it reaches a period-fifteen target of maximum
335727089, with word

    (2,1,2,1,1,4,2,2,1,1,1,1,1,1,3)

starting at 126201197. The full conductor is unchanged. This is an
actual original-rank reduction by maximum, not a smaller-period target.
The
[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_index|bounded dyadic-pair obstruction]]
retains its own scope and does not prohibit this return.

For the two native-29 sources the eight-state witnesses are anchor
3811, state (4,0,-1), seed 61005 with transient 26, and anchor 7055,
state (0,2,-1), seed 1771 with transient 21. Their period-nine target
has phases 11,31,61,53,47,85,71,121,49, up to rotation.

All successes are native examples; none supplies ordinary coverage.
The retained
[[research/g0_cycles/primitive_parity_bridge/phase_gap_closure|inverse substitution and denominator-7/3/139 projection failures]]
remain controls, rather than an exclusion of every non-affine operation.
The [[research/g0_cycles/nonaffine_words/antiperiod_admission/evidence/_index|replay contract]]
preserves the exact finite inputs and literal paths. All conclusions on
this page are author-recorded.
