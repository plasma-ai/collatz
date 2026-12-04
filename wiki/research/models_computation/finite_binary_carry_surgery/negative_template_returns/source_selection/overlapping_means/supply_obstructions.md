---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/supply_obstructions
desc: "Complete source controls separate carry representability, height payment, boundary compatibility and variable-weight cyclic selection."
tags: []
sources: []
created: 2026-10-28T08:23:24Z
updated: 2026-10-28T08:23:24Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/supply_obstructions

## Balanced sources and synchronization origins

A cyclic binary word is balanced if equal-length cyclic factors have
odd counts differing by at most one. The exclusion of nonterminal
ordinary unit cycles in the balanced class is already part of
[[theory/g0_cycles/L375_c1_kernel/_index|the held c1-kernel account]]
and the arithmetic discussion in
[[research/models_computation/finite_binary_carry_surgery/size_gate_tests|the size-gate analysis]].
It is not an open new Diophantine subproblem here.

Balanced words need not be irreducible under minimal-segment weighted
means: [[theory/models_computation/L8434_balanced_mean_obstruction/_index|L8434 is refuted by the offset-five cycle through 23]].
The paid output has larger maximum, and a paid reverse arrow lowers it
again. Hence no strict order decreases under every paid transformation
uniformly over offsets. An order on a selected unit-specific class
remains open. A local sum calculation also has both signs: for the
unit blocks 100/001 ->010 with weights 2:1, the change against the
weighted sum is (b-4a)/6. Actual local inputs (a,b)=(13,4) give -8,
while (5,44) give +4. These local signs alone do not refute a global
sum theorem for the restricted zero-move grammar.

An exhaustive minimal-segment search must vary the synchronization
origin. Starting only at a chosen common odd letter can miss outputs;
the offset-1319 word 00101100111 has, at origin 0 and shift 8,
weights 898:1287 and native output 10101010011 at 4135. Its whole
maximum drops from 7996 to 6862. A purported irreducible-source
census using only one origin does not cover this example. A search
on multiplier a must also use that multiplier in its carry recurrence;
checking a few final endpoints cannot repair a multiplier-three
enumerator used for 5x+1. Explicitly, the 5x+1 cycle through 17
admits the origin-2, shift-5 mean with weights 16:75, whose output
starts at 33 on the 13-cycle and raises maximum 108 to 208.
This does not refute a claim of no strict reduction from that source.

## Merged segments and a negative-seven peak failure

Common letters need not be separate output segments. The equal-weight
identity 01100/00101 ->10001 has carries 10,28,19 and changes the
common first branch. Its first output peak requires
3(a+b)+2q<4M, which the carry identity alone does not supply.

At q=269, source word 000011111 has rows
(3376,1688,844,422,211,451,811,1351,2161). The mean of phases 4 and
6 is 511 and closes with word 110110001, maximum 2008<3376.
At q=1319, word 00101100111 has a mean of phases 2 and 5 equal
to 2701, giving word 11010100101 and maximum 7726<7996.
All are actual-source means; no independent lift is involved.

The latter example admits a negative-seven chart

    H(x)=(17x+7q)/16=-7q+(17/16)(x+7q).

It intertwines 101 with itself and S=10110011100 with
V=11010100101. Its early output peak is (153x+143q)/64; the
late source-S peak is (729x+1999q)/512. Source minus output is
(855q-495x)/512. The other possible source peak, (27x+29q)/16,
is below the output by (45x+27q)/64. Thus this proposed local
payment fails for x>=19q/11, including every unit entrance x>=3.
The offset example passes because 1999/1319<19/11. Another
source excursion might pay the peak, but this local comparison
cannot be used as a unit height theorem.

## Complete ternary calibrations

For the first rule of
[[theory/models_computation/L8433_ternary_height_surgery/_index|L8433]],
put U=1100, V=1001, Z=0101 and W=0110. Source
(U1)(V1)(Z1), shifts 0,5,10 and output (W1)^3 give ordinary
cycles at q=13085, with maximum 296092 to 151786. Every local
peak is paid by 19M/24+11q/12, under M>22q/5. This is automatic
at a nonterminal unit source; the example is only an offset control.

For the no-00 rule put U=11011010, V=01111010, Z=01011110,
W=10110101 and F=10101. Use source (UF)(VF)(ZF), shifts 0,13,26
and output (WF)^3. At q=2^39-3^24=267326277407 the source fixed
point is its integer carry. It has primitive period 39 and no
cyclic 00; the output has primitive period 13. The output entrance
is 3698805703399 and the maxima are 10373981565502 and 6726263502286.
This checks the complete original-source boundary and every height,
with no size guard. Normalization to q=1 is rational only.

