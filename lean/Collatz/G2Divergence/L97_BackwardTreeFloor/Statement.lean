/-
Collatz/G2Divergence/L97_BackwardTreeFloor/Statement.lean -- the statement of
claim L97 (backward tree floor).

Wiki claim: wiki/theory/g2_divergence/bx/L97_backward_tree_floor.
Statement field: Let S = (X, T, s, pi) be a (2,3) parity system (class A in the
  sense of L32) with branch constant C1, satisfying BX(eps, 2) --
  the backward package of L96 at levels 1 and 2. Write
  s~ := s + 2 C1 and Anc(u) := {z : T^m(z) = u for some m >= 0};
  call u non-periodic if T^m(u) != u for all m >= 1, and unit-label
  if lambda_1(u) != 0 in Z/3. (i) (Engine floor.) For every
  non-periodic unit-label u0 and every real x >= s~(u0):
  #{z in Anc(u0) : s(z) <= x} >= (1/2) (x / s~(u0))^(1/4).
  (ii) (Axiom subset.) The proof consumes exactly Ax2 (via the size
  windows), BX1, BX3, and BX0 + BX2 at levels 1-2; Ax1 and Ax3 are
  not used, and no axiom is needed at any level k >= 3.
  gamma = 1/4 = log 2 / log 16 is the worst-case-steering exponent
  (steering radius 3, from the mod-9 doubling 6-cycle); it is not
  the method's optimum. (iii) (Applications: both signs, every
  attractor.) Genuine T (eps = +1, C1 = 1, s = id) with root
  u0 = 8: #{n <= x : n reaches 8} >= (1/2)(x/10)^(1/4), and since
  8 -> 4 -> 2 -> 1 the same floor holds for reaching 1. T_minus
  (eps = -1, C1 = 1): each of the three attractors carries the
  floor via one off-cycle unit-label root each --
  #{n <= x : n reaches 2} >= (1/2)(x/4)^(1/4) for {1},
  #{n <= x : n reaches 14} >= (1/2)(x/16)^(1/4) for {5, 7, 10},
  #{n <= x : n reaches 50} >= (1/2)(x/52)^(1/4) for the 11-cycle at
  17, and each Anc(root) lies inside its attractor's basin.
  (iv) (Sign-insensitivity and the no-go corollary.) The engine is
  eps-uniform: every constant in (i) is independent of eps, and the
  mod-9 steering tables for eps = -1 are the mirror of eps = +1
  with the same worst distance 3. Consequently no statement
  provable from Ax1-Ax3 + BX(eps, K) alone -- for any K and any
  unit eps -- can entail "unique attractor" or "no nontrivial
  cycles": T_minus satisfies BX(eps, K) for every unit eps and has
  three disjoint attractors, each with an x^(1/4)-floored basin.
  [map: class-A (2,3) parity systems in shortcut normalization;
  genuine T and T_minus in shortcut form as in L96]

Rendering notes:

* Part (i) is for every `S : ParitySystem X` (`X : Type`), every integer
  `eps` with `3 ∤ eps` and every family `lam` with `IsLabeling S eps 2 lam`
  (L96's BX(eps, 2) with its labeling named, since "unit-label" refers to
  `lambda_1`). "Non-periodic" is `NonPeriodic S.T u0`; "unit-label" is
  `lam 1 u0 ≠ 0` in `ZMod (3 ^ 1)`. `s~` is L96's `sTilde`, `Anc` is L96's
  `ancestors`, and `#` is `Set.ncard` (finite by Ax1, so no junk value); the
  bound is in `ℝ` with the real power `(1/4 : ℝ)`.
