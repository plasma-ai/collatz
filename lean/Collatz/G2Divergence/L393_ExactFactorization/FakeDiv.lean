/-
Plain kernel content for L393(b): the fake-DIV cell is empty and every tame
deep return pays the filed reciprocal-mass cost.

The only orbit-specific input is the L325(c) coordinate identity

  x_p = x_0 * P_p * R_p,

with `P_p` defined here from the odd-point values.  This is a
hypothesis-form fragment because L325 has no surfaced kernel declaration.
-/
import Collatz.G2Divergence.L393_ExactFactorization.Factorization

namespace Collatz

universe u

/-- Every finite L325 product is positive on positive odd-point data. -/
theorem l393Product_pos {x : ℕ → ℝ}
    (hx : ∀ j, 0 < x j) (N : ℕ) :
    0 < l393Product x N := by
  unfold l393Product
  apply Finset.prod_pos
  intro j _hj
  have hxj := hx j
  positivity

/-- The lower constant from L325(c), proved inline:

`3 log P_N ≤ ∑_{j<N} 1/x_j`.
-/
theorem l393_l325c_lower_constant {x : ℕ → ℝ}
    (hx : ∀ j, 0 < x j) (N : ℕ) :
    3 * Real.log (l393Product x N) ≤ l393ReciprocalPartial x N := by
  have hfactor_pos :
      ∀ j ∈ Finset.range N, 0 < (1 + 1 / (3 * x j) : ℝ) := by
    intro j _hj
    have hxj := hx j
    positivity
  rw [l393Product, Real.log_prod (fun j hj => (hfactor_pos j hj).ne')]
  have hsum :
      (∑ j ∈ Finset.range N, Real.log (1 + 1 / (3 * x j))) ≤
        ∑ j ∈ Finset.range N, 1 / (3 * x j) := by
    apply Finset.sum_le_sum
    intro j hj
    have hlog :=
      Real.log_le_sub_one_of_pos (hfactor_pos j hj)
    simpa using hlog
  calc
    3 * (∑ j ∈ Finset.range N, Real.log (1 + 1 / (3 * x j)))
        ≤ 3 * (∑ j ∈ Finset.range N, 1 / (3 * x j)) := by
          exact mul_le_mul_of_nonneg_left hsum (by norm_num)
    _ = l393ReciprocalPartial x N := by
      unfold l393ReciprocalPartial
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro j _hj
      have hx0 : x j ≠ 0 := (hx j).ne'
      field_simp [hx0]

/-- Convergent reciprocal mass uniformly bounds all finite L325 products.

This is the analytic bridge used in the fake-DIV contradiction.  The proof is
the elementary product estimate `1+t ≤ exp t`, with the exact summable
reciprocal series as bound.
-/
theorem l393Product_bounded_of_reciprocalConvergent {x : ℕ → ℝ}
    (hx : ∀ j, 0 < x j)
    (hConv : L393ReciprocalConvergent x) :
    ∀ N : ℕ,
      l393Product x N ≤ Real.exp ((∑' j : ℕ, 1 / x j) / 3) := by
  intro N
  have hrecip_nonneg : ∀ j : ℕ, 0 ≤ (1 / x j : ℝ) := by
    intro j
    have hxj := hx j
    positivity
  have hsum_recip :
      (∑ j ∈ Finset.range N, 1 / x j) ≤ ∑' j : ℕ, 1 / x j := by
    exact hConv.sum_le_tsum (Finset.range N)
      (fun j _hj => hrecip_nonneg j)
  have hsum_scaled :
      (∑ j ∈ Finset.range N, 1 / (3 * x j)) ≤
        (∑' j : ℕ, 1 / x j) / 3 := by
    have hident :
        (∑ j ∈ Finset.range N, 1 / (3 * x j)) =
          (∑ j ∈ Finset.range N, 1 / x j) / 3 := by
      rw [Finset.sum_div]
      apply Finset.sum_congr rfl
      intro j _hj
      have hx0 : x j ≠ 0 := (hx j).ne'
      field_simp [hx0]
    rw [hident]
    linarith
  unfold l393Product
  calc
    (∏ j ∈ Finset.range N, (1 + 1 / (3 * x j) : ℝ))
        ≤ ∏ j ∈ Finset.range N, Real.exp (1 / (3 * x j)) := by
          apply Finset.prod_le_prod₀
          · intro j _hj
            have hxj := hx j
            positivity
          · intro j _hj
            simpa [add_comm] using Real.add_one_le_exp (1 / (3 * x j))
    _ = Real.exp (∑ j ∈ Finset.range N, 1 / (3 * x j)) := by
      rw [Real.exp_sum]
    _ ≤ Real.exp ((∑' j : ℕ, 1 / x j) / 3) :=
      Real.exp_le_exp.mpr hsum_scaled

/-- **L393(b), fake-DIV cell emptiness.**

No positive odd-point coordinate sequence can simultaneously satisfy:

* the exact L325 transfer identity;
* odd-point divergence `x_p → +∞`;
* cofinal dyadic tameness of `R_p`; and
* convergent reciprocal mass.

This theorem states only the filed direction.  It does not assert that
divergent reciprocal mass forces cofinal tameness.
-/
theorem l393_fakeDIV_empty
    (x R : ℕ → ℝ)
    (hx : ∀ j, 0 < x j)
    (hR : ∀ j, 0 < R j)
    (hTransfer :
      ∀ p : ℕ, x p = x 0 * l393Product x p * R p)
    (hDivergent : L393Divergent x)
    (hTame : L393CofinallyTame R)
    (hConv : L393ReciprocalConvergent x) :
    False := by
  obtain ⟨W, hW⟩ := hTame
  let D : ℝ := Real.exp ((∑' j : ℕ, 1 / x j) / 3)
  let B : ℝ := x 0 * D * (2 : ℝ) ^ W
  have hDnonneg : 0 ≤ D := by
    dsimp only [D]
    exact (Real.exp_pos _).le
  have hEventually := Filter.tendsto_atTop.1 hDivergent (B + 1)
  rw [Filter.eventually_atTop] at hEventually
  obtain ⟨M, hM⟩ := hEventually
  obtain ⟨p, hpM, hpTame⟩ := hW M
  have hpLarge : B + 1 ≤ x p := hM p hpM
  have hPBound : l393Product x p ≤ D := by
    exact l393Product_bounded_of_reciprocalConvergent hx hConv p
  have hxBound : x p ≤ B := by
    rw [hTransfer p]
    dsimp only [B]
    calc
      x 0 * l393Product x p * R p ≤ x 0 * D * R p := by
        exact mul_le_mul_of_nonneg_right
          (mul_le_mul_of_nonneg_left hPBound (hx 0).le) (hR p).le
      _ ≤ x 0 * D * (2 : ℝ) ^ W := by
        exact mul_le_mul_of_nonneg_left hpTame
          (mul_nonneg (hx 0).le hDnonneg)
  linarith

/-- L393(b) specialized to the filed Syracuse ratio
`R_p = 3^p/2^{∑_{j<p}v_j}`. -/
theorem l393_fakeDIV_empty_syracuse
    (x : ℕ → ℝ) (v : ℕ → ℕ)
    (hx : ∀ j, 0 < x j)
    (hStep :
      ∀ j : ℕ,
        x (j + 1) = (3 * x j + 1) / (2 : ℝ) ^ v j)
    (hDivergent : L393Divergent x)
    (hTame : L393CofinallyTame (l393Ratio v))
    (hConv : L393ReciprocalConvergent x) :
    False :=
  l393_fakeDIV_empty x (l393Ratio v) hx
    (l393Ratio_pos v) (l393_syracuse_transfer x v hx hStep)
    hDivergent hTame hConv

/-- Clause (b) applied uniformly to a family of positive odd-point coordinate
packages: the narrow `kill(DIV)` cell of clause (a) is exactly emptiness of
the whole cofinally-tame side. -/
theorem l393_killDIV_iff_wholeTameSideEmpty
    {ι : Type u}
    (x R : ι → ℕ → ℝ)
    (hx : ∀ o : ι, ∀ j : ℕ, 0 < x o j)
    (hR : ∀ o : ι, ∀ j : ℕ, 0 < R o j)
    (hTransfer :
      ∀ o : ι, ∀ p : ℕ,
        x o p = x o 0 * l393Product (x o) p * R o p) :
    L393KillDIV x R ↔ L393WholeTameSideEmpty x R :=
  l393_killDIV_iff_wholeTameSideEmpty_of_fakeDIV x R
    (fun o hDivergent hTame hConv =>
      l393_fakeDIV_empty (x o) (R o) (hx o) (hR o)
        (hTransfer o) hDivergent hTame hConv)

/-- The whole-tame-side identification specialized to the filed Syracuse
ratio coordinates. -/
theorem l393_killDIV_iff_wholeTameSideEmpty_syracuse
    {ι : Type u}
    (x : ι → ℕ → ℝ) (v : ι → ℕ → ℕ)
    (hx : ∀ o : ι, ∀ j : ℕ, 0 < x o j)
    (hStep :
      ∀ o : ι, ∀ j : ℕ,
        x o (j + 1) =
          (3 * x o j + 1) / (2 : ℝ) ^ v o j) :
    L393KillDIV x (fun o => l393Ratio (v o)) ↔
      L393WholeTameSideEmpty x (fun o => l393Ratio (v o)) :=
  l393_killDIV_iff_wholeTameSideEmpty x
    (fun o => l393Ratio (v o)) hx
    (fun o => l393Ratio_pos (v o))
    (fun o => l393_syracuse_transfer (x o) (v o) (hx o) (hStep o))

/-- **L393(b), quantified dip cost.**

At a `W`-tame odd index `p` with `x_p ≥ 2^d`,

`∑_{j<p} 1/x_j ≥ 3 ln 2 (d - W - log₂ x_0)`.

The proof derives the product lower bound from the exact transfer identity and
then invokes the inline L325 lower constant above.
-/
theorem l393_quantified_dip_cost
    (x R : ℕ → ℝ)
    (hx : ∀ j, 0 < x j)
    (hR : ∀ j, 0 < R j)
    (hTransfer :
      ∀ p : ℕ, x p = x 0 * l393Product x p * R p)
    {p d W : ℕ}
    (hTame : R p ≤ (2 : ℝ) ^ W)
    (hDepth : (2 : ℝ) ^ d ≤ x p) :
    3 * Real.log 2 *
        ((d : ℝ) - (W : ℝ) - l393Log2 (x 0)) ≤
      l393ReciprocalPartial x p := by
  have hx0 : 0 < x 0 := hx 0
  have hP : 0 < l393Product x p := l393Product_pos hx p
  have hR0 : 0 < R p := hR p
  have hpowW : 0 < (2 : ℝ) ^ W := by positivity
  have hupper :
      (2 : ℝ) ^ d ≤ x 0 * l393Product x p * (2 : ℝ) ^ W := by
    calc
      (2 : ℝ) ^ d ≤ x p := hDepth
      _ = x 0 * l393Product x p * R p := hTransfer p
      _ ≤ x 0 * l393Product x p * (2 : ℝ) ^ W := by
        exact mul_le_mul_of_nonneg_left hTame
          (mul_nonneg hx0.le hP.le)
  have hden : 0 < x 0 * (2 : ℝ) ^ W := mul_pos hx0 hpowW
  have hPLower :
      (2 : ℝ) ^ d / (x 0 * (2 : ℝ) ^ W) ≤ l393Product x p := by
    apply (div_le_iff₀ hden).2
    calc
      (2 : ℝ) ^ d ≤ x 0 * l393Product x p * (2 : ℝ) ^ W := hupper
      _ = l393Product x p * (x 0 * (2 : ℝ) ^ W) := by ring
  have hquotPos :
      0 < (2 : ℝ) ^ d / (x 0 * (2 : ℝ) ^ W) := by positivity
  have hLog :
      Real.log ((2 : ℝ) ^ d / (x 0 * (2 : ℝ) ^ W)) ≤
        Real.log (l393Product x p) :=
    Real.strictMonoOn_log.monotoneOn hquotPos hP hPLower
  have hlog2pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hlog2ne : Real.log 2 ≠ 0 := hlog2pos.ne'
  have hLogQuot :
      Real.log ((2 : ℝ) ^ d / (x 0 * (2 : ℝ) ^ W)) =
        (d : ℝ) * Real.log 2 - Real.log (x 0) -
          (W : ℝ) * Real.log 2 := by
    rw [Real.log_div (pow_ne_zero d (by norm_num))
      (mul_ne_zero hx0.ne' (pow_ne_zero W (by norm_num))),
      Real.log_pow, Real.log_mul hx0.ne' (pow_ne_zero W (by norm_num)),
      Real.log_pow]
    ring
  have hDisplay :
      3 * Real.log 2 *
          ((d : ℝ) - (W : ℝ) - l393Log2 (x 0)) =
        3 * Real.log
          ((2 : ℝ) ^ d / (x 0 * (2 : ℝ) ^ W)) := by
    rw [hLogQuot, l393Log2]
    field_simp [hlog2ne]
    ring
  rw [hDisplay]
  exact (mul_le_mul_of_nonneg_left hLog (by norm_num)).trans
    (l393_l325c_lower_constant hx p)

/-- The quantified dip cost specialized to the filed Syracuse ratio. -/
theorem l393_quantified_dip_cost_syracuse
    (x : ℕ → ℝ) (v : ℕ → ℕ)
    (hx : ∀ j, 0 < x j)
    (hStep :
      ∀ j : ℕ,
        x (j + 1) = (3 * x j + 1) / (2 : ℝ) ^ v j)
    {p d W : ℕ}
    (hTame : l393Ratio v p ≤ (2 : ℝ) ^ W)
    (hDepth : (2 : ℝ) ^ d ≤ x p) :
    3 * Real.log 2 *
        ((d : ℝ) - (W : ℝ) - l393Log2 (x 0)) ≤
      l393ReciprocalPartial x p :=
  l393_quantified_dip_cost x (l393Ratio v) hx
    (l393Ratio_pos v) (l393_syracuse_transfer x v hx hStep)
    hTame hDepth

end Collatz
