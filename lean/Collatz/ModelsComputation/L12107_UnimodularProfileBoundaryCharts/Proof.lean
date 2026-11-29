/-
Collatz/ModelsComputation/L12107_UnimodularProfileBoundaryCharts/Proof.lean
-- proof of claim L12107.

Wiki claim: wiki/theory/models_computation/burst_compression/L12107_unimodular_profile_boundary_charts
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The two charts are proved once, from abstract chart data on the
  normalized exponent matrix `ex` (`ChartData`): tight pivots, the
  quadratic growth `ex r (2s+δ) ≥ |r-s|(|r-s|-1)`, the neighbour
  conditions, and the tight windows. The generic theorem is
  `chartStatement_of`.
* The pivot minor: the balancing potential `gam` (twice the proof's
  `β`) strictly increases along every zero off-diagonal entry, so the
  minor is block triangular with identity blocks and has determinant
  one (`amat_det`); the explicit path-product inverse `Bm` has entries
  in `{0,1,-1}` because no two adjacent zero entries form a 2-cycle
  (`amat_mul_Bm`, `amat_inv`).
* The kernel basis: the free coordinate identity block with the pivot
  part `-A⁻¹ Θ_f` (`vv`); entries of magnitude at most two since every
  free column has at most two zero exponents (`count_le_two`,
  `vp_abs`); spanning by solving with `Bm` (`vv_span`).
* The formal lifts: over `ℤ⟦X⟧` the pivot block is invertible because
  its constant term has determinant one (`lift_exists`); the integral
  height bound follows from the weighted induction over order and the
  potential, with ratio `2/3` from the twice-balanced exponents
  (`xx_ge`, `wsum_le`, `coeff_bound`, `lift_height`). The elementary
  bounds are proved in place; no analytic convergence is used.
* The charts: row minima and the tight windows at the pivots come from
  the increment laws `bottom_step` / `top_step` (`pivot_min`); the
  closed forms of the pivot-column exponents (`bottomEx_cast`,
  `topEx_cast`) and their bit expansions next to the pivot
  (`bot_b1`-`bot_b6`, `top_t1`-`top_t6`) give the `ChartData` of the
  bottom and top charts (`bottom_chartData`, `top_chartData`), and
  `claim` composes the two.
-/
import Collatz.ModelsComputation.L12107_UnimodularProfileBoundaryCharts.Statement

namespace Collatz.L12107

/-! Generic chart data -/

/-- The increments of the balancing potential. -/
def incr (ex : ℕ → ℕ → ℕ) (δ t : ℕ) : ℤ :=
  (ex (t + 1) (2 * t + δ) : ℤ) - ex t (2 * (t + 1) + δ)

/-- The balancing potential `γ` (twice `β` of the proof). -/
def gam (ex : ℕ → ℕ → ℕ) (δ r : ℕ) : ℤ :=
  ∑ t ∈ Finset.range r, incr ex δ t

/-- The twice-balanced exponent of the entry `(r,s)`. -/
def xx (ex : ℕ → ℕ → ℕ) (δ r s : ℕ) : ℤ :=
  2 * (ex r (2 * s + δ) : ℤ) + gam ex δ s - gam ex δ r

structure ChartData (n δ : ℕ) (ex : ℕ → ℕ → ℕ) : Prop where
  hδ : δ ≤ 2
  h1 : ∀ r < n, ex r (2 * r + δ) = 0
  h2 : ∀ r s, r < n → s < n →
    (r - s) * (r - s - 1) ≤ ex r (2 * s + δ) ∧ (s - r) * (s - r - 1) ≤ ex r (2 * s + δ)
  h3 : ∀ r, r + 1 < n → 1 ≤ ex r (2 * (r + 1) + δ) + ex (r + 1) (2 * r + δ)
  h4 : ∀ r, r + 1 < n → ex r (2 * (r + 1) + δ) ≤ 2 ∧ ex (r + 1) (2 * r + δ) ≤ 2
  h5 : ∀ r, r + 2 < n →
    2 ≤ 2 * (ex r (2 * (r + 2) + δ) : ℤ) + (incr ex δ r + incr ex δ (r + 1)) ∧
    2 ≤ 2 * (ex (r + 2) (2 * r + δ) : ℤ) - (incr ex δ r + incr ex δ (r + 1))
  h6 : ∀ r < n, ∀ f < 2 * n + 1, ex r f = 0 → f ≤ 2 * r + δ + 2 ∧ 2 * r + δ ≤ f + 2

theorem sum_split {R : Type*} [AddCommMonoid R] (n δ : ℕ) (hδ : δ ≤ 2) (F : ℕ → R) :
    ∑ k ∈ Finset.range (2 * n + 1), F k =
      ∑ s ∈ Finset.range n, F (2 * s + δ) +
        ∑ f ∈ (Finset.range (2 * n + 1)).filter (IsFree n δ), F f := by
  classical
  rw [← Finset.sum_filter_add_sum_filter_not (Finset.range (2 * n + 1))
    (fun k => ∃ s < n, 2 * s + δ = k)]
  congr 1
  · have : (Finset.range (2 * n + 1)).filter (fun k => ∃ s < n, 2 * s + δ = k) =
        (Finset.range n).image (fun s => 2 * s + δ) := by
      ext k
      simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image]
      constructor
      · rintro ⟨-, s, hs, rfl⟩; exact ⟨s, hs, rfl⟩
      · rintro ⟨s, hs, rfl⟩; exact ⟨by omega, s, hs, rfl⟩
    rw [this, Finset.sum_image]
    intro a _ b _ h
    simp only at h
    omega
  · apply Finset.sum_congr _ (fun _ _ => rfl)
    ext k
    simp [IsFree]

theorem gam_succ (ex : ℕ → ℕ → ℕ) (δ r : ℕ) :
    gam ex δ (r + 1) = gam ex δ r + incr ex δ r := by
  simp [gam, Finset.sum_range_succ]

