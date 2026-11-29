/-
Collatz/SpinePotential/L12965_BoundedOffsetExpansion/Proof.lean -- proof of
claim L12965.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L12965_bounded_offset_expansion
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The one-step substitution `t' + 3/4 = (lambda'/lambda)(t + 1/2)`
  (`offset_step`), telescoped over the interval by induction on `k`
  (`ratio_identity`).
* Each product factor equals `1 + 1/(4t + 2)`, so under `0 < t <= T` it
  is at least `1 + 1/(4T + 2)`; the endpoint factor is at least
  `(3/4)/(T + 3/4)` (`ratio_bound`).
* The canonical even tail follows the offset recursion
  (`tailOffset_succ`), so bounded tails give the forward bound with
  `T = B` and a uniform expansion (`bounded_to_expansion`).
* Conversely uniform expansion bounds each partial tail sum by a
  geometric series (`expansion_to_bounded`).
-/
import Collatz.SpinePotential.L12965_BoundedOffsetExpansion.Statement

namespace Collatz.L12965

theorem lam_succ (w : ℕ → Bool) (n : ℕ) :
    lam w (n + 1) = if w n then 3 / 2 * lam w n else lam w n / 2 := rfl

theorem lam_pos (w : ℕ → Bool) (n : ℕ) : 0 < lam w n := by
  induction n with
  | zero => simp [lam]
  | succ n ih =>
    rw [lam_succ]
    split_ifs
    · positivity
    · positivity

theorem lam_succ_ratio (w : ℕ → Bool) (n : ℕ) :
    lam w (n + 1) / lam w n = if w n then 3 / 2 else 1 / 2 := by
  have h := (lam_pos w n).ne'
  rw [lam_succ]
  split_ifs <;> field_simp

/-- `t' + 3/4 = (lambda'/lambda)(t + 1/2)` for either letter. -/
theorem offset_step {w : ℕ → Bool} {n : ℕ} {t : ℕ → ℝ} (ht : OffsetPath w n t)
    {v : ℕ} (hv : v < n) :
    t (v + 1) + 3 / 4 = lam w (v + 1) / lam w v * (t v + 1 / 2) := by
  rw [lam_succ_ratio, ht.1 v hv]
  split_ifs <;> ring

