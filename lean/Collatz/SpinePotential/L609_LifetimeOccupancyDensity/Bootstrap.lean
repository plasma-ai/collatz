/-
Collatz/SpinePotential/L609_LifetimeOccupancyDensity/Bootstrap.lean --
claim L609, N24: the occupancy bootstrap.

The induction runs generically in the sparsity factor `lam` and the base
`K2 > 4000`: if `closureStep lam K2 k` holds at every `k ≥ K2`, every
divergent positive orbit has `V_k < s_k lam^k` for every `k ≥ K2`
(`visitBound_of_closure`). The step feeds L608's pincer at `k` with the
low-region count `#{t : x_t < L_k}`, split by class: every value below
`L_k` lies in a class `j ≤ k'` (`capacityCut_le_classCover`); classes
below `min(4000, k'+1)` hold at most `n_min(4000,k'+1) - 1` lifetime
values (injectivity, piece A), classes `4000 ≤ j ≤ min(k', K2-1)` hold
fewer than `s_j/4000^2` each (N23*, telescoped: piece B), and classes
`K2 ≤ j ≤ k'` fall under the induction hypothesis (a geometric sum:
piece C). N24 itself is the instance `(199/200, 4078)`.
-/
import Collatz.SpinePotential.L609_LifetimeOccupancyDensity.Closure
import Collatz.SpinePotential.L608_OccupancyResiduePincer.Pincer
import Mathlib.Algebra.BigOperators.Intervals

namespace Collatz.L609

open Filter

/-! ### Class sizes and the capacity cut -/

/-- `r^(k-1)/2 ≤ s_k ≤ r^(k-1)` for `k ≥ 1`. -/
private theorem classSize_bounds {k : ℕ} (hk : 1 ≤ k) :
    ((3 : ℝ) / 2) ^ (k - 1) / 2 ≤ afsClassSize k ∧
      (afsClassSize k : ℝ) ≤ ((3 : ℝ) / 2) ^ (k - 1) := by
  have hb := L607.afsClassStart_bounds hk
  have hs := L607.afsClassSize_eq hk
  have h1 : (afsClassStart k : ℝ) ≤ 2 * afsClassSize k := by
    exact_mod_cast (show afsClassStart k ≤ 2 * afsClassSize k by omega)
  have h2 : (2 * afsClassSize k : ℝ) ≤ afsClassStart k + 1 := by
    exact_mod_cast (show 2 * afsClassSize k ≤ afsClassStart k + 1 by omega)
  constructor <;> linarith [hb.1, hb.2]

/-- Telescoping: `sum_(a ≤ j ≤ b) s_j = n_(b+1) - n_a`. -/
private theorem sum_afsClassSize {a : ℕ} : ∀ b : ℕ, a ≤ b + 1 →
    ∑ j ∈ Finset.Icc a b, (afsClassSize j : ℝ) = afsClassStart (b + 1) - afsClassStart a
  | 0, h => by
      rcases (show a = 0 ∨ a = 1 by omega) with rfl | rfl
      · simp [afsClassSize, afsClassStart]
      · simp
  | b + 1, h => by
      rcases Nat.lt_or_ge (b + 1) a with h' | h'
      · obtain rfl : a = b + 2 := by omega
        simp
      · rw [Finset.sum_Icc_succ_top h', sum_afsClassSize b (by omega), afsClassSize,
          Nat.cast_sub (L607.afsClassStart_strictMono.monotone (by omega))]
        ring

