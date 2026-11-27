---
name: theory/models_computation/source_elimination/L5283_equal_clock_capture_and_obstruction/_proof
title: "Proof: Equal-clock endpoint capture and its finite-clock obstruction"
desc: "An exact change-of-unit decoder gives a Collatz-equivalent capture condition, but no uniform finite clock suffices."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: Equal-clock endpoint capture and its finite-clock obstruction

Verification record: author-recorded. Exact finite witnesses are
recomputed by the shared guarded-word evidence. No independent review
or formal verification is claimed.

For the shortcut map T(n)=n/2 on even n and T(n)=(3n+1)/2 on odd
n, put kappa(a)=2^v3(a)*a/3^v3(a). Let S be the positive even integers
not divisible by 3. Write R=2^i*w in S, with gcd(w,6)=1. Its canonical
odd head R-1 reaches the first even endpoint Psi(R)=3^i*w-1 by i odd
steps. The unique parent P is the first positive-time return on endpoints
congruent to 2 modulo 6. Its formulas and literal even costs are

    P(R)=(3^i*w+1)/2, c=1, if 3^i*w=3 mod4;
    P(R)=(3^(i-1)*w+1)/2, c=2, if i>=2 and 3^i*w=1 mod4;
    P(R)=kappa((R+2)/4), c=2, if i=1 and w=3 mod4.


Even unlimited equal-clock matching with the smaller halves of one R
is not a complete convergence criterion. The first-even endpoints of
R=2,4,8 are respectively 2,8,26. They first reach 2 after 0,2,7 steps.
On the terminal cycle 2->1->2, the first two are in one clock phase and
the third in the other. Therefore for EVERY L>=0,

    T^L(Psi(8)) != T^L(Psi(4)), T^L(Psi(2)).                (31)

If they met earlier their later phases would agree. Thus the admissible
pure-halving subrule fails on a convergent input, not merely at a finite
search bound. The same phenomenon occurs beyond the finite base: R=44
has phase 1 and its only smaller canonical half 22 has phase 0. The
delta=i even-head option also has the opposite phase there. This does
not rule out reserve-overflow cuts or other odd units. No statement that
the entire rescheduling-plus-overflow rule is equivalent to C is made.

The repair allows a different constant. Let W be the actual length-L
word at U=3^i w, with odd count o and constant B. For any length-L word
V with odd count o' and constant B', put

    N=3^(i+o)w+B-B'.

Whenever

    N>0 is odd,    t=v3(N)>o',
    Q=2^(t-o') N/3^t < R,                                 (32)

the input U'=N/3^o' is an odd multiple of 3, Q is canonical, and

    V(U')=W(U),       U'=Psi(Q)+1.                          (33)

Final integrality again supplies every prefix guard. Conditions (32)
are an exact arithmetic condition for smaller equal-clock FIRST-EVEN
endpoints, retaining the original R and allowing a different odd unit.
Conversely any such equal-clock meeting supplies its actual word V and
satisfies (32). This is a finite exact search at a given L, not coverage.

Finite literal tests include the following genuine changes of unit:

* R=200, Q=146, L=13, W=EOEOEEOOOOOEE,
  V=EOEEOEOOOOOEO. Here o=7,o'=8, B=22911,B'=62277,
  U=675,U'=219, and both endpoints meet at physical 182.
* R=11548, Q=5762, L=29, W=EOOOOOOEOEOOOEOEOEEOOEEEEEEEO,
  V=EOEOEOOOOOOOEEEEOEEEOOOEOOOEE. Here o=15,o'=16,
  B=834504171,B'=1609345149, U'=3(w-6), and the meeting is 695.

Both examples already have a canonical forward payment before this
meeting. They test the enlarged decoder and its unit-changing capability;
they are not claimed as a stronger replacement for the twelve-ancestor non-forward family. Thirteen exact synchronous captures, with source words and all
constants, are in the shared guarded-word evidence. No termination assumption
was used to validate the finite meetings.

The enlarged supplier has a clean whole-C interpretation:

    For every R in S with R>8, (32) holds for some finite L,V. (SC)

SC implies C by canonical-rank induction, with 2,4,8 checked directly.
Conversely, if C holds, every endpoint eventually joins 2->1->2.
The anchors Q=2 and Q=8 realize the two phases, so one of them meets
Psi(R) at the same sufficiently late clock. Both are <R. Thus SC is
EQUIVALENT to C. It is not a K claim, and the anchors prove completeness
only conditionally on C; they are not an algorithmic hitting bound.

## No uniform finite clock

An attempted finite catalogue closure of (32) fails uniformly. Fix any
H>=1. Choose a canonical R=2^i w with

    U=3^i w = -1 mod2^H.

For any fixed i>=1 there are infinitely many positive such w prime to 6. Up to every
L<=H its actual word is W=E O^(L-1), with

    o=L-1,       B=3^(L-1).                                (34)

For ANY length-L word V its constant B' lies between 0 and B. To see
the upper bound, if its first E occurs at position j then the largest
possible constant is 2^j 3^(L-j-1)<=3^(L-1). For j=0 the maximum is
attained only by E O^(L-1) and E E O^(L-2), when L>=2: after the
first state 1/2, E and O tie once, then O strictly maximizes the state.

If B'=B, these two possibilities give Q=R or Q=2R, never a payment.
If B'<B, put Delta=B-B'>0 and t=v3(Delta)<=L-1=o. Since i>=1,
v3(3^(i+o)w+Delta)=t. For an endpoint candidate in (32) one needs
o'<t, and its rank is

    Q=2^(t-o') (3^(i+o-t)w+Delta/3^t)
      >2*3^i w > 2^i w=R.                                (35)

If o'>=t it is not a canonical first-even endpoint candidate at all.
At L=0, injectivity of Psi excludes a smaller endpoint. The case L=1
has only the original match and obeys the same conclusion.
Therefore no smaller canonical endpoint can meet the original at any
clock L<=H. Exhaustive alternate-word checks through H=10 reproduce
the statement, including every valid endpoint candidate, using literal
parity replay as a separate check.

This is a precise obstruction to a UNIFORM FINITE equal-clock word
catalogue. It is not an obstruction to variable length, unequal clocks,
reserve-overflow truncation, or the unrestricted complete inverse grammar.
In particular it does not refute the early unequal-clock payment at 304.

There is a second exact limitation of fixed nonzero constant offsets.
For fixed W,V with B!=B', put t=v3(B-B'). Once i+o>t, an integral
canonical endpoint requires o'<t and its rank has leading term

    2^(t-o') 3^(i+o-t)w.

Relative to 2^i w this grows as a positive constant times (3/2)^i,
uniformly for w>=1; the fixed additive term cannot compensate. Thus a
fixed nonzero-offset pair cannot pay all large initial binary valuations
within the endpoint-to-endpoint rule. Exact constant cancellation
escapes this limitation. This does not restrict variable words or
the separate even-head/overflow normalization options.

## Controls and scope

All deductions concern literal positive integer trajectories of 3x+1.
The native 3x-1 cycles through 5 and 17 and the 5x+1 cycles through
13 and 17 remain in the evidence as controls. Lower bounds and scoped
families give no universal convergence conclusion for those maps.
For the word decoder, equal-constant algebra also holds with the
opposite sign, so it is native guard coverage that would need to
separate that control. For multiplier 5, the
[[theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment/_index|two long words]]
have different constants. The unresolved global coverage is explicit in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|the complete argument]].
