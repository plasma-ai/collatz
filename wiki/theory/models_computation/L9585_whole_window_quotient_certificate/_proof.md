---
name: theory/models_computation/L9585_whole_window_quotient_certificate/_proof
title: "Proof of L9585"
desc: "Affine composition yields the whole changed divisor; a first-odd-letter recursion decides word realization without an independence assumption."
tags: []
sources: []
created: 2026-10-28T03:18:55Z
updated: 2026-10-28T03:18:55Z
---

# Proof of L9585

***

## Residual and all phases

Use the notation of
[[theory/models_computation/L9585_whole_window_quotient_certificate/_index|the statement]].
Composition has the convention F_(VR)=F_R composed with F_V.
Since F_R(v)=u and F_V(u)=v+r/2^ell,

    F_(VR)(u)=u+A_R r/(2^ell Q_R).

Its multiplier is 3^b A_R/(2^ell Q_R). Solving for the fixed point
gives y=u+A_R r/D'. Substitution into F_V gives
z=v+Q_R r/D'. If j=0, A_R=1. If j>0, D' is prime to 3 and
hence to A_R. Thus y is integral if and only if D' divides r.

The numerator of any binary affine word is nonnegative, and positive
when it contains an odd letter. With positive s and D', its fixed
point is positive in that case. A source cycle cannot have k=0; even
if V removes every odd letter and R contains none, VR has fixed point
zero. In this exceptional all-zero case the integer criterion still
describes its fixed point, but the displayed positive phase caps reject
it. Accordingly "integer cycle" in the criterion refers to ordinary
integer labels; positivity is imposed by the caps.

An integral affine fixed point realizes every native parity of its word.
For completeness, reduce D'y=sB_(VR) modulo 2: its first parity is the
first letter, since s is odd. After that native branch the rotated fixed
point is integral; repeating establishes all phases. This is also the
cyclic specialization of
[[theory/models_computation/L5210_seam_lattice_height_region/_index|L5210]].

With t=r/D', a V prefix has exactly the first expression in the cap
test. Along a prefix of R of length i and odd count j_i, its difference
from the corresponding source phase is

    (3^(j_i)/2^i)(z-v)=2^(h-i)3^(j_i)t.

This proves necessity and sufficiency of every stated inequality,
including both boundaries. They give the endpoint quotient interval

    max(ceil((1-u)/A_R),ceil((1-v)/Q_R)) <= t
        <= min(floor((M-1-u)/A_R),floor((M-1-v)/Q_R)).

For a strict descent, t=0 is impossible: retaining the same endpoints
would place an original source label on the output cycle. Determinism
then gives the source cycle and its old maximum.

At offset s the congruence on B_V is compatible only if
gcd(s,D') divides 2^ell v-3^b u. After that test it determines one
residue modulo D'/gcd(s,D'). At s=1 the modulus is exactly D'.
Actual numerator values still need to come from words; the congruence
alone does not supply them. If V=V_left V_right then

    B_V=3^(ones_right) B_left+2^(length_left) B_right,

which permits an exact join of actual half-words without assigning
independent free residues.

## Valuation decoder

For length ell and b ones, accept b=0 only when C=0, returning ell
zeros. For b>0 require C>0. The first odd position is necessarily
tau=v_2(C), because

    C=2^tau(3^(b-1)+2 C_suffix).

Require tau<=ell-b and C/2^tau>=3^(b-1). Continue with

    C_suffix=(C/2^tau-3^(b-1))/2,
    ell_suffix=ell-tau-1,       b_suffix=b-1.

Failure of any test rejects the word. The displayed decomposition proves
uniqueness; induction proves that every accepted word has the exact
numerator C, and every legal word is accepted. The type constraints
0<=b<=ell are checked at entry.

For positive integer endpoints y,z and odd positive s, suppose
C=(2^ell z-3^b y)/s is an integer. If the decoder accepts V, affine
composition gives F_V(y)=z. Moreover

    3^b y+sB_V=2^ell z

is the full parity congruence modulo 2^ell from L5210. Thus the actual
native orbit follows V, ends at z, and has b odd steps. Conversely an
actual orbit with those data has numerator C and is accepted by the
decoder. This semantic equivalence shows why division by s disappearing
at s=1 does not supply a return word.

For example ell=3,b=2,y=10,z=12 at s=1 gives C=6. The possible
numerators of this type are 5,7,10. The decoder rejects 6 even though
it lies strictly between the extreme legal values; the actual orbit
10,5,8,4 has a different endpoint and odd count.