Merged three-track identities also need not follow those two fixed
rules. At q=13, source word 00111101 gives actual rows
(908,454,227,347,527,797,1202,601). The mean of phases 2,3,4 is
367, on the output (367,557,842,421,638,319,485,734), with word
11010110 and maximum 842<1202. Its relative shifts are 0,1,2,
but its synchronization origin is 2, not 0.

## A local rule can fail at every cyclic boundary

The third L8433 rule has inputs

    U=1101010101, V=1010101101, Z=0110101011

and output W=0110101110. The local consumer is proved, including
the original unit guard a=683 mod 1024 and M>=1538. Nevertheless,
this tile together with common letters cannot form a complete
source schedule inside the class avoiding both 00 and 111.

The input suffixes are (01,01,11). With no intervening common
letter, none can precede the prefix 11 of the next U. A common
letter must first be 0, and the next must be 1. Thereafter all
three two-letter states agree. But U's prefix 11 needs a preceding
0, while Z's prefix 01 needs a preceding 1. No common state
accepts both. The complete reachable states, up to the starting
permutation, are (01,01,11), (10,10,10), (01,01,01), (11,11,11).
None accepts the next tile, even if its input order is permuted.
This exact obstruction concerns this grammar, not other mixed
blocks or a source with different run patterns.

## Whole-return criterion and variable weights

Fix actual source shifts with positive integer weights summing to
a power of 3, and source primitive type (N,K). A complete
equal-type mean schedule with strict height cap exists at the
resulting entrance if and only if that mean is an ordinary integer
on a positive cycle below the source maximum with odd-step ratio
K/N. Arbitrarily long single merged blocks are allowed here.

Necessity follows from L8432 and the output's total type. Conversely,
if the output has primitive type (P,J) with J/P=K/N, take common
time lcm(N,P). All tracks and the output return, with identical
leading affine coefficient. Subtracting their endpoint equations
proves exactly L*c_output=sum a_i*c_input. Thus one whole merged
block works, with its cap already paid by the stated native output.
This equivalence is a diagnostic; it does not supply that output.

For a finite source this criterion has an exact test without a
guessed return horizon: every integral candidate mean has a unique
native orbit. Follow it until it leaves the strict cap or repeats;
only a return to its entrance makes it periodic. The finite integer
state space proves termination. Among the 22 primitive least-offset
sources of lengths 3 through 16 with positive excess, 2K>N, and
no cyclic 00 or 111, all 1554 integral three-distinct-phase
entrances and all 3495 allowing repetition fail to lie on a strict
smaller cycle. No conclusion for larger lengths is inferred.

The unbalanced q=295 witness is retained as
[[theory/models_computation/L8435_ternary_mean_supplier/_index|a refutation of the general ternary supplier]].
It survives every possible three-phase entrance, including repeated
phases and unbounded merged return lengths. Increasing only the
segment horizon cannot repair that source.

Nine actual phases do repair it. For its listed source X, take

    y=(4 X_0+X_3+X_4+X_6+2 X_8)/9=2714.

The ordinary output (2714,1357,2183,3422,1711) has primitive
period 5 and maximum 3422<3854. Repeating it twice gives word
0110101101 of the same complete type (10,6). The input carries,
with weights included as repetitions, are

    (3854,3854,3854,3854,1519,2426,1967,1549,1549),

whose sum is 9*2714, the required output carry. The denominator
9 is coprime to the source determinant 295. The offset remains
295 at every step. Recognizing the output as the offset-five
23-cycle multiplied by 59 provides a calibration target; it is
not a unit-source selection theorem. The missing link is to derive
suitable weights and output words from the hypothetical original
unit source, with all caps, rather than to select an independently
known output or normalize away its denominator.

## Controls and consequence

The evidence retains the native 3x-1 cycles through 5 and 17, the
native 5x+1 cycles through 13 and 17, rational unit cycles 19/5
and 5/7, terminal repeats, and the offset-scaled integer examples.
Each ternary rule misses a required input or its multiplier carry
identity on those native controls. For the length-8 rule the
multiplier-five carries are 1219,2094,2874 and 1613:
6187 differs from 3*1613. The multiplier-three algebra matters.
The positive-q peak bounds are not assertions for q=-1.

Ordinary source integrality pays closure, the source minimum
excludes terminal unit output, and the forced ordinary unit
residue pays the third rule's height. Rational sources do not
satisfy these premises merely by having symbolic parity. The
tested variable-weight repair remains a live conditional route;
it supplies neither universal occurrence nor a proof of L526.
