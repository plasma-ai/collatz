---
name: theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass
desc: |
  Sharp bounded-depth present-dominated wait u - k <= floor((3B - 1)/2)
  with exact attainment for every B >= 1 (sharpening L873(a) by 1 for all
  even B >= 2), factor-of-2 sharpened bounded-depth reciprocal mass
  sum_(m in S_B) 1/m <= 2^(B+1) - 1 and sum 1/x_p^odd <= 2^(B+1) - 2
  (sharpening L785(a)), and zero-import confinement FaceDIV = E_10.
tags: []
sources: []
id: L13596
statement: |
  Let T : Z_(>=1) -> Z_(>=1) be the shortcut Collatz map, T(x) = (3x + 1)/2
  for odd x and T(x) = x/2 for even x. For n >= 1 and k >= 0, write
  x_k = T^k(n), a_k = v_2(x_k + 1), B_k = 3 a_k - 2 k, and pd_n(k) iff
  B_k = max_(j >= k) B_j. Let Div, Bdd, H2, CT, NT, (F), ACT_C, and
  FaceDIV = {n >= 1 : Div(n) and H2(n) and CT(n)} be the shortcut-orbit
  predicates, and put E_10 = {n >= 1 : Div(n) and H2(n) and CT(n) and
  not Bdd(n)}. Fix an integer B >= 1.
  (a) SHARP BOUNDED-DEPTH PD WAIT: for any integer k >= 0 and any
  sequence (a_j)_(j >= k) of integers in {0, ..., B} (in particular any
  positive T-orbit with a_j <= B for all j >= k), the first pd index
  u >= k satisfies u - k <= floor((3B - 1)/2). For every B >= 1, equality
  is attained by the infinite binary parity word
  w^(B) = 0^(s_B) 1^B (01)^infinity with s_B = floor((3B - 1)/2), which
  has leading 1-run lengths <= B everywhere and first pd time u = s_B.
  (b) SHARPENED BOUNDED-DEPTH RECIPROCAL MASS: let S_B be the set of odd
  positive integers m whose forward T-orbit satisfies a_k(m) <= B for all
  k >= 0. Let F_B(j) count words in {0, 1}^j avoiding 1^(B+1) (F_B(0) = 1),
  and F_B^(1)(j) = F_B(j) - F_B(j - 1) (j >= 1) count those starting
  with 1. Then |S_B cap [1, 2)| = 1, |S_B cap [2^j, 2^(j+1))| <=
  F_B^(1)(j) < F_B(j) for every j >= 1,
  sum_(m in S_B) 1/m <= 1 + sum_(j >= 1) F_B^(1)(j) / 2^j = 2^(B+1) - 1,
  and on every divergent positive T-orbit with a_k <= B for all k >= 0,
  sum_(p >= 0) 1 / x_p^odd <= sum_(m in S_B \ {1}) 1/m <= 2^(B+1) - 2.
  (c) ZERO-IMPORT CONFINEMENT OF FaceDIV: every positive T-orbit with
  Div(n) and Bdd(n) satisfies (F)(n) and NT(n). Consequently,
  FaceDIV = E_10, and for every checkpoint reading C, every n >= 1 with
  Div(n) and H2(n) and CT(n) and not ACT_C(n) lies in E_10.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/_proof|_proof]]: Self-contained proof of L13596: sharp bounded-depth pd wait
floor((3B - 1)/2) with attainment, Terras parity-prefix injectivity
and factor-of-2 sharpened reciprocal mass 2^(B+1) - 1 / 2^(B+1) - 2,
and zero-import confinement FaceDIV = E_10.

[[theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/evidence/_index|evidence/]]: Exact integer and rational checks for L13596: sharp pd wait across
n = 1..1000, attainment by w^(B) (B = 1..25) and n = 2, 12, Terras
shift and parity-prefix injectivity, exact rational generating-function
identities, and direct S_B census below 2^13.

***

**Sharp bounded-depth present-dominated wait `u - k <= floor((3B - 1)/2)`
with explicit attainment for every `B >= 1` (improving `L873(a)` by 1 for
all even `B`), factor-of-2 sharpened bounded-depth reciprocal mass
`2^(B+1) - 1` / `2^(B+1) - 2` (improving `L785(a)`), and zero-import
confinement `FaceDIV = E_10`.**

## Statement

Let `T(x) = (3x + 1)/2` for odd `x >= 1` and `T(x) = x/2` for even
`x >= 2`, with depth `a_k = v_2(T^k(n) + 1)` and score
`B_k = 3 a_k - 2 k`. Fix an integer `B >= 1`.