/-- Every value below `L_k` lies in a class `j ≤ k'`: `L_k ≤ n_(k'+1)`, certified by
`n_k^49 ≤ (2 r^(k-1))^49 ≤ r^(49(k-1)+200) ≤ r^(50k') ≤ n_(k'+1)^50`. -/
theorem capacityCut_le_classCover {k : ℕ} (hk : 1 ≤ k) :
    L608.capacityCut k ≤ afsClassStart (classCover k + 1) := by
  unfold L608.capacityCut
  apply Nat.sInf_le
  show afsClassStart k ^ 49 ≤ afsClassStart (classCover k + 1) ^ 50
  have h1 := (L607.afsClassStart_bounds hk).2
  have h2 := (L607.afsClassStart_bounds (show 1 ≤ classCover k + 1 by omega)).1
  rw [Nat.add_sub_cancel] at h2
  have he : 49 * (k - 1) + 200 ≤ 50 * classCover k := by unfold classCover; omega
  have hc : (0 : ℝ) ≤ afsClassStart k := Nat.cast_nonneg _
  have key : (afsClassStart k : ℝ) ^ 49 ≤ (afsClassStart (classCover k + 1) : ℝ) ^ 50 := by
    calc (afsClassStart k : ℝ) ^ 49 ≤ (2 * ((3 : ℝ) / 2) ^ (k - 1)) ^ 49 :=
          pow_le_pow_left₀ hc (by linarith) 49
      _ = 2 ^ 49 * ((3 : ℝ) / 2) ^ (49 * (k - 1)) := by
          rw [mul_pow, ← pow_mul, mul_comm (k - 1)]
      _ ≤ ((3 : ℝ) / 2) ^ 200 * ((3 : ℝ) / 2) ^ (49 * (k - 1)) := by
          gcongr; norm_num
      _ = ((3 : ℝ) / 2) ^ (49 * (k - 1) + 200) := by rw [pow_add, mul_comm]
      _ ≤ ((3 : ℝ) / 2) ^ (50 * classCover k) := pow_le_pow_right₀ (by norm_num) he
      _ = (((3 : ℝ) / 2) ^ classCover k) ^ 50 := by rw [← pow_mul, mul_comm]
      _ ≤ _ := pow_le_pow_left₀ (by positivity) h2 50
  exact_mod_cast key

/-! ### Counting orbit times by class -/

/-- A finite union's `encard` is at most the sum. -/
private theorem encard_biUnion_le_sum {ι α : Type*} (s : Finset ι) (f : ι → Set α) :
    (⋃ i ∈ s, f i).encard ≤ ∑ i ∈ s, (f i).encard := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.set_biUnion_insert, Finset.sum_insert ha]
    exact (Set.encard_union_le _ _).trans (by gcongr)

/-- Injectivity: a divergent positive orbit spends at most `M - 1` times below `M`. -/
private theorem encard_times_lt_le {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n)
    (M : ℕ) :
    {t : ℕ | collatzT^[t] n < M}.encard ≤ ((M - 1 : ℕ) : ℕ∞) := by
  have hinj := L607.iterate_injective_of_divergent hdiv
  calc {t : ℕ | collatzT^[t] n < M}.encard
      = ((fun t => collatzT^[t] n) '' {t : ℕ | collatzT^[t] n < M}).encard :=
        (hinj.encard_image _).symm
    _ ≤ ((Finset.Ico 1 M : Finset ℕ) : Set ℕ).encard := by
        apply Set.encard_le_encard
        rintro _ ⟨t, ht, rfl⟩
        simp only [Finset.coe_Ico, Set.mem_Ico]
        exact ⟨L607.one_le_iterate hn t, ht⟩
    _ = ((M - 1 : ℕ) : ℕ∞) := by
        rw [Set.encard_coe_eq_coe_finsetCard, Nat.card_Ico]

/-- Times below `M ≤ n_(b+1)` are times below `n_a` or times in a class `a ≤ j ≤ b`. -/
private theorem times_lt_subset (n M a b : ℕ) (hM : M ≤ afsClassStart (b + 1)) :
    {t : ℕ | collatzT^[t] n < M} ⊆
      {t : ℕ | collatzT^[t] n < afsClassStart a} ∪
        ⋃ j ∈ Finset.Icc a b, {t : ℕ | afsLen (collatzT^[t] n) = j} := by
  intro t ht
  simp only [Set.mem_ofPred_eq] at ht
  have h0 := L607.afsClassStart_afsLen_le (collatzT^[t] n)
  have h1 := L607.lt_afsClassStart_afsLen_succ (collatzT^[t] n)
  have hlt : afsLen (collatzT^[t] n) ≤ b := by
    by_contra h
    have := L607.afsClassStart_strictMono.monotone
      (show b + 1 ≤ afsLen (collatzT^[t] n) by omega)
    omega
  by_cases ha : afsLen (collatzT^[t] n) < a
  · left
    have h2 := L607.afsClassStart_strictMono.monotone
      (show afsLen (collatzT^[t] n) + 1 ≤ a by omega)
    show collatzT^[t] n < afsClassStart a
    omega
  · right
    simp only [Set.mem_iUnion, Finset.mem_Icc, Set.mem_ofPred_eq]
    exact ⟨afsLen (collatzT^[t] n), ⟨by omega, hlt⟩, rfl⟩

