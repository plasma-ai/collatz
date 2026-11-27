/-
Collatz/G2Divergence/L96_BackwardPackageBx/Statement.lean -- the statement of
claim L96 (backward package BX).

Wiki claim: wiki/theory/g2_divergence/bx/L96_backward_package_bx.
Statement field: Define the backward package BX(eps, K) on a (2,3) parity system
S = (X, T, s, pi) (class A in the sense of L32): for an integer
eps with 3 not dividing eps and a level K in {1, 2, ...} union
{infinity}, S satisfies BX(eps, K) if there are maps
lambda_k : X -> Z/3^k for 1 <= k <= K such that (BX0, coherence)
lambda_k(x) mod 3^(k-1) = lambda_(k-1)(x); (BX1, even-preimage
completeness) every x in X has exactly one preimage y with
pi(y) = 0, written E(x); (BX2, label transport)
lambda_k(E(x)) = 2 lambda_k(x), and 2 lambda_k(T(y)) =
3 lambda_k(y) + eps whenever pi(y) = 1; (BX3, odd-preimage law)
x has a preimage y with pi(y) = 1 if and only if
lambda_1(x) = 2 eps (mod 3), and such y is then unique, written
O(x). Consequences proved from the package: per-point preimage
counts by branch, #T^{-1}(x) = 1 + [lambda_1(x) = 2 eps mod 3];
the exact level-drop law lambda_(k-1)(O(x)) =
(2 lambda_k(x) - eps)/3 in Z/3^(k-1) (each odd backward step
loses exactly one 3-adic level, even backward steps lose none);
the gauge lemma (eps is pure gauge: labels c lambda satisfy
BX(c eps, K) for every unit c mod 3); and, with
s~ := s + 2 C1 (every backward step 2-Lipschitz up, by Ax2
alone), the difference-inequality system on ancestor counts
f_a^(k)(x) := #{z in Anc(u0) : lambda_k(z) = a, s~(z) <= x} of
any fixed root u0: (D1) f_{2a}^(k)(2x) >= f_a^(k)(x); (D2) for
a = 2 eps (mod 3), F_c^(k-1)((2/3) x + 2 C1) >= f_a^(k)(x) with
c = (2a - eps)/3, where F_c^(k-1) sums f over the three level-k
lifts of c; (D3) the E- and O-contributions to a common target
are disjoint and add. Compliance: genuine T satisfies BX(+1, K)
and T_minus satisfies BX(-1, K) for every K, with labels
lambda_k(n) = n mod 3^k (by gauge, for every unit eps); every
Level-M member (in the sense of L33) satisfies BX1 and has at
most one odd-type preimage per point; j = 1 members T_b with
3 not dividing b satisfy BX above the size threshold (b + 3)/2,
and exactly (threshold 0) for b = +-1; for every j = 1 member
with 3 | b, NO labeling satisfies BX(eps, 1) for any unit eps;
for j >= 2, BX3's existence-iff can fail under offset-class
mixing, while all offsets congruent to one eps mod 3^K give the
threshold form. Hence BX is strictly beyond Ax1-Ax3 even among
arithmetic members. S* (the ghost-ray member of L34) fails BX1
at every ghost point. [map: class-A (2,3) parity systems in
shortcut normalization; arithmetic members are the Level-M
systems T_b of L33; genuine T is (j, b) = (1, +1), T_minus is
(1, -1), both in shortcut form]

Rendering notes:

* A parity system is L32's `ParitySystem X` (`X : Type`); `pi : X → Fin 2`,
  so "pi(y) = 0" is `S.pi y = 0`. A preimage of `x` is a `y` with `S.T y = x`.
* The labels `lambda_k : X → Z/3^k` are one family `Labels X = ∀ k, X →
  ZMod (3 ^ k)`, constrained only at the levels `1 ≤ k ≤ K`; the level `K` is
  `K : ℕ∞` (`⊤` is `K = infinity`), and "level `k ≤ K`" is `(k : ℕ∞) ≤ K`.
  `1 ≤ K` is part of `IsLabeling`; `BX S eps K` is `3 ∤ eps` and the existence
  of a labeling. Reduction mod `3^m` is `red`. BX0 is stated as
  `red (lambda_(k+1) x) = lambda_k x` for `1 ≤ k`, `k + 1 ≤ K` (the card's
  `2 ≤ k` shifted by one), so no truncated subtraction occurs.
