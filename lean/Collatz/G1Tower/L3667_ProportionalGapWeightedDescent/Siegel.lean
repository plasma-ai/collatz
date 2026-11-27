/-
Collatz/G1Tower/L3667_ProportionalGapWeightedDescent/Siegel.lean -- the weighted
box principle of claim L3667: a nonzero input of `S_h` with small coordinates and
small raw output.
-/
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.Height

namespace Collatz.L3667

open Polynomial Collatz.L3663 Collatz.L3650

/-! The box principle. -/

theorem abs_lin_le (y : Fin 3 × Fin 20 → ℤ) (b : Fin 3 × Fin 20 → ℤ) {X N : ℕ}
    (hy : ∀ p, |y p| ≤ X) (hb : ∀ p, |b p| ≤ N) : |∑ p, y p * b p| ≤ 60 * X * N := by
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  have : ∀ p ∈ (Finset.univ : Finset (Fin 3 × Fin 20)), |y p * b p| ≤ (X : ℤ) * N := fun p _ => by
    rw [abs_mul]; exact mul_le_mul (hy p) (hb p) (abs_nonneg _) (by positivity)
  refine (Finset.sum_le_sum this).trans (le_of_eq ?_)
  rw [Finset.sum_const, Finset.card_univ]
  simp; ring

theorem ediv_eq_abs_sub_lt {u v Y : ℤ} (hY : 0 < Y) (h : u / Y = v / Y) : |u - v| < Y := by
  have hu := Int.emod_def u Y
  have hv := Int.emod_def v Y
  have h1 := Int.emod_nonneg u hY.ne'
  have h2 := Int.emod_lt_of_pos u hY
  have h3 := Int.emod_nonneg v hY.ne'
  have h4 := Int.emod_lt_of_pos v hY
  have e : u - v = u % Y - v % Y := by rw [hu, hv, h]; ring
  rw [e, abs_lt]
  constructor <;> linarith

theorem card_box (X : ℕ) :
    (Fintype.piFinset fun _ : Fin 3 × Fin 20 => Finset.Icc (0 : ℤ) X).card = (X + 1) ^ 60 := by
  rw [Fintype.card_piFinset, Finset.prod_const, Int.card_Icc, Finset.card_univ]
  simp

theorem card_target (M q : ℕ) : ((Fintype.piFinset fun _ : Fin 5 => Finset.Icc (-(M : ℤ)) M) ×ˢ
    Finset.Icc (-((q : ℕ) : ℤ) - 1) ((q : ℕ) : ℤ)).card = (2 * M + 1) ^ 5 * (2 * q + 2) := by
  rw [Finset.card_product, Fintype.card_piFinset, Finset.prod_const, Int.card_Icc, Int.card_Icc,
    Finset.card_univ, Fintype.card_fin]
  congr 2 <;> omega

