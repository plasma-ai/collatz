---
name: theory/g2_divergence/L4783_thue_morse_macro_exclusion/_proof
title: "A positive integer certificate and an explicit approximant"
desc: "A nonzero positive numerator converts approximation precision into a paid height bound; exact denominator cancellation supplies a nonperiodic instance."
tags: []
sources: []
created: 2026-10-28T07:20:00Z
updated: 2026-10-28T07:59:01Z
---

# A positive integer certificate and an explicit approximant

***

This is an author-recorded proof of
[[theory/g2_divergence/L4783_thue_morse_macro_exclusion/_index|the stated three-language exclusion]].
No external approximation theorem is used. All valuations are two-adic,
with v_2(0)=+infinity. Rational heights below are multiplicative.

## The common-slope identity

For a word w over {2,3}, composition in chronological order gives

    f_w(z)=(3^o z+E_w)/2^t,
    (t,o,E)_(wd)=(t+d+1,o+d,3^d E+2^(t+d)).

For the three pairs in the statement this gives:

| u | v | t | o | E_u | E_v | Q | Delta |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 23 | 32 | 7 | 5 | 172 | 136 | 115 | 36 |
| 223 | 232 | 10 | 7 | 2348 | 2060 | 1163 | 288 |
| 233 | 323 | 11 | 8 | 5668 | 4696 | 4513 | 972 |

Write a=3^o, b=2^t, x=b/a and Q=a-b. In a binary macro code,
epsilon_j=1 chooses u and epsilon_j=0 chooses v. Set

    V_j=Q z_j+E_v,   M=Q Delta,   A_0=a V_0,
    delta=v_2(Delta),   c=A_0/M.

Every actual macro satisfies b V_(j+1)=a V_j+M epsilon_j, hence

    b^m V_m=a^m V_0+M sum_(j<m) epsilon_j b^j a^(m-1-j).

For P_m(X)=sum_(j<m) epsilon_j X^j this is

    c+P_m(x)=b^m a^(1-m) V_m/M,
    v_2(c+P_m(x)) >= t m-delta.                     (1)

Here Q and a are odd. Integrality of the actual endpoint supplies the
last inequality. Positivity of the ordinary root supplies A_0>0 and
M>0. Intermediate literal guards specify the intended dynamics; no
independent choice of a new root is made at a later cut.

## The positive certificate

More generally let R=p/q>=0 be reduced, q>0, and suppose
v_2(P_m(x)-R)>=s. Put s_0=min(t m-delta,s). Then

    I=A_0 q+M p>0,
    v_2(I)>=s_0+delta+v_2(q),
    I<=(A_0+M) max(p,q).

The first line makes I a nonzero positive ordinary integer. Therefore
2^v_2(I)<=I, and

    s_0+delta+v_2(q)-log_2 max(p,q) <= log_2(A_0+M). (2)

This pays the whole source and the reduced rational height. No zero
exception or source-involving exceptional subspace remains: real sign
excludes I=0. A merely two-adic source does not supply this positive
ordinary integer. A rational source would need its denominator paid
before the same argument could be used.

If integer polynomials A,B satisfy B F-A=0 modulo X^k for a binary
series F sharing the observed prefix, with k<=m and B(x) nonzero, then

    v_2(P_m(x)-A(x)/B(x)) >= t k-v_2(B(x)).         (3)

Its evaluated sign is a separate hypothesis of (2). Formal order,
denominator valuation and reduced height cannot be conflated.

## The explicit nonperiodic series

Let epsilon_j be binary digit-sum parity and set

    F(X)=sum_(j>=0) epsilon_j X^j,
    D(X)=product_(j>=0)(1-X^(2^j)).

The unique binary expansion of j shows that the coefficient of X^j
in D is (-1)^epsilon_j. Thus

    F(X)=(1/(1-X)-D(X))/2.                          (4)

For h=2^r put D_h(X)=product_(j<r)(1-X^(2^j)); its degree is h-1
and D(X)=D_h(X)D(X^h). The first four coefficients of D(Y) are
1,-1,-1,1. Subsequent coefficient differences are 0 or +/-2, so

    (1-Y)D(Y)-(1-2Y)=2Y^3 H(Y),
    H(Y) in Z[[Y]], H(0)=1.                         (5)

Define the rational function

    R_h(X)=(1/(1-X)-D_h(X)(1-2X^h)/(1-X^h))/2.

