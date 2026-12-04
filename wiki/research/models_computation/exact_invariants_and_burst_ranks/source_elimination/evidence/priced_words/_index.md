---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/priced_words
title: "Priced-word evidence"
desc: "Exact counted-grammar checks, original-price identities, native edit witnesses, finite charge certificates and control shadows."
tags: []
sources: []
created: 2026-10-29T16:28:44Z
updated: 2026-12-04T02:12:50Z
---

# Priced-word evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/priced_words/main.py|main.py]]: ...

***

This evidence supports the author-recorded
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/priced_word_selection|priced-word selection sketch]],
L12712–L12714, L12716 and L12717, and the supporting
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_word_edits|native word-edit derivations]].
Run the complete default check from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/priced_words/main.py
```

Runtime is below one minute. Every obligation uses exact integers or
fractions and remains active under optimized Python. The shared entry
point reports six panels and nine witness or arithmetic checks. A failed
panel raises an explicit error, is recorded as failed and gives a nonzero
exit. No discovery cache or previous success is an input.

The default coverage is:

- All reduced words beginning E through length 11, cross-checked against
  the counted valuation decoder, including every intermediate candidate
  offset in that finite range. The proof supplies completeness at all lengths.
- Complete finite trajectories for every integer 1 through 27, the
  all-clock terminal-charge obstruction's exact witnesses; their first
  common source cut; seven native instances of the 59-to-1 cylinder;
  its exact affine identity and the four control cycles.
- Native overlap tests for h from 1 through 40 and odd 3-free u at most
  41 satisfying the native guard; the paired cancellation example;
  both canonical entrances at R64; eight incoming-price examples;
  the actual 3x−1 local merger and the failure at its cycle minima.
- Every positive control-shadow path with at most 12 inverse odd steps
  and total division count at most 26: 4,229 states. The sharp unbounded
  minimum is proved using the excursion inequality, not inferred here.
- Eight specified symbolic minimal-spine instances and the exact
  modulo-729 period proving their uniform five-step terminal trap.
  Their prices are compared with the unchanged original by integer
  leading and constant coefficients; huge powers are not materialized.
- Every possible donor odd count at clock 1165 for the distinguished
  ordinary source and its two shifts by 2^256 and 2^1160. Native modular
  profiles recover all 22 distinguished representations and no others
  at the shifted inputs. The all-canonical reduction uses L12712's proof.

The reduced-word panel also replays the native retiming instances for
A=6,10,...,98 through a cap of 120 letters, with no inference about
unseen instances. The A14 witness is retained in `assets/retiming.json`:
literal source and donor words, both odd counts, indices and exact offset.
`assets/trajectories.json` retains all 27 complete paths used in the
charge obstruction. The checker reconstructs both assets and compares
their full mathematical contents, rather than accepting a stored verdict.
The ordinary parameter is read from the sibling
`late_boundary/assets/fixed_source.json`. These paths are the complete
required inputs. Generated JSON and transcripts belong only to ignored
`output/`.

The separate proofs establish all-clock exclusions, the all-parameter
native cylinder and the control-shadow minimum. These finite checks
give no whole-source coverage, global decrease, independent verification
tier, pillar result or Collatz solution.