/-- The class split of the low-region count: for a divergent positive orbit and
`M ≤ n_(b+1)`, `#{t : x_t < M} ≤ (n_a - 1) + sum_(a ≤ j ≤ b) V_j`, finite when the
`V_j` are. -/
theorem times_lt_count {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n) {M a b : ℕ}
    (ha : 1 ≤ a) (hM : M ≤ afsClassStart (b + 1))
    (hfin : ∀ j ∈ Finset.Icc a b, afsClassVisits n j ≠ ⊤) :
    {t : ℕ | collatzT^[t] n < M}.encard ≠ ⊤ ∧
      ({t : ℕ | collatzT^[t] n < M}.encard.toNat : ℝ) ≤
        (afsClassStart a : ℝ) - 1 +
          ∑ j ∈ Finset.Icc a b, ((afsClassVisits n j).toNat : ℝ) := by
  have key : {t : ℕ | collatzT^[t] n < M}.encard ≤
      ((afsClassStart a - 1 + ∑ j ∈ Finset.Icc a b, (afsClassVisits n j).toNat : ℕ) :
        ℕ∞) := by
    calc _ ≤ _ := Set.encard_le_encard (times_lt_subset n M a b hM)
      _ ≤ {t : ℕ | collatzT^[t] n < afsClassStart a}.encard +
            (⋃ j ∈ Finset.Icc a b, {t : ℕ | afsLen (collatzT^[t] n) = j}).encard :=
          Set.encard_union_le _ _
      _ ≤ ((afsClassStart a - 1 : ℕ) : ℕ∞) + ∑ j ∈ Finset.Icc a b, afsClassVisits n j :=
          add_le_add (encard_times_lt_le hn hdiv _) (encard_biUnion_le_sum _ _)
      _ = _ := by
          rw [Nat.cast_add, Nat.cast_sum]
          congr 1
          exact Finset.sum_congr rfl fun j hj => (ENat.natCast_toNat (hfin j hj)).symm
  refine ⟨ne_top_of_le_ne_top (ENat.natCast_ne_top _) key, ?_⟩
  have h := ENat.toNat_le_toNat key (ENat.natCast_ne_top _)
  rw [ENat.toNat_natCast] at h
  have h1 : 1 ≤ afsClassStart a := L607.one_le_afsClassStart ha
  calc _ ≤ ((afsClassStart a - 1 + ∑ j ∈ Finset.Icc a b, (afsClassVisits n j).toNat : ℕ) :
          ℝ) := by
        exact_mod_cast h
    _ = _ := by push_cast [Nat.cast_sub h1]; ring

/-! ### The three tiers -/

/-- `sum_(a ≤ j ≤ b) q^j ≤ (q/(q-1)) q^b` for `q > 1`. -/
private theorem geom_sum_Icc_le {q : ℝ} (hq : 1 < q) (a b : ℕ) :
    ∑ j ∈ Finset.Icc a b, q ^ j ≤ q / (q - 1) * q ^ b := by
  calc ∑ j ∈ Finset.Icc a b, q ^ j ≤ ∑ j ∈ Finset.range (b + 1), q ^ j :=
        Finset.sum_le_sum_of_subset_of_nonneg
          (fun j hj => by simp only [Finset.mem_Icc] at hj; simp only [Finset.mem_range]; omega)
          (fun _ _ _ => by positivity)
    _ = (q ^ (b + 1) - 1) / (q - 1) := geom_sum_eq hq.ne' _
    _ ≤ q / (q - 1) * q ^ b := by
        rw [div_mul_eq_mul_div, pow_succ, mul_comm q]
        exact div_le_div_of_nonneg_right (by linarith) (by linarith)

