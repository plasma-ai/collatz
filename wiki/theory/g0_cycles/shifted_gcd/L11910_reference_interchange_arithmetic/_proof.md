---
name: theory/g0_cycles/shifted_gcd/L11910_reference_interchange_arithmetic/_proof
title: "Proof: Exact arithmetic of compatible reference changes"
desc: "Full return divisors and endpoint valuations determine the cost of changing a compatible reference."
tags: []
sources: []
created: 2026-10-29T10:33:42Z
updated: 2026-10-29T10:33:42Z
---

# Proof: Exact arithmetic of compatible reference changes

***

## Return numerators and two protected contexts

Use the conventions on the [claim page](_index.md). The explicit expansion is

\[
S_W=\sum_{i=0}^{n-1}
  2^{\sum_{h=0}^{i}s_h}3^{\sum_{h=i+1}^{n-1}r_h}.
\]

Every D is prime to six. For C prime to six, the first term gives the exact
dyadic valuation of the fixed phase, and \(S_W\equiv Q\pmod a\)
gives \(CS_W/D\equiv C\pmod a\). Rotation preserves the reduced
denominator. An integer fixed phase therefore makes every cyclic phase
integer with the exact prescribed valuation.

If an ordinary phase and a rational reference share f future letters,
their difference after those letters has dyadic valuation at least one.
Transporting back gives divisibility by \(2^{1+\sum_f s}\) in the
localization away from six. If they share p past letters, their earlier
phases are both C modulo a; transporting forward gives divisibility by
\(3^{266+\sum_p r}\). Thus \(q_*z-p_*\) is divisible by the full
M. This proves integrality of k without treating the future and past as
independent lifts.

## One interchange

Let U,V have the same length and number of B letters. Their P,Q,D agree.
If V replaces one AB at position k by BA, composition of the two-letter
block changes its intercept by \(-Ca/(2b)\), leaving its multiplier
unchanged. If prefix precedes the block and tail follows it, multiplication
by the complete denominator Q gives

\[
S_V-S_U=-abQ_{\rm prefix}P_{\rm tail}.             \tag{1}
\]

The reverse interchange changes the sign. Assume now that
\(z=CS_U/D\) is the one ordinary source. Then

\[
\gcd(D,CS_V)=\gcd(D,C(S_V-S_U))=\gcd(D,C)=g.
\]

The reference denominator is exactly D/g, and at any protected context

\[
k_V=\frac{Dz-CS_V}{gM}=-\frac{C(S_V-S_U)}{gM}.     \tag{2}
\]

The ordinary-source hypothesis is essential to the first equality of
gcds. No reference is being asserted to be a second ordinary orbit.

## Several changes and their endpoint valuations

For distinct equal-length, equal-weight U,V, let h and ell be the first
and last differing indices. Necessarily h<ell. Then

\[
u=v_2(S_V-S_U)=422+\sum_{i<h}s_i,\qquad
v=v_3(S_V-S_U)=266+\sum_{i>\ell}r_i.              \tag{3}
\]

Before h the expansion summands agree, since prefix counts and total counts
agree. At h their difference is a product of powers of two and three
times 2-3 or 3-2. All subsequent summands have higher dyadic valuation,
proving the first equality. At and after ell the summands agree, because
the prefix counts have rejoined. The term ell-1 has the displayed triadic
valuation with coefficient 3-2 or 2-3; every earlier term has higher
triadic valuation. This proves the second equality and also S_V!=S_U.

Write \(S_V-S_U=2^u3^vH\), with H prime to six, and put
\(g=\gcd(D,CH)\). If the U-phase z is ordinary, exactly as in (2),

\[
q_V=D/g,\qquad
k_V=-\frac{CH}{g}2^{u-e_2}3^{v-e_3}.             \tag{4}
\]

The coefficient CH/g is a nonzero integer prime to six. If the differences
avoid a context's prescribed prefix and suffix, u-e2>=421 and v-e3>=0.
If they avoid the union of two adjacent symmetric radius-j contexts, the
extra protected future input gives v2(k_old)>=843. At the next phase
v2(k_next)>=421 and v3(k_next)>=266. More precisely, using the same
reference and its rotation preserves its denominator and gives

\[
k_{\rm next}=\frac{3^{r(\mathrm{dropped})}}
                   {2^{s(\mathrm{appended})}}k_{\rm old}.   \tag{5}
\]

Both full contexts are retained in this statement. The shared integer unit
CH/g, rather than just a canceled divisor, governs the two coordinates.
No bound on this unit is asserted.

## Complete real response

For a single AB-to-BA interchange, let e be the block exit and
\(R=P/Q<1\). At every boundary i other than the changed block's
interior, let R_(e,i) be the multiplier on the unchanged cyclic arc from e
to i. For the two complete rational closed words,

\[
z'_i-z_i=\frac{-Ca}{2b}\frac{R_{(e,i)}}{1-R}.     \tag{6}
\]

At the block exit the difference solves delta=R*delta-Ca/(2b); propagate
along unchanged affine rows to obtain (6). Subtracting (6) at two phases
gives the exact response of their signed difference. Absolute differences
need not have the same direction of change, even when both complete local
contexts remain unchanged.

## Controls and use

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/reference_selection|reference-selection analysis retains the exact sign and cancellation controls]].
For the odd multiplier five, (1) has an extra factor 5-2=3, so the
conditional denominator becomes D/gcd(D,3C). Changing the sign of C does
not invalidate the algebraic gcd calculation; it does not produce a cycle
exclusion for the native negative map. These identities exclude neither
ordinary closure nor q=1. They identify what a paid reference selection
would still have to bound.
