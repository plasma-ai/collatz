/-
Collatz/Wall/L175_WindowedFormatInfeasibility/Corners.lean -- the
INTERVAL leg machinery of claim L175's successor theorem: the cleared
sigma-selected corner sum on `[ql, qh]`, the cleared corner
infeasibility certificate shape, its cast bridge, and the corner
bridge theorem `not_t3rFeasible_Icc_of_cornerCertM37` (max-ratio
argument + termwise corner domination of the weights). The 26
kernel-checked corner certificates live in `CornerCertsPos.lean` /
`CornerCertsNeg.lean`. Claim-specific scaffolding in
`namespace Collatz.L175`.
-/
import Collatz.Wall.L175_WindowedFormatInfeasibility.Windows

namespace Collatz.L175
/-! ## The INTERVAL leg: worst-corner certificates -/
/-- Cleared σ-selected CORNER sum on `[ql, qh] = [qln/qld, qhn/qhd]`:
the p = 0 weight is taken at `qh` (it increases in `q`), all p ≥ 1
weights at `ql`; multiplied through by `qhd^37 · qld^37 · qln^2459`.
The term at p = 0 is `qhn^37 qld^37 qln^2459 · v(σ)`, at p ≥ 1 it is
`qhd^37 (qld^64)^p (qln^64)^(39-p) · v(σ)`. -/
def cornSelN (qln qld qhn qhd : ℕ) (eps : ℤ) (v σ : ℕ → ℕ) (a : ℕ) : ℕ :=
  ∑ p ∈ Finset.range 40,
    if liveClass eps (rayClass p a) then
      (if p = 0 then qhn ^ 37 * qld ^ 37 * qln ^ 2459
       else qhd ^ 37 * (qld ^ 64) ^ p * (qln ^ 64) ^ (39 - p)) *
        v (σ (rayClass p a))
    else 0
/-- Cleared corner infeasibility certificate on `[qln/qld, qhn/qhd]`,
`G = -37`: multiplied through by `(qln^64 - qld^64) · qhd^37 · qld^37
· qln^2459`; the exact geometric TAIL at `ql` clears to `qhd^37 ·
qld^2560 · v_max` and supplies strictness. -/
abbrev CornerCertM37 (qln qld qhn qhd : ℕ) (eps : ℤ) (v σ : ℕ → ℕ) : Prop :=
  ∀ a ∈ U27, 0 < v a ∧
    (qln ^ 64 - qld ^ 64) * cornSelN qln qld qhn qhd eps v σ a +
        qhd ^ 37 * qld ^ 2560 * vmaxN v ≤
      (qln ^ 64 - qld ^ 64) * (qhd ^ 37 * qld ^ 37 * qln ^ 2459 * v a)
