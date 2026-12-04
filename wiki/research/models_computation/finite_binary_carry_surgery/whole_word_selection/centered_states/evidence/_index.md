---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/evidence
title: "Exact evidence for centered states and windings"
desc: "Recomputed rational coefficient certificates, full native word witnesses, finite compiler domains, complete scale exclusions, and original insertion controls."
created: 2026-10-28T15:45:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for centered states and windings

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/evidence/main.py|main.py]]: ...

***

From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/evidence/main.py

Add `--details` to print reconstructed coefficients, phase lists,
and finite-domain summaries. The default covers every declared leg.
It uses exact Python integers and `Fraction`, with the shared
`tools.Checker` and argument parser. All checks remain active under
`python -O`; a failed obligation yields a nonzero exit. Runtime is
on the order of minutes, dominated by the finite compiler graph.
No cached success, private path, external source, or discovery output
is read. The exact words are embedded inputs in `util/` and their
public mathematical roles are stated on the linked pages.

The entry point covers:

- The supporting minimax domain of 3,899 primitive positive-type
  necklaces through length15, with the discrepancy rotation and
  equality condition. The all-type proof is L9596.
- Every centered pair of lengths1 through8 and m=1,2,3, complete
  atomic decomposition, fixed-point bounds and slope quota for L9599.
- All five L9595 block pairs and thirty coprime mechanical macro-types
  of lengths3 through10 for aligned swap covariance.
- The entire graph of 18,179 primitive source necklaces through
  length19 with D>1 and p<2k, all cyclic parses of those libraries,
  the three L9595 maps, admitted integral inverses, and the specified
  short-swap diagnostic. This remains a bounded graph observation.
- Every symbolic B/C prefix comparison, the following-H inequality,
  and all18 positive closed B/H macro-necklaces through six blocks.
- The exact affine-state recurrence and complete native control tails.
  Nonempty tails give the stated all-traversal failure at their cuts.
- Every paired-grammar source and target prefix for interior gaps0,1,
  both endpoints included, and207 distinct positive native cases
  built from one through three paired atoms with free gaps5 through8.
  The unrestricted-length conclusion follows from L9597's proof.
- The genuine period16-to32 witness, its least periods, full larger
  divisor, exact maxima, and every one-period dyadic trial at all cuts.
- The exact j=2 placement failure, with the successful j=0 calibration
  at the same native offset and full type.
- All admissible positive6-smooth one-period scales on the three
  stated native sources; the additional winding check is bounded to
  six source traversals and is not an all-r exclusion.
- The all-j rational family's symbolic comparison inputs and its
  formula for j=0,...,50; a complete native5x+1 graph on labels1
  through108; and the original terminal/rational/native insertion
  controls and parameterized offset235 certificate.

These are author checks supporting
[[theory/models_computation/L9596_all_type_cycle_minimax/_index|L9596]],
[[theory/models_computation/L9597_centered_expanding_grammars/_index|L9597]],
[[theory/models_computation/L9598_finite_centered_winding_search/_index|L9598]]
and [[theory/models_computation/L9599_small_centered_library_terminal/_index|L9599]]
at their stated scopes. They neither prove arbitrary unit-source
coverage nor constitute independent verification.

`util/README.md` describes the files in `util/`.
