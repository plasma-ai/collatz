---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/projection_repairs
title: "Projection repairs and the remaining source input"
desc: "Failed coefficientwise halving, native continuation, canonical costs and the precise ordinary unit forcing gap."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:15:00Z
---

# Projection repairs and the remaining source input

***

At an actual odd source cut, the leading coefficient X of G_w is odd
and every other coefficient is even. Put

    G_minus=(G_w-Y^(k-1))/2, X_minus=(X-1)/2,
    (Y-m)*G_minus-X_minus*(Y^k-Q)=(d*F_w+m*Y^(k-1)-Q)/2.

This follows directly from [[theory/models_computation/L9627_integral_source_quotient/_index|L9627]]. Interpreting the
right side automatically as a legal word numerator is false: for a
unit nonterminal source k>=2, its leading coefficient is 2 but its
constant coefficient (2^s_(k-1)-Q)/2 is negative. At multiplier 5,
offset 1, its leading coefficient is 3, not a power of two. At 3x-1
the sign is incompatible with a numerator at offset -1. Coefficient
flooring alone does not construct the required word.

## Native continuation from centred seeds

For multiplier 3 take each actual odd phase x and

    y=(x+d)/2^r-d>0, 1<=r<=v_2(x+d),

when x+d is nonzero. At d=1,r=1 this is X_minus. Following the native
map strictly inside (0,M) repairs legal parity, with an exact finite
exit-or-repeat rule. It does not force confinement or nonterminality.

At offset 235 the phase 893 with r=2 yields 47, whose cycle is
47,188,94. At offset 233 the phase 3209 with r=1 yields 1488 and reaches
the 107-cycle of [[theory/models_computation/L9629_native_all_period_height/_index|L9629]] after 16 steps, with complete
transient and cycle maximum 1792 below the source maximum 6418.
Applying the same construction to that 107-cycle yields 28 positive
seeds and no orbit confined below 1792. This tests continuation past
the first favorable example. The signature (107,48) fails p<2k, so it
cannot be a positive nonterminal ordinary unit cycle.

When gcd(3,d)=1, both this seed rule and the native orbit preserve
gcd(x,d). At d=233 this prevents the primitive source from reaching
{233,466}. At d=1 the invariant is empty. Thus native terminal
avoidance is not a unit terminal-recovery theorem.

## Full cost of the long native output

Retain the actual source arc 0:6418->3209. For target minimum Z=5,
take U to be its 107-letter word in L9629 with the final 0 removed.
Then

    h=3204 in (0,3209), |U|=106,
    A_U=79766443076872509863361,
    S_U=3481958728528903869414281124995,
    Delta=162259276749446920314705500424767,
    J=519878722705227932688316423360953468=Delta*h.

The canonical native seed exponent is e=23271428043203219932360.
Its complete prefix maximum, after one step, is

    (3*2^e-2433889132656122567809287708208392)/159532886153745019726722.

The separate ordinary unit-prefix exponent is 43362051827545999052521,
with maximum after one step

    (3*2^e-10445876105820268531370333511624)/159532886153745019726722.

The exact order modulo 3^48 is 2*3^47. The evidence constructs every
3-adic logarithm lift, checks full parity and compares every prefix
symbolically. It never expands these enormous powers. The signed seed
shift is integral and negative. Large canonical cost is explicitly
retained rather than identified with the small output maximum.

## Literal odd projection and the next link

[[theory/models_computation/L9628_source_odd_projection/_index|L9628]] replaces centred division by the largest odd
integer at most (x-1)/2 and constructs three capped native outputs
with p'<2k'. It also reproduces the original offset-235 output of
maximum 2060. In the counterexample refuting L9629, the native source
of maximum 6418 has no smaller target of that shape, irrespective of this
seed rule. The rule is a tested construction with no native success theorem.

[[theory/models_computation/L9630_unit_projection_height/_index|L9630]] rules out height control from a smaller ordinary
unit seed and a terminating prefix alone. The exact remaining input is:

**Open:** from the complete globally least-maximum nonterminal ordinary
unit source, force one projected seed to stay below its source maximum
and repeat with p'<2k', or derive a source-conditioned quotient correction
that satisfies the same full requirements. A terminal repeat is rejected;
no faithful recovery argument is supplied for it.

The next useful attack must keep all coupled coefficients of G_w and
the closed-source phase equations when classifying exits and terminal
outcomes. The first tests of this construction are retained and do not
refute that unit-specific implication. Enlarging a native census,
assuming regularity, or using independent smaller-seed inequalities
does not supply it. No claim of a proved selector or an exhaustive
prohibition on other arithmetic constructions is made.