* Part (ii) reads "the proof consumes exactly Ax2, BX1, BX3, BX0 + BX2 at
  levels 1-2; Ax1 and Ax3 are not used; nothing at level `k ≥ 3`" as the
  floor of (i) for the bare structure `Ax2System`, which carries `T`, `s`,
  `pi`, `C1` and only the size positivity, `C1 ≥ 1` and the Ax2 inequalities
  (no `C0`, `C2`, Ax1, Ax3, countability), with the package `RawLabeling`
  (BX0-BX3 of L96 written on the bare maps) at level `K = 2`, so that labels
  exist only at levels 1 and 2. Without Ax1 the counts may be infinite, so
  that form counts with `Set.encard` in `ℕ∞` (`ENNReal.ofReal` of the bound
  below it). The reading of "exactly" is this sufficiency; necessity of each
  listed input is not a mathematical assertion and is not stated.
  `gamma = 1/4 = log 2 / log 16` is `Real.log 2 / Real.log 16 = 1/4`. The
  steering radius 3 is `SteeringRadius`: for every integer `eps` with `3 ∤ eps`
  every unit class mod 9 reaches the live set `liveSet eps` by at most 3
  doublings and some unit class needs exactly 3 (`steerDist`); `DoublingCycle`
  records that 2 is a primitive root mod 9 and the units are the single
  doubling 6-cycle `1 → 2 → 4 → 8 → 7 → 5 → 1`. The live set is the
  card's: enabled unit classes (`lambda_1 = 2 eps`) whose odd child's level-1
  label `(2a - eps)/3` (`childLabel`) is nonzero. The remark that `1/4` "is
  not the method's optimum" is a comment on the derivation, not a
  mathematical assertion, and is not stated.
