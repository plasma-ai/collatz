import Collatz.Paper.Common

/-!
# Parity words longer than the input

These definitions state Theorem E. They contain no formal proofs.
All times count shortcut steps. In each uniform estimate the threshold
precedes the quantifiers over the varying parameters.
-/

namespace Collatz.Paper.Parity

open Filter

/-- A binary word with positions numbered from zero. -/
abbrev Word (n : ℕ) := Fin n → Fin 2

/-- The prefix counts `J j` meet the barrier of slope `α` through time `n`. -/
def Ballot (α : ℝ) (n : ℕ) (J : ℕ → ℕ) : Prop :=
  ∀ j : ℕ, 1 ≤ j → j ≤ n → α * j ≤ (J j : ℝ)

open scoped Classical in
/-- The fair ballot probability at the critical slope, including `q 0 = 1`. -/
noncomputable def q (n : ℕ) : ℝ :=
  let words := (Finset.univ : Finset (Word n)).filter fun w =>
    Ballot lam n fun j => ∑ i : Fin n, if i.val < j then (w i).val else 0
  (words.card : ℝ) / (2 : ℝ) ^ n

/-- Weak survival means the first strict descent is after `n` or never occurs.
Strict survival also excludes returns to the starting value through `n`. -/
def Survives (strict : Bool) (n x : ℕ) : Prop :=
  ∀ j : ℕ, 1 ≤ j → j ≤ n →
    if strict then x < collatzT^[j] x else x ≤ collatzT^[j] x

/-- Positive starts through the real endpoint `X` that survive `n` steps. -/
noncomputable def survivors (strict : Bool) (X : ℝ) (n : ℕ) : ℕ :=
  count (starts X) (Survives strict n)

/-- E(1). One extension works for every error exponent and both size tests. -/
def StoppingTimes : Prop :=
  ∃ b : ℝ, 0 < b ∧ ∀ A : ℝ, 0 < A → ∃ C : ℝ, 0 < C ∧
    ∀ᶠ X : ℝ in atTop, ∀ n : ℕ, (n : ℝ) ≤ (1 + b) * log2 X → ∀ strict : Bool,
      |(survivors strict X n : ℝ) / X - q n| ≤ q n * C * (log2 X) ^ (-A)

/-- E(2). Uniform logarithmic counts for both size tests. -/
def Rates : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ᶠ X : ℝ in atTop,
    ∀ n : ℕ, (n : ℝ) ≤ (142 / 95 : ℝ) * log2 X → ∀ strict : Bool,
      let N := survivors strict X n
      0 < N ∧ |log2 N - (log2 X - eta * n)| ≤ ε * log2 X

/-- E(2). Upper bound on the number of starts that never descend. -/
def InfiniteStopping : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ᶠ X : ℝ in atTop,
    (count (starts X) (fun x => stoppingTimeSet x = ∅) : ℝ) ≤
      X ^ (1 - (142 / 95 : ℝ) * eta + ε)

open scoped Classical in
/-- The starts in the progression satisfying the conditioning event `p`.
The progression has distinct terms and is consecutive when `K = 0`. -/
noncomputable def slice (x₀ K m : ℕ) (p : ℕ → Prop) : Finset ℕ :=
  let S := (Finset.range (2 ^ m)).image fun u => x₀ + 3 ^ K * u
  S.filter p

/-- The next `ℓ` parities after the first `m` steps spell `w`. -/
def Follows (m : ℕ) {ℓ : ℕ} (w : Word ℓ) (x : ℕ) : Prop :=
  ∀ i : Fin ℓ, parityVec (collatzT^[m] x) i.val = (w i).val

/-- E(3)(a). Ballot conditioning at the least permitted terminal count.
One extension works for every fixed bound `C` for `K / m`. -/
def BallotContinuations : Prop :=
  ∃ b' : ℝ, 0 < b' ∧ ∀ C : ℝ, 0 ≤ C → ∀ A : ℝ, 0 < A → ∃ D : ℝ, 0 < D ∧
    ∀ᶠ m : ℕ in atTop, 1 ≤ m → ∀ x₀ K : ℕ, 1 ≤ x₀ → (K : ℝ) ≤ C * m →
      ∀ α : ℝ, (1 / 2 : ℝ) ≤ α → α ≤ lam →
        let S := slice x₀ K m fun x =>
          Ballot α m (oddSteps x) ∧ oddSteps x m = ⌈α * m⌉₊
        S.Nonempty ∧ ∀ ℓ : ℕ, (ℓ : ℝ) ≤ b' * m → ∀ w : Word ℓ,
          |(2 : ℝ) ^ ℓ * prob S (Follows m w) - 1| ≤ D * (m : ℝ) ^ (-A)

/-- E(3)(b). Every word on each count slice, uniformly for bounded `K`. -/
def CountContinuations : Prop :=
  ∀ K₀ : ℕ, ∀ ε : ℝ, 0 < ε → ∀ᶠ m : ℕ in atTop, 1 ≤ m →
    ∀ x₀ K k : ℕ, 1 ≤ x₀ → K ≤ K₀ → m / 2 ≤ k → k ≤ ⌈lam * m⌉₊ →
      let S := slice x₀ K m fun x => oddSteps x m = k
      S.Nonempty ∧ ∀ ℓ : ℕ, 142 * ℓ ≤ 47 * m → ∀ w : Word ℓ,
        let p := prob S (Follows m w)
        (2 : ℝ) ^ (-(ℓ : ℝ) - ε * m) ≤ p ∧ p ≤ (2 : ℝ) ^ (-(ℓ : ℝ) + ε * m)

/-- E(4). A common time for exponentially many high excursions in each octave. -/
def Excursions : Prop :=
  ∃ c : ℝ, 0 < c ∧ ∃ k : ℕ, 1 ≤ k ∧ ∀ᶠ m : ℕ in atTop,
    let S : Finset ℕ := Finset.Ico (2 ^ m) (2 ^ (m + 1))
    (2 : ℝ) ^ (c * m) ≤
      (count S (fun x => (x : ℝ) ^ (theta + c) < (collatzT^[m + m / k] x : ℝ)) : ℝ)

/-- Theorem E, including the infinite stopping time consequence of E(2). -/
def TheoremE : Prop :=
  StoppingTimes ∧ Rates ∧ InfiniteStopping ∧ BallotContinuations ∧ CountContinuations ∧ Excursions

end Collatz.Paper.Parity
