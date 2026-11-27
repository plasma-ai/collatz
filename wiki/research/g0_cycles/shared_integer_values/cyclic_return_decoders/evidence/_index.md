---
name: research/g0_cycles/shared_integer_values/cyclic_return_decoders/evidence
desc: "Exact actual paths, literal target words, complete centered obstructions, and the finite five-padding affine obstruction."
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:49:59Z
---

# research/g0_cycles/shared_integer_values/cyclic_return_decoders/evidence

[[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|..]]

[[research/g0_cycles/shared_integer_values/cyclic_return_decoders/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_return_decoders/evidence/main.py
```

The same check runs under `python -O`. It uses Python integers and
`Fraction`, the shared `tools.Checker` and `evidence_parser`, with
explicit failure paths that optimization cannot remove. It needs no
external input, Lean build, network, scratch file or cached output.
Expected runtime is a few minutes on one thread. The largest centered
check visits about 25 million even progression points. `--quick`
omits all four complete centered absence checks and does not verify
L8682; all other retained constructions and obstructions still run.

The author evidence checks:

- The positive-word numerator and its exact greedy inverse, with
  exhaustive small word round trips as arithmetic calibration.
- All 37 retained actual return paths, both physical successor rows,
  odd exchange parity, their scalar maps, nine unpadded successes,
  and the stabilized five-map fixed-coefficient classification.
- The common cyclic-division affine identities and joined folds on
  every contracting ordered triple of the five accepted return maps
  with padding $(2,3,3)$. The uniform proof is the exact map identity,
  not this finite family.
- The three translated alphabet identities and every contracting
  three-return word over each stated alphabet. The complete 2450
  candidate pairs give exactly 42 possible common charts for padding
  zero and one and none for all five padding types zero through four.
- The actual unbounded-family sample words and their all-padding
  fold, including the precise primitive 94-row twisted witness.
- Complete positive centered absence on all actual phases of the
  three 40-row sources and the 66-row gcd-two source. The latter
  uses 20 exactly checked positive-localized-unit equivalence classes.
  There is no search cutoff and no positive-coefficient lower bound
  other than zero.
- All 75 retained translated target words and the unchanged clearing
  forcing, plus the 111 retained charts at all 122 values of the
  mixed source. The latter is explicitly a finite catalogue scope.
- Physical shifted-pair identities and thresholds on 3x-1 through
  5 and 17, 5x+1 through 13 and 17, 3x+5 through 19,23,187,
  3x+47 through 65, 3x+59 through 133 and 217, 3x+13 through 131,
  and the unit fixed point; the correct average forcing and the
  nonzero 27-to-593 transient boundary.

`assets/return_library.json` retains actual matched paths and the five
target words; their maps and decoder membership are recomputed.
`assets/translated_targets.json` retains the 75 exact repairs found
by localized numerator enumeration and rotation. The evidence only
needs these witnesses, not their discovery search.
`assets/mixed_source.json` retains the full actual word and the exact
111-pair catalogue whose limited absence statement is checked.
The centered witnesses are generated from their explicit padding
lists in `main.py`, with no reliance on cached negative results.

These checks support author-recorded arguments. They do not prove
uniform source coverage, adaptive decoder coverage, the coprime
supplier, or the whole conjecture. The unbounded family and arbitrary
length descent theorems rest on the separately written algebraic
proofs; a finite sample does not certify their quantifiers.
