---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns
desc: "Guarded negative-template return blocks give closed unit outputs on explicit source languages; universal ordinary-source selection remains open."
tags: []
sources: []
created: 2026-10-27T23:00:00Z
updated: 2026-10-27T23:01:52Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns

[[research/models_computation/finite_binary_carry_surgery/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/block_substitutions|block_substitutions]]: Two exact cyclic substitutions give positive integral unit outputs of unchanged type with strict minimum descent on explicit word languages.

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/chart_calculus|chart_calculus]]: Exact affine negative-template charts, cyclic type conservation, finite-catalogue limits, and original-source resonance guards.

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/_index|evidence/]]: Exact block guards, finite cyclic controls, minimum certificates, first-exit tests and literal splice witnesses.

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/prefix_minimum_calculus|prefix_minimum_calculus]]: Prefix and endpoint inequalities certify complete negative-template returns; a native -1 language also gives strict whole-maximum descent.

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/return_blocks|return_blocks]]: Reciprocal odd clocks and three source windings give two fully closed negative-template substitutions with strict minimum descent.

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/type_and_minimum_barriers|type_and_minimum_barriers]]: An exact one-period extremum, a finite rational denominator obstruction, and ordinary-minimum guards delimit the return-block supplier.

***

The target is that every positive integer cycle of the shortcut map
T(x)=x/2 on even integers and (3x+1)/2 on odd integers is the terminal
cycle. The approach constructs a smaller nonterminal cycle from an
extremal hypothetical counterexample, using negative unit cycles as
affine reference templates. All results here are author-recorded. The
universal selection step remains open.

## Complete proposed argument

1. Choose a nonterminal positive integer cycle with least whole maximum.
   This extremal choice is valid if any counterexample exists.
2. On that one original cycle, choose guarded charts
   F(x)=v+(3^r/2^h)(x-v), allowing negative r,h, native negative phases,
   changed output words, and unequal local source/output clocks.
   **Open:** a source-dependent rule must supply compatible choices
   around the whole cycle. Separate admissible residue lifts do not join.
3. Require exact word identities and physical parities, including the
   cyclic boundary. Closed chart identities preserve the total length
   and odd count of the chosen source traversals. The
   [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/chart_calculus|chart calculus]]
   proves this implication, positivity after closure, and nonterminality
   from the original ordinary source's positive excess.
4. Prove every output row is below the original whole maximum.
   [[theory/models_computation/L8420_negative_one_return_descent/_index|L8420]]
   supplies this step, including all joins, on the native -1 return
   language. **Open:** height control for arbitrary compatible returns.
5. The resulting smaller nonterminal cycle contradicts minimality.
   This deduction is complete once steps 2 and 4 hold. It is not a
   proof that they hold universally.

A separate version chooses a cycle of least minimum. Five further
languages provide strict minimum descent, with their complete cyclic
proofs in
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/block_substitutions|the short -4 and native -17 substitutions]],
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/return_blocks|the reciprocal -91 and three-winding -37 returns]], and
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/prefix_minimum_calculus|the native -5 prefix criterion]].
Their maxima can increase. They may be used in a least-minimum argument,
but cannot be substituted into step 4 of the least-maximum argument.

The universal assertion that every nonterminal unit cycle has such a
strictly smaller nonterminal output is target-equivalent: it would
contradict well ordering, and it is vacuous if the target holds. No
strictly weaker keystone is claimed.

## What the constructions establish

| Chart | Source blocks | Certified conclusion |
| --- | --- | --- |
| (x-4)/2 | 011 and 01011 | Complete output and smaller minimum |
| (9x+17)/8 | 11110111000 and 1110110110100 | Complete output and smaller minimum |
| (2x-91)/3 | 10001111011 and 0011101101101101 | Complete output and smaller minimum; the source's preceding odd step pays the denominator three |
| (x-37)/2 | 11011100011 and (11000111)^3 | Complete output and smaller minimum; three windings can beat the one-period minimum obstruction |
| (3x-50)/8 | 011 and 011101011011011011010011101 | Complete output and smaller minimum by source-prefix inequalities |
| (x-1)/2 | 1 and 1010000001101 | Complete output, smaller minimum and smaller whole maximum |

Each statement is conditional on a cyclic decomposition of the actual
source. None claims that an arbitrary integer cycle belongs to the
union, or that the output remains in the source language.

## Exact failures and the surviving continuation

Fixed-word changes of the starting value cannot produce another cycle:
the affine return has a unique fixed point. The constructions above
change words and, when useful, traverse the original cycle more than
once. A one-period minimum bound, proved in the
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/type_and_minimum_barriers|minimum-barrier analysis]],
shows why multiple windings are necessary for some rational controls.

[[theory/models_computation/L8421_denominator_thirteen_minimum_barrier/_index|L8421]]
rules out a denominator-blind supplier: the cycle of 131/13 admits no
smaller positive-excess cycle at the same reduced denominator. The
ordinary-unit repair is substantive. Its word R forces an ordinary
minimum m into the class 15486671 modulo 16777216 while requiring
m<=131/13, an empty intersection. Of the 24 first disagreements with R,
four are excluded by ordinary-minimum guards and twenty still admit
unbounded ordinary prefixes. They are finite prefixes, not cycles.
Those surviving classes require compatible returns or an arithmetic
exclusion; enumerating them does not complete the assembly.

A finite local minimum certificate can accept a new return when all
neighboring block possibilities force some output below the marked
source minimum. It is sufficient, not automatic: the alternate valid
native -1 return 1010000100011 -> 0001111010000 has a fully guarded
three-block window at source 42827 with source minimum 847 and output
minimum 953. A longer neighboring-block argument is not refuted by that
finite-window witness.

The native -1 buffer has a concrete extension to test. The exact return

    10100000001101 -> 00011101000100

has source/output maps (243x+23741)/16384 and (243x+3800)/16384 under
H(x)=(x-1)/2. Its pure rational source has minimum 319/16141 and output
minimum 475/16141, so an unconditional rational minimum claim fails.
Its suffix 1101 still gives the output endpoint (27m+7)/32 when m is
the long-zero-run minimum. Full guards and height bounds for its union
with the proved return, and coverage of all ordinary-source exits,
remain to be established. The identity and rational failure are exact
first tests, not an additional proved source language.

## Controls and evidence

Every source and output row uses its own physical parity. The actual
unit source supplies every factor of two or three and every join.
Native 3x-1 cycles through 5 and 17 remain as sign-reversed templates;
their strict unit inequalities fail. Multiplier five fails the ternary
constant identities, retaining its native cycles through 13 and 17.
Rational cycles through 19/5 and 5/7 keep their denominators; their
integer numerators have scaled offsets. Terminal repeats have excess
zero and are excluded only using the complete ordinary source's
positive excess.

The [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/_index|local evidence]]
checks exact guards, word identities, finite rational controls and the
ordinary-minimum first exits. The written arguments provide the infinite
conditional statements. No finite census supplies the missing universal
ordinary-source selection theorem.
