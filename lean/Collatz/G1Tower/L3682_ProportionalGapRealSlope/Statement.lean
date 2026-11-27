/-
Collatz/G1Tower/L3682_ProportionalGapRealSlope/Statement.lean -- the
statement of claim L3682 (proportional-gap real slope).

Wiki claim: wiki/theory/g1_tower/L3682_proportional_gap_real_slope.
Statement field: For the canonical source, let rho_infinity be the coefficientwise
real reset sum and write Q_U=c1 x-c0 for U in S_h with sixty-coordinate one-norm
||u||_1. At a=3, |c0-c1 rho_infinity|<=D nu_h ||u||_1, where
nu_h=(4/3^10)(1+(3/2)^10)(9/4)^(2h)(821/1000)^(5h(h+1)/2)(234/1000)^(3h+3)/(1-234/1000).
For every odd a>=3 the real bank has sign -eta and
15/a^10<=|rho_infinity|<(5/2)15/a^10<1/2. Thus for eta=1, |c1|>D nu_h ||u||_1
excludes every positive integer root; for eta=-1, |c1|>2D nu_h ||u||_1 suffices.
The unrounded bound has log2(nu_h)<=-(5/2)(log2(3)-13/10)h^2+O(h). No real value is
identified with the dyadic bank. If A_U=0 and C_U!=0 in the field, the product
formula also gives log2||u||_1>=(5/2)log2(a)h^2-O_a(h).

Rendering notes:

* "The canonical source" is L3667's source: `F = ℚ(t)`, `ℓ = 2`, `m = 4h + 4`
  (`Collatz.L3667.mm`), the inputs `U` of `Collatz.L3667.uPoly` with sixty integer
  coordinates `x : Fin 3 × Fin 20 → ℤ`, the lattice `S_h` is `Sh a h`, and
  `A_U`, `C_U`, `D`, `Q_U` are `AU`, `CU`, `DD` and the form `IsForm`
  (`Q_U(x) = c.1 x + c.2` with `c.1 = D π(A_U)`, `c.2 = -D π(C_U)`). With
  `Q_U = c1 x - c0` this reads `c1 = c.1` and `c0 = -c.2`.
* `rho_infinity` is `rhoInf a η`: the real value of the reset series of
  L3650's bank, `-η 2^(-10) ∑_(i≥0) (2^(g_i) - 1) 2^(G_i) q^(-S_(i+1))`
  with `q = a/2` real (`bankTermR`, `Collatz.L3650.qRatio ℝ a`); its
  summands are real numbers, so this is the coefficientwise real value of the
  reset sum. The first part is asserted at `a = 3`, for every `η = ±1`,
  `h ≥ 1`, `x ∈ S_h` and every form `c` of `x`.
* `||u||_1` is `oneNorm x`, the sum of the absolute values of the sixty
  integer coordinates of `U`. `nu_h` is `nuH h`, with `5h(h+1)/2` the exact
  natural number `5 * (h * (h + 1) / 2)` (`h(h+1)` is even).
* The second part asserts, for every odd `a ≥ 3` and `η = ±1`, the
  summability of the bank series and: `η ρ_∞ < 0` (the sign is `-η`),
  `15/a^10 ≤ |ρ_∞|`, `|ρ_∞| < (5/2)(15/a^10)` and `(5/2)(15/a^10) < 1/2`.
* "`|c1| > D nu_h ||u||_1` excludes every positive integer root" is read, at
  `a = 3` and for every form `c` of `x ∈ S_h`, as `c.1 M + c.2 ≠ 0` for every
  integer `M > 0` (`Q_U(M) ≠ 0`); the `η = 1` hypothesis is
  `D nu_h ||u||_1 < |c.1|`, the `η = -1` hypothesis is
  `2 D nu_h ||u||_1 < |c.1|`.
* "The unrounded bound": `nuExact h` is `nu_h` with the exact moduli of `r` and
  `z_1` at `a = 3` in place of `821/1000` and `234/1000`:
  `|r| = 2^(13/10)/3` and `|z_1| = (3/2) 2^(295/20)/3^11` (real powers), and the
  claim is `log2(nuExact h) ≤ -(5/2)(log2 3 - 13/10) h^2 + C h` for an
  absolute constant `C` and all `h ≥ 1`.
* "No real value is identified with the dyadic bank" is a scope remark and
  is not stated.
* The product-formula part is read for every odd `a ≥ 3`: there is a constant
  `C` (depending on `a`, uniform in `η = ±1`, `h ≥ 1` and the input) such that
  every input `x : Fin 3 × Fin 20 → ℤ` with `A_U = 0` and `C_U ≠ 0` in the field
  `ℚ(t)` satisfies `(5/2) log2(a) h^2 - C h ≤ log2 ||u||_1`. Any such `x` lies in
  `S_h`; the sixty coordinates are the input `U` of degree at most two.
-/
import Mathlib
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.Statement

namespace Collatz.L3682

open Collatz.L3663 Collatz.L3667 Collatz.L3650

