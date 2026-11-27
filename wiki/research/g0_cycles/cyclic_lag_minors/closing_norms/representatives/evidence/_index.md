---
name: research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/evidence
desc: "Portable exact inputs and finite replay for free representatives, native carries and valid-word descent."
tags: []
sources: []
created: 2026-10-29T09:30:00Z
updated: 2026-10-29T09:30:56Z
---

# research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/evidence

[[research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/evidence/main.py|main.py]]: ...

***

This entry point supports L12275--L12277 and the finite tests in
[[research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/_index|the representative and valid-word sketch]].
Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/evidence/main.py
```

Default and `--quick` run the same declared domains. Memory is below four
GiB and typical runtime is under two minutes. Each leg uses a fresh
interpreter. The checks remain effective under `python -O`; failure gives
nonzero exit. Generated output under `output/` is disposable. No success
cache, floating decision, or search optimality is a premise.

## Retained inputs

- `assets/carry_choices.json`: 119 nonzero charged identities, with complete
  word, native multiplier, forcing, unit choice, integer Q and F, beta
  exponent E and scalar-multiplier precision h. They are selected finite
  jump, greedy, signed and mixed-native constructions, not exhaustive
  coefficient-space decisions. Replay reconstructs the actual source,
  checks the identity, and computes both native valuations and the exact norm.
- `assets/embedding_choices.json`: 18 nonzero and 34 zero choices, each with
  full word and integer vectors. Weighted LLL and a floating nearest-plane
  proposal supplied the integers; replay uses neither algorithm nor any
  floating values. The source coefficient is fixed at one. Zero is rejected.
- `assets/matched_words.json`: 42 complete words with multiplier and forcing.
  These are the eight small aggregate failures, 5/7, a zero-resultant word,
  the repeated overlap example and all 31 native/cleared controls. The checker
  constructs CRT representatives afresh and checks component norm valuations.
- `assets/cleared_word_pairs.json`: eight pairs with actual native multiplier
  and changed forcing. These are witnesses, not a claim that a discovery
  enumeration was exhaustive. Their ordinary labels and mixed-sign carries
  are reconstructed.

Shared inputs are read by relative paths. The five stress words come from
`../../evidence/assets/selected_jets.json`. The 31 native controls come
through the existing exact helper from
`../../../height_rotation/evidence/assets/sources.json`. The helpers for
depth charts, affine labels, pure-field multiplication and homogeneous
cyclotomic factors live at `../../evidence/util/`; they contain no external
service or disposable-file dependency.

## Recomputed obligations

`free_representatives.py` constructs all 42 matched cases and 20 coprime
pure pairs, including the distinct-place and ramification counterexamples.
`selection_replay.py` checks every retained carry and embedding identity,
nonvanishing decision, two-prime norm, degree-K clearing, 17 ordinary
terminal norm floors and their self-loops. `counterexamples.py` checks both
versions of the minimum-height failure, all eight cleared sign witnesses
and the incomparable positive-carry pair.

`pattern_carries.py` and `pattern_order.py` enumerate the exact domains
in [[research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/finite_tests|the finite-test page]]:
600 local dyadic pairs, 2850+12668 words, and 2+71 same-class pairs.
`downward_words.py` exhausts the declared sparse moves on all five sources
and 17 coprime controls, plus all 524287 strict downward choices for the
94-state source. `compensated_words.py` uses the source-paid necessary
upper bound for all one-down/one-up moves. Both cyclic seams are checked;
the two negative controls are outside the positive-mass branch.

`largest_prime.py` reconstructs its 29 total-pair domains with fixed seeds,
38259 tested words, explicit exhaustive-versus-sampled flags, and a positive
p=73 filter control. Its absence of largest-prime collisions is a finite
observation, not a general common-prime theorem.

## Standing

These are author checks, with no independent verification tier. Their
success does not prove L526, a uniform representative-size bound, a
primitive-source overlap theorem, a noncoprime descent, or a valid-word
supplier. All signs and native multipliers are preserved. In particular,
multiplier five removes primes two and five, and literal clearing retains
its changed forcing and determinant degree.
