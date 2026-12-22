import Collatz.Paper.Common
import Collatz.Paper.Comparisons
import Collatz.Paper.Parity

/-!
# Joint frequencies of digits and parities

These definitions state Theorem L without proofs. Both rows start at
position zero. The shortcut map acts on signed integers.
-/

namespace Collatz.Paper.Digits

open Filter MeasureTheory Topology

/-- The letters of a binary word in their given order, with one encoded by `true`. -/
def letters {n : ℕ} (w : Parity.Word n) : List Bool :=
  List.ofFn fun i : Fin n => decide (w i = 1)

/-- Joint frequency in two rows of length `n`, including all complete overlapping blocks. -/
noncomputable def frequency (n : ℕ) (R W : List Bool) {ℓ : ℕ} (u v : Parity.Word ℓ) : ℝ :=
  prob (Finset.range (n + 1 - ℓ)) fun i =>
    (R.drop i).take ℓ = letters u ∧ (W.drop i).take ℓ = letters v

/-- A decoder takes the length and the sampled word to a starting integer. -/
abbrev Decoder := (n : ℕ) → Parity.Word n → ℕ

/-- The decoder selects the unique representative below `2^n` with first row `w`. -/
def IsDecoder (R : ℕ → ℕ → List Bool) (X : Decoder) : Prop :=
  ∀ (n : ℕ) (w : Parity.Word n) (x : ℕ),
    X n w = x ↔ x < 2 ^ n ∧ R n x = letters w

/-- Probability that a sample begins with `w`. -/
noncomputable def cylinderMass (ν : Measure (ℕ → Fin 2)) {n : ℕ} (w : Parity.Word n) : ℝ :=
  ν.real {b | ∀ i : Fin n, b i.val = w i}

/-- Shannon entropy of the first `n` letters in bits, with `0 log₂ 0 = 0`. -/
noncomputable def blockEntropy (ν : Measure (ℕ → Fin 2)) (n : ℕ) : ℝ :=
  ∑ w : Parity.Word n, -cylinderMass ν w * log2 (cylinderMass ν w)

/-- The left shift preserves the probability law and is ergodic. The entropy rate is positive. -/
def IsSource (ν : Measure (ℕ → Fin 2)) : Prop :=
  IsProbabilityMeasure ν ∧ Ergodic (fun (b : ℕ → Fin 2) (i : ℕ) => b (i + 1)) ν ∧
    ∃ h : ℝ, 0 < h ∧
      Tendsto (fun k : ℕ => blockEntropy ν (k + 1) / ((k : ℝ) + 1)) atTop (𝓝 h)

/-- L(1). Fix the coefficients and the sampled row before drawing one infinite record.
Its prefixes give the first row at every length. -/
def JointDigits : Prop :=
  ∀ c m : ℕ → ℤ, (∀ n : ℕ, Odd (m n)) → ∀ digitsFirst : Bool,
    let rows (n x : ℕ) : List Bool × List Bool :=
      let A := (List.range n).map fun i => x.testBit i
      let E := Comparisons.parityWord Comparisons.shortcut (c n + m n * (x : ℤ)) n
      if digitsFirst then (A, E) else (E, A)
    ∃ X : Decoder, IsDecoder (fun n x => (rows n x).1) X ∧
      ∀ ν : Measure (ℕ → Fin 2), IsSource ν →
        ∀ᵐ b ∂ν, ∀ (ℓ : ℕ) (u v : Parity.Word ℓ),
          Tendsto (fun k : ℕ =>
            let n := ℓ + k
            let x := X n (fun i : Fin n => b i.val)
            let (R, W) := rows n x
            frequency n R W u v) atTop (𝓝 (cylinderMass ν u * (1 / 2 : ℝ) ^ ℓ))

/-- The mass of each word of `n` independent bits with probability `p` of one. -/
noncomputable def bernoulliLaw (n : ℕ) (p : ℝ) : Law (Parity.Word n) :=
  fun w =>
    let j := (letters w).count true
    p ^ j * (1 - p) ^ (n - j)

/-- L(2). One exponential bound for all lengths, reflections and biases in the interval.
The exceptional event is the union over all pairs of test words. -/
def Reflection : Prop :=
  let E (n : ℕ) (x : ℤ) := Comparisons.parityWord Comparisons.shortcut x n
  ∃ X : Decoder, IsDecoder (fun n x => E n (x : ℤ)) X ∧
    ∀ ℓ : ℕ, 1 ≤ ℓ → ∀ ε lo hi : ℝ, 0 < ε → 0 < lo → lo ≤ hi → hi < 1 →
      ∃ C c : ℝ, 0 < C ∧ 0 < c ∧
        ∀ (n : ℕ) (a : ℤ) (p : ℝ), ℓ ≤ n → p ∈ Set.Icc lo hi →
          let bad : Set (Parity.Word n) := {w |
            let x := X n w
            ∃ u v : Parity.Word ℓ,
              |frequency n (letters w) (E n (a - (x : ℤ))) u v -
                bernoulliLaw ℓ p u * (1 / 2 : ℝ) ^ ℓ| > ε}
          IsLaw (bernoulliLaw n p) ∧
            mass (bernoulliLaw n p) bad ≤ C * Real.exp (-c * n)

end Collatz.Paper.Digits
