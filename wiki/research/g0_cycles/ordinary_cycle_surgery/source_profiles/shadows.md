---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/shadows
desc: "Binary reflection gives an integral relaxed cycle, but native normalization and arbitrarily long minimum guards do not supply cyclic closure."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/shadows

***

For an actual integer cycle 3X_i+c=2^e_i X_(i+1), e_i in {1,2}, c odd,
define

    Y_i=2^(e_i-3)(3X_i-c), f_i=2e_i-e_(i+1).

All Y_i are integers. For e_i=1, Y_i=(X_(i+1)-c)/2; for e_i=2,
Y_i=(3X_i-c)/2. Direct substitution, using
2^e+2^(3-e)=6 for e=1,2, proves

    3Y_i+c=2^f_i Y_(i+1), sum f_i=A.

Assume 3X_i>c to ensure positivity, as holds on an ordinary positive
unit source. The word f has letters 0,1,2,3. Its zero rows are exactly
the source 12 transitions, and exactly those Y_i are even. All other
Y_i are odd. Thus full integer closure survives reflection, but the
even rows apply 3Y+c instead of the native even division. This is not
a Collatz cycle.

At an ordinary source minimum m with c=1, e_0=1 and
Y_0=(3m-1)/4<m. If it is even, taking its odd core gives a still smaller
positive integer. Native normalization therefore provides an actual
smaller seed; it does not provide its return.

The direct repair replaces each even shadow by its odd core.
It fails to preserve the next row. If Y=2^s z is an even shadow,
the relaxed next state is 3*2^s*z+c, whereas the native next odd
state from z is (3z+c)/2^v2(3z+c). For positive c this is strictly
smaller, so direct equality with that next odd shadow is impossible.
The next repair follows the actual native trajectory until an exact
cycle or a declared cap. On the cleared S1,S2,V7 sources, the 16,15,16
defect cores respectively give no repeated state in 4096 native rows.
These capped tests are unresolved trajectories, not proofs of divergence
or of nonreturn. The changed forcing is the full source denominator;
none is an ordinary unit countercycle.

### Unit forcing and the base-cycle repair

Initial nontriviality can be proved in the full binary unit class. If an
even shadow has odd core one, its source value is

    X=(2^(s+2)+1)/3, s odd >=1.

Put t=(s+1)/2. Its actual unit orbit has prefix

    (1, 2^(t-1), 2+v2(3^t+1)),

where 2^(t-1) denotes t-1 copies of the exponent two. The last
exponent exceeds two. Thus a complete ordinary binary cycle cannot have
such a shadow. An odd shadow equal to one likewise forces the trivial
source. This protects only the initial normalized core, not its future.

The proposed minimum-guard repair still fails uniformly. For t>=1 set

    a=6t+1,
    z=(17*2^a-1)/3,
    m=(16z+1)/3.

These are positive odd integers; z=5 mod12. The source path from m
begins with exponents (1,2,1^a), and every proper state in that prefix
is strictly above m. Indeed the first two states are 8z+1 and
6z+1=17*2^(a+1)-1; the following a one-steps increase strictly.
The next exponent is 1+v2(17*3^(a+1)-1)>=4, so this is an open
binary prefix, not a closed binary source.

Its reflected minimum is Y=4z and its native normalized path is

    z -> 17 -> 13 -> 5 -> 1.

Therefore arbitrarily long, ordinary, minimum-guarded binary prefixes
do not ensure a nontrivial native return. The first instance is
z=725,m=3867,a=7. This is a uniform failure of the proposed local
repair, not a countercycle. The all-cycle input remains essential.
The native 3x-1 cycle through5 has shadow (4,11); its core1 lands
in the base cycle, so the sign-independent version fails too.

These formulas and the native controls are checked in
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/evidence/_index|the
exact shadow evidence]]. The capped nonreturn tests leave their eventual
fate unresolved. The complete-source ordinary selection gap is not
replaced by an open prefix or a normalized seed. The
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/donors|donor construction]]
changes exponent letters jointly and retains a separate primitive-block
objective, avoiding an unsupported native-return inference.
