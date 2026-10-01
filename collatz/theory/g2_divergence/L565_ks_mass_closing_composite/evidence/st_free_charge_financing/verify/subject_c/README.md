---
name: theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/subject_c/README
title: Subject (c) verifier harness
desc: |
  The reviewer's subject-(c) harness note, adopted: the disjoint horizon
  census that certifies each filed edge and refutes the 38.3 log2 j
  table column, the closed-form sufficiency leg with its DECAY
  countermodel family, and the saturation scan that produced the
  63093 correction — with disjointness arguments and failing inputs.
tags: []
sources: []
created: 2026-08-05T05:52:10Z
updated: 2026-09-05T00:54:50Z
---

# Subject (c) verifier harness

***

All verdict-bearing arithmetic in the three verifier programs is integer or
`fractions.Fraction` arithmetic. Floating point appears only in a
parenthesized ratio display in `independent_horizon.py`; no assertion reads
it. The scripts need only a standard library Python 3.

From the repository root, rerun exactly:

```sh
python3 collatz/theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/subject_c/independent_horizon.py
python3 collatz/theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/subject_c/sufficiency_exact.py
python3 collatz/theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/subject_c/saturation_check.py
```

The disjoint census leg is `independent_horizon.py`: the author obtains `E0`
with `bit_length` and locates edges by bisection around a presumed minimizer;
this leg finds `E0` by binary integer power comparisons and certifies each
filed edge directly from its two adjacent inequalities. It also attacks table
labels and equality prose with cross-power tests. The concrete failing inputs
are a high edge mutated from 646 to 645 and each filed `38.3 log2 j` table
cell. Its terminal line is `INDEPENDENT HORIZON AUDIT PASS WITH FINDINGS`.

`sufficiency_exact.py` uses a closed geometric-series formula and an exact
rational upper bracket, rather than the author's 4000-term loop with an
uncertified tail. Its spike family is a mathematical countermodel to the
claimed necessity/equivalence of exponential DECAY. The count-plus-one
mutation is rejected. Its terminal line is
`SUFFICIENCY SURVIVES; CLAIMED NECESSITY/EQUIVALENCE REFUTED`.

`saturation_check.py` checks every `j=2..100000` by an incremental
integer-power recurrence; its decreasing admissible-word profile is the
failing input for the inference from a saturated exit factor to *every* word
census. It is the leg that produced the crossing-cell correction
`FILED_CELL_REFUTED(63094->63093)`, and its terminal line is
`SATURATION FACT SURVIVES; UNIVERSAL ANY-WORD-CENSUS CONCLUSION UNPROVED`.

## Adoption

All three legs are adopted from the reviewer's filing with their checks
unchanged (under convention 9 the batch vocabulary of `independent_horizon.py`'s
docstring was edited), and the only change to this page is that the invocations name the committed copies.
The reviewer's fourth command, `rerun_census_horizon.sh`, is **not** adopted:
it is an author-code rerun bound to the reviewer's scratch extraction, and the
`census_horizon` engine it drives is committed corpus evidence that re-runs
directly from its own home. Its finding is recorded in the adopted report. The
verdict this harness serves is on
[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/README|the batch record]];
neither the harness nor its adoption asserts a tier.
