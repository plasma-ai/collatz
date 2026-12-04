---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/evidence
desc: "Portable exact replay and exhaustive convergent/divisor enumeration check all stated finite minima and source-lattice controls."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/evidence/produce.py|produce.py]]: ...

***

This entry point supports the author-recorded finite claims and formulas
in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/_index|the complete-center sketch]], especially
[[theory/g1_tower/L3824_finite_complete_center_minima/_index|the global finite minima]].
The universal arguments are written proofs, not inferred from the samples.

## Run and inputs

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/evidence/main.py
```

The default is the full check, with no reduced mode. It takes seconds to
about a minute depending on the machine. A successful run prints
`ALL CHECKS PASS`; any failed obligation exits nonzero, including under
`python -O`. The entry point uses the repository's Python environment,
standard-library integers and Fraction, and tools.Checker/evidence_parser.

Required inputs are the ten complete original words in the sibling
packet_trees/evidence/assets/words.json. Their replay and exact arithmetic
helper is packet_trees/evidence/util/common.py. Paths resolve relative
to this evidence owner, and the same canonical inputs are reused rather
than replaced by a second word table. Every word letter, bank, endpoint
depth, phase and toll is replayed before it is used.

## Checked clauses and limitations

- The exact reduced divisor grid, both center heights, full content, saturated-axis bound and proper-convergent implication are checked on 54567 rational-center pairs from the ten histories.
- The complete finite enumeration applies L3823 with T=2^(N-2) to the declared rows. It uses exact rational continuous minima and integer bounds, all divisors and admissible k,tau, with no center-height cutoff. It pins the three global minima, the two constrained-ray counterexamples and the complete tuple and witness counts.
- A separate direct enumeration with numerator in [-6,6] and denominator in [1,6] checks coverage against the complete lists. Seed seven is checked directly at its lower price bound.
- The shifted source lattice checks the primitive homogeneous direction, all banks' integrality, the source-integer/rational-endpoint control, nonvanishing proper subsums, and the complete different-source 1531 replay.
- Prefix-center valuations and positive first-toll bounds are checked for every available p<j. Full-prefix primitive form gcds, three long-reset words, three exact-envelope counterexamples and zero-subsum controls are checked separately.
- The series coefficients are checked by recurrence and closed formula across every retained gap. The finite residue discrepancies use exact numerator/denominator counts. The asymptotic radius and nonrationality statements remain written arguments.

All finite search and witness decisions are exact. Floating logarithms
only report sizes or compare two evaluations of the same diagnostic
identity; they do not select a minimum or certify an infinite limit.
Generated witnesses and diagnostics are recreated under ignored output/.
No cached output is an input to the full entry point: it regenerates the
complete lists before checking their consequences.

The optional `evidence/produce.py` reruns the bounded generalized-path
beam described on the representation page. Its proposals also go only to
output/. It is not a proof of actual-word realizability or a universal
bound and is not required for the claimed finite minima. None of these
computations proves the cofinal supplier, U, PC_h(b), or L527.

`util/README.md` describes the files in `util/`.
