---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states
title: "Centered states and complete-source winding selection"
desc: "Expanding word grammars, exact variable affine states, genuine period doubling, and the unresolved implication from ordinary unit closure to a capped native return."
tags: []
sources: []
created: 2026-10-28T15:45:00Z
updated: 2026-10-28T18:47:16Z
---

# Centered states and complete-source winding selection

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/affine_states|affine_states]]: An exact deterministic recurrence constructs edited itineraries and identifies the missing return input; native tails show why periodic input alone does not supply it.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/evidence/_index|evidence/]]: Recomputed rational coefficient certificates, full native word witnesses, finite compiler domains, complete scale exclusions, and original insertion controls.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/grammar_limits|grammar_limits]]: Minimax, swap covariance, a terminal-only short library, and native phase-cost counterexamples delimit the coverage inference while retaining the expanding repair.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/winding_search|winding_search]]: A primitive doubled-period native witness escapes every one-period dyadic trial; complete 6-smooth scale bounds identify an arithmetic repair that still fails the first bad placement.

***

## Target and argument

The target is that the terminal cycle {1,2} is the only positive
integer shortcut 3x+1 cycle. Suppose a nonterminal cycle has least
complete maximum M. Keep its whole temporal word w, all ordinary
phases, and the literal equation S(w)=DX, where

    Q=2^p, A=3^k, D=Q-A,
    S(w)=sum_j 3^(k-1-j)2^i_j.

Complete maximum always includes every shortcut phase, even phases
included. It does not add the unhalved intermediate value 3x+1.
Every nonterminal unit phase exceeds 1, D>1, and p<2k. The last
inequality follows by multiplying 3+1/x over odd phases; D=1 would
force (p,k)=(2,1), by reduction modulo 8 and the small cases.

The argument has the following exact standing:

1. **Valid under the contrary hypothesis:** choose the least-M source
   and retain its full ordinary arithmetic.
2. **Open:** force a compatible cyclic affine-state path whose target
   is native, nonterminal, and strictly below M at every phase, or
   exclude a source with no such path.
3. **Proved conditionally:** the three languages of
   [[theory/models_computation/L9595_native_affine_block_descent/_index|L9595]]
   and both expanding grammars of
   [[theory/models_computation/L9597_centered_expanding_grammars/_index|L9597]]
   supply such outputs on their stated source languages. Their
   complete divisors and all phase bounds are paid.
4. **Proved decision reduction:**
   [[theory/models_computation/L9598_finite_centered_winding_search/_index|L9598]]
   decides every direct dyadic centered winding from a supplied
   unit source using its valuations and the finite high boundary.
   It does not guarantee an accepted trial.
5. **Valid consumer:** any accepted output contradicts least M.
   Repeating an output increases displayed length without changing
   its phases; its least period need not increase.

Step 2 is equivalent to the target by this consumer and vacuity. It
is not a weaker keystone. The new conditional constructions do not
prove an arbitrary-source forcing theorem. The separate finite
ordinary-error collar of
[[theory/models_computation/L9590_finite_ordinary_error_carries/_index|L9590]]
still has its own nonemptiness gap. The qualified external size input
of L9583-L9584 is not used by any result in this folder.

## What the construction changes

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/affine_states|exact affine-state recurrence]]
generates the candidate itinerary from the actual source letters,
so a preselected finite block library is unnecessary. A native
period-16 to period-32 example proves that a single source traversal
can miss all dyadic centered descents. The target's odd count changes
in the first traversal and closes in the second.

The two-state grammar in L9597 permits that same scale change on
expanding source atoms and proves a cap for their permitted placements.
This repairs an actual structural defect of the short library:
[[theory/models_computation/L9599_small_centered_library_terminal/_index|L9599]]
shows its entire arbitrary-concatenation closure can contain only a
terminal unit source. Merely composing that library cannot solve the
coverage problem.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/grammar_limits|limits and counterexamples]]
also identify what does not follow. Periodic native input need not
return the initial state; eventual recurrence may only rotate the
source cycle; contracting the anchors need not contract the maximum;
and moving two H blocks inside an otherwise successful atom can
increase the maximum. The complete one-period 6-smooth scale repair
does not fix that placement counterexample.

## Remaining input and next construction

The missing statement is a source-forced closed state path with a
strict complete phase envelope. The source equation D divides S
must force enough compatible returns and a placement whose cap
survives, or rule out its complement. No result forces a hypothetical
source to contain B or U, the permitted U pairing, a successful
alternative scale, or the initial-state recurrence.

The live construction is therefore the variable-state compiler using
the entire source and high boundary. Its expanding two-state first
test succeeds on an infinite language. Extending the implication from
ordinary unit closure to a successful path is open; a larger fixed
word or exponent panel would not establish that implication. The
finite complete decision procedures supply exact tests for proposed
forcing arguments, not substitutes for them.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/_index|pure physical-return construction]]
removes the equal-density restriction while preserving full native
integrality, every phase cap and unit nonterminality. Its exact
offset-5 example has no smaller same-density output at any winding,
but has a smaller pure return of a different density. The entire
source's ordinary unit equation must still force a successful seed;
this extension does not discharge the coverage gap above.

## Integrality, controls, and evidence

Ordinary integrality enters through the full equation sS=DX and the
actual integer phase congruences or valuations. Full-modulus identities
then make the target fixed point integral; simultaneous dyadic and
odd-denominator descriptions give every native parity. Offset
calibrations are never divided to manufacture unit sources.

The original terminal, rational 19/5 and 5/7, and four native
3x-1/5x+1 controls keep their all-r insertion exclusions. Their
periodic words do not contain the required new long blocks. Positive
offset and multiplier 3 enter the new phase certificates explicitly.
The minimax theorem
[[theory/models_computation/L9596_all_type_cycle_minimax/_index|L9596]]
does not use ordinary integrality and is not a control-sensitive
cycle exclusion by itself.

All results are author-recorded. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/evidence/_index|evidence entry point]]
reconstructs necessary witnesses, coefficient certificates, and
declared finite domains from retained inputs, without cached output.
