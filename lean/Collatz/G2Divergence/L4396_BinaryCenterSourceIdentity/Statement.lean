/-
Collatz/G2Divergence/L4396_BinaryCenterSourceIdentity/Statement.lean -- the
statement of claim L4396 (two-sided binary minima retain the full prefix
source price).

Wiki claim: wiki/theory/g2_divergence/L4396_binary_center_source_identity.
Statement field: Put P=243, Q=128, lambda=P/Q and D=115. On positive integers
y=107 modulo 115, define the partial increasing map
F(128a+s)=243a+s for s in {0,1}. Let a_L be the least such
integer admitting L future iterates. Let mu_n be the least such
integer admitting n past and n future iterates. These minima
exist and satisfy mu_n=F^n(a_(2n)) and
a_(2n)-1<mu_n/lambda^n<=a_(2n).
Exclusion of an infinite positive integer 23/32 shortcut macro
tape is equivalent to a_L tending to infinity, and to
mu_n/lambda^n tending to infinity. The two-sided restrictions
are the full 2n-letter prefix expressed at its middle, not
an additional independent precision input.

Rendering notes:

* `P`, `Q`, `D` are the numerals 243, 128, 115 and `lam = P/Q` in `ℝ`.
  `F` is the total function `y ↦ P * (y / Q) + y % Q` on `ℕ`; on
  `y = 128a + s` with `s ∈ {0,1}` it is `243a + s`. Its domain
  (`InDom`) is the set of positive `y ≡ 107 (mod 115)` with
  `y % 128 < 2`, so `F` is partial exactly as in the prose; values of
  `F` outside `InDom` are never used.
* "Positive integers y = 107 modulo 115" is `InClass`.
* "Admitting L future iterates" (`Fut L y`) is: `y` is in the class and
  `y, F y, ..., F^(L-1) y` all lie in the domain, so that `F^L y` is
  defined. "Admitting n past iterates" (`Past n y`) is: some `x` has
  `x, ..., F^(n-1) x` in the domain and `F^n x = y`; the inverse branch
  is unique, so this is the same as the prose's n legal predecessors.
  `Center n y` is `Fut n y` together with `Past n y`.
* The minima are rendered by `IsLeast` of the sets of such `y`; the claim
  that they exist is the existential over `a, mu`.
* `a_(2n)-1 < mu_n/lambda^n <= a_(2n)` is stated in `ℝ`.
* "Infinite positive integer 23/32 shortcut macro tape" is `IsMacroTape x`:
  `x : ℕ → ℕ` is a positive trajectory of the corpus shortcut map
  `collatzT`, whose parity word, cut into blocks of seven letters from time
  0, reads `1101110` or `1110110` in each block (the depth pairs (2,3) and
  (3,2), each block a macro of multiplier 3^5/2^7 = P/Q). "Exclusion" is
  `¬ ∃ x, IsMacroTape x`.
* "Tending to infinity" is `Filter.Tendsto _ atTop atTop` (on `ℕ`-valued
  `a` and `ℝ`-valued `mu n / lam ^ n`). The two equivalences are stated as
  two `↔`, which together give the three-way equivalence.
* The last sentence ("the two-sided restrictions are the full 2n-letter
  prefix expressed at its middle") is the commentary on the identity
  `mu n = F^[n] (a (2 * n))`, already a clause above; it adds no clause.
-/
import Collatz.Core
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace Collatz.L4396

open Filter

/-- `P = 243`. -/
def P : ℕ := 243

/-- `Q = 128`. -/
def Q : ℕ := 128

/-- `D = 115`. -/
def D : ℕ := 115

/-- `lambda = P / Q`. -/
noncomputable def lam : ℝ := (P : ℝ) / (Q : ℝ)

/-- The map `F(128a + s) = 243a + s`, as a total function on `ℕ`. -/
def F (y : ℕ) : ℕ := P * (y / Q) + y % Q

/-- Positive integers `y = 107 (mod 115)`. -/
def InClass (y : ℕ) : Prop := 0 < y ∧ y % D = 107

/-- The domain of the partial map `F`: the class with `y = 128a + s`,
`s ∈ {0, 1}`. -/
def InDom (y : ℕ) : Prop := InClass y ∧ y % Q < 2

/-- `y` admits `L` future iterates. -/
def Fut (L y : ℕ) : Prop := InClass y ∧ ∀ i < L, InDom (F^[i] y)

/-- `y` admits `n` past iterates. -/
def Past (n y : ℕ) : Prop := ∃ x, (∀ i < n, InDom (F^[i] x)) ∧ F^[n] x = y

/-- `y` admits `n` past and `n` future iterates. -/
def Center (n y : ℕ) : Prop := Fut n y ∧ Past n y

/-- An infinite positive integer 23/32 shortcut macro tape: a positive
trajectory of the shortcut map whose parity word is a concatenation of
the blocks `1101110` and `1110110`. -/
def IsMacroTape (x : ℕ → ℕ) : Prop :=
  (∀ j, 0 < x j) ∧ (∀ j, x (j + 1) = collatzT (x j)) ∧
    ∀ k, (List.range 7).map (fun i => x (7 * k + i) % 2) = [1, 1, 0, 1, 1, 1, 0] ∨
      (List.range 7).map (fun i => x (7 * k + i) % 2) = [1, 1, 1, 0, 1, 1, 0]

/-- The statement of claim L4396. -/
def statement : Prop :=
  ∃ a mu : ℕ → ℕ,
    (∀ L, IsLeast {y | Fut L y} (a L)) ∧
    (∀ n, IsLeast {y | Center n y} (mu n)) ∧
    (∀ n, mu n = F^[n] (a (2 * n)) ∧
      (a (2 * n) : ℝ) - 1 < (mu n : ℝ) / lam ^ n ∧
      (mu n : ℝ) / lam ^ n ≤ a (2 * n)) ∧
    ((¬ ∃ x, IsMacroTape x) ↔ Tendsto a atTop atTop) ∧
    (Tendsto a atTop atTop ↔ Tendsto (fun n => (mu n : ℝ) / lam ^ n) atTop atTop)

end Collatz.L4396
