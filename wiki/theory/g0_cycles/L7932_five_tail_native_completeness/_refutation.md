---
name: theory/g0_cycles/L7932_five_tail_native_completeness/_refutation
desc: "An inhabited native half cell can require more than five final exponent changes; a six-tail correction repairs the retained example."
tags: []
sources: []
created: 2026-10-28T10:45:01Z
updated: 2026-10-28T10:45:01Z
---

# theory/g0_cycles/L7932_five_tail_native_completeness/_refutation

***

The source word is

    (3,2,1,4,1,1,1,1,6,1,2,3,1,1,1,1,3,1),

with d=4371895, x_0=19303019, t=9, a=17, D=111389 and M=150755.
Its 18 distinct positive odd values are reconstructed from the exact
ordinary equations in the retained input. Its absolute half-height is
nonconstant. Thus the word is primitive and satisfies the claimed domain.

For each of the 18 source phases, retain its first k=t-r exponents and
put E equal to their sum. If A=a-E<r there is no positive r-word tail.
Otherwise enumerate every composition of A into r positive parts and form
the complete candidate word v. Test D|d rho(v) directly and reconstruct
the entire ordinary cyclic row whenever this holds. For r=1,...,6 the
exact numbers of phase-tail tests and accepted targets are

    (16,0), (50,0), (189,0), (658,0), (2526,0), (8431,1).

The r=5 domain contains every candidate in the asserted conclusion,
including any with a longer shared prefix. Its 2526 exact tests all fail.
The r=6 success proves the antecedent is inhabited and supplies a repair:
at source phase 3, the retained prefix is (4,1,1), and

    v=(4,1,1,2,2,1,2,1,3), rho(v)=188209,
    y_0=d rho(v)/D=7386995.

The source phase starts at 12583667; the target's shift is -5196672.
All target values are positive odd, its ordinary edges close, and its
primitive odd and shortcut ranks are 9 and 17, below 18 and 34. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/finite_repairs|full normalized witness]] retains both source endpoints,
the signed charge, complete inclusive envelope and upper zero carry checks.

The executable computes these counts from the declared full finite domains
and compares them to the displayed values; it does not rely on cached hits.
Scaling the native source and forcing by 19 gives the same acceptance
pattern at d=83066005. This is a consistency control, not a second invariant.
The unit residue of rho(v) is 76820 modulo D, so this native target is not
a unit target. No eligible ordinary unit source is supplied by the example.