* BX1 `EvenComplete` is `∃! y, pi y = 0 ∧ T y = x`. The label law of BX2 for
  even backward steps `lambda_k (E x) = 2 lambda_k x` is stated per point as
  `lambda_k y = 2 lambda_k (T y)` for every `y` with `pi y = 0` (each such `y`
  is `E (T y)` by BX1, so the two forms agree). The odd law is
  `2 lambda_k (T y) = 3 lambda_k y + eps` in `ZMod (3 ^ k)`. BX3 `OddLaw` is
  the iff `lambda_1 x = 2 eps` (in `ZMod (3 ^ 1)`) together with uniqueness of
  the odd-type preimage of each `x`.
* Per-point counts are `Set.ncard` of the branch preimage sets; the level-drop
  law is stated in `k + 1` indexing (levels `k` and `k + 1`, `1 ≤ k`) as the
  divisibility `2 lambda_(k+1) x - eps = 3 q` for some `q` together with
  "every such `q` reduces to `lambda_k y`" for `y` an odd-type preimage of
  `x` (division by 3 is determined exactly mod `3^k`). The gauge lemma is
  `IsLabeling` for the labels `c lambda_k` at `c eps`, for every integer `c`
  with `3 ∤ c`.
* `s~ = s + 2 C1` is `sTilde` (real); `Anc(u0)` is `ancestors`; `f_a^(k)(x)`
  is `ancCount ... k a x` with `x : ℝ`, a `Set.ncard`; its finiteness (by Ax1)
  is stated. `F_c^(k-1)` is `ancCount` at level `k - 1`, which for `k = 1`
  is the level-`0` count (`Z/3^0` is trivial); the stated identity says it
  is the sum of the `f` over the lifts, and each class has exactly three
  lifts (stated). (D1) is for `1 ≤ k ≤ K`, `x ≥ 0`;
  (D2) is stated at levels `k + 1` and `k` for every `k` with `k + 1 ≤ K`, for
  `a` with `a = 2 eps (mod 3)` (reduction to `ZMod (3 ^ 1)`), with the target
  class `c = (2a - eps)/3` read as "for every `q` with `2a - eps = 3 q`" after
  the divisibility; the bijection of enabled source classes onto `Z/3^k` is
  stated separately for every integer `eps`. (D3) is the disjointness of the
  `E`-image `evenImage` and `O`-image `oddImage` of finite sets `A`, `B` (with
  `B` inside the enabled class) and the additivity of their cardinalities.
* "Every backward step 2-Lipschitz up, by Ax2 alone" is
  `s~ y ≤ 2 s~ (T y)` for every `y` of every class-A system.
* Arithmetic members are L33's: a Level-M system is a `ParitySystem ↥pointSet`
  with `IsSystemOf pointSet j b S` (its existence is part of each clause);
  genuine `T` is `(j, b) = (1, fun _ => 1)`, `T_minus` is `(1, fun _ => -1)`;
  `natLam k n = n mod 3^k` is the natural labeling. "Satisfies BX(eps, K) at
  every unit eps (by gauge)" is `BX S eps K` for all `eps` with `3 ∤ eps`.
* The odd-preimage statements `O(x) = (2x - eps)/3` are the identities
  `3 y + 1 = 2 x` and `3 y = 2 x + 1` for every odd-type preimage `y`
  of `x`, with existence iff `x = 2 (mod 3)` resp. `x = 1 (mod 3)`.
* The j = 1, `3 ∤ b` clause states, for every `LevelM 1 (fun _ => b)`:
  BX0-BX2 at the natural labels with `eps = b`; the threshold form of BX3 as
  "odd-type preimage exists iff `x = 2 b (mod 3)` and `b + 3 ≤ 2 x`" (i.e.
  `x ≥ (b + 3)/2`) with `3 y + b = 2 x` for the preimage; and "the package
  as stated holds exactly for `b = ±1`" as `OddLaw S b natLam ↔ b = 1 ∨ b = -1`
  (BX3 at the natural labels, with `eps = b`).
* The j = 1, `3 ∣ b` clause is "no family of labels satisfies
  `IsLabeling S eps 1` for any unit `eps`", with the system's existence.