/-- The value range of the bucketed raw output. -/
theorem ediv_mem {u : ℤ} {Mc Y : ℕ} (hY : 0 < Y) (hu : |u| ≤ Mc) :
    -((Mc / Y : ℕ) : ℤ) - 1 ≤ u / Y ∧ u / Y ≤ ((Mc / Y : ℕ) : ℤ) := by
  have hYz : (0 : ℤ) < Y := by exact_mod_cast hY
  rw [abs_le] at hu
  have hqz : ((Mc / Y : ℕ) : ℤ) = (Mc : ℤ) / Y := Int.natCast_div Mc Y
  rw [hqz]
  constructor
  · have hq := Int.lt_ediv_add_one_mul_self (Mc : ℤ) hYz
    have h1 : (-((Mc : ℤ) / Y + 1)) * Y / Y ≤ u / Y := Int.ediv_le_ediv hYz (by nlinarith)
    rw [Int.mul_ediv_cancel _ hYz.ne'] at h1
    linarith
  · exact Int.ediv_le_ediv hYz hu.2

/-- The box principle: among the `(X+1)^60` inputs with coordinates in `[0, X]`, two have the same
five constraint values and the same raw output up to `Y`. -/
theorem box_principle (bz : Fin 5 → Fin 3 × Fin 20 → ℤ) (gz : Fin 3 × Fin 20 → ℤ) (N Nc X Y : ℕ)
    (hY : 0 < Y) (hb : ∀ ι p, |bz ι p| ≤ N) (hg : ∀ p, |gz p| ≤ Nc)
    (hcard : (2 * (60 * X * N) + 1) ^ 5 * (2 * (60 * X * Nc / Y) + 2) < (X + 1) ^ 60) :
    ∃ y : Fin 3 × Fin 20 → ℤ, y ≠ 0 ∧ (∀ p, |y p| ≤ X) ∧ (∀ ι, ∑ p, y p * bz ι p = 0) ∧
      |∑ p, y p * gz p| < Y := by
  classical
  have hYz : (0 : ℤ) < Y := by exact_mod_cast hY
  let F : (Fin 3 × Fin 20 → ℤ) → (Fin 5 → ℤ) × ℤ :=
    fun x => (fun ι => ∑ p, x p * bz ι p, (∑ p, x p * gz p) / (Y : ℤ))
  have hbox : ∀ x ∈ Fintype.piFinset (fun _ : Fin 3 × Fin 20 => Finset.Icc (0 : ℤ) X),
      ∀ p, |x p| ≤ X := by
    intro x hx p
    rw [Fintype.mem_piFinset] at hx
    have := Finset.mem_Icc.1 (hx p)
    rw [abs_le]; constructor <;> linarith
  have hmaps : Set.MapsTo F (Fintype.piFinset (fun _ : Fin 3 × Fin 20 => Finset.Icc (0 : ℤ) X))
      (((Fintype.piFinset fun _ : Fin 5 => Finset.Icc (-((60 * X * N : ℕ) : ℤ)) (60 * X * N : ℕ)) ×ˢ
        Finset.Icc (-(((60 * X * Nc) / Y : ℕ) : ℤ) - 1) (((60 * X * Nc) / Y : ℕ) : ℤ) :
          Finset ((Fin 5 → ℤ) × ℤ)) : Set ((Fin 5 → ℤ) × ℤ)) := by
    intro x hx
    have hxb := hbox x hx
    rw [Finset.coe_product, Set.mem_prod, Finset.mem_coe, Finset.mem_coe, Fintype.mem_piFinset]
    refine ⟨fun ι => ?_, ?_⟩
    · have := abs_lin_le x (bz ι) hxb (hb ι)
      rw [abs_le] at this
      rw [Finset.mem_Icc]
      exact ⟨by push_cast; linarith, by push_cast; linarith⟩
    · have hl := abs_lin_le x gz hxb hg
      rw [Finset.mem_Icc]
      exact ediv_mem hY (by push_cast; exact hl)
  have hlt : ((Fintype.piFinset fun _ : Fin 5 => Finset.Icc (-((60 * X * N : ℕ) : ℤ))
      (60 * X * N : ℕ)) ×ˢ Finset.Icc (-(((60 * X * Nc) / Y : ℕ) : ℤ) - 1)
        (((60 * X * Nc) / Y : ℕ) : ℤ)).card <
      (Fintype.piFinset (fun _ : Fin 3 × Fin 20 => Finset.Icc (0 : ℤ) X)).card := by
    rw [card_target, card_box]; exact hcard
  obtain ⟨x, hx, x', hx', hne, hF⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to hlt hmaps
  refine ⟨x - x', sub_ne_zero.2 hne, fun p => ?_, fun ι => ?_, ?_⟩
  · have h1 := Fintype.mem_piFinset.1 hx p
    have h2 := Fintype.mem_piFinset.1 hx' p
    rw [Finset.mem_Icc] at h1 h2
    rw [Pi.sub_apply, abs_le]; constructor <;> linarith
  · have := congrFun (congrArg Prod.fst hF) ι
    simp only [F] at this
    simp only [Pi.sub_apply, sub_mul, Finset.sum_sub_distrib, this, sub_self]
  · have := congrArg Prod.snd hF
    simp only [F] at this
    have := ediv_eq_abs_sub_lt hYz this
    simpa [Pi.sub_apply, sub_mul, Finset.sum_sub_distrib] using this

end Collatz.L3667
