---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices
title: "Preterminal word replacement and source forcing"
desc: "A proper-window replacement moves the fixed point, allowing terminating seeds to yield capped cycles while leaving unit-source selection open."
tags: []
sources: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-29T02:34:52Z
---

# Preterminal word replacement and source forcing

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/evidence/_index|evidence/]]: Exact native certificates, full declared finite domains, terminal completions and signed height intervals reconstructed from retained inputs.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/_index|signed_selection/]]: Full target divisibility, two independent signs, exact seed costs and native separations locate the unresolved whole-unit-source selection step.

***

## End-to-end argument and its gap

The target is that {1,2} is the only positive integer shortcut 3x+1 cycle.
Assume a nonterminal cycle of least complete maximum M and keep its entire
ordinary word, all phase labels and literal source equation S=DX.

1. Select a nonempty proper source arc R:m->n and an odd-start word U.
   **Open:** force a successful choice using the whole unit source.
2. [[theory/models_computation/L9605_terminal_word_completion/_index|L9605 constructs the least power-endpoint seed]]
   for U, by an exact exponent congruence. Its height is a separate cost;
   arbitrary terminating endpoints can admit smaller representatives.
3. [[theory/models_computation/L9604_preterminal_splice_lattice/_index|L9604 solves the entire edited numerator]]
   and checks every phase in its positive seed-shift subfamily. The
   [[theory/models_computation/L9606_signed_splice_normal_form/_index|signed extension L9606]]
   requires Delta>0, Delta|J, its strict height interval and an explicit
   rejection of terminal words. An accepted ordinary unit target is
   nonterminal and has maximum below M, contradicting minimality.

The supplier in step 1 is equivalent to the target by this consumer and
vacuity. It is not a weaker keystone. No recognized implication to another
open problem is known beyond this equivalence. No unit supplier is proved.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/_index|signed selection argument]]
separates output existence from the signs and costs of its representatives.
The replacement changes a proper source window and its fixed point; it
does not concatenate literal paths that have already reached 1. Source and
target periods may have different densities. Repetition can increase the
displayed target length without increasing its least period. Such repeated
displays remain subject to any positive seed-shift cost restrictions.

## Two exact native certificates

At offset 5, start the source at n=1327 with word
110000111111011101101001011, maximum 4162. Remove its first 25 letters,
leaving R=11 from m=587 back to n. The seed y=9 follows U=100 through
9,16,8 to c=4. With (a,s,q)=(9,5,4) and (A,S,Q)=(3,1,8),

    Delta=5, E=25, J=710, h=142, Z=49.

The complete target is 49,76,38,19,31, of maximum 76 and minimum 19>5.
Its signed height interval is (-482/3,587/4). The seed 9 itself terminates
through 4,2,1 and is rejected by a pure-return test. This distinguishes
the seed acceptance rules; it does not prove strict containment of their
sets of possible output cycles.

At offset 13 the source is

    431,653,986,493,746,373,566,283,
    w=11010101, P=110, R=10101, n=431, m=493.

The canonical seed for U=101 is 445, with prefix 445,674,337,512.
Here (a,s,q)=(27,37,32), (A,S,Q)=(9,7,8), and

    Delta=13, E=65, J=-26, h=-2, Z=485.

The target is 485,734,367,557,842,421,638,319. Its minimum 319 exceeds
13 and its maximum 842 is below 986. The height interval is (-5,493/32),
containing the integer h=-2. The retained entry increases from 493 to 557:
requiring every retained phase to decrease would wrongly reject it.

In the normalized translation representation,

    431-13*(-17493)=2^9*445.

Every possible exponent is 9 modulo 12, because 2 has order 12 modulo 13
and 2^e must equal 5. This gives the least absolute carry 17493, outside
the small translation radius 20. Its raw translated value 227840 is above
the source cap; that normalization chain is not part of the target.
The actual seed prefix and all target phases obey the cap. This is a repair
of word replacement, not of an out-of-cap literal normalization path.

No division by either offset transfers these certificates to the unit case.

## Complete finite family, with no existence implication

For any accepted splice with positive seed shift t=E/Delta, L9604 gives

    2^|R|<=M-1,  3^(ones(R))<=M-1,
    2^|U|<=M-4,  A_U<=M-1-c.

Enumerate nonempty proper source arcs satisfying these necessary bounds,
then odd-start replacement words within the indicated length bound. Compute
the canonical seed by L9605 and solve the full modulus and phase interval.
This is complete within the stated positive seed-shift, power-endpoint
family. It is not asserted to contain every possible lower cycle.
At unit offset any bounded seed has n-b=y with b=n-y and e=0, so the old
small carry collar is unnecessary; this identity pays no target divisor.

The unrestricted signed family has no such upper bound on |U| and can
describe every smaller target. The
[[theory/models_computation/L9607_splice_seed_cost_bounds/_index|long-target cost theorem]]
and [[theory/models_computation/L9609_native_signed_splice_cost/_index|exact native separation]]
show why this finite positive-t subfamily cannot be substituted for it.

