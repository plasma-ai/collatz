/-
Collatz/G1Tower/L3650_ProportionalGapNormalization/Statement.lean -- the
statement of claim L3650 (proportional-gap normalization).

Wiki claim: wiki/theory/g1_tower/L3650_proportional_gap_normalization.
Statement field: Let a>2 be odd, eta in {1,-1}, d_i=10+i and
g_i=ceil(3(11+i)/10). Set q=a/2, S_i=i(i+19)/2,
G_i=sum_(t<i)g_t and R_i=S_i+G_i. The affine reset sequence
y_0(M)=2^10 M, y_(i+1)=q^d_i 2^(-g_i)y_i+eta(1-2^(-g_i))
has compatible dyadic bank
rho=-eta 2^(-10) sum_(i>=0)(2^g_i-1)2^G_i q^(-S_(i+1)).
A positive integer realizing every reset must have the same original bank M=rho.
With nu=q^10/8 and B the shift m -> m-10, its ten-step source
in y_m=q^(10m+45)2^(-3m-21)y_(m-10)+u_m is annihilated by
F_0(B)=product_(e=0..9)(1-nu^e B)(1-nu^e B/8).
The twenty exponential modes in this scalar source presentation are distinct
and nonzero. No minimality over other presentations is asserted.

Rendering notes:

* `a : ℕ` with `2 < a` and `Odd a`; `η : ℤ` with `η = 1 ∨ η = -1`.
  `d_i` is `dStep`, `g_i` is `gStep` (the ceiling is `Nat.ceil` of the
  rational `3(11+i)/10`), `S_i` is `clockS` (ℕ division; `i(i+19)` is
  even), `G_i` is `clockG`, `R_i` is `clockR`; no assertion uses `R_i`.
* The reset sequence `resetY K a η M i` is defined over any field `K`
  (`q = a/2` is `qRatio K a`, `2^(-g)` is `(2^g)⁻¹`); it is used over
  `ℚ` and over the 2-adic numbers `ℚ_[2]`.
* "Has compatible dyadic bank rho" is read as: the bank series
  `∑_(i≥0) bankTerm a i` is summable in `ℚ_[2]`, `rho` is its value
  scaled by `-η 2^(-10)`, and `rho` is compatible with every reset:
  for every `i`, `y_i(rho) = 2^(d_i) m_i` with `m_i ∈ ℤ_[2]` (the chart
  `y = 2^d m` of the proof, read 2-adically).
* "A positive integer realizing every reset" is read with the weakest
  realization premise the proof uses: `M : ℤ`, `0 < M`, and every
  `y_i(M)` (computed in `ℚ`) is an integer. Any integer orbit
  `y_i = 2^(d_i) m_i` with integral `m_i` satisfies it. The conclusion
  `M = rho` is the equality `(M : ℚ_[2]) = rho a η`.
* The ten-step source is `source a η M m = y_m - h_m y_(m-10)` with
  `h_m = q^(10m+45) (2^(3m+21))⁻¹`, for every rational bank `M`; it is
  a genuine value of the displayed relation for `m ≥ 10`. `B` is the
  shift `(B f)(m) = f(m - 10)` on sequences `ℕ → ℚ` (`shiftB`), and
  `F_0(B)` is `Polynomial.aeval shiftB (F0 a)`. `F_0(B) u` at `m`
  reads `u` at `m, m-10, …, m-200`, so the annihilation is asserted at
  every `m ≥ 210`, where every value read is a genuine source value.
* The twenty modes are `mode a (e, b)` for `e < 10`: `nu^e`
  (`b = false`) and `nu^e/8` (`b = true`), the ratios of the twenty
  factors of `F_0`. "Distinct and nonzero" is `Function.Injective` and
  `≠ 0`. That the modes are those of the source presentation is stated
  as the existence of twenty component sequences, independent of `M`,
  summing to the source at every `m ≥ 10`, each scaling by its mode
  under `m -> m+10` and nowhere zero for `m ≥ 10`. No minimality over
  other presentations is part of `statement`.
-/
import Mathlib

namespace Collatz.L3650

open Polynomial

/-- `d_i = 10 + i`. -/
def dStep (i : ℕ) : ℕ := 10 + i

/-- `g_i = ceil(3(11+i)/10)`. -/
def gStep (i : ℕ) : ℕ := ⌈(3 * (11 + i) : ℚ) / 10⌉₊

/-- `S_i = i(i+19)/2`. -/
def clockS (i : ℕ) : ℕ := i * (i + 19) / 2

/-- `G_i = ∑_(t<i) g_t`. -/
def clockG (i : ℕ) : ℕ := ∑ t ∈ Finset.range i, gStep t

/-- `R_i = S_i + G_i`. -/
def clockR (i : ℕ) : ℕ := clockS i + clockG i

