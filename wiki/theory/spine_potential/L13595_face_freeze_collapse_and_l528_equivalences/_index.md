---
name: theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences
desc: |
  Row-free properties of eventually periodic positive T-orbits (CT, H2,
  Bdd, and ACT_C across all three canonical checkpoint readings),
  equivalences for L527 and L528, and face collapse under L683 (FLOOR):
  NT <=> Div, CT <=> EP, FaceDIV = empty, no divergent orbit has ACT_C
  for any reading C, and L528 <=> kill(FaceCARRY) <=> PF-H2-minus <=>
  (kill(Div and Bdd) and kill(Div and H2 and not Bdd)).
tags: []
sources: []
id: L13595
statement: |
  Let T : Z_(>=1) -> Z_(>=1) be the shortcut Collatz map, T(x) = (3x + 1)/2
  for odd x and T(x) = x/2 for even x. For n >= 1 and k >= 0, write
  x_k = T^k(n), a_k = v_2(x_k + 1), B_k = 3 a_k - 2 k, and
  O_r(N) = #{t : r <= t < r + N, x_t odd} (with O(k) = O_0(k)). A time
  r >= 0 is an anchor if a_r >= 1 and (r = 0 or a_(r-1) = 0), with exit
  e(r) = r + a_r; a time k is present-dominated (pd_n(k)) if
  B_k = max_(j >= k) B_j; and for an anchor r, its clearance is
  Q_r = D_3(x_(e(r))) = max_(s >= 0) (3 v_2(T^s(x_(e(r))) + 1) - 2 s).
  Define EP(n) (eventually periodic), Div(n) (x_k -> infinity),
  Bdd(n) (sup_(k >= 0) a_k < infinity), H2_V(n) (infinitely many pd times
  of depth <= V), H2(n) (exists V >= 0 with H2_V(n)), H1(n) = not H2(n),
  tame sets T_(r,W)(n) = {N >= 1 : 3^(O_r(N)) <= 2^(N + W)},
  NT(n) (T_(r,W)(n) is finite for all r >= 0 and W in R), CT(n) = not NT(n),
  and (F)(n) (sum_(p >= 0) 1 / x_p^odd < infinity over odd orbit points).
  For any checkpoint reading C = (C_V(n))_(V >= 0), put ACT_C(n) iff
  C_V(n) cap T_(0,W)(n) is infinite for some V >= 0 and W in R, with
  canonical readings C^(1)_V = {pd times with a_k <= V},
  C^(2)_V = {pd anchors with a_k <= V}, and
  C^(3)_V = {pd anchors with Q_k <= 5 V}. Write
  FaceDIV = {n >= 1 : Div(n) and H2(n) and CT(n)},
  FaceCARRY = {n >= 1 : Div(n) and H2(n) and NT(n)}, and
  kill(X) iff not X(n) for all n >= 1; L527 is kill(Div and H1), L528 is
  kill(Div and H2), and PF-H2-minus is kill(Div and H2 and NT and (F)).
  (a) ZERO-IMPORT PRELIMINARIES: for every n >= 1, Div(n) <=> not EP(n);
  both parities and anchors recur infinitely often; D_3(x_k) is attained;
  pd anchors occur beyond every K >= 0 and satisfy Q_u <= 5 a_u; for every
  r >= 0, W in R, and N >= 1, N in T_(r,W)(n) <=> r + N in T_(0,W')(n)
  with W' = W - r + O(r) log_2 3; and Div(n) and (F)(n) => NT(n).
  (b) ZERO-IMPORT EP PROPERTIES AND EQUIVALENCES: every n >= 1 with EP(n)
  satisfies CT(n), H2(n), Bdd(n), and ACT_(C^(i))(n) for i = 1, 2, 3.
  Hence NT(n) => Div(n) and H1(n) => Div(n); L527 <=> (forall n >= 1,
  H2(n)); and L528 <=> (forall n >= 1, H2(n) => EP(n)).
  (c) FACE COLLAPSE UNDER L683 (FLOOR): using L683, for every n >= 1,
  Div(n) => NT(n), so NT(n) <=> Div(n) and CT(n) <=> EP(n); FaceDIV is
  empty; for every checkpoint reading C, no n >= 1 satisfies
  Div(n) and ACT_C(n) (hence none satisfies Div(n) and H2(n) and
  ACT_C(n)); and L528 is equivalent to each of kill(FaceCARRY),
  PF-H2-minus, and (kill(Div and Bdd) and kill(Div and H2 and not Bdd)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L683]
created: 2026-12-07T09:15:13Z
updated: 2026-12-09T08:08:24Z
---

# theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_proof|_proof]]: Proof of L13595: self-contained preliminaries (including Div and (F) =>
NT), row-free properties of eventually periodic positive T-orbits and
equivalences for L527 and L528, and face collapse under L683 (FLOOR).

[[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/evidence/_index|evidence/]]: Exact integer and rational checks for L13595: telescoping step product,
multiplicative base-invariance of tameness, pd-anchor recurrence,
clearance bound Q_u <= 5 a_u, and uniform tameness of eventually
periodic orbits on n = 1..200 (n = 1..50 under --quick).

***