The hard step is that ordinary full source closure should force at least
one accepted pair. The finite range, canonical seed and successful native
examples do not imply that. The next arithmetic test must use this closure
together with the exact height interval, not independent residue models.

## Terminal-linkage failures that the repair must avoid

If U:y->c is literal and n-db=2^e y, then

    A_U n=d A_U b+2^e(Q_U c-dS_U).

If V fixes c, padding U by V^r gives

    Q_(UV^r)c-dS_(UV^r)=A_V^r(Q_U c-dS_U).

Thus complete-cycle padding supplies no independent congruence. At unit
offset V=10 this reads
2^(|U|+2r)-S_(U(10)^r)=3^r(2^|U|-S_U). A common terminal suffix
likewise only multiplies the affine residual. Literal paths meeting 1
cannot close into a nonterminal ordinary cycle; moving the fixed point
and checking full divisibility are essential.

Terminal seeds are already forced by a simple interval covering argument,
without unit source closure. For odd integers X>=3 and N>=X, set
R=min(X-1,(N-1)/2), L=X-R and H=X+R. Then 2L-1<=H.
Every odd y<=min(H,N-1) has a multiple 2^e y in [L,H]: choose the first
such multiple at least L; if e>0 it is at most 2L-2. Thus b=X-2^e y
lies in [-R,R]. A hypothetical nonterminal unit cycle has X>=7, since
3 and 5 terminate, so y=3 and its prefix 3,5,8,4 are available. This
does not make their edited fixed point integral.

For U=110 and a retained suffix R with data (a,s,q), the unit edited
numerator test is

    Delta=8q-9a, E=s+4a-3q.

At the minimum cut a sufficient full height condition is a/q<8/9 and
m>(9X+5)/8. Indeed the target composition is contracting and takes X
below X; its fixed point lies below X, and the U phases and retained
entry are below the corresponding source phases. Integrality and E>0
are still required. The suffixes 0,10,11100 give respectively
(Delta,E,Z)=(7,-2,5/7),(5,1,23/5),(13,31,287/13). The first fails
the sign; the others fail the whole divisor. These are local word tests,
not hypothetical integer-source counterexamples.

An arbitrary seam insertion also need not preserve complete height.
For w=101011100, inserting 10 immediately before its eighth letter gives
10101111000. At unit offset the maxima are 1972/269 and 12856/1319;
at their common native offset 354811 they are 2601068 and 3458264.
The retained phases decrease but an inserted phase overshoots.

## Finite calibration and controls

The retained exact evidence reconstructs the full stated seed ranges.
For the offset-5 source through 187, radius 36 gives 1317 power-of-two
anchor occurrences and 34242 proper splices, with four successes yielding
the same displayed target 10011 at 49. For the offset-13 source through
283, radius 20 gives 592 anchors and 4144 splices with none accepted.
The explicit carry above repairs that failure outside the collar. Backwards
diagnosis of the specified source and target cycles, over every odd cut,
proper common suffix and smaller power-of-two endpoint, finds that one
witness. Neither finite scope is a uniform nonexistence theorem.

At offset 29 the source through 7055 has maximum 1577104 and largest odd
phase 1051393. The entire lower odd graph has precisely the cycles with
(minimum,maximum,p,k) equal to (1,16,5,1),(29,58,2,1),(11,196,17,9).
The last has an odd label 121>29 although its minimum is below 29.
Thus having an odd phase above the offset and having minimum above the
offset are different predicates. One cannot apply a least-element argument
for the first class to a census accepting only the second. The complete
normalized seed family has 1923 exits, 2148 tails to the first cycle,
15668 tails to the third and eight pure returns to the third. At offsets
5 through 23 and 2617 through 10339, the corresponding exact families
have respectively 14 exits plus one terminal tail, and 33 exits.

The original offset-235 source 893,1457,2303,3572,1786 has complete
insertion range r=1,2,3 and unique admissible r=1. Its output is
445,785,1295,2060,1030,515,890. Terminal unit insertion remains terminal.
The rational unit controls 19/5 and 5/7 have first divisor/numerator pairs
47>14 and 37>2. The native 3x-1 controls through 5 and 17 have pairs
11>4 and 2465>2224; the 5x+1 controls through 13 and 17 have pairs
971>36 and 971>48. For 3x-1 the absolute divisor is 3^r A-2^r Q,
with A>Q; for 5x+1 it is 32^r Q-25^r A, with Q>A. The unit
insertion divisor is 4^r Q-3^r A, also with Q>A. Each grows strictly
for every r, so these are all-r exclusions, not finite-search evidence.

Terminal completion and signed lattice algebra also apply to the control
maps. Unit source integrality and a unit-specific forcing input therefore
remain necessary. All results here have author standing only.