/-- The real bank summand `(2^(g_i) - 1) 2^(G_i) q^(-S_(i+1))` with `q = a/2`. -/
noncomputable def bankTermR (a : ℕ) (i : ℕ) : ℝ :=
  ((2 : ℝ) ^ gStep i - 1) * 2 ^ clockG i * (qRatio ℝ a ^ clockS (i + 1))⁻¹

/-- The real reset sum `rho_infinity = -η 2^(-10) ∑_(i≥0) (2^(g_i) - 1) 2^(G_i) q^(-S_(i+1))`. -/
noncomputable def rhoInf (a : ℕ) (η : ℤ) : ℝ :=
  -(η : ℝ) * ((2 : ℝ) ^ 10)⁻¹ * ∑' i, bankTermR a i

/-- The sixty-coordinate one-norm `||u||_1`. -/
noncomputable def oneNorm (x : Fin 3 × Fin 20 → ℤ) : ℝ := ∑ p, |(x p : ℝ)|

/-- The rational majorant slope
`nu_h = (4/3^10)(1+(3/2)^10)(9/4)^(2h)(821/1000)^(5h(h+1)/2)(234/1000)^(3h+3)/(1-234/1000)`. -/
noncomputable def nuH (h : ℕ) : ℝ :=
  4 / 3 ^ 10 * (1 + (3 / 2 : ℝ) ^ 10) * (9 / 4 : ℝ) ^ (2 * h) *
    (821 / 1000 : ℝ) ^ (5 * (h * (h + 1) / 2)) * (234 / 1000 : ℝ) ^ (3 * h + 3) /
      (1 - 234 / 1000)

/-- The exact modulus `|r| = 2^(13/10)/3` at `a = 3`. -/
noncomputable def rExact : ℝ := (2 : ℝ) ^ ((13 : ℝ) / 10) / 3

/-- The exact modulus `|z_1| = (3/2) 2^(295/20)/3^11` at `a = 3`. -/
noncomputable def zExact : ℝ := (2 : ℝ) ^ ((295 : ℝ) / 20) / 3 ^ 11 * (3 / 2)

/-- The unrounded majorant slope: `nu_h` with the exact `|r|` and `|z_1|`. -/
noncomputable def nuExact (h : ℕ) : ℝ :=
  4 / 3 ^ 10 * (1 + (3 / 2 : ℝ) ^ 10) * (9 / 4 : ℝ) ^ (2 * h) *
    rExact ^ (5 * (h * (h + 1) / 2)) * zExact ^ (3 * h + 3) / (1 - zExact)

/-- The full claim. -/
def statement : Prop :=
  (∀ η : ℤ, (η = 1 ∨ η = -1) → ∀ h : ℕ, 1 ≤ h → ∀ x ∈ Sh 3 h, ∀ c : ℤ × ℤ,
    IsForm 3 η h x c →
      |(-(c.2 : ℝ)) - (c.1 : ℝ) * rhoInf 3 η| ≤ (DD 3 h : ℝ) * nuH h * oneNorm x) ∧
  (∀ a : ℕ, 3 ≤ a → Odd a → ∀ η : ℤ, (η = 1 ∨ η = -1) →
    Summable (bankTermR a) ∧ (η : ℝ) * rhoInf a η < 0 ∧
      15 / (a : ℝ) ^ 10 ≤ |rhoInf a η| ∧ |rhoInf a η| < 5 / 2 * (15 / (a : ℝ) ^ 10) ∧
      5 / 2 * (15 / (a : ℝ) ^ 10) < 1 / 2) ∧
  (∀ η : ℤ, (η = 1 ∨ η = -1) → ∀ h : ℕ, 1 ≤ h → ∀ x ∈ Sh 3 h, ∀ c : ℤ × ℤ,
    IsForm 3 η h x c →
      (η = 1 → (DD 3 h : ℝ) * nuH h * oneNorm x < |(c.1 : ℝ)| →
        ∀ M : ℤ, 0 < M → c.1 * M + c.2 ≠ 0) ∧
      (η = -1 → 2 * ((DD 3 h : ℝ) * nuH h * oneNorm x) < |(c.1 : ℝ)| →
        ∀ M : ℤ, 0 < M → c.1 * M + c.2 ≠ 0)) ∧
  (∃ C : ℝ, ∀ h : ℕ, 1 ≤ h →
    Real.logb 2 (nuExact h) ≤ -(5 / 2) * (Real.logb 2 3 - 13 / 10) * (h : ℝ) ^ 2 + C * h) ∧
  (∀ a : ℕ, 3 ≤ a → Odd a → ∃ C : ℝ, ∀ η : ℤ, (η = 1 ∨ η = -1) → ∀ h : ℕ, 1 ≤ h →
    ∀ x : Fin 3 × Fin 20 → ℤ, AU a h (mm h) (uPoly x) = 0 → CU a η h (mm h) (uPoly x) ≠ 0 →
      5 / 2 * Real.logb 2 a * (h : ℝ) ^ 2 - C * h ≤ Real.logb 2 (oneNorm x))

end Collatz.L3682