**Row-free properties of eventually periodic positive `T`-orbits, exact
characterizations of `L527` and `L528`, and the complete collapse of
`FaceDIV` and checkpoint-reading dependence under `L683` (`FLOOR`),
making `L528` equivalent to `PF-H2-minus` and to `kill(FaceCARRY)`.**

## Statement

Let `T(x) = (3x + 1)/2` for odd `x >= 1` and `T(x) = x/2` for even
`x >= 2`. For `n >= 1` and `k >= 0`, put `x_k = T^k(n)`,
`a_k = v_2(x_k + 1)`, `B_k = 3 a_k - 2 k`, `O_r(N)` the odd count in
`[r, r + N)`, and `O(k) = O_0(k)`. An anchor is a time `r >= 0` with
`a_r >= 1` and (`r = 0` or `a_(r-1) = 0`), with exit `e(r) = r + a_r`.
A time `k` is present-dominated (`pd_n(k)`) when `B_k = max_(j >= k) B_j`,
and an anchor `r` has clearance `Q_r = D_3(x_(e(r)))`. The predicates
`EP`, `Div`, `Bdd`, `H2_V`, `H2`, `H1 = not H2`, `T_(r,W)`, `NT`,
`CT = not NT`, `(F)`, `ACT_C` (with canonical readings `C^(1)`,
`C^(2)`, `C^(3)`), `FaceDIV`, `FaceCARRY`, `L527`, `L528`, and
`PF-H2-minus` are as in the frontmatter.

- **(a) Zero-import preliminaries.** For every `n >= 1`:
  `Div(n) <=> not EP(n)`; both odd and even steps (and anchors) occur
  infinitely often; `D_3(x_k)` is attained; pd anchors recur beyond every
  `K >= 0` and satisfy `Q_u <= 5 a_u`; `N in T_(r,W)(n)` holds iff
  `r + N in T_(0,W')(n)` with `W' = W - r + O(r) log_2 3`; and
  `Div(n) and (F)(n) => NT(n)`.
- **(b) Zero-import `EP` properties and target equivalences.** Every
  `EP(n)` orbit satisfies `CT(n)`, `H2(n)`, `Bdd(n)`, and
  `ACT_(C^(i))(n)` for `i = 1, 2, 3`. Hence `NT => Div` and `H1 => Div`;
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] holds iff
  every `n >= 1` satisfies `H2(n)`; and
  [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]
  holds iff `H2(n) => EP(n)` for every `n >= 1`.
- **(c) Face collapse under `L683` (`FLOOR`).** Assuming
  [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]:
  `Div(n) => NT(n)`, so `NT <=> Div` and `CT <=> EP`; `FaceDIV = empty`;
  for every checkpoint reading `C`, no `n >= 1` satisfies
  `Div(n) and ACT_C(n)`; and `L528` is equivalent to `kill(FaceCARRY)`,
  to `PF-H2-minus`, and to
  `kill(Div and Bdd) and kill(Div and H2 and not Bdd)`.

The complete proof is on [the proof page](_proof.md).

## What it says

This card supplies the formal claim-card composition recorded as open in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/face_freeze_residual_scope/_index|the face-freeze residual scope lead]].
Clauses (a) and (b) use zero corpus imports (including a self-contained
proof of `Div and (F) => NT`, without importing `L325(e)`). Clause (c)
depends solely on
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683 (tier 0)]]:
because `L683` forces every divergent orbit to satisfy `(F)`, clause (a)
gives `NT` for every divergent orbit, which collapses `FaceDIV` to the
empty set regardless of which checkpoint reading `C` is chosen and makes
`PF-H2-minus` exactly equivalent to `L528`. The companion sharp wait,
bounded-depth reciprocal mass, and tame-depth separation results live on
[[theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/_index|L13596]]
and
[[theory/g2_divergence/L13597_tame_depth_phase_transition/_index|L13597]].

## Standing

**Proved, tier 0.** Clauses (a) and (b) are self-contained with zero
corpus dependencies; clause (c) consumes only
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683 (tier 0)]].
Notice that the forward implications
`L528 => kill(FaceCARRY) => PF-H2-minus` and the equivalence
`L528 <=> (kill(Div and Bdd) and kill(Div and H2 and not Bdd))` hold
with zero imports; only the reverse implications
`PF-H2-minus => kill(FaceCARRY) => L528` consume `L683`.

## Scope

This claim decides neither `L527` nor `L528` and does not assert whether
divergent orbits exist. Without `L683`, `FaceDIV` reduces to the
unbounded-depth cell `E_10` by
[[theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/_index|L13596]],
and `kill(E_10)` without `L683` stays open.

## Evidence

[The evidence script](evidence/main.py) runs exact integer and rational
checks (zero floating point) on the telescoping step product, exact
multiplicative base-invariance of tameness, pd-anchor recurrence,
clearance bound `Q_u <= 5 a_u`, and uniform tameness (`T_(0,W_0) = Z_(>=1)`)
across complete orbits `n = 1..200` (`n = 1..50` under `--quick`).

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (zero-import for Clauses (a)–(b); consuming `L683` for Clause (c)).
- [ ] Resolve `kill(FaceCARRY)` / `PF-H2-minus` to settle [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]], and determine whether `kill(E_10)` holds without `L683`.
