---
name: theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/README
title: Four-claim batch verification — batch record and adopted keeper legs
desc: |
  Batch record for the fresh-context four-claim batch review of the
  ladder/corner batch (frozen pin d4dcc55e): the four verdicts, the
  page each is carried on, the adopted keeper legs and their planted
  controls, and the provenance of the adoption.
tags: []
sources: []
created: 2026-08-05T05:52:10Z
updated: 2026-09-05T00:54:50Z
---

# Four-claim batch verification — batch record and adopted keeper legs

***

Source: an independent fresh-context reviewer's four-claim report over the
ladder/corner batch, frozen pin `d4dcc55ec53b488eb8d590eaab41c065ebfebbc7`
(the durable reference; an ancestor of the corpus history). The report is
adopted whole beside this page as
[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/report|report]],
and each subject's keeper leg is adopted in its own subdirectory with the
reviewer's `RERUN.md` page of exact commands and planted-control
specifications.

The verification order is binding and **the verdicts move no tier**: the
reviewer asserts none, and this adoption asserts none. Each verdict is
carried, unchanged, on the page named below; no page asserts a tier on the
strength of these verdicts, and the grader's record for this cycle is not
retained in this repository.

| Subject | Claim surface | Verdict | Keeper leg | Verdict of record on |
|---|---|---|---|---|
| 1 | universal-prefix carry ladder (the batch's anchor) | **refutation-failed** | `universal_ladder/verify_universal_ladder.py` | [[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/universal_ladder_lemma\|universal_ladder_lemma]] |
| 2 | the 2-adic depth wall, Theorems 1–7 | **refuted-as-stated** (Theorem 5(iii) only) | `padic_depth_wall/verify_padic_depth_wall.py` | [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/padic_depth_wall\|padic_depth_wall]] |
| 3 | the theta phase certificate | **refuted-as-stated** (dual-expansion sign) | `theta_phase_certificate/verify_theta_phase_certificate.py` | [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/theta_phase_certificate/_index\|theta_phase_certificate]] |
| 4 | the L620 survival-density law | **refuted-as-stated** (universal bounded-depth survival clause) | `l620_survival_density/verify_l620_survival_density.py` | [[theory/g0_cycles/L620_corner_crossing_survival_density/verification_record\|verification_record]] |

## What each leg establishes

- **Subject 1** — the disjoint leg enumerates the cell by bit masks with Horner
  carry evaluation and builds the universal side by recursive integer
  partitions, covering 105 cells (`1 <= K <= A <= 14`, including the `K=1,2`
  and `A=K` edge families the author engine omits), 32,752 cell words, 2,272
  in-prefix values, and the eight corner rungs with exact margins. It prints
  `EXHAUSTIVE_PREFIX_OK`, `CORNER_ARITHMETIC_OK`, `LOT1_REFUTATION_FAILED`
  and exits 0; the three planted controls (`closed-cap`, `wrong-anchor`,
  `wrong-rung`) each print `LOT1_CONTROL_DETECTED` and exit 1. This is the
  independent leg behind the anchor's survived-whole result.
- **Subject 2** — the disjoint leg re-derives Theorems 1–7 by literal increasing
  tuples, closed-form residue synthesis followed by actual shortcut-orbit
  simulation, and exact integer/`Fraction` cross-products, and proves the
  refutation witness `3^46 < t_0 < X* < 2·3^46` — the top 46 co-depths
  already pin the window, so the least pinning depth is 46, not the pinned
  page's 47. It prints the odd depth-45 witness pair
  `(11235001691093021257303, 17143627104194688654589)` and ends
  `LOT2_REFUTATION_VERIFIED theorem=5(iii) corrected_window_pinning_depth=46`;
  the four planted controls (`unsafe-deficit`, `bad-lift-unit`, `over-cover`,
  `wrong-pinning-depth`) each print `CONTROL_DETECTED` and exit 1, under
  `python3` and `python3 -O` alike.
- **Subject 3** — the disjoint leg generates the 57 residues from the geometric
  presentation and enumerates all 32,509 unordered triples directly, and is
  the executable check of the dual-expansion sign refutation: at
  `t = 2147977` the defined left side has `Q(t) >= 1` while the filed dual
  RHS is `Q(-t) < 1`. It ends `LOT3_REFUTED_AS_STATED`; the three planted
  controls (`widen-window`, `repair-dual-sign`, `unsafe-decimal`) each print
  `CONTROL_FLIPPED` and exit 1.
- **Subject 4** — the disjoint leg constructs a symbolic depth-one corner
  cylinder and compares every bracket endpoint as an exact `Fraction`. It
  exhibits a positive-mass depth-one Haar cylinder with `alpha_1 > 1` but
  `P_1 - Nq^r < 0`, the surviving cylinders the printed exact `sigma_1` and
  `sigma_2` rationals omit, and the exact width mismatch `5/2^51` against the
  filed `2.2e-15`. It ends `LOT4_REFUTED_AS_STATED`; the three planted
  controls (`repair-threshold`, `include-tail`, `safe-width`) each print
  `CONTROL_FLIPPED` and exit 1.

## Rerun

Each `RERUN.md` beside a leg carries the reviewer's exact commands and control
specifications. From the repository root, the four normal legs are:

```sh
cd collatz/theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify
python3 universal_ladder/verify_universal_ladder.py
python3 padic_depth_wall/verify_padic_depth_wall.py
python3 theta_phase_certificate/verify_theta_phase_certificate.py
python3 l620_survival_density/verify_l620_survival_density.py
```

All four are standard library only, deterministic, free of floating-point
verdict arithmetic, and write no files; each exits 0 on the recorded output
and nonzero under any of its planted controls. A normal run of Subject 1 is a
refutation attempt whose failure is the result; Subjects 2–4 exit 0 on
reproducing their refutations.

## Provenance

The four keeper legs are adopted from the reviewer's filing with their checks
unchanged; under convention 9 the batch vocabulary of three docstrings
(`universal_ladder/verify_universal_ladder.py`,
`theta_phase_certificate/verify_theta_phase_certificate.py` and
`l620_survival_density/verify_l620_survival_density.py`) was edited, and the
leg files and directories are named by what they check rather than by batch
position.
The `RERUN.md` pages are adopted with one declared repair: the invocation paths
name these committed copies instead of the reviewer's own storage outside the
corpus. The report is adopted whole, with its extraction of the frozen pin
written `<frozen>`, its temporary storage written `<scratch>`, and its
citations of the four legs repointed to the adopted copies. Committed run
output carries zero evidentiary weight; re-run before trusting any line above.
