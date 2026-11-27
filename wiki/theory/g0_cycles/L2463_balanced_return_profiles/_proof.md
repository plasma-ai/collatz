---
name: theory/g0_cycles/L2463_balanced_return_profiles/_proof
desc: "Complete author argument with its exact hypotheses, dependencies and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2463_balanced_return_profiles/_proof

***

The argument is author-recorded. For shortcut bits A=110 and B=11100,
direct affine composition gives F_A(x)=(9x+5)/8 and
F_B(x)=(27x+19)/32. In U=(x+5)/4 these become
A(U)=9U/8 and B(U)=(27U+11)/32. An ordinary boundary would have
integer U: its first two odd shortcut bits force x=3 mod4.

The mechanical word with counts R,S has length R+S and letter B at
position i exactly when floor((i+1)S/(R+S)) exceeds
floor(iS/(R+S)); other letters are A. All indices below are cyclic.
Its positive-conductor literal affine fixed point is rational and
positive. The rotated fixed-point equations give its exact parities.

Let alpha=9/8, beta=27/32, d=11/32 and choose coprime R,S with
S<R<2S and Lambda=S log(32/27)-R log(9/8)>0. Use the lower
mechanical A/B word with those counts. All B runs have length one;
the numbers r_i of A's between successive B's are one or two.
At its S valleys the exact recurrence is

    V_(i+1)=beta alpha^(r_i) V_i+d.

Every t consecutive r's sum to either floor(tR/S) or ceil(tR/S).
Their slope products therefore differ between phases by at most alpha,
and each is greater than alpha^(-1)exp(-t Lambda/S). The periodic
affine solution is

    V_i = [d/(1-exp(-Lambda))] sum_(t=0)^(S-1) (product of preceding t slopes).

All terms are positive. Termwise comparison between phases and the
geometric sum give

    max V_i / min V_i <= 9/8,
    min V_i > (11/36)/(1-exp(-Lambda/S))
            > (11/36) S/Lambda.

A macro peak just before B equals (V_next-d)/beta. Therefore

    U_max/U_min < alpha/beta = 4/3.

Every boundary is above 11/5. Lower continued-fraction
approximants to log(32/27)/log(9/8) give infinitely many coprime
counts with unbounded S, positive Lambda tending to zero, and hence
unbounded U_min. Irrationality follows from prime factorization of
powers of two and three.

Consequently every sufficiently large member satisfies U>=64 at each
A-run entrance and 5U-11>=27 at each B landing. The exact 2-adic and
3-adic pins hold in their localized rational domains. The ordinary
*size* consequences do not distinguish these points.

The repaired simple-pair-power pins can also be included in this
obstruction. For slopes R/S in (7/5,3/2), a mechanical valley word has
at most two consecutive r=1 and no consecutive r=2. Thus its only
repeated simple pairs are AB, (AB)^2 and A^2B. Once U_min>=65536,
the absolute entry and exit Z values exceed D^j and M^j for all these
possibilities. This includes the finite simple-pair pin sizes used in
the simple-pair estimates. It does not assert the size bound for every arbitrary
multivalley repeated subword.

The original physical minimum is m=4U_min-5. For large profiles it is
at least 33. The product identity and the *arithmetic* sector estimate
in L2921 then prove its upper size bound exactly as for an ordinary
cycle; the finite ordinary descent step was only used to obtain m>=33,
which is already true here. Thus the profiles satisfy that bound too.
The macro band 4/3 is not the spread of every original shortcut vertex:
the internal odd and halving vertices remain in the literal orbit.

### Exact integrality excludes these same profiles

Raise the mechanical intercept from 0 to 1/(R+S). Coprimality makes
the resulting word a cyclic rotation. Exactly one interior prefix
floor changes, so the two words differ by one adjacent exchange AB/BA.
In the original x coordinate,

    F_AB(x)=(243x+287)/256,
    F_BA(x)=(243x+331)/256.

The carry difference is 44. Adding a common prefix and suffix
multiplies this by powers of two and three. If g=gcd(N,Delta), every
cyclic numerator is divisible by g, and gcd(Delta,6)=1. Thus

    g divides 11.

An ordinary cycle would have g=Delta, forcing Delta|11. But A>=8
and Delta=2^A-3^K is 5 or 7 modulo eight, whereas the positive
divisors of 11 are 1 and 11. This is impossible. Nonprimitive
mechanical presentations reduce to their primitive mechanical root.

This is a whole-conductor argument on the same source, not a choice
of an unknown second cycle. It is the same cyclic-swap mechanism used
by L2911 on its distinct return alphabet; no claim of a new general
method is made. It is a concrete repair for this exact language and
demonstrates why the size obstruction does not rule out every
integrality-sensitive repair.

**First tests.** The [local evidence](evidence/_index.md) checks 559 small coprime count cells,
all literal rational parity rows, the 9/8 and 4/3 bands, the single
swap rotation, and g|11. Six larger exact profiles run through
(R,S,K)=(2309,1601,9421). In particular (401,278,1636) has
U_min>65536 and passes all simple-pair-power pin sizes as well as
their exact localized pins. Values printed as decimals are descriptive;
acceptance uses integers and Fractions.

**Exact scope.** The listed run-pin sizes, the repaired simple-pair
pin sizes, the minimum upper bound, count data and affine real orbit
identities are jointly satisfiable at unbounded valley count. A
contradiction based only on those inputs cannot be uniform. This does
not audit every rounded inverse cell, every reset-anchored distinctness
condition, or every possible ordinary-source height inequality.
There is no deduction here that all inverse consumers fail on these profiles.
