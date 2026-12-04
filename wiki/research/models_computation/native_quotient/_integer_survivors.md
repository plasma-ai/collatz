---
name: research/models_computation/native_quotient/_integer_survivors
desc: "Exact signed and carry recurrences, failed local and scalar exclusions, and the ordinary-positive quantifier that remains in all three survivor targets."
tags: []
sources: []
created: 2026-10-28T20:17:34Z
updated: 2026-10-28T20:17:34Z
---

# research/models_computation/native_quotient/_integer_survivors

***

The whole-source target requires one prescribed positive integer to pay at
its unchanged canonical rank R. Three explicit subtargets remain open:

| target | ordinary positive shortcut language | equivalent stopped ceiling map |
| --- | --- | --- |
| [[theory/models_computation/source_elimination/L10054_binary_ceiling_survivors/_index|GE_bin]] | {1101110,1110110}^omega | ceil(243v/128), permitted v modulo 128 in {18,87} |
| [[theory/models_computation/source_elimination/L10059_short_block_survivors/_index|GE_9_8]] | {110,101}^omega | ceil(9u/8), permitted u modulo 8 in {0,7} |
| [[theory/models_computation/source_elimination/L10060_long_block_survivors/_index|GE_2187_2048]] | {11110111000,11110110100}^omega | ceil(2187u/2048), permitted u modulo 2048 in {0,221} |

The linked claims prove the exact coordinate correspondences, in both
directions, but leave the whole positive-integer exclusions open. Each case
is implied by Collatz and by the general stopped approximate-multiplication
conjecture defined in Dubickas–Mossinghoff, Section 1, equation (1.1).
No converse to either general problem is proved. No Z-number bridge is
used as an exclusion premise.

## The logical consumer is not an impossibility theorem

Under H(R), termination of every positive original of rank below R, a fixed
original n of rank R>2 satisfies

    n meets an original of rank below R if and only if n reaches 1.

The forward implication is the induction consumer of L10050; the reverse
chooses original 1, of rank 2. Thus the complete universal supplier and
exhaustion assertion is the induction step. This equivalence is not a ban
on constructive supplier proofs. Constructing an eligible donor for a
hypothetical nonterminating n would contradict that hypothesis under H(R).
Individual guarded constructions can be weaker; no auxiliary keystone has
been proved and independently classified here.

A blanket compactness assertion for unpaid sources is also invalid. A
scheme can retain only the valid numerical payment of 3 by 1 at clocks
5/0. Its paid set is {3}, and unpaid points 3+2^k converge 2-adically to
the paid point 3. The unpaid set is not closed. The complement of a
specified union of open binary cylinders is closed, but that restricted
fact does not automatically handle numerical atoms and original prices.

## Signed integer recurrence and its remaining gap

[[theory/models_computation/source_elimination/L10055_signed_binary_survivors/_index|L10055 derives the signed integer map]]
M(256j+delta)=486j+delta with delta in {-1,1}. GE_bin occupies invariant
class 213 modulo 230 via sigma=230v+213. The existence of an unbounded
positive M orbit in any class is equivalent to a real xi>0 satisfying
||xi*(243/128)^n||<1/243 for every n. Excluding all such xi would therefore
imply GE_bin; transferring an exclusion from class 213 to all classes has
not been proved.

The folded relation has inverse branches h_0(y)=128y/243 and
h_1(y)=1-128y/243, whose images overlap. Its symbolic language is the full
binary shift. Moreover every finite switch word has arbitrarily large
positive native lifts in class 213. The concrete positive lift in L10055
contains 010 and 111 at opposite states with the same interior. Thus local
balancedness does not follow from folded bounds and finite integrality.
This finite counterexample says nothing against a proposed theorem whose
hypothesis uses an entire infinite ordinary-integer orbit.

Signed repetitions do impose the exact constraint

\[
128^m\le j_k-\delta_k\delta_i j_i
 <2(j_0+1/115)(243/128)^k
\]

whenever the same unsigned length-m word occurs at i<k. Opposite states
give a positive sum, so there is no factor-two loss in the resulting lower
complexity bound log(128)/log(243/128). The missing link is an upper
complexity bound or another early-repetition theorem using the whole positive
integer orbit. No such bound is proved.