* Part (iii): genuine `T` is `collatzT`, tied to the system by
  `Tb 1 (fun _ => 1) n = collatzT n`; its member is a `ParitySystem ↥pointSet`
  with `IsSystemOf pointSet 1 (fun _ => 1) S`, "C1 = 1" is `S.C1 = 1` (the
  existence of such a member is stated, L33's Lemma M gives `C1 = 1` there),
  `eps = +1` and BX(+1, 2) is `IsLabeling S 1 2 natLam` (the natural labels
  `n mod 3^k` of L96), "reaches u" is `∃ m, T^[m] n = u` over `n ≥ 1`
  (`reachSet`), the floor `(1/2)(x/s~)^(1/4)` for every real `x ≥ s~`
  (`ReachFloor`; `s~(8) = 8 + 2 = 10`), and the root hypotheses are
  `NonPeriodic collatzT 8` and `8 mod 3 ≠ 0` in `ZMod (3 ^ 1)`. T_minus is
  `Tb 1 (fun _ => -1)` with `eps = -1`; the three roots carry their
  hypotheses (non-periodic, unit-label, off the attractor's cycle, one step
  into it: `T_minus(2) = 1`, `T_minus(14) = 7`, `T_minus(50) = 25`), the
  floors with `s~ = 4, 16, 52`, and "`Anc(root)` lies inside the basin" is
  `Basin`: every `n` reaching the root reaches an element of the attractor's
  cycle (`{1}`, `{5, 7, 10}`, the 11-cycle at 17 as in L33).
* Part (iv): "the engine is eps-uniform, constants independent of eps" is the
  quantification of (i) over every `eps`; the steering tables are
  `SteeringTables` (the units, the enabled classes, the child labels and the
  live sets for `eps = +1` and `eps = -1`, `liveSet (-1)` the negation image
  of `liveSet 1`, `steerDist (-1) a = steerDist 1 (-a)`, worst distance exactly
  3 at `a = 7` resp. `a = 2` and at most 2 elsewhere). The no-go corollary is
  read as in L33(c): a statement `Q` is a predicate on all parity systems; if
  `Q` holds in every member satisfying `BX(eps, K)` (for `K ≥ 1` in `ℕ∞`, `3 ∤
  eps`), then `NoGoWitness`: a T_minus member (with `C1 = 1`) satisfying
  `BX(eps, K)` and `Q`, with three periodic points on pairwise disjoint orbits,
  not `UniqueCycle` ("unique attractor" fails), a periodic point other than 1
  ("no nontrivial cycles" fails), and `TminusFloors`, the x^(1/4) floors and
  basins of (iii).
* Everything is stated for every `X : Type`.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L32_ClassAStatistics.Statement
import Collatz.G2Divergence.L33_TminusCycleExclusionKill.Statement
import Collatz.G2Divergence.L96_BackwardPackageBx.Statement

namespace Collatz.L97

open Collatz.L32 Collatz.L33 Collatz.L96

/-- A parity system with only the Ax2 size windows: no Ax1, no Ax3, no
`C0`, `C2`, no countability. -/
structure Ax2System (X : Type) where
  T : X → X
  s : X → ℕ
  pi : X → Fin 2
  C1 : ℝ
  s_pos : ∀ x, 1 ≤ s x
  C1_ge : 1 ≤ C1
  ax2_even : ∀ x, pi x = 0 →
    |(s (T x) : ℝ) - s x / 2| ≤ C1
  ax2_odd : ∀ x, pi x = 1 →
    |(s (T x) : ℝ) - 3 * s x / 2| ≤ C1

/-- The shifted size `s~ = s + 2 C1` of a bare system. -/
noncomputable def Ax2System.sTilde {X : Type} (S : Ax2System X) (z : X) : ℝ :=
  (S.s z : ℝ) + 2 * S.C1

/-- BX1 on the bare maps: every `x` has exactly one preimage `y` with
`pi y = 0`. -/
def RawEven {X : Type} (T : X → X) (pi : X → Fin 2) : Prop :=
  ∀ x : X, ∃! y : X, pi y = 0 ∧ T y = x

/-- BX2 on the bare maps. -/
def RawTransport {X : Type} (T : X → X) (pi : X → Fin 2) (eps : ℤ) (K : ℕ∞)
    (lam : Labels X) : Prop :=
  ∀ k : ℕ, 1 ≤ k → (k : ℕ∞) ≤ K →
    (∀ y : X, pi y = 0 → lam k y = 2 * lam k (T y)) ∧
    (∀ y : X, pi y = 1 →
      2 * lam k (T y) = 3 * lam k y + (eps : ZMod (3 ^ k)))

/-- BX3 on the bare maps. -/
def RawOdd {X : Type} (T : X → X) (pi : X → Fin 2) (eps : ℤ)
    (lam : Labels X) : Prop :=
  ∀ x : X,
    ((∃ y : X, pi y = 1 ∧ T y = x) ↔
      lam 1 x = 2 * (eps : ZMod (3 ^ 1))) ∧
    (∀ y y' : X, pi y = 1 → T y = x → pi y' = 1 → T y' = x → y = y')

/-- BX0-BX3 on the bare maps: `lam` witnesses `BX(eps, K)`. -/
def RawLabeling {X : Type} (T : X → X) (pi : X → Fin 2) (eps : ℤ) (K : ℕ∞)
    (lam : Labels X) : Prop :=
  1 ≤ K ∧ Coherent K lam ∧ RawEven T pi ∧ RawTransport T pi eps K lam ∧
    RawOdd T pi eps lam

/-- `u` is non-periodic: `T^m u ≠ u` for all `m ≥ 1`. -/
def NonPeriodic {X : Type} (T : X → X) (u : X) : Prop :=
  ∀ m : ℕ, 1 ≤ m → T^[m] u ≠ u

/-- Reduction `Z/9 → Z/3`. -/
def red12 : ZMod (3 ^ 2) →+* ZMod (3 ^ 1) :=
  red (show 1 ≤ 2 by norm_num)

/-- The odd child's level-1 label: `c = (2 a - eps)/3` in `Z/3`. -/
def childLabel (eps : ℤ) (a : ZMod (3 ^ 2)) (c : ZMod (3 ^ 1)) : Prop :=
  ∃ q : ZMod (3 ^ 2), 2 * a - (eps : ZMod (3 ^ 2)) = 3 * q ∧ red12 q = c

/-- The live-parent set `L(eps)`: enabled classes `lambda_1 = 2 eps` whose odd
child is again unit-label. -/
def liveSet (eps : ℤ) : Set (ZMod (3 ^ 2)) :=
  {a | red12 a = 2 * (eps : ZMod (3 ^ 1)) ∧ ∃ c, childLabel eps a c ∧ c ≠ 0}

/-- Steering distance: the least number of doublings from `a` into `L(eps)`. -/
noncomputable def steerDist (eps : ℤ) (a : ZMod (3 ^ 2)) : ℕ :=
  sInf {j : ℕ | 2 ^ j * a ∈ liveSet eps}

/-- The units mod 9 form the single doubling 6-cycle. -/
def DoublingCycle : Prop :=
  orderOf (2 : ZMod (3 ^ 2)) = 6 ∧
  {a : ZMod (3 ^ 2) | red12 a ≠ 0} = {1, 2, 4, 8, 7, 5} ∧
  (2 * 1 : ZMod (3 ^ 2)) = 2 ∧ (2 * 2 : ZMod (3 ^ 2)) = 4 ∧
  (2 * 4 : ZMod (3 ^ 2)) = 8 ∧ (2 * 8 : ZMod (3 ^ 2)) = 7 ∧
  (2 * 7 : ZMod (3 ^ 2)) = 5 ∧ (2 * 5 : ZMod (3 ^ 2)) = 1

/-- Steering radius 3: for every unit `eps`, every unit class reaches the live
set in at most 3 doublings and some class needs exactly 3. -/
def SteeringRadius : Prop :=
  ∀ eps : ℤ, ¬ (3 : ℤ) ∣ eps →
    (∀ a : ZMod (3 ^ 2), red12 a ≠ 0 → steerDist eps a ≤ 3) ∧
    ∃ a : ZMod (3 ^ 2), red12 a ≠ 0 ∧ steerDist eps a = 3

/-- The mod-9 steering tables for both signs: the mirror and the worst
distance 3. -/
def SteeringTables : Prop :=
  ({a : ZMod (3 ^ 2) | red12 a ≠ 0 ∧ red12 a = 2 * ((1 : ℤ) : ZMod (3 ^ 1))} =
      {2, 5, 8} ∧
    (∀ c, childLabel 1 2 c ↔ c = 1) ∧ (∀ c, childLabel 1 5 c ↔ c = 0) ∧
    (∀ c, childLabel 1 8 c ↔ c = 2) ∧ liveSet 1 = {2, 8}) ∧
  ({a : ZMod (3 ^ 2) | red12 a ≠ 0 ∧ red12 a = 2 * ((-1 : ℤ) : ZMod (3 ^ 1))} =
      {1, 4, 7} ∧
    (∀ c, childLabel (-1) 1 c ↔ c = 1) ∧ (∀ c, childLabel (-1) 4 c ↔ c = 0) ∧
    (∀ c, childLabel (-1) 7 c ↔ c = 2) ∧ liveSet (-1) = {1, 7}) ∧
  liveSet (-1) = (fun a => -a) '' liveSet 1 ∧
  (∀ a : ZMod (3 ^ 2), steerDist (-1) a = steerDist 1 (-a)) ∧
  (steerDist 1 7 = 3 ∧ ∀ a : ZMod (3 ^ 2), red12 a ≠ 0 → a ≠ 7 → steerDist 1 a ≤ 2) ∧
  (steerDist (-1) 2 = 3 ∧ ∀ a : ZMod (3 ^ 2), red12 a ≠ 0 → a ≠ 2 → steerDist (-1) a ≤ 2)

/-- The points `n ≥ 1`, `n ≤ x`, whose `T`-orbit reaches `u`. -/
def reachSet (T : ℕ → ℕ) (u : ℕ) (x : ℝ) : Set ℕ :=
  {n : ℕ | 1 ≤ n ∧ (n : ℝ) ≤ x ∧ ∃ m : ℕ, T^[m] n = u}

/-- The floor `(1/2) (x / st)^(1/4)` on `#{n <= x : n reaches u}` for every real
`x ≥ st`. -/
def ReachFloor (T : ℕ → ℕ) (u : ℕ) (st : ℝ) : Prop :=
  ∀ x : ℝ, st ≤ x →
    (1 / 2 : ℝ) * (x / st) ^ (1 / 4 : ℝ) ≤ ((reachSet T u x).ncard : ℝ)

/-- Every `n` reaching `u` reaches an element of the cycle `C`: the ancestry of
`u` lies in the basin of `C`. -/
def Basin (T : ℕ → ℕ) (u : ℕ) (C : List ℕ) : Prop :=
  ∀ n : ℕ, (∃ m : ℕ, T^[m] n = u) → ∃ m : ℕ, T^[m] n ∈ C

/-- The three T_minus floors and basin inclusions of (iii). -/
def TminusFloors : Prop :=
  ReachFloor (Tb 1 (fun _ => (-1 : ℤ))) 2 4 ∧
  ReachFloor (Tb 1 (fun _ => (-1 : ℤ))) 14 16 ∧
  ReachFloor (Tb 1 (fun _ => (-1 : ℤ))) 50 52 ∧
  Basin (Tb 1 (fun _ => (-1 : ℤ))) 2 [1] ∧
  Basin (Tb 1 (fun _ => (-1 : ℤ))) 14 [5, 7, 10] ∧
  Basin (Tb 1 (fun _ => (-1 : ℤ))) 50 [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]

/-- The refutation at T_minus of a statement `Q` that holds at every member
satisfying `BX(eps, K)`. -/
def NoGoWitness (Q : ∀ X : Type, ParitySystem X → Prop) (eps : ℤ) (K : ℕ∞) : Prop :=
  ∃ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (-1 : ℤ)) S ∧
    S.C1 = 1 ∧ BX S eps K ∧ Q ↥pointSet S ∧
    (∃ x : Fin 3 → ↥pointSet, (∀ i, IsPeriodicPt S.T (x i)) ∧
      ∀ i j, i ≠ j → ∀ m : ℕ, S.T^[m] (x i) ≠ x j) ∧
    ¬ UniqueCycle S ∧
    (∃ x : ↥pointSet, IsPeriodicPt S.T x ∧ (x : ℕ) ≠ 1) ∧
    TminusFloors