/-- The induction tier: classes `a ≤ j ≤ b` under `V_j < s_j lam^j` hold at most
`(2/3)(rl/(rl-1)) rl^b` visits, `rl = r lam`. -/
theorem tier_induction_le {n : ℕ} {lam : ℝ} (hlam : 0 < lam) (hrl : 1 < 3 / 2 * lam)
    {a b : ℕ} (ha : 1 ≤ a) (hV : ∀ j ∈ Finset.Icc a b, VisitBound n lam j) :
    ∑ j ∈ Finset.Icc a b, ((afsClassVisits n j).toNat : ℝ) ≤
      2 / 3 * ((3 / 2 * lam) / (3 / 2 * lam - 1) * (3 / 2 * lam) ^ b) := by
  calc _ ≤ ∑ j ∈ Finset.Icc a b, 2 / 3 * (3 / 2 * lam) ^ j := by
        refine Finset.sum_le_sum fun j hj => ?_
        have hj1 : 1 ≤ j := le_trans ha (Finset.mem_Icc.1 hj).1
        calc _ ≤ (afsClassSize j : ℝ) * lam ^ j := (hV j hj).2.le
          _ ≤ ((3 : ℝ) / 2) ^ (j - 1) * lam ^ j :=
              mul_le_mul_of_nonneg_right (classSize_bounds hj1).2 (by positivity)
          _ = 2 / 3 * (3 / 2 * lam) ^ j := by
              obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
              rw [Nat.add_sub_cancel, mul_pow, pow_succ]
              ring
    _ = 2 / 3 * ∑ j ∈ Finset.Icc a b, (3 / 2 * lam) ^ j := by rw [Finset.mul_sum]
    _ ≤ _ := mul_le_mul_of_nonneg_left (geom_sum_Icc_le hrl a b) (by norm_num)

/-- The N23\* tier: classes `4000 ≤ j ≤ b` hold at most `(n_(b+1) - n_4000)/4000^2`
visits. -/
private theorem tier_static_le {n : ℕ}
    (hvc : ∀ j : ℕ, 4000 ≤ j → afsClassVisits n j * ((j : ℕ∞) ^ 2) < afsClassSize j)
    {b : ℕ} (hb : 4000 ≤ b) :
    ∑ j ∈ Finset.Icc 4000 b, ((afsClassVisits n j).toNat : ℝ) ≤
      ((afsClassStart (b + 1) : ℝ) - afsClassStart 4000) / 4000 ^ 2 := by
  rw [← sum_afsClassSize b (by omega), Finset.sum_div]
  refine Finset.sum_le_sum fun j hj => ?_
  have hj : 4000 ≤ j := (Finset.mem_Icc.1 hj).1
  have h := hvc j hj
  have hne : afsClassVisits n j ≠ ⊤ := by
    intro htop
    rw [htop, ENat.top_mul (pow_ne_zero 2 (by exact_mod_cast (show j ≠ 0 by omega)))] at h
    exact not_top_lt h
  rw [← ENat.natCast_toNat hne] at h
  have h' : (afsClassVisits n j).toNat * j ^ 2 < afsClassSize j := by exact_mod_cast h
  have h'' : ((afsClassVisits n j).toNat : ℝ) * (j : ℝ) ^ 2 ≤ afsClassSize j := by
    exact_mod_cast h'.le
  have hj' : (4000 : ℝ) ^ 2 ≤ (j : ℝ) ^ 2 :=
    pow_le_pow_left₀ (by norm_num) (by exact_mod_cast hj) 2
  rw [le_div_iff₀ (by norm_num)]
  calc _ ≤ ((afsClassVisits n j).toNat : ℝ) * (j : ℝ) ^ 2 :=
        mul_le_mul_of_nonneg_left hj' (Nat.cast_nonneg _)
    _ ≤ _ := h''

/-- Splitting `[a, c]` at `b`. -/
private theorem sum_Icc_split (f : ℕ → ℝ) {a b c : ℕ} (hab : a ≤ b) (hb : 1 ≤ b)
    (hbc : b ≤ c + 1) :
    ∑ j ∈ Finset.Icc a c, f j =
      ∑ j ∈ Finset.Icc a (b - 1), f j + ∑ j ∈ Finset.Icc b c, f j := by
  rw [← Finset.sum_union]
  · congr 1
    ext j
    simp only [Finset.mem_union, Finset.mem_Icc]
    omega
  · rw [Finset.disjoint_left]
    intro j h1 h2
    simp only [Finset.mem_Icc] at h1 h2
    omega

/-! ### The induction step -/

