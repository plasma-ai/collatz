---
name: research/spine_potential/paid_excursion/offset_admission/coding_limits
title: "Forced coding, arithmetic interfaces and boundary controls"
desc: "Rational controls, correct original live scope, and the limits of finite coding repairs."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Forced coding, arithmetic interfaces and boundary controls

***

The [[theory/spine_potential/paid_excursion/L12964_forced_offset_coding/_index|forced-window theorem]]
uses the exact maps t'=3t/2 and t'=(t-1)/2. In c=1+t coordinates,
the first map is (3c-1)/2, not (3c+1)/2. Its two-place relation
keeps F_R and F_2 separate, with the ordinary integer representative
used when forming a real difference.

## Original live set

A bounded-offset original need not have sigma=infinity. For m=62,
Gamma=15632/243 gives, through time 7,

    t=323/243,40/243,20/81,10/27,5/9,5/6,5/4,1/8.

Every offset is in the forced window, but lambda_1=1/2, sigma=1,
and the live Pi_m(H) is zero. This is a finite scope control, not
an infinite positive member of the forced class. A suffix argument
may relate existence of divergent or surviving sources; it does not
transfer a paid optimum back to the original before that suffix.

## Real coding does not supply ordinary admission

Every sequence of return lengths in {5,6} has a real offset: the
contracting inverse branches have images strictly inside (0,1/4),
and their nested intervals give a unique point. Thus the real rule
allows arbitrary nonperiodic return schedules. Periodic schedules
instead give the explicit negative rational controls. The point
64/537 is preperiodic, with rational carries despite not being
periodic from time zero. The image of the strict domain is not
compact; the sequence (2/3)^j(32/179) maps 2-adically to a sequence
converging to -1 outside the image.

A dimension upper bound does hold. Words whose zeros are separated
by four ones have counts bounded by C alpha^n, where alpha>1 solves
alpha^5=alpha^4+1. Decomposing by the first letter yields the
recurrence upper bound a_n<=a_(n-1)+a_(n-5), with finitely many
boundary cases absorbed into C; induction gives the claimed growth.
Their parity cylinders have 2-adic diameter 2^-n, so the image has
upper dimension at most log_2 alpha<1. This is neither an exact
dimension calculation for the open domain nor integer exclusion.

## Rational-base and finite interval repairs

For ordinary admitted states, N=floor((x+1+t)/2) follows
N'=ceil(3N/2) at odd letters and N'=N/2 at even letters. A
rational-base edge 2N'=3N+a with bounded digits can implement the
first update, but the second requires a=-2N. The actual m=31
prefix has N=122->61 and requires a=-244. The bounded-digit
3/2 tree described in
[[../library/akiyama_frougny_sakarovitch_2008/_index|the rational-base
source]] therefore does not directly encode this full recurrence.
This comparison follows from the displayed edge equation; no
external irrationality or exclusion theorem is imported.

A finite interval Markov repair has a different exact obstruction.
A partition refining the branch point and with all one-sided endpoint
images among its endpoints must include

    1 -> 3/2 -> 1/4 -> g(1/4) -> ... .

Starting at 1/4, either branch preserves an odd numerator and doubles
the reduced denominator, so the successive denominators are exactly
2^(n+2). The orbit stays in the window, never reaches 1 and never
repeats. No finite endpoint set closes. This excludes that finite
interval partition, not an infinite transfer operator or an arithmetic
coding retaining unbounded state.

## Controls

The periodic rational controls are negative native-three orbits, with
Gamma=0; they require ordinary positive admission to be excluded.
The negative integer cycles such as -5,-7,-10 lie outside the narrow
forced window. Native five has a different shifted recurrence and
different constants in
[[theory/spine_potential/paid_excursion/L12965_bounded_offset_expansion/_index|the expansion identity]].
No sign-reflection or multiplier substitution supplies the missing
positive-three upper bound. The
[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|exact finite controls]] retain each actual
sign, multiplier, original and terminal offset.
