/-
Collatz/G2Divergence/L797_SignRunRationalBound/Statement.lean -- the
statement of claim L797 (relation-run bound at 128/243).

Wiki claim: wiki/theory/g2_divergence/L797_sign_run_rational_bound.
Statement field: Let a_j in {-1, 1} for j >= 0, alpha = 128/243, and let
F_2 = sum_{j>=0} a_j alpha^j in Z_2 (convergent since |alpha|_2 = 2^-7).
A relation run is given by integers 0 <= i_1 < ... < i_T, nonzero
integers eps_1, ..., eps_T of weight W = sum_t |eps_t|, and an integer
R >= 0 such that sum_t eps_t a_{i_t+m} = 0 for 0 <= m < R, while
c_R := sum_t eps_t a_{i_t+R} is nonzero with v_2(c_R) <= 6 (automatic
when W <= 127).
(a) If F_2 = u/v with integers u, v and v != 0, then every relation
run satisfies
115 * 2^(7R + v_2(c_R)) * 128^(i_T) < W * 243^(i_T) * (115|u| + 243|v|).
(b) A right-maximal sign run is given by sigma in {1, -1}, a shift
k >= 1, a start i_0 >= 0 and a length R >= 0 with
a_{i+k} = sigma a_i for i_0 <= i < i_0 + R and
a_{i_0+R+k} != sigma a_{i_0+R}. If F_2 = u/v as in (a), every
right-maximal sign run satisfies
7R - (i_0 + k) log_2(243/128) < log_2(|u| + (243/115)|v|).
(c) Consequently, if the scores 7R - (i_0 + k) log_2(243/128) of the
right-maximal sign runs of a (both signs together) are unbounded above,
then F_2 is irrational.

Rendering notes:

* The sequence is `a : ℕ → ℤ` with `IsSignSeq a` (every value is `1` or
  `-1`); `alpha` is `128 / 243` in `ℚ_[2]`, and `F2 a` is the tsum
  `∑' j, a j * alpha ^ j` in `ℚ_[2]`. The parenthetical "in Z_2
  (convergent ...)" is stated as the part `seriesConverges`: the series
  is summable (so the tsum is its 2-adic sum) and its value has 2-adic
  norm at most 1 (it lies in Z_2).
* A relation run is `RunData`: `T : ℕ`, positions `pos : Fin T → ℕ`
  (`i_{t+1} = pos t`), weights `eps : Fin T → ℤ` and `R : ℕ`. The
  conditions `0 <= i_1 < ... < i_T` (`StrictMono pos`), nonzero weights,
  the vanishing `c_m = 0` for `m < R` and `c_R != 0` are `IsRunShape`;
  `IsRelationRun` adds `v_2(c_R) <= 6`. `W` is `weight` (in ℤ), `c_m` is
  `coeff a r m`, and `v_2` is `padicValInt 2` (exact on the nonzero
  `c_R`).
* `i_T` is `last`, the supremum of the positions over `Fin T`: for a
  strictly increasing family with `T >= 1` it is the last position, and
  `T = 0` cannot occur in a run since then `c_R` is the empty sum `0`.
* "(automatic when W <= 127)" is stated as the part
  `valuationAutomatic`: every run shape of weight at most 127 has
  `v_2(c_R) <= 6`.
* "F_2 = u/v" is `F2 a = (u : ℚ_[2]) / v` with `u v : ℤ`, `v ≠ 0`. The
  inequality of (a) is read in ℤ.
* A right-maximal sign run is `IsRightMaxSignRun a σ k i₀ R` with
  `σ : ℤ` in `{1, -1}` and `k i₀ R : ℕ`, `1 ≤ k`. The score
  `7R - (i_0 + k) log_2(243/128)` is the real `score k i₀ R`, with
  `log_2` read as `Real.logb 2`; the bound of (b) is read in ℝ.
* (c): "the scores ... (both signs together) are unbounded above" is
  `¬ BddAbove (scores a)`, `scores a` the set of scores of all
  right-maximal sign runs of `a`, either `σ`; "F_2 is irrational" is
  `F2 a ≠ q` for every rational `q`.
-/
import Mathlib

namespace Collatz.L797

/-- `alpha = 128/243`, a 2-adic number of norm `2^-7`. -/
noncomputable def alpha : ℚ_[2] := 128 / 243

/-- "`a_j in {-1, 1}` for `j >= 0`". -/
def IsSignSeq (a : ℕ → ℤ) : Prop :=
  ∀ j, a j = 1 ∨ a j = -1

/-- `F_2 = sum_{j>=0} a_j alpha^j`, the 2-adic sum (a tsum in `ℚ_[2]`). -/
noncomputable def F2 (a : ℕ → ℤ) : ℚ_[2] :=
  ∑' j, (a j : ℚ_[2]) * alpha ^ j

/-- The data of a relation run: `T` positions `i_{t+1} = pos t`, weights
`eps_{t+1} = eps t`, and the length `R`. -/
structure RunData where
  T : ℕ
  pos : Fin T → ℕ
  eps : Fin T → ℤ
  R : ℕ

/-- `W = sum_t |eps_t|`. -/
def RunData.weight (r : RunData) : ℤ :=
  ∑ t, |r.eps t|

