---
name: research/g0_cycles/nonaffine_words/signed_carry_transducer
desc: "Full-conductor signed carry languages and the unresolved ordinary-source coverage needed for cycle descent."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:34:28Z
---

# research/g0_cycles/nonaffine_words/signed_carry_transducer

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/_index|evidence/]]: Exact replay contract for the signed carry language, norm witnesses, and bounded native controls.

[[research/g0_cycles/nonaffine_words/signed_carry_transducer/return_constructions|return_constructions]]: Literal nonlinear returns, cancelled quadratic differences, and their exact rank and coverage failures.

[[research/g0_cycles/nonaffine_words/signed_carry_transducer/transfer_limits|transfer_limits]]: Exact transfer lemmas, their false extensions, carry decoding and the remaining source-selection gap.

***

The target is the absence of nontrivial positive ordinary cycles. Choose a
hypothetical source least by its original lexicographic rank (primitive odd
period K, maximum M). The source has D=2^A-3^K>0, D|C(S), all positive
odd phases greater than 1, and log_2(3)<A/K<2. The retained
[[research/g0_cycles/nonaffine_words/resonance_block_descent/_index|source sketch]]
keeps its finite period floor and earlier consumers at their stated scopes.

The [[theory/g0_cycles/L11662_signed_carry_language_descent/_index|eight-state rule]]
now supplies a literal target word on a regular source language. It preserves
all prime powers of the conductor, has explicit inverse rows and strictly
decreases the maximum. The language is closed under cyclic concatenation and
has primitive rational examples with unbounded period, number of runs and
normalized minimum. These conclusions do not supply ordinary coverage.

## The argument and its open link

1. Choose the least hypothetical ordinary source at its original primitive
   period. Repeated presentations do not change the rank.
2. If it has an actual equal-count half S=uv with counts (2t,2R), retain
   both full cancellations: 2^R-3^t divides C(u)+C(v) and 2^R+3^t divides
   C(u)-C(v). Even-even totals alone do not supply a half.
3. If a reanchoring of this source lies in the signed-carry language, the
   full conductor and rank theorem gives a nonconstant positive ordinary
   target of lower original rank. The earlier lag and carry consumers
   remain available with their own hypotheses. Changed-count targets are
   also permitted; the [[research/g0_cycles/nonaffine_words/signed_carry_transducer/transfer_limits|transfer counterexample]]
   rules out a proposed blanket same-class restriction.
4. **Open supplier:** from full ordinary admission derive an accepted useful
   path, another literal rank-decreasing target, or a source exclusion.
   This is open both with an actual half (GAP8) and without one (GAP5).
5. A supplied target contradicts leastness. The joint supplier is equivalent
   to the no-cycle target through the empty least-source domain in the
   converse direction; no strictly weaker keystone has been certified.

The [[theory/g0_cycles/L11666_conditional_two_swap_exclusion/_index|defect norm exclusion]]
disposes of one small family under an explicit logarithmic lower bound. Its
extension to all defects is open; the
[[theory/g0_cycles/L11667_eight_swap_norm_counterexample/_index|eight-swap witness]]
refutes an all-order uniform bound proposed for a wider family.

## Why the repair remains live

[[theory/g0_cycles/L11665_local_run_carry_obstruction/_index|Local plus-one run matching]]
fails by carry size when A<2K. Nonlocal carry decoding escapes that failure,
but can increase maximum. The signed state table solves those two problems
on a precise language. The next question is whether the full ordinary carry
condition forces a useful closed state path beyond this language, or forces
an exclusion when every such path fails. Both original-half factors must
enter the equal-half branch; no native example supplies them automatically.

The first test of the broader path mechanism is retained: normalized signed
carry states with bounds (R,B)=(4,11) and (6,31), actual integral positive
target phases below M, and closure after the original K letters. On the
530 retained source/control records they yield 73 and 123 nonconstant
targets, respectively. Both reject the balanced conductor-13 control, both
period-41 conductor-29 controls and the conductor-13*186793 control. These
are finite bounds, not an all-operation barrier. The
[[theory/g0_cycles/L11664_thirteen_supported_rank_control/_index|stronger 13-supported obstruction]]
shows exactly why arbitrary powers of that denominator alone cannot repair
the guarded period-five control.

## Integrality and controls

Integer preservation enters at the whole source: q(S)=q(T) transfers an
entire literal orbit, including unit forcing, with all prime powers.
Neither small seeds nor rational balanced projections establish this.
The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/return_constructions|return tests]]
retain actual nonlinear and changed-period returns together with their
failures. The positive 3x-1 cycles through 5 and 17, the 5x+1 cycles through
13 and 17, negative unit cycles and changed-forcing sources keep their
literal signs and multipliers. No exclusion carries unchanged to them.
The failed inverse substitution and denominator-7/3/139 projections remain
in the [[research/g0_cycles/primitive_parity_bridge/phase_gap_closure|fixed-point controls]].
The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/_index|replay contract]]
retains complete inputs and bounds. All claims here are author-recorded.
