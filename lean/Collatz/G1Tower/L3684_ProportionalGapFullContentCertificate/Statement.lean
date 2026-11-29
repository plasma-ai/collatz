/-
Collatz/G1Tower/L3684_ProportionalGapFullContentCertificate/Statement.lean --
the statement of claim L3684 (proportional-gap full-content certificate).

Wiki claim: wiki/theory/g1_tower/L3684_proportional_gap_full_content_certificate.
Statement field: For an actual nonzero source form Q_U=c1 x-c0 with v2(Q_U(rho))>=K, v3(c1)>=e and real slope error at most kappa||u||_1, let C be the odd part of gcd(c1,c0), with vp(0)=infinity. Either v3(c0)<e or the real guard |c1|>kappa||u||_1 at eta=1 (2kappa at eta=-1) excludes positive integer roots. Every positive integer M realizing the fixed tape then satisfies log2 M>=K-log2((|c1|+|c0|)/C), with C>=3^min(v3(c0),e). Further common two-content decreases value and height equally.

Rendering notes:

* "An actual source form" is a form of L3667's source at `a = 3` (the setting of
  L3682's real slope): `η : ℤ` with `η = 1 ∨ η = -1`, `h ≥ 1`, an input `x ∈ Sh 3 h`
  (`Collatz.L3667`) and integers `c1`, `c0` with `IsForm 3 η h x (c1, -c0)`, i.e.
  `Q_U(x) = c1 x - c0`. "Nonzero" is `c1 ≠ 0 ∨ c0 ≠ 0`. `ρ` is L3650's bank
  `Collatz.L3650.rho 3 η`, `ρ_∞` is L3682's real sum `rhoInf 3 η`, and `‖u‖_1` is
  `oneNorm x`. `K : ℤ`, `e : ℕ` and `κ : ℝ` are arbitrary.
* The hypotheses are `v2(Q_U(ρ)) ≥ K`, read as `‖c1 ρ - c0‖ ≤ 2^(-K)` in `ℚ_[2]` (this
  includes the value zero), `v3(c1) ≥ e` and the real slope error
  `|c0 - c1 ρ_∞| ≤ κ ‖u‖_1`. `vp` is the valuation in `ℕ∞` with `vp(0) = ∞`.
* `C` is the odd part of `gcd(c1, c0)` (`oddContent`), the gcd divided by its largest
  power of two.
* The real guard (`guard`) is `κ ‖u‖_1 < |c1|` when `η = 1` and `2 κ ‖u‖_1 < |c1|`
  when `η = -1`. "Either `v3(c0) < e` or the guard excludes positive integer roots" is
  stated as both implications: each of `v3(c0) < e` and the guard gives
  `c1 M - c0 ≠ 0` for every integer `M > 0`.
* "Every positive integer `M` realizing the fixed tape" is L3650's realization at
  `a = 3`: `M : ℤ`, `0 < M` and every reset `y_i(M)` (`resetY ℚ 3 η M`) an integer. The
  bound is asserted under the exclusion (`v3(c0) < e` or the guard), which the word
  "then" refers to and without which `Q_U(M) = 0` is not ruled out. The bound reads
  `K - log2((|c1| + |c0|)/C) ≤ log2 M`, with `C` cast to `ℝ`.
* "`C ≥ 3^min(v3(c0), e)`" is `3 ^ (min (vp 3 c0) e).toNat ≤ oddContent c1 c0`, the
  minimum being finite since `e` is; it holds without the exclusion.
* "Further common two-content decreases value and height equally" is: for every `j`
  with `2^j ∣ c1` and `2^j ∣ c0`, the form `(c1/2^j) x - c0/2^j` has dyadic value at
  least `K - j` (`‖(c1/2^j) ρ - c0/2^j‖ ≤ 2^(-(K - j))`) and its height
  `log2(|c1/2^j| + |c0/2^j|)` is that of `Q_U` minus `j`.
-/
import Mathlib
import Collatz.G1Tower.L3650_ProportionalGapNormalization.Statement
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.Statement
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Statement

namespace Collatz.L3684

open Collatz.L3667 Collatz.L3682

/-- The `p`-adic valuation in `ℕ∞`, with `vp(0) = ∞`. -/
noncomputable def vp (p : ℕ) (n : ℤ) : ℕ∞ :=
  if n = 0 then ⊤ else (padicValInt p n : ℕ∞)

/-- The odd part of `gcd(c1, c0)`. -/
def oddContent (c1 c0 : ℤ) : ℕ :=
  Int.gcd c1 c0 / 2 ^ padicValNat 2 (Int.gcd c1 c0)

/-- The real guard: `κ ‖u‖_1 < |c1|` at `η = 1`, `2 κ ‖u‖_1 < |c1|` at `η = -1`. -/
def guard (η : ℤ) (κ n : ℝ) (c1 : ℤ) : Prop :=
  (η = 1 → κ * n < |(c1 : ℝ)|) ∧ (η = -1 → 2 * κ * n < |(c1 : ℝ)|)

/-- The full claim. -/
def statement : Prop :=
  ∀ η : ℤ, (η = 1 ∨ η = -1) → ∀ h : ℕ, 1 ≤ h → ∀ x ∈ Sh 3 h, ∀ c1 c0 : ℤ,
    IsForm 3 η h x (c1, -c0) → (c1 ≠ 0 ∨ c0 ≠ 0) →
    ∀ (K : ℤ) (e : ℕ) (κ : ℝ),
      ‖(c1 : ℚ_[2]) * Collatz.L3650.rho 3 η - (c0 : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-K) →
      (e : ℕ∞) ≤ vp 3 c1 →
      |(c0 : ℝ) - (c1 : ℝ) * rhoInf 3 η| ≤ κ * oneNorm x →
      ((vp 3 c0 < e → ∀ M : ℤ, 0 < M → c1 * M - c0 ≠ 0) ∧
        (guard η κ (oneNorm x) c1 → ∀ M : ℤ, 0 < M → c1 * M - c0 ≠ 0)) ∧
      ((vp 3 c0 < e ∨ guard η κ (oneNorm x) c1) →
        ∀ M : ℤ, 0 < M → (∀ i : ℕ, ∃ n : ℤ, Collatz.L3650.resetY ℚ 3 η (M : ℚ) i = n) →
          (K : ℝ) - Real.logb 2 ((|(c1 : ℝ)| + |(c0 : ℝ)|) / (oddContent c1 c0 : ℝ)) ≤
            Real.logb 2 (M : ℝ)) ∧
      3 ^ (min (vp 3 c0) (e : ℕ∞)).toNat ≤ oddContent c1 c0 ∧
      (∀ j : ℕ, (2 : ℤ) ^ j ∣ c1 → (2 : ℤ) ^ j ∣ c0 →
        ‖((c1 / 2 ^ j : ℤ) : ℚ_[2]) * Collatz.L3650.rho 3 η - ((c0 / 2 ^ j : ℤ) : ℚ_[2])‖ ≤
          (2 : ℝ) ^ (-(K - j)) ∧
        Real.logb 2 (|((c1 / 2 ^ j : ℤ) : ℝ)| + |((c0 / 2 ^ j : ℤ) : ℝ)|) =
          Real.logb 2 (|(c1 : ℝ)| + |(c0 : ℝ)|) - j)

end Collatz.L3684
