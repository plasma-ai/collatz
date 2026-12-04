---
name: theory/models_computation/L9726_one_state_peak_optimality/_proof
title: "One-state P/Q substitutions cannot lower the complete peak: proof"
desc: "All 7350 same-type one-state substitutions attain a production at least as high as the source peak."
tags: []
sources: []
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# One-state P/Q substitutions cannot lower the complete peak: proof

***

Put P=12122, Q=1212122 and x=(93312z+319)/13. A word t of
length n and exponent sum E has return

    F_t(y)=(3^n y+N(t))/2^E,
    N(t)=sum_(j=0)^(n-1) 3^(n-1-j) 2^(a_1+...+a_j).

Choose any positive words t_P,t_Q of types (5,8),(7,11), and put

    nu=N(t_P)/13,
    mu=(139N(t_P)+13N(t_Q))/13.

Coefficient comparison gives

    F_(t_P)(mu z+nu)=mu(243z/256)+nu,
    F_(t_Q)(mu z+nu)=mu((2187z+1)/2048)+nu.

For z=10 modulo13 the target cut is integral, since 139*10+1=13*107.
It is positive and odd: the word numerators are odd and 139N(t_P)+13N(t_Q)
is even. On a closed source the substituted word has the same total type.
The cycle equation, with odd denominator 2^E-3^n, fixes the native
2-adic input cylinder of the substituted word. Thus each phase is an
ordinary odd integer with the prescribed exact valuation. It cannot be
terminal, since a repetition of the terminal exponent2 word has E=2n,
whereas each mixed P/Q type has E<2n. This establishes the constructor
class before comparing its height.

Let Z be the greatest source cut. P contracts every positive z, while
Q expands it. The greatest cut is a P-input and follows Q. The source
complete maximum, including every unhalved production, is

    M=T(x(Z))=(16x(Z)-4)/3.

Both the t_P row at mu Z+nu and the t_Q row at
mu(2048Z-1)/2187+nu are actually attained. Their productions are affine
functions of Z. Enumerate every positive composition: there are
binomial(7,4)=35 choices for t_P and binomial(10,6)=210 for t_Q.
For 7339 pairs an attained line has slope at least that of T(x(Z))
and is already strictly greater at Z=10. It therefore exceeds M for
every ordinary source, since z is a positive integer congruent to10mod13.
For the remaining eleven pairs an attained line is exactly T(x(Z)):

    (12122,1212122), (12122,1212212), (12212,1212212),
    (12212,1221212), (21212,1221212), (21212,2121212),
    (21212,2121221), (21221,2121221), (21221,2122121),
    (22121,2122121), (22121,2212121).

The exhaustive certificate checks both row identities and every stated
comparison with exact rational coefficients. It raises an error on any
unclassified pair. Hence M' >= M for all 7350 substitutions. The
statement is a limitation of this one-state class, not a cycle exclusion
or an obstruction to changes of state, type or target orbit. The same
height comparison holds for rational sources with Z>=10; ordinary
integrality is used in constructing an ordinary target and in the floor.


[[theory/models_computation/L9718_integer_grouped_selector/_index|L9718 supplies the ordinary normalized coordinate and peak cylinder]].
