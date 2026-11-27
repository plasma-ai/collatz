---
name: theory/models_computation/source_elimination/L13113_first_integer_reference_entry/_proof
title: "First ordinary integer of a fractional reference: proof"
desc: "The denominator cancellation identity fixes the ordinary suffix odd count, and a complete literal kernel gives the least admissible first integer."
tags: []
sources: []
created: "2026-10-30T07:48:05Z"
updated: 2026-10-30T08:04:30Z
---

# First ordinary integer of a fractional reference: proof

***

## The prescribed ordinary input

Let P=243*2^3940, H=2^3501 and

    u = 3^2479*((3^P-1)/2^3942) modulo H,
    r = (-3+2^3500)*u^(-1) modulo H, 0<=r<H,
    t = r+H*((8-r)*H^(-1) modulo 9),
    N = 527+P*t, X=2^N, n=(512X-1129)/729.

The quotient defining u is an odd integer: the elementary binary lifting
identity gives v2(3^P-1)=3942. Thus u is invertible modulo H. The residue
r is odd and positive, so t is positive and t=8 modulo 9. All expressions
are ordinary finite integers. Modular powering computes the quotient
modulo H without expanding 3^P. Direct exact modular powering gives
v3(2^N-2894)=7 and (2^N-2894)/3^7=2 modulo 3. Set X0=2894 and K=7.

The evidence reconstructs this formula from its declared sibling input
module, independently checks both ternary equalities, and never substitutes
a new residue-class representative. This is the same ordinary input as
the bounded later-cut obstruction, but that obstruction is not a premise
of the present entry argument.

## Exact first-integer reduction

Use the complete M=N+s cut and notation of [[theory/models_computation/source_elimination/L13112_complete_power_reference_bound/_proof|the complete reverse-cut proof]]. A payer has d=v-p>K.
Its reference q0=q(X0) has reduced denominator exactly 3^e, where

    e=d-K=v-p-K>0.                                        (P1)

The actual numerator is divisible by 3^v, whereas its difference from the
reference numerator has valuation exactly p+K. The reference numerator
therefore has that exact valuation. These are specializations of the SAME
native word, not a newly chosen reference path.

Follow the reference word forward. For a noninteger rational with reduced
denominator 3^j, an E step preserves j and an O step decreases it by exactly
one. Exactly e O letters precede its first ordinary integer h. This h is
positive: zero or a negative ordinary integer cannot subsequently reach the
positive target Z0=3^p*2^s*2894-c. If the remaining ordinary suffix has length
l and odd count omega, then

    omega=v-e=p+K.                                        (P2)

Also h is not 2 modulo 3, since (2h-1)/3 immediately before h must still be
noninteger. Its ACTUAL lifted integer is

    H(X)=h+2^(s+l)*(X-2894)/3^K=(A*X+B)/3^K,
    A=2^(s+l), B=3^K*h-A*2894.                           (P3)

The first inverse O must be native at H(X). For this hard input
J=(X-2894)/3^7=2 modulo 3, so its exact test is

    h+2^(s+l)*J=2 modulo 3.                              (P4)

Conditions (P2) and (P4) are necessary regardless of the fractional prefix's
sign, denominator, length or E-block count. Changing that prefix cannot fix
an incompatible ordinary-suffix count. Conversely, (P2) lifts the ordinary
suffix to an integral native path at X, by (P3) and the uncancellable
denominator argument. An added fractional prefix still needs its ENTIRE
actual guard and original price.

## Complete small-head panel and explicit failed candidates

`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/util/integer_heads.py` checks all h=1,...,100000 and their complete ordinary
trajectories, whose maximum is 785412368. The bound c<=2^p reduces all
nonnegative p,s targets to 576 distinct values, with p<=11. Complete shadow
sets and the count condition (P2), with h not 2 modulo 3, leave 21 head/suffix
rows. Exactly TEN satisfy (P4).

The least count-compatible head, 10833, fails (P4). The least admitted row is

    h=10834, p=1, s=0, c=2, l=13, omega=8,
    forward suffix EOEOOOOOEEOOE, Z0=8680,
    H(X)=(8192X-13690)/2187.                             (P5)

The independent `wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/util/press_checks.py` recomputes every h<=10834 without memoization
and constructs the shadow by a separate finite-state traversal. It checks
629596 literal steps, maximum 13557212, 27 shadow states and 132 targets.
Its only count-compatible rows are 10833 and 10834, with actual H modulo 9
equal to 1 and 2. Thus EVERY payer through ANY nonnegative power bank has
first ordinary reference integer h>=10834. This bound has no denominator or
clock cap; the larger 100000 panel is not needed for this conclusion.

If q0<0, its first positive rational state lies in (0,1/2), after an O step.
At most e-1 further O steps and any number of E steps give

    h+1 < (3/2)^e.

As h+1>=10835 and 3^22<10835*2^22, a negative reference payer must satisfy

    e>=23.                                               (P6)

Higher denominators remain open. The separate
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/construction_tests|complete positive-reference panel]]
also excludes e=1,...,4.

Five inverse O letters from (P5) give the formal candidate

    q_5(X)=(262144X-899537)/531441,
    q_5(2894)=346477/243,
    n-q_5(X)=(111104X+76496)/531441>0.                    (P7)

The reference word is native, its first ordinary integer is 10834, and its
mismatch is 8+5-1-5=7. But the ACTUAL numerator has valuation exactly 8,
against denominator 3^12. It is not an ordinary integer: the first inverse
O is legal and the second is not. The failure is exact divisibility, not
an unfavorable price.

The 23-O reference (10835*2^23-3^23)/3^23 is negative, has first ordinary
integer 10834, and has the correct mismatch 7 and favorable formal price.
Its actual numerator again has valuation 8, against denominator 3^30. Both
new denominator-boundary first tests therefore fail ordinary integrality.
A negative reference passing instead through 2031 has mismatch 6,
so it cannot supply an actual native payer for this input.


## Current verification and scope

The proof is author-recorded with exact finite evidence, not independently
reviewed. The first-integer lemma applies to every putative payer; the
finite kernel is only the exhaustive proof of its lower bound on h.
The larger 100000-head panel is used for repair tests and is not needed
for the theorem's minimal-entry statement. All four positive control
cycles are replayed intact; the ordinary suffix EOE at10834 fails at its
third letter for both 3x-1 and 5x+1.