Equations (4) and (5) give the exact identity

    F(x)-R_h(x)=-D_h(x) x^(3h) H(x^h)/(1-x^h).

Since v_2(x)=t>0, every factor on the right except x^(3h) is a
two-adic unit. Consequently

    v_2(F(x)-R_h(x))=3t h.                          (6)

The factor two in (5) cancels the division by two in (4). For any
finite Thue-Morse prefix with m>3h, its omitted tail has valuation
at least t m, so v_2(P_m(x)-R_h(x)) is also exactly 3t h.
These identities are formal and hold after two-adic evaluation.
Real evaluation below is used for the rational sign and height;
no equality between different completions is assumed.

## Denominator cancellation and real sign

Let C_h=product_(j<r)(a^(2^j)-b^(2^j)), so D_h(x)=C_h/a^(h-1).
For h>=2 the last factor a^(h/2)-b^(h/2) of C_h cancels from
a^h-b^h. Write the remaining product as C'_h. Then

    R_h(x)=[a/Q-C'_h*(a^h-2b^h)/
                    (a^(h-1)*(a^(h/2)+b^(h/2)))]/2.

Combining the two terms over the displayed common denominator,
including its factor two, gives the difference of two odd integers
in the numerator. That factor two therefore cancels. All other
denominator factors are odd. If R_h(x)=p_h/q_h is reduced with q_h>0,

    q_h odd,
    q_h<=Q a^(h-1)(a^(h/2)+b^(h/2))
        <2Q a^(3h/2-1).                            (7)

All three alphabets have 0<x<1 and 2x^2<1. For h>=2,
0<(1-2x^h)/(1-x^h)<1 and 0<D_h(x)<1. Since 1/(1-x)>1,

    0<R_h(x)<a/(2Q).                                (8)

This proves the needed sign uniformly in h. Additional cancellation
in the reduced rational only improves (7).

## The fixed-source bound

Assume t(m-3h)>delta. Equation (1) then has valuation strictly above
3t h. Equation (6) gives

    v_2(c+R_h(x))=3t h.

Using the odd denominator in (7), the positive integer
I=A_0 q_h+M p_h has valuation 3t h+delta. Equations (7) and (8) give

    2^(3t h+delta)<=I
        <2Q a^(3h/2)*(V_0+Delta/2).

Taking logarithms proves the strict inequality in the statement.
Its coefficient gamma=3t-(3/2)log_2(a) is positive because
2^(2t)>3^o for each of the three pairs. With z_0 fixed, the right
side is fixed, whereas an infinite code admits arbitrarily large
dyadic h and m=4h. This is impossible. If the entire code begins
after a fixed finite ordinary prefix, apply the same argument to
that prefix's actual positive endpoint, retaining its full height.

The code is not eventually periodic. If p were an eventual period,
then for all sufficiently large k,
epsilon_(2^k-p)=epsilon_(2^k)=1. But the number of binary ones in
2^k-p is k minus the number in p-1, so its parity alternates with k.

## Source scope and controls

For z_0=7(3^N-1)/22 the right side of the finite bound is
N log_2(3)+O_(u,v)(1). It never replaces N by a least residue after
a cut. On the subsequence m=4h the time coefficient is
4t log_2(3)/gamma, too large for the desired power-boundary bound.
Ordinary nonpowers also obey the certificate when their full height
is paid. The theorem provides no arbitrary-code selection or cover.

For the quinary 23/32 pair the same algebra has a=5^5, b=2^7 and
still gamma>0. It excludes the same prescribed infinite code, not
other quinary codes. At the literal quinary root 14743768, after
prefix 3322 the next macro is 23, whereas this code begins 32.
Its c+R_2 has valuation zero rather than 42. The full literal
332223 prefix ends at 214550063188.

For the signed map 3x-1, the native coordinate is z=x-1,
whereas the positive map uses z=x+1. The positive signed cycle
x=5,7,10,5 therefore has anchor z=4 and a constant depth-two
word. Its native centre (9-8)z-4 vanishes.
It satisfies neither the distinct-macro code condition nor the
positive nonzero centre premise of an ordinary repetition bound.
No step here excludes that cycle.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/evidence/_index|exact evidence checks finite errors, denominators, unchanged original powers and these controls]].
It is author evidence, not independent verification of the infinite
argument. The complete argument above is the warrant for the
author-recorded theorem.
