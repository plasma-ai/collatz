---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank/evidence
desc: |
  Exact finite controls for rational-period digit counts, complete
  multiplier embeddings, progression distributions, synchronization,
  actual future clearance and explicit ordered-rank failures.
tags: []
sources: []
created: 2026-10-21T21:23:19Z
updated: 2026-10-21T21:23:19Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank/evidence/main.py
```

The full check normally takes a few seconds. `--quick` retains the same
small coverage. It uses exact integers and fractions, the shared Checker,
and no external service or saved success output. Failure remains nonzero
under `python -O`. It writes no files.

The driver checks the finite constructions used in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank/synchronizing_obstruction|written
obstruction proof]]:

- The order of two and every unit residue modulo `3^k`, for `1<=k<=8`;
  all cyclic block counts of widths one through six are compared with
  the exact long-division remainder intervals. These are 48 distributions.
- Eighteen canonical positive embeddings of repeated rational cores for
  multipliers `3^j` and `9^j`, `1<=j<=3`, each with one through three
  repetitions. Both boundary carries are checked, and deliberately
  omitting the low affine carry changes the integer in every case.
- Six arithmetic progression controls for the same multipliers: the low
  words are exact permutations of all even residues, the high integers
  occupy the whole specified interval, and each multiplicity has the
  stated rounding error.
- All 224 `110` controls with odd mantissa below 64 and exponent six
  through twelve, with each intermediate value and depth checked.
- Eight adjacent deep pd controls with mantissas `1,3,5,7,17,31,65,127`.
  The checker computes the actual D3 by the proved finite score bound,
  not by assuming convergence or truncating at an arbitrary time.
- The least score-maximizer jump at each source from one through 64,
  checking actual clearance at every intervening time to establish
  that it selects the next pd time in these controls.
- Three fixed rational matrix fixtures, including unequal memory
  coefficients and a zero minimum penalty. It checks synchronization on
  their 255 complete words below 256 and finds an actual pd rank increase.

The named increases use `x=2^64 m-1`, with both actual clearance values
equal to `192` and `189` respectively:

| Fixture | Mantissa m | Exact increase | Minimum terminal slope |
| --- | --- | --- | --- |
| Symmetric endpoint slopes | 1 | 7/4 | 1/4 |
| Unequal slopes and memories | 5 | 5 | 0 |
| Positive switching bonuses | 1 | 23/8 | 1/8 |

The coefficient matrices and initial rows are explicit in `fixture()`.
These examples test the definitions and the actual-clearance distinction.
They do not certify the universal coefficient obstruction. The uniform
context bounds, the mean-weight arguments, the limiting rational-word
family and the nonlinear-penalty subsequence argument are proved in prose.
No finite control is claimed to be a divergent orbit or a whole-future
bounded-depth survivor.
