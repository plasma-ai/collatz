/-
Collatz/G2Divergence/L153_OffsetSumTelescope/Statement.lean -- the
statement of claim L153 (offset sum telescope).

Wiki claim: collatz/theory/g2_divergence/c1/L153_offset_sum_telescope.
Statement field, conjuncts (a)-(d): fix a sign eps in {+1, -1}. A
backward chain of the 3n + eps system is a sequence u_1, ..., u_{L+1}
(L >= 1) of odd positive integers with u_{i+1} = (2^(m_i) u_i - eps)/3
for integers m_i >= 1 (integrality required; the objects are x-free).
The offset of a branch (u, m) is theta_eps(u, m) =
log2(1 - eps 2^(-m)/u), the offset sum of a chain is
sum theta_eps(u_i, m_i), its height is A = sum m_i, and "on the 2-3
lattice" means membership in Z + Z log2 3. Then:
  (a) TELESCOPING: prod (1 - eps 2^(-m_i)/u_i) = 3^L u_{L+1}/(2^A u_1);
      equivalently the offset sum equals
      L log2 3 - A + log2(u_{L+1}/u_1);
  (b) LATTICE DICHOTOMY: the offset sum is on the 2-3 lattice iff
      u_{L+1} = 3^a u_1 for an integer a >= 0; if the endpoint is
      fertile (3 does not divide u_{L+1}), on-lattice iff CLOSED
      (u_{L+1} = u_1); the non-closed on-lattice chains are exactly
      the 3-power tails (a >= 1), whose endpoint is sterile -- no
      backward step leaves a multiple of 3;
  (c) EXPLICIT -1 RELATIONS: the -1 root 1 -> 1 (m = 1, offset
      log2 3 - 1); the +1 mirror root 1 -> 1 (m = 2, offset
      log2 3 - 2); the non-root closed relations 5 -> 7 -> 5
      (m = 2, 1; product exactly 9/8; offset sum 2 log2 3 - 3) and
      the 17-cycle (odd members 17, 91, 61, 41, 55, 37, 25; heights
      4, 1, 1, 2, 1, 1, 1; product exactly 2187/2048; offset sum
      7 log2 3 - 11); and lattice values do not separate closed
      relations from tails (9/8 is also the product of the
      non-closed -1 tail 1 -> 3);
  (d) THE +1 SIDE: a non-root closed on-lattice relation in the
      eps = +1 family is EQUIVALENT to a nontrivial cycle of the
      3n+1 odd map (the frozen core's `syracuse`);
plus the card's closing sentence: 3-power tails exist on BOTH signs.
The card's scope note on (d) binds: the part proves the equivalence,
never either side of it, and the finite search box in the claim's
evidence is machine evidence only, no part of this statement.

Rendering notes:

* The prose's 1-indexed `u_1, …, u_{L+1}` is 0-indexed here:
  `u ⟨i-1⟩` is the prose's `u_i`; the endpoint `u_{L+1}` is
  `u (Fin.last L)`.
* `eps` is a free ℤ parameter in the chain definition; the parts
  carry the prose's `eps ∈ {+1, -1}` as `eps = 1 ∨ eps = -1` exactly
  where the sign must be a unit mod 3. Part (a) holds for free `eps`
  and the prose's `L ≥ 1` is nowhere needed ((a)/(b) admit `L = 0`)
  -- documented harmless widenings; the fidelity file pins the
  `L ≥ 1` prose forms.
* The card's "(necessarily a = v3(u_{L+1}))" annotation on (b) is
  delivered as the named theorem
  `IsBackwardChain.tail_exponent_eq_padicValNat` (Proof.lean) and
  pinned in the fidelity file: it annotates the dichotomy's
  right-hand side rather than adding a conjunct.
* Part (d) keeps the (redundant, by (b)) `OnLattice` conjunct on the
  left because the card quantifies over closed relations read as
  on-lattice ones ("closed chains are on-lattice by (b)"); the
  non-root fences are `u 0 ≠ 1` on the left and `1 < x` on the
  right.
* The backward-chain vocabulary (`IsBackwardChain`, `chainHeight`,
  `chainOffsetSum`, `chainProd`, `OnLattice`) lives in plain
  `namespace Collatz`: it is hub vocabulary consumed by claims in
  other areas, and the declaration names are load-bearing.
-/
import Collatz.Core
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fin.VecNotation

namespace Collatz

/-! ## Backward chains (the hub vocabulary) -/

/-- A **backward chain** of the sign-`eps` system (the claim's
section-1 conventions): a sequence `u 0, …, u L` of odd positive
integers (ℕ-oddness forces positivity) with
`u (i+1) = (2^(m i) * u i - eps)/3` for exponents `m i ≥ 1` --
integrality is carried by `u` living in ℕ and the step equation
holding over ℤ. `eps` is a free ℤ parameter; the theorems carry the
prose's `eps ∈ {+1, -1}` as the hypothesis `eps = 1 ∨ eps = -1`
exactly where the prose needs the sign to be a unit mod 3. -/
def IsBackwardChain (eps : ℤ) {L : ℕ} (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ) : Prop :=
  (∀ i, Odd (u i)) ∧ (∀ i, 1 ≤ m i) ∧
    ∀ i : Fin L, 3 * (u i.succ : ℤ) = 2 ^ m i * (u i.castSucc : ℤ) - eps

/-- The **height** `A = Σ m_i` of a backward chain. -/
def chainHeight {L : ℕ} (m : Fin L → ℕ) : ℕ :=
  ∑ i, m i

/-- The **offset sum** `Σ θ_eps(u_i, m_i)` of a backward chain, with
`θ_eps(u, m) = log₂(1 − eps·2^{−m}/u)` the branch offset
(`1 − eps·2^{−m}/u = 1 − eps/(2^m·u)`). Total on junk inputs
(ℝ-division); statements carry the chain hypothesis. -/
noncomputable def chainOffsetSum (eps : ℤ) {L : ℕ} (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ) : ℝ :=
  ∑ i, Real.logb 2 (1 - (eps : ℝ) / (2 ^ m i * (u i.castSucc : ℝ)))

/-- The chain **product** `Π (1 − eps/(2^{m_i}·u_i))` -- the
left-hand side of the telescoping identity (a). -/
noncomputable def chainProd (eps : ℤ) {L : ℕ} (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ) : ℝ :=
  ∏ i, (1 - (eps : ℝ) / (2 ^ m i * (u i.castSucc : ℝ)))

/-- Membership in the **2-3 lattice** `ℤ + ℤ·log₂3` (the card's "on
the 2-3 lattice means membership in Z + Z log2 3"). -/
def OnLattice (x : ℝ) : Prop :=
  ∃ s t : ℤ, x = (s : ℝ) + (t : ℝ) * Real.logb 2 3

namespace L153

/-! ### The named statement parts -/

/-- **(a) Telescoping**: along any backward chain,
`Π (1 − eps·2^{−m_i}/u_i) = 3^L·u_{L+1}/(2^A·u_1)`; equivalently the
offset sum equals `L·log₂3 − A + log₂(u_{L+1}/u_1)`. -/
def telescoping : Prop :=
  ∀ (eps : ℤ) (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ),
    IsBackwardChain eps u m →
      chainProd eps u m =
        3 ^ L * (u (Fin.last L) : ℝ) / (2 ^ chainHeight m * (u 0 : ℝ)) ∧
      chainOffsetSum eps u m =
        L * Real.logb 2 3 - chainHeight m +
          Real.logb 2 ((u (Fin.last L) : ℝ) / (u 0 : ℝ))

/-- **(b) Lattice dichotomy**: the offset sum is on the 2-3 lattice
iff `u_{L+1} = 3^a·u_1` for some `a ≥ 0`; under a fertile endpoint
(`3 ∤ u_{L+1}`), on-lattice iff CLOSED; and the on-lattice non-closed
chains are exactly the 3-power tails (`a ≥ 1`). -/
def latticeDichotomy : Prop :=
  ∀ (eps : ℤ) (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ),
    (eps = 1 ∨ eps = -1) → IsBackwardChain eps u m →
      (OnLattice (chainOffsetSum eps u m) ↔
        ∃ a : ℕ, u (Fin.last L) = 3 ^ a * u 0) ∧
      (¬ 3 ∣ u (Fin.last L) →
        (OnLattice (chainOffsetSum eps u m) ↔ u (Fin.last L) = u 0)) ∧
      ((OnLattice (chainOffsetSum eps u m) ∧ u (Fin.last L) ≠ u 0) ↔
        ∃ a : ℕ, 1 ≤ a ∧ u (Fin.last L) = 3 ^ a * u 0)

/-- **(b) Sterile endpoint**: a member divisible by 3 has no odd
child of the displayed form (`2^m·u − eps ≡ −eps (mod 3) ≠ 0`) -- no
backward step leaves a multiple of 3, so 3-power tails terminate. -/
def sterileEndpoint : Prop :=
  ∀ eps : ℤ, (eps = 1 ∨ eps = -1) → ∀ v : ℕ, 3 ∣ v →
    ¬ ∃ (w k : ℕ), Odd w ∧ 1 ≤ k ∧ 3 * (w : ℤ) = 2 ^ k * (v : ℤ) - eps

/-- **(c) The −1 root relation** `1 → 1` (m = 1): a closed chain with
offset `log₂3 − 1`. -/
def negRootRelation : Prop :=
  IsBackwardChain (-1) ![1, 1] ![1] ∧
    (![1, 1] : Fin 2 → ℕ) (Fin.last 1) = (![1, 1] : Fin 2 → ℕ) 0 ∧
    chainOffsetSum (-1) ![1, 1] ![1] = Real.logb 2 3 - 1

/-- **(c) The +1 mirror root relation** `1 → 1` (m = 2): a closed
chain with offset `log₂3 − 2`. -/
def posRootRelation : Prop :=
  IsBackwardChain 1 ![1, 1] ![2] ∧
    (![1, 1] : Fin 2 → ℕ) (Fin.last 1) = (![1, 1] : Fin 2 → ℕ) 0 ∧
    chainOffsetSum 1 ![1, 1] ![2] = Real.logb 2 3 - 2

/-- **(c) The non-root closed −1 relation** `5 → 7 → 5` (m = 2, 1):
closed, product exactly `9/8`, offset sum `2·log₂3 − 3`. -/
def fiveSevenRelation : Prop :=
  IsBackwardChain (-1) ![5, 7, 5] ![2, 1] ∧
    (![5, 7, 5] : Fin 3 → ℕ) (Fin.last 2) = (![5, 7, 5] : Fin 3 → ℕ) 0 ∧
    chainProd (-1) ![5, 7, 5] ![2, 1] = 9 / 8 ∧
    chainOffsetSum (-1) ![5, 7, 5] ![2, 1] = 2 * Real.logb 2 3 - 3

/-- **(c) The −1 17-cycle** (odd members 17, 91, 61, 41, 55, 37, 25;
heights 4, 1, 1, 2, 1, 1, 1): closed, product exactly `2187/2048`,
offset sum `7·log₂3 − 11`. -/
def seventeenCycleRelation : Prop :=
  IsBackwardChain (-1) ![17, 91, 61, 41, 55, 37, 25, 17] ![4, 1, 1, 2, 1, 1, 1] ∧
    (![17, 91, 61, 41, 55, 37, 25, 17] : Fin 8 → ℕ) (Fin.last 7) =
      (![17, 91, 61, 41, 55, 37, 25, 17] : Fin 8 → ℕ) 0 ∧
    chainProd (-1) ![17, 91, 61, 41, 55, 37, 25, 17] ![4, 1, 1, 2, 1, 1, 1] =
      2187 / 2048 ∧
    chainOffsetSum (-1) ![17, 91, 61, 41, 55, 37, 25, 17] ![4, 1, 1, 2, 1, 1, 1] =
      7 * Real.logb 2 3 - 11

/-- **(c) Lattice values do not separate closed relations from
tails**: the −1 tail `1 → 3` (m = 3) is a NON-closed chain whose
product is also exactly `9/8` -- the same lattice value as the
closed `5 → 7 → 5` relation. -/
def tailProductCollision : Prop :=
  IsBackwardChain (-1) ![1, 3] ![3] ∧
    (![1, 3] : Fin 2 → ℕ) (Fin.last 1) ≠ (![1, 3] : Fin 2 → ℕ) 0 ∧
    chainProd (-1) ![1, 3] ![3] = 9 / 8

/-- **(c) Explicit −1 relations**, assembled: both roots, the two
non-root closed relations with their exact value pins, and the
tail/closed lattice-value collision. -/
def explicitRelations : Prop :=
  negRootRelation ∧ posRootRelation ∧ fiveSevenRelation ∧
    seventeenCycleRelation ∧ tailProductCollision

/-- **(d) The +1 side**: a non-root CLOSED on-lattice relation in the
`eps = +1` family exists iff the 3n+1 odd map (the frozen core's
`syracuse`) has a nontrivial cycle -- an odd `x > 1` with
`syracuse^[p] x = x` for some `p ≥ 1`. The part proves the
EQUIVALENCE, never either side of it. -/
def syracuseEquivalence : Prop :=
  (∃ (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ),
      1 ≤ L ∧ IsBackwardChain 1 u m ∧ u (Fin.last L) = u 0 ∧ u 0 ≠ 1 ∧
        OnLattice (chainOffsetSum 1 u m)) ↔
    ∃ x : ℕ, Odd x ∧ 1 < x ∧ ∃ p : ℕ, 1 ≤ p ∧ syracuse^[p] x = x

/-- **3-power tails exist on both signs** (the card's closing
sentence): each sign family contains a backward chain ending at
`u_{L+1} = 3^a·u_1` with `a ≥ 1`. -/
def threePowerTailsBothSigns : Prop :=
  (∃ (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ),
      IsBackwardChain 1 u m ∧ ∃ a : ℕ, 1 ≤ a ∧ u (Fin.last L) = 3 ^ a * u 0) ∧
  (∃ (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ),
      IsBackwardChain (-1) u m ∧ ∃ a : ℕ, 1 ≤ a ∧ u (Fin.last L) = 3 ^ a * u 0)

/-- **L153 (offset sum telescope)**: the telescoping identity (a),
the 2-3 lattice dichotomy with its fertile/tail split and the
sterile-endpoint fact (b), the explicit −1 relations with their exact
value pins (c), the +1-side equivalence with nontrivial Syracuse
cycles (d), and the existence of 3-power tails on both signs. -/
def statement : Prop :=
  telescoping ∧ latticeDichotomy ∧ sterileEndpoint ∧
    explicitRelations ∧ syracuseEquivalence ∧ threePowerTailsBothSigns

end L153

end Collatz
