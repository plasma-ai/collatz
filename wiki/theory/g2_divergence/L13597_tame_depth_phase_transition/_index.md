---
name: theory/g2_divergence/L13597_tame_depth_phase_transition
desc: |
  Exact tame-depth phase transition for shortcut Collatz parity words:
  depth <= 1 on late tame times traps the tail at depth <= 1, forces
  ACT_(C^(i)) (i = 1, 2, 3) at V = 1, and drives positive T-orbits to 1
  without FLOOR; at depth <= 2 an explicit infinite parity word w* has
  CT (infinite T_(0,0)) and H2_1 (clearance 4 <= 5) yet only finitely
  many pd times in T_(0,W) for every W, falsifying ACT_C.
tags: []
sources: []
id: L13597
statement: |
  For an infinite binary parity word w in {0, 1}^N, let a_t be the length
  of the leading 1-run starting at t (a_t = 0 iff w_t = 0; assume no
  infinite tail of 1's), O(t) = sum_(0 <= j < t) w_j, H(t) = O(t) log_2 3
  - t, B_t = 3 a_t - 2 t, pd(t) iff B_t = max_(j >= t) B_j, and
  T_(0,W)(w) = {t >= 1 : H(t) <= W} for W in R. Let CT(w), H2_1(w), and
  ACT_(C^(i))(w) (i = 1, 2, 3) be the standard tameness, bounded-depth
  pd recurrence, and checkpoint-reading predicates.
  (a) SHARP B = 1 TRAPPING: suppose there exist W in R and t_0 >= 1 such
  that T_(0,W)(w) contains at least one index t_1 >= t_0 and a_t <= 1
  for every t in T_(0,W)(w) with t >= t_0. Then every t >= t_1 satisfies
  a_t <= 1, and every index t >= t_1 with w_t = 1 belongs to T_(0,W)(w).
  If w contains infinitely many 1's, then ACT_(C^(i))(w) holds with
  V = 1 and the same width W for all three canonical readings i = 1, 2, 3.
  If w is the parity word of a positive integer shortcut T-orbit n >= 1,
  then n reaches 1 (in particular EP(n) holds without L683).
  (b) SHARP B = 2 COUNTERMODEL: there exists an explicit infinite binary
  parity word w* in {0, 1}^N satisfying simultaneously: (i) T_(0,0)(w*)
  is infinite (hence CT(w*) holds); (ii) w* has infinitely many depth-1
  pd anchors p_m, each with exact clearance Q_(p_m) = 4 <= 5 (hence
  H2_1(w*) holds); and (iii) for every fixed W in R, all sufficiently
  large t in T_(0,W)(w*) satisfy a_t <= 2 and not pd(t). In particular,
  T_(0,W)(w*) cap {t >= 0 : pd(t)} is finite for every W in R, so
  not ACT_(C^(i))(w*) holds for i = 1, 2, 3 (and for the reading of all
  pd times of arbitrary depth). [map: parity words and shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L13597_tame_depth_phase_transition

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13597_tame_depth_phase_transition/_proof|_proof]]: Self-contained proof of L13597: inductive trapping for tame-depth
B = 1 (yielding ACT_C and reach-1 on positive T-orbits) and explicit
recursive construction of the B = 2 countermodel word w* separating
CT and H2_1 from ACT_C.

[[theory/g2_divergence/L13597_tame_depth_phase_transition/evidence/_index|evidence/]]: Exact integer checks for L13597: B = 1 tame-depth trapping on positive
orbits with depth-greater-than-1 prefixes, B = 2 escape control, and
exact-integer 8-epoch verification of the B = 2 countermodel w*
(6 epochs under --quick).

***

**Exact tame-depth phase transition between `B = 1` and `B = 2`:
bounding depth by `1` on late tame times traps the entire tail, forces
`ACT_C` across all three canonical readings, and drives positive
`T`-orbits to `1` without `FLOOR`; allowing depth `2` admits an explicit
word `w^*` with `CT`, `H2_1` (clearance `4 <= 5`), and `not ACT_C`.**

## Statement