/-- Corner-weight clearing cast (the two-base analog of
`winSum_cast_M37` in `Windows.lean`). -/
private lemma cornSum_cast (qln qld qhn qhd : ℕ) (hqln : 0 < qln)
    (hqld : 0 < qld) (hqhd : 0 < qhd) (eps : ℤ) (F : ℕ → ℕ) (a : ℕ) :
    (∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p a) then
          (if p = 0 then ((qhn : ℚ) / qhd) ^ 37
           else ((qld : ℚ) / qln) ^ (64 * p - 37)) * (F p : ℚ)
        else 0) * ((qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459) =
      ((∑ p ∈ Finset.range 40,
          if liveClass eps (rayClass p a) then
            (if p = 0 then qhn ^ 37 * qld ^ 37 * qln ^ 2459
             else qhd ^ 37 * (qld ^ 64) ^ p * (qln ^ 64) ^ (39 - p)) * F p
          else 0 : ℕ) : ℚ) := by
  have hqlnQ : ((qln : ℚ)) ≠ 0 := by positivity
  have hqldQ : ((qld : ℚ)) ≠ 0 := by positivity
  have hqhdQ : ((qhd : ℚ)) ≠ 0 := by positivity
  rw [Nat.cast_sum, Finset.sum_mul]
  refine Finset.sum_congr rfl fun p hp => ?_
  rw [Finset.mem_range] at hp
  split_ifs with hlive hp0
  · -- p = 0, live
    subst hp0
    push_cast
    rw [div_pow]
    field_simp
  · -- p ≥ 1, live
    push_cast
    rw [div_pow, div_mul_eq_mul_div, div_mul_eq_mul_div,
      div_eq_iff (by positivity : ((qln : ℚ)) ^ (64 * p - 37) ≠ 0)]
    rw [← pow_mul, ← pow_mul,
      show 64 * (39 - p) = 2496 - 64 * p from by omega,
      show ((qld : ℚ)) ^ (64 * p) =
        (qld : ℚ) ^ (64 * p - 37) * (qld : ℚ) ^ 37 from by
          rw [← pow_add]; congr 1; omega,
      show ((qln : ℚ)) ^ 2459 =
        (qln : ℚ) ^ (2496 - 64 * p) * (qln : ℚ) ^ (64 * p - 37) from by
          rw [← pow_add]; congr 1; omega]
    ring
  · simp
/-- CORNER bridge, `G = -37`: a cleared corner certificate on
`[qln/qld, qhn/qhd]` kills (T3R) feasibility at EVERY rate in the
subinterval (max-ratio argument + termwise corner domination of the
weights: `q^37 ≤ qh^37` and `(1/q)^(64p-37) ≤ (1/ql)^(64p-37)`). -/
theorem not_t3rFeasible_Icc_of_cornerCertM37 {qln qld qhn qhd : ℕ}
    {eps : ℤ} {v σ : ℕ → ℕ} (hqld : 0 < qld) (hdn : qld < qln)
    (hqhd : 0 < qhd) (hsel : SelValid eps σ)
    (cert : CornerCertM37 qln qld qhn qhd eps v σ) :
    ∀ q : ℚ, (qln : ℚ) / qld ≤ q → q ≤ (qhn : ℚ) / qhd →
      ¬ T3RFeasible (-37) q eps := by
  intro q hql hqh hfeas
  have hqln : 0 < qln := hqld.trans hdn
  have hqlnQ : (0 : ℚ) < (qln : ℚ) := by exact_mod_cast hqln
  have hqldQ : (0 : ℚ) < (qld : ℚ) := by exact_mod_cast hqld
  have hqhdQ : (0 : ℚ) < (qhd : ℚ) := by exact_mod_cast hqhd
  have hq0 : (0 : ℚ) < q := lt_of_lt_of_le (by positivity) hql
  obtain ⟨u, hpos, hle⟩ := hfeas
  have hU : U27.Nonempty := ⟨1, by decide⟩
  obtain ⟨A, hA, hmax⟩ := U27.exists_max_image (fun a => u a / (v a : ℚ)) hU
  have hvpos : ∀ b ∈ U27, (0 : ℚ) < (v b : ℚ) := fun b hb => by
    exact_mod_cast (cert b hb).1
  have hkey : ∀ b ∈ U27, u b * (v A : ℚ) ≤ u A * (v b : ℚ) := by
    intro b hb
    have h1 := hmax b hb
    rw [div_le_div_iff₀ (hvpos b hb) (hvpos A hA)] at h1
    linarith
  -- the strict cleared corner row at A
  have hstrictN : cornSelN qln qld qhn qhd eps v σ A <
      qhd ^ 37 * qld ^ 37 * qln ^ 2459 * v A := by
    have hc := (cert A hA).2
    have hvmax : 0 < vmaxN v :=
      lt_of_lt_of_le (cert A hA).1 (Finset.le_sup hA)
    have htail : 0 < qhd ^ 37 * qld ^ 2560 * vmaxN v := by positivity
    have hD : 0 < qln ^ 64 - qld ^ 64 := by
      have := Nat.pow_lt_pow_left hdn (n := 64) (by norm_num)
      omega
    have h1 : (qln ^ 64 - qld ^ 64) * cornSelN qln qld qhn qhd eps v σ A <
        (qln ^ 64 - qld ^ 64) *
          (qhd ^ 37 * qld ^ 37 * qln ^ 2459 * v A) := by omega
    exact Nat.lt_of_mul_lt_mul_left h1
  have hstrictQ : ((cornSelN qln qld qhn qhd eps v σ A : ℕ) : ℚ) <
      (qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459 * (v A : ℚ) := by
    exact_mod_cast hstrictN
  -- transfer row ≤ σ-selected row
  have hsel_le : winTransfer (-37) q eps u A ≤
      ∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          winWt q (-37) p * u (σ (rayClass p A))
        else 0 := by
    unfold winTransfer
    refine Finset.sum_le_sum fun p hp => ?_
    split_ifs with hlive
    · exact mul_le_mul_of_nonneg_left
        (liftMin_le_of_trio (hsel _ (rayClass_mem_range p A) hlive).2)
        (winWt_nonneg hq0 (-37) p)
    · exact le_refl 0
  -- ratio step
  have hratio : (∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          winWt q (-37) p * u (σ (rayClass p A))
        else 0) * (v A : ℚ) ≤
      u A * ∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          winWt q (-37) p * (v (σ (rayClass p A)) : ℚ)
        else 0 := by
    rw [Finset.sum_mul, Finset.mul_sum]
    refine Finset.sum_le_sum fun p hp => ?_
    split_ifs with hlive
    · have hmem := hsel _ (rayClass_mem_range p A) hlive
      have h1 := hkey _ hmem.1
      have hwt := winWt_nonneg hq0 (-37) p
      calc winWt q (-37) p * u (σ (rayClass p A)) * (v A : ℚ)
          = winWt q (-37) p * (u (σ (rayClass p A)) * (v A : ℚ)) := by ring
        _ ≤ winWt q (-37) p * (u A * (v (σ (rayClass p A)) : ℚ)) :=
            mul_le_mul_of_nonneg_left h1 hwt
        _ = u A * (winWt q (-37) p * (v (σ (rayClass p A)) : ℚ)) := by ring
    · simp
  -- termwise corner domination of the weights on the v-row
  have hcorn : (∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          winWt q (-37) p * (v (σ (rayClass p A)) : ℚ)
        else 0) ≤
      ∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          (if p = 0 then ((qhn : ℚ) / qhd) ^ 37
           else ((qld : ℚ) / qln) ^ (64 * p - 37)) *
            (v (σ (rayClass p A)) : ℚ)
        else 0 := by
    refine Finset.sum_le_sum fun p hp => ?_
    rw [Finset.mem_range] at hp
    split_ifs with hlive hp0
    · -- p = 0: winWt q (-37) 0 = q^37 ≤ qh^37
      subst hp0
      refine mul_le_mul_of_nonneg_right ?_ (by positivity)
      have hwt0 : winWt q (-37) 0 = q ^ 37 := by
        unfold winWt
        rw [show (64 * ((0 : ℕ) : ℤ) + -37) = -((37 : ℕ) : ℤ) from by
          norm_num]
        rw [zpow_neg, one_div, inv_zpow, inv_inv, zpow_natCast]
      rw [hwt0]
      exact pow_le_pow_left₀ hq0.le hqh 37
    · -- p ≥ 1: winWt = (1/q)^(64p-37) ≤ (qld/qln)^(64p-37)
      refine mul_le_mul_of_nonneg_right ?_ (by positivity)
      have hwtp : winWt q (-37) p = (1 / q) ^ (64 * p - 37) := by
        unfold winWt
        rw [show (64 * (p : ℤ) + -37) = ((64 * p - 37 : ℕ) : ℤ) from by
          push_cast; omega]
        exact zpow_natCast _ _
      rw [hwtp]
      have hql' : (qln : ℚ) ≤ q * qld := by
        rw [div_le_iff₀ hqldQ] at hql
        exact hql
      have hinv : 1 / q ≤ (qld : ℚ) / qln := by
        rw [div_le_div_iff₀ hq0 hqlnQ]
        calc (1 : ℚ) * qln = (qln : ℚ) := one_mul _
          _ ≤ q * qld := hql'
          _ = (qld : ℚ) * q := mul_comm _ _
      exact pow_le_pow_left₀ (by positivity) hinv _
    · exact le_refl 0
  -- assemble
  have huA : 0 < u A := hpos A hA
  have hvA : (0 : ℚ) < (v A : ℚ) := hvpos A hA
  have hC : (0 : ℚ) < (qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459 := by
    positivity
  have hcastSel : (∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          (if p = 0 then ((qhn : ℚ) / qhd) ^ 37
           else ((qld : ℚ) / qln) ^ (64 * p - 37)) *
            (v (σ (rayClass p A)) : ℚ)
        else 0) * ((qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459) =
      ((cornSelN qln qld qhn qhd eps v σ A : ℕ) : ℚ) :=
    cornSum_cast qln qld qhn qhd hqln hqld hqhd eps
      (fun p => v (σ (rayClass p A))) A
  have hchain : u A * (v A : ℚ) *
      ((qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459) <
      u A * ((qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459 *
        (v A : ℚ)) := by
    calc u A * (v A : ℚ) *
          ((qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459)
        ≤ (∑ p ∈ Finset.range 40,
            if liveClass eps (rayClass p A) then
              winWt q (-37) p * u (σ (rayClass p A))
            else 0) * (v A : ℚ) *
          ((qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459) := by
          refine mul_le_mul_of_nonneg_right
            (mul_le_mul_of_nonneg_right ((hle A hA).trans hsel_le) hvA.le)
            hC.le
      _ ≤ (u A * ∑ p ∈ Finset.range 40,
            if liveClass eps (rayClass p A) then
              winWt q (-37) p * (v (σ (rayClass p A)) : ℚ)
            else 0) *
          ((qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459) :=
          mul_le_mul_of_nonneg_right hratio hC.le
      _ ≤ (u A * ∑ p ∈ Finset.range 40,
            if liveClass eps (rayClass p A) then
              (if p = 0 then ((qhn : ℚ) / qhd) ^ 37
               else ((qld : ℚ) / qln) ^ (64 * p - 37)) *
                (v (σ (rayClass p A)) : ℚ)
            else 0) *
          ((qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459) := by
          refine mul_le_mul_of_nonneg_right
            (mul_le_mul_of_nonneg_left hcorn huA.le) hC.le
      _ = u A * ((∑ p ∈ Finset.range 40,
            if liveClass eps (rayClass p A) then
              (if p = 0 then ((qhn : ℚ) / qhd) ^ 37
               else ((qld : ℚ) / qln) ^ (64 * p - 37)) *
                (v (σ (rayClass p A)) : ℚ)
            else 0) *
          ((qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459)) := by ring
      _ = u A * ((cornSelN qln qld qhn qhd eps v σ A : ℕ) : ℚ) := by
          rw [hcastSel]
      _ < u A * ((qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459 *
            (v A : ℚ)) := mul_lt_mul_of_pos_left hstrictQ huA
  have heq : u A * (v A : ℚ) *
      ((qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459) =
      u A * ((qhd : ℚ) ^ 37 * (qld : ℚ) ^ 37 * (qln : ℚ) ^ 2459 *
        (v A : ℚ)) := by ring
  rw [heq] at hchain
  exact lt_irrefl _ hchain

end Collatz.L175
