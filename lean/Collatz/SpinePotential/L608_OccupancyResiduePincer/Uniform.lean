/-
Collatz/SpinePotential/L608_OccupancyResiduePincer/Uniform.lean --
claim L608, N23** and N23.1: absolute drift and discrepancy bounds, and
the consequence cascade.
-/
import Collatz.SpinePotential.L608_OccupancyResiduePincer.Pincer

namespace Collatz.L608

open Filter

/-! ### The per-class drift budget -/

/-- The per-class drift budget of N23\*\*: `3 s_k / n_k` below `K = 4000` (where only
`W_k ≤ s_k` is used), `3/k^2` from `K` on (N23\*). Index `0` carries `0`. -/
noncomputable def driftBudget (k : ℕ) : ℝ :=
  if k < 4000 then 3 * (afsClassSize k : ℝ) / afsClassStart k else 3 / (k : ℝ) ^ 2

/-- The drift budget is nonnegative. -/
theorem driftBudget_nonneg (k : ℕ) : 0 ≤ driftBudget k := by
  unfold driftBudget
  split_ifs <;> positivity

/-- Class `k`'s drift-carrying passes cost at most `3 W_k / n_k ≤ budget_k`. -/
theorem occupancy_cost_le {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n) (k : ℕ) :
    ((afsPassOccupancy n k).toNat : ℝ) * (3 / afsClassStart k) ≤ driftBudget k := by
  have hWs := L607.afsPassOccupancy_le_afsClassSize hn hdiv k
  have hW : (afsPassOccupancy n k).toNat ≤ afsClassSize k := ENat.toNat_le_of_le_natCast hWs
  rcases Nat.eq_zero_or_pos k with rfl | hk1
  · simp [driftBudget, show afsClassStart 0 = 0 from rfl]
  have hN : (0 : ℝ) < afsClassStart k := by exact_mod_cast L607.one_le_afsClassStart hk1
  unfold driftBudget
  split_ifs with hk
  · have : ((afsPassOccupancy n k).toNat : ℝ) ≤ afsClassSize k := by exact_mod_cast hW
    rw [mul_div_assoc', mul_comm]
    exact div_le_div_of_nonneg_right (by linarith) hN.le
  · have hlt := passOccupancy_mul_sq_lt hn hdiv (show 4000 ≤ k by omega)
    have hne : afsPassOccupancy n k ≠ ⊤ := ne_top_of_le_ne_top (ENat.natCast_ne_top _) hWs
    rw [← ENat.natCast_toNat hne] at hlt
    have hnat : (afsPassOccupancy n k).toNat * k ^ 2 < afsClassSize k := by exact_mod_cast hlt
    have hsn : afsClassSize k ≤ afsClassStart k := by
      rw [L607.afsClassSize_eq hk1]
      omega
    have hr : ((afsPassOccupancy n k).toNat : ℝ) * (k : ℝ) ^ 2 ≤ afsClassStart k := by
      have := hnat.le.trans hsn
      exact_mod_cast this
    have hk2 : (0 : ℝ) < (k : ℝ) ^ 2 := by positivity
    rw [mul_div_assoc', div_le_div_iff₀ hN hk2]
    nlinarith

/-- Every partial drift sum is at most a partial budget sum. -/
theorem driftSum_le_budget {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n) (N : ℕ) :
    ∃ K : ℕ, afsDriftSum n N ≤ ∑ k ∈ Finset.range K, driftBudget k := by
  classical
  set P := (Finset.range N).filter (fun i => 1 ≤ afsPassRun n i) with hP
  set g : ℕ → ℕ := fun i => afsLen (afsPassHalf n i) with hg
  refine ⟨(Finset.range N).sup g + 1, ?_⟩
  have hmaps : ∀ i ∈ P, g i ∈ Finset.range ((Finset.range N).sup g + 1) := by
    intro i hi
    have := Finset.le_sup (f := g) (Finset.mem_filter.1 hi).1
    exact Finset.mem_range.2 (by omega)
  -- the drift is carried by the passes with `h_i ≥ 1`, each costing `3/n_k`
  have h1 : afsDriftSum n N ≤ ∑ i ∈ P, 3 / (afsClassStart (g i) : ℝ) := by
    unfold afsDriftSum
    rw [← Finset.sum_filter_add_sum_filter_not (Finset.range N) (fun i => 1 ≤ afsPassRun n i)]
    have h0 :
        ∑ i ∈ (Finset.range N).filter (fun i => ¬ 1 ≤ afsPassRun n i), afsDrift n i = 0 :=
      Finset.sum_eq_zero fun i hi =>
        (L607.afsDrift_bounds hn i).1 (by have := (Finset.mem_filter.1 hi).2; omega)
    rw [h0, add_zero]
    refine Finset.sum_le_sum fun i hi => ?_
    have hrun := (Finset.mem_filter.1 hi).2
    have hb := ((L607.afsDrift_bounds hn i).2 hrun).2
    have hy1 := L607.one_le_afsPassHalf hn i
    have hcl := L607.afsClassStart_afsLen_le (afsPassHalf n i)
    have hk1 : 1 ≤ afsClassStart (g i) := L607.one_le_afsClassStart (L607.one_le_afsLen hy1)
    have hle : (afsClassStart (g i) : ℝ) ≤ afsPassHalf n i := by exact_mod_cast hcl
    have hpos : (0 : ℝ) < afsClassStart (g i) := by exact_mod_cast hk1
    exact hb.le.trans (div_le_div_of_nonneg_left (by norm_num) hpos hle)
  rw [← Finset.sum_fiberwise_of_maps_to' hmaps (fun k => 3 / (afsClassStart k : ℝ))] at h1
  refine h1.trans (Finset.sum_le_sum fun k _ => ?_)
  rw [Finset.sum_const, nsmul_eq_mul]
  refine le_trans ?_ (occupancy_cost_le hn hdiv k)
  refine mul_le_mul_of_nonneg_right ?_ (by positivity)
  -- the fiber is a set of drift-carrying passes in class `k`
  have hWs := L607.afsPassOccupancy_le_afsClassSize hn hdiv k
  have hne : afsPassOccupancy n k ≠ ⊤ := ne_top_of_le_ne_top (ENat.natCast_ne_top _) hWs
  have hsub : ((P.filter (fun i => g i = k) : Finset ℕ) : Set ℕ) ⊆
      {i : ℕ | 1 ≤ afsPassRun n i ∧ afsLen (afsPassHalf n i) = k} := by
    intro i hi
    have hi' := Finset.mem_filter.1 (Finset.mem_coe.1 hi)
    exact ⟨(Finset.mem_filter.1 hi'.1).2, hi'.2⟩
  have hc := Set.encard_le_encard hsub
  rw [Set.encard_coe_eq_coe_finsetCard] at hc
  have := ENat.toNat_le_toNat hc hne
  rw [ENat.toNat_natCast] at this
  exact_mod_cast this

/-! ### The budget total: an exact head, a geometric middle, a telescoping tail -/

/-- Below `K`, one class costs at most `3/2 + (9/4)(2/3)^k` (`s_k = ⌈n_k/2⌉`,
`n_k ≥ r^(k-1)`). -/
private theorem uniform_head_term_le {k : ℕ} (hk : 1 ≤ k) :
    3 * (afsClassSize k : ℝ) / afsClassStart k ≤ 3 / 2 + 9 / 4 * (2 / 3 : ℝ) ^ k := by
  have hs : 2 * afsClassSize k ≤ afsClassStart k + 1 := by
    rw [L607.afsClassSize_eq hk]
    omega
  have hsr : 2 * (afsClassSize k : ℝ) ≤ afsClassStart k + 1 := by exact_mod_cast hs
  have hN := (L607.afsClassStart_bounds hk).1
  have hNpos : (0 : ℝ) < afsClassStart k := by
    exact_mod_cast L607.one_le_afsClassStart hk
  have hx : (2 / 3 : ℝ) ≤ (afsClassStart k : ℝ) * (2 / 3) ^ k := by
    obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
    have e : ((3 : ℝ) / 2) ^ (j + 1 - 1) * (2 / 3) ^ (j + 1) = 2 / 3 := by
      rw [Nat.add_sub_cancel, pow_succ, ← mul_assoc, ← mul_pow]
      norm_num
    have := mul_le_mul_of_nonneg_right hN (show (0 : ℝ) ≤ (2 / 3) ^ (j + 1) by positivity)
    linarith
  rw [div_le_iff₀ hNpos]
  nlinarith

/-- `∑_{k<4000} 3 s_k / n_k ≤ 6000.99` (the exact value is `6000.918...`). -/
private theorem uniform_head_le :
    ∑ k ∈ Finset.range 4000, 3 * (afsClassSize k : ℝ) / afsClassStart k ≤ 600099 / 100 := by
  rw [← Finset.sum_range_add_sum_Ico _ (show 16 ≤ 4000 by norm_num)]
  have hmid : ∑ k ∈ Finset.Ico 16 4000, 3 * (afsClassSize k : ℝ) / afsClassStart k ≤
      3984 * (3 / 2) + 9 / 4 * ((2 / 3 : ℝ) ^ 16 / (1 - 2 / 3)) := by
    calc ∑ k ∈ Finset.Ico 16 4000, 3 * (afsClassSize k : ℝ) / afsClassStart k
        ≤ ∑ k ∈ Finset.Ico 16 4000, (3 / 2 + 9 / 4 * (2 / 3 : ℝ) ^ k) :=
          Finset.sum_le_sum fun k hk =>
            uniform_head_term_le (by have := (Finset.mem_Ico.1 hk).1; omega)
      _ = 3984 * (3 / 2) + 9 / 4 * ∑ k ∈ Finset.Ico 16 4000, (2 / 3 : ℝ) ^ k := by
          rw [Finset.sum_add_distrib, Finset.sum_const, Nat.card_Ico, ← Finset.mul_sum,
            nsmul_eq_mul]
          norm_num
      _ ≤ _ := by
          gcongr
          exact geom_sum_Ico_le_of_lt_one (by norm_num) (by norm_num)
  generalize ∑ k ∈ Finset.Ico 16 4000, 3 * (afsClassSize k : ℝ) / afsClassStart k = X
    at hmid ⊢
  have e0 : afsClassStart 0 = 0 := rfl
  have e1 : afsClassStart 1 = 1 := rfl
  have e2 : afsClassStart 2 = 2 := rfl
  have e3 : afsClassStart 3 = 3 := rfl
  have e4 : afsClassStart 4 = 5 := rfl
  have e5 : afsClassStart 5 = 8 := rfl
  have e6 : afsClassStart 6 = 12 := rfl
  have e7 : afsClassStart 7 = 18 := rfl
  have e8 : afsClassStart 8 = 27 := rfl
  have e9 : afsClassStart 9 = 41 := rfl
  have e10 : afsClassStart 10 = 62 := rfl
  have e11 : afsClassStart 11 = 93 := rfl
  have e12 : afsClassStart 12 = 140 := rfl
  have e13 : afsClassStart 13 = 210 := rfl
  have e14 : afsClassStart 14 = 315 := rfl
  have e15 : afsClassStart 15 = 473 := rfl
  have e16 : afsClassStart 16 = 710 := rfl
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, afsClassSize, e0, e1, e2, e3, e4,
    e5, e6, e7, e8, e9, e10, e11, e12, e13, e14, e15, e16]
  norm_num at hmid ⊢
  linarith

/-- `∑_{4000 ≤ k < 4000 + m} 1/k^2 ≤ 1/3999 - 1/(3999 + m)`. -/
private theorem uniform_tail_le (m : ℕ) :
    ∑ k ∈ Finset.Ico 4000 (4000 + m), 1 / (k : ℝ) ^ 2 ≤
      1 / 3999 - 1 / (3999 + (m : ℝ)) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [show 4000 + (m + 1) = 4000 + m + 1 by omega,
      Finset.sum_Ico_succ_top (show 4000 ≤ 4000 + m by omega)]
    have hstep : 1 / ((4000 + m : ℕ) : ℝ) ^ 2 ≤
        1 / (3999 + (m : ℝ)) - 1 / (3999 + ((m + 1 : ℕ) : ℝ)) := by
      have ha : (0 : ℝ) < 3999 + m := by positivity
      have e1 : ((4000 + m : ℕ) : ℝ) = 3999 + m + 1 := by push_cast; ring
      have e2 : (3999 : ℝ) + ((m + 1 : ℕ) : ℝ) = 3999 + m + 1 := by push_cast; ring
      rw [e1, e2]
      generalize (3999 : ℝ) + m = a at ha ⊢
      rw [div_sub_div _ _ ha.ne' (by positivity), div_le_div_iff₀ (by positivity) (by positivity)]
      nlinarith
    linarith

/-- Every partial budget sum is below `6001`. -/
theorem budget_sum_le (K : ℕ) :
    ∑ k ∈ Finset.range K, driftBudget k ≤ 600099 / 100 + 3 / 3999 := by
  have hK : ∑ k ∈ Finset.range K, driftBudget k ≤
      ∑ k ∈ Finset.range (4000 + K), driftBudget k :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_subset_range.2 (by omega))
      (fun k _ _ => driftBudget_nonneg k)
  refine hK.trans ?_
  rw [← Finset.sum_range_add_sum_Ico _ (show 4000 ≤ 4000 + K by omega)]
  have hhead : ∑ k ∈ Finset.range 4000, driftBudget k =
      ∑ k ∈ Finset.range 4000, 3 * (afsClassSize k : ℝ) / afsClassStart k :=
    Finset.sum_congr rfl fun k hk => ite_eq_left (Finset.mem_range.1 hk)
  have htail : ∑ k ∈ Finset.Ico 4000 (4000 + K), driftBudget k =
      3 * ∑ k ∈ Finset.Ico 4000 (4000 + K), 1 / (k : ℝ) ^ 2 := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k hk => ?_
    rw [driftBudget, ite_eq_right (by have := (Finset.mem_Ico.1 hk).1; omega)]
    ring
  rw [hhead, htail]
  have h1 := uniform_head_le
  have h2 := uniform_tail_le K
  have h3 : (0 : ℝ) ≤ 1 / (3999 + (K : ℝ)) :=
    div_nonneg zero_le_one (by have := K.cast_nonneg (α := ℝ); linarith)
  linarith

/-! ### N23**: the drift, discrepancy and gap bounds -/

/-- `∑_i d_i ≤ 6000.99 + 3/3999 < 6001` on a divergent orbit. -/
theorem drift_tsum_le {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n) :
    ∑' i, afsDrift n i ≤ 600099 / 100 + 3 / 3999 :=
  Real.tsum_le_of_sum_range_le (L607.afsDrift_nonneg hn) fun N => by
    obtain ⟨K, hK⟩ := driftSum_le_budget hn hdiv N
    exact hK.trans (budget_sum_le K)

/-- `log_r(1 + 1/x) ≤ 1` for `x ≥ 2`. -/
private theorem uniform_logb_le_one {x : ℕ} (hx : 2 ≤ x) :
    Real.logb (3 / 2) (1 + 1 / (x : ℝ)) ≤ 1 := by
  have hxr : (2 : ℝ) ≤ x := by exact_mod_cast hx
  have h1 : 1 / (x : ℝ) ≤ 1 / 2 := one_div_le_one_div_of_le (by norm_num) hxr
  calc Real.logb (3 / 2) (1 + 1 / (x : ℝ)) ≤ Real.logb (3 / 2) (3 / 2) :=
        Real.logb_le_logb_of_le (by norm_num) (by positivity) (by linarith)
    _ = 1 := Real.logb_self_eq_one (by norm_num)

/-- `r^(-min(a, b)) ≤ (2/3)^a + (2/3)^b`. -/
private theorem uniform_zpow_min_le (a b : ℕ) :
    ((3 : ℝ) / 2) ^ (-(min a b : ℤ)) ≤ (2 / 3 : ℝ) ^ a + (2 / 3 : ℝ) ^ b := by
  have e : ∀ m : ℕ, ((3 : ℝ) / 2) ^ (-(m : ℤ)) = (2 / 3 : ℝ) ^ m := fun m => by
    rw [zpow_neg, zpow_natCast, ← inv_pow]
    norm_num
  rcases le_total a b with h | h
  · rw [min_eq_left (by exact_mod_cast h), e]
    have : (0 : ℝ) ≤ (2 / 3) ^ b := by positivity
    linarith
  · rw [min_eq_right (by exact_mod_cast h), e]
    have : (0 : ℝ) ≤ (2 / 3) ^ a := by positivity
    linarith

/-- Distinct positive heights carry at most `∑_{j ≥ 1} (2/3)^j = 2`. -/
private theorem uniform_geom_injective_le {f : ℕ → ℕ} (hf : Function.Injective f)
    (h1 : ∀ l, 1 ≤ f l) (L : ℕ) : ∑ l ∈ Finset.range L, (2 / 3 : ℝ) ^ f l ≤ 2 := by
  classical
  rw [← Finset.sum_image (f := fun x => (2 / 3 : ℝ) ^ x) (fun _ _ _ _ h => hf h)]
  have hsub : (Finset.range L).image f ⊆ Finset.Ico 1 ((Finset.range L).sup f + 1) := by
    intro x hx
    obtain ⟨l, hl, rfl⟩ := Finset.mem_image.1 hx
    have := Finset.le_sup (f := f) hl
    exact Finset.mem_Ico.2 ⟨h1 l, by omega⟩
  calc ∑ x ∈ (Finset.range L).image f, (2 / 3 : ℝ) ^ x
      ≤ ∑ x ∈ Finset.Ico 1 ((Finset.range L).sup f + 1), (2 / 3 : ℝ) ^ x :=
        Finset.sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => by positivity)
    _ ≤ (2 / 3 : ℝ) ^ 1 / (1 - 2 / 3) :=
        geom_sum_Ico_le_of_lt_one (by norm_num) (by norm_num)
    _ = 2 := by norm_num

/-- On a divergent orbit distinct passes have distinct sources. -/
private theorem uniform_source_injective {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n) :
    Function.Injective (afsPassSource n) := fun i j h =>
  L607.afsPassHalf_injective_of_divergent hn hdiv (by unfold afsPassHalf; rw [h])

/-- The drift blocks between consecutive hits are disjoint: their total up to hit `L` is at
most the drift spent before pass `hitPass n L`. -/
private theorem uniform_blocks_le {n : ℕ} (hn : 1 ≤ n)
    (hH : {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite) (L : ℕ) :
    ∑ l ∈ Finset.range L, ∑ j ∈ Finset.Ico (L607.hitPass n l + 1) (L607.hitPass n (l + 1)),
        afsDrift n j ≤ ∑ j ∈ Finset.range (L607.hitPass n L), afsDrift n j := by
  have hnn := L607.afsDrift_nonneg hn
  induction L with
  | zero => exact Finset.sum_nonneg fun j _ => hnn j
  | succ L ih =>
    have hmono := (L607.hitPass_strictMono hH).monotone (Nat.le_succ L)
    rw [Finset.sum_range_succ, ← Finset.sum_range_add_sum_Ico _ hmono]
    have : ∑ j ∈ Finset.Ico (L607.hitPass n L + 1) (L607.hitPass n (L + 1)), afsDrift n j ≤
        ∑ j ∈ Finset.Ico (L607.hitPass n L) (L607.hitPass n (L + 1)), afsDrift n j :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.Ico_subset_Ico (by omega) le_rfl)
        (fun j _ _ => hnn j)
    linarith

/-- **N23\*\* (absolute drift and discrepancy bounds)**: `∑ d_i < 6001`, `|D_N| < 6003`,
and on the boundary-hit arm `∑ ||M_l alpha|| < 6001 + 4C < 6033`. -/
theorem uniformBounds_holds : uniformBounds := by
  intro n hn hdiv
  have hs := drift_summable hn hdiv
  have hnn := L607.afsDrift_nonneg hn
  have htsum := drift_tsum_le hn hdiv
  have hlt : ∑' i, afsDrift n i < 6001 := by linarith
  have hpart : ∀ N, afsDriftSum n N ≤ ∑' i, afsDrift n i := fun N =>
    hs.sum_le_tsum (Finset.range N) (fun i _ => hnn i)
  refine ⟨hs, hlt, fun N => ?_, fun hH => ?_⟩
  · obtain ⟨hlo, hhi⟩ := (L607.conservation_holds.1 n hn).2.1 N
    have h0 := uniform_logb_le_one (L607.two_le_afsPassSource hn 0)
    have hN := uniform_logb_le_one (L607.two_le_afsPassSource hn N)
    have hD0 : 0 ≤ afsDriftSum n N := Finset.sum_nonneg fun i _ => hnn i
    have hDN := hpart N
    rw [abs_lt]
    constructor <;> linarith
  · -- the per-gap bound, with the exit and hit heights split off
    set A : ℕ → ℕ := fun l => afsLen (afsPassSource n (L607.hitPass n l + 1)) with hA
    set B : ℕ → ℕ := fun l => afsLen (afsPassSource n (L607.hitPass n (l + 1))) with hB
    have hsrc := uniform_source_injective hn hdiv
    have hAinj : Function.Injective A := by
      intro l l' h
      have hx : afsPassSource n (L607.hitPass n l + 1) =
          afsPassSource n (L607.hitPass n l' + 1) := by
        rw [(L607.exit_afsPassSource hn hdiv hH l).1, (L607.exit_afsPassSource hn hdiv hH l').1]
        exact congrArg afsClassStart h
      have := hsrc hx
      exact (L607.hitPass_strictMono hH).injective (by omega)
    have hBinj : Function.Injective B := by
      intro l l' h
      have hx : afsPassSource n (L607.hitPass n (l + 1)) =
          afsPassSource n (L607.hitPass n (l' + 1)) := by
        rw [(L607.thin_afsPassSource_height hdiv (L607.hitPass_mem hH (l + 1))).2,
          (L607.thin_afsPassSource_height hdiv (L607.hitPass_mem hH (l' + 1))).2]
        exact congrArg (fun m => 2 * afsClassStart (m - 1)) h
      have := (L607.hitPass_strictMono hH).injective (hsrc hx)
      omega
    have hA1 : ∀ l, 1 ≤ A l := fun l =>
      L607.one_le_afsLen (by have := L607.two_le_afsPassSource hn (L607.hitPass n l + 1); omega)
    have hB1 : ∀ l, 1 ≤ B l := fun l =>
      L607.one_le_afsLen
        (by have := L607.two_le_afsPassSource hn (L607.hitPass n (l + 1)); omega)
    have hC := L607.pinConst_lt
    have hC0 : 0 ≤ L607.pinConst := by
      have := L607.afsM_bounds.1
      have : 0 < Real.log (3 / 2) := Real.log_pos (by norm_num)
      unfold L607.pinConst
      positivity
    have hterm : ∀ l, afsDistZ ((L607.hitGap n l : ℝ) * afsAlpha) ≤
        ∑ j ∈ Finset.Ico (L607.hitPass n l + 1) (L607.hitPass n (l + 1)), afsDrift n j +
          L607.pinConst * ((2 / 3 : ℝ) ^ A l + (2 / 3 : ℝ) ^ B l) := fun l =>
      (L607.hitGap_distZ_le hn hdiv hH l).2.trans
        (by gcongr; exact uniform_zpow_min_le (A l) (B l))
    have hdz : ∀ l, 0 ≤ afsDistZ ((L607.hitGap n l : ℝ) * afsAlpha) := fun l => abs_nonneg _
    have hbound : ∀ L, ∑ l ∈ Finset.range L, afsDistZ ((L607.hitGap n l : ℝ) * afsAlpha) ≤
        ∑' i, afsDrift n i + 4 * L607.pinConst := by
      intro L
      have h1 := uniform_blocks_le hn hH L
      have h2 := hpart (L607.hitPass n L)
      have h3 := uniform_geom_injective_le hAinj hA1 L
      have h4 := uniform_geom_injective_le hBinj hB1 L
      calc ∑ l ∈ Finset.range L, afsDistZ ((L607.hitGap n l : ℝ) * afsAlpha)
          ≤ ∑ l ∈ Finset.range L,
              (∑ j ∈ Finset.Ico (L607.hitPass n l + 1) (L607.hitPass n (l + 1)), afsDrift n j +
                L607.pinConst * ((2 / 3 : ℝ) ^ A l + (2 / 3 : ℝ) ^ B l)) :=
            Finset.sum_le_sum fun l _ => hterm l
        _ = ∑ l ∈ Finset.range L,
              ∑ j ∈ Finset.Ico (L607.hitPass n l + 1) (L607.hitPass n (l + 1)), afsDrift n j +
            L607.pinConst * (∑ l ∈ Finset.range L, (2 / 3 : ℝ) ^ A l +
              ∑ l ∈ Finset.range L, (2 / 3 : ℝ) ^ B l) := by
            rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_add_distrib]
        _ ≤ ∑' i, afsDrift n i + L607.pinConst * (2 + 2) := by
            have : L607.pinConst * (∑ l ∈ Finset.range L, (2 / 3 : ℝ) ^ A l +
                ∑ l ∈ Finset.range L, (2 / 3 : ℝ) ^ B l) ≤ L607.pinConst * (2 + 2) :=
              mul_le_mul_of_nonneg_left (by linarith) hC0
            unfold afsDriftSum at h2
            linarith
        _ = ∑' i, afsDrift n i + 4 * L607.pinConst := by ring
    refine ⟨summable_of_sum_range_le hdz hbound, ?_⟩
    have := Real.tsum_le_of_sum_range_le hdz hbound
    linarith

/-! ### N23.1: the consequence cascade -/

/-- **N23.1 (the consequence cascade).** -/
theorem cascade_holds : cascade := by
  refine ⟨fun n hn hdiv h1 => ?_, fun n hn hdiv hH => ?_, fun n hn hdiv _ => ?_⟩
  · rcases L607.threeArm_holds.1 n hn hdiv h1 with h | h | h
    · exact Or.inl h
    · exact Or.inr h
    · exact absurd (driftArmEmpty_holds.1 n hn hdiv).2.2 h
  · exact ⟨drift_summable hn hdiv, ((uniformBounds_holds n hn hdiv).2.2.2 hH).1⟩
  · refine ⟨drift_summable hn hdiv, ?_⟩
    simpa only [add_comm] using tendsto_sum_nat_add (afsDrift n)

end Collatz.L608
