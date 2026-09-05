/-
Collatz/G2Divergence/L325_DivcloseEquivalencePackage/Statement.lean
-- statement surface for L325 (DIV-CLOSE equivalence package).

Statement authority:
  collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md

Map and clock conventions: `collatzT` is the positive shortcut map.  Actual
shortcut times use `collatzT^[k] n`; odd points use the resident Syracuse
extraction `oddPointNat n j`.  The four named parts below follow the filed
clause labels (a), (b), (c), (e); label (d) is intentionally absent because
the source statement used it only as cited context.

Rendering disclosures for clause (c): conditions (2) and (3) are boundedness
of the strictly increasing finite coordinates `divcloseP n p` and
`divcloseY n p`; the resident Tendsto bridge pins those renderings to ordinary
finite real limits.  The dyadic `tsum` bracket is asserted under condition
(1), where the real infinite sums have their filed meaning; an unconditional
`ENNReal` bracket is the alternative rendering and is deliberately not taken.
The occupancy is total as `Nat.card`; its filed value is controlled by the
explicit pairwise-distinctness hypothesis.  The filed constant `18/5` is kept,
rather than replaced by a sharper constant.

Rendering disclosure for clause (b): the resident residue and divisibility
lemmas are valid without a positivity premise, a strengthening.  The rigid
part retains `1 ≤ n`, exactly the filed positive-orbit shape.

Rendering disclosures for clause (e): a shifted time `k` is represented by
the tail based at `collatzT^[s₀] n` and elapsed time `k-s₀`.  The word
"below" in the prose bound is rendered by `≤`, the order relation actually
proved for the real-valued bound.  The implication is stated at every base
time `s₀`; the contrapositive is the equivalent base-point form.
-/
import Collatz.G2Divergence.L325_DivcloseEquivalencePackage.Content

namespace Collatz.L325

open scoped BigOperators Topology

/-- Clause (a): unboundedness is exactly divergence to infinity, and every
positive non-eventually-periodic actual shortcut orbit has distinct values. -/
def partA : Prop :=
  (∀ n : ℕ, 1 ≤ n →
      ((∀ B : ℕ, ∃ k : ℕ, B < collatzT^[k] n) ↔ TOrbitDiverges n)) ∧
    ∀ n : ℕ, 1 ≤ n → ¬ divcloseTOrbitEventuallyPeriodic n →
      Function.Injective (fun k : ℕ => collatzT^[k] n)

/-- Clause (b): the exact mod-three residue, the resulting first-point-only
divisibility law, and every positive-index forward window consequence. -/
def partB : Prop :=
  ∀ n : ℕ, 1 ≤ n →
    (∀ j : ℕ, 1 ≤ j →
      ((oddPointNat n j : ℕ) : ZMod 3) =
        (-1 : ZMod 3) ^ oddPointValuation n (j - 1)) ∧
    (∀ j : ℕ, 3 ∣ oddPointNat n j → j = 0) ∧
    ∀ a b j : ℕ, 1 ≤ a → j ∈ Finset.Ico a b →
      ¬ 3 ∣ oddPointNat n j

/-- Clause (c): the five conditions in filed order, together with every
displayed exact comparison/identity.  The final bracket carries condition
(1), as required for real-valued infinite sums. -/
def partC : Prop :=
  ∀ n : ℕ, 1 ≤ n → Function.Injective (oddPointNat n) →
    ((divcloseOddReciprocalSummable n ↔ divcloseProductFinite n) ∧
      (divcloseProductFinite n ↔ divcloseYFinite n) ∧
      (divcloseYFinite n ↔ divcloseRReciprocalSummable n) ∧
      (divcloseRReciprocalSummable n ↔ divcloseOccupancySummable n)) ∧
    (∀ p : ℕ,
      3 * Real.log (divcloseP n p) ≤
          ∑ j ∈ Finset.range p, (oddPointValue n j)⁻¹ ∧
        (∑ j ∈ Finset.range p, (oddPointValue n j)⁻¹) ≤
          (18 / 5 : ℝ) * Real.log (divcloseP n p)) ∧
    (∀ p : ℕ,
      divcloseY n p = oddPointValue n 0 * divcloseP n p) ∧
    (∀ p : ℕ,
      (∑ j ∈ Finset.range p, (divcloseR n j)⁻¹) =
        3 * (divcloseY n p - oddPointValue n 0)) ∧
    (divcloseOddReciprocalSummable n →
      (∑' j, (divcloseOccupancy n j : ℝ) / (2 : ℝ) ^ (j + 1)) <
          ∑' p, (oddPointValue n p)⁻¹ ∧
        (∑' p, (oddPointValue n p)⁻¹) ≤
          ∑' j, divcloseOccupancyWeight n j)

/-- Clause (e): the universal DIV-CLOSE implication, including its filed
finite/distinct/positive/bounded tame-value package, followed by the filed
contrapositive at an arbitrary positive divergent base point. -/
def partE : Prop :=
  (DivCloseReciprocalFloor →
    ∀ n : ℕ, 1 ≤ n → TOrbitDiverges n → ∀ s₀ W : ℕ,
      {k : ℕ |
        s₀ < k ∧
          TClockTame (collatzT^[s₀] n) W (k - s₀)}.Finite ∧
      Function.Injective
        (fun k : {k : ℕ //
            s₀ < k ∧
              TClockTame (collatzT^[s₀] n) W (k - s₀)} =>
          collatzT^[k.1] n) ∧
      ∀ k : ℕ,
        s₀ < k →
        TClockTame (collatzT^[s₀] n) W (k - s₀) →
          1 ≤ collatzT^[k] n ∧
          ((collatzT^[k] n : ℕ) : ℝ) ≤
            ((collatzT^[s₀] n : ℕ) : ℝ) *
              (2 : ℝ) ^ W * divclosePInf (collatzT^[s₀] n)) ∧
    ∀ m : ℕ, 1 ≤ m → TOrbitDiverges m → ∀ W : ℕ,
      {N : ℕ | TClockTame m W N}.Infinite →
        ¬ divcloseOddReciprocalSummable m ∧
          ¬ divcloseOccupancySummable m

/-- **L325 (DIV-CLOSE equivalence package).**  The complete filed clause set,
in filed order; there is deliberately no clause (d). -/
def statement : Prop := partA ∧ partB ∧ partC ∧ partE

end Collatz.L325
