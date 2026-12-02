/-
Collatz/SpinePotential/L12965_BoundedOffsetExpansion/Proof.lean -- proof of
claim L12965.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L12965_bounded_offset_expansion
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Ratio identity: for either letter the recurrences give
  `lambda_(v+1) / lambda_v = (t_(v+1) + 3/4) / (t_v + 1/2)`, and induction
  on the interval length gives the product identity (`lam_pos`,
  `lam_step`, `ratio_identity`).
* Bounded offsets give expansion: with offsets bounded by `T`, each factor
  is at least `1 + 1/(4 T + 2)` and the endpoint quotient at least
  `(3/4)/(T + 3/4)` (`factor_lower`, `ratio_bound`).
* Expansion gives bounded offsets: positive canonical tails are summable,
  splitting off the first term gives the offset recurrence, and
  exponential growth bounds the `k`-th contribution to every tail by
  `C^(-1) rho^(-k)`, a geometric series (`evenTerm`, `shifted_tail`,
  `tail_path`, `bounded_iff_expansion`).
-/
import Collatz.SpinePotential.L12965_BoundedOffsetExpansion.Statement

namespace Collatz.L12965

open Collatz.L12965

private theorem lam_pos (w : ℕ → Bool) (v : ℕ) : 0 < lam w v := by
  induction v with
  | zero => norm_num [lam]
  | succ v ih =>
    rw [lam]
    split <;> positivity

