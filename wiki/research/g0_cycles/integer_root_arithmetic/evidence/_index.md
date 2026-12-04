---
name: research/g0_cycles/integer_root_arithmetic/evidence
desc: "Exact finite checks of carries, source-qualified tail arithmetic, small-block calibration, rational spacing controls, and every necklace in the (27,17) cell."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/integer_root_arithmetic/evidence

[[research/g0_cycles/integer_root_arithmetic/_index|..]]

[[research/g0_cycles/integer_root_arithmetic/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/integer_root_arithmetic/evidence/main.py
```

The default and `--quick` have identical mathematical coverage. The check is
streaming, needs well below 1 GiB, and takes seconds to tens of seconds on an
ordinary workstation. `--section` selects one of the following parts.
Every guard remains active under `python -O`; any failed obligation makes
the entry point exit nonzero through `tools.Checker` or an uncaught exception.
Disposable detailed results go only to `output/`. Cached output is not used
as a success certificate.

| Section | Complete finite coverage | Mathematical role |
| --- | --- | --- |
| carries | All 1419 nonzero binary necklaces of lengths 2 through 13; brute-force necklace cross-check through length 8; eight rational/integer/sign/multiplier fixtures | Rotation and carry identities, nonnegative-carry implication, resultant and anchor identities, and retained counterexamples |
| window | Both small-residue cutoffs, every K from 1 through 100 at its least positive-conductor N, all ten exceptional necklaces, and exact tenth-power tail comparisons | Finite obligations in L1141; does not verify the Rhin source theorem |
| blocks | Every cell in K<100 for one block and K<655 for two, using the proved filter; all 3 and 1596 surviving ordered words; exact tail comparisons | Calibration of RF, with all surviving cells and hits retained |
| spacing | All 2628 pairs of the exact 73-state rational word, including combined forward/backward separation; de Bruijn construction orders 1 through 7 | Counterexample to the stated real-spacing relaxation and finite checks of the unbounded family's construction |
| census | All 312455 necklaces at (N,K)=(27,17), every rotated residue and carry | Full histograms, extrema, adjacent-position counts and exact failure of independence |

## Exact inputs and failure controls

`assets/spacing_word.json` contains the complete parity word of the far
positive rational cycle. The checker reconstructs its reduced starting
point, primitive period, distinct states, and pair separations from the word.
`assets/finite_calibration.json` records the full finite block and window
results; every quantity is recomputed before comparison.
`assets/census_27_17.json` records all four histograms/count tables and their
extremal witnesses; the full enumeration is rerun before comparison.
These files contain exact mathematical data, without run timings or hashes.

The two denominator-five cycles are negative controls for the integer
spacing criterion and have negative canonical carries. The 3x-1 and 5x+1
cycles through 17 are positive zero-carry controls that a purported uniform
3x+1 exclusion must distinguish. The negative 3x+1 cycle through -17 tests
the sign scope. They are reconstructed from their exact starting values;
no cached fixture trajectory is accepted.

## Warrant

This is author evidence. It does not establish independent review, prove an
unbounded theorem by enumeration, verify Rhin's theorem, or exclude all
nontrivial integer cycles. The analytic proofs and their qualifications are
on the owning pages. L1140 and L1141 provide local entry points selecting
the relevant sections of this same checker.

`assets/README.md` and `util/README.md` describe the files in those
folders.
