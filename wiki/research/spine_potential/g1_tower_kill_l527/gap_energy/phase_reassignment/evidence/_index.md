---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence
desc: Exact regenerations of integral phase reversals, paid signed splits, all-shift residual optimization, normalization cascades and the full fixed-bank grouping price.
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence/arithmetic.py|arithmetic.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence/finite_repairs.py|finite_repairs.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence/one_residual.py|one_residual.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence/operations.py|operations.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence/phase_family.py|phase_family.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence/source_cutoff.py|source_cutoff.py]]: ...

***

From the repository root run the full check:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence/main.py
```

The command uses the repository Python environment and SymPy only for
the rational rank of retained integer relation certificates. It requires
no Lean build, network, external arithmetic solver, private files or
cached output. Expected runtime is several minutes on one core, with
memory below one GiB. There is no reduced mode. The program exits
nonzero on any failed obligation, including under Python optimization.
It uses the shared Checker; all inner obligations raise exceptions.
Floating logarithms only display sizes. Equalities, valuation bounds,
cost comparisons, ranks, and optimizer winners use exact arithmetic.

## Checked domain

- **Integral reversals, L3830.** Regenerate (D,s)=(6,0),(6,1),(6,2),(9,0)
  from the parity-cylinder congruence. Check every prescribed letter,
  all three anchor scores, the entire intermediate score range, both
  complete rows, and the future-height fence proving global pd status.
  The all-parameter result is the written proof, not extrapolation.
- **Signed phase operations.** Reconstruct the deep and CRT fixtures
  from the public-tree completion evidence and verify every orbit step
  and every complete prefix row. On CRT prefixes one and two and deep
  prefixes one, two and nineteen, choose the longest maximal terminal
  block at phase zero. Test the split at every lower phase and the three
  declared shifts; check signed nondegeneracy by forced low bits.
  The all-residual repair covers every lower phase and every nonnegative
  shift through the proved crossing reduction. Unequal ternary
  valuations are checked as a prerequisite for that reduction.
- **Paid normalization, L3831.** Check every block sum, start, phase,
  ordered ancestry and the individual terms of its geometric bound.
  Test the two complete fixtures, all four integral reversal instances,
  twelve free cascade instances, and all 68921 triples of positive odd
  raw coefficients through 81 with G=1,d=2,o=0. Those triples test the
  algebraic lemma and are not asserted to be orbits. Also test 2711
  actual pd subwindows from seeds 1 through 500, of lengths two through
  eight where the internal selected depths are at least two.
- **Local overlap.** Check eligible adjacent rows from seeds 1 through
  2000 and 6171,837799,63728127, totaling 10167 pairs, including 786
  shallow overlaps. Check the four deeper reversal cases separately.
- **Sparse source copies, L3832.** Regenerate all greedy summands on the
  five terminal fixtures; check the exact expansion, every repeated
  outside bank factor, the full gcd price and the exact residual prime
  valuation. Calibrate copy counts at A=64,128,256,512,1024,2048,4096,
  8192,16384. These counts do not prove the asymptotic theorem.
- **Grouping interface.** Keep the same original bank in both charts.
  Check the full Gamma, primitive outside product, gcd and clock for
  the declared fixture partitions and the seed-45 family at
  t=2,4,6,20,100. Check the paid cofinal-selection decrement on all
  eligible pd links from seeds 7,27,6171,837799,63728127, including the
  full-interval state minimum; 150 links are eligible and sixty meet
  its high-even antecedent. These finite comparisons do not optimize
  arbitrary partitions or prove an upper supplier along H1.
- **Bounded source absorption.** Independently check the exact original
  source cutoff, complete divided identity, outside source price and full
  phase order on all 4970 actual pd prefixes from seeds one through 500,
  the two retained fixtures and four reversal instances, and the seed-45
  family. The prefix sample has 344 nonempty absorptions and 330 source
  groups with a tied least phase. All potentially exceptional normalized
  source subsets are enumerated in these examples. Both control source
  charts are retained; negative tolls use only the empty absorption and
  do not import a positive source-comparison inequality.
- **Restart and relation controls.** Regenerate finite parity words
  1^D 0 (1^d 0)^6 for (D,d)=(256,16),(1024,24),(4096,32),(16384,40).
  Check all letters and the exact mantissas. Recompute every full
  primitive peeling cost in CRT and the nineteen-row deep fixture.
  The asset integer_relations.json holds six domains of exact signed
  coefficient vectors found by an integer-lattice search; rechecking
  evaluates every relation, its rational rank, and the deep family's
  independently proved last-coefficient divisibility. Lattice discovery
  need not be replayed and no shortest-vector theorem is asserted.
- **Controls.** Repeat the exact operations in the signed y=x-1 chart
  on the 3x-1 cycle and y=3x+1 on the 5x+1 cycle, retaining the latter's
  modulo-three state condition. Detect the proper vanishing subsum
  introduced by negative-toll source splitting. Re-evaluate the seed-seven
  rational affine form and its zero at seven.

## Inputs and outputs

All fixture parameters appear in the retained code. The deep and CRT
seeds are deterministically reconstructed by
`gap_energy/evidence/completion/util/capacity.py` and its public-tree
dependencies. The current checker checks their actual orbits and full
rows again, so a changed fixture must still meet the declared domain.
No whole-tree or per-file digest is a premise.

The only non-regenerated exact witness asset is the list of signed
integer relations. It contains their mathematical domains and hex
coefficients, without discovery logs or timing records. The main check
verifies it directly against regenerated terms. Disposable JSON, logs
and exponent-pair expansions are written only to ignored `output/`.
They are never read as evidence. The accompanying claim proofs and
research pages state the infinite reasoning and the exact unproved gaps.

`assets/README.md` describes the files in `assets/`.
