---
name: theory/models_computation/L5215_cyclic_block_moment/_proof
title: "Proof of L5215"
desc: "Equal-type block exchanges preserve a cyclic position moment through arbitrary layers and powers; unequal lengths have an explicit moment and numerator defect."
tags: []
sources: []
created: 2026-10-27T13:30:00Z
updated: 2026-10-27T13:30:00Z
---

# Proof of L5215

***

Let U and V have equal length and h ones, and let their starting
positions differ by d. The moved ones contribute +hd and -hd to S;
the intervening positions are unchanged. Thus S is unchanged. A left
cyclic rotation by r positions changes S by -kr+pj for an integer j,
so it preserves S modulo gcd(p,k).

For q copies of a word,

    S(w^q)=q S(w)+pk q(q-1)/2.

For equal-type words the second terms cancel. Their repeated moment
difference is q times the original difference and the repeated modulus
is q*g, so the relative obstruction persists.

For arbitrary lengths, U moves right by l_R+l_V, V moves left by
l_U+l_R, and R moves by l_V-l_U. This gives the general position
formula. Substitution of l_U=2h_U,k_U=h_U and l_V=2h_V,k_V=h_V
gives its balanced specialization, including h_U=0 or h_V=0.

For affine composition the numerator of URV is

    a_V a_R b_U+a_V b_R q_U+b_V q_R q_U,

and that of VRU is

    a_U a_R b_V+a_U b_R q_V+b_U q_R q_V.

Subtract and then multiply by the preceding denominator q_P and
following multiplier a_S. The total multiplier and denominator are
unchanged, proving the stated defect.

At odd offset s the numerator defect is multiplied by s. If the source
is integer with raw divisor D, the edited word is integer exactly when
D/gcd(D,s) divides the unit defect. This is a whole congruence, not
independence of the choices. Positivity and full maximum bounds must
still be checked on the complete edited cycle.