/-- `q = a/2` in a field `K`. -/
def qRatio (K : Type) [Field K] (a : ℕ) : K := (a : K) / 2

/-- The affine reset sequence `y_0(M) = 2^10 M`,
`y_(i+1) = q^(d_i) 2^(-g_i) y_i + η (1 - 2^(-g_i))`, over a field `K`. -/
def resetY (K : Type) [Field K] (a : ℕ) (η : ℤ) (M : K) : ℕ → K
  | 0 => 2 ^ 10 * M
  | i + 1 => qRatio K a ^ dStep i * (2 ^ gStep i)⁻¹ * resetY K a η M i +
      η * (1 - (2 ^ gStep i)⁻¹)

/-- The bank series term `(2^(g_i) - 1) 2^(G_i) q^(-S_(i+1))` in `ℚ_[2]`. -/
noncomputable def bankTerm (a : ℕ) (i : ℕ) : ℚ_[2] :=
  ((2 : ℚ_[2]) ^ gStep i - 1) * 2 ^ clockG i * (qRatio ℚ_[2] a ^ clockS (i + 1))⁻¹

/-- The compatible dyadic bank
`rho = -η 2^(-10) ∑_(i≥0) (2^(g_i) - 1) 2^(G_i) q^(-S_(i+1))`. -/
noncomputable def rho (a : ℕ) (η : ℤ) : ℚ_[2] :=
  -(η : ℚ_[2]) * (2 ^ 10)⁻¹ * ∑' i, bankTerm a i

/-- The ten-step multiplier `h_m = q^(10m+45) 2^(-3m-21)`. -/
def hTen (a : ℕ) (m : ℕ) : ℚ :=
  qRatio ℚ a ^ (10 * m + 45) * (2 ^ (3 * m + 21))⁻¹

/-- The ten-step source `u_m` in `y_m = h_m y_(m-10) + u_m`. -/
def source (a : ℕ) (η : ℤ) (M : ℚ) (m : ℕ) : ℚ :=
  resetY ℚ a η M m - hTen a m * resetY ℚ a η M (m - 10)

/-- `nu = q^10/8`. -/
def nu (a : ℕ) : ℚ := qRatio ℚ a ^ 10 / 8

/-- The shift `B : m -> m - 10` acting on sequences, `(B f)(m) = f(m - 10)`. -/
def shiftB : Module.End ℚ (ℕ → ℚ) := LinearMap.funLeft ℚ ℚ (fun m : ℕ => m - 10)

/-- `F_0(B) = ∏_(e=0..9) (1 - nu^e B)(1 - nu^e B/8)`, as a polynomial in `B`. -/
noncomputable def F0 (a : ℕ) : ℚ[X] :=
  ∏ e ∈ Finset.range 10, (1 - C (nu a ^ e) * X) * (1 - C (nu a ^ e / 8) * X)

/-- The twenty exponential modes: `nu^e` (`false`) and `nu^e/8` (`true`). -/
def mode (a : ℕ) (k : Fin 10 × Bool) : ℚ :=
  if k.2 then nu a ^ (k.1 : ℕ) / 8 else nu a ^ (k.1 : ℕ)

/-- The full claim: the bank series converges in `ℚ_[2]` and `rho`
realizes every reset 2-adically; a positive integer bank realizing
every reset equals `rho`; `F_0(B)` annihilates the ten-step source;
and the twenty modes are distinct, nonzero, and are the modes of a
twenty-term presentation of the source. -/
def statement : Prop :=
  ∀ a : ℕ, 2 < a → Odd a → ∀ η : ℤ, (η = 1 ∨ η = -1) →
    Summable (bankTerm a) ∧
    (∀ i, ∃ m : ℤ_[2], resetY ℚ_[2] a η (rho a η) i = 2 ^ dStep i * (m : ℚ_[2])) ∧
    (∀ M : ℤ, 0 < M → (∀ i, ∃ n : ℤ, resetY ℚ a η (M : ℚ) i = n) →
      (M : ℚ_[2]) = rho a η) ∧
    (∀ M : ℚ, ∀ m : ℕ, 210 ≤ m → Polynomial.aeval shiftB (F0 a) (source a η M) m = 0) ∧
    Function.Injective (mode a) ∧ (∀ k, mode a k ≠ 0) ∧
    ∃ comp : Fin 10 × Bool → ℕ → ℚ,
      (∀ M : ℚ, ∀ m : ℕ, 10 ≤ m → source a η M m = ∑ k, comp k m) ∧
      (∀ k, ∀ m : ℕ, 10 ≤ m → comp k (m + 10) = mode a k * comp k m) ∧
      (∀ k, ∀ m : ℕ, 10 ≤ m → comp k m ≠ 0)

end Collatz.L3650