/-- **The bootstrap step.** At `k ≥ K2 > 4000`, the pincer at `k`, N23\* and
`V_j < s_j lam^j` for `K2 ≤ j < k` give `V_k < s_k lam^k` whenever the four-piece closure
`closureStep lam K2 k` holds. -/
private theorem visitBound_step {lam : ℚ} {K2 k n : ℕ} (hlam : 0 < lam)
    (hrl : 1 < 3 / 2 * lam) (hK2 : 4000 < K2) (hk : K2 ≤ k) (hstep : closureStep lam K2 k)
    (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n)
    (hpin : afsClassVisits n k ≠ ⊤ ∧
      ((afsClassVisits n k).toNat : ℝ) ≤
        afsClassSize k * (197 / 200 : ℝ) ^ ((k + 1) / 2) + (197 / 100 : ℝ) ^ ((k + 1) / 2) +
          (((k + 1) / 2 : ℕ) : ℝ) *
            ({t : ℕ | collatzT^[t] n < L608.capacityCut k}.encard.toNat : ℝ))
    (hvc : ∀ j : ℕ, 4000 ≤ j → afsClassVisits n j * ((j : ℕ∞) ^ 2) < afsClassSize j)
    (IH : ∀ j : ℕ, K2 ≤ j → j < k → VisitBound n (lam : ℝ) j) :
    VisitBound n (lam : ℝ) k := by
  obtain ⟨hVfin, hpin⟩ := hpin
  have hk1 : 1 ≤ k := by omega
  set kp := classCover k with hkp_def
  have hkp : kp < k := by rw [hkp_def, classCover]; omega
  set A : ℚ := (afsClassStart (min 4000 (kp + 1)) : ℚ) - 1 with hA
  set B : ℚ := if 4000 ≤ min kp (K2 - 1) then
      ((afsClassStart (min kp (K2 - 1) + 1) : ℚ) - afsClassStart 4000) / 4000 ^ 2
    else 0 with hB
  set C : ℚ := if K2 ≤ kp then
      4 / 3 * ((3 / 2 * lam) / (3 / 2 * lam - 1)) * (3 / 2 * lam) ^ kp else 0 with hC
  obtain ⟨h1, h2, h3, h4⟩ :
      4 * (2 * (3 / 2 : ℚ) ^ (k - 1) * (197 / 200 : ℚ) ^ ((k + 1) / 2)) <
          (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k ∧
        4 * (197 / 100 : ℚ) ^ ((k + 1) / 2) < (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k ∧
        4 * ((k : ℚ) * (A + B)) < (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k ∧
        4 * ((k : ℚ) * C) < (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k := hstep
  have h1r : 4 * (2 * ((3 : ℝ) / 2) ^ (k - 1) * (197 / 200 : ℝ) ^ ((k + 1) / 2)) <
      ((3 : ℝ) / 2) ^ (k - 1) / 2 * (lam : ℝ) ^ k := by
    have h := (Rat.cast_lt (K := ℝ)).2 h1; push_cast at h; exact h
  have h2r : 4 * (197 / 100 : ℝ) ^ ((k + 1) / 2) <
      ((3 : ℝ) / 2) ^ (k - 1) / 2 * (lam : ℝ) ^ k := by
    have h := (Rat.cast_lt (K := ℝ)).2 h2; push_cast at h; exact h
  have h3r : 4 * ((k : ℝ) * ((A : ℝ) + (B : ℝ))) <
      ((3 : ℝ) / 2) ^ (k - 1) / 2 * (lam : ℝ) ^ k := by
    have h := (Rat.cast_lt (K := ℝ)).2 h3; push_cast at h; exact h
  have h4r : 4 * ((k : ℝ) * (C : ℝ)) <
      ((3 : ℝ) / 2) ^ (k - 1) / 2 * (lam : ℝ) ^ k := by
    have h := (Rat.cast_lt (K := ℝ)).2 h4; push_cast at h; exact h
  -- the low-region count, split by class
  have hfin : ∀ j ∈ Finset.Icc (min 4000 (kp + 1)) kp, afsClassVisits n j ≠ ⊤ := by
    intro j hj
    have hj4 : 4000 ≤ j := by simp only [Finset.mem_Icc] at hj; omega
    intro htop
    have h := hvc j hj4
    rw [htop, ENat.top_mul (pow_ne_zero 2 (by exact_mod_cast (show j ≠ 0 by omega)))] at h
    exact not_top_lt h
  obtain ⟨-, hcount⟩ := times_lt_count hn hdiv (M := L608.capacityCut k) (by omega)
    (capacityCut_le_classCover hk1) hfin
  set Λ : ℝ := ({t : ℕ | collatzT^[t] n < L608.capacityCut k}.encard.toNat : ℝ) with hΛ_def
  have hAr : (A : ℝ) = (afsClassStart (min 4000 (kp + 1)) : ℝ) - 1 := by
    rw [hA]; push_cast; ring
  have hrl' : (1 : ℝ) < 3 / 2 * (lam : ℝ) := by
    have h := (Rat.cast_lt (K := ℝ)).2 hrl; push_cast at h; exact h
  have hΛ : Λ ≤ (A : ℝ) + (B : ℝ) + (C : ℝ) := by
    rw [hAr]
    by_cases h4000 : 4000 ≤ kp
    · have hmin : min 4000 (kp + 1) = 4000 := by omega
      rw [hmin] at hcount ⊢
      by_cases hK : K2 ≤ kp
      · have hBr : (B : ℝ) =
            ((afsClassStart (K2 - 1 + 1) : ℝ) - afsClassStart 4000) / 4000 ^ 2 := by
          rw [hB, show min kp (K2 - 1) = K2 - 1 by omega]
          simp only [show 4000 ≤ K2 - 1 by omega, ↓reduceIte]
          push_cast; ring
        have hCr : (C : ℝ) = 4 / 3 * ((3 / 2 * (lam : ℝ)) / (3 / 2 * (lam : ℝ) - 1) *
            (3 / 2 * (lam : ℝ)) ^ kp) := by
          rw [hC]; simp only [hK, ↓reduceIte]; push_cast; ring
        rw [sum_Icc_split _ (show 4000 ≤ K2 by omega) (by omega) (by omega)] at hcount
        have hb := tier_static_le hvc (b := K2 - 1) (by omega)
        have hc := tier_induction_le (n := n) (by exact_mod_cast hlam) hrl' (a := K2) (b := kp)
          (by omega) (fun j hj => IH j (Finset.mem_Icc.1 hj).1 (by
            have := (Finset.mem_Icc.1 hj).2; omega))
        have hpos : 0 ≤
            (3 / 2 * (lam : ℝ)) / (3 / 2 * (lam : ℝ) - 1) * (3 / 2 * (lam : ℝ)) ^ kp := by
          have : 0 < 3 / 2 * (lam : ℝ) - 1 := by linarith
          positivity
        rw [hBr, hCr]
        linarith
      · have hBr : (B : ℝ) =
            ((afsClassStart (kp + 1) : ℝ) - afsClassStart 4000) / 4000 ^ 2 := by
          rw [hB, show min kp (K2 - 1) = kp by omega]
          simp only [h4000, ↓reduceIte]
          push_cast; ring
        have hCr : (C : ℝ) = 0 := by rw [hC]; simp only [hK, ↓reduceIte]; push_cast; ring
        have hb := tier_static_le hvc (b := kp) h4000
        rw [hBr, hCr]
        linarith
    · have hmin : min 4000 (kp + 1) = kp + 1 := by omega
      have hBr : (B : ℝ) = 0 := by
        rw [hB]
        simp only [show ¬ 4000 ≤ min kp (K2 - 1) by omega, ↓reduceIte]
        push_cast; ring
      have hCr : (C : ℝ) = 0 := by
        rw [hC]; simp only [show ¬ K2 ≤ kp by omega, ↓reduceIte]; push_cast; ring
      rw [hmin] at hcount ⊢
      rw [Finset.Icc_eq_empty (by omega), Finset.sum_empty] at hcount
      rw [hBr, hCr]
      linarith
  -- assemble the four pieces
  have hsk := classSize_bounds hk1
  have hρ : (0 : ℝ) ≤ (197 / 200 : ℝ) ^ ((k + 1) / 2) := by positivity
  have hr0 : (0 : ℝ) ≤ ((3 : ℝ) / 2) ^ (k - 1) := by positivity
  have hp1 : (afsClassSize k : ℝ) * (197 / 200 : ℝ) ^ ((k + 1) / 2) ≤
      2 * ((3 : ℝ) / 2) ^ (k - 1) * (197 / 200 : ℝ) ^ ((k + 1) / 2) :=
    mul_le_mul_of_nonneg_right (by linarith [hsk.2]) hρ
  have hΛ0 : (0 : ℝ) ≤ Λ := Nat.cast_nonneg _
  have hs : (((k + 1) / 2 : ℕ) : ℝ) ≤ k := by exact_mod_cast (show (k + 1) / 2 ≤ k by omega)
  have hp3 : (((k + 1) / 2 : ℕ) : ℝ) * Λ ≤ (k : ℝ) * ((A : ℝ) + B) + k * C := by
    calc _ ≤ (k : ℝ) * Λ := mul_le_mul_of_nonneg_right hs hΛ0
      _ ≤ k * ((A : ℝ) + B + C) := mul_le_mul_of_nonneg_left hΛ (Nat.cast_nonneg _)
      _ = _ := by ring
  have hbud :
      ((3 : ℝ) / 2) ^ (k - 1) / 2 * (lam : ℝ) ^ k ≤ afsClassSize k * (lam : ℝ) ^ k :=
    mul_le_mul_of_nonneg_right hsk.1 (pow_nonneg (by exact_mod_cast hlam.le) _)
  refine ⟨hVfin, ?_⟩
  linarith

/-- **The bootstrap induction.** If the closure holds at every `k ≥ K2 > 4000`, every
divergent positive orbit has `V_k < s_k lam^k` for every `k ≥ K2`. -/
private theorem visitBound_of_closure_aux {lam : ℚ} {K2 n : ℕ} (hlam : 0 < lam)
    (hrl : 1 < 3 / 2 * lam) (hK2 : 4000 < K2) (hcl : ∀ k : ℕ, K2 ≤ k → closureStep lam K2 k)
    (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n)
    (hpin : ∀ k : ℕ, 4000 ≤ k → afsClassVisits n k ≠ ⊤ ∧
      ((afsClassVisits n k).toNat : ℝ) ≤
        afsClassSize k * (197 / 200 : ℝ) ^ ((k + 1) / 2) + (197 / 100 : ℝ) ^ ((k + 1) / 2) +
          (((k + 1) / 2 : ℕ) : ℝ) *
            ({t : ℕ | collatzT^[t] n < L608.capacityCut k}.encard.toNat : ℝ))
    (hvc : ∀ j : ℕ, 4000 ≤ j → afsClassVisits n j * ((j : ℕ∞) ^ 2) < afsClassSize j) :
    ∀ k : ℕ, K2 ≤ k → VisitBound n (lam : ℝ) k := by
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    intro hk
    exact visitBound_step hlam hrl hK2 hk (hcl k hk) hn hdiv (hpin k (by omega)) hvc
      (fun j hj hjk => ih j hjk hj)

/-- **The bootstrap at any closing base.** If the closure holds at every `k ≥ K2 > 4000`
(and `r lam > 1`), every divergent positive orbit has `V_k < s_k lam^k` for every
`k ≥ K2`. -/
theorem visitBound_of_closure {lam : ℚ} {K2 : ℕ} (hlam : 0 < lam) (hrl : 1 < 3 / 2 * lam)
    (hK2 : 4000 < K2) (hcl : ∀ k : ℕ, K2 ≤ k → closureStep lam K2 k)
    {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n) :
    ∀ k : ℕ, K2 ≤ k → VisitBound n (lam : ℝ) k :=
  visitBound_of_closure_aux hlam hrl hK2 hcl hn hdiv
    (fun _ hk => ⟨(L608.classVisits_le_pincer hn hdiv hk).1,
      (L608.classVisits_le_pincer hn hdiv hk).2.2⟩)
    (L608.visitCount_holds n hn hdiv)

/-- **N24 (the occupancy bootstrap).** The closure holds at every `k ≥ 4078` (in
particular over the period `[4078, 4127]`), and every divergent positive orbit has
`V_k < s_k (199/200)^k` for every `k ≥ 4078`. -/
theorem bootstrap_holds : bootstrap := by
  have h := closureFacts_holds.1
  refine ⟨fun k hk _ => h k hk, h, fun n hn hdiv k hk => ?_⟩
  have hb := visitBound_of_closure (lam := 199 / 200) (by norm_num) (by norm_num) (by norm_num)
    h hn hdiv k hk
  rwa [show ((199 / 200 : ℚ) : ℝ) = 199 / 200 by norm_num] at hb

end Collatz.L609
