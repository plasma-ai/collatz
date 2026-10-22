---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/evidence
desc: |
  Exact literal-word witnesses for separation survival and failed real
  pinning, with minimum parity decoding, return-defect indices,
  repetitions and sign/affine controls. Finite checks certify neither
  a uniform stopping-time assertion nor a positive-cycle exclusion.
  Frozen arithmetic signatures and two pair-energy counterexamples
  test the proposed height and whole-set suppliers.
tags: []
sources: []
created: 2026-10-21T05:27:47Z
updated: 2026-10-21T05:27:47Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/evidence/main.py
```

The default and `--quick` modes have identical coverage. The driver
uses exact integers and `Fraction`, the Python standard library and
repository `tools.Checker`. It reads `assets/witnesses.json` relative
to itself and writes no files. Expected runtime is under one minute.
Every failed obligation exits nonzero; checks remain active under
`python -O`. No external source code, random discovery or cached
success is required.

The finite domains are:

- Every binary word through length 10 for the parity residue and
  literal integer realizations at its first three nonnegative lifts.
  All-zero and all-one words are included in this convention check.
- Every positive-conductor word through length 12, restricted to its
  minimum rotations, for L895's product bounds, each periodic-prefix
  congruence, the exact length-`A+ceil(log_2 K)` decoder, and every
  integer candidate in the product pin interval. Repeated words and
  the empty interval `M=0` remain included.
- First coefficient crossings from the integers `2..128`, with a
  cap of 1024 steps that raises on exhaustion. Their rational fixed
  points are checked to be rotation minima, and their endpoint
  displacement is compared with the exact fixed-point displacement.
  This corroborates L896's reduction, not its unproved antecedent.
- Each of the three retained `(65,41)` words: all 65 rotation
  carries, all 2080 unordered pairs, the minimum numerator, the
  smallest nonzero pair core and its indices, the reduced denominator,
  nonclosure, the integer floor `M=1192`, and the least parity residue.
  Values are recomputed from the defining carry sum.
- The same three words at repetition counts `1,2,4,88,90`: all 65
  distinct rotation types are evaluated directly from the repeated
  words; every pair is checked after repetition; the conductor,
  cofactor and exact floor bounds are checked again. The uniform
  threshold `88D>=2^65` is checked, and the two large even repeats
  satisfy the deep-strip inequality. The all-repetition conclusion
  rests on the factorization proved on the research page, not on
  these five counts.
- The literal 54-step trajectory from `47` to `46`: its word,
  minimum rotation, pin `M=146`, least residue, pair-separation
  rejection and exact first mismatching periodic bit at index 54.
  It is a counterexample to the unrestricted one-period floor
  shortcut, not to that shortcut restricted to separation survivors.
- The eight-step segment from `7` to `8`, with its first coefficient
  crossing at step seven ending at `5`. This checks the distinction
  between an arbitrary coefficient crossing and the first one.
- Ten complete literal affine cycles from the retained starts: the
  positive `3x+1` trivial cycle; negative `3x+1` cycles through
  `-1,-5,-17`; `3x+5` cycles through `19,23,187,347`; and `3x+29`
  cycles through `3811,7055`. The prescribed word length must be the
  first return. The carry equation, all rotation values, smallest
  pair core, sign or cofactor, and the claimed separation verdict
  are checked. These are controls, not an exhaustive cycle list.
- The literal growing segments `00 1^b 00` at `b=24,48,72`,
  starting at `4(45*2^b-1)`: every parity and endpoint, exact
  terminal division, positivity and coprimality, the growth inequality,
  and all coordinates of the two endpoint arithmetic signatures.
  This tests the explicit example of the
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/arithmetic_height|height
  obstruction]], whose unbounded assertion rests on its proof.
- The two five-point sets on that page: their actual images, integer
  minimum and exact product floor, pair cores, injectivity, extrema,
  first moment and sorted parity pattern, and noninvariance. The
  mixed product and full Vandermonde ratio are computed separately
  and compared exactly, including their opposite sides of the cycle
  identity. The same identity is checked on all ten retained actual
  signed and affine cycles, including the singleton negative cycle.

The fixture contains literal mathematical inputs and expected values,
not a success manifest. Changing a word, a reported pair core, a
parity residue, a pin endpoint, or a named affine orbit can fail the
corresponding check. Changing an arithmetic feature, segment endpoint
signature or energy counterexample can fail its direct reconstruction.
The two shortcut counterexamples and the
closing trivial cycle deliberately test different sides of the
decoder's boundary.

These are author checks of the research witnesses and the conventions
of L895–L896. Neither a repository gate nor this finite program proves
coefficient stopping-time agreement, the proposed reduced-denominator
minimum bound, or L526. No independent verification tier is claimed.
