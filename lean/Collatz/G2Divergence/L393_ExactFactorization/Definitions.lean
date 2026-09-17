/-
Plain kernel content for L393(a)+(b), definitions and the ratio dichotomy.

This is intentionally not a `Collatz.L393` claim surface: clauses (c) and (d)
of the filed statement are not rendered here, so a `Collatz.L393` triple would
not match the filed row.  The declarations below render the two axes of
clauses (a)+(b) over odd-point real coordinates.
-/
import Mathlib

namespace Collatz

/-- `e_p = ∑_{j<p} v_j`, the accumulated Syracuse valuation. -/
def l393ValuationSum (v : ℕ → ℕ) (p : ℕ) : ℕ :=
  ∑ j ∈ Finset.range p, v j

/-- `R_p = 3^p / 2^{e_p}`, cast into exact real coordinates. -/
noncomputable def l393Ratio (v : ℕ → ℕ) (p : ℕ) : ℝ :=
  (3 : ℝ) ^ p / (2 : ℝ) ^ l393ValuationSum v p

/-- The banked reciprocal mass through the first `N` odd points. -/
noncomputable def l393ReciprocalPartial (x : ℕ → ℝ) (N : ℕ) : ℝ :=
  ∑ j ∈ Finset.range N, 1 / x j

/-- The finite L325 product
`P_N = ∏_{j<N} (1 + 1/(3x_j))`. -/
noncomputable def l393Product (x : ℕ → ℝ) (N : ℕ) : ℝ :=
  ∏ j ∈ Finset.range N, (1 + 1 / (3 * x j))

/-- `y_p = x_p/R_p`, the L325 renormalized odd-point value. -/
noncomputable def l393Y (x : ℕ → ℝ) (v : ℕ → ℕ) (p : ℕ) : ℝ :=
  x p / l393Ratio v p

theorem l393ValuationSum_succ (v : ℕ → ℕ) (p : ℕ) :
    l393ValuationSum v (p + 1) =
      l393ValuationSum v p + v p := by
  simp [l393ValuationSum, Finset.sum_range_succ]

theorem l393Product_succ (x : ℕ → ℝ) (p : ℕ) :
    l393Product x (p + 1) =
      l393Product x p * (1 + 1 / (3 * x p)) := by
  simp [l393Product, Finset.prod_range_succ]

theorem l393Ratio_succ (v : ℕ → ℕ) (p : ℕ) :
    l393Ratio v (p + 1) =
      l393Ratio v p * 3 / (2 : ℝ) ^ v p := by
  unfold l393Ratio
  rw [l393ValuationSum_succ, pow_succ, pow_add]
  field_simp [pow_ne_zero _ (by norm_num : (2 : ℝ) ≠ 0)]

/-- The filed meaning of `∑ 1/x_j < ∞`, using Mathlib summability. -/
def L393ReciprocalConvergent (x : ℕ → ℝ) : Prop :=
  Summable fun j => 1 / x j

/-- Odd-point divergence: the positive odd points tend to `+∞`. -/
def L393Divergent (x : ℕ → ℝ) : Prop :=
  Filter.Tendsto x Filter.atTop Filter.atTop

/-- `R_p → ∞`, the drift half of L393(a)'s first axis. -/
def L393RatioDrifts (R : ℕ → ℝ) : Prop :=
  Filter.Tendsto R Filter.atTop Filter.atTop

/-- Some dyadic width is met cofinally:
`∃ W, ∀ M, ∃ p ≥ M, R_p ≤ 2^W`.

For subsets of `ℕ`, this cofinal formulation is equivalent to infinitely many
`W`-tame odd indices.
-/
def L393CofinallyTame (R : ℕ → ℝ) : Prop :=
  ∃ W : ℕ, ∀ M : ℕ, ∃ p : ℕ, M ≤ p ∧ R p ≤ (2 : ℝ) ^ W

/-- Base-two logarithm, used only to render the displayed dip cost. -/
noncomputable def l393Log2 (z : ℝ) : ℝ :=
  Real.log z / Real.log 2

private theorem l393_nat_le_two_pow : ∀ n : ℕ, n ≤ 2 ^ n
  | 0 => by simp
  | n + 1 => by
      have ih := l393_nat_le_two_pow n
      calc
        n + 1 ≤ 2 ^ n + 1 := Nat.add_le_add_right ih 1
        _ ≤ 2 ^ n + 2 ^ n := by
          exact Nat.add_le_add_left Nat.one_le_two_pow _
        _ = 2 ^ (n + 1) := by
          rw [pow_succ]
          omega

