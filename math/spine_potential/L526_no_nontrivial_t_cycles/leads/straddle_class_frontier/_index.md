---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/straddle_class_frontier
desc: |
  The multi-seam shell frontier is not "the two-defect family" -- it is the
  STRADDLE class. The one-shift generalisation of the two-shift cover closes
  96.1% of the r=2 unit-defect family at level 7, including 100% of the 107184
  configurations whose two seams both lie inside the common T/H window. The
  residual is 7357 configurations, 2514 of them straddles (seams on opposite
  sides of the window, so no single unit shift (2^p/3^q)^t brings both defect
  monomials under the conductor). Level 6's window is empty, which is why
  a_j = 1 levels with small q_{j-2} are the awkward ones. The shell's
  difficulty index is the SEAM COUNT r (r moved seams give exactly r+1
  collapse monomials), not the metric area.
tags: []
sources: []
status: open
created: 2026-07-29T19:48:53Z
updated: 2026-07-29T19:48:53Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/straddle_class_frontier

[[spine_potential/L526_no_nontrivial_t_cycles/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/straddle_class_frontier/evidence/_index|evidence/]]: ...

***

**Standing: computational evidence with a walked structural argument;
author-recorded, no tier.**

## The two structural facts

1. **`r` moved seams give exactly `r + 1` collapse monomials.** Each moved seam
   contributes one defect monomial with its own exponent pair
   `(V_i, q-1-s_i)`; the Wronskian contributes one. Verified at levels 5 and 7 for
   `r = 1, 2, 3, 4` (`evidence/seam_count/`). So the ladder to price is `r`, not
   the metric area `mu`: `r = 1` (2 monomials) is L372's mechanism at every
   magnitude; `r = 2` (3) is L576's family; `r >= 3` (>= 4) is the four-term
   S-unit frontier that **L372 clause (ii) already names** ("the mechanism's true
   boundary is the two-defect corner/straddle 4-term S-unit family").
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

The two-shift cover generalises to `r` seams unchanged: `r+1` monomials, one global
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
4-term S-unit wall bites — a claim-sized, spawn-shaped target with a checkable bar
("close every straddle configuration at every level with a non-empty window; state
the empty-window levels separately").

The natural first instrument to try, and the reason the class is the right unit:
straddles need **two independent shifts**, one per defect monomial — i.e. a shift
of the form `2^{t_1 p} 3^{-t_1 q}` on one monomial and `t_2 != t_1` on the other.
That is precisely what L576's three-shift `T2/X2/H2` tree attempts, so the census
also predicts where L576's own cover must be doing its real work.

## Caveats, stated

- This census tests the natural **one-shift** generalisation, not L576's own
  three-shift predicate; L576's dossier may close part of the residual by other
  means (its audit returned refuted-as-stated on the uniform bridge; the
  finite-level machinery is untouched by that finding). What the census
  establishes is the residual's **shape and size**, independent of the cover
  used.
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