For an infinite binary word `w in {0, 1}^N` with finite leading `1`-run
lengths `a_t`, put `O(t) = sum_(0 <= j < t) w_j`,
`H(t) = O(t) log_2 3 - t`, `B_t = 3 a_t - 2 t`, `pd(t)` iff
`B_t = max_(j >= t) B_j`, and `T_(0,W)(w) = {t >= 1 : H(t) <= W}`.

- **(a) Sharp `B = 1` trapping.** Suppose `W in R` and `t_0 >= 1` are
  such that some `t_1 >= t_0` lies in `T_(0,W)(w)` and `a_t <= 1` for
  every `t in T_(0,W)(w)` with `t >= t_0`. Then every `t >= t_1` has
  `a_t <= 1`, and every `t >= t_1` with `w_t = 1` lies in `T_(0,W)(w)`.
  If `w` has infinitely many `1`'s, then `ACT_(C^(i))(w)` holds with
  `V = 1` and the same width `W` for `i = 1, 2, 3`. If `w` is the
  parity word of a positive integer shortcut `T`-orbit `n >= 1`, then
  `n` reaches `1` (without assuming `L683`).
- **(b) Sharp `B = 2` countermodel.** There is an explicit infinite
  word `w^* = W_1 W_2 ...` in `{0, 1}^N` such that `T_(0,0)(w^*)` is
  infinite (`CT`), `w^*` has infinitely many depth-1 pd anchors `p_m`
  with clearance `Q_(p_m) = 4 <= 5` (`H2_1`), and for every `W in R`,
  all sufficiently large `t in T_(0,W)(w^*)` satisfy `a_t <= 2` and
  `not pd(t)`. Thus `T_(0,W)(w^*) cap {t >= 0 : pd(t)}` is finite for
  every `W`, falsifying `ACT_(C^(i))(w^*)` for `i = 1, 2, 3` (and for
  all pd times of arbitrary depth).

The complete self-contained proof is on [the proof page](_proof.md).

## What it says

This card formally establishes the two remaining results referenced in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/face_freeze_residual_scope/_index|the face-freeze residual scope lead]]
(Theorem 5.7 and Theorems 7.2–7.4 of the working notes) and pinpoints
the exact sharp threshold at the parity-word level:

- At depth `B = 1`, the step `10` has strictly negative height drift
  `log_2 3 - 2 = -0.415037499... < 0`, so once an orbit enters
  `T_(0,W)` with `a_t <= 1` on tame times, it can never escape
  `T_(0,W)` again.
- At depth `B = 2`, the block `110` has strictly positive height drift
  `2 log_2 3 - 3 = 0.169925001... > 0`, which lets the word `w^*` climb
  from tame height `H(z_m) <= -1` above height `m` before every pd
  event while keeping `a_t <= 2` on all tame times and inserting an
  arbitrarily deep peak `1^(L_m)` that kills present-dominance for the
  entire preceding tame epoch.

## Standing

**Proved, tier 0.** Completely self-contained with zero corpus
dependencies (`depends_on: []`).

## Scope

Clause (b) constructs a binary parity word `w^*`, not a positive
integer `T`-orbit. On positive integer `T`-orbits under `L683`,
[[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|L13595]]
shows that `Div and CT` is already empty; without `L683`,
[[theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/_index|L13596]]
confines any integer realization to unbounded depth (`E_10`).

## Evidence

[The evidence script](evidence/main.py) runs exact integer checks (zero
floating point, using `(3**O).bit_length()` for exact
`ceil(O log_2 3)`) on: clause (a) trapping for positive orbits with
nontrivial depth-greater-than-1 prefixes (`n = 3, 11, 12, 23, 21`), an
explicit depth-2 escape control `0 (110)^10`, and an 8-epoch prefix of
`w^*` (`6001` bits; 6-epoch `3515` bits under `--quick`) checking every
height, depth, score-chain, pd, and clearance assertion on epochs
`1..7` against epoch `8`.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (zero-import).
- [ ] Decide whether positive-integer realizability rules out depth-2 tame escape words like `w^*` without invoking `L683` (`FLOOR`).