- **(a) Sharp bounded-depth pd wait.** For any integer `k >= 0` and any
  sequence `(a_j)_(j >= k)` in `{0, ..., B}`, the first pd index `u >= k`
  satisfies `u - k <= floor((3B - 1)/2)`, strictly improving
  [[theory/g2_divergence/L873_bounded_depth_sat_face_identification/_index|L873(a)]]'s
  `floor(3B/2)` by 1 for every even `B >= 2`. For every `B >= 1`, the
  bound is attained by `w^(B) = 0^(s_B) 1^B (01)^infinity` with
  `s_B = floor((3B - 1)/2)`.
- **(b) Sharpened bounded-depth reciprocal mass.** Let `S_B` be the set
  of odd `m >= 1` with `a_k(m) <= B` for all `k >= 0`, `F_B(j)` the
  number of words in `{0, 1}^j` avoiding `1^(B+1)`, and
  `F_B^(1)(j) = F_B(j) - F_B(j - 1)` those starting with `1`. Then
  `|S_B cap [2^j, 2^(j+1))| <= F_B^(1)(j)` for every `j >= 1`,
  `sum_(m in S_B) 1/m <= 1 + sum_(j >= 1) F_B^(1)(j) / 2^j = 2^(B+1) - 1`,
  and on every divergent positive `T`-orbit with `a_k <= B` for all
  `k >= 0`,
  `sum_(p >= 0) 1 / x_p^odd <= 2^(B+1) - 2 < 2^(B+2) - 2`, sharpening
  [[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|L785(a)]]
  by a factor of 2.
- **(c) Zero-import confinement of `FaceDIV`.** Every positive `T`-orbit
  with `Div(n) and Bdd(n)` satisfies `(F)(n)` and `NT(n)`. Hence
  `FaceDIV = E_10 = {n >= 1 : Div(n) and H2(n) and CT(n) and not Bdd(n)}`,
  and for every checkpoint reading `C`, every `n >= 1` with
  `Div(n) and H2(n) and CT(n) and not ACT_C(n)` lies in `E_10`.

The complete self-contained proof is on [the proof page](_proof.md).

## What it says

This card formally establishes and sharpens Statements 3 and 4 of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/face_freeze_residual_scope/_index|the face-freeze residual scope lead]]
with zero corpus imports. In clause (a), noticing that minimality of
`s^* >= 1` forces strict integer increase `B_(k+s^*) >= B_k + 1` removes
the parity slack at even `B` in `L873(a)`. In clause (b), conditioning
on the leading parity bit `1` of every odd integer `m in S_B` replaces
`F_B(j)` by `F_B^(1)(j) = F_B(j) - F_B(j - 1)` and cuts the dyadic
reciprocal mass bound `2^(B+2) - 2` of `L785(a)` cleanly in half to
`2^(B+1) - 1` (and `2^(B+1) - 2` on divergent orbits, which avoid `1`).
Complete positive orbits also attain clause (a) at small depths (e.g.,
`n = 2` for `B = 1` with `u = 1`, and `n = 12` for `B = 2` with
`u = 2`).

## Standing

**Proved, tier 0.** Completely self-contained with zero corpus
dependencies (`depends_on: []`).

## Scope

Clause (c) confines `FaceDIV` to `E_10` without assuming `L683`
(`FLOOR`). Under `L683`,
[[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|L13595]]
collapses `FaceDIV` completely to the empty set. Whether `E_10` can be
emptied without `L683` remains open.

## Evidence

[The evidence script](evidence/main.py) runs exact integer and rational
checks (zero floating point) on clause (a) across all times of complete
orbits `n = 1..1000` (`n = 1..200` under `--quick`), exact attainment by
`w^(B)` for `B = 1..25` and by `n = 2, 12`, unconditional Terras shift
and parity-prefix injectivity on `[2^j, 2^(j+1))` (`j = 0..10`), exact
rational truncation identities for `G_B(1/2) = 2^(B+2) - 2` and
`sum_(j >= 1) F_B^(1)(j) / 2^j = 2^(B+1) - 2` (`B = 1..10`), and direct
enumeration of `S_B` below `2^13` (`2^10` under `--quick`).

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (zero-import).
- [ ] Determine whether the residual unbounded-depth branch `E_10` of `FaceDIV` can be emptied without `L683` (`FLOOR`).