* The j >= 2 mixing clause is the displayed member `mixOffset` (`b(1) = 5`,
  `b(3) = 1`; the even residues carry the unused value `1`): it is Level M, `4`
  has the odd preimage `1`, `5` has the odd preimage `3`, and the natural
  labels fail the existence-iff of BX3 for every integer `eps`. This is the
  card's "can fail" (the card leaves open whether other labelings rescue such
  members, and so does the statement). The positive converse: if every offset
  at an odd residue is congruent to `eps` mod `3^k` for all `1 ≤ k ≤ K`, then
  BX0-BX2 hold at the natural labels, BX3's uniqueness holds, and BX3's
  existence-iff holds at every `x` at least `max_r (b(r) + 3)/2`, read as
  `b r + 3 ≤ 2 x` for every odd residue `r`.
* "Every Level-M member satisfies BX1 and has at most one odd-type preimage
  per point" is the Level-M clause, with `E(x) = 2 x` as
  `(pi y = 0 ∧ T y = x) ↔ y = 2 x`.
* S* is L34's ghost-ray member (`IsAdjoined S dSeq (fun _ => 1)`, its
  existence with `(C0, C1, C2) = (10, 1, 12)` is part of the clause): no
  point of `PointSpace` has an even-type preimage that is a ghost `inr i`,
  `EvenComplete` fails, and so `BX S eps K` fails for every `eps`, `K`.
* Everything is stated for every `X : Type`.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L32_ClassAStatistics.Statement
import Collatz.G2Divergence.L33_TminusCycleExclusionKill.Statement
import Collatz.G2Divergence.L34_GhostRayDivergence.Statement

namespace Collatz.L96

open Collatz.L32 Collatz.L33 Collatz.L34

/-- Reduction `Z/3^n → Z/3^m` for `m ≤ n`. -/
def red {m n : ℕ} (h : m ≤ n) : ZMod (3 ^ n) →+* ZMod (3 ^ m) :=
  ZMod.castHom (pow_dvd_pow 3 h) (ZMod (3 ^ m))

/-- A family of labels `lambda_k : X → Z/3^k`, one for each level `k`
(only the levels `1 ≤ k ≤ K` are constrained). -/
abbrev Labels (X : Type) : Type := ∀ k : ℕ, X → ZMod (3 ^ k)

/-- BX0 (coherence): `lambda_(k+1) x mod 3^k = lambda_k x` for `1 ≤ k`,
`k + 1 ≤ K`. -/
def Coherent {X : Type} (K : ℕ∞) (lam : Labels X) : Prop :=
  ∀ k : ℕ, 1 ≤ k → ((k + 1 : ℕ) : ℕ∞) ≤ K → ∀ x : X,
    red (Nat.le_succ k) (lam (k + 1) x) = lam k x

/-- BX1 (even-preimage completeness): every `x` has exactly one preimage
`y` with `pi y = 0`. -/
def EvenComplete {X : Type} (S : ParitySystem X) : Prop :=
  ∀ x : X, ∃! y : X, S.pi y = 0 ∧ S.T y = x

/-- BX2 (label transport): for `1 ≤ k ≤ K`, `lambda_k (E x) = 2 lambda_k x`
(each `y` with `pi y = 0` is `E (T y)`), and `2 lambda_k (T y) = 3 lambda_k y +
eps` whenever `pi y = 1`. -/
def Transport {X : Type} (S : ParitySystem X) (eps : ℤ) (K : ℕ∞)
    (lam : Labels X) : Prop :=
  ∀ k : ℕ, 1 ≤ k → (k : ℕ∞) ≤ K →
    (∀ y : X, S.pi y = 0 → lam k y = 2 * lam k (S.T y)) ∧
    (∀ y : X, S.pi y = 1 →
      2 * lam k (S.T y) = 3 * lam k y + (eps : ZMod (3 ^ k)))

/-- BX3 (odd-preimage law): `x` has a preimage `y` with `pi y = 1` iff
`lambda_1 x = 2 eps`, and such a `y` is unique. -/
def OddLaw {X : Type} (S : ParitySystem X) (eps : ℤ) (lam : Labels X) : Prop :=
  ∀ x : X,
    ((∃ y : X, S.pi y = 1 ∧ S.T y = x) ↔
      lam 1 x = 2 * (eps : ZMod (3 ^ 1))) ∧
    (∀ y y' : X, S.pi y = 1 → S.T y = x → S.pi y' = 1 → S.T y' = x → y = y')

/-- `lam` is a labeling witnessing `BX(eps, K)` on `S`: `1 ≤ K` and BX0-BX3. -/
def IsLabeling {X : Type} (S : ParitySystem X) (eps : ℤ) (K : ℕ∞)
    (lam : Labels X) : Prop :=
  1 ≤ K ∧ Coherent K lam ∧ EvenComplete S ∧ Transport S eps K lam ∧
    OddLaw S eps lam