theorem ratio_identity : ratioIdentity := by
  intro w n t ht u k hk
  induction k with
  | zero =>
    have := (ht.2 u (by omega)).ne'
    have h2 : t u + 3 / 4 ≠ 0 := by have := ht.2 u (by omega); positivity
    simp [div_self (lam_pos w u).ne', div_self h2]
  | succ k ih =>
    have ih := ih (by omega)
    have hu := ht.2 (u + k) (by omega)
    have hu' := ht.2 u (by omega)
    have hstep := offset_step ht (v := u + k) (by omega)
    have hl := (lam_pos w (u + k)).ne'
    have hr : lam w (u + k + 1) / lam w u =
        lam w (u + k) / lam w u * (lam w (u + k + 1) / lam w (u + k)) := by
      field_simp
    have h1 : lam w (u + k + 1) / lam w (u + k) = (t (u + k + 1) + 3 / 4) / (t (u + k) + 1 / 2) := by
      rw [hstep]; field_simp
    rw [← add_assoc, hr, ih, h1, Finset.prod_Ico_succ_top (by omega)]
    generalize ∏ v ∈ Finset.Ico u (u + k), (t v + 3 / 4) / (t v + 1 / 2) = P
    have : t (u + k) + 3 / 4 ≠ 0 := by positivity
    have : t (u + k) + 1 / 2 ≠ 0 := by positivity
    have : t u + 3 / 4 ≠ 0 := by positivity
    field_simp

theorem ratio_bound : ratioBound := by
  intro w n t ht u k hk T hT
  rw [ratio_identity w n t ht u k hk]
  have hTpos : 0 < T := lt_of_lt_of_le (ht.2 u (by omega)) (hT u le_rfl (by omega))
  have hu := ht.2 u (by omega)
  have huT := hT u le_rfl (by omega)
  have hk' := ht.2 (u + k) hk
  have hprod : (1 + 1 / (4 * T + 2)) ^ k ≤
      ∏ v ∈ Finset.Ico u (u + k), (t v + 3 / 4) / (t v + 1 / 2) := by
    have : (1 + 1 / (4 * T + 2)) ^ k =
        ∏ v ∈ Finset.Ico u (u + k), (1 + 1 / (4 * T + 2)) := by
      simp
    rw [this]
    refine Finset.prod_le_prod₀ ?_ ?_
    · intro v _; positivity
    · intro v hv
      rw [Finset.mem_Ico] at hv
      have h0 := ht.2 v (by omega)
      have h1 := hT v hv.1 (by omega)
      have e : (t v + 3 / 4) / (t v + 1 / 2) = 1 + 1 / (4 * t v + 2) := by
        field_simp; ring
      rw [e]
      have : 1 / (4 * T + 2) ≤ 1 / (4 * t v + 2) := by
        apply one_div_le_one_div_of_le <;> linarith
      linarith
  have hend : (3 / 4) / (T + 3 / 4) ≤ (t (u + k) + 3 / 4) / (t u + 3 / 4) := by
    apply div_le_div₀ <;> linarith
  exact mul_le_mul hend hprod (by positivity) (by positivity)

/-- The summand of the canonical tail. -/
noncomputable def tailTerm (w : ℕ → Bool) (u v : ℕ) : ℝ :=
  if u ≤ v ∧ w v = false then 1 / lam w v else 0

theorem tailTerm_nonneg (w : ℕ → Bool) (u v : ℕ) : 0 ≤ tailTerm w u v := by
  unfold tailTerm
  have := lam_pos w v
  split_ifs <;> positivity

theorem tailTerm_split (w : ℕ → Bool) (u v : ℕ) :
    tailTerm w u v = tailTerm w (u + 1) v + if v = u ∧ w u = false then 1 / lam w u else 0 := by
  unfold tailTerm
  by_cases h : v = u
  · subst h; simp
  · have : (u ≤ v) ↔ (u + 1 ≤ v) := by omega
    simp [h, this]

theorem tailOffset_eq (w : ℕ → Bool) (u : ℕ) :
    tailOffset w u = lam w u * ∑' v, tailTerm w u v := rfl

theorem tailOffset_succ (w : ℕ → Bool) (u : ℕ) (h0 : 0 < tailOffset w u)
    (h1 : 0 < tailOffset w (u + 1)) :
    tailOffset w (u + 1) = if w u then 3 / 2 * tailOffset w u else (tailOffset w u - 1) / 2 := by
  have hs : ∀ u, 0 < tailOffset w u → Summable (tailTerm w u) := by
    intro u h
    by_contra hn
    have : ∑' v, tailTerm w u v = 0 := tsum_eq_zero_of_not_summable hn
    rw [tailOffset_eq, this] at h
    simp at h
  have s0 := hs u h0
  have s1 := hs (u + 1) h1
  have hsplit : ∑' v, tailTerm w u v =
      ∑' v, tailTerm w (u + 1) v + if w u = false then 1 / lam w u else 0 := by
    have hsing : ∑' v : ℕ, (if v = u ∧ w u = false then 1 / lam w u else 0) =
        if w u = false then 1 / lam w u else 0 := by
      by_cases hb : w u = false
      · simp [hb]
      · simp [hb]
    rw [← hsing, ← Summable.tsum_add s1 (by
      apply summable_of_ne_finset_zero (s := {u})
      intro v hv
      have : v ≠ u := by simpa using hv
      simp [this])]
    exact tsum_congr (tailTerm_split w u)
  have hl := lam_succ_ratio w u
  have hlp := (lam_pos w u).ne'
  have hlp1 := (lam_pos w (u + 1)).ne'
  rw [tailOffset_eq, tailOffset_eq] at *
  rw [hsplit]
  rcases hb : w u with _ | _
  · simp only [hb, Bool.false_eq_true, if_false] at hl ⊢
    have : lam w (u + 1) = lam w u / 2 := by
      field_simp at hl; linarith
    rw [this]
    simp only [Bool.false_eq_true, if_false, if_true] at *
    field_simp
    ring
  · simp only [hb, if_true] at hl ⊢
    have : lam w (u + 1) = 3 / 2 * lam w u := by
      field_simp at hl; linarith
    rw [this]
    simp
    ring

theorem tail_offsetPath (w : ℕ → Bool) (h : ∀ u, 0 < tailOffset w u) (n : ℕ) :
    OffsetPath w n (tailOffset w) :=
  ⟨fun v _ => tailOffset_succ w v (h v) (h (v + 1)), fun v _ => h v⟩

theorem bounded_to_expansion (w : ℕ → Bool) (h : ∀ u, 0 < tailOffset w u)
    (hB : ∃ B : ℝ, ∀ u, tailOffset w u ≤ B) :
    ∃ C ρ : ℝ, 0 < C ∧ 1 < ρ ∧ ∀ u k : ℕ, C * ρ ^ k ≤ lam w (u + k) / lam w u := by
  obtain ⟨B, hB⟩ := hB
  have hBpos : 0 < B := lt_of_lt_of_le (h 0) (hB 0)
  refine ⟨(3 / 4) / (B + 3 / 4), 1 + 1 / (4 * B + 2), by positivity, ?_, ?_⟩
  · have : 0 < 1 / (4 * B + 2) := by positivity
    linarith
  · intro u k
    exact ratio_bound w (u + k) (tailOffset w) (tail_offsetPath w h _) u k le_rfl B
      (fun v _ _ => hB v)

theorem expansion_to_bounded (w : ℕ → Bool) (h : ∀ u, 0 < tailOffset w u)
    (hE : ∃ C ρ : ℝ, 0 < C ∧ 1 < ρ ∧ ∀ u k : ℕ, C * ρ ^ k ≤ lam w (u + k) / lam w u) :
    ∃ B : ℝ, ∀ u, tailOffset w u ≤ B := by
  obtain ⟨C, ρ, hC, hρ, hE⟩ := hE
  have hr0 : 0 < ρ⁻¹ := by positivity
  have hr1 : ρ⁻¹ < 1 := inv_lt_one_of_one_lt₀ hρ
  refine ⟨C⁻¹ * (1 - ρ⁻¹)⁻¹, fun u => ?_⟩
  have hpt : ∀ v, lam w u * tailTerm w u v ≤ if u ≤ v then C⁻¹ * (ρ⁻¹) ^ (v - u) else 0 := by
    intro v
    unfold tailTerm
    by_cases hv : u ≤ v ∧ w v = false
    · rw [ite_cond_eq_true _ _ (eq_true hv), ite_cond_eq_true _ _ (eq_true hv.1)]
      have h1 := hE u (v - u)
      rw [Nat.add_sub_cancel' hv.1] at h1
      have hlu := lam_pos w u
      have hlv := lam_pos w v
      have h2 : lam w u * (1 / lam w v) = (lam w v / lam w u)⁻¹ := by
        field_simp
      rw [h2]
      calc (lam w v / lam w u)⁻¹ ≤ (C * ρ ^ (v - u))⁻¹ := inv_anti₀ (by positivity) h1
        _ = C⁻¹ * (ρ⁻¹) ^ (v - u) := by rw [mul_inv, inv_pow]
    · rw [ite_cond_eq_false _ _ (eq_false hv), mul_zero]
      split_ifs
      · positivity
      · exact le_rfl
  have hg0 : ∀ v, 0 ≤ (if u ≤ v then C⁻¹ * (ρ⁻¹) ^ (v - u) else 0) := by
    intro v; split_ifs <;> positivity
  have hgeo : ∀ N : ℕ, ∑ j ∈ Finset.range N, C⁻¹ * (ρ⁻¹) ^ j ≤ C⁻¹ * (1 - ρ⁻¹)⁻¹ := by
    intro N
    rw [← Finset.mul_sum]
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    calc ∑ j ∈ Finset.range N, (ρ⁻¹) ^ j ≤ ∑' j : ℕ, (ρ⁻¹) ^ j :=
          (summable_geometric_of_lt_one hr0.le hr1).sum_le_tsum _ (fun j _ => by positivity)
      _ = (1 - ρ⁻¹)⁻¹ := tsum_geometric_of_lt_one hr0.le hr1
  rw [tailOffset_eq, ← tsum_mul_left]
  apply Real.tsum_le_of_sum_range_le
  · intro v
    exact mul_nonneg (lam_pos w u).le (tailTerm_nonneg w u v)
  · intro N
    calc ∑ v ∈ Finset.range N, lam w u * tailTerm w u v
        ≤ ∑ v ∈ Finset.range N, (if u ≤ v then C⁻¹ * (ρ⁻¹) ^ (v - u) else 0) :=
          Finset.sum_le_sum fun v _ => hpt v
      _ = ∑ v ∈ (Finset.range N).filter (fun v => u ≤ v), C⁻¹ * (ρ⁻¹) ^ (v - u) := by
          rw [Finset.sum_filter]
      _ = ∑ j ∈ ((Finset.range N).filter (fun v => u ≤ v)).image (fun v => v - u),
            C⁻¹ * (ρ⁻¹) ^ j := by
          rw [Finset.sum_image]
          intro x hx y hy hxy
          simp only [Finset.coe_filter, Set.mem_setOf_eq] at hx hy
          have : x - u = y - u := hxy
          omega
      _ ≤ ∑ j ∈ Finset.range N, C⁻¹ * (ρ⁻¹) ^ j := by
          apply Finset.sum_le_sum_of_subset_of_nonneg
          · intro j hj
            simp only [Finset.mem_image, Finset.mem_filter, Finset.mem_range] at hj ⊢
            omega
          · intro j _ _; positivity
      _ ≤ _ := hgeo N

end Collatz.L12965

theorem Collatz.L12965.claim : Collatz.L12965.statement :=
  ⟨Collatz.L12965.ratio_identity, Collatz.L12965.ratio_bound,
    fun w h => ⟨Collatz.L12965.bounded_to_expansion w h,
      Collatz.L12965.expansion_to_bounded w h⟩⟩