/-- Every Syracuse ratio coordinate is positive. -/
theorem l393Ratio_pos (v : ℕ → ℕ) (p : ℕ) :
    0 < l393Ratio v p := by
  unfold l393Ratio
  positivity

/-- The filed Syracuse recurrence implies the exact L325 transfer identity.

This is the bridge consumed by both parts of L393(b), proved inline rather than
left as an extra orbit hypothesis.
-/
theorem l393_syracuse_transfer
    (x : ℕ → ℝ) (v : ℕ → ℕ)
    (hx : ∀ j, 0 < x j)
    (hStep :
      ∀ j : ℕ,
        x (j + 1) = (3 * x j + 1) / (2 : ℝ) ^ v j) :
    ∀ p : ℕ,
      x p = x 0 * l393Product x p * l393Ratio v p
  | 0 => by
      simp [l393Product, l393Ratio, l393ValuationSum]
  | p + 1 => by
      have ih :
          x p = x 0 * l393Product x p * l393Ratio v p :=
        l393_syracuse_transfer x v hx hStep p
      rw [hStep p, l393Product_succ, l393Ratio_succ]
      have hxp : x p ≠ 0 := (hx p).ne'
      have hpow : (2 : ℝ) ^ v p ≠ 0 := pow_ne_zero _ (by norm_num)
      field_simp [hxp, hpow]
      rw [ih]
      ring

/-- The transfer identity is equivalently the filed `y_p = x_0 P_p`
identity when `R_p` is the Syracuse ratio. -/
theorem l393Y_eq_x0_mul_product
    (x : ℕ → ℝ) (v : ℕ → ℕ)
    (hTransfer :
      ∀ p : ℕ,
        x p = x 0 * l393Product x p * l393Ratio v p)
    (p : ℕ) :
    l393Y x v p = x 0 * l393Product x p := by
  rw [l393Y, hTransfer p]
  have hR0 : l393Ratio v p ≠ 0 := (l393Ratio_pos v p).ne'
  field_simp [hR0]

/-- The filed Syracuse recurrence itself discharges the `y_p=x_0P_p` bridge. -/
theorem l393Y_eq_x0_mul_product_syracuse
    (x : ℕ → ℝ) (v : ℕ → ℕ)
    (hx : ∀ j, 0 < x j)
    (hStep :
      ∀ j : ℕ,
        x (j + 1) = (3 * x j + 1) / (2 : ℝ) ^ v j)
    (p : ℕ) :
    l393Y x v p = x 0 * l393Product x p :=
  l393Y_eq_x0_mul_product x v
    (l393_syracuse_transfer x v hx hStep) p

/-- The exact first-axis dichotomy used by L393(a):

`R_p → ∞` iff no fixed dyadic bound is visited cofinally.

This is the elementary `liminf R_p < ∞`/escape dichotomy, with the bounded
subsequence threshold enlarged to a power of two in the reverse direction.
-/
theorem l393_ratioDrifts_iff_not_cofinallyTame (R : ℕ → ℝ) :
    L393RatioDrifts R ↔ ¬ L393CofinallyTame R := by
  constructor
  · intro hDrift hTame
    obtain ⟨W, hW⟩ := hTame
    have hEventually :=
      Filter.tendsto_atTop.1 hDrift ((2 : ℝ) ^ W + 1)
    rw [Filter.eventually_atTop] at hEventually
    obtain ⟨M, hM⟩ := hEventually
    obtain ⟨p, hpM, hpTame⟩ := hW M
    have hpLarge := hM p hpM
    linarith
  · intro hNotTame
    apply Filter.tendsto_atTop.2
    intro b
    rw [Filter.eventually_atTop]
    by_contra hEventually
    push Not at hEventually
    obtain ⟨n : ℕ, hn⟩ := exists_nat_gt b
    have hnPowNat : n ≤ 2 ^ n := l393_nat_le_two_pow n
    have hnPow : (n : ℝ) ≤ (2 : ℝ) ^ n := by
      exact_mod_cast hnPowNat
    apply hNotTame
    refine ⟨n, fun M => ?_⟩
    obtain ⟨p, hpM, hpSmall⟩ := hEventually M
    refine ⟨p, hpM, ?_⟩
    exact (le_of_lt (hpSmall.trans hn)).trans hnPow

end Collatz