theorem incr_abs {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {t : ℕ}
    (ht : t + 1 < n) : |incr ex δ t| ≤ 2 := by
  have := hd.h4 t ht
  rw [abs_le]
  unfold incr
  constructor <;> omega

theorem gam_diff {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {r s : ℕ}
    (hrs : r ≤ s) (hs : s < n) : |gam ex δ s - gam ex δ r| ≤ 2 * ((s : ℤ) - r) := by
  induction s, hrs using Nat.le_induction with
  | base => simp
  | succ s hrs ih =>
    have h1 := ih (by omega)
    have h2 := incr_abs hd (t := s) (by omega)
    rw [gam_succ]
    rw [abs_le] at *
    push_cast
    constructor <;> linarith [h1.1, h1.2, h2.1, h2.2]

theorem xx_ge {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {r s : ℕ}
    (hr : r < n) (hs : s < n) (hne : r ≠ s) :
    ((if r < s then s - r else r - s : ℕ) : ℤ) ≤ xx ex δ r s := by
  rcases Nat.lt_or_gt_of_ne hne with h | h
  · rw [if_pos h]
    have hb := (hd.h2 r s hr hs).2
    have hg := gam_diff hd h.le hs
    rw [abs_le] at hg
    unfold xx
    by_cases h1 : s = r + 1
    · subst h1
      have := hd.h3 r hs
      rw [gam_succ]
      unfold incr
      omega
    by_cases h2 : s = r + 2
    · subst h2
      have := (hd.h5 r hs).1
      rw [gam_succ, gam_succ]
      push_cast
      omega
    · obtain ⟨d, rfl⟩ : ∃ d, s = r + 3 + d := ⟨s - r - 3, by omega⟩
      have e1 : r + 3 + d - r = 3 + d := by omega
      rw [e1] at hb ⊢
      have e2 : (3 + d - 1) = 2 + d := by omega
      rw [e2] at hb
      have hb' : (((3 + d) * (2 + d) : ℕ) : ℤ) ≤ (ex r (2 * (r + 3 + d) + δ) : ℤ) := by exact_mod_cast hb
      push_cast at hb' hg ⊢
      nlinarith [hg.1, hb']
  · rw [if_neg (by omega)]
    have hb := (hd.h2 r s hr hs).1
    have hg := gam_diff hd h.le hr
    rw [abs_le] at hg
    unfold xx
    by_cases h1 : r = s + 1
    · subst h1
      have := hd.h3 s hr
      rw [gam_succ]
      unfold incr
      omega
    by_cases h2 : r = s + 2
    · subst h2
      have := (hd.h5 s hr).2
      rw [gam_succ, gam_succ]
      push_cast
      omega
    · obtain ⟨d, rfl⟩ : ∃ d, r = s + 3 + d := ⟨r - s - 3, by omega⟩
      have e1 : s + 3 + d - s = 3 + d := by omega
      rw [e1] at hb ⊢
      have e2 : (3 + d - 1) = 2 + d := by omega
      rw [e2] at hb
      have hb' : (((3 + d) * (2 + d) : ℕ) : ℤ) ≤ (ex (s + 3 + d) (2 * s + δ) : ℤ) := by exact_mod_cast hb
      push_cast at hb' hg ⊢
      nlinarith [hg.2, hb']

theorem geom_quarter (m : ℕ) : ∑ k ∈ Finset.range m, ((1 : ℝ) / 4) ^ (k + 1) ≤ 1 / 3 := by
  have h : ∀ m : ℕ, ∑ k ∈ Finset.range m, ((1 : ℝ) / 4) ^ (k + 1) =
      1 / 3 - (1 / 3) * ((1 : ℝ) / 4) ^ m := by
    intro m
    induction m with
    | zero => simp
    | succ m ih => rw [Finset.sum_range_succ, ih]; ring
  rw [h]
  have : (0 : ℝ) ≤ (1 / 3) * ((1 : ℝ) / 4) ^ m := by positivity
  linarith

theorem xx_ge_pos {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {r s : ℕ}
    (hr : r < n) (hs : s < n) (hne : r ≠ s) :
    1 ≤ xx ex δ r s ∧ (if r < s then s - r else r - s) ≤ (xx ex δ r s).toNat := by
  have h := xx_ge hd hr hs hne
  have hpos : 1 ≤ (if r < s then s - r else r - s) := by
    split_ifs <;> omega
  constructor
  · omega
  · omega

theorem wsum_le {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {r : ℕ} (hr : r < n) :
    ∑ s ∈ (Finset.range n).erase r, ((1 : ℝ) / 4) ^ (xx ex δ r s).toNat ≤ 2 / 3 := by
  have hsplit : (Finset.range n).erase r = Finset.range r ∪ Finset.Ico (r + 1) n := by
    ext s
    simp only [Finset.mem_erase, Finset.mem_range, Finset.mem_union, Finset.mem_Ico]
    omega
  have hdisj : Disjoint (Finset.range r) (Finset.Ico (r + 1) n) := by
    rw [Finset.disjoint_left]
    intro s h1 h2
    simp only [Finset.mem_range, Finset.mem_Ico] at h1 h2
    omega
  rw [hsplit, Finset.sum_union hdisj]
  have hA : ∑ s ∈ Finset.range r, ((1 : ℝ) / 4) ^ (xx ex δ r s).toNat ≤
      ∑ k ∈ Finset.range r, ((1 : ℝ) / 4) ^ (k + 1) := by
    rw [← Finset.sum_range_reflect (fun k => ((1 : ℝ) / 4) ^ (k + 1)) r]
    apply Finset.sum_le_sum
    intro s hs
    simp only [Finset.mem_range] at hs
    have h := (xx_ge_pos hd hr (by omega : s < n) (by omega : r ≠ s)).2
    rw [if_neg (by omega)] at h
    have e : r - 1 - s + 1 = r - s := by omega
    simp only [e]
    exact pow_le_pow_of_le_one (by norm_num) (by norm_num) h
  have hB : ∑ s ∈ Finset.Ico (r + 1) n, ((1 : ℝ) / 4) ^ (xx ex δ r s).toNat ≤
      ∑ k ∈ Finset.range (n - (r + 1)), ((1 : ℝ) / 4) ^ (k + 1) := by
    rw [Finset.sum_Ico_eq_sum_range]
    apply Finset.sum_le_sum
    intro k hk
    simp only [Finset.mem_range] at hk
    have h := (xx_ge_pos hd hr (by omega : r + 1 + k < n) (by omega : r ≠ r + 1 + k)).2
    rw [if_pos (by omega)] at h
    have e : r + 1 + k - r = k + 1 := by omega
    rw [e] at h
    exact pow_le_pow_of_le_one (by norm_num) (by norm_num) h
  have := geom_quarter r
  have := geom_quarter (n - (r + 1))
  linarith

theorem coeff_eq {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex)
    (V : ℕ → PowerSeries ℤ) (c : ℕ)
    (hV : ∀ r < n, ∑ s ∈ Finset.range n, PowerSeries.X ^ ex r (2 * s + δ) * V s +
      PowerSeries.X ^ ex r c = 0)
    {r : ℕ} (hr : r < n) (e : ℕ) :
    PowerSeries.coeff e (V r) = -(if e = ex r c then 1 else 0) -
      ∑ s ∈ (Finset.range n).erase r,
        (if ex r (2 * s + δ) ≤ e then PowerSeries.coeff (e - ex r (2 * s + δ)) (V s) else 0) := by
  have h := congrArg (PowerSeries.coeff e) (hV r hr)
  rw [map_add, map_sum, map_zero, PowerSeries.coeff_X_pow] at h
  simp only [PowerSeries.coeff_X_pow_mul'] at h
  rw [← Finset.add_sum_erase _ _ (Finset.mem_range.2 hr), hd.h1 r hr] at h
  simp only [Nat.zero_le, if_true, Nat.sub_zero] at h
  linarith

theorem coeff_bound {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) (Γ : ℤ)
    (hΓ : ∀ r < n, gam ex δ r ≤ Γ)
    (V : ℕ → PowerSeries ℤ) (c : ℕ)
    (hV : ∀ r < n, ∑ s ∈ Finset.range n, PowerSeries.X ^ ex r (2 * s + δ) * V s +
      PowerSeries.X ^ ex r c = 0) :
    ∀ e, ∀ r < n, ((|PowerSeries.coeff e (V r)| : ℤ) : ℝ) ≤
      3 * 4 ^ (Γ - gam ex δ r).toNat * 16 ^ e := by
  intro e
  induction e using Nat.strong_induction_on with
  | _ e ihe =>
  suffices H : ∀ ρ, ∀ r < n, (Γ - gam ex δ r).toNat = ρ →
      ((|PowerSeries.coeff e (V r)| : ℤ) : ℝ) ≤ 3 * 4 ^ ρ * 16 ^ e by
    intro r hr
    exact H _ r hr rfl
  intro ρ
  induction ρ using Nat.strong_induction_on with
  | _ ρ ihρ =>
  intro r hr hρ
  have heq := coeff_eq hd V c hV hr e
  have h16 : ∀ k : ℕ, (16 : ℝ) ^ k = 4 ^ (2 * k) := fun k => by rw [pow_mul]; norm_num
  have hbig : (1 : ℝ) ≤ 4 ^ ρ * 16 ^ e := by
    apply one_le_mul_of_one_le_of_one_le <;> exact one_le_pow₀ (by norm_num)
  -- the bound on each neighbour term
  have hterm : ∀ s ∈ (Finset.range n).erase r,
      ((|(if ex r (2 * s + δ) ≤ e then PowerSeries.coeff (e - ex r (2 * s + δ)) (V s) else 0)| : ℤ) : ℝ) ≤
        3 * 4 ^ ρ * 16 ^ e * ((1 : ℝ) / 4) ^ (xx ex δ r s).toNat := by
    intro s hs
    simp only [Finset.mem_erase, Finset.mem_range] at hs
    obtain ⟨hsr, hsn⟩ := hs
    split_ifs with hb
    · obtain ⟨hx1, hx2⟩ := xx_ge_pos hd hr hsn (Ne.symm hsr)
      have hgs : gam ex δ s ≤ Γ := hΓ s hsn
      have hgr : gam ex δ r ≤ Γ := hΓ r hr
      have hIH : ((|PowerSeries.coeff (e - ex r (2 * s + δ)) (V s)| : ℤ) : ℝ) ≤
          3 * 4 ^ (Γ - gam ex δ s).toNat * 16 ^ (e - ex r (2 * s + δ)) := by
        by_cases hb0 : ex r (2 * s + δ) = 0
        · have hlt : (Γ - gam ex δ s).toNat < ρ := by
            have hxd : xx ex δ r s = 2 * (ex r (2 * s + δ) : ℤ) + gam ex δ s - gam ex δ r := rfl
            omega
          rw [hb0, Nat.sub_zero]
          exact ihρ _ hlt s hsn rfl
        · exact ihe _ (by omega) s hsn
      have key : (4 : ℝ) ^ (Γ - gam ex δ s).toNat * 4 ^ (2 * (e - ex r (2 * s + δ))) *
          4 ^ (xx ex δ r s).toNat = 4 ^ ρ * 4 ^ (2 * e) := by
        rw [← pow_add, ← pow_add, ← pow_add]
        congr 1
        have hxd : xx ex δ r s = 2 * (ex r (2 * s + δ) : ℤ) + gam ex δ s - gam ex δ r := rfl
        omega
      have h4 : (4 : ℝ) ^ (xx ex δ r s).toNat ≠ 0 := by positivity
      have : 3 * (4 : ℝ) ^ (Γ - gam ex δ s).toNat * 16 ^ (e - ex r (2 * s + δ)) =
          3 * 4 ^ ρ * 16 ^ e * ((1 : ℝ) / 4) ^ (xx ex δ r s).toNat := by
        rw [h16, h16, one_div, inv_pow, eq_mul_inv_iff_mul_eq₀ h4]
        calc 3 * (4 : ℝ) ^ (Γ - gam ex δ s).toNat * 4 ^ (2 * (e - ex r (2 * s + δ))) *
              4 ^ (xx ex δ r s).toNat
            = 3 * ((4 : ℝ) ^ (Γ - gam ex δ s).toNat * 4 ^ (2 * (e - ex r (2 * s + δ))) *
              4 ^ (xx ex δ r s).toNat) := by ring
          _ = 3 * (4 ^ ρ * 4 ^ (2 * e)) := by rw [key]
          _ = _ := by ring
      linarith
    · simp only [abs_zero, Int.cast_zero]
      positivity
  have hsum : ((|∑ s ∈ (Finset.range n).erase r,
        (if ex r (2 * s + δ) ≤ e then PowerSeries.coeff (e - ex r (2 * s + δ)) (V s) else 0)| : ℤ) : ℝ) ≤
      3 * 4 ^ ρ * 16 ^ e * (2 / 3) := by
    calc _ ≤ ((∑ s ∈ (Finset.range n).erase r,
          |(if ex r (2 * s + δ) ≤ e then PowerSeries.coeff (e - ex r (2 * s + δ)) (V s) else 0)| : ℤ) : ℝ) := by
          exact_mod_cast Finset.abs_sum_le_sum_abs _ _
      _ = ∑ s ∈ (Finset.range n).erase r,
          ((|(if ex r (2 * s + δ) ≤ e then PowerSeries.coeff (e - ex r (2 * s + δ)) (V s) else 0)| : ℤ) : ℝ) := by
          push_cast; rfl
      _ ≤ ∑ s ∈ (Finset.range n).erase r,
          3 * (4 : ℝ) ^ ρ * 16 ^ e * ((1 : ℝ) / 4) ^ (xx ex δ r s).toNat := Finset.sum_le_sum hterm
      _ = 3 * 4 ^ ρ * 16 ^ e * ∑ s ∈ (Finset.range n).erase r, ((1 : ℝ) / 4) ^ (xx ex δ r s).toNat := by
          rw [← Finset.mul_sum]
      _ ≤ _ := by
          apply mul_le_mul_of_nonneg_left (wsum_le hd hr)
          positivity
  have hone : ((|(if e = ex r c then (1 : ℤ) else 0)| : ℤ) : ℝ) ≤ 1 := by
    split_ifs <;> simp
  rw [heq]
  calc ((|-(if e = ex r c then (1 : ℤ) else 0) - ∑ s ∈ (Finset.range n).erase r,
        (if ex r (2 * s + δ) ≤ e then PowerSeries.coeff (e - ex r (2 * s + δ)) (V s) else 0)| : ℤ) : ℝ)
      ≤ ((|(if e = ex r c then (1 : ℤ) else 0)| + |∑ s ∈ (Finset.range n).erase r,
        (if ex r (2 * s + δ) ≤ e then PowerSeries.coeff (e - ex r (2 * s + δ)) (V s) else 0)| : ℤ) : ℝ) := by
        have := abs_sub (-(if e = ex r c then (1 : ℤ) else 0)) (∑ s ∈ (Finset.range n).erase r,
          (if ex r (2 * s + δ) ≤ e then PowerSeries.coeff (e - ex r (2 * s + δ)) (V s) else 0))
        rw [abs_neg] at this
        exact_mod_cast this
    _ ≤ 1 + 3 * 4 ^ ρ * 16 ^ e * (2 / 3) := by rw [Int.cast_add]; linarith
    _ ≤ _ := by linarith

/-! The pivot minor: determinant one and the explicit inverse -/

/-- The pivot minor read on natural-number indices (zero outside `n × n`). -/
def An (n δ : ℕ) (ex : ℕ → ℕ → ℕ) (r s : ℕ) : ℤ :=
  if r < n ∧ s < n then zeroEntry ex r (2 * s + δ) else 0

/-- The inverse of a path-shaped unipotent matrix, walking from the
column toward the row: the row-to-column products along the path. -/
def upB (A : ℕ → ℕ → ℤ) : ℕ → ℕ → ℤ
  | 0, _ => 1
  | d + 1, r => -A r (r + 1) * upB A d (r + 1)

def downB (A : ℕ → ℕ → ℤ) : ℕ → ℕ → ℤ
  | 0, _ => 1
  | d + 1, s => -A (s + d + 1) (s + d) * downB A d s

def Bm (A : ℕ → ℕ → ℤ) (r s : ℕ) : ℤ :=
  if r ≤ s then upB A (s - r) r else downB A (r - s) s

theorem An_diag {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {r : ℕ} (hr : r < n) :
    An n δ ex r r = 1 := by
  simp [An, zeroEntry, hd.h1 r hr, hr]

theorem An_01 (n δ : ℕ) (ex : ℕ → ℕ → ℕ) (r s : ℕ) : An n δ ex r s = 0 ∨ An n δ ex r s = 1 := by
  unfold An zeroEntry
  split_ifs <;> simp

theorem An_tri {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {r s : ℕ}
    (h : An n δ ex r s ≠ 0) : r ≤ s + 1 ∧ s ≤ r + 1 := by
  unfold An at h
  split_ifs at h with h1
  · unfold zeroEntry at h
    split_ifs at h with h2
    · have hb := hd.h2 r s h1.1 h1.2
      rw [h2] at hb
      have e1 : (r - s) * (r - s - 1) = 0 := Nat.le_zero.1 hb.1
      have e2 : (s - r) * (s - r - 1) = 0 := Nat.le_zero.1 hb.2
      rcases Nat.mul_eq_zero.1 e1 with e | e <;> rcases Nat.mul_eq_zero.1 e2 with f | f <;> omega
    · exact absurd rfl h
  · exact absurd rfl h

theorem An_cycle {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) (r : ℕ) :
    An n δ ex r (r + 1) * An n δ ex (r + 1) r = 0 := by
  by_cases h : r + 1 < n
  · have := hd.h3 r h
    have e1 : An n δ ex r (r + 1) = zeroEntry ex r (2 * (r + 1) + δ) := by
      unfold An
      rw [if_pos (And.intro (by omega) h)]
    have e2 : An n δ ex (r + 1) r = zeroEntry ex (r + 1) (2 * r + δ) := by
      unfold An
      rw [if_pos (And.intro h (by omega))]
    rw [e1, e2]
    unfold zeroEntry
    by_cases h1 : ex r (2 * (r + 1) + δ) = 0
    · by_cases h2 : ex (r + 1) (2 * r + δ) = 0
      · omega
      · simp [h2]
    · simp [h1]
  · unfold An
    rw [if_neg (by omega)]
    simp

theorem Bm_01 (A : ℕ → ℕ → ℤ) (hA : ∀ r s, A r s = 0 ∨ A r s = 1) (r s : ℕ) :
    Bm A r s = 0 ∨ Bm A r s = 1 ∨ Bm A r s = -1 := by
  have hup : ∀ d r, upB A d r = 0 ∨ upB A d r = 1 ∨ upB A d r = -1 := by
    intro d
    induction d with
    | zero => intro r; simp [upB]
    | succ d ih =>
      intro r
      simp only [upB]
      rcases hA r (r + 1) with h | h <;> rcases ih (r + 1) with h' | h' | h' <;> simp [h, h']
  have hdown : ∀ d s, downB A d s = 0 ∨ downB A d s = 1 ∨ downB A d s = -1 := by
    intro d
    induction d with
    | zero => intro s; simp [downB]
    | succ d ih =>
      intro s
      simp only [downB]
      rcases hA (s + d + 1) (s + d) with h | h <;> rcases ih s with h' | h' | h' <;> simp [h, h']
  unfold Bm
  split_ifs
  · exact hup _ _
  · exact hdown _ _

theorem Bm_diag (A : ℕ → ℕ → ℤ) (r : ℕ) : Bm A r r = 1 := by
  simp [Bm, upB]

theorem Bm_up (A : ℕ → ℕ → ℤ) {r s : ℕ} (h : r < s) :
    Bm A r s = -A r (r + 1) * Bm A (r + 1) s := by
  have e : s - r = (s - (r + 1)) + 1 := by omega
  unfold Bm
  rw [if_pos h.le, if_pos (by omega), e]
  simp [upB]

theorem Bm_down (A : ℕ → ℕ → ℤ) {r s : ℕ} (h : s < r) :
    Bm A r s = -A r (r - 1) * Bm A (r - 1) s := by
  unfold Bm
  rw [if_neg (by omega)]
  have e : r - s = (r - 1 - s) + 1 := by omega
  rw [e]
  simp only [downB]
  have e1 : s + (r - 1 - s) + 1 = r := by omega
  have e2 : s + (r - 1 - s) = r - 1 := by omega
  rw [e1, e2]
  by_cases h' : r - 1 ≤ s
  · have : r - 1 = s := by omega
    rw [if_pos h']
    rw [this]
    simp [upB, downB]
  · rw [if_neg h']

theorem sum_tri (n r : ℕ) (hr : r < n) (a g : ℕ → ℤ) (h0 : ∀ t, a t ≠ 0 → r ≤ t + 1 ∧ t ≤ r + 1)
    (hn : r + 1 ≥ n → a (r + 1) = 0) :
    ∑ t ∈ Finset.range n, a t * g t =
      a r * g r + a (r + 1) * g (r + 1) + (if 1 ≤ r then a (r - 1) * g (r - 1) else 0) := by
  have hpt : ∀ t ∈ Finset.range n, a t * g t =
      (if t = r then a r * g r else 0) + (if t = r + 1 then a (r + 1) * g (r + 1) else 0) +
        (if t + 1 = r then a (r - 1) * g (r - 1) else 0) := by
    intro t ht
    by_cases h1 : t = r
    · subst h1; simp
    by_cases h2 : t = r + 1
    · subst h2; simp [h1, show r + 1 + 1 ≠ r by omega]
    by_cases h3 : t + 1 = r
    · have : t = r - 1 := by omega
      subst this
      simp [h1, h2, h3]
    · have : a t = 0 := by
        by_contra hne
        have := h0 t hne
        omega
      simp [h1, h2, h3, this]
  rw [Finset.sum_congr rfl hpt, Finset.sum_add_distrib, Finset.sum_add_distrib]
  rw [Finset.sum_ite_eq' (Finset.range n) r (fun _ => a r * g r)]
  rw [Finset.sum_ite_eq' (Finset.range n) (r + 1) (fun _ => a (r + 1) * g (r + 1))]
  have h3 : ∑ t ∈ Finset.range n, (if t + 1 = r then a (r - 1) * g (r - 1) else 0) =
      if 1 ≤ r then a (r - 1) * g (r - 1) else 0 := by
    by_cases h : 1 ≤ r
    · rw [if_pos h]
      rw [Finset.sum_eq_single (r - 1)]
      · rw [if_pos (by omega)]
      · intro b _ hb; rw [if_neg (by omega)]
      · intro hb; exact absurd (Finset.mem_range.2 (by omega)) hb
    · rw [if_neg h]
      apply Finset.sum_eq_zero
      intro t _
      rw [if_neg (by omega)]
  rw [h3]
  by_cases h : r + 1 < n
  · rw [if_pos (Finset.mem_range.2 hr), if_pos (Finset.mem_range.2 h)]
  · rw [if_pos (Finset.mem_range.2 hr), if_neg (by simpa using h), hn (by omega)]
    simp

theorem An_mul_Bm {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {r s : ℕ}
    (hr : r < n) (hs : s < n) :
    ∑ t ∈ Finset.range n, An n δ ex r t * Bm (An n δ ex) t s = if r = s then 1 else 0 := by
  have hn : r + 1 ≥ n → An n δ ex r (r + 1) = 0 := by
    intro h
    unfold An
    rw [if_neg (by omega)]
  rw [sum_tri n r hr (An n δ ex r) (fun t => Bm (An n δ ex) t s)
    (fun t ht => by
      have := An_tri hd ht
      omega) hn]
  have hdiag := An_diag hd hr
  have hcyc : ∀ r, An n δ ex r (r + 1) * An n δ ex (r + 1) r = 0 := An_cycle hd
  rw [hdiag, one_mul]
  rcases lt_trichotomy r s with h | h | h
  · rw [if_neg (show ¬ r = s by omega)]
    rw [Bm_up _ h]
    have h2 : (if 1 ≤ r then An n δ ex r (r - 1) * Bm (An n δ ex) (r - 1) s else 0) = 0 := by
      split_ifs with h1
      · rw [Bm_up _ (by omega : r - 1 < s)]
        have e : r - 1 + 1 = r := by omega
        rw [e]
        have := hcyc (r - 1)
        rw [e] at this
        calc An n δ ex r (r - 1) * (-An n δ ex (r - 1) r * Bm (An n δ ex) r s)
            = -(An n δ ex (r - 1) r * An n δ ex r (r - 1)) * Bm (An n δ ex) r s := by ring
          _ = 0 := by rw [this]; ring
      · rfl
    rw [h2]
    have := Bm_up (An n δ ex) h
    linarith
  · subst h
    rw [if_pos rfl, Bm_diag]
    have h1 : An n δ ex r (r + 1) * Bm (An n δ ex) (r + 1) r = 0 := by
      rw [Bm_down _ (by omega : r < r + 1)]
      simp only [Nat.add_sub_cancel]
      have := hcyc r
      calc An n δ ex r (r + 1) * (-An n δ ex (r + 1) r * Bm (An n δ ex) r r)
          = -(An n δ ex r (r + 1) * An n δ ex (r + 1) r) * Bm (An n δ ex) r r := by ring
        _ = 0 := by rw [this]; ring
    have h2 : (if 1 ≤ r then An n δ ex r (r - 1) * Bm (An n δ ex) (r - 1) r else 0) = 0 := by
      split_ifs with h1
      · rw [Bm_up _ (by omega : r - 1 < r)]
        have e : r - 1 + 1 = r := by omega
        rw [e]
        have := hcyc (r - 1)
        rw [e] at this
        calc An n δ ex r (r - 1) * (-An n δ ex (r - 1) r * Bm (An n δ ex) r r)
            = -(An n δ ex (r - 1) r * An n δ ex r (r - 1)) * Bm (An n δ ex) r r := by ring
          _ = 0 := by rw [this]; ring
      · rfl
    rw [h1, h2]; simp
  · rw [if_neg (show ¬ r = s by omega)]
    have h1 : An n δ ex r (r + 1) * Bm (An n δ ex) (r + 1) s = 0 := by
      rw [Bm_down _ (by omega : s < r + 1)]
      simp only [Nat.add_sub_cancel]
      have := hcyc r
      calc An n δ ex r (r + 1) * (-An n δ ex (r + 1) r * Bm (An n δ ex) r s)
          = -(An n δ ex r (r + 1) * An n δ ex (r + 1) r) * Bm (An n δ ex) r s := by ring
        _ = 0 := by rw [this]; ring
    rw [h1]
    have h3 : 1 ≤ r := by omega
    rw [if_pos h3]
    have := Bm_down (An n δ ex) h
    linarith

/-! The pivot minor as a matrix -/

theorem amat_det {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) :
    (Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ)).det = 1 := by
  set A : Matrix (Fin n) (Fin n) ℤ := Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ)
    with hA
  have hbt : A.BlockTriangular (fun r : Fin n => gam ex δ r) := by
    intro i j hij
    simp only [hA, Matrix.of_apply, zeroEntry]
    by_contra hne
    have h0 : ex i (2 * j + δ) = 0 := by
      by_contra h
      simp [h] at hne
    have hij' : (i : ℕ) ≠ j := by
      intro h
      have : i = j := Fin.ext h
      subst this
      exact lt_irrefl _ hij
    have := (xx_ge_pos hd i.isLt j.isLt hij').1
    have hxd : xx ex δ i j = 2 * (ex i (2 * j + δ) : ℤ) + gam ex δ j - gam ex δ i := rfl
    simp only at hij
    omega
  rw [hbt.det]
  apply Finset.prod_eq_one
  intro a _
  have : A.toSquareBlock (fun r : Fin n => gam ex δ r) a = 1 := by
    ext ⟨i, hi⟩ ⟨j, hj⟩
    simp only [Matrix.toSquareBlock_def, Matrix.submatrix_apply, Matrix.one_apply,
      Subtype.mk.injEq]
    by_cases hij : i = j
    · subst hij
      simp only [hA, Matrix.of_apply, zeroEntry, hd.h1 i i.isLt, if_true]
    · rw [if_neg hij]
      simp only [hA, Matrix.of_apply, zeroEntry]
      by_contra hne
      have h0 : ex i (2 * j + δ) = 0 := by
        by_contra h
        simp [h] at hne
      have hij' : (i : ℕ) ≠ j := fun h => hij (Fin.ext h)
      have := (xx_ge_pos hd i.isLt j.isLt hij').1
      have hxd : xx ex δ i j = 2 * (ex i (2 * j + δ) : ℤ) + gam ex δ j - gam ex δ i := rfl
      omega
  rw [this, Matrix.det_one]

theorem amat_mul_Bm {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) :
    (Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ)) *
      (Matrix.of fun r s : Fin n => Bm (An n δ ex) r s) = 1 := by
  ext r s
  rw [Matrix.mul_apply, Matrix.one_apply]
  have := An_mul_Bm hd r.isLt s.isLt
  rw [← Fin.sum_univ_eq_sum_range (fun t => An n δ ex r t * Bm (An n δ ex) t s) n] at this
  have e : (∑ t : Fin n, An n δ ex r t * Bm (An n δ ex) t s) =
      ∑ t : Fin n, (Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ)) r t *
        (Matrix.of fun r s : Fin n => Bm (An n δ ex) r s) t s := by
    apply Finset.sum_congr rfl
    intro t _
    simp [An, r.isLt, t.isLt]
  rw [← e, this]
  simp [Fin.ext_iff]

theorem amat_inv {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) (r s : Fin n) :
    (Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ))⁻¹ r s = 0 ∨
    (Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ))⁻¹ r s = 1 ∨
    (Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ))⁻¹ r s = -1 := by
  rw [Matrix.inv_eq_right_inv (amat_mul_Bm hd)]
  simp only [Matrix.of_apply]
  exact Bm_01 _ (An_01 n δ ex) r s

theorem Bm_mul_An {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {s s' : ℕ}
    (hs : s < n) (hs' : s' < n) :
    ∑ r ∈ Finset.range n, Bm (An n δ ex) s r * An n δ ex r s' = if s = s' then 1 else 0 := by
  have hBA : (Matrix.of fun r s : Fin n => Bm (An n δ ex) r s) *
      (Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ)) = 1 :=
    mul_eq_one_comm.1 (amat_mul_Bm hd)
  have h := congrFun (congrFun hBA ⟨s, hs⟩) ⟨s', hs'⟩
  rw [Matrix.mul_apply, Matrix.one_apply] at h
  rw [← Fin.sum_univ_eq_sum_range (fun r => Bm (An n δ ex) s r * An n δ ex r s') n]
  have e : (∑ r : Fin n, Bm (An n δ ex) s r * An n δ ex r s') =
      ∑ r : Fin n, (Matrix.of fun r s : Fin n => Bm (An n δ ex) r s) ⟨s, hs⟩ r *
        (Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ)) r ⟨s', hs'⟩ := by
    apply Finset.sum_congr rfl
    intro t _
    simp [An, t.isLt, hs']
  rw [e, h]
  simp [Fin.ext_iff]

/-- Solving a linear system with the pivot minor. -/
theorem solve_An {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) (y z : ℕ → ℤ)
    (h : ∀ r < n, ∑ s ∈ Finset.range n, An n δ ex r s * y s = z r) {s : ℕ} (hs : s < n) :
    y s = ∑ r ∈ Finset.range n, Bm (An n δ ex) s r * z r := by
  have : ∑ r ∈ Finset.range n, Bm (An n δ ex) s r * z r =
      ∑ r ∈ Finset.range n, Bm (An n δ ex) s r *
        ∑ s' ∈ Finset.range n, An n δ ex r s' * y s' := by
    apply Finset.sum_congr rfl
    intro r hr
    rw [h r (Finset.mem_range.1 hr)]
  rw [this]
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  have : ∀ s' ∈ Finset.range n, ∑ r ∈ Finset.range n, Bm (An n δ ex) s r *
      (An n δ ex r s' * y s') = (if s = s' then 1 else 0) * y s' := by
    intro s' hs'
    rw [← Bm_mul_An hd hs (Finset.mem_range.1 hs'), Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro r _
    ring
  rw [Finset.sum_congr rfl this]
  simp [hs]

/-! The kernel basis -/

/-- The even (pivot) part of the basis vector of the free coordinate `f`. -/
def vp (n δ : ℕ) (ex : ℕ → ℕ → ℕ) (f s : ℕ) : ℤ :=
  -∑ t ∈ Finset.range n, Bm (An n δ ex) s t * zeroEntry ex t f

/-- The basis vector of the free coordinate `f`. -/
def vv (n δ : ℕ) (ex : ℕ → ℕ → ℕ) (f k : ℕ) : ℤ :=
  (∑ s ∈ Finset.range n, if 2 * s + δ = k then vp n δ ex f s else 0) + (if k = f then 1 else 0)

theorem vv_pivot {n δ : ℕ} {ex : ℕ → ℕ → ℕ} {f s : ℕ} (hf : IsFree n δ f) (hs : s < n) :
    vv n δ ex f (2 * s + δ) = vp n δ ex f s := by
  unfold vv
  rw [Finset.sum_eq_single s]
  · rw [if_pos rfl, if_neg (fun h => hf.2 s hs h), add_zero]
  · intro b _ hb
    rw [if_neg (by omega)]
  · intro h
    exact absurd (Finset.mem_range.2 hs) h

theorem vv_free {n δ : ℕ} {ex : ℕ → ℕ → ℕ} {f k : ℕ} (hk : IsFree n δ k) :
    vv n δ ex f k = if k = f then 1 else 0 := by
  unfold vv
  rw [Finset.sum_eq_zero, zero_add]
  intro s hs
  rw [if_neg (hk.2 s (Finset.mem_range.1 hs))]

theorem count_le_two {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {f : ℕ}
    (hf : IsFree n δ f) :
    ∑ t ∈ Finset.range n, zeroEntry ex t f ≤ 2 := by
  have h : ∑ t ∈ Finset.range n, zeroEntry ex t f =
      (((Finset.range n).filter (fun t => ex t f = 0)).card : ℤ) := by
    unfold zeroEntry
    rw [Finset.sum_boole]
  rw [h]
  have hc : ((Finset.range n).filter (fun t => ex t f = 0)).card ≤ 2 := by
    by_contra hlt
    rw [not_le, Finset.two_lt_card] at hlt
    obtain ⟨a, ha, b, hb, c, hc, hab, hac, hbc⟩ := hlt
    simp only [Finset.mem_filter, Finset.mem_range] at ha hb hc
    have h1 := hd.h6 a ha.1 f hf.1 ha.2
    have h2 := hd.h6 b hb.1 f hf.1 hb.2
    have h3 := hd.h6 c hc.1 f hf.1 hc.2
    have h1' := hf.2 a ha.1
    have h2' := hf.2 b hb.1
    have h3' := hf.2 c hc.1
    omega
  exact_mod_cast hc

theorem vp_abs {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {f s : ℕ}
    (hf : IsFree n δ f) : |vp n δ ex f s| ≤ 2 := by
  unfold vp
  rw [abs_neg]
  calc |∑ t ∈ Finset.range n, Bm (An n δ ex) s t * zeroEntry ex t f|
      ≤ ∑ t ∈ Finset.range n, |Bm (An n δ ex) s t * zeroEntry ex t f| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ t ∈ Finset.range n, zeroEntry ex t f := by
        apply Finset.sum_le_sum
        intro t _
        rw [abs_mul]
        have h1 : |Bm (An n δ ex) s t| ≤ 1 := by
          rcases Bm_01 _ (An_01 n δ ex) s t with h | h | h <;> simp [h]
        have h2 : |zeroEntry ex t f| = zeroEntry ex t f := by
          unfold zeroEntry; split_ifs <;> simp
        rw [h2]
        have h3 : 0 ≤ zeroEntry ex t f := by unfold zeroEntry; split_ifs <;> simp
        nlinarith
    _ ≤ 2 := count_le_two hd hf

theorem A_vp {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {f r : ℕ} (hr : r < n) :
    ∑ s ∈ Finset.range n, An n δ ex r s * vp n δ ex f s = -zeroEntry ex r f := by
  unfold vp
  simp_rw [mul_neg, Finset.mul_sum]
  rw [Finset.sum_neg_distrib, Finset.sum_comm]
  congr 1
  have : ∀ t ∈ Finset.range n, ∑ s ∈ Finset.range n,
      An n δ ex r s * (Bm (An n δ ex) s t * zeroEntry ex t f) =
      (if r = t then 1 else 0) * zeroEntry ex t f := by
    intro t ht
    rw [← An_mul_Bm hd hr (Finset.mem_range.1 ht), Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro s _
    ring
  rw [Finset.sum_congr rfl this]
  simp [hr]

theorem vv_kernel {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {f : ℕ}
    (hf : IsFree n δ f) {r : ℕ} (hr : r < n) :
    ∑ k ∈ Finset.range (2 * n + 1), zeroEntry ex r k * vv n δ ex f k = 0 := by
  rw [sum_split n δ hd.hδ]
  have h1 : ∑ s ∈ Finset.range n, zeroEntry ex r (2 * s + δ) * vv n δ ex f (2 * s + δ) =
      ∑ s ∈ Finset.range n, An n δ ex r s * vp n δ ex f s := by
    apply Finset.sum_congr rfl
    intro s hs
    rw [vv_pivot hf (Finset.mem_range.1 hs)]
    simp [An, hr, Finset.mem_range.1 hs]
  have h2 : ∑ f' ∈ (Finset.range (2 * n + 1)).filter (IsFree n δ),
      zeroEntry ex r f' * vv n δ ex f f' = zeroEntry ex r f := by
    rw [Finset.sum_eq_single f]
    · rw [vv_free hf, if_pos rfl, mul_one]
    · intro b hb hbf
      rw [Finset.mem_filter] at hb
      rw [vv_free hb.2, if_neg hbf, mul_zero]
    · intro h
      exact absurd (Finset.mem_filter.2 ⟨Finset.mem_range.2 hf.1, hf⟩) h
  rw [h1, h2, A_vp hd hr]
  ring

theorem vv_span {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) (w : ℕ → ℤ)
    (hw : ∀ r < n, ∑ k ∈ Finset.range (2 * n + 1), zeroEntry ex r k * w k = 0)
    {k : ℕ} (hk : k < 2 * n + 1) :
    w k = ∑ f ∈ (Finset.range (2 * n + 1)).filter (IsFree n δ), w f * vv n δ ex f k := by
  by_cases hfk : IsFree n δ k
  · rw [Finset.sum_eq_single k]
    · rw [vv_free hfk, if_pos rfl, mul_one]
    · intro b hb hbk
      rw [Finset.mem_filter] at hb
      rw [vv_free hfk, if_neg (Ne.symm hbk), mul_zero]
    · intro h
      exact absurd (Finset.mem_filter.2 ⟨Finset.mem_range.2 hk, hfk⟩) h
  · obtain ⟨s, hs, rfl⟩ : ∃ s < n, 2 * s + δ = k := by
      by_contra hne
      simp only [not_exists, not_and] at hne
      exact hfk ⟨hk, fun s hs => hne s hs⟩
    have hsolve := solve_An hd (fun s' => w (2 * s' + δ))
      (fun r => -∑ f ∈ (Finset.range (2 * n + 1)).filter (IsFree n δ), zeroEntry ex r f * w f)
      (by
        intro r hr
        have := hw r hr
        rw [sum_split n δ hd.hδ] at this
        have e : ∑ s ∈ Finset.range n, An n δ ex r s * w (2 * s + δ) =
            ∑ s ∈ Finset.range n, zeroEntry ex r (2 * s + δ) * w (2 * s + δ) := by
          apply Finset.sum_congr rfl
          intro s hs
          simp [An, hr, Finset.mem_range.1 hs]
        rw [e]
        linarith) hs
    rw [hsolve]
    have hR : ∑ f ∈ (Finset.range (2 * n + 1)).filter (IsFree n δ),
        w f * vv n δ ex f (2 * s + δ) =
        ∑ f ∈ (Finset.range (2 * n + 1)).filter (IsFree n δ), w f * vp n δ ex f s := by
      apply Finset.sum_congr rfl
      intro f hf
      rw [vv_pivot (Finset.mem_filter.1 hf).2 hs]
    rw [hR]
    unfold vp
    simp only [mul_neg, Finset.mul_sum, Finset.sum_neg_distrib]
    congr 1
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro f _
    apply Finset.sum_congr rfl
    intro t _
    ring

/-! The formal lifts -/

theorem lift_exists {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) (f : ℕ) :
    ∃ V : ℕ → PowerSeries ℤ, ∀ r < n,
      ∑ s ∈ Finset.range n, PowerSeries.X ^ ex r (2 * s + δ) * V s +
        PowerSeries.X ^ ex r f = 0 := by
  set 𝔸 : Matrix (Fin n) (Fin n) (PowerSeries ℤ) :=
    Matrix.of fun r s : Fin n => PowerSeries.X ^ ex r (2 * s + δ) with h𝔸
  have hunit : IsUnit 𝔸.det := by
    rw [PowerSeries.isUnit_iff_constantCoeff]
    have := RingHom.map_det (PowerSeries.constantCoeff (R := ℤ)) 𝔸
    rw [this]
    have e : (PowerSeries.constantCoeff (R := ℤ)).mapMatrix 𝔸 =
        Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ) := by
      ext r s
      simp [h𝔸, zeroEntry, zero_pow_eq]
    rw [e, amat_det hd]
    exact isUnit_one
  set c : Fin n → PowerSeries ℤ := fun r => PowerSeries.X ^ ex r f with hc
  obtain ⟨W, hW⟩ : ∃ W : Fin n → PowerSeries ℤ, 𝔸.mulVec W = -c := by
    refine ⟨-(𝔸⁻¹.mulVec c), ?_⟩
    rw [Matrix.mulVec_neg, Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ hunit,
      Matrix.one_mulVec]
  refine ⟨fun s => if h : s < n then W ⟨s, h⟩ else 0, ?_⟩
  intro r hr
  have h2 := congrFun hW ⟨r, hr⟩
  simp only [Matrix.mulVec, dotProduct, Pi.neg_apply, h𝔸, Matrix.of_apply, hc] at h2
  rw [← Fin.sum_univ_eq_sum_range (fun s => PowerSeries.X ^ ex r (2 * s + δ) *
    (if h : s < n then W ⟨s, h⟩ else 0)) n]
  have e : ∀ s : Fin n, PowerSeries.X ^ ex r (2 * (s : ℕ) + δ) *
      (if h : (s : ℕ) < n then W ⟨s, h⟩ else 0) =
      PowerSeries.X ^ ex r (2 * (s : ℕ) + δ) * W s := by
    intro s
    rw [dif_pos s.isLt]
  rw [Finset.sum_congr rfl (fun s _ => e s)]
  rw [h2]
  ring

/-- The lift: the solved pivot series and the unit free coordinate. -/
noncomputable def uu (n δ : ℕ) (V : ℕ → PowerSeries ℤ) (f k : ℕ) : PowerSeries ℤ :=
  (∑ s ∈ Finset.range n, if 2 * s + δ = k then V s else 0) + (if k = f then 1 else 0)

theorem uu_pivot {n δ : ℕ} {V : ℕ → PowerSeries ℤ} {f s : ℕ} (hf : IsFree n δ f) (hs : s < n) :
    uu n δ V f (2 * s + δ) = V s := by
  unfold uu
  rw [Finset.sum_eq_single s]
  · rw [if_pos rfl, if_neg (fun h => hf.2 s hs h), add_zero]
  · intro b _ hb
    rw [if_neg (by omega)]
  · intro h
    exact absurd (Finset.mem_range.2 hs) h

theorem uu_free {n δ : ℕ} {V : ℕ → PowerSeries ℤ} {f k : ℕ} (hk : IsFree n δ k) :
    uu n δ V f k = if k = f then 1 else 0 := by
  unfold uu
  rw [Finset.sum_eq_zero, zero_add]
  intro s hs
  rw [if_neg (hk.2 s (Finset.mem_range.1 hs))]

theorem uu_eq {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {V : ℕ → PowerSeries ℤ}
    {f : ℕ} (hf : IsFree n δ f)
    (hV : ∀ r < n, ∑ s ∈ Finset.range n, PowerSeries.X ^ ex r (2 * s + δ) * V s +
        PowerSeries.X ^ ex r f = 0) {r : ℕ} (hr : r < n) :
    ∑ k ∈ Finset.range (2 * n + 1), PowerSeries.X ^ ex r k * uu n δ V f k = 0 := by
  rw [sum_split n δ hd.hδ]
  have h1 : ∑ s ∈ Finset.range n, PowerSeries.X ^ ex r (2 * s + δ) * uu n δ V f (2 * s + δ) =
      ∑ s ∈ Finset.range n, PowerSeries.X ^ ex r (2 * s + δ) * V s := by
    apply Finset.sum_congr rfl
    intro s hs
    rw [uu_pivot hf (Finset.mem_range.1 hs)]
  have h2 : ∑ f' ∈ (Finset.range (2 * n + 1)).filter (IsFree n δ),
      PowerSeries.X ^ ex r f' * uu n δ V f f' = PowerSeries.X ^ ex r f := by
    rw [Finset.sum_eq_single f]
    · rw [uu_free hf, if_pos rfl, mul_one]
    · intro b hb hbf
      rw [Finset.mem_filter] at hb
      rw [uu_free hb.2, if_neg hbf, mul_zero]
    · intro h
      exact absurd (Finset.mem_filter.2 ⟨Finset.mem_range.2 hf.1, hf⟩) h
  rw [h1, h2]
  exact hV r hr

theorem uu_const {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) {V : ℕ → PowerSeries ℤ}
    {f : ℕ} (hf : IsFree n δ f)
    (hV : ∀ r < n, ∑ s ∈ Finset.range n, PowerSeries.X ^ ex r (2 * s + δ) * V s +
        PowerSeries.X ^ ex r f = 0) {k : ℕ} :
    PowerSeries.constantCoeff (uu n δ V f k) = vv n δ ex f k := by
  have hc : ∀ s < n, PowerSeries.constantCoeff (V s) = vp n δ ex f s := by
    intro s hs
    have := solve_An hd (fun s => PowerSeries.constantCoeff (V s))
      (fun r => -zeroEntry ex r f) (by
        intro r hr
        have h := congrArg PowerSeries.constantCoeff (hV r hr)
        rw [map_add, map_sum, map_zero] at h
        simp only [map_mul, map_pow, PowerSeries.constantCoeff_X] at h
        have e : ∀ s ∈ Finset.range n, An n δ ex r s * PowerSeries.constantCoeff (V s) =
            (0 : ℤ) ^ ex r (2 * s + δ) * PowerSeries.constantCoeff (V s) := by
          intro s hs
          simp [An, zeroEntry, Finset.mem_range.1 hs, hr, zero_pow_eq]
        rw [Finset.sum_congr rfl e]
        have : (0 : ℤ) ^ ex r f = zeroEntry ex r f := by
          simp [zeroEntry, zero_pow_eq]
        linarith) hs
    rw [this]
    unfold vp
    simp [mul_neg, Finset.sum_neg_distrib]
  unfold uu vv
  rw [map_add, map_sum]
  congr 1
  · apply Finset.sum_congr rfl
    intro s hs
    split_ifs
    · exact hc s (Finset.mem_range.1 hs)
    · simp
  · split_ifs <;> simp

theorem geom16 (m : ℕ) : ∑ e ∈ Finset.range m, (16 : ℝ) ^ e ≤ 16 ^ m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, pow_succ]
    have : (0 : ℝ) ≤ 16 ^ m := by positivity
    linarith

theorem lift_height {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) (hn : 1 ≤ n)
    {V : ℕ → PowerSeries ℤ} {f : ℕ}
    (hV : ∀ r < n, ∑ s ∈ Finset.range n, PowerSeries.X ^ ex r (2 * s + δ) * V s +
        PowerSeries.X ^ ex r f = 0) {s : ℕ} (hs : s < n) (L : ℕ) :
    ∑ e ∈ Finset.range (L + 1), |PowerSeries.coeff e (V s)| ≤ 4 * 16 ^ (L + n) := by
  have hΓ : ∀ r < n, gam ex δ r ≤ gam ex δ s + 2 * ((n : ℤ) - 1) := by
    intro r hr
    rcases le_total r s with h | h
    · have := gam_diff hd h hs
      rw [abs_le] at this
      have : (r : ℤ) ≥ 0 := by positivity
      have : (s : ℤ) < n := by exact_mod_cast hs
      linarith [this]
    · have := gam_diff hd h hr
      rw [abs_le] at this
      have : (s : ℤ) ≥ 0 := by positivity
      have : (r : ℤ) < n := by exact_mod_cast hr
      linarith [this]
  have hb := coeff_bound hd (gam ex δ s + 2 * ((n : ℤ) - 1)) hΓ V f hV
  have hexp : (gam ex δ s + 2 * ((n : ℤ) - 1) - gam ex δ s).toNat = 2 * (n - 1) := by omega
  have h4 : (4 : ℝ) ^ (2 * (n - 1)) = 16 ^ (n - 1) := by
    rw [pow_mul]; norm_num
  have hbs : ∀ e, ((|PowerSeries.coeff e (V s)| : ℤ) : ℝ) ≤ 3 * 16 ^ (n - 1) * 16 ^ e := by
    intro e
    have := hb e s hs
    rwa [hexp, h4] at this
  have hsum : ((∑ e ∈ Finset.range (L + 1), |PowerSeries.coeff e (V s)| : ℤ) : ℝ) ≤
      4 * 16 ^ (L + n) := by
    rw [Int.cast_sum]
    calc ∑ e ∈ Finset.range (L + 1), ((|PowerSeries.coeff e (V s)| : ℤ) : ℝ)
        ≤ ∑ e ∈ Finset.range (L + 1), 3 * (16 : ℝ) ^ (n - 1) * 16 ^ e :=
          Finset.sum_le_sum (fun e _ => hbs e)
      _ = 3 * 16 ^ (n - 1) * ∑ e ∈ Finset.range (L + 1), (16 : ℝ) ^ e := by
          rw [← Finset.mul_sum]
      _ ≤ 3 * 16 ^ (n - 1) * 16 ^ (L + 1) := by
          apply mul_le_mul_of_nonneg_left (geom16 _)
          positivity
      _ = 3 * 16 ^ (L + n) := by
          obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
          simp only [Nat.add_sub_cancel]
          ring
      _ ≤ 4 * 16 ^ (L + n) := by
          have : (0 : ℝ) ≤ 16 ^ (L + n) := by positivity
          linarith
  exact_mod_cast hsum

theorem pivot_of_not_free {n δ k : ℕ} (hk : k < 2 * n + 1) (hfk : ¬IsFree n δ k) :
    ∃ s < n, 2 * s + δ = k := by
  by_contra hne
  simp only [not_exists, not_and] at hne
  exact hfk ⟨hk, fun s hs => hne s hs⟩

/-- The generic chart theorem: chart data gives the chart statement. -/
theorem chartStatement_of {n δ : ℕ} {ex : ℕ → ℕ → ℕ} (hd : ChartData n δ ex) (hn : 1 ≤ n) :
    ChartStatement n δ ex := by
  refine ⟨amat_det hd, amat_inv hd, vv n δ ex, ?_, ?_, ?_⟩
  · intro f hf
    refine ⟨fun r hr => vv_kernel hd hf hr, ?_, ?_, ?_⟩
    · rw [vv_free hf, if_pos rfl]
    · intro f' hf' hne
      rw [vv_free hf', if_neg hne]
    · intro k hk
      by_cases hfk : IsFree n δ k
      · rw [vv_free hfk]
        split_ifs <;> simp
      · obtain ⟨s, hs, rfl⟩ := pivot_of_not_free hk hfk
        rw [vv_pivot hf hs]
        exact vp_abs hd hf
  · intro w hw k hk
    exact vv_span hd w hw hk
  · intro f hf
    obtain ⟨V, hV⟩ := lift_exists hd f
    refine ⟨uu n δ V f, fun k _ => uu_const hd hf hV, fun r hr => uu_eq hd hf hV hr, ?_⟩
    intro L k hk
    by_cases hfk : IsFree n δ k
    · rw [uu_free hfk]
      have h16 : (1 : ℤ) ≤ 16 ^ (L + n) := one_le_pow₀ (by norm_num)
      split_ifs
      · simp only [PowerSeries.coeff_one]
        have : ∑ e ∈ Finset.range (L + 1), |(if e = 0 then (1 : ℤ) else 0)| = 1 := by
          rw [Finset.sum_eq_single 0]
          · simp
          · intro b _ hb
            simp [hb]
          · intro h
            exact absurd (Finset.mem_range.2 (by omega)) h
        rw [this]
        linarith
      · simp only [map_zero, abs_zero, Finset.sum_const_zero]
        linarith
    · obtain ⟨s, hs, rfl⟩ := pivot_of_not_free hk hfk
      rw [uu_pivot hf hs]
      exact lift_height hd hn hV hs L

/-! Prefix counts and the order functions -/

/-- The indicator of the letter `ε_j = 1`, as an integer. -/
def bz (ε : ℕ → Bool) (j : ℕ) : ℤ := if ε j then 1 else 0

theorem bz_cases (ε : ℕ → Bool) (j : ℕ) : bz ε j = 0 ∨ bz ε j = 1 := by
  unfold bz; split_ifs <;> simp

theorem pc_succ (ε : ℕ → Bool) (j : ℕ) :
    prefixCount ε (j + 1) = prefixCount ε j + bz ε j := by
  unfold prefixCount bz
  rw [Finset.sum_range_succ]

theorem pc_bounds (ε : ℕ → Bool) {j k : ℕ} (h : j ≤ k) :
    0 ≤ prefixCount ε k - prefixCount ε j ∧ prefixCount ε k - prefixCount ε j ≤ (k : ℤ) - j := by
  induction k, h using Nat.le_induction with
  | base => simp
  | succ k hk ih =>
    rw [pc_succ]
    rcases bz_cases ε k with h | h <;> rw [h] <;> push_cast <;> constructor <;> linarith [ih.1, ih.2]

theorem pc_add (ε : ℕ → Bool) (a : ℕ) :
    prefixCount ε (a + 1) = prefixCount ε a + bz ε a ∧
    prefixCount ε (a + 2) = prefixCount ε a + bz ε a + bz ε (a + 1) ∧
    prefixCount ε (a + 3) = prefixCount ε a + bz ε a + bz ε (a + 1) + bz ε (a + 2) ∧
    prefixCount ε (a + 4) = prefixCount ε a + bz ε a + bz ε (a + 1) + bz ε (a + 2) +
      bz ε (a + 3) ∧
    prefixCount ε (a + 5) = prefixCount ε a + bz ε a + bz ε (a + 1) + bz ε (a + 2) +
      bz ε (a + 3) + bz ε (a + 4) ∧
    prefixCount ε (a + 6) = prefixCount ε a + bz ε a + bz ε (a + 1) + bz ε (a + 2) +
      bz ε (a + 3) + bz ε (a + 4) + bz ε (a + 5) := by
  have h1 := pc_succ ε a
  have h2 := pc_succ ε (a + 1)
  have h3 := pc_succ ε (a + 2)
  have h4 := pc_succ ε (a + 3)
  have h5 := pc_succ ε (a + 4)
  have h6 := pc_succ ε (a + 5)
  refine ⟨h1, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith

theorem binom2_succ (h : ℤ) : (h - 1) * (h - 1 - 1) / 2 = h * (h - 1) / 2 - (h - 1) := by
  have : h * (h - 1) = (h - 1) * (h - 1 - 1) + (h - 1) * 2 := by ring
  rw [this, Int.add_mul_ediv_right _ _ (by norm_num : (2 : ℤ) ≠ 0)]
  ring

theorem two_binom2 (h : ℤ) : 2 * (h * (h - 1) / 2) = h * (h - 1) := by
  have := Int.even_mul_pred_self h
  obtain ⟨k, hk⟩ := this
  rw [hk]
  omega

theorem phi_pred (ε : ℕ → Bool) (n : ℕ) (h : ℤ) (hh : 1 ≤ 8 * (n : ℤ) + h) :
    phi ε n (h - 1) = phi ε n h - (h - 1) - bz ε (8 * (n : ℤ) + h - 1).toNat := by
  unfold phi
  have e1 : (8 * (n : ℤ) + (h - 1)).toNat = (8 * (n : ℤ) + h - 1).toNat := by congr 1; ring
  have e2 : (8 * (n : ℤ) + h).toNat = (8 * (n : ℤ) + h - 1).toNat + 1 := by omega
  rw [e1, e2, pc_succ, binom2_succ]
  ring

theorem fl4_succ (k : ℕ) : (k + 1) ^ 2 / 4 = k ^ 2 / 4 + (k + 1) / 2 := by
  obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' k
  · have h1 : (2 * m) ^ 2 = 4 * (m ^ 2) := by ring
    have h2 : (2 * m + 1) ^ 2 = 4 * (m ^ 2 + m) + 1 := by ring
    rw [h1, h2]
    generalize m ^ 2 = q
    omega
  · have h1 : (2 * m + 1) ^ 2 = 4 * (m ^ 2 + m) + 1 := by ring
    have h2 : (2 * m + 1 + 1) ^ 2 = 4 * (m + 1) ^ 2 := by ring
    rw [h1, h2]
    have h3 : (m + 1) ^ 2 = m ^ 2 + m + (m + 1) := by ring
    rw [h3]
    generalize m ^ 2 + m = q
    omega

theorem topOrder_even (n m : ℕ) :
    topOrder n (2 * m) = (n : ℤ) ^ 2 + 2 * n * m - 3 * m ^ 2 := by
  unfold topOrder
  have : 4 * (n : ℤ) ^ 2 + 4 * n * ((2 * m : ℕ) : ℤ) - 3 * ((2 * m : ℕ) : ℤ) ^ 2 =
      4 * ((n : ℤ) ^ 2 + 2 * n * m - 3 * m ^ 2) := by push_cast; ring
  rw [this]
  generalize (n : ℤ) ^ 2 + 2 * n * m - 3 * m ^ 2 = q
  omega

theorem topOrder_odd (n m : ℕ) :
    topOrder n (2 * m + 1) = (n : ℤ) ^ 2 + 2 * n * m + n - 3 * m ^ 2 - 3 * m - 1 := by
  unfold topOrder
  have : 4 * (n : ℤ) ^ 2 + 4 * n * ((2 * m + 1 : ℕ) : ℤ) - 3 * ((2 * m + 1 : ℕ) : ℤ) ^ 2 =
      4 * ((n : ℤ) ^ 2 + 2 * n * m + n - 3 * m ^ 2 - 3 * m - 1) + 1 := by push_cast; ring
  rw [this]
  generalize (n : ℤ) ^ 2 + 2 * n * m + n - 3 * m ^ 2 - 3 * m - 1 = q
  omega

theorem topOrder_succ (n k : ℕ) :
    topOrder n (k + 1) = topOrder n k + n - k - 1 - ((k / 2 : ℕ) : ℤ) := by
  obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' k
  · rw [topOrder_odd, topOrder_even]
    have : 2 * m / 2 = m := by omega
    rw [this]
    push_cast
    ring
  · have e : 2 * m + 1 + 1 = 2 * (m + 1) := by ring
    rw [e, topOrder_even, topOrder_odd]
    have : (2 * m + 1) / 2 = m := by omega
    rw [this]
    push_cast
    ring

/-! The pivot columns: row minima and tight windows -/

theorem pivot_min (F D : ℕ → ℤ) (P N : ℕ) (hP : P ≤ N)
    (hstep : ∀ k < N, F (k + 1) = F k + D k)
    (hdown : ∀ k < P, D k ≤ 0) (hup : ∀ k, P ≤ k → k < N → 0 ≤ D k)
    (hdown' : ∀ k, k + 3 ≤ P → D k ≤ -1) (hup' : ∀ k, P + 2 ≤ k → k < N → 1 ≤ D k) :
    (∀ k ≤ N, F P ≤ F k) ∧ (∀ k ≤ N, F k = F P → P ≤ k + 2 ∧ k ≤ P + 2) := by
  have mono_down : ∀ k j, k ≤ j → j ≤ P → F j ≤ F k := by
    intro k j hkj
    induction j, hkj using Nat.le_induction with
    | base => intro _; exact le_refl _
    | succ j hkj ih =>
      intro hj
      have := ih (by omega)
      have h1 := hstep j (by omega)
      have h2 := hdown j (by omega)
      linarith
  have mono_up : ∀ k j, P ≤ k → k ≤ j → j ≤ N → F k ≤ F j := by
    intro k j hPk hkj
    induction j, hkj using Nat.le_induction with
    | base => intro _; exact le_refl _
    | succ j hkj ih =>
      intro hj
      have := ih (by omega)
      have h1 := hstep j (by omega)
      have h2 := hup j (by omega) (by omega)
      linarith
  refine ⟨?_, ?_⟩
  · intro k hk
    rcases le_total k P with h | h
    · exact mono_down k P h le_rfl
    · exact mono_up P k le_rfl h hk
  · intro k hk hFk
    constructor
    · by_contra hlt
      have h1 := hstep k (by omega)
      have h2 := hdown' k (by omega)
      have h3 := mono_down (k + 1) P (by omega) le_rfl
      linarith
    · by_contra hlt
      obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
      have h1 := hstep j (by omega)
      have h2 := hup' j (by omega) (by omega)
      have h3 := mono_up P j (by omega) (by omega) (by omega)
      linarith

/-- The bottom row function. -/
def Fb (ε : ℕ → Bool) (n r k : ℕ) : ℤ := bottomVal ε n (r + 1) k

/-- The top row function (minus the exponent, so that the pivot is a minimum). -/
def Ft (ε : ℕ → Bool) (n r k : ℕ) : ℤ := -topVal ε n (n - r) k

theorem bottom_step (ε : ℕ → Bool) (n r k : ℕ) (hr : r < n) (hk : k < 2 * n) :
    Fb ε n r (k + 1) = Fb ε n r k + (((k / 2 : ℕ) : ℤ) - r - bz ε (8 * n + r - k)) := by
  unfold Fb bottomVal bottomOrder
  have hphi := phi_pred ε n (((r + 1 : ℕ) : ℤ) - k) (by omega)
  have e1 : ((r + 1 : ℕ) : ℤ) - ((k + 1 : ℕ) : ℤ) = (((r + 1 : ℕ) : ℤ) - k) - 1 := by
    push_cast; ring
  rw [e1, hphi, fl4_succ]
  have e2 : (8 * (n : ℤ) + (((r + 1 : ℕ) : ℤ) - k) - 1).toNat = 8 * n + r - k := by omega
  rw [e2]
  have hB : (((k + 1) / 2 : ℕ) : ℤ) = (k : ℤ) - ((k / 2 : ℕ) : ℤ) := by omega
  simp only [Nat.cast_add, Nat.cast_one] at hB ⊢
  rw [hB]
  ring

theorem top_step (ε : ℕ → Bool) (n r k : ℕ) (hr : r < n) (hk : k < 2 * n) :
    Ft ε n r (k + 1) = Ft ε n r k + (((k / 2 : ℕ) : ℤ) - r + bz ε (9 * n - r - k - 1)) := by
  unfold Ft topVal
  have hphi := phi_pred ε n (((n - r : ℕ) : ℤ) - k) (by omega)
  have e1 : ((n - r : ℕ) : ℤ) - ((k + 1 : ℕ) : ℤ) = (((n - r : ℕ) : ℤ) - k) - 1 := by
    push_cast; ring
  rw [e1, hphi, topOrder_succ]
  have e2 : (8 * (n : ℤ) + (((n - r : ℕ) : ℤ) - k) - 1).toNat = 9 * n - r - k - 1 := by omega
  rw [e2]
  have hr' : ((n - r : ℕ) : ℤ) = n - r := by omega
  rw [hr']
  ring

theorem bottom_pivot (ε : ℕ → Bool) (n r : ℕ) (hr : r < n) :
    (∀ k ≤ 2 * n, Fb ε n r (2 * r + 2) ≤ Fb ε n r k) ∧
    (∀ k ≤ 2 * n, Fb ε n r k = Fb ε n r (2 * r + 2) → 2 * r + 2 ≤ k + 2 ∧ k ≤ 2 * r + 2 + 2) := by
  apply pivot_min (Fb ε n r)
    (fun k => ((k / 2 : ℕ) : ℤ) - r - bz ε (8 * n + r - k)) (2 * r + 2) (2 * n) (by omega)
  · intro k hk
    exact bottom_step ε n r k hr hk
  · intro k hk
    rcases bz_cases ε (8 * n + r - k) with h | h <;> simp only [h] <;> omega
  · intro k hk _
    rcases bz_cases ε (8 * n + r - k) with h | h <;> simp only [h] <;> omega
  · intro k hk
    rcases bz_cases ε (8 * n + r - k) with h | h <;> simp only [h] <;> omega
  · intro k hk _
    rcases bz_cases ε (8 * n + r - k) with h | h <;> simp only [h] <;> omega

theorem top_pivot (ε : ℕ → Bool) (n r : ℕ) (hr : r < n) :
    (∀ k ≤ 2 * n, Ft ε n r (2 * r) ≤ Ft ε n r k) ∧
    (∀ k ≤ 2 * n, Ft ε n r k = Ft ε n r (2 * r) → 2 * r ≤ k + 2 ∧ k ≤ 2 * r + 2) := by
  apply pivot_min (Ft ε n r)
    (fun k => ((k / 2 : ℕ) : ℤ) - r + bz ε (9 * n - r - k - 1)) (2 * r) (2 * n) (by omega)
  · intro k hk
    exact top_step ε n r k hr hk
  · intro k hk
    rcases bz_cases ε (9 * n - r - k - 1) with h | h <;> simp only [h] <;> omega
  · intro k hk _
    rcases bz_cases ε (9 * n - r - k - 1) with h | h <;> simp only [h] <;> omega
  · intro k hk
    rcases bz_cases ε (9 * n - r - k - 1) with h | h <;> simp only [h] <;> omega
  · intro k hk _
    rcases bz_cases ε (9 * n - r - k - 1) with h | h <;> simp only [h] <;> omega

theorem bottomMin_eq (ε : ℕ → Bool) (n r : ℕ) (hr : r < n) :
    bottomMin ε n (r + 1) = Fb ε n r (2 * r + 2) := by
  apply le_antisymm
  · exact Finset.inf'_le _ (Finset.mem_range.2 (by omega))
  · apply Finset.le_inf'
    intro k hk
    exact (bottom_pivot ε n r hr).1 k (by have := Finset.mem_range.1 hk; omega)

theorem topMax_eq (ε : ℕ → Bool) (n r : ℕ) (hr : r < n) :
    topMax ε n (n - r) = -Ft ε n r (2 * r) := by
  unfold Ft
  rw [neg_neg]
  apply le_antisymm
  · apply Finset.sup'_le
    intro k hk
    have := (top_pivot ε n r hr).1 k (by have := Finset.mem_range.1 hk; omega)
    unfold Ft at this
    linarith
  · exact Finset.le_sup' _ (Finset.mem_range.2 (by omega))

theorem bottomEx_eq (ε : ℕ → Bool) (n r k : ℕ) (hr : r < n) :
    bottomEx ε n r k = (Fb ε n r k - Fb ε n r (2 * r + 2)).toNat := by
  unfold bottomEx
  rw [bottomMin_eq ε n r hr]
  rfl

theorem topEx_eq (ε : ℕ → Bool) (n r k : ℕ) (hr : r < n) :
    topEx ε n r k = (Ft ε n r k - Ft ε n r (2 * r)).toNat := by
  unfold topEx
  rw [topMax_eq ε n r hr]
  unfold Ft
  congr 1
  ring

/-! Closed forms of the pivot-column exponents -/

theorem fl4_even (m : ℕ) : (2 * m) ^ 2 / 4 = m ^ 2 := by
  have h1 : (2 * m) ^ 2 = 4 * (m ^ 2) := by ring
  rw [h1]
  generalize m ^ 2 = q
  omega

theorem Eb_formula (ε : ℕ → Bool) (n r s : ℕ) (hr : r < n) (hs : s < n) :
    Fb ε n r (2 * s + 2) - Fb ε n r (2 * r + 2) =
      ((r : ℤ) - s) ^ 2 - ((r : ℤ) - s) + prefixCount ε (8 * n + r - 2 * s - 1) -
        prefixCount ε (8 * n - r - 1) := by
  unfold Fb bottomVal bottomOrder phi
  have e1 : (2 * s + 2) ^ 2 / 4 = (s + 1) ^ 2 := by
    have := fl4_even (s + 1)
    rwa [show 2 * (s + 1) = 2 * s + 2 by ring] at this
  have e2 : (2 * r + 2) ^ 2 / 4 = (r + 1) ^ 2 := by
    have := fl4_even (r + 1)
    rwa [show 2 * (r + 1) = 2 * r + 2 by ring] at this
  have e3 : (8 * (n : ℤ) + (((r + 1 : ℕ) : ℤ) - ((2 * s + 2 : ℕ) : ℤ))).toNat =
      8 * n + r - 2 * s - 1 := by omega
  have e4 : (8 * (n : ℤ) + (((r + 1 : ℕ) : ℤ) - ((2 * r + 2 : ℕ) : ℤ))).toNat =
      8 * n - r - 1 := by omega
  rw [e1, e2, e3, e4]
  have h1 := two_binom2 (((r + 1 : ℕ) : ℤ) - ((2 * s + 2 : ℕ) : ℤ))
  have h2 := two_binom2 (((r + 1 : ℕ) : ℤ) - ((2 * r + 2 : ℕ) : ℤ))
  push_cast at h1 h2 ⊢
  linarith

theorem Et_formula (ε : ℕ → Bool) (n r s : ℕ) (hr : r < n) (hs : s < n) :
    Ft ε n r (2 * s) - Ft ε n r (2 * r) =
      ((r : ℤ) - s) * ((r : ℤ) - s + 1) + prefixCount ε (9 * n - 3 * r) -
        prefixCount ε (9 * n - r - 2 * s) := by
  unfold Ft topVal phi
  rw [topOrder_even, topOrder_even]
  have e3 : (8 * (n : ℤ) + (((n - r : ℕ) : ℤ) - ((2 * s : ℕ) : ℤ))).toNat =
      9 * n - r - 2 * s := by omega
  have e4 : (8 * (n : ℤ) + (((n - r : ℕ) : ℤ) - ((2 * r : ℕ) : ℤ))).toNat =
      9 * n - 3 * r := by omega
  rw [e3, e4]
  have hnr : ((n - r : ℕ) : ℤ) = n - r := by omega
  have h1 := two_binom2 (((n - r : ℕ) : ℤ) - ((2 * s : ℕ) : ℤ))
  have h2 := two_binom2 (((n - r : ℕ) : ℤ) - ((2 * r : ℕ) : ℤ))
  rw [hnr] at h1 h2 ⊢
  push_cast at h1 h2 ⊢
  linarith

theorem bottomEx_cast (ε : ℕ → Bool) (n r s : ℕ) (hr : r < n) (hs : s < n) :
    (bottomEx ε n r (2 * s + 2) : ℤ) =
      ((r : ℤ) - s) ^ 2 - ((r : ℤ) - s) + prefixCount ε (8 * n + r - 2 * s - 1) -
        prefixCount ε (8 * n - r - 1) := by
  rw [bottomEx_eq ε n r _ hr, Int.toNat_of_nonneg, Eb_formula ε n r s hr hs]
  have := (bottom_pivot ε n r hr).1 (2 * s + 2) (by omega)
  linarith

theorem topEx_cast (ε : ℕ → Bool) (n r s : ℕ) (hr : r < n) (hs : s < n) :
    (topEx ε n r (2 * s) : ℤ) =
      ((r : ℤ) - s) * ((r : ℤ) - s + 1) + prefixCount ε (9 * n - 3 * r) -
        prefixCount ε (9 * n - r - 2 * s) := by
  rw [topEx_eq ε n r _ hr, Int.toNat_of_nonneg, Et_formula ε n r s hr hs]
  have := (top_pivot ε n r hr).1 (2 * s) (by omega)
  linarith

/-! The bit expansions of the exponents next to the pivots -/

theorem bot_b1 (ε : ℕ → Bool) (n r : ℕ) (hr : r + 1 < n) :
    (bottomEx ε n (r) (2 * (r + 1) + 2) : ℤ) = 2 - bz ε (8 * n - r - 5 + 2) - bz ε (8 * n - r - 5 + 3) := by
  have c := bottomEx_cast ε n (r) (r + 1) (by omega) (by omega)
  rw [show 8 * n + r - 2 * (r + 1) - 1 = 8 * n - r - 5 + 2 by omega, show 8 * n - r - 1 = 8 * n - r - 5 + 4 by omega] at c
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := pc_add ε (8 * n - r - 5)
  push_cast at c
  linarith only [c, h2, h4]

theorem bot_b2 (ε : ℕ → Bool) (n r : ℕ) (hr : r + 1 < n) :
    (bottomEx ε n (r + 1) (2 * r + 2) : ℤ) = bz ε (8 * n - r - 5 + 3) + bz ε (8 * n - r - 5 + 4) := by
  have c := bottomEx_cast ε n (r + 1) (r) (by omega) (by omega)
  rw [show 8 * n + (r + 1) - 2 * r - 1 = 8 * n - r - 5 + 5 by omega, show 8 * n - (r + 1) - 1 = 8 * n - r - 5 + 3 by omega] at c
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := pc_add ε (8 * n - r - 5)
  push_cast at c
  linarith only [c, h5, h3]

theorem bot_b3 (ε : ℕ → Bool) (n r : ℕ) (hr : r + 2 < n) :
    (bottomEx ε n (r) (2 * (r + 2) + 2) : ℤ) = 6 - bz ε (8 * n - r - 5) - bz ε (8 * n - r - 5 + 1) - bz ε (8 * n - r - 5 + 2) - bz ε (8 * n - r - 5 + 3) := by
  have c := bottomEx_cast ε n (r) (r + 2) (by omega) (by omega)
  rw [show 8 * n + r - 2 * (r + 2) - 1 = 8 * n - r - 5 by omega, show 8 * n - r - 1 = 8 * n - r - 5 + 4 by omega] at c
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := pc_add ε (8 * n - r - 5)
  push_cast at c
  linarith only [c, h4]

theorem bot_b4 (ε : ℕ → Bool) (n r : ℕ) (hr : r + 2 < n) :
    (bottomEx ε n (r + 2) (2 * r + 2) : ℤ) = 2 + bz ε (8 * n - r - 5 + 2) + bz ε (8 * n - r - 5 + 3) + bz ε (8 * n - r - 5 + 4) + bz ε (8 * n - r - 5 + 5) := by
  have c := bottomEx_cast ε n (r + 2) (r) (by omega) (by omega)
  rw [show 8 * n + (r + 2) - 2 * r - 1 = 8 * n - r - 5 + 6 by omega, show 8 * n - (r + 2) - 1 = 8 * n - r - 5 + 2 by omega] at c
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := pc_add ε (8 * n - r - 5)
  push_cast at c
  linarith only [c, h6, h2]

theorem bot_b5 (ε : ℕ → Bool) (n r : ℕ) (hr : r + 2 < n) :
    (bottomEx ε n (r + 1) (2 * (r + 2) + 2) : ℤ) = 2 - bz ε (8 * n - r - 5 + 1) - bz ε (8 * n - r - 5 + 2) := by
  have c := bottomEx_cast ε n (r + 1) (r + 2) (by omega) (by omega)
  rw [show 8 * n + (r + 1) - 2 * (r + 2) - 1 = 8 * n - r - 5 + 1 by omega, show 8 * n - (r + 1) - 1 = 8 * n - r - 5 + 3 by omega] at c
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := pc_add ε (8 * n - r - 5)
  push_cast at c
  linarith only [c, h1, h3]

theorem bot_b6 (ε : ℕ → Bool) (n r : ℕ) (hr : r + 2 < n) :
    (bottomEx ε n (r + 2) (2 * (r + 1) + 2) : ℤ) = bz ε (8 * n - r - 5 + 2) + bz ε (8 * n - r - 5 + 3) := by
  have c := bottomEx_cast ε n (r + 2) (r + 1) (by omega) (by omega)
  rw [show 8 * n + (r + 2) - 2 * (r + 1) - 1 = 8 * n - r - 5 + 4 by omega, show 8 * n - (r + 2) - 1 = 8 * n - r - 5 + 2 by omega] at c
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := pc_add ε (8 * n - r - 5)
  push_cast at c
  linarith only [c, h4, h2]

theorem top_t1 (ε : ℕ → Bool) (n r : ℕ) (hr : r + 1 < n) :
    (topEx ε n (r) (2 * (r + 1)) : ℤ) = bz ε (9 * n - 3 * r - 6 + 4) + bz ε (9 * n - 3 * r - 6 + 5) := by
  have c := topEx_cast ε n (r) (r + 1) (by omega) (by omega)
  rw [show 9 * n - 3 * r = 9 * n - 3 * r - 6 + 6 by omega, show 9 * n - r - 2 * (r + 1) = 9 * n - 3 * r - 6 + 4 by omega] at c
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := pc_add ε (9 * n - 3 * r - 6)
  push_cast at c
  linarith only [c, h6, h4]

theorem top_t2 (ε : ℕ → Bool) (n r : ℕ) (hr : r + 1 < n) :
    (topEx ε n (r + 1) (2 * r) : ℤ) = 2 - bz ε (9 * n - 3 * r - 6 + 3) - bz ε (9 * n - 3 * r - 6 + 4) := by
  have c := topEx_cast ε n (r + 1) (r) (by omega) (by omega)
  rw [show 9 * n - 3 * (r + 1) = 9 * n - 3 * r - 6 + 3 by omega, show 9 * n - (r + 1) - 2 * r = 9 * n - 3 * r - 6 + 5 by omega] at c
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := pc_add ε (9 * n - 3 * r - 6)
  push_cast at c
  linarith only [c, h3, h5]

theorem top_t3 (ε : ℕ → Bool) (n r : ℕ) (hr : r + 2 < n) :
    (topEx ε n (r) (2 * (r + 2)) : ℤ) = 2 + bz ε (9 * n - 3 * r - 6 + 2) + bz ε (9 * n - 3 * r - 6 + 3) + bz ε (9 * n - 3 * r - 6 + 4) + bz ε (9 * n - 3 * r - 6 + 5) := by
  have c := topEx_cast ε n (r) (r + 2) (by omega) (by omega)
  rw [show 9 * n - 3 * r = 9 * n - 3 * r - 6 + 6 by omega, show 9 * n - r - 2 * (r + 2) = 9 * n - 3 * r - 6 + 2 by omega] at c
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := pc_add ε (9 * n - 3 * r - 6)
  push_cast at c
  linarith only [c, h6, h2]

theorem top_t4 (ε : ℕ → Bool) (n r : ℕ) (hr : r + 2 < n) :
    (topEx ε n (r + 2) (2 * r) : ℤ) = 6 - bz ε (9 * n - 3 * r - 6) - bz ε (9 * n - 3 * r - 6 + 1) - bz ε (9 * n - 3 * r - 6 + 2) - bz ε (9 * n - 3 * r - 6 + 3) := by
  have c := topEx_cast ε n (r + 2) (r) (by omega) (by omega)
  rw [show 9 * n - 3 * (r + 2) = 9 * n - 3 * r - 6 by omega, show 9 * n - (r + 2) - 2 * r = 9 * n - 3 * r - 6 + 4 by omega] at c
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := pc_add ε (9 * n - 3 * r - 6)
  push_cast at c
  linarith only [c, h4]

theorem top_t5 (ε : ℕ → Bool) (n r : ℕ) (hr : r + 2 < n) :
    (topEx ε n (r + 1) (2 * (r + 2)) : ℤ) = bz ε (9 * n - 3 * r - 6 + 1) + bz ε (9 * n - 3 * r - 6 + 2) := by
  have c := topEx_cast ε n (r + 1) (r + 2) (by omega) (by omega)
  rw [show 9 * n - 3 * (r + 1) = 9 * n - 3 * r - 6 + 3 by omega, show 9 * n - (r + 1) - 2 * (r + 2) = 9 * n - 3 * r - 6 + 1 by omega] at c
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := pc_add ε (9 * n - 3 * r - 6)
  push_cast at c
  linarith only [c, h3, h1]

theorem top_t6 (ε : ℕ → Bool) (n r : ℕ) (hr : r + 2 < n) :
    (topEx ε n (r + 2) (2 * (r + 1)) : ℤ) = 2 - bz ε (9 * n - 3 * r - 6) - bz ε (9 * n - 3 * r - 6 + 1) := by
  have c := topEx_cast ε n (r + 2) (r + 1) (by omega) (by omega)
  rw [show 9 * n - 3 * (r + 2) = 9 * n - 3 * r - 6 by omega, show 9 * n - (r + 2) - 2 * (r + 1) = 9 * n - 3 * r - 6 + 2 by omega] at c
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := pc_add ε (9 * n - 3 * r - 6)
  push_cast at c
  linarith only [c, h2]

theorem bz_bounds (ε : ℕ → Bool) (j : ℕ) : 0 ≤ bz ε j ∧ bz ε j ≤ 1 := by
  rcases bz_cases ε j with h | h <;> rw [h] <;> constructor <;> norm_num

theorem ex_ge_aux (x d : ℕ) (X : ℤ) (h : (x : ℤ) = (d : ℤ) ^ 2 - d + X) (hX : 0 ≤ X) :
    d * (d - 1) ≤ x := by
  rcases d with _ | e
  · simp
  · have : (((e + 1) * (e + 1 - 1) : ℕ) : ℤ) ≤ x := by
      rw [h]
      push_cast [Nat.add_sub_cancel]
      nlinarith
    exact_mod_cast this

theorem bottom_chartData (ε : ℕ → Bool) (n : ℕ) (hn : 2 ≤ n) :
    ChartData n 2 (bottomEx ε n) where
  hδ := by norm_num
  h1 := fun r hr => by
    rw [bottomEx_eq ε n r _ hr]
    simp
  h2 := fun r s hr hs => by
    have h := bottomEx_cast ε n r s hr hs
    constructor
    · rcases le_total s r with hsr | hrs
      · obtain ⟨d, rfl⟩ : ∃ d, r = s + d := ⟨r - s, by omega⟩
        have e : s + d - s = d := by omega
        rw [e]
        have hb := pc_bounds ε (j := 8 * n - (s + d) - 1) (k := 8 * n + (s + d) - 2 * s - 1)
          (by omega)
        exact ex_ge_aux _ d _ (by rw [h]; push_cast; ring) hb.1
      · simp [Nat.sub_eq_zero_of_le hrs]
    · rcases le_total r s with hrs | hsr
      · obtain ⟨d, rfl⟩ : ∃ d, s = r + d := ⟨s - r, by omega⟩
        have e : r + d - r = d := by omega
        rw [e]
        have hb := pc_bounds ε (j := 8 * n + r - 2 * (r + d) - 1) (k := 8 * n - r - 1)
          (by omega)
        have hk : (((8 * n - r - 1 : ℕ) : ℤ) - ((8 * n + r - 2 * (r + d) - 1 : ℕ) : ℤ)) = 2 * d := by
          omega
        exact ex_ge_aux _ d (2 * d + prefixCount ε (8 * n + r - 2 * (r + d) - 1) -
          prefixCount ε (8 * n - r - 1)) (by rw [h]; push_cast; ring) (by linarith [hb.2])
      · simp [Nat.sub_eq_zero_of_le hsr]
  h3 := fun r hr => by
    have e1 := bot_b1 ε n r hr
    have e2 := bot_b2 ε n r hr
    have := bz_bounds ε (8 * n - r - 5 + 2)
    have := bz_bounds ε (8 * n - r - 5 + 3)
    have := bz_bounds ε (8 * n - r - 5 + 4)
    omega
  h4 := fun r hr => by
    have e1 := bot_b1 ε n r hr
    have e2 := bot_b2 ε n r hr
    have := bz_bounds ε (8 * n - r - 5 + 2)
    have := bz_bounds ε (8 * n - r - 5 + 3)
    have := bz_bounds ε (8 * n - r - 5 + 4)
    omega
  h5 := fun r hr => by
    have e1 := bot_b1 ε n r (by omega)
    have e2 := bot_b2 ε n r (by omega)
    have e3 := bot_b3 ε n r hr
    have e4 := bot_b4 ε n r hr
    have e5 := bot_b5 ε n r hr
    have e6 := bot_b6 ε n r hr
    have := bz_bounds ε (8 * n - r - 5)
    have := bz_bounds ε (8 * n - r - 5 + 1)
    have := bz_bounds ε (8 * n - r - 5 + 2)
    have := bz_bounds ε (8 * n - r - 5 + 3)
    have := bz_bounds ε (8 * n - r - 5 + 4)
    have := bz_bounds ε (8 * n - r - 5 + 5)
    have e : r + 1 + 1 = r + 2 := rfl
    simp only [incr, e]
    omega
  h6 := fun r hr f hf h0 => by
    rw [bottomEx_eq ε n r f hr] at h0
    have h1 := (bottom_pivot ε n r hr).1 f (by omega)
    have := (bottom_pivot ε n r hr).2 f (by omega) (by omega)
    omega

theorem top_chartData (ε : ℕ → Bool) (n : ℕ) (hn : 2 ≤ n) :
    ChartData n 0 (topEx ε n) where
  hδ := by norm_num
  h1 := fun r hr => by
    rw [topEx_eq ε n r _ hr]
    simp
  h2 := fun r s hr hs => by
    simp only [Nat.add_zero]
    have h := topEx_cast ε n r s hr hs
    constructor
    · rcases le_total s r with hsr | hrs
      · obtain ⟨d, rfl⟩ : ∃ d, r = s + d := ⟨r - s, by omega⟩
        have e : s + d - s = d := by omega
        rw [e]
        have hb := pc_bounds ε (j := 9 * n - 3 * (s + d)) (k := 9 * n - (s + d) - 2 * s)
          (by omega)
        have hk : (((9 * n - (s + d) - 2 * s : ℕ) : ℤ) - ((9 * n - 3 * (s + d) : ℕ) : ℤ)) = 2 * d := by
          omega
        exact ex_ge_aux _ d (2 * d + prefixCount ε (9 * n - 3 * (s + d)) -
          prefixCount ε (9 * n - (s + d) - 2 * s)) (by rw [h]; push_cast; ring) (by linarith [hb.2])
      · simp [Nat.sub_eq_zero_of_le hrs]
    · rcases le_total r s with hrs | hsr
      · obtain ⟨d, rfl⟩ : ∃ d, s = r + d := ⟨s - r, by omega⟩
        have e : r + d - r = d := by omega
        rw [e]
        have hb := pc_bounds ε (j := 9 * n - r - 2 * (r + d)) (k := 9 * n - 3 * r) (by omega)
        exact ex_ge_aux _ d (prefixCount ε (9 * n - 3 * r) - prefixCount ε (9 * n - r - 2 * (r + d)))
          (by rw [h]; push_cast; ring) hb.1
      · simp [Nat.sub_eq_zero_of_le hsr]
  h3 := fun r hr => by
    simp only [Nat.add_zero]
    have e1 := top_t1 ε n r hr
    have e2 := top_t2 ε n r hr
    have := bz_bounds ε (9 * n - 3 * r - 6 + 3)
    have := bz_bounds ε (9 * n - 3 * r - 6 + 4)
    have := bz_bounds ε (9 * n - 3 * r - 6 + 5)
    omega
  h4 := fun r hr => by
    simp only [Nat.add_zero]
    have e1 := top_t1 ε n r hr
    have e2 := top_t2 ε n r hr
    have := bz_bounds ε (9 * n - 3 * r - 6 + 3)
    have := bz_bounds ε (9 * n - 3 * r - 6 + 4)
    have := bz_bounds ε (9 * n - 3 * r - 6 + 5)
    omega
  h5 := fun r hr => by
    have e1 := top_t1 ε n r (by omega)
    have e2 := top_t2 ε n r (by omega)
    have e3 := top_t3 ε n r hr
    have e4 := top_t4 ε n r hr
    have e5 := top_t5 ε n r hr
    have e6 := top_t6 ε n r hr
    have := bz_bounds ε (9 * n - 3 * r - 6)
    have := bz_bounds ε (9 * n - 3 * r - 6 + 1)
    have := bz_bounds ε (9 * n - 3 * r - 6 + 2)
    have := bz_bounds ε (9 * n - 3 * r - 6 + 3)
    have := bz_bounds ε (9 * n - 3 * r - 6 + 4)
    have := bz_bounds ε (9 * n - 3 * r - 6 + 5)
    have e : r + 1 + 1 = r + 2 := rfl
    simp only [incr, e, Nat.add_zero]
    omega
  h6 := fun r hr f hf h0 => by
    rw [topEx_eq ε n r f hr] at h0
    have h1 := (top_pivot ε n r hr).1 f (by omega)
    have := (top_pivot ε n r hr).2 f (by omega) (by omega)
    omega

theorem claim : statement := fun ε n hn =>
  ⟨chartStatement_of (bottom_chartData ε n hn) (by omega),
    chartStatement_of (top_chartData ε n hn) (by omega)⟩

end Collatz.L12107