/-- `S` satisfies `BX(eps, K)`: `3 ∤ eps` and some labeling witnesses it. -/
def BX {X : Type} (S : ParitySystem X) (eps : ℤ) (K : ℕ∞) : Prop :=
  ¬ (3 : ℤ) ∣ eps ∧ ∃ lam : Labels X, IsLabeling S eps K lam

/-- The backward tree `Anc(u0) = {z : T^m z = u0 for some m ≥ 0}`. -/
def ancestors {X : Type} (T : X → X) (u0 : X) : Set X :=
  {z : X | ∃ m : ℕ, T^[m] z = u0}

/-- The shifted size `s~ = s + 2 C1`. -/
noncomputable def sTilde {X : Type} (S : ParitySystem X) (z : X) : ℝ :=
  (S.s z : ℝ) + 2 * S.C1

/-- The ancestor count `f_a^(k)(x) = #{z ∈ Anc(u0) : lambda_k z = a,
s~ z ≤ x}`. -/
noncomputable def ancCount {X : Type} (S : ParitySystem X) (lam : Labels X)
    (u0 : X) (k : ℕ) (a : ZMod (3 ^ k)) (x : ℝ) : ℕ :=
  {z : X | z ∈ ancestors S.T u0 ∧ lam k z = a ∧ sTilde S z ≤ x}.ncard

/-- Points whose `T`-image lies in `A` and whose parity is `0`: the
`E`-image of `A`. -/
def evenImage {X : Type} (S : ParitySystem X) (A : Set X) : Set X :=
  {y : X | S.pi y = 0 ∧ S.T y ∈ A}

/-- Points whose `T`-image lies in `B` and whose parity is `1`: the
`O`-image of `B`. -/
def oddImage {X : Type} (S : ParitySystem X) (B : Set X) : Set X :=
  {y : X | S.pi y = 1 ∧ S.T y ∈ B}

/-- The natural labels `lambda_k (n) = n mod 3^k` on `Z_{>=1}`. -/
def natLam (k : ℕ) (x : ↥pointSet) : ZMod (3 ^ k) := ((x : ℕ) : ZMod (3 ^ k))

/-- The offsets of the mixing example: `b(1) = 5`, `b(3) = 1` (the even
residues carry the unused value `1`). -/
def mixOffset : ZMod (2 ^ 2) → ℤ := fun r => if r.val = 1 then 5 else 1

