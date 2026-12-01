
/-! ### The second statement: a power saving for the count gives the slope

Statement only. The two `sorry`s below are placeholders: this part exists so
that Lean checks that the statement is well formed, and it is not evidence
for anything. -/

namespace Reduction

open Collatz

/-- The accelerated map on odd numbers: `S(y) = (3y + 1) / 2^{v₂(3y + 1)}`. -/
def syr (y : ℕ) : ℕ := (3 * y + 1) / 2 ^ padicValNat 2 (3 * y + 1)

/-- `e_i = v₂(3 y_i + 1)`, where `y_i = S^i(y)` is the `i`-th odd term of the orbit of an odd
`y`. -/
def expo (y i : ℕ) : ℕ := padicValNat 2 (3 * syr^[i] y + 1)

/-- `G_i`: the number of `k < i` with `e_k > 1`, that is, of gaps after the first `i` odd
terms. -/
noncomputable def gapCount (y i : ℕ) : ℕ :=
  Set.ncard {k : ℕ | k < i ∧ 1 < expo y k}

/-- `τ_q = 1 + ∑_{k < q - 1} e_k`: the time just after the `q`-th odd term is consumed. -/
def consumedTime (y q : ℕ) : ℕ := 1 + ∑ k ∈ Finset.range (q - 1), expo y k

/-- The bit length `b(y) = ⌊log₂ y⌋ + 1` of a positive integer. -/
def bitLength (y : ℕ) : ℕ := Nat.log 2 y + 1

/-- The odd start `y` is counted at the parameters `(A, L)`: for some `q` with
`L b(y) ≤ q ≤ L (b(y) + 1)`, the first `q` odd terms are consumed before any repeat, and every
suffix of them has more odd terms than `A` times its number of gaps. -/
def IsCounted (A : ℝ) (L y : ℕ) : Prop :=
  Odd y ∧ ∃ q : ℕ, L * bitLength y ≤ q ∧ q ≤ L * (bitLength y + 1) ∧
    NoRepeatBefore y (consumedTime y q) ∧
    ∀ i : ℕ, i < q → A * ((gapCount y (q - 1) : ℝ) - (gapCount y i : ℝ)) < (q : ℝ) - (i : ℝ)

/-- `E_{A,L}(H)`: the number of counted odd starts below `2^H`. -/
noncomputable def exceptionalCount (A : ℝ) (L H : ℕ) : ℕ :=
  Set.ncard {y : ℕ | y < 2 ^ H ∧ IsCounted A L y}

/-- A power saving for the count: `E_{A,L}(H) ≤ C 2^{(1 - δ) H}` for some `δ > 0` and `C`, at
every `H`. -/
def PowerSaving (A : ℝ) (L : ℕ) : Prop :=
  ∃ δ : ℝ, 0 < δ ∧ ∃ C : ℝ, ∀ H : ℕ,
    (exceptionalCount A L H : ℝ) ≤ C * (2 : ℝ) ^ ((1 - δ) * (H : ℝ))

/-- `κ = 1 / (2 - log₂ 3)`. -/
noncomputable def kappa : ℝ := 1 / (2 - Real.logb 2 3)

/-- The critical slope `a_c(A, L) = A (L - κ) / (L - κ - κ (A/2 - 1)₊)`. -/
noncomputable def criticalSlope (A : ℝ) (L : ℕ) : ℝ :=
  A * ((L : ℝ) - kappa) / ((L : ℝ) - kappa - kappa * max (A / 2 - 1) 0)

/-- Clause (b): a power saving for the count makes every slope above the critical one
admissible. -/
theorem admissible_of_powerSaving {A : ℝ} {L : ℕ} (hA1 : 1 < A) (hA2 : A < 7 / 3) (hL : 3 ≤ L)
    (h : PowerSaving A L) {a : ℝ} (ha : criticalSlope A L < a) : Admissible a := by
  sorry

/-- The goal of the side project: a power saving for `E_{9/4,32}` gives L527. -/
theorem l527_of_powerSaving (h : PowerSaving (9 / 4) 32) : L527.statement := by
  sorry

end Reduction

#check @Reduction.admissible_of_powerSaving
#check @Reduction.l527_of_powerSaving
