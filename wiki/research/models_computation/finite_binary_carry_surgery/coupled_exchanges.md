---
name: research/models_computation/finite_binary_carry_surgery/coupled_exchanges
title: "Coupled exchanges and integer boundary differences"
desc: "Disjoint parity exchanges have additive exact defects; several edits and two layers repair finite failures, while source-to-integer-output selection remains open."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T13:43:36Z
---

# Coupled exchanges and integer boundary differences

Let w have p letters, k ones and full unit affine map (Az+B)/Q,
with A=3^k, Q=2^p, D=Q-A>0. A source satisfying D dividing B
is a literal integer cycle. Editing the word preserves integer closure
only if its new numerator also vanishes modulo D. Common period and
odd count alone do not preserve that condition.

## An exact coupled congruence

Choose disjoint unequal adjacent pairs, with indices counted from 0.
Replacing 10 by 01 at position i changes B by

    u_i=2^i 3^(number of ones after position i+1).

The reverse exchange changes B by -u_i. Indeed the two pair maps
are (3z+1)/4 and (3z+2)/4; preceding denominators and following
multipliers give the displayed weight. Other disjoint exchanges do
not change those downstream odd counts. For any such set S,

    B_S-B=sum_(i in S) sigma_i u_i,
    sigma_i=+1 for 10->01, and -1 for 01->10.

This is exact composition, not a linearization. For a unit integer
source, the target is integral exactly when this signed sum is zero
modulo D. At a common offset s, with the source already integral,
replace D by D/gcd(D,s). Every cyclic set is represented by choosing
a cut outside its pairs.

For two exchanges i<j, put d=j-i and let q be the difference of
their downstream odd counts. Cancelling powers of 2 and 3 gives

    D divides sigma_i 3^q+sigma_j 2^d.

The complementary arc gives the same relative sign relation, since
2^p=3^k modulo D. Disjoint unequal pairs require

    2<=d<=p-2,  1<=q<=d-1,  1<=k-q<=p-d-1.

The complete type test for 3<=p<=100, p/2<k<p and D>1 has no
such pair, for either relative sign. The evidence enumerates these
finite ranges exactly. This is not a theorem excluding pairs for
all p, and would not exclude the source cycles even if extended.

## Separate failures can cancel jointly

At offset 59, the source word 0011001111 has D=295, B=5780 and
integer labels

    (1156,578,289,463,724,362,181,301,481,751).

Exchange the 01 pairs at 1 and 5. The individual changes -486 and
-864 give numerators 5294 and 4916, neither divisible by the unpaid
factor 5. The simultaneous output is 0101010111, with B'=4430 and
labels

    (886,443,694,347,550,275,442,221,361,571).

The maximum decreases and no old label is retained. The source's
minimal offset is exactly 59; the offset was not enlarged to pay the
output denominator. The congruence is 3^2+2^4=25 modulo 5. At unit
offset the whole D, rather than just this factor, would have to cancel.

More edits genuinely enlarge the repair. At offset 233 the word
0011100111011 has maximum 7228. Exchanges at 1,4,6 give
0101011011011 with maximum 6418. No pair of exchanges, at any
cyclic cut, gives a smaller integer maximum from this source. That
finite exclusion is rebuilt by the evidence.

Full-modulus cancellation is also possible for rational sources:

    w=01101110, B=574, D=13,
    v=10011101, B'=665, exchanged pairs 0,2,6.

The defect is 91=7D. The maximum falls 1148/13 to 1004/13, but
every phase of both cycles still has denominator 13. Congruence
preservation without source unit integrality does not create it.

## A restriction using actual integer differences

[[theory/models_computation/L5205_exchange_boundary_difference/_index|L5205 proves a sign-preserving boundary system]]
for two unit integer cycles related by one disjoint exchange layer.
Group each exchanged pair as one block and untouched letters singly.
At block boundaries delta=n-n' is nonzero and updates by

    untouched 0: delta/2;       untouched 1: 3delta/2;
    source 10: (3delta-1)/4;    source 01: (3delta+1)/4.