/-- The statement of claim L97. -/
def statement : Prop :=
  -- (i) the engine floor
  (∀ (X : Type) (S : ParitySystem X) (eps : ℤ) (lam : Labels X),
    ¬ (3 : ℤ) ∣ eps → IsLabeling S eps 2 lam →
    ∀ u0 : X, NonPeriodic S.T u0 → lam 1 u0 ≠ 0 →
    ∀ x : ℝ, sTilde S u0 ≤ x →
      (1 / 2 : ℝ) * (x / sTilde S u0) ^ (1 / 4 : ℝ) ≤
        ({z : X | z ∈ ancestors S.T u0 ∧ (S.s z : ℝ) ≤ x}.ncard : ℝ)) ∧
  -- (ii) the axiom subset and the exponent
  ((∀ (X : Type) (S : Ax2System X) (eps : ℤ) (lam : Labels X),
    ¬ (3 : ℤ) ∣ eps → RawLabeling S.T S.pi eps 2 lam →
    ∀ u0 : X, NonPeriodic S.T u0 → lam 1 u0 ≠ 0 →
    ∀ x : ℝ, S.sTilde u0 ≤ x →
      ENNReal.ofReal ((1 / 2 : ℝ) * (x / S.sTilde u0) ^ (1 / 4 : ℝ)) ≤
        {z : X | (∃ m : ℕ, S.T^[m] z = u0) ∧ (S.s z : ℝ) ≤ x}.encard) ∧
    Real.log 2 / Real.log 16 = 1 / 4 ∧ DoublingCycle ∧ SteeringRadius) ∧
  -- (iii) the applications
  (((∀ n : ℕ, Tb 1 (fun _ => (1 : ℤ)) n = collatzT n) ∧
    (∃ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (1 : ℤ)) S ∧ S.C1 = 1) ∧
    ∀ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (1 : ℤ)) S → S.C1 = 1 →
      IsLabeling S 1 2 natLam ∧ NonPeriodic collatzT 8 ∧
      ((8 : ℕ) : ZMod (3 ^ 1)) ≠ 0 ∧
      ReachFloor collatzT 8 10 ∧ ReachFloor collatzT 1 10) ∧
   ((∃ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (-1 : ℤ)) S ∧ S.C1 = 1) ∧
    ∀ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (-1 : ℤ)) S → S.C1 = 1 →
      IsLabeling S (-1) 2 natLam ∧
      NonPeriodic (Tb 1 (fun _ => (-1 : ℤ))) 2 ∧
      NonPeriodic (Tb 1 (fun _ => (-1 : ℤ))) 14 ∧
      NonPeriodic (Tb 1 (fun _ => (-1 : ℤ))) 50 ∧
      ((2 : ℕ) : ZMod (3 ^ 1)) ≠ 0 ∧ ((14 : ℕ) : ZMod (3 ^ 1)) ≠ 0 ∧
      ((50 : ℕ) : ZMod (3 ^ 1)) ≠ 0 ∧
      2 ∉ [1] ∧ 14 ∉ [5, 7, 10] ∧ 50 ∉ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34] ∧
      Tb 1 (fun _ => (-1 : ℤ)) 2 = 1 ∧ Tb 1 (fun _ => (-1 : ℤ)) 14 = 7 ∧
      Tb 1 (fun _ => (-1 : ℤ)) 50 = 25 ∧
      TminusFloors)) ∧
  -- (iv) sign-insensitivity and the no-go
  (SteeringTables ∧
    ∀ (eps : ℤ) (K : ℕ∞) (Q : ∀ X : Type, ParitySystem X → Prop),
      ¬ (3 : ℤ) ∣ eps → 1 ≤ K → (∀ (X : Type) (S : ParitySystem X), BX S eps K → Q X S) →
      NoGoWitness Q eps K)

end Collatz.L97
