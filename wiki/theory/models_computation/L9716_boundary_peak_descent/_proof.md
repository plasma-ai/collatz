---
name: theory/models_computation/L9716_boundary_peak_descent/_proof
title: "Boundary descent with an exact peak-profile criterion"
desc: "A two-state P/Q constructor has an exact two-line whole maximum, no conductor gate, and descent when a greatest expansion-run entrance begins a run of length at least fifteen."
tags: []
sources: []
created: 2026-10-29T07:50:00Z
updated: 2026-10-29T07:50:00Z
---

# Boundary descent with an exact peak-profile criterion

***

## Closure and conventions


An exponent word w has return F_w(x)=(3^n x+N_w)/2^E, with
N_w=sum_{j=0}^{n-1}3^(n-1-j)2^(a_1+...+a_j). Concatenation is in
application order. The complete maximum includes every production 3x+1.
Write P=12122, Q=1212122 and T(x)=(16x-4)/3.

For a two-state system with states H and G, use rows

| State | Source | Target | State |
|---|---|---|---|
| H | A | U | H |
| H | B | E | G |
| G | A | R | H |
| G | B | V | G |

Each row means F_target H_in=H_out F_source. The state after A is H
and after B is G, so every mixed cyclic A/B word has a closed route.
Every row below preserves both odd count and exponent sum. Thus the
whole target has the original full conductor D=2^E-3^n.

The displayed states have coefficients in Z[1/6]. At an integral source
cut the target denominator divides a power of six, while target closure
makes it divide D, coprime to six. Hence the target cut is integral.
Every target intermediate label is integral by forward dyadic and
backward triadic denominator divisibility. The cyclic equations force
all labels odd and every prescribed valuation exact. Positive states
and positive words give positivity. The unchanged E<2n excludes a
terminal target. This is the ordinary-source use; a rational fixture
does not replace it. The argument uses only the displayed identities and ordinary-source closure.

## Exact complete maximum


Take A=P, B=Q and

    H(x)=(777397x-1294807)/629856,
    G(x)=(777397x-1901335)/629856,
    U=12212, E=1121132, R=31112, V=2121212.

Here 629856=2^5*3^9 and H-G=26/27. Direct affine substitution proves
the four rows. Put c=319/13, C=1684/13=T(c),
a=243/256, b=2187/2048, and kappa=777397/786432<1.
In u=x-c coordinates, P(u)=au and Q(u)=bu+729/208.
Every cut of a positive mixed P/Q cycle exceeds c: below c both maps
increase, and neither crosses from above c to below it. Both states
are positive there. Pure P has the nonintegral fixed point c; pure Q
has a negative fixed point.

For x>c, the full maximum within either source letter L is T(F_L(x)),
attained by an actual production. Thus if X is the largest macro cut,
the source complete maximum is M=T(X). X follows Q and precedes P.
It is followed by at least two P's: a P followed by Q would give
Q(P(X))-X=(ab-1)(X-c)+729/208>0, since ab>1.

Let Z be the greatest input of a maximal Q-run. Define

    A0(X)=(777397X+25097)/147456
         = C+kappa*(T(X)-C),
    B0(Z)=(777397Z-588919)/55296
         = 2*T(G(F_Q(Z))).

The complete target maximum is exactly

    M' = max(A0(X), B0(Z)).

Here is a finite affine certificate proving the formula on the entire
half-line. To compute productions from an affine input px+q, repeatedly
record 3px+3q+1 and divide its coefficients by 2^e. Every production in
R at G(X), U at H(F_P(X)), and V at G(F_Q^-1(X)) is at most A0(X)
for X>=c. Each difference has nonnegative slope and nonnegative value
at c. The second production of U at H(F_P(X)) equals A0(X).
It is present after the compulsory second P following a greatest cut.
Every actual later-P input is at most F_P(X); every later-Q input is at
most F_Q^-1(X). These are legitimate source cuts, not invented bounds.
The sixth production of E at H(z) is B0(z); it dominates the other six
productions for z>=c, again by slope and value at c. It is attained at
the greatest Q-run entrance Z. This charges every production.

Because X>c, A0(X)<T(X). Therefore strict descent is equivalent to

    294912 X > 777397 Z - 515191.

This is an exact criterion for this constructor, not a claimed property
of every ordinary source. There is no conductor coprimality gate.

If the Q-run beginning at a greatest Q-run entrance has length at
least 15, the criterion holds, even when other Q-runs are shorter.
In particular it holds if every Q-run has length at least 15. To prove
this, direct slope and endpoint comparison gives

    B0(z) <= A0(F_Q^15(z))  for z>=c.

The slope comparison reduces to

    (2187/2048)^14 > 16384/6561;

the comparison at z=c is positive. For longer runs, Q strictly
increases cuts and A0 is increasing. Since X>=F_Q^15(Z),
B0(Z)<=A0(X), and exactly M'=C+kappa*(M-C)<M. The exponent 14
does not satisfy the corresponding slope inequality, so this particular
uniform bound cannot simply replace 15 by 14.

The words Q^15 P^19 Q^16 P^21 and Q^15 P^23 QP illustrate the
non-divisible-run scope. The latter has type (232,368), Q-run gcd one,
and gcd(2^368-3^232,4235)=35. Its greatest Q-run entrance starts the
15-run: in centered coordinates, its two entrances obey
z_long=ab*z_short+a*(729/208)>z_short. The construction has positive
native closure and full-height descent on these rational fixtures.
An ordinary source with either shape would inherit an integral target;
the fixtures themselves are not ordinary cycles. The result does not
need a common run divisor and is unaffected by any conductor resonance.

On the isolated-Q sublanguage, X=F_Q(Z), and B0(Z)=2*T(G(X))>T(X)
for X>c. The same constructor therefore increases full height on that
entire sublanguage. Transporting its rows to a coarser alphabet does
not repair this failure.



## Evidence and scope

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/evidence/_index|The executable certificate]] checks the fixed
affine identities, every displayed production comparison and the named
fixtures. The claim is author-recorded. Universal ordinary coverage and
L526 remain open.
