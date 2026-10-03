---
name: theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants
desc: |
  L93's six planted controls as of 2026-09-19, each a one-line unified
  diff of the frozen evidence main.py beside the capture of its full-mode
  run: the connector c = v_1, "realizes exactly" weakened to "at least",
  the periodic-point numerator's power of 2, the interior formula plus
  one, the sign in depth, and the realizer legs pointed at (3, -1); all
  six caught (exit 1), as the report and the grade state.
tags: []
sources: []
created: 2026-09-19T04:30:00Z
updated: 2026-09-19T04:30:00Z
---

# theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/_index|..]]

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants/connector_c_eq_v1.out|connector_c_eq_v1.out]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants/connector_c_eq_v1.patch|connector_c_eq_v1.patch]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants/depth_sign.out|depth_sign.out]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants/depth_sign.patch|depth_sign.patch]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants/interior_plus_one.out|interior_plus_one.out]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants/interior_plus_one.patch|interior_plus_one.patch]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants/realize_at_least.out|realize_at_least.out]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants/realize_at_least.patch|realize_at_least.patch]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants/realizer_on_3_minus_1.out|realizer_on_3_minus_1.out]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants/realizer_on_3_minus_1.patch|realizer_on_3_minus_1.patch]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants/rho_wrong_power.out|rho_wrong_power.out]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants/rho_wrong_power.patch|rho_wrong_power.patch]]: ...

***

The six planted controls of the report's attack 19 (grade section 3, the
reviewer's planted controls rerun), filed as one-line unified diffs against the
author evidence `evidence/main.py` as frozen on 2026-09-19, each beside the
capture of its full-mode run. The reviewer ran them through
`planted_controls.py` beside this folder as mutated copies `mutant_<name>.py` of
`main.py`, each one string substitution, in full mode (no flag); each `.patch`
is the `diff -u` of the frozen file against the reviewer's copy (headers
`--- a/main.py`, `+++ b/main.py`), one hunk changing one line, so that the
control is reconstructed rather than stored as a second copy of the harness. The
patches' base is the frozen file, `main.py` as it stood on 2026-09-19 (retained
under the card's `evidence/assets/frozen_subject_2/`), not the `main.py`
corrected by the grade's condition 3 at this filing, whose docstring alone
differs: the six hunks lie outside the docstring, and the driver
substitutes strings, not line numbers, so the filed driver runs unaffected
against the live file. The harness imports only `sys` and `itertools`, so no
`PYTHONPATH` is needed. To reconstruct and run one control, in an empty scratch
folder with the repository root as `$ROOT`:

```sh
cp "$ROOT"/collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/assets/frozen_subject_2/collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/main.py connector_c_eq_v1.py
patch connector_c_eq_v1.py < "$ROOT"/collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/mutants/connector_c_eq_v1.patch
PYTHONDONTWRITEBYTECODE=1 python3 connector_c_eq_v1.py
```

The edit and the outcome of each control, with `main.py` line numbers as
of 2026-09-19:

| Control | Edit (line of `main.py`) | Full mode |
|---|---|---|
| `connector_c_eq_v1` | 189: `build_schedule_word` defaults the connector to `V[0]` in place of `V[0] + 1` | the V1, V2/V3 and grounding legs pass, then `AssertionError: ((1, 2), (10, 20, 40), 0, 14)` at the realizer's interior-exactness assert on the first demo; exit 1 |
| `realize_at_least` | 83: `realizes_exactly` tests `if v < u` in place of `if v != u` | `AssertionError: ([1], 'two classes')` in `leg_v1`, the constructor and the enumeration disagreeing on the word (1); exit 1 |
| `rho_wrong_power` | 148: `periodic_point` accumulates `b * a ** (P - 1 - j) * 2 ** (e + 1)` in place of `2 ** e` | the V1 and V2/V3 legs pass, then a bare `AssertionError` at the odd-unit check of `leg_grounding`; exit 1 |
| `interior_plus_one` | 245: `check_realizer` asserts `ent == m * sigma + v1 + 1` in place of `m * sigma + v1` | the V1, V2/V3 and grounding legs pass, then `AssertionError: ((1, 2), (10, 20, 40), 0, 13)` at the interior-exactness assert on the first demo; exit 1 |
| `depth_sign` | 180: `depth` returns `v2(n * den + num)` in place of `v2(n * den - num)` | the V1, V2/V3 and grounding legs pass, then `AssertionError: ((1, 2), (10, 20, 40), 0, 1)` at the realizer's entry bound `ent >= m * sigma + 1 > d` on the first demo; exit 1 |
| `realizer_on_3_minus_1` | 237: `check_realizer` defaults `ab=COUSIN_3N_MINUS_1` in place of `ab=COLLATZ` | the V1, V2/V3 and grounding legs pass, then `AssertionError: [13, 22, 49]` in `leg_realizer` against the planted (3, 1) expectation `[13, 22, 43]`; exit 1 |

Every catch is by a leg that reads the computation: the (V1) enumeration
(`realize_at_least`), the periodic point's unit property (`rho_wrong_power`),
the realizer's entry bound (`depth_sign`), its interior-exactness formula
(`connector_c_eq_v1`, `interior_plus_one`) and its planted demo expectations
(`realizer_on_3_minus_1`). At this filing all six were reconstructed by the
lines above from the frozen file, each reconstructed copy byte-identical to the
copy the driver produces from the frozen bytes by its one substitution, which is
the copy the reviewer ran, and run in full mode under the repository `.venv`
(Python 3.12.13): exit 1 each, last lines as tabled. The filed `.out` files are
the captures made at this filing from those runs (stdout then stderr), the
reviewer having recorded no per-control transcript (the driver's summary line
for each is in `planted_controls.out` beside this folder); the traceback `File`
lines' work-folder prefix is written `<work folder>/`, the copies having been
named `mutant_<name>.py`. Against the captures made when the record was staged
under the system Python 3.13.12, each differs only in its caret marker lines
(the interpreter's rendering of the failing expression), every text line and
assertion message identical, as the `refutation_review_2/` filing observed of
its controls. Each patch was produced at staging by `diff -u --label a/main.py
--label b/main.py` of `main.py` as it stood on 2026-09-19 against the reviewer's
copy and differs from the frozen file in the one line tabled.
