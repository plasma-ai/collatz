---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/evidence
title: "Evidence for joint source corrections"
desc: "Exact finite reductions, source quotient certificates, full phase bounds and native controls."
tags: []
sources: []
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:43:23Z
---

# Evidence for joint source corrections

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/evidence/main.py

The default runs all five legs. The optional `--section` values select
`modulus`, `balance`, `exchanges`, `complement` or `witnesses` only.
The implementation uses exact integers and fractions, the standard library
and `tools.Checker`. Expected runtime is about a minute. It writes no
results and reads no cache, external service or saved success output. Mathematical helpers live in the parent owner's
`evidence/util/corrections/`; existing full-divisor, embedding and symbolic
canonical-cost helpers remain in that owner's `evidence/util/`.

The scope is:

- `modulus`: every k=1,...,240 at the least admissible power of two,
  all larger powers by the proof's monotonic reduction, the k=241 tail
  base and monotonicity comparison, and all 68 exceptional words.
- `balance`: all 2071 necklaces in the 46 positive types with k>=2 and
  p<=14; all discrepancy pivots, bounds, equality cases and gap bounds;
  complete distance graphs in types (5,3),(8,5),(10,6),(13,8), with
  2,7,22,99 necklaces, and the explicit sharp partial-divisor witness.
- `exchanges`: 48822 guarded two-exchange zero tests for source lengths
  3,...,9 and r=2,3,4; the difference-only counterexample; the factor-five
  exception; both displayed factor moves of the native offset-233 witness,
  its full phases, failed J/K embedding, and canonical native/unit costs.
- `complement`: all 1430 two-piece comparisons from every cut and r=2,3
  in the declared sources and controls; symbolic Laurent cancellation;
  14 cyclic conjugate-commutator circuits from all reduced conjugators
  of length one or two; all 14784 circular three-cut substitutions on
  the three native sources; 7602 exact complementary replacement tests.
- `witnesses`: the original three native fixtures and moved-cofactor
  failure, primitive collision and canonical costs; both half-quotient
  policies and complete capped trajectories for nine source/control
  inputs; all two-cut neutral-J placements at offsets 13 and 235, the
  offset-233 order and all-placement run bound, all fourteen possible
  offset-235 starts; the recovered native tail, actual source embedding,
  full edited divisor, ordinary canonical costs and tail recurrence.

The comparison inputs use the native 3x-1 cycles through 5 and 17 and
5x+1 cycles through 13 and 17 with their own maps. Terminal unit 10
(1010 where three nonempty pieces are required), rational unit 11100
and 1100, and the native sources remain distinguished. The original
all-r divisor exclusions are rerun through the unchanged foundations.

The universal theorems have written proofs. Finite comparison grids do not
prove them; the analytic power-separation premise is imported with its
qualification. The tail recurrence proves the all-h conductor exclusion;
checks at h=3,...,20 challenge its formula, not replace the induction.
The driver reports failures under normal Python and `python -O`.
