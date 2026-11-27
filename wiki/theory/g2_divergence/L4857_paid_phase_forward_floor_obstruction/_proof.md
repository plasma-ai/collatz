---
name: theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/_proof
title: Inserted expanding loops and ordinary convergent completions
desc: Exact negative shadows force finite ordinary bursts; complete prefix multipliers and terminal powers of two certify the forward floor and input depth.
tags: []
sources: []
created: 2026-10-27T11:20:00Z
updated: 2026-10-27T11:20:00Z
---

# Inserted expanding loops and ordinary convergent completions

***

This proves [[theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/_index|L4857]]
at author standing. Use its words H,V,E,C,P and original formula m.
For a word w of length l and weight s write
T_w(x)=(3^s x+C(w))/2^l. Every nonzero word has ternary-unit carry.
Integrality of this endpoint specifies exactly the literal input residue
modulo 2^l, as successive reduction modulo two shows.

## The rational shadows specify only finite cylinders

For r>=0 put

    eta_r=-17-13(2048/2187)^r,
    zeta_r=(2^25 eta_r+565407437)/334611.

All denominators are odd. The exact literal histories are

    zeta_r -- H V^r E --> -146/17 -- C --> -146/17,
    m(zeta_r)=eta_r -- V^r P --> -1.

Here V fixes -17 and has multiplier 2187/2048. The H identity is

    T_H(x)+17=(2187/17)(m(x)+17).

At r=0, direct rational iteration gives H on zeta_0=-441225523/334611,
E from -28720/17 to -146/17, C fixing -146/17, and P from -30 to -1.
For r>0 the difference zeta_r-zeta_0 is divisible by 2^25 in the
odd-denominator rationals, preserving H. At the H endpoint, its difference
from -17 has valuation 11r. The same holds for eta_r+17. Both therefore
follow V for r complete periods, after which the two endpoints are
-28720/17 and -30 respectively. This proves the displayed histories.

No negative shadow is asserted to be an ordinary positive source. It
determines the binary cylinders that the positive constructions below use.

## Paying the finite forward floor

The homogeneous prefix multipliers of H and V have minimum one. Their
full multipliers are 3^16/2^25 and 3^7/2^11. The minimum for E followed
by C is 3^6/2^18; C itself has minimum 1/2 and full multiplier 81/64>1.
These are finite exact products of the displayed bits. It follows that

    min prefix multiplier on H V^r E C^infinity
      =min(1,3^(7r+22)/2^(11r+43)).

Exact integer comparison gives a value below one at r=85 and at least
one at r=86. Fix r=86. Then every prefix of w_q=H V^86 E C^q has
homogeneous multiplier at least one. Its additive carry is nonnegative.
Consequently every ordinary positive n following w_q satisfies
T^t(n)>=n for all 0<=t<=L=988+6q.

## The same original output has a deep burst

The H cylinder is n=31435423 modulo 2^25. The original m is integral
there, positive at the least source (where m=313463), and has positive
slope less than 1/100 and negative intercept. Thus 0<m<n/100 on the
entire positive cylinder.

The input n agrees with zeta_86 modulo 2^L. The numerator 334611 in m
is odd, so m(n) agrees with eta_86 modulo 2^(L-25). The literal prefix
V^86 P has length 954 and takes eta_86 to -1. After those same 954
steps, the actual m(n) therefore agrees with -1 modulo
2^(L-25-954)=2^(9+6q). Its next 9+6q parity bits are ones. This follows
from the same original n and m throughout, with no new output completion.
The envelope at output time zero is at least

    3(9+6q)-2*954=18q-1881.

## Full positive convergent completions

Let S be the weight of w_q and c=C(w_q). Since c is a ternary unit,
there are arbitrarily large K>=1 with

    2^(L+K)=c modulo 3^S.

Indeed 2 generates the units modulo 3^S: it has order two modulo three,
and binomial induction gives v3(4^(3^j)-1)=j+1, so its order modulo
3^S is 2*3^(S-1), the number of units. Increase K by this period as
often as needed and define

    n=(2^(L+K)-c)/3^S.

This is an arbitrarily large positive ordinary integer. Its affine
endpoint after w_q is 2^K, so the whole literal future is
w_q 0^K (10)^infinity. It converges, rather than witnessing a bad orbit.

For the shortcut map, d_n(t) is the length of the consecutive one-run
starting at t. The five initial ones contribute 15 to D_n(0).
Inspection of the finite words H,V,E,C shows that every other run has
3d_n(t)-2t<15; repeated C periods only move identical runs later.
The inserted zeros contribute at most zero and the final (10) cycle has
depth at most one, at times greater than L. Hence the full envelope is
exactly 15, not merely a truncated-prefix envelope.

## Scope, controls and retained checks

The sources vary with q and K. No single positive source has been given
an infinite forward floor; there is no divergent counterexample and no
failure of a source-dependent eventual H2 theorem. Moreover all these
sources begin the A cylinder of
[[theory/g2_divergence/L4858_original_coalescent_descent/_index|L4858]],
which supplies another smaller original sharing the complete future.
This is why the weak forward-floor obstruction is compatible with full
component minimality excluding the entire cylinder.

The construction is an obstruction to a proposed bound, not an argument
for convergence of a cousin map. Its affine words, positive carries and
negative cycle identities explicitly use 3x+1; replacing the map requires
rechecking each identity. The positive 3x-1 cycle and projection maps for
5x+1 are not excluded by it.

The executable evidence checks q=1,2,10,100,500, including actual finite
positive inputs and their same-original outputs. For q=500 it certifies
the floor through time 3988 and output envelope at least 7119. Symbolic
completions use modular equality and an exact size bound; no enormous
power is expanded. The all-q proof is the algebra above, not the sample.