/-- The statement of claim L96. -/
def statement : Prop :=
  -- consequences of the package, for every labeling of every member
  (∀ (X : Type) (S : ParitySystem X) (eps : ℤ) (K : ℕ∞) (lam : Labels X),
    ¬ (3 : ℤ) ∣ eps → IsLabeling S eps K lam →
    -- per-point preimage counts by branch
    (∀ x : X,
      {y : X | S.pi y = 0 ∧ S.T y = x}.ncard = 1 ∧
      {y : X | S.pi y = 1 ∧ S.T y = x}.ncard =
        (if lam 1 x = 2 * (eps : ZMod (3 ^ 1)) then 1 else 0) ∧
      {y : X | S.T y = x}.ncard =
        1 + (if lam 1 x = 2 * (eps : ZMod (3 ^ 1)) then 1 else 0)) ∧
    -- the exact level-drop law
    (∀ k : ℕ, 1 ≤ k → ((k + 1 : ℕ) : ℕ∞) ≤ K → ∀ x y : X,
      S.pi y = 1 → S.T y = x →
      (∃ q : ZMod (3 ^ (k + 1)), 2 * lam (k + 1) x - (eps : ZMod (3 ^ (k + 1))) = 3 * q) ∧
      ∀ q : ZMod (3 ^ (k + 1)),
        2 * lam (k + 1) x - (eps : ZMod (3 ^ (k + 1))) = 3 * q →
          red (Nat.le_succ k) q = lam k y) ∧
    -- the gauge lemma
    (∀ c : ℤ, ¬ (3 : ℤ) ∣ c →
      IsLabeling S (c * eps) K (fun k x => (c : ZMod (3 ^ k)) * lam k x)) ∧
    -- the difference-inequality system
    (∀ u0 : X,
      (∀ (k : ℕ) (a : ZMod (3 ^ k)) (x : ℝ),
        {z : X | z ∈ ancestors S.T u0 ∧ lam k z = a ∧ sTilde S z ≤ x}.Finite) ∧
      (∀ k : ℕ, ((k + 1 : ℕ) : ℕ∞) ≤ K → ∀ (c : ZMod (3 ^ k)) (y : ℝ),
        ancCount S lam u0 k c y =
          ∑ b ∈ Finset.univ.filter
              (fun b : ZMod (3 ^ (k + 1)) => red (Nat.le_succ k) b = c),
            ancCount S lam u0 (k + 1) b y) ∧
      (∀ k : ℕ, 1 ≤ k → (k : ℕ∞) ≤ K → ∀ (a : ZMod (3 ^ k)) (x : ℝ), 0 ≤ x →
        ancCount S lam u0 k a x ≤ ancCount S lam u0 k (2 * a) (2 * x)) ∧
      (∀ k : ℕ, ((k + 1 : ℕ) : ℕ∞) ≤ K → ∀ a : ZMod (3 ^ (k + 1)),
        red (Nat.succ_le_succ (Nat.zero_le k)) a = 2 * (eps : ZMod (3 ^ 1)) →
        (∃ q : ZMod (3 ^ (k + 1)), 2 * a - (eps : ZMod (3 ^ (k + 1))) = 3 * q) ∧
        ∀ q : ZMod (3 ^ (k + 1)),
          2 * a - (eps : ZMod (3 ^ (k + 1))) = 3 * q →
          ∀ x : ℝ, 0 ≤ x →
            ancCount S lam u0 (k + 1) a x ≤
              ancCount S lam u0 k (red (Nat.le_succ k) q) (2 / 3 * x + 2 * S.C1))) ∧
    (∀ A B : Set X, A.Finite → B.Finite →
      (∀ x ∈ B, lam 1 x = 2 * (eps : ZMod (3 ^ 1))) →
      Disjoint (evenImage S A) (oddImage S B) ∧
        (evenImage S A ∪ oddImage S B).ncard = A.ncard + B.ncard)) ∧
  -- the bijection of enabled source classes onto target classes
  (∀ (eps : ℤ) (k : ℕ) (c : ZMod (3 ^ k)),
    ∃! a : ZMod (3 ^ (k + 1)),
      red (Nat.succ_le_succ (Nat.zero_le k)) a = 2 * (eps : ZMod (3 ^ 1)) ∧
      ∃ q : ZMod (3 ^ (k + 1)),
        2 * a - (eps : ZMod (3 ^ (k + 1))) = 3 * q ∧ red (Nat.le_succ k) q = c) ∧
  -- each class has exactly three level-(k+1) lifts
  (∀ (k : ℕ) (c : ZMod (3 ^ k)),
    (Finset.univ.filter
      (fun b : ZMod (3 ^ (k + 1)) => red (Nat.le_succ k) b = c)).card = 3) ∧
  -- every backward step is 2-Lipschitz up for s~, by Ax2 alone
  (∀ (X : Type) (S : ParitySystem X) (y : X), sTilde S y ≤ 2 * sTilde S (S.T y)) ∧
  -- Level-M members: BX1, E(x) = 2x, at most one odd-type preimage
  (∀ (j : ℕ) (b : ZMod (2 ^ j) → ℤ), LevelM j b →
    (∃ S : ParitySystem ↥pointSet, IsSystemOf pointSet j b S) ∧
    ∀ S : ParitySystem ↥pointSet, IsSystemOf pointSet j b S →
      EvenComplete S ∧
      (∀ x y : ↥pointSet, (S.pi y = 0 ∧ S.T y = x) ↔ (y : ℕ) = 2 * (x : ℕ)) ∧
      ∀ x y y' : ↥pointSet, S.pi y = 1 → S.T y = x → S.pi y' = 1 → S.T y' = x →
        y = y') ∧
  -- genuine T = (1, +1): BX(+1, K) at natural labels, every unit eps by gauge
  (LevelM 1 (fun _ => (1 : ℤ)) ∧
    ∀ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (1 : ℤ)) S →
      (∀ K : ℕ∞, 1 ≤ K → IsLabeling S 1 K natLam ∧
        ∀ eps : ℤ, ¬ (3 : ℤ) ∣ eps → BX S eps K) ∧
      (∀ x : ↥pointSet, (∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x) ↔ (x : ℕ) % 3 = 2) ∧
      (∀ x y : ↥pointSet, S.pi y = 1 → S.T y = x → 3 * (y : ℕ) + 1 = 2 * (x : ℕ))) ∧
  -- T_minus = (1, -1)
  (LevelM 1 (fun _ => (-1 : ℤ)) ∧
    ∀ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (-1 : ℤ)) S →
      (∀ K : ℕ∞, 1 ≤ K → IsLabeling S (-1) K natLam ∧
        ∀ eps : ℤ, ¬ (3 : ℤ) ∣ eps → BX S eps K) ∧
      (∀ x : ↥pointSet, (∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x) ↔ (x : ℕ) % 3 = 1) ∧
      (∀ x y : ↥pointSet, S.pi y = 1 → S.T y = x → 3 * (y : ℕ) = 2 * (x : ℕ) + 1)) ∧
  -- j = 1, 3 ∤ b: BX1, BX2 at natural labels, BX3 in threshold form
  (∀ b : ℤ, LevelM 1 (fun _ => b) → ¬ (3 : ℤ) ∣ b →
    ∀ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => b) S →
      (∀ K : ℕ∞, 1 ≤ K →
        Coherent K natLam ∧ EvenComplete S ∧ Transport S b K natLam) ∧
      (∀ x : ↥pointSet, (∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x) ↔
        (((x : ℕ) : ℤ) ≡ 2 * b [ZMOD 3] ∧ b + 3 ≤ 2 * ((x : ℕ) : ℤ))) ∧
      (∀ x y : ↥pointSet, S.pi y = 1 → S.T y = x →
        3 * ((y : ℕ) : ℤ) + b = 2 * ((x : ℕ) : ℤ)) ∧
      (OddLaw S b natLam ↔ b = 1 ∨ b = -1)) ∧
  -- j = 1, 3 | b: no labeling satisfies BX(eps, 1)
  (∀ b : ℤ, LevelM 1 (fun _ => b) → (3 : ℤ) ∣ b →
    (∃ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => b) S) ∧
    ∀ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => b) S →
      ∀ eps : ℤ, ¬ (3 : ℤ) ∣ eps → ∀ lam : Labels ↥pointSet,
        ¬ IsLabeling S eps 1 lam) ∧
  -- j = 2 offset-class mixing: the existence law fails at natural labels
  (LevelM 2 mixOffset ∧
    ∀ S : ParitySystem ↥pointSet, IsSystemOf pointSet 2 mixOffset S →
      (∀ x : ↥pointSet, (x : ℕ) = 4 →
        ∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x ∧ (y : ℕ) = 1) ∧
      (∀ x : ↥pointSet, (x : ℕ) = 5 →
        ∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x ∧ (y : ℕ) = 3) ∧
      ∀ eps : ℤ, ¬ OddLaw S eps natLam) ∧
  -- offsets all congruent to one eps: the package holds in threshold form
  (∀ (j : ℕ) (b : ZMod (2 ^ j) → ℤ), LevelM j b →
    ∀ (eps : ℤ) (K : ℕ∞), ¬ (3 : ℤ) ∣ eps → 1 ≤ K →
    (∀ r : ZMod (2 ^ j), r.val % 2 = 1 → ∀ k : ℕ, 1 ≤ k → (k : ℕ∞) ≤ K →
      ((b r : ℤ) : ZMod (3 ^ k)) = (eps : ZMod (3 ^ k))) →
    ∀ S : ParitySystem ↥pointSet, IsSystemOf pointSet j b S →
      Coherent K natLam ∧ EvenComplete S ∧ Transport S eps K natLam ∧
      (∀ x : ↥pointSet,
        (∀ r : ZMod (2 ^ j), r.val % 2 = 1 → b r + 3 ≤ 2 * ((x : ℕ) : ℤ)) →
        ((∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x) ↔
          natLam 1 x = 2 * (eps : ZMod (3 ^ 1)))) ∧
      ∀ x y y' : ↥pointSet, S.pi y = 1 → S.T y = x → S.pi y' = 1 → S.T y' = x →
        y = y') ∧
  -- the ghost-ray member S* fails BX1 at every ghost point
  ((∃ S : ParitySystem PointSpace, IsAdjoined S dSeq (fun _ => 1) ∧
      S.C0 = 10 ∧ S.C1 = 1 ∧ S.C2 = 12) ∧
    ∀ S : ParitySystem PointSpace, IsAdjoined S dSeq (fun _ => 1) →
      (∀ i : ℕ, ¬ ∃ y : PointSpace, S.pi y = 0 ∧ S.T y = Sum.inr i) ∧
      ¬ EvenComplete S ∧ ∀ (eps : ℤ) (K : ℕ∞), ¬ BX S eps K)

end Collatz.L96