private theorem lam_step {w : ℕ → Bool} {n : ℕ} {t : ℕ → ℝ}
    (ht : OffsetPath w n t) (v : ℕ) (hv : v < n) :
    lam w (v + 1) = (t (v + 1) + 3 / 4) / (t v + 1 / 2) * lam w v := by
  have hden : 0 < t v + 1 / 2 := by linarith [ht.2 v hv.le]
  rw [div_mul_eq_mul_div₀, eq_div_iff hden.ne', lam, ht.1 v hv]
  cases h : w v <;> simp <;> ring

private theorem ratio_identity : ratioIdentity := by
  intro w n t ht u k
  induction k with
  | zero =>
    intro hn
    have hu := ht.2 u (by simpa using hn)
    have hden : t u + 3 / 4 ≠ 0 := by positivity
    simp [(lam_pos w u).ne', hden]
  | succ k ih =>
    intro hn
    have hv : u + k < n := by omega
    rw [Nat.add_succ, Finset.prod_Ico_succ_top (show u ≤ u + k by omega),
      lam_step ht (u + k) hv, mul_div_assoc, ih hv.le]
    ring

private theorem factor_lower {x T : ℝ} (hx : 0 < x) (hxT : x ≤ T) :
    1 + 1 / (4 * T + 2) ≤ (x + 3 / 4) / (x + 1 / 2) := by
  calc
    1 + 1 / (4 * T + 2) ≤ 1 + 1 / (4 * x + 2) :=
      add_le_add le_rfl (one_div_le_one_div_of_le (by positivity) (by linarith))
    _ = (x + 3 / 4) / (x + 1 / 2) := by
      field_simp
      ring

private theorem ratio_bound : ratioBound := by
  intro w n t ht u k hn T hT
  have hu := ht.2 u (by omega)
  have hend := ht.2 (u + k) hn
  have huT := hT u le_rfl (by omega)
  have hTpos := hu.trans_le huT
  rw [ratio_identity w n t ht u k hn]
  apply mul_le_mul _ _ (by positivity) (by positivity)
  · exact div_le_div₀ (by positivity) (by linarith) (by positivity) (by linarith)
  · calc
      (1 + 1 / (4 * T + 2)) ^ k =
          ∏ _v ∈ Finset.Ico u (u + k), (1 + 1 / (4 * T + 2)) := by simp
      _ ≤ _ := by
        apply Finset.prod_le_prod₀ (fun _ _ => by positivity)
        intro v hv
        obtain ⟨hlo, hhi⟩ := Finset.mem_Ico.mp hv
        exact factor_lower (ht.2 v (by omega)) (hT v hlo hhi.le)

private noncomputable def evenTerm (w : ℕ → Bool) (v : ℕ) : ℝ :=
  if w v = false then 1 / lam w v else 0

private theorem shifted_tail (w : ℕ → Bool) (u : ℕ) (hu : 0 < tailOffset w u) :
    Summable (fun k => evenTerm w (u + k)) ∧
      tailOffset w u = lam w u * ∑' k, evenTerm w (u + k) := by
  let f (v : ℕ) : ℝ := if u ≤ v ∧ w v = false then 1 / lam w v else 0
  change 0 < lam w u * ∑' v, f v at hu
  have hf : Summable f := by
    by_contra h
    rw [tsum_eq_zero_of_not_summable h, mul_zero] at hu
    exact (lt_irrefl _) hu
  have hshift : (fun k => f (k + u)) = fun k => evenTerm w (u + k) := by
    funext k
    simp [f, evenTerm, Nat.add_comm k u]
  constructor
  · rw [← hshift]
    exact (summable_nat_add_iff u).2 hf
  · have hz : ∑ v ∈ Finset.range u, f v = 0 := by
      apply Finset.sum_eq_zero
      intro v hv
      simp [f, Nat.not_le.mpr (Finset.mem_range.mp hv)]
    change lam w u * (∑' v, f v) = _
    rw [← hf.sum_add_tsum_nat_add u, hz, zero_add, hshift]

private theorem tail_path (w : ℕ → Bool) (hpos : ∀ u, 0 < tailOffset w u)
    (n : ℕ) : OffsetPath w n (tailOffset w) := by
  refine ⟨?_, fun v _ => hpos v⟩
  intro v _
  obtain ⟨hs, hv⟩ := shifted_tail w v (hpos v)
  have hsplit : (∑' k, evenTerm w (v + k)) =
      evenTerm w v + ∑' k, evenTerm w ((v + 1) + k) := by
    simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using hs.tsum_eq_zero_add
  rw [(shifted_tail w (v + 1) (hpos _)).2, hv, hsplit]
  cases hw : w v <;> simp [lam, evenTerm, hw, mul_add, (lam_pos w v).ne', div_eq_mul_inv] <;> ring

private theorem bounded_iff_expansion : boundedIffExpansion := by
  intro w hpos
  constructor
  · rintro ⟨B, hB⟩
    have hBpos := (hpos 0).trans_le (hB 0)
    refine ⟨(3 / 4) / (B + 3 / 4), 1 + 1 / (4 * B + 2), by positivity, ?_, ?_⟩
    · exact lt_add_of_pos_right _ (by positivity)
    · intro u k
      exact ratio_bound w (u + k) (tailOffset w) (tail_path w hpos _) u k le_rfl B
        (fun v _ _ => hB v)
  · rintro ⟨C, ρ, hC, hρ, hgrowth⟩
    have hρpos : 0 < ρ := zero_lt_one.trans hρ
    have hgeom : Summable (fun k : ℕ => ρ⁻¹ ^ k) :=
      summable_geometric_of_lt_one (inv_nonneg.mpr hρpos.le) (inv_lt_one_of_one_lt₀ hρ)
    refine ⟨∑' k : ℕ, C⁻¹ * ρ⁻¹ ^ k, ?_⟩
    intro u
    obtain ⟨hs, hu⟩ := shifted_tail w u (hpos u)
    rw [hu, ← hs.tsum_mul_left (lam w u)]
    apply (hs.mul_left (lam w u)).tsum_le_tsum _ (hgeom.mul_left C⁻¹)
    intro k
    change lam w u * evenTerm w (u + k) ≤ C⁻¹ * ρ⁻¹ ^ k
    by_cases hw : w (u + k) = false
    · rw [evenTerm, ite_eq_left hw]
      have h := one_div_le_one_div_of_le (mul_pos hC (pow_pos hρpos k)) (hgrowth u k)
      simpa [div_eq_mul_inv, mul_comm] using h
    · rw [evenTerm, ite_eq_right hw, mul_zero]
      positivity

/-- Claim L12965. -/
theorem claim : statement :=
  ⟨ratio_identity, ratio_bound, bounded_iff_expansion⟩

end Collatz.L12965