The comparison with
[[../library/dubickas_2009_powers_small_interval/_index|Dubickas's small-interval theorem]]
is only an applicability check: its interval width 1/243 is smaller than
the width 2/243 of the nearest-integer shadow. Folding is multivalued and
reverses orientation, so it does not justify treating the smaller interval
as that theorem's input. No source theorem is used to assert an exclusion.

## Exact height recurrence; false scalar composition

Let h_m be the least positive v surviving m steps of the GE_bin ceiling
map. These minima are nondecreasing and the allowed sets are nested.
GE_bin is equivalent to h_m tending to infinity: a bounded nondecreasing
sequence of integer minima stabilizes at a single ordinary positive integer
in every allowed set.

For a length-m cell with least residue r modulo q^m and endpoint y,
increasing its original by q^m*t increases the endpoint by p^m*t, where
p=243 and q=128. Thus all next cells are given exactly by

\[
t=(b-y)(p^m)^{-1}\pmod {128},\qquad
r'=r+q^m t,\qquad
y'=\frac{243(y+p^m t)+c_b}{128},
\]

where b is 18 or 87, c_18=106, c_87=107 and 0<=t<128. This keeps
both the endpoint and the affine carry. It enumerates 2^m cells, rather
than scanning a height interval of length 128^m.

The tempting scalar composition h_(a+b)>=h_a*h_b is false:
h_1=18, h_2=2706, h_4=6831634<2706^2=7322436; the minimizing
four-block code is BAAB. Also h_6<18*h_5. The evidence recomputes all
cells through depth 18, giving
h_17=5010372820818277047519744114194 and
h_18=22680782320835087856679906439767. These exact finite values prove
neither divergence nor boundedness of h_m.

Keeping the lift t repairs the scalar recurrence but gives no uniform
positive charge. A chain eventually taking only zero lifts is exactly a
fixed ordinary positive representative surviving forever. Excluding that
behavior is the missing all-height arithmetic input, not a consequence of
having constructed arbitrarily long finite lifts.

## Numerical neighbours and incoming words

For every prefix of a GE word, write its affine map as ax+b. Its inverse
height obeys 0<=b/a<287/115: successive blocks contribute at most
(287/243)*(128/243)^i, and intermediate O letters only add positive
summands. Completing a prefix to an infinite code leaves a positive tail.

If the neighbour x-k meets x at the same clock, with more donor O letters,
the slope ratio gamma is at least 3. Nonnegativity of the donor constant
then gives

\[
x<\frac32k+\frac{287}{230}.
\]

For at most 64 neighbours the threshold is less than 98. This excludes
that synchronous sector on all larger sources. If the donor has fewer O
letters, the necessary inverse-height identity instead is

\[
\frac{b_d}{a_d}=(3^{o-p_d}-1)x+k+3^{o-p_d}\frac ba.
\]

The large donor carry in this equation cannot be dropped. At independent
clocks, the slope ratio includes a power of 2 and has no proved uniform
gap from 1. The synchronous estimate cannot be applied there.

A finite search over continuing boundaries alone is also insufficient to
diagnose full supplier hardness: every such odd boundary is 4 modulo 9
and has the cheap incoming donor of
[[theory/models_computation/source_elimination/L10056_one_even_original_price/_index|L10056]].
That donor may be numerically larger and have rank greater than an earlier
original's price. The complete all-donor obstruction at source 603 in
[[theory/models_computation/source_elimination/L10058_complete_pre_exit_obstruction/_index|L10058]]
avoids both a small-neighbour palette and the favorable-boundary restriction.
It forces the general construction to allow the actual exit.

The complete inverse recurrence from L5268 was also tested at every source
cut of every one-to-four-block native cell with 27 consecutive lifts,
retaining canonical originals n not congruent to 2 modulo 3. The 540
entry/code tests use even budgets 0 through 6, with all legal partial Obar
runs and no Obar-count or total-clock limit. Counts by least paying budget
are 76,78,12,6,9,6,3; 350 remain unpaid at this budget and source-window
cap. Budget zero includes an actual forward rank drop. The test checks
every even checkpoint too: source 219 already pays at its even clock six.
The 350 unresolved cases are not all-donor or all-future exclusions.

## Surviving construction and controls

The actual exit has a successful first test:
[[theory/models_computation/source_elimination/L10057_guarded_native_exit_payments/_index|L10057's family through 2139]]
pays at source/donor clocks 14/6 after the language exit at 10, while all
source ranks through the meeting remain at least R. Its two entry families
also give genuine negative-constant and three-free donors. Their exact
ternary exclusions refute using those same fixed guards as a recurring
late-cut selector on persistent GE words.

The remaining construction must choose changing incoming words at changing
actual cuts, using the full original R and both physical clocks. A local
rank contraction at an inflated checkpoint is insufficient. General-entry
coverage and exhaustion of this one positive integer are still open.
The three GE subtargets keep that whole integer question attached.

All three guard words use the 3x+1 coefficient and sign; their base donor
words fail at the second letter for both control maps. The common evidence
retains every point of the 3x-1 cycles through 5 and 17 and the 5x+1 cycles
through 13 and 17. Arithmetic decoding and finite native integrality alone
exclude none of those cycles. The proofs use positivity and ordinary integer
rank exactly where donor eligibility, finite fibers and integer divisibility
are invoked; real shadows and 2-adic limits do not supply payment.
