/-
Collatz/ModelsComputation/L7706_FixedWindowCoboundaryRigidity/Statement.lean
-- the statement of claim L7706 (fixed additive digit windows cannot pay
Collatz descent).

Wiki claim: wiki/theory/models_computation/L7706_fixed_window_coboundary_rigidity.
Statement field: Let b be 2 or 3, k>=1, and W_phi(n) the sum of a real
weight phi over all consecutive length-k windows of the canonical base-b
word of n. Let U={n>=1:3 does not divide n}. If F=W_phi+B on U, B is
uniformly bounded, and F(n)>=F(T(n)) for every n in U greater than one
under the halted shortcut 3x+1 map, then
phi(d_1...d_k)=u(d_1...d_(k-1))-u(d_2...d_k) for some real u on
length-(k-1) words. Thus F is bounded on U and cannot decrease by a fixed
positive amount on every odd edge or on every even edge.

Rendering notes:

* The canonical base-`b` word of `n` is `(Nat.digits b n).reverse` (most
  significant digit first, no leading zeros); a word is a function
  `Fin k → ZMod b`, the digit `d ∈ {0, …, b-1}` being its residue, and
  `phi : (Fin k → ZMod b) → ℝ` is the real weight. `window b k n i` is
  the length-`k` window starting at position `i` (0-indexed from the
  most significant digit), and `windowSum` is `W_phi(n)`: the sum of
  `phi` over the windows `i = 0, …, len(n) - k`; a word shorter than
  `k` has no window and contributes zero (the natural subtraction
  `len + 1 - k` is `0` there).
* `F`, `B : ℕ → ℝ`; "F = W_phi + B on U" is `F n = windowSum b k phi n
  + B n` for `n ∈ units`, "B uniformly bounded" is a real `C` with
  `|B n| ≤ C` for `n ∈ units`. `units` is `U = {n ≥ 1 : 3 ∤ n}`.
* The halted shortcut map is `collatzT` of `Collatz.Core`; "halted"
  is the restriction of the descent hypothesis to `1 < n` (no edge
  leaves `1`). "F(n) ≥ F(T(n))" is `F (collatzT n) ≤ F n`.
* The coboundary conclusion quantifies over every word `d` of length
  `k`; `u` lives on words of length `k - 1` (for `k = 1` the one empty
  word, so the coboundary is zero). `d_1 … d_(k-1)` is `d` restricted to
  positions `0, …, k-2` and `d_2 … d_k` is `d` restricted to positions
  `1, …, k-1`.
* "F is bounded on U" is `∃ M, ∀ n ∈ units, |F n| ≤ M`. "Cannot
  decrease by a fixed positive amount on every odd edge" is the
  negation of: some `δ > 0` with `F n ≥ F (T n) + δ` for every
  `n ∈ units`, `1 < n`, `n` odd; the even-edge clause is the same with
  `n` even.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L7706

/-- The length-`k` window of the canonical base-`b` word of `n` that
starts at position `i` (counted from the most significant digit). -/
def window (b k n i : ℕ) : Fin k → ZMod b :=
  fun j => (((Nat.digits b n).reverse.getD (i + j) 0 : ℕ) : ZMod b)

/-- `W_phi(n)`: the sum of the weight `phi` over all consecutive
length-`k` windows of the canonical base-`b` word of `n`. -/
noncomputable def windowSum (b k : ℕ) (phi : (Fin k → ZMod b) → ℝ) (n : ℕ) : ℝ :=
  ∑ i ∈ Finset.range ((Nat.digits b n).length + 1 - k), phi (window b k n i)

/-- `U = {n ≥ 1 : 3 ∤ n}`. -/
def units : Set ℕ := {n | 1 ≤ n ∧ ¬ 3 ∣ n}

/-- The full claim. -/
def statement : Prop :=
  ∀ b : ℕ, (b = 2 ∨ b = 3) → ∀ k : ℕ, 1 ≤ k →
  ∀ phi : (Fin k → ZMod b) → ℝ, ∀ F B : ℕ → ℝ,
    (∀ n ∈ units, F n = windowSum b k phi n + B n) →
    (∃ C : ℝ, ∀ n ∈ units, |B n| ≤ C) →
    (∀ n ∈ units, 1 < n → F (collatzT n) ≤ F n) →
    (∃ u : (Fin (k - 1) → ZMod b) → ℝ, ∀ d : Fin k → ZMod b,
      phi d = u (fun i => d ⟨i.1, by have := i.2; omega⟩) -
        u (fun i => d ⟨i.1 + 1, by have := i.2; omega⟩)) ∧
    (∃ M : ℝ, ∀ n ∈ units, |F n| ≤ M) ∧
    (¬ ∃ δ : ℝ, 0 < δ ∧
      ∀ n ∈ units, 1 < n → n % 2 = 1 → F (collatzT n) + δ ≤ F n) ∧
    (¬ ∃ δ : ℝ, 0 < δ ∧
      ∀ n ∈ units, 1 < n → n % 2 = 0 → F (collatzT n) + δ ≤ F n)

end Collatz.L7706
