---
name: theory/models_computation/source_elimination/L5291_rational_shadow_integer_entry/_proof
title: "Proof: Finite integer entry of ternary rational shadows"
desc: "Positive reduced ternary rational shadows reach integers in finitely many steps, but integer entry alone loses a prescribed merger clock."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: Finite integer entry of ternary rational shadows

Verification record: author-recorded. The entry theorem has an elementary
all-parameter proof; the phase obstruction is an exact finite witness.

Put E(a)=(a+1)/2 and O(a)=3a/2. For a rational with odd denominator,
the native parity is the parity of its reduced numerator. Let
a=m/3^k>0, k>0, with m positive and 3 not dividing m. Set

    s=v2(m-3^k).

This is finite: m=3^k is impossible in reduced form. Iterating E gives

    E^s(a)=[3^k+(m-3^k)/2^s]/3^k.

Before s the numerator is odd, at s it is even, so this is precisely
the next O position, including s=0. Applying O and cancelling one
factor of 3 gives exponent k-1 and numerator

    m_new=[3^k+(m-3^k)/2^s]/2.                            (1)

The bracket is even and positive. Modulo 3 its second summand is a
unit, so m_new is prime to 3. Positivity also follows directly from
the two positive affine maps. Thus there are no additional cancellations,
each O lowers k by exactly one, and induction proves integer entry after
exactly k O letters and finitely many total letters. The integer can
be 1, corresponding to physical zero; this is not an admissible positive
Collatz source.

## A clock obstruction

The rational 1/9 follows EEEOO:

    1/9 -> 5/9 -> 7/9 -> 8/9 -> 4/3 -> 2.

It next reaches shifted 3 at clock 6. The canonical rank R=8 has
endpoint shift U=27, whose trajectory is

    27 -> 14 -> 21 -> 11 -> 6 -> 9 -> 5 -> 3.

It reaches shifted 3 at clock 7. Both thereafter run on 3 -> 2 -> 3
with opposite phases. An earlier equal-clock merger would persist
forever by determinism; hence no such merger exists at any clock.
Denominator descent therefore does not preserve a formal word merger
or select a correctly phased integer source.

The integer-entry recurrence for 1/3^12 instead reaches 11 at clock 23
and 3 at clock 27. This is only a second finite witness; no universal
phase selection follows. The shared evidence replays positive reduced
inputs w/3^k for w in {1,5,7,11,25,28223}, 1<=k<=60, and
the additional inputs 1/3^k through k=300. The entry theorem uses
neither convergence of those integer entries nor Collatz itself.

## Integrality and controls

The rational recurrence lives in the real-positive part of the rationals
with ternary denominators. To use it for the conjecture would require
an additional literal coupling to the original positive integer and a
rank bound after integer entry. Neither is proved here. The exact phase
fixture refutes only the implication from entry to a prescribed merger.

For 3x-1, the real-positive shift a=n-1 has E(a)=(a-1)/2, so the
positivity argument changes. For multiplier 5 there is an analogous
denominator observation, but native integer inputs in a=3n+1 must
also satisfy a=1 mod3. Denominator removal alone says nothing about
termination on either control; their nontrivial cycles remain.