The sign stays fixed at boundaries. For eta=abs(delta), even values
can halve or multiply by 3/2; odd values go to floor((3eta+1)/4).
The minimum is at least 8 for any nonterminal unit integer pair.
The excluded minimum-4 orbit is 4,6,9,7,5; its source and target
are exactly denominator-13 rational cycles. Integral differences are
therefore insufficient to lift a boundary orbit to integral labels.

This is not a smaller literal Collatz orbit: the even expansion
eta -> 3eta/2 is an explicit mismatch. No classification above the
proved small-minimum range is asserted. A source-to-boundary-orbit
supplier and an integer lift both remain open.

## Height requires crossings, not pointwise lowering

[[theory/models_computation/L5204_cycle_product_antichain/_index|L5204 proves the symmetric product constraint]]
product_i (4n_i+s)/(2n_i+s)=3^k for positive offset s. Its factors
are strictly increasing. A same-type maximum descent must raise some
labels and lower others, even after sorted matching. It cannot use
the everywhere-lower comparison that proves terminal-insertion height.

For an aligned same-length edit at offset s, subtraction gives

    delta_(i+1)=a_i delta_i/2                    if parities agree,
    delta_(i+1)=n_i+(s+delta_i)/2               for 1->0,
    delta_(i+1)=-n_i+(3delta_i-s)/2             for 0->1.

The integer delta_i is even in the first case and odd in the other
two. The flip choices are therefore not independent Boolean controls.
Equivalently delta_(i+1)=n_(i+1)-T_s(n_i-delta_i). An interpolated
real fixed point does not supply this closed integer correction orbit.

If a unit candidate word v has prefix data (a_t,b_t,2^t), its exact
strict-height conditions, once B_v/D is integral, are

    a_t B_v+D b_t <= D 2^t(M-1),    0<=t<p.

Every phase must be included. D>0 supplies positive rational phases,
and source E=2k-p>0 prevents an integral same-type output from being
terminal. No primitive-word filter is permitted.

## Two layers escape a genuine one-layer failure

Only the final word of a simultaneous surgery needs integer closure.
At offset 209 the exact path is

    00001101101111 --pairs 3,6--> 00010110101111
                   --pairs 2,7,9--> 00100111010111.

The source labels are

    (3760,1880,940,470,235,457,790,395,697,1150,575,967,1555,2437),

and the target labels are

    (2356,1178,589,988,494,247,475,817,1330,665,1102,551,931,1501).

The intermediate has denominator 47 at this same offset. No one-layer
disjoint set at any cyclic cut lowers the source's integer maximum.
Thus requiring an integral intermediate would discard an actual repair.
This is still an offset example, not a unit supplier.

## Controls and remaining input

For general mx+s the exchange weight is s*sigma_i*2^i*m^h.
No one-layer disjoint set lowers either native 3x-1 control or either
native 5x+1 control. Two layers lower the 5x+1 cycle through 13,
maximum 208, to the cycle through 17, maximum 108; they lower none
of the other three controls. These complete finite tests allow all
cyclic cuts and do not demand integral intermediate cycles.

The difference proof uses multiplier 3 and positive unit injection:
for 3x-1 the 2,3 boundary cycle is permitted, while for 5x+1 the
odd difference update has coefficient 5. These distinctions explain
the proved restriction, not a universal maximum-descent selector.

The open link is to force, from the closed source's D dividing B,
a legal signed sum vanishing modulo the whole D and satisfying all
height inequalities. Larger sets and multiple layers survive their
first tests; neither gives a forcing theorem. The height-safe terminal
construction in [[research/models_computation/finite_binary_carry_surgery/terminal_placements|the placement analysis]]
removes the height part by changing type, and offers a different next
arithmetic target.

All stated fixtures and finite exclusions are reproduced by
[the common evidence entry point](evidence/main.py). The exact identities
and implications have author standing only.

A separate [[research/models_computation/finite_binary_carry_surgery/source_block_relocations|source-factor construction]]
exchanges or relocates balanced factors of the complete source word.
Its cyclic position invariant excludes equal-type swaps at every depth,
while unequal lengths and simultaneous relocations restore final integer
closure on explicit offset fixtures. A complete same-type height obstruction
also shows why adaptive output type must remain available.
