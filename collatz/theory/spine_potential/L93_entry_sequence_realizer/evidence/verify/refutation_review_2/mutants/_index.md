---
name: theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/mutants
desc: |
  L93's five planted controls as of 2026-09-18, each a one-line unified
  diff of the frozen evidence main.py beside the reviewer's full-mode
  transcript: the sign in depth, the class reduction modulus, the
  periodic-point numerator's power of 2, the (V1) enumeration modulus, and
  the connector v_1 + 2; four caught (exit 1), the fifth a true variant
  that passes (exit 0), as the report explains.
tags: []
sources: []
created: 2026-09-19T01:30:00Z
updated: 2026-09-19T01:30:00Z
---

# theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/mutants

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/_index|..]]

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/mutants/mut1_depth_sign.out|mut1_depth_sign.out]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/mutants/mut1_depth_sign.patch|mut1_depth_sign.patch]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/mutants/mut2_class_mod.out|mut2_class_mod.out]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/mutants/mut2_class_mod.patch|mut2_class_mod.patch]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/mutants/mut3_rho.out|mut3_rho.out]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/mutants/mut3_rho.patch|mut3_rho.patch]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/mutants/mut4_v1_mod.out|mut4_v1_mod.out]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/mutants/mut4_v1_mod.patch|mut4_v1_mod.patch]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/mutants/mut5_c_plus2.out|mut5_c_plus2.out]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/mutants/mut5_c_plus2.patch|mut5_c_plus2.patch]]: ...

***

The five planted controls of the report's attack 11 (Finding 7; grade section 3,
"Planted controls"), filed as one-line unified diffs against the author evidence
`evidence/main.py` as frozen on 2026-09-18, each beside the reviewer's
full-mode transcript. The reviewer ran them as mutated copies `mut<n>_<name>.py`
of `main.py`, each a one-line `sed` edit, in full mode (no flag); each `.patch`
is the `diff -u` of the frozen file against the reviewer's copy (headers `---
a/main.py`, `+++ b/main.py`), one hunk changing one line, so that the control is
reconstructed rather than stored as a second copy of the harness. The patches
apply to the frozen file, not to the repaired `main.py` at this filing, whose
`v2` differs by the zero guard the grade's condition 3 required; the file as
it stood on 2026-09-18, retained under the card's
`evidence/assets/frozen_subject/`, is the base. The harness imports only `sys` and
`itertools`, so no `PYTHONPATH` is needed. To reconstruct and run one control,
in an empty scratch folder with the repository root as `$ROOT`:

```sh
cp "$ROOT"/collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/assets/frozen_subject/collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/main.py mut1_depth_sign.py
patch mut1_depth_sign.py < "$ROOT"/collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/mutants/mut1_depth_sign.patch
PYTHONDONTWRITEBYTECODE=1 python3 mut1_depth_sign.py
```

The edit and the outcome of each control, with `main.py` line numbers as
of 2026-09-18:

| Control | Edit (line of `main.py`) | Full mode |
|---|---|---|
| `mut1_depth_sign` | 178: `depth` returns `v2(n * den + num)` in place of `v2(n * den - num)` | the V1, V2/V3 and grounding legs pass, then `AssertionError: ((1, 2), (10, 20, 40), 0, 1)` at the realizer's entry bound `ent >= m * sigma + 1 > d` on the first demo; exit 1 |
| `mut2_class_mod` | 108: `exact_v_class` reduces the surviving residue mod `2 ** e_new` in place of `2 ** (e_new + 1)` | `AssertionError: ([1], 3, 1)` in `leg_v1`, the constructor and the enumeration disagreeing on the word (1); exit 1 |
| `mut3_rho` | 146: `periodic_point` accumulates `b * a ** (P - 1 - j) * 2 ** (e + 1)` in place of `2 ** e` | the V1 and V2/V3 legs pass, then `AssertionError` at the odd-unit check of `leg_grounding`; exit 1 |
| `mut4_v1_mod` | 128: `v1_by_enumeration` sets `mod = 2 ** e` in place of `2 ** (e + 1)` | `AssertionError: ([1], 'wrong count in range')` in `leg_v1`; exit 1 |
| `mut5_c_plus2` | 187: `build_schedule_word` defaults the connector to `V[0] + 2` in place of `V[0] + 1` | uncaught, exit 0, `L93 evidence: ALL CHECKS PASS`: a connector letter above v_1 is a true variant (the infinite-boundary paragraph: the exactness clauses run when the gap word's first letter exceeds v_1), so the checker is right to pass it |

Every catch is by a leg that reads the computation: the entry bound (`mut1`),
the (V1) class constructor and enumeration (`mut2`, `mut4`) and the periodic
point's unit property (`mut3`). At this filing all five were reconstructed by
the lines above from the frozen file and run in full mode, as the reviewer ran
them, under the repository `.venv` (Python 3.12) and under the system Python
3.13: exit codes as tabled under both. Under Python 3.13 each transcript is
byte-identical to the filed `.out` after its scratch prefix is written `<work
folder>/`; under Python 3.12 the four tracebacks differ from the filed logs only
in their caret marker lines (the interpreter's rendering of the failing
expression), every text line and assertion message identical, and
`mut5_c_plus2.out` is byte-identical under both. The filed `.out` files are the
reviewer's transcripts, not captures; the traceback `File` lines' scratch
work-folder prefix is written `<work folder>/` (four lines in `mut1`, three in
`mut2` and `mut3`, four in `mut4`; `mut5` has no traceback and is unchanged).
Each patch was produced at staging against `main.py` as it stood on
2026-09-18 and differs from it in the one line tabled.
