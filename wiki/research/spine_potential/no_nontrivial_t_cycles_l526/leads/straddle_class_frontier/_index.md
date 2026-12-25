---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier
desc: |
  At level seven, 2514 of 2772 pairs in the straddle class
  resist the common shift. The separate three-shift argument
  covers all 7357 remaining signed pairs. Its audit is ungraded.
  The count of monomials depends on the number of changed
  places.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T19:48:53Z
updated: 2026-12-24T11:57:56Z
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
   (That door's derivation and a direct exhaustion of 37,458,880
   configurations at `j = 7` establish this.) The mixed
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
| 7 | 306 | [63.9, 295.1] | 107184 / **100%** | 66276 / 92.7% | 10428 / 99.9904% | 2772 / **9.3%** | 7357 (3.9%) |

## The straddle class

[[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014]] excludes two distinct signed changes of size one
at the levels in this census. In the straddle class the two
seams lie on opposite sides of the T/H window. At level seven
there are 2772 such configurations among 186660. Of these
258 pass the common-shift test. The 7357 cases left by that
test consist of the 2514 resisting straddles, 4842 in
`all_small` and one in `all_large`. The total fraction left
by the test is 19.9% at level five and 3.9% at level seven.

In [[theory/g0_cycles/L576_uniform_area2_exclusion/evidence/_index|the separate three-shift checks of L576]], T2, X2 and H2 cover all 7357.
The mixed shift X2 covers the 2514 resisting straddles.
It does not cover the case in `all_large`. Take seams 304
and 305 with signs $+,-$. The heights 482 and 483 give equal
defect exponents 482. Put $M=2^{485}-3^{306}$ and
$N=3^{53}-2^{84}$. In X2 the first term is $-2^{85}3^{305}$,
whose magnitude exceeds $M$. In T2 the terms are $-2^{85},-3N,N$. Each has
magnitude below $M/4$, and the sum is two modulo four.
Thus the extra residue test works where both
unique-minimum tests fail.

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
