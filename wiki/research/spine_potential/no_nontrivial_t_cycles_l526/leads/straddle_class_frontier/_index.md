---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier
desc: |
  The multi-seam shell frontier is the STRADDLE class: seams on
  opposite sides of the T/H window, where no single unit shift
  serves both defect monomials. The one-shift cover closes 96.1% of
  the r = 2 family at j = 7; the 7357-row residual (2514 straddles)
  is closed per-configuration by the repaired L576 bridge's mixed
  X2 shift, its filed audit ungraded. The shell's difficulty index is
  the seam count r (r + 1 collapse monomials), not the metric area.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T19:48:53Z
updated: 2026-10-07T20:44:01Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier/evidence/_index|evidence/]]: Aggregator evidence for the straddle lead: census/ (the exhaustive
r = 2 one-shift-cover census with the T/H window classes) and
seam_count/ (the r+1 monomial law and the uniform-magnitude
letter-validity census). main.py runs both; exit 0 = green. Exact
integer arithmetic, deterministic.

***

**Standing: computational evidence with a walked structural argument;
author-recorded, no tier.**

## The two structural facts

1. **`r` moved seams give exactly `r + 1` collapse monomials.** Each moved seam
   contributes one defect monomial with its own exponent pair
   `(V_i, q-1-s_i)`; the Wronskian contributes one. Verified at levels 5 and 7 for
   `r = 1, 2, 3, 4` (`evidence/seam_count/`). So the ladder to price is `r`, not
   the metric area `mu`: `r = 1` (2 monomials) is L372's mechanism at every
   magnitude; `r = 2` (3) is L576's family; `r >= 3` (>= 4 monomials) is NOT a
   four-term S-unit frontier: the staircase cover is r-free (same constants,
   same witnesses; the moving quotient is never bounded) and closes it wherever
   `Cond_r(j): q_j - r q_{j-1} >= (r+1)(log3 q_{j+1} + log3 49)` holds; the
   open residue is the usable depth collapse UC_mS at the levels where Cond_r
   fails — see the
   [[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/_index|area_r_usable_depth_collapse]]
   door (promoted from the area_r_staircase_cover lead; the exact depth-m
   determinant is L618, and the whole open content is Archimedean — the gcd
   clause is exactly cross-conductor coprimality).
   (The earlier classification of `r >= 3` as "the four-term S-unit frontier
   that L372 clause (ii) names" is corrected by that door's derivation plus a
   37,458,880-configuration direct exhaustion at `j = 7`.) The mixed
   magnitude-2 + unit partition of area 3 — whose non-vacuity this lead first
   exhibited — has its exact classification on that door (Lemma M21: only
   cyclically adjacent seams at the `(2,2)`-letter sites, exactly two sign
   patterns, two closed-form perturbation families; the door's bar item 6).
2. **Where the letter-valid content sits, scoped exactly.** At the single seam
   (`r = 1`), every move of magnitude `>= 2` is letter-invalid — one letter of
   `s_j` (letters in `{1, 2}`) drops by `mu >= 2` — so the whole `r = 1` stratum
   above magnitude 1 is cycle-vacuous (proved; see the single-seam shell claim).
   At `r >= 2` with UNIFORM per-seam magnitude `>= 2`, the census finds zero
   letter-valid members at the tested levels (`r=2 mu=2`: 0/3280 at `j=5`,
   0/16000 sampled at `j=7`). **Mixed per-seam magnitudes do retain letter-valid
   content**: adjacent seams with magnitudes `(2, 1)`, both `delta > 0`, on a
   `2,2` letter run keep every letter `>= 1` — e.g. at `j = 4`, seams `(4, 5)`
   with `delta = (+2, +1)` give the letter-valid word
   `(2,1,2,3,1,1,1,2,1,2,2,1)`, metric area 3 — so the area ladder's mixed
   partitions (a unit plus a magnitude-2 defect, etc.) are NOT vacuous, exactly
   as the s_unit_ascent_path map's area-3 gap lists them. What the census
   licenses: at each seam count the per-seam magnitude-1 stratum carries the
   bulk of the letter-valid population (`r=1 mu=1`: 48/82 and 358/612 valid at
   `j = 5, 7`; `r=2 mu=1`: ~34% valid; `r=3 mu=1`: ~20% sampled), and the
   uniform-magnitude ladder above 1 is empty at the tested points.

## The census

The two-shift cover generalizes to `r` seams unchanged: `r+1` monomials, one global
shift `t in {0,1}` (multiplication by `(2^{p_j}/3^{q_j})^t == 1 mod D_j`), removal
of the common 2- and 3-content, each term below `M/(r+1)`, and a W2 (exactly one
2-exponent zero) or W3 (exactly one 3-exponent zero) witness. The T-shift wants
every seam **large** (`s >= q' + Q + 5`), the H-shift wants every seam **small**
(`s <= q - Q - 5`), `Q = log_3 q_{j+1}`. Hence the classes.

`r = 2`, unit defects, all `4 binom(q,2)` configurations exhausted; every fired
certificate re-checked for `0 < |C_t| < |D_j|` and `C_t mod D_j != 0`, and
cross-checked against direct divisibility of the rebuilt word on a bounded sample
(`assert not (hit and fired)`, never tripped; 0 hits in 1938 sampled words):

| level | q | window | in_window | all_small | all_large | straddle | residual |
|---|---|---|---|---|---|---|---|
| 5 | 41 | [20.6, 32.4] | 264 / **100%** | 1720 / 92.4% | 576 / 99.8% | 720 / **27.5%** | 653 (19.9%) |
| 6 | 53 | **empty** | 0 | 3444 / 21.8% | 4 / 100% | 2064 / 6.3% | 4628 (84.0%) |
| 7 | 306 | [63.9, 295.1] | 107184 / **100%** | 66276 / 92.7% | 10428 / 100% | 2772 / **9.3%** | 7357 (3.9%) |

## What to pose instead

Not "close the two-defect family" — 96.1% of it at `j = 7` is already closed by a
cover the tree has. Pose **the straddle class**: the configurations whose two seams
lie on opposite sides of the T/H window, so that no single unit shift brings both
defect monomials under the conductor simultaneously. At `j = 7` that is 2 772
configurations of 186 660, with 2 514 resisting; plus a 7.3% tail of `all_small`.
The class is explicitly enumerable at every level, it shrinks as a fraction as
`q_j - q_{j-1}` grows (19.9% at `j=5`, 3.9% at `j=7`), and it is exactly where the
two-defect wall bites (L372 clause (ii)'s "4-term S-unit" frontier, a misnomer
the L372 card discloses: the collapsed object is three monomials) — a
claim-sized, spawn-shaped target with a checkable bar ("close every straddle
configuration at every level with a non-empty window; state the empty-window
levels separately").

The instrument turned out to be exactly that: straddles need **two independent
shifts**, one per defect monomial, and the mixed `X2 = (1,0)` shift already in
L576's three-shift `T2/X2/H2` tree supplies them. The repaired uniform bridge
(the door's pose 1 product) closes the whole `r = 2` residual per-configuration
— `4628/4628` at `j = 6`, `7357/7357` at `j = 7` including all `2514` resisting
straddles; `j = 5` is a finite-scan level (`Cond2` false; `0/3280` direct
exhaustive hits) — candidate proof, its one filed independent audit
(refutation failed) ungraded, status on the
[[research/g0_cycles/area1_shell_l372/doors/two_defect_frontier/_index|two_defect_frontier
door]]. The durable content here (the T/H window law, the class census, the
`r`-ladder) stands unchanged as the frontier's shape record.

## Caveats, stated

- This census tests the natural **one-shift** generalization, not L576's own
  three-shift predicate; the repaired three-shift bridge does close the whole
  residual (candidate, filed audit ungraded, per the door). What the census
  establishes is the residual's **shape and size**, independent of the cover
  used — the record of where any cover must do its real work.
- `j = 6`'s window is empty because `q_6 - q_5 = 12` is too small relative to
  `Q = 5.21`; the same collapse is why L372 fences `j in {3,4,6}` to finite scan.
  Any straddle instrument must treat empty-window levels separately.
- Nothing here touches L372 Theorem M's top-band fence, the `m = 92` corner, or
  L526 itself.

## Evidence

`evidence/main.py` (aggregator; multi-probe shape): `evidence/census/` is the
exhaustive `r = 2` census above; `evidence/seam_count/` is the `r + 1` monomial
law and the uniform-magnitude letter-validity census. Deterministic, exact
integer arithmetic, exit 0 = green.
