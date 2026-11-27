---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence
desc: Portable exact replay of primitive endpoint prices, transported directions, correction counterexamples and complete finite convergent covers.
tags: []
sources: []
created: 2026-10-28T11:10:47Z
updated: 2026-10-28T11:07:20Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence/main.py
```

The default replays all fifteen finite probes. `--quick` runs the exhaustive
small valuation and lattice boxes, growing-clock interval controls, complete
primitive-pair formula box, short integer-removal tests and the bounded
one-edge cycle enumeration. It omits the large lattice searches and full
source-one convergent cover. Both modes use `tools.Checker` and explicit
guards that remain active with `python -O`; any failed obligation exits
nonzero. Disposable products go only to ignored `output/` or `--outdir`.
The full replay takes about ten minutes on an ordinary workstation.

The source-one input is the retained compatible finite path at
`wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json`.
Complete finite words use the retained constructor at
`wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/evidence/util/chain.py`.
The other inputs are generated deterministically from the displayed
integers and finite domains. Inputs resolve relative to these scripts,
independently of the current working directory. The joint-winner check
reads only the joint search output freshly produced earlier in the same
full invocation; it recomputes each P,Q,W from the exact rational centers.
No existing success output is an input to the entry point.

The finite domains and roles are:

- `endpoint_lemma_check.py`: M in {1,5}, m in {1,5,7,13}, N,S in
  {1,...,5}, rational numerators in [-3,3] and denominators in {1,2,3}.
  All 36,302 nonzero positive evaluations test the corrected bounds;
  33 refute the naive bound. `endpoint_centers.py` separately replays
  the exact complete-word seed-255 witness with W=52.
- `endpoint_centers.py`, `endpoint_repairs.py`, `fixed_source_macro.py`:
  complete regular and burst words, directional lattice refinements and
  exact source-one extensions at the endpoint domains specified in the
  [finite-test account](../finite_tests.md). Original source heights are
  included. Every normalized floor uses integer exponent comparison.
- `endpoint_uniqueness.py`: the 9,003 vectors of height at most 48 in
  the specified six ternary precisions, four binary valuations, three
  banks and three target slopes. At most one useful direction occurs in
  each dyadic height shell.
- `growing_interval_test.py`: K_i=8+i and tolls {1,5,7} through seven
  edges. It checks all 3^n selected finite sources and the c=1 envelope.
  The full survivor-set component bound comes from the written proof's
  first-step forbidden intervals, not from this subset's disconnectedness.
- `endpoint_transport.py`: 8,543 primitive rational transport vectors,
  7,549 integer refreshes, and 11,590 full path evaluations. Binary birth
  credit, ternary denominators and outside content are retained.
- `endpoint_denominator_opt.py`: 600 small cells against 15,773 direct
  candidates, followed by every s<N,w<S at source-one endpoints 8 and
  16 for r in {1,5,7,11,13,25,35}, and endpoint 32 for r=1. All positive
  numerators at each displayed denominator shape are covered by the
  breakpoint reduction. Arbitrary outside denominator shapes are not.
- `endpoint_joint_cf.py` and `endpoint_source_content.py`: jointly paid
  current-prefix source convergents, directional endpoint lattices and
  imposed full source content, at the exact endpoint lists in the code.
  The full-content probe checks 3,370 exact prefix price identities.
- `endpoint_convergent_cover.py`: every prefix cut, all smooth denominator
  cases in the main valuation regime, and every outside denominator
  through the continued-fraction reduction. At source-one endpoints 8
  and 16 the exact domains contain 3,354,476 and 41,261,315 convergents.
  The complete regular and burst controls use endpoint 8. Repeated
  (5,8,13), the single (46,73) edge and the seed-seven endpoint 6 are
  included and admit cheap centers. The finite cover does not cover
  partial source content or non-prefix source centers.
- `endpoint_cover_formula_check.py`: 21,384 exact global P,Q,W formulas,
  including 9,504 positive ternary denominator cases.
- `endpoint_positive_refresh.py`: the fixed W=12974 signed counterexample,
  four members of its positive rational correction family, and all
  integer removals through one, two and four repeats of (5,8,13).
  The nondegenerate case counts are 13,195,38415.
- `per_bank_cycle_controls.py`: all one-edge floor cycles with K<=4096
  through banks 1,5,7, including the exact (46,73) witness. It does not
  survey multi-edge cycles or prove any global clock bound.
- `projective_cycle_checks.py`: 36,302 projective-price instances, sixteen
  fixed-length positive cycle accounts, 26 freshly computed rational
  center winners, and signed and multiplier-five algebraic controls.

Integer and rational arithmetic carries every identity, primitive reduction,
floor, content and useful-price decision. Decimal logarithms and ratios in
the exposition are approximate diagnostics. The mathematical proofs carry
the universal statements. These tests supply no infinite integer orbit,
cofinal center selection, effective Evertse constant, moving-target theorem
or independent verification tier.