/-- `c_m = sum_t eps_t a_{i_t+m}`. -/
def RunData.coeff (a : ℕ → ℤ) (r : RunData) (m : ℕ) : ℤ :=
  ∑ t, r.eps t * a (r.pos t + m)

/-- `i_T`, the largest position (the last one, the positions being
increasing). -/
def RunData.last (r : RunData) : ℕ :=
  Finset.univ.sup r.pos

/-- The run conditions short of the valuation bound:
`0 <= i_1 < ... < i_T`, nonzero weights, `c_m = 0` for `0 <= m < R`, and
`c_R != 0`. -/
def IsRunShape (a : ℕ → ℤ) (r : RunData) : Prop :=
  StrictMono r.pos ∧ (∀ t, r.eps t ≠ 0) ∧ (∀ m, m < r.R → r.coeff a m = 0) ∧
    r.coeff a r.R ≠ 0

/-- A relation run: a run shape with `v_2(c_R) <= 6`. -/
def IsRelationRun (a : ℕ → ℤ) (r : RunData) : Prop :=
  IsRunShape a r ∧ padicValInt 2 (r.coeff a r.R) ≤ 6

/-- A right-maximal sign run: `sigma in {1, -1}`, `k >= 1`,
`a_{i+k} = sigma a_i` for `i_0 <= i < i_0 + R`, and
`a_{i_0+R+k} != sigma a_{i_0+R}`. -/
def IsRightMaxSignRun (a : ℕ → ℤ) (σ : ℤ) (k i₀ R : ℕ) : Prop :=
  (σ = 1 ∨ σ = -1) ∧ 1 ≤ k ∧
    (∀ i, i₀ ≤ i → i < i₀ + R → a (i + k) = σ * a i) ∧
    a (i₀ + R + k) ≠ σ * a (i₀ + R)

/-- The score `7R - (i_0 + k) log_2(243/128)` of a sign run. -/
noncomputable def score (k i₀ R : ℕ) : ℝ :=
  7 * (R : ℝ) - ((i₀ : ℝ) + k) * Real.logb 2 (243 / 128)

/-- The scores of the right-maximal sign runs of `a`, both signs together. -/
def scores (a : ℕ → ℤ) : Set ℝ :=
  {s | ∃ (σ : ℤ) (k i₀ R : ℕ), IsRightMaxSignRun a σ k i₀ R ∧ s = score k i₀ R}

/-- "F_2 = sum_{j>=0} a_j alpha^j in Z_2 (convergent since
|alpha|_2 = 2^-7)": the series converges and its sum lies in `Z_2`. -/
def seriesConverges : Prop :=
  ∀ a : ℕ → ℤ, IsSignSeq a →
    Summable (fun j => (a j : ℚ_[2]) * alpha ^ j) ∧ ‖F2 a‖ ≤ 1

/-- "v_2(c_R) <= 6 (automatic when W <= 127)". -/
def valuationAutomatic : Prop :=
  ∀ a : ℕ → ℤ, IsSignSeq a → ∀ r : RunData, IsRunShape a r → r.weight ≤ 127 →
    padicValInt 2 (r.coeff a r.R) ≤ 6

/-- (a) "If F_2 = u/v with integers u, v and v != 0, then every relation
run satisfies
115 * 2^(7R + v_2(c_R)) * 128^(i_T) < W * 243^(i_T) * (115|u| + 243|v|)". -/
def relationBound : Prop :=
  ∀ a : ℕ → ℤ, IsSignSeq a → ∀ u v : ℤ, v ≠ 0 → F2 a = (u : ℚ_[2]) / v →
    ∀ r : RunData, IsRelationRun a r →
      115 * 2 ^ (7 * r.R + padicValInt 2 (r.coeff a r.R)) * 128 ^ r.last <
        r.weight * 243 ^ r.last * (115 * |u| + 243 * |v|)

/-- (b) "If F_2 = u/v as in (a), every right-maximal sign run satisfies
7R - (i_0 + k) log_2(243/128) < log_2(|u| + (243/115)|v|)". -/
def signRunBound : Prop :=
  ∀ a : ℕ → ℤ, IsSignSeq a → ∀ u v : ℤ, v ≠ 0 → F2 a = (u : ℚ_[2]) / v →
    ∀ (σ : ℤ) (k i₀ R : ℕ), IsRightMaxSignRun a σ k i₀ R →
      score k i₀ R < Real.logb 2 (|(u : ℝ)| + (243 / 115) * |(v : ℝ)|)

/-- (c) "if the scores ... of the right-maximal sign runs of a (both signs
together) are unbounded above, then F_2 is irrational". -/
def irrationalOfUnbounded : Prop :=
  ∀ a : ℕ → ℤ, IsSignSeq a → ¬ BddAbove (scores a) → ∀ q : ℚ, F2 a ≠ (q : ℚ_[2])

/-- The full claim: convergence into `Z_2`, the automatic valuation bound,
the relation-run bound (a), the sign-run bound (b) and the irrationality
criterion (c). -/
def statement : Prop :=
  seriesConverges ∧ valuationAutomatic ∧ relationBound ∧ signRunBound ∧
    irrationalOfUnbounded

end Collatz.L797
