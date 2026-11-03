/-
Collatz/G2Divergence/L438_BlindMainTerm/Statement.lean -- the statement of
claim L438 (blind main term).

Wiki claim: wiki/theory/g2_divergence/zeta/L438_blind_main_term.
Statement field: Work in the shortcut frame: for d in {+1, -1}, T_d(n) = n/2
for n even and (3n + d)/2 for n odd, acting on the 2-adic integers Z_2;
W(y) is the parity itinerary of y (letter t = parity of
T_d^t(y)). For a branch word V in {0,1}^A with k ones let
C(V) = SUM_i v_i 3^{sigma_i} 2^i with sigma_i = #ones of V at
indices > i, and Delta(V) = 2^A - 3^k (odd, hence a 2-adic unit).
Then for every d in {+1, -1}, every y in Z_2, every A >= 1 and
every 0 <= j <= A:
#{ V in {0,1}^A : v2( Delta(V) y - d C(V) ) >= j } = 2^{A-j},
independent of y and of d. [map: shortcut T_d on Z_2; branch
words are parity words]

Rendering notes:

* `Z_2` is `ℤ_[2]`; `d` is an integer with `d = 1 ∨ d = -1`, cast
  into `ℤ_[2]`.
* A branch word `V ∈ {0,1}^A` is `V : Fin A → Bool` with `true` the
  letter 1, so `v_i` is `(V i).toNat`; the index `i` runs over
  `0, …, A-1` (the proof's convention, letter 0 first).
* `k` is `ones V`, the number of indices carrying the letter 1;
  `sigma_i` is `sigma V i`, the number of indices `i' > i` carrying
  the letter 1. `C(V)` is the natural number `wordC V` and `Delta(V)`
  the integer `wordDelta V = 2^A - 3^k`, both cast into `ℤ_[2]`. The
  parenthetical "(odd, hence a 2-adic unit)" is a remark, not a
  clause of the count, and is not stated.
* `v2` is `emultiplicity 2` in `ℤ_[2]`, valued in `ℕ∞`: the 2-adic
  valuation with value `⊤` at `0`, so the word whose fixed point is
  `y` (discrepancy `0`) is counted at every `j`. `v2(...) >= j` is
  `(j : ℕ∞) ≤ v2 (...)`.
* `#{...}` is `Nat.card` of the subtype of `Fin A → Bool`.
* "Independent of y and of d" is carried by the universal
  quantification over `d` and `y` with the fixed right side
  `2^(A - j)`.
* The shortcut map `T_d` and the itinerary `W(y)` frame the claim
  (they are the proof's engine, the halo law) but do not occur in the
  displayed count, so they are not part of `statement`; Proof.lean
  defines them. The trailing bracket is the card's map tag.
-/
import Mathlib.NumberTheory.Padics.PadicIntegers
import Mathlib.RingTheory.Multiplicity
import Mathlib.SetTheory.Cardinal.Finite

namespace Collatz.L438

/-- `k`: the number of ones of the branch word `V`. -/
def ones {A : ℕ} (V : Fin A → Bool) : ℕ :=
  (Finset.univ.filter (fun i => V i = true)).card

/-- `sigma_i`: the number of ones of `V` at indices `> i`. -/
def sigma {A : ℕ} (V : Fin A → Bool) (i : Fin A) : ℕ :=
  (Finset.univ.filter (fun i' => i < i' ∧ V i' = true)).card

/-- `C(V) = SUM_i v_i 3^{sigma_i} 2^i`. -/
def wordC {A : ℕ} (V : Fin A → Bool) : ℕ :=
  ∑ i : Fin A, (V i).toNat * 3 ^ sigma V i * 2 ^ (i : ℕ)

/-- `Delta(V) = 2^A - 3^k`. -/
def wordDelta {A : ℕ} (V : Fin A → Bool) : ℤ :=
  2 ^ A - 3 ^ ones V

/-- The 2-adic valuation on `Z_2`, `⊤` at `0`. -/
noncomputable def v2 (x : ℤ_[2]) : ℕ∞ :=
  emultiplicity (2 : ℤ_[2]) x

/-- The full claim: for both signs `d`, every `y ∈ Z_2`, every
`A ≥ 1` and every `0 ≤ j ≤ A`, exactly `2^(A-j)` branch words of
length `A` have discrepancy `Delta(V) y - d C(V)` of 2-adic valuation
at least `j`. -/
def statement : Prop :=
  ∀ d : ℤ, (d = 1 ∨ d = -1) → ∀ y : ℤ_[2], ∀ A : ℕ, 1 ≤ A → ∀ j : ℕ, j ≤ A →
    Nat.card {V : Fin A → Bool //
      (j : ℕ∞) ≤ v2 ((wordDelta V : ℤ_[2]) * y - (d : ℤ_[2]) * (wordC V : ℤ_[2]))} =
      2 ^ (A - j)

end Collatz.L438
