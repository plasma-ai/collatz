---
name: theory/models_computation/source_elimination/L5490_fractional_reentry_rank/_proof
desc: "A forced seven-letter suffix computes the new rank; the exact translation-exit word makes it larger than the original rank."
tags: []
sources: []
created: 2026-10-27T03:25:00Z
updated: 2026-10-27T03:25:00Z
---

# theory/models_computation/source_elimination/L5490_fractional_reentry_rank/_proof

***

This proves [[theory/models_computation/source_elimination/L5490_fractional_reentry_rank/_index|the fractional re-entry rank theorem]]
at author standing.

## Forced re-entry and its exact rank

If two integers agree modulo 2^b, their first b shortcut letters agree:
each actual common branch divides their difference by two and may
multiply it by three. This argument applies to negative integers too.
The first seven letters of -9 are OOOEEOE, ending at -5, with four
odd letters. Therefore, from Z=2^b X-9 and b>=10,

    y=T^7(Z)=81*2^(b-7)*X-5,
    m2=(3y+11)/4=243*2^(b-9)*X-1.

Both y and m2 are positive odd integers. Since 3 does not divide X,
the complete factorization of m2+1 at the primes two and three is
2^(b-9)*3^5*X. Hence

    rho(m2)=2^(b-4)*X=(Z+9)/16.

If X is an actual odd checkpoint immediately following an odd step,
the required ternary unit condition is automatic: 3X_old+1 is a unit
modulo three, and division by a power of two preserves that property.
There is no additional freely varying v3(X) at such an exit.

For any original threshold R, eligibility is exactly Z+9<16R.
A switch that strictly reduces a previous companion rank r requires
Z+9<16r. Equality is not a strict-rank switch.

## The literal family where the switch always fails

Start with the L5488 compiler m=(3n+11)/4 and source word
W0=(OOE)^7 OOEOE. It reaches X=256Z+895 at clocks 26/16.
Follow the paired gaps

    (1,1),(2,1),(1,1),(2,1),(2,1),(1,1),(1,2),
    (1,1),(2,1),(1,1),(2,2),(1,4),(1,2),(1,2),
    (1,2),(3,4),(1,2),(1,4),(2,2).

For a pair (g,a), the source word is O E^(g-1), and the companion
word is O E^(a-1). Denote their concatenations by D and U_D.
These nineteen pairs have lengths 27 and 35 and reach X=Z+6
at clocks 53/51. This is the translation prefix of L5488's C return.
Instead of its returning source gap two, use the actual source gap one.
Writing the new source value as Z and b=v2(Z+9), the translation rule
forces companion gap 1+b. Thus

    Z=T^54(n),       X=T^(52+b)(m),       2^b X=Z+9.

All source letters and endpoint parities in the statement are actual
guards. In particular b>=10 forces this final source value to be odd;
it is not a choice of a different next letter.

For any word, its affine numerator is computed from (A,B,D0)=(1,0,1)
by replacing it by (3A,3B+D0,2D0) at O and (A,B,2D0) at E.
Applying this finite recurrence to W0 D O gives 37 odd letters in
54 letters and

    Z=(A*n+B)/D0,
    A=450283905890997363=3^37,
    B=2107802658080990783,
    D0=18014398509481984=2^54.

Since A>16D0 and B>7D0,

    Z+9-16(n+1)=((A-16D0)*n+B-7D0)/D0 > 0.

The source begins 3 modulo 8 and is divisible by three, so
rho(n)=n+1. The entry calculation of L5488 gives
rho(m)=(n+5)/2<n+1; every guarded n is greater than three.
Combining these facts with the first part proves the asserted strict
chain of ranks. Positivity and the strict inequality leave no omitted
small positive exceptions on this domain.

Every representative of m2's canonical fiber has this same rank.
Changing representative or shifting its clock therefore cannot repair
the failed comparison with the original R.

The theorem keeps the original label and atom. It authorizes no
reassignment and no signed terminal flux. Its +1 branch, actual
OO entry and unit condition modulo three are specific to the
plus-three map; the native control cycles are unaffected.
