/-
Collatz/SpinePotential/L8975_SourceMergerCapitalBudgets/Proof.lean -- proof
of claim L8975.

Wiki claim: wiki/theory/spine_potential/L8975_source_merger_capital_budgets
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Real analysis: the increments of `t^p` and of `t log t` are monotone
  (`incr_rpow`, `incr_phi`), hence the defect `f(sum a) - sum f(a)` is
  monotone in every coordinate, first for finite sums
  (`defect_mono_fin`) then for summable families (`defect_mono_tsum`);
  `delta_ineq` is the norm-defect bound `S - ||a||_p <= (1-1/p)[S log S -
  sum a log a]` (the card's Jensen step, via `exp t >= 1 + t`).
* Coarsening: for an abstract merger map `R` and prices `0 <= d <= 1`,
  `Cseq` is the original capital and `Bseq` the normalised law; `cb_props`
  gives `Bseq <= Cseq` and conservation of the total, `cphi_summable` the
  summability of the capital entropy terms, and `abstract_budgets` bounds
  each `D_g(y)`, `delta_g(y)` by the capital increments, which telescope
  (`summable_tsum_le`) to the two budgets.
* The shortcut map: `lam_mul_le` is the positive carry `T^t(x) >= lambda_t(x) x`,
  giving `d_le_one`; `b_succ` and `b_eq_Bseq` identify `b_g = G^g v / x^s`
  with `Bseq`, and `budgets_of_source` transports the abstract budgets.
* Sources: `summable_Kw` is the divisor-layer summation
  `sum_n 2^(v_3 n) n^(-sigma) < infinity` (`sigma > 1`), giving `Z < infinity`
  and the finite source entropy (`summable_b0_vw`, `summable_phi_b0_vw`);
  a finite restriction has finitely supported `b_0`, and `claim` assembles
  the full-source and restricted budgets.
-/
import Collatz.SpinePotential.L8975_SourceMergerCapitalBudgets.Statement

open Filter Topology

namespace Collatz.L8975

/-- `phi x = x log x`. -/
noncomputable def phi (x : ℝ) : ℝ := x * Real.log x

theorem incr_of_deriv_mono {f f' : ℝ → ℝ} (hc : ContinuousOn f (Set.Ici 0))
    (hd : ∀ t, 0 < t → HasDerivAt f (f' t) t) (hm : MonotoneOn f' (Set.Ioi 0))
    {x A A' : ℝ} (hx : 0 ≤ x) (hA : 0 ≤ A) (hAA : A ≤ A') :
    f (A + x) - f A ≤ f (A' + x) - f A' := by
  have key : MonotoneOn (fun t => f (t + x) - f t) (Set.Ici 0) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
    · refine ContinuousOn.sub ?_ hc
      exact hc.comp (continuousOn_id.add continuousOn_const)
        (fun t ht => by simp only [Set.mem_Ici] at ht ⊢; linarith)
    · intro t ht
      rw [interior_Ici] at ht
      have ht' : 0 < t := ht
      have h1 := ((hd (t + x) (by linarith)).comp_add_const t x).sub (hd t ht')
      exact h1.differentiableAt.differentiableWithinAt
    · intro t ht
      rw [interior_Ici] at ht
      have ht' : 0 < t := ht
      have h1 : HasDerivAt (fun t => f (t + x) - f t) (f' (t + x) - f' t) t :=
        ((hd (t + x) (by linarith)).comp_add_const t x).sub (hd t ht')
      rw [h1.deriv]
      have := hm ht' (show t + x ∈ Set.Ioi (0:ℝ) from by simp only [Set.mem_Ioi]; linarith)
        (by linarith)
      linarith
  have := key (show A ∈ Set.Ici (0:ℝ) from hA) (show A' ∈ Set.Ici (0:ℝ) from le_trans hA hAA) hAA
  simpa [add_comm] using this

theorem incr_rpow {p : ℝ} (hp : 1 ≤ p) {x A A' : ℝ} (hx : 0 ≤ x) (hA : 0 ≤ A)
    (hAA : A ≤ A') : (A + x) ^ p - A ^ p ≤ (A' + x) ^ p - A' ^ p := by
  refine incr_of_deriv_mono (f := fun t : ℝ => t ^ p) (f' := fun t => p * t ^ (p - 1))
    (Real.continuous_rpow_const (by linarith)).continuousOn
    (fun t ht => Real.hasDerivAt_rpow_const (Or.inl ht.ne')) ?_ hx hA hAA
  intro u hu v hv huv
  have hu' : 0 < u := hu
  exact mul_le_mul_of_nonneg_left (Real.rpow_le_rpow hu'.le huv (by linarith)) (by linarith)

theorem incr_phi {x A A' : ℝ} (hx : 0 ≤ x) (hA : 0 ≤ A) (hAA : A ≤ A') :
    phi (A + x) - phi A ≤ phi (A' + x) - phi A' := by
  refine incr_of_deriv_mono (f := phi) (f' := fun t => Real.log t + 1)
    Real.continuous_mul_log.continuousOn
    (fun t ht => Real.hasDerivAt_mul_log ht.ne') ?_ hx hA hAA
  intro u hu v hv huv
  have hu' : 0 < u := hu
  have := Real.log_le_log hu' huv
  linarith

theorem defect_mono_fin {ι : Type*} (f : ℝ → ℝ)
    (hinc : ∀ x A A' : ℝ, 0 ≤ x → 0 ≤ A → A ≤ A' → f (A + x) - f A ≤ f (A' + x) - f A')
    (s : Finset ι) (a a' : ι → ℝ) (h0 : ∀ i, 0 ≤ a i) (hle : ∀ i, a i ≤ a' i) :
    f (∑ i ∈ s, a i) - ∑ i ∈ s, f (a i) ≤ f (∑ i ∈ s, a' i) - ∑ i ∈ s, f (a' i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert j s hj ih =>
    rw [Finset.sum_insert hj, Finset.sum_insert hj, Finset.sum_insert hj,
      Finset.sum_insert hj]
    have hA : 0 ≤ ∑ i ∈ s, a i := Finset.sum_nonneg (fun i _ => h0 i)
    have hAA : ∑ i ∈ s, a i ≤ ∑ i ∈ s, a' i := Finset.sum_le_sum (fun i _ => hle i)
    have h1 := hinc (a j) _ _ (h0 j) hA hAA
    have h2 := hinc (∑ i ∈ s, a' i) (a j) (a' j) (le_trans hA hAA) (h0 j) (hle j)
    rw [add_comm (∑ i ∈ s, a i) (a j), add_comm (∑ i ∈ s, a' i) (a j)] at h1
    linarith

theorem defect_mono_tsum {ι : Type*} (f : ℝ → ℝ) (hfc : Continuous f)
    (hinc : ∀ x A A' : ℝ, 0 ≤ x → 0 ≤ A → A ≤ A' → f (A + x) - f A ≤ f (A' + x) - f A')
    (a a' : ι → ℝ) (h0 : ∀ i, 0 ≤ a i) (hle : ∀ i, a i ≤ a' i) (ha' : Summable a')
    (hfa : Summable (fun i => f (a i))) (hfa' : Summable (fun i => f (a' i))) :
    f (∑' i, a i) - ∑' i, f (a i) ≤ f (∑' i, a' i) - ∑' i, f (a' i) := by
  have ha : Summable a := Summable.of_nonneg_of_le h0 hle ha'
  have t1 := ((hfc.tendsto _).comp ha.hasSum).sub hfa.hasSum
  have t2 := ((hfc.tendsto _).comp ha'.hasSum).sub hfa'.hasSum
  exact le_of_tendsto_of_tendsto' t1 t2
    (fun s => defect_mono_fin f hinc s a a' h0 hle)

theorem rpow_eq_mul {S p : ℝ} (hS : 0 ≤ S) (hp : 1 ≤ p) : S ^ p = S * S ^ (p - 1) := by
  rcases hS.eq_or_lt with h | h
  · subst h
    rw [Real.zero_rpow (by linarith)]
    simp
  · rw [← Real.rpow_one_add' h.le (by linarith)]
    congr 1
    ring

theorem rpow_le_mul {a S p : ℝ} (h0 : 0 ≤ a) (hS : a ≤ S) (hp : 1 ≤ p) :
    a ^ p ≤ a * S ^ (p - 1) := by
  rw [rpow_eq_mul h0 hp]
  exact mul_le_mul_of_nonneg_left (Real.rpow_le_rpow h0 hS (by linarith)) h0

theorem summable_rpow_of_summable {ι : Type*} {a : ι → ℝ} (h0 : ∀ i, 0 ≤ a i)
    (ha : Summable a) {p : ℝ} (hp : 1 ≤ p) : Summable (fun i => a i ^ p) := by
  refine Summable.of_nonneg_of_le (fun i => Real.rpow_nonneg (h0 i) _) (fun i => ?_)
    (ha.mul_right ((∑' j, a j) ^ (p - 1)))
  exact rpow_le_mul (h0 i) (ha.le_tsum i (fun j _ => h0 j)) hp

theorem tsum_rpow_le {ι : Type*} {a : ι → ℝ} (h0 : ∀ i, 0 ≤ a i)
    (ha : Summable a) {p : ℝ} (hp : 1 ≤ p) : ∑' i, a i ^ p ≤ (∑' i, a i) ^ p := by
  have hS : 0 ≤ ∑' i, a i := tsum_nonneg h0
  calc ∑' i, a i ^ p ≤ ∑' i, a i * (∑' j, a j) ^ (p - 1) :=
        (summable_rpow_of_summable h0 ha hp).tsum_le_tsum
          (fun i => rpow_le_mul (h0 i) (ha.le_tsum i (fun j _ => h0 j)) hp)
          (ha.mul_right _)
    _ = (∑' i, a i) ^ p := by rw [tsum_mul_right, ← rpow_eq_mul hS hp]

theorem phi_abs_le {x y : ℝ} (hx : 0 ≤ x) (hxy : x ≤ y) : |phi x| ≤ y + |phi y| := by
  rcases hx.eq_or_lt with h | h
  · subst h
    simp only [phi, zero_mul, abs_zero]
    exact add_nonneg (le_trans hx hxy) (abs_nonneg _)
  have hy : 0 < y := lt_of_lt_of_le h hxy
  have hlog : Real.log x ≤ Real.log y := Real.log_le_log h hxy
  have hup : phi x ≤ |phi y| := by
    unfold phi
    rcases le_total 0 (Real.log y) with hl | hl
    · calc x * Real.log x ≤ x * Real.log y := mul_le_mul_of_nonneg_left hlog hx
        _ ≤ y * Real.log y := mul_le_mul_of_nonneg_right hxy hl
        _ ≤ |y * Real.log y| := le_abs_self _
    · calc x * Real.log x ≤ x * Real.log y := mul_le_mul_of_nonneg_left hlog hx
        _ ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hx hl
        _ ≤ |y * Real.log y| := abs_nonneg _
  have hlow : -phi x ≤ y + |phi y| := by
    unfold phi
    have h1 : Real.log (y / x) ≤ y / x - 1 := Real.log_le_sub_one_of_pos (div_pos hy h)
    have h2 : x * Real.log (y / x) ≤ y - x := by
      calc x * Real.log (y / x) ≤ x * (y / x - 1) := mul_le_mul_of_nonneg_left h1 hx
        _ = y - x := by field_simp
    have h3 : Real.log (y / x) = Real.log y - Real.log x := Real.log_div hy.ne' h.ne'
    rw [h3] at h2
    have h4 : -(x * Real.log x) ≤ y - x + x * (-Real.log y) := by nlinarith
    have h5 : x * (-Real.log y) ≤ |y * Real.log y| := by
      rcases le_total 0 (Real.log y) with hl | hl
      · have : x * (-Real.log y) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hx (by linarith)
        exact le_trans this (abs_nonneg _)
      · calc x * (-Real.log y) ≤ y * (-Real.log y) :=
              mul_le_mul_of_nonneg_right hxy (by linarith)
          _ = -(y * Real.log y) := by ring
          _ ≤ |y * Real.log y| := neg_le_abs _
    linarith
  exact abs_le.mpr ⟨by linarith, by linarith [abs_nonneg (phi y)]⟩

theorem fiber_hasSum {ι : Type*} (R : ι → ι) {f : ι → ℝ} {a : ℝ} (hf : HasSum f a) :
    HasSum (fun y => ∑' x : {x : ι // R x = y}, f x) a :=
  hf.tsum_fiberwise R

theorem delta_ineq {ι : Type*} {a : ι → ℝ} (h0 : ∀ i, 0 ≤ a i) (ha : Summable a)
    {p : ℝ} (hp : 1 < p) (hap : Summable (fun i => a i ^ p))
    (haφ : Summable (fun i => phi (a i))) :
    ∑' i, a i - (∑' i, a i ^ p) ^ (1 / p) ≤
      (1 - 1 / p) * (phi (∑' i, a i) - ∑' i, phi (a i)) := by
  set S := ∑' i, a i with hSdef
  have hS0 : 0 ≤ S := tsum_nonneg h0
  rcases hS0.eq_or_lt with hS | hS
  · have hz : ∀ i, a i = 0 := by
      have h : HasSum a S := ha.hasSum
      rw [← hS] at h
      exact fun i => congrFun ((hasSum_zero_iff_of_nonneg h0).1 h) i
    simp only [hz, ← hS, phi]
    simp [Real.zero_rpow (show p ≠ 0 by linarith)]
    exact Real.rpow_nonneg le_rfl _
  set E := ∑' i, phi (a i) with hE
  set κ := Real.exp ((p - 1) * (E / S)) with hκ
  have hκpos : 0 < κ := Real.exp_pos _
  have term : ∀ i, κ * (a i + (p - 1) * (phi (a i) - E / S * a i)) ≤ a i ^ p := by
    intro i
    rcases (h0 i).eq_or_lt with h | h
    · rw [← h]; simp [phi, Real.zero_rpow (show p ≠ 0 by linarith)]
    · have h1 : a i ^ p = a i * a i ^ (p - 1) := rpow_eq_mul h.le hp.le
      have h2 : a i ^ (p - 1) = κ * Real.exp ((p - 1) * (Real.log (a i) - E / S)) := by
        rw [Real.rpow_def_of_pos h, hκ, ← Real.exp_add]
        congr 1; ring
      have h3 := Real.add_one_le_exp ((p - 1) * (Real.log (a i) - E / S))
      have h4 : κ * (1 + (p - 1) * (Real.log (a i) - E / S)) ≤ a i ^ (p - 1) := by
        rw [h2]
        exact mul_le_mul_of_nonneg_left (by linarith) hκpos.le
      have h5 : κ * (a i + (p - 1) * (phi (a i) - E / S * a i)) =
          a i * (κ * (1 + (p - 1) * (Real.log (a i) - E / S))) := by
        unfold phi; ring
      rw [h1, h5]
      exact mul_le_mul_of_nonneg_left h4 h.le
  have hsum1 : Summable (fun i => κ * (a i + (p - 1) * (phi (a i) - E / S * a i))) :=
    (ha.add ((haφ.sub (ha.mul_left _)).mul_left _)).mul_left _
  have hP : κ * S ≤ ∑' i, a i ^ p := by
    have h1 := hsum1.tsum_le_tsum term hap
    have h2 : ∑' i, κ * (a i + (p - 1) * (phi (a i) - E / S * a i)) = κ * S := by
      rw [tsum_mul_left, ha.tsum_add ((haφ.sub (ha.mul_left _)).mul_left _), tsum_mul_left,
        haφ.tsum_sub (ha.mul_left _), tsum_mul_left]
      have : E - E / S * S = 0 := by field_simp; ring
      rw [← hSdef, ← hE]
      rw [this]; ring
    linarith
  set q := 1 / p with hq
  have hq0 : 0 < q := by positivity
  have h1 : (κ * S) ^ q ≤ (∑' i, a i ^ p) ^ q := Real.rpow_le_rpow (by positivity) hP hq0.le
  have h2 : (κ * S) ^ q = S * Real.exp ((1 - q) * (E / S - Real.log S)) := by
    rw [Real.mul_rpow hκpos.le hS.le, hκ, ← Real.exp_mul, Real.rpow_def_of_pos hS]
    have hpq : (p - 1) * q = 1 - q := by rw [hq]; field_simp
    have h6 : (p - 1) * (E / S) * q = (1 - q) * (E / S) := by rw [← hpq]; ring
    rw [← Real.exp_add]
    calc Real.exp ((p - 1) * (E / S) * q + Real.log S * q)
        = Real.exp (Real.log S) * Real.exp ((1 - q) * (E / S - Real.log S)) := by
          rw [← Real.exp_add]; congr 1; rw [h6]; ring
      _ = _ := by rw [Real.exp_log hS]
  have h3 := Real.add_one_le_exp ((1 - q) * (E / S - Real.log S))
  have h4 : S * (1 + (1 - q) * (E / S - Real.log S)) ≤ (∑' i, a i ^ p) ^ q := by
    calc S * (1 + (1 - q) * (E / S - Real.log S)) ≤ S * Real.exp ((1 - q) * (E / S - Real.log S)) :=
          mul_le_mul_of_nonneg_left (by linarith) hS.le
      _ = (κ * S) ^ q := h2.symm
      _ ≤ _ := h1
  have h5 : S * ((1 - q) * (E / S - Real.log S)) = -((1 - q) * (phi S - E)) := by
    unfold phi; field_simp; ring
  nlinarith [h4, h5]

theorem phi_le_mul_log {a M : ℝ} (h0 : 0 ≤ a) (hM : a ≤ M) : phi a ≤ a * Real.log M := by
  rcases h0.eq_or_lt with h | h
  · subst h; simp [phi]
  · exact mul_le_mul_of_nonneg_left (Real.log_le_log h hM) h0

theorem tsum_phi_le {ι : Type*} {a : ι → ℝ} (h0 : ∀ i, 0 ≤ a i) (ha : Summable a)
    (haφ : Summable (fun i => phi (a i))) : ∑' i, phi (a i) ≤ phi (∑' i, a i) := by
  have : ∑' i, phi (a i) ≤ ∑' i, a i * Real.log (∑' j, a j) :=
    haφ.tsum_le_tsum (fun i => phi_le_mul_log (h0 i) (ha.le_tsum i (fun j _ => h0 j)))
      (ha.mul_right _)
  rwa [tsum_mul_right] at this

theorem summable_tsum_le {ι : Type*} {f ε : ℕ → ι → ℝ} (hf0 : ∀ g y, 0 ≤ f g y)
    (hfε : ∀ g y, f g y ≤ ε g y) (hε : ∀ g, Summable (ε g)) {K : ℝ}
    (hK : ∀ N, ∑ g ∈ Finset.range N, ∑' y, ε g y ≤ K) :
    Summable (fun gy : ℕ × ι => f gy.1 gy.2) ∧ ∑' gy : ℕ × ι, f gy.1 gy.2 ≤ K := by
  classical
  have hbd : ∀ u : Finset (ℕ × ι), ∑ gy ∈ u, f gy.1 gy.2 ≤ K := by
    intro u
    obtain ⟨N, hN⟩ : ∃ N, ∀ gy ∈ u, gy.1 < N :=
      ⟨u.sup Prod.fst + 1, fun gy hgy => Nat.lt_succ_of_le (Finset.le_sup (f := Prod.fst) hgy)⟩
    have hsub : u ⊆ Finset.range N ×ˢ u.image Prod.snd := by
      intro gy hgy
      exact Finset.mem_product.2 ⟨Finset.mem_range.2 (hN gy hgy),
        Finset.mem_image.2 ⟨gy, hgy, rfl⟩⟩
    calc ∑ gy ∈ u, f gy.1 gy.2
        ≤ ∑ gy ∈ Finset.range N ×ˢ u.image Prod.snd, f gy.1 gy.2 :=
          Finset.sum_le_sum_of_subset_of_nonneg hsub (fun gy _ _ => hf0 _ _)
      _ = ∑ g ∈ Finset.range N, ∑ y ∈ u.image Prod.snd, f g y := Finset.sum_product _ _ _
      _ ≤ ∑ g ∈ Finset.range N, ∑ y ∈ u.image Prod.snd, ε g y :=
          Finset.sum_le_sum (fun g _ => Finset.sum_le_sum (fun y _ => hfε g y))
      _ ≤ ∑ g ∈ Finset.range N, ∑' y, ε g y :=
          Finset.sum_le_sum (fun g _ =>
            (hε g).sum_le_tsum _ (fun y _ => le_trans (hf0 g y) (hfε g y)))
      _ ≤ K := hK N
  have hnn : 0 ≤ fun gy : ℕ × ι => f gy.1 gy.2 := fun gy => hf0 _ _
  exact ⟨summable_of_sum_le hnn hbd, Real.tsum_le_of_sum_le hnn hbd⟩

section Abstract

variable {ι : Type} (R : ι → ι) (d : ι → ℝ)

/-- The original capital at generation `g`. -/
noncomputable def Cseq (c : ι → ℝ) : ℕ → ι → ℝ
  | 0 => c
  | g + 1 => fun y => ∑' x : {x : ι // R x = y}, Cseq c g x

/-- The normalised law at generation `g`. -/
noncomputable def Bseq (c : ι → ℝ) : ℕ → ι → ℝ
  | 0 => c
  | g + 1 => fun y => ∑' x : {x : ι // R x = y}, d x * Bseq c g x

theorem summable_fiber {f : ι → ℝ} (hf : Summable f) (y : ι) :
    Summable (fun x : {x : ι // R x = y} => f x) := hf.subtype _

theorem cb_props (hd0 : ∀ x, 0 ≤ d x) (hd1 : ∀ x, d x ≤ 1) {c : ι → ℝ}
    (hc0 : ∀ x, 0 ≤ c x) (hcs : Summable c) (g : ℕ) :
    (∀ y, 0 ≤ Cseq R c g y) ∧ Summable (Cseq R c g) ∧ ∑' y, Cseq R c g y = ∑' x, c x ∧
    (∀ y, 0 ≤ Bseq R d c g y ∧ Bseq R d c g y ≤ Cseq R c g y) ∧
      Summable (Bseq R d c g) := by
  induction g with
  | zero => exact ⟨hc0, hcs, rfl, fun y => ⟨hc0 y, le_rfl⟩, hcs⟩
  | succ g ih =>
    obtain ⟨hC0, hCs, hCt, hB, hBs⟩ := ih
    have hfib := fiber_hasSum R hCs.hasSum
    have hCs' : Summable (Cseq R c (g + 1)) := hfib.summable
    have hC0' : ∀ y, 0 ≤ Cseq R c (g + 1) y := fun y => tsum_nonneg (fun x => hC0 _)
    have hBle : ∀ y, 0 ≤ Bseq R d c (g + 1) y ∧
        Bseq R d c (g + 1) y ≤ Cseq R c (g + 1) y := by
      intro y
      have hle : ∀ x : {x : ι // R x = y}, d x * Bseq R d c g x ≤ Cseq R c g x :=
        fun x => (mul_le_of_le_one_left (hB x).1 (hd1 x)).trans (hB x).2
      have hnn : ∀ x : {x : ι // R x = y}, 0 ≤ d x * Bseq R d c g x :=
        fun x => mul_nonneg (hd0 x) (hB x).1
      have hsm := summable_fiber R hCs y
      exact ⟨tsum_nonneg hnn, (Summable.of_nonneg_of_le hnn hle hsm).tsum_le_tsum hle hsm⟩
    exact ⟨hC0', hCs', hfib.tsum_eq.trans hCt, hBle,
      Summable.of_nonneg_of_le (fun y => (hBle y).1) (fun y => (hBle y).2) hCs'⟩

theorem cseq_succ (c : ι → ℝ) (g : ℕ) (y : ι) :
    Cseq R c (g + 1) y = ∑' x : {x : ι // R x = y}, Cseq R c g x := rfl

theorem bseq_succ (c : ι → ℝ) (g : ℕ) (y : ι) :
    Bseq R d c (g + 1) y = ∑' x : {x : ι // R x = y}, d x * Bseq R d c g x := rfl

theorem cphi_summable (hd0 : ∀ x, 0 ≤ d x) (hd1 : ∀ x, d x ≤ 1) {c : ι → ℝ}
    (hc0 : ∀ x, 0 ≤ c x) (hcs : Summable c) (hcφ : Summable fun x => phi (c x))
    (g : ℕ) : Summable (fun x => phi (Cseq R c g x)) := by
  induction g with
  | zero => exact hcφ
  | succ g ih =>
    obtain ⟨hC0, hCs, hCt, -, -⟩ := cb_props R d hd0 hd1 hc0 hcs g
    obtain ⟨hC0', hCs', hCt', -, -⟩ := cb_props R d hd0 hd1 hc0 hcs (g + 1)
    have hfab := fiber_hasSum R ih.abs.hasSum
    refine summable_abs_iff.1 (Summable.of_nonneg_of_le (fun _ => abs_nonneg _) (fun y => ?_)
      ((hCs'.mul_right |Real.log (∑' x, c x)|).add hfab.summable))
    have hsum := summable_fiber R hCs y
    have hlow : ∑' x : {x : ι // R x = y}, phi (Cseq R c g x) ≤ phi (Cseq R c (g + 1) y) :=
      tsum_phi_le (fun x => hC0 _) hsum (summable_fiber R ih y)
    have hT : -∑' x : {x : ι // R x = y}, |phi (Cseq R c g x)| ≤
        ∑' x : {x : ι // R x = y}, phi (Cseq R c g x) := by
      rw [← tsum_neg]
      exact (summable_fiber R ih.abs y).neg.tsum_le_tsum (fun i => neg_abs_le _)
        (summable_fiber R ih y)
    have hup : phi (Cseq R c (g + 1) y) ≤ Cseq R c (g + 1) y * Real.log (∑' x, c x) :=
      phi_le_mul_log (hC0' y) (by rw [← hCt']; exact hCs'.le_tsum y (fun j _ => hC0' j))
    have hT0 : 0 ≤ ∑' x : {x : ι // R x = y}, |phi (Cseq R c g x)| :=
      tsum_nonneg (fun _ => abs_nonneg _)
    have hy0 := hC0' y
    have hl1 : Cseq R c (g + 1) y * Real.log (∑' x, c x) ≤
        Cseq R c (g + 1) y * |Real.log (∑' x, c x)| :=
      mul_le_mul_of_nonneg_left (le_abs_self _) hy0
    have hl2 : 0 ≤ Cseq R c (g + 1) y * |Real.log (∑' x, c x)| :=
      mul_nonneg hy0 (abs_nonneg _)
    show |phi (Cseq R c (g + 1) y)| ≤
      Cseq R c (g + 1) y * |Real.log (∑' x, c x)| +
        ∑' x : {x : ι // R x = y}, |phi (Cseq R c g x)|
    rw [abs_le]
    constructor <;> linarith

theorem abstract_budgets (hd0 : ∀ x, 0 ≤ d x) (hd1 : ∀ x, d x ≤ 1) {c : ι → ℝ}
    (hc0 : ∀ x, 0 ≤ c x) (hcs : Summable c) (hcφ : Summable fun x => phi (c x))
    {p : ℝ} (hp : 1 < p) :
    (∀ (g : ℕ) (y : ι), Summable fun x : {x : ι // R x = y} => d x * Bseq R d c g x) ∧
    (∀ (g : ℕ) (y : ι),
      Summable fun x : {x : ι // R x = y} => (d x * Bseq R d c g x) ^ p) ∧
    Summable (fun x => c x ^ p) ∧
    Summable (fun gy : ℕ × ι => Bseq R d c (gy.1 + 1) gy.2 ^ p -
      ((∑' x : {x : ι // R x = gy.2}, (d x * Bseq R d c gy.1 x) ^ p) ^ (1 / p)) ^ p) ∧
    ∑' gy : ℕ × ι, (Bseq R d c (gy.1 + 1) gy.2 ^ p -
      ((∑' x : {x : ι // R x = gy.2}, (d x * Bseq R d c gy.1 x) ^ p) ^ (1 / p)) ^ p) ≤
      (∑' x, c x) ^ p - ∑' x, c x ^ p ∧
    Summable (fun gy : ℕ × ι => Bseq R d c (gy.1 + 1) gy.2 -
      (∑' x : {x : ι // R x = gy.2}, (d x * Bseq R d c gy.1 x) ^ p) ^ (1 / p)) ∧
    ∑' gy : ℕ × ι, (Bseq R d c (gy.1 + 1) gy.2 -
      (∑' x : {x : ι // R x = gy.2}, (d x * Bseq R d c gy.1 x) ^ p) ^ (1 / p)) ≤
      (1 - 1 / p) * (phi (∑' x, c x) - ∑' x, phi (c x)) := by
  have hP := fun g => cb_props R d hd0 hd1 hc0 hcs g
  have hphiC := cphi_summable R d hd0 hd1 hc0 hcs hcφ
  have hp1 : 0 < 1 - 1 / p := by
    have : 1 / p < 1 := by rw [div_lt_one (by linarith)]; exact hp
    linarith
  have hpne : p ≠ 0 := by linarith
  have hfibC : ∀ (g : ℕ) (y : ι), Summable (fun x : {x : ι // R x = y} => Cseq R c g x) :=
    fun g y => summable_fiber R (hP g).2.1 y
  have hnnB : ∀ (g : ℕ) (y : ι) (x : {x : ι // R x = y}), 0 ≤ d x * Bseq R d c g x :=
    fun g y x => mul_nonneg (hd0 x) ((hP g).2.2.2.1 x).1
  have hleB : ∀ (g : ℕ) (y : ι) (x : {x : ι // R x = y}),
      d x * Bseq R d c g x ≤ Cseq R c g x :=
    fun g y x => (mul_le_of_le_one_left ((hP g).2.2.2.1 x).1 (hd1 x)).trans
      ((hP g).2.2.2.1 x).2
  have hsa : ∀ (g : ℕ) (y : ι), Summable (fun x : {x : ι // R x = y} => d x * Bseq R d c g x) :=
    fun g y => Summable.of_nonneg_of_le (hnnB g y) (hleB g y) (hfibC g y)
  have hspa : ∀ (g : ℕ) (y : ι),
      Summable (fun x : {x : ι // R x = y} => (d x * Bseq R d c g x) ^ p) :=
    fun g y => summable_rpow_of_summable (hnnB g y) (hsa g y) hp.le
  have hsφa : ∀ (g : ℕ) (y : ι),
      Summable (fun x : {x : ι // R x = y} => phi (d x * Bseq R d c g x)) := by
    intro g y
    refine summable_abs_iff.1 (Summable.of_nonneg_of_le (fun _ => abs_nonneg _)
      (fun x => phi_abs_le (hnnB g y x) (hleB g y x))
      ((hfibC g y).add (summable_fiber R (hphiC g).abs y)))
  have hCp : ∀ g, Summable (fun x => Cseq R c g x ^ p) :=
    fun g => summable_rpow_of_summable (hP g).1 (hP g).2.1 hp.le
  have hZ : ∀ g, ∑' x, Cseq R c g x = ∑' x, c x := fun g => (hP g).2.2.1
  -- the fibrewise energy and entropy increments
  have hEfib : ∀ g, HasSum (fun y => ∑' x : {x : ι // R x = y}, Cseq R c g x ^ p)
      (∑' x, Cseq R c g x ^ p) := fun g => fiber_hasSum R (hCp g).hasSum
  have hFfib : ∀ g, HasSum (fun y => ∑' x : {x : ι // R x = y}, phi (Cseq R c g x))
      (∑' x, phi (Cseq R c g x)) := fun g => fiber_hasSum R (hphiC g).hasSum
  have hrp : ∀ (g : ℕ) (y : ι),
      ((∑' x : {x : ι // R x = y}, (d x * Bseq R d c g x) ^ p) ^ (1 / p)) ^ p =
        ∑' x : {x : ι // R x = y}, (d x * Bseq R d c g x) ^ p := by
    intro g y
    rw [← Real.rpow_mul (tsum_nonneg (fun x => Real.rpow_nonneg (hnnB g y x) _)),
      one_div, inv_mul_cancel₀ hpne, Real.rpow_one]
  have hEtel : ∀ N, ∑ g ∈ Finset.range N, ∑' y, (Cseq R c (g + 1) y ^ p -
      ∑' x : {x : ι // R x = y}, Cseq R c g x ^ p) =
      ∑' x, Cseq R c N x ^ p - ∑' x, c x ^ p := by
    intro N
    have : ∀ g, ∑' y, (Cseq R c (g + 1) y ^ p - ∑' x : {x : ι // R x = y}, Cseq R c g x ^ p) =
        ∑' x, Cseq R c (g + 1) x ^ p - ∑' x, Cseq R c g x ^ p := fun g => by
      rw [(hCp (g + 1)).tsum_sub (hEfib g).summable, (hEfib g).tsum_eq]
    simp only [this]
    rw [Finset.sum_range_sub (fun g => ∑' x, Cseq R c g x ^ p) N]
    rfl
  have hFtel : ∀ N, ∑ g ∈ Finset.range N, ∑' y, (phi (Cseq R c (g + 1) y) -
      ∑' x : {x : ι // R x = y}, phi (Cseq R c g x)) =
      ∑' x, phi (Cseq R c N x) - ∑' x, phi (c x) := by
    intro N
    have : ∀ g, ∑' y, (phi (Cseq R c (g + 1) y) - ∑' x : {x : ι // R x = y}, phi (Cseq R c g x)) =
        ∑' x, phi (Cseq R c (g + 1) x) - ∑' x, phi (Cseq R c g x) := fun g => by
      rw [(hphiC (g + 1)).tsum_sub (hFfib g).summable, (hFfib g).tsum_eq]
    simp only [this]
    rw [Finset.sum_range_sub (fun g => ∑' x, phi (Cseq R c g x)) N]
    rfl
  have hEle : ∀ N, ∑' x, Cseq R c N x ^ p ≤ (∑' x, c x) ^ p := fun N => by
    have := tsum_rpow_le (hP N).1 (hP N).2.1 hp.le
    rwa [hZ N] at this
  have hFle : ∀ N, ∑' x, phi (Cseq R c N x) ≤ (∑' x, c x) * Real.log (∑' x, c x) := fun N => by
    calc ∑' x, phi (Cseq R c N x) ≤ ∑' x, Cseq R c N x * Real.log (∑' x, c x) :=
          (hphiC N).tsum_le_tsum (fun x => phi_le_mul_log ((hP N).1 x)
            (by rw [← hZ N]; exact (hP N).2.1.le_tsum x (fun j _ => (hP N).1 j)))
            ((hP N).2.1.mul_right _)
      _ = _ := by rw [tsum_mul_right, hZ N]
  -- per-fibre comparison
  have hDbound : ∀ (g : ℕ) (y : ι), 0 ≤ Bseq R d c (g + 1) y ^ p -
        ((∑' x : {x : ι // R x = y}, (d x * Bseq R d c g x) ^ p) ^ (1 / p)) ^ p ∧
      Bseq R d c (g + 1) y ^ p -
        ((∑' x : {x : ι // R x = y}, (d x * Bseq R d c g x) ^ p) ^ (1 / p)) ^ p ≤
      Cseq R c (g + 1) y ^ p - ∑' x : {x : ι // R x = y}, Cseq R c g x ^ p := by
    intro g y
    rw [hrp, bseq_succ, cseq_succ]
    refine ⟨?_, ?_⟩
    · have := tsum_rpow_le (hnnB g y) (hsa g y) hp.le
      linarith
    · exact defect_mono_tsum (fun t => t ^ p) (Real.continuous_rpow_const (by linarith))
        (fun x A A' hx hA hAA => incr_rpow hp.le hx hA hAA) _ _ (hnnB g y) (hleB g y)
        (hfibC g y) (hspa g y) (summable_fiber R (hCp g) y)
  have hδbound : ∀ (g : ℕ) (y : ι), 0 ≤ Bseq R d c (g + 1) y -
        (∑' x : {x : ι // R x = y}, (d x * Bseq R d c g x) ^ p) ^ (1 / p) ∧
      Bseq R d c (g + 1) y -
        (∑' x : {x : ι // R x = y}, (d x * Bseq R d c g x) ^ p) ^ (1 / p) ≤
      (1 - 1 / p) * (phi (Cseq R c (g + 1) y) - ∑' x : {x : ι // R x = y}, phi (Cseq R c g x)) := by
    intro g y
    refine ⟨?_, ?_⟩
    · rw [bseq_succ]
      have h1 := tsum_rpow_le (hnnB g y) (hsa g y) hp.le
      have h2 : (∑' x : {x : ι // R x = y}, (d x * Bseq R d c g x) ^ p) ^ (1 / p) ≤
          ((∑' x : {x : ι // R x = y}, d x * Bseq R d c g x) ^ p) ^ (1 / p) :=
        Real.rpow_le_rpow (tsum_nonneg (fun x => Real.rpow_nonneg (hnnB g y x) _)) h1
          (by positivity)
      rw [← Real.rpow_mul (tsum_nonneg (hnnB g y)), mul_one_div_cancel hpne, Real.rpow_one] at h2
      linarith
    · have h1 := delta_ineq (hnnB g y) (hsa g y) hp (hspa g y) (hsφa g y)
      have h2 := defect_mono_tsum phi Real.continuous_mul_log
        (fun x A A' hx hA hAA => incr_phi hx hA hAA) _ _ (hnnB g y) (hleB g y)
        (hfibC g y) (hsφa g y) (summable_fiber R (hphiC g) y)
      rw [bseq_succ, cseq_succ]
      exact h1.trans (mul_le_mul_of_nonneg_left h2 hp1.le)
  refine ⟨hsa, hspa, hCp 0, ?_⟩
  have hDε := summable_tsum_le (f := fun g y => Bseq R d c (g + 1) y ^ p -
        ((∑' x : {x : ι // R x = y}, (d x * Bseq R d c g x) ^ p) ^ (1 / p)) ^ p)
    (ε := fun g y => Cseq R c (g + 1) y ^ p - ∑' x : {x : ι // R x = y}, Cseq R c g x ^ p)
    (fun g y => (hDbound g y).1) (fun g y => (hDbound g y).2)
    (fun g => (hCp (g + 1)).sub (hEfib g).summable)
    (K := (∑' x, c x) ^ p - ∑' x, c x ^ p) (fun N => by
      rw [hEtel N]; linarith [hEle N])
  have hδε := summable_tsum_le (f := fun g y => Bseq R d c (g + 1) y -
        (∑' x : {x : ι // R x = y}, (d x * Bseq R d c g x) ^ p) ^ (1 / p))
    (ε := fun g y => (1 - 1 / p) *
      (phi (Cseq R c (g + 1) y) - ∑' x : {x : ι // R x = y}, phi (Cseq R c g x)))
    (fun g y => (hδbound g y).1) (fun g y => (hδbound g y).2)
    (fun g => ((hphiC (g + 1)).sub (hFfib g).summable).mul_left _)
    (K := (1 - 1 / p) * (phi (∑' x, c x) - ∑' x, phi (c x))) (fun N => by
      have : ∀ g, ∑' y, (1 - 1 / p) * (phi (Cseq R c (g + 1) y) -
          ∑' x : {x : ι // R x = y}, phi (Cseq R c g x)) =
          (1 - 1 / p) * ∑' y, (phi (Cseq R c (g + 1) y) -
          ∑' x : {x : ι // R x = y}, phi (Cseq R c g x)) := fun g => tsum_mul_left
      simp only [this]
      rw [← Finset.mul_sum, hFtel N]
      refine mul_le_mul_of_nonneg_left ?_ hp1.le
      have := hFle N
      have hphiZ : phi (∑' x, c x) = (∑' x, c x) * Real.log (∑' x, c x) := rfl
      linarith)
  exact ⟨hDε.1, hDε.2, hδε.1, hδε.2⟩

end Abstract

/-! ## The shortcut map: positivity, carry and the price bound `d <= 1` -/

theorem collatzT_pos {n : ℕ} (h : 0 < n) : 0 < collatzT n := by
  unfold collatzT
  split_ifs with h2
  · omega
  · omega

theorem collatzT_iter_pos (k : ℕ) {n : ℕ} (h : 0 < n) : 0 < collatzT^[k] n := by
  induction k with
  | zero => simpa using h
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    exact collatzT_pos ih

theorem collatzT_ge (y : ℕ) :
    (y : ℝ) * (if y % 2 = 1 then 3 / 2 else 1 / 2) ≤ (collatzT y : ℝ) := by
  unfold collatzT
  split_ifs with h1 h2 h2
  · omega
  · have hd : 2 ∣ 3 * y + 1 := by omega
    rw [Nat.cast_div hd (by norm_num)]
    push_cast
    linarith
  · have hd : 2 ∣ y := by omega
    rw [Nat.cast_div hd (by norm_num)]
    linarith
  · omega

theorem oddStates_succ (t x : ℕ) :
    oddStates (t + 1) x = oddStates t x + (if collatzT^[t] x % 2 = 1 then 1 else 0) := by
  unfold oddStates
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · simp

theorem lam_succ (t x : ℕ) :
    lam (t + 1) x = lam t x * (if collatzT^[t] x % 2 = 1 then 3 / 2 else 1 / 2) := by
  unfold lam
  rw [oddStates_succ]
  split_ifs with h
  · rw [pow_succ, pow_succ]; field_simp
  · rw [add_zero, pow_succ]; field_simp

theorem lam_pos (t x : ℕ) : 0 < lam t x := by
  unfold lam; positivity

theorem lam_mul_le (t x : ℕ) : lam t x * (x : ℝ) ≤ (collatzT^[t] x : ℝ) := by
  induction t with
  | zero => simp [lam, oddStates]
  | succ t ih =>
    rw [lam_succ, Function.iterate_succ_apply']
    have h1 := collatzT_ge (collatzT^[t] x)
    have hρ : (0 : ℝ) ≤ (if collatzT^[t] x % 2 = 1 then 3 / 2 else 1 / 2) := by
      split_ifs <;> norm_num
    calc lam t x * (if collatzT^[t] x % 2 = 1 then (3 : ℝ) / 2 else 1 / 2) * (x : ℝ)
        = (lam t x * (x : ℝ)) * (if collatzT^[t] x % 2 = 1 then (3 : ℝ) / 2 else 1 / 2) := by
          ring
      _ ≤ (collatzT^[t] x : ℝ) * (if collatzT^[t] x % 2 = 1 then (3 : ℝ) / 2 else 1 / 2) :=
          mul_le_mul_of_nonneg_right ih hρ
      _ ≤ _ := h1

theorem R_val (x : ℕ+) : ((R x : ℕ+) : ℕ) = collatzT^[ell x] (x : ℕ) := by
  unfold R
  rw [Nat.toPNat'_coe]
  simp [collatzT_iter_pos _ x.pos]

theorem R_pos (x : ℕ+) : (0 : ℝ) < ((R x : ℕ) : ℝ) := by
  exact_mod_cast (R x).pos

theorem d_nonneg (x : ℕ+) : 0 ≤ d x := by
  unfold d r
  exact mul_nonneg (Real.rpow_nonneg (lam_pos _ _).le _)
    (Real.rpow_nonneg (div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)) _)

theorem d_le_one (x : ℕ+) : d x ≤ 1 := by
  unfold d r
  have hl := lam_pos (ell x) (x : ℕ)
  have hx : (0 : ℝ) < ((x : ℕ) : ℝ) := by exact_mod_cast x.pos
  have hRx := R_pos x
  rw [← Real.mul_rpow hl.le (div_nonneg hx.le hRx.le)]
  refine Real.rpow_le_one (mul_nonneg hl.le (div_nonneg hx.le hRx.le)) ?_ (by norm_num)
  have h := lam_mul_le (ell x) (x : ℕ)
  rw [← R_val x] at h
  rw [← mul_div_assoc, div_le_one hRx]
  exact h

/-! ## The normalised law and the abstract budgets -/

theorem b_succ (w : ℕ+ → ℝ) (g : ℕ) (y : ℕ+) :
    b (g + 1) w y = ∑' x : {x : ℕ+ // R x = y}, d x * b g w x := by
  unfold b
  rw [Function.iterate_succ_apply']
  unfold G
  rw [← tsum_div_const]
  congr 1
  ext ⟨x, hx⟩
  subst hx
  have hx0 : (0 : ℝ) < ((x : ℕ) : ℝ) := by exact_mod_cast x.pos
  have hxs : (0 : ℝ) < ((x : ℕ) : ℝ) ^ (1 / 4 : ℝ) := Real.rpow_pos_of_pos hx0 _
  unfold d
  rw [Real.div_rpow hx0.le (R_pos x).le]
  have hRs : (0 : ℝ) < ((R x : ℕ) : ℝ) ^ (1 / 4 : ℝ) := Real.rpow_pos_of_pos (R_pos x) _
  field_simp

theorem b_eq_Bseq (w : ℕ+ → ℝ) (g : ℕ) : b g w = Bseq R d (b 0 w) g := by
  induction g with
  | zero => rfl
  | succ g ih =>
    funext y
    rw [b_succ, bseq_succ, ih]

theorem budgets_of_source {w : ℕ+ → ℝ} (hw0 : ∀ x, 0 ≤ w x) (hcs : Summable (b 0 w))
    (hcφ : Summable fun x => phi (b 0 w x)) {p : ℝ} (hp : 1 < p) : Budgets p w := by
  have hc0 : ∀ x, 0 ≤ b 0 w x := fun x =>
    div_nonneg (hw0 x) (Real.rpow_nonneg (Nat.cast_nonneg _) _)
  have key := abstract_budgets R d d_nonneg d_le_one hc0 hcs hcφ hp
  simp only [← b_eq_Bseq] at key
  obtain ⟨k1, k2, k3, k4, k5, k6, k7⟩ := key
  refine ⟨?_, k2, hcs, k3, hcφ, k4, k5, k6, k7⟩
  intro g y
  refine (((k1 g y).mul_left (((y : ℕ) : ℝ) ^ (1 / 4 : ℝ)))).congr (fun ⟨x, hx⟩ => ?_)
  subst hx
  have hx0 : (0 : ℝ) < ((x : ℕ) : ℝ) := by exact_mod_cast x.pos
  have hxs : (0 : ℝ) < ((x : ℕ) : ℝ) ^ (1 / 4 : ℝ) := Real.rpow_pos_of_pos hx0 _
  unfold d b
  rw [Real.div_rpow hx0.le (R_pos x).le]
  have hRs : (0 : ℝ) < ((R x : ℕ) : ℝ) ^ (1 / 4 : ℝ) := Real.rpow_pos_of_pos (R_pos x) _
  field_simp

/-! ## The divisor-layer series -/

/-- `Kw σ n = 2^(v_3 n) / n^σ`. -/
noncomputable def Kw (σ : ℝ) (n : ℕ) : ℝ := (2 : ℝ) ^ padicValNat 3 n / (n : ℝ) ^ σ

theorem summable_Kw {σ : ℝ} (hσ : 1 < σ) : Summable (Kw σ) := by
  have h3 : (3 : ℝ) < (3 : ℝ) ^ σ := by
    have := Real.rpow_lt_rpow_of_exponent_lt (show (1 : ℝ) < 3 by norm_num) hσ
    simpa using this
  have h3pos : (0 : ℝ) < (3 : ℝ) ^ σ := by linarith
  set ρ : ℝ := 2 / (3 : ℝ) ^ σ with hρ
  have hρ0 : 0 ≤ ρ := by positivity
  have hρ1 : ρ < 1 := by rw [hρ, div_lt_one h3pos]; linarith
  set h : ℕ × ℕ → ℝ := fun kn => ρ ^ kn.1 * (((kn.2 : ℝ) ^ σ)⁻¹) with hh
  have hsum : Summable h :=
    Summable.mul_of_nonneg (f := fun k : ℕ => ρ ^ k) (g := fun n : ℕ => ((n : ℝ) ^ σ)⁻¹)
      (summable_geometric_of_lt_one hρ0 hρ1) (Real.summable_nat_rpow_inv.2 hσ)
      (fun k => pow_nonneg hρ0 k) (fun n => inv_nonneg.2 (Real.rpow_nonneg (Nat.cast_nonneg _) _))
  set ψ : ℕ → ℕ × ℕ := fun n => (padicValNat 3 n, n / 3 ^ padicValNat 3 n) with hψ
  have hinj : Function.Injective ψ := by
    intro a b hab
    simp only [hψ, Prod.mk.injEq] at hab
    obtain ⟨h1, h2⟩ := hab
    have ha := Nat.mul_div_cancel' (pow_padicValNat_dvd (p := 3) (n := a))
    have hb := Nat.mul_div_cancel' (pow_padicValNat_dvd (p := 3) (n := b))
    simp only [h1] at h2 ha
    calc a = 3 ^ padicValNat 3 b * (a / 3 ^ padicValNat 3 b) := ha.symm
      _ = 3 ^ padicValNat 3 b * (b / 3 ^ padicValNat 3 b) := by rw [h2]
      _ = b := hb
  have heq : Kw σ = h ∘ ψ := by
    funext n
    rcases Nat.eq_zero_or_pos n with hn | hn
    · subst hn
      simp [Kw, hh, hψ, Real.zero_rpow (show σ ≠ 0 by linarith)]
    · simp only [Function.comp, hh, hψ, Kw]
      set k := padicValNat 3 n
      set n' := n / 3 ^ k with hn'
      have hnn : (n : ℝ) = (3 : ℝ) ^ k * (n' : ℝ) := by
        exact_mod_cast (Nat.mul_div_cancel' (pow_padicValNat_dvd (p := 3) (n := n))).symm
      have hn'pos : 0 < n' :=
        Nat.div_pos (Nat.le_of_dvd hn pow_padicValNat_dvd) (pow_pos (by norm_num) _)
      have hn'r : (0 : ℝ) < ((n' : ℕ) : ℝ) ^ σ := Real.rpow_pos_of_pos (by exact_mod_cast hn'pos) _
      have h3k : ((3 : ℝ) ^ k) ^ σ = ((3 : ℝ) ^ σ) ^ k := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), mul_comm, Real.rpow_mul (by norm_num),
          Real.rpow_natCast]
      rw [hnn, Real.mul_rpow (by positivity) (Nat.cast_nonneg _), h3k, hρ, div_pow]
      field_simp
  rw [heq]
  exact hsum.comp_injective hinj

/-! ## The full source weight `v` -/

theorem vw_eq (m : ℕ+) : vw m = Kw (5 / 4) ((m : ℕ) + 1) := rfl

theorem b0_vw_eq (m : ℕ+) : b 0 vw m = vw m / ((m : ℕ) : ℝ) ^ (1 / 4 : ℝ) := rfl

theorem two_pow_le (n : ℕ) (hn : 0 < n) : 2 ^ padicValNat 3 n ≤ n :=
  (Nat.pow_le_pow_left (by norm_num) _).trans (Nat.le_of_dvd hn pow_padicValNat_dvd)

theorem b0_vw_pos (m : ℕ+) : 0 < b 0 vw m := by
  rw [b0_vw_eq, vw_eq]
  unfold Kw
  have : (0 : ℝ) < (((m : ℕ) + 1 : ℕ) : ℝ) := by positivity
  have h2 : (0 : ℝ) < ((m : ℕ) : ℝ) := by exact_mod_cast m.pos
  positivity

theorem b0_vw_le (m : ℕ+) : b 0 vw m ≤ Kw (5 / 4) ((m : ℕ) + 1) := by
  rw [b0_vw_eq, vw_eq]
  have h1 : (1 : ℝ) ≤ ((m : ℕ) : ℝ) ^ (1 / 4 : ℝ) :=
    Real.one_le_rpow (Nat.one_le_cast.2 m.pos) (by norm_num)
  have h0 : 0 ≤ Kw (5 / 4) ((m : ℕ) + 1) := by
    unfold Kw; positivity
  exact div_le_self h0 h1

theorem summable_b0_vw : Summable (b 0 vw) := by
  have hs : Summable (fun m : ℕ+ => Kw (5 / 4) ((m : ℕ) + 1)) :=
    (summable_Kw (σ := 5 / 4) (by norm_num)).comp_injective
      (i := fun m : ℕ+ => (m : ℕ) + 1) (fun a b h => PNat.coe_injective (by simpa using h))
  exact Summable.of_nonneg_of_le (fun m => (b0_vw_pos m).le) b0_vw_le hs

theorem phi_b0_vw_bound (m : ℕ+) :
    |phi (b 0 vw m)| ≤ 12 * Kw (9 / 8) ((m : ℕ) + 1) := by
  set k := padicValNat 3 ((m : ℕ) + 1) with hk
  set mR : ℝ := ((m : ℕ) : ℝ) with hmR
  set nR : ℝ := (((m : ℕ) + 1 : ℕ) : ℝ) with hnR
  have hm1 : (1 : ℝ) ≤ mR := Nat.one_le_cast.2 m.pos
  have hnm : nR = mR + 1 := by rw [hnR, hmR]; push_cast; ring
  have hn1 : (1 : ℝ) ≤ nR := by rw [hnm]; linarith
  have hnpos : 0 < nR := by linarith
  have hmpos : 0 < mR := by linarith
  have h2k : (2 : ℝ) ^ k ≤ nR := by
    have := two_pow_le ((m : ℕ) + 1) (by omega)
    rw [← hk] at this
    rw [hnR]; exact_mod_cast this
  have h1k : (1 : ℝ) ≤ (2 : ℝ) ^ k := one_le_pow₀ (by norm_num)
  have hb0 : b 0 vw m = (2 : ℝ) ^ k / (nR ^ (5 / 4 : ℝ) * mR ^ (1 / 4 : ℝ)) := by
    rw [b0_vw_eq]; unfold vw; rw [div_div]
  have hbpos := b0_vw_pos m
  have hn54 : nR ≤ nR ^ (5 / 4 : ℝ) := by
    calc nR = nR ^ (1 : ℝ) := (Real.rpow_one _).symm
      _ ≤ nR ^ (5 / 4 : ℝ) := Real.rpow_le_rpow_of_exponent_le hn1 (by norm_num)
  have hupper : b 0 vw m ≤ 1 := by
    rw [hb0, div_le_one (by positivity)]
    have : (1 : ℝ) ≤ mR ^ (1 / 4 : ℝ) := Real.one_le_rpow hm1 (by norm_num)
    calc (2 : ℝ) ^ k ≤ nR := h2k
      _ ≤ nR ^ (5 / 4 : ℝ) := hn54
      _ = nR ^ (5 / 4 : ℝ) * 1 := (mul_one _).symm
      _ ≤ nR ^ (5 / 4 : ℝ) * mR ^ (1 / 4 : ℝ) :=
          mul_le_mul_of_nonneg_left this (by positivity)
  have hlower : (nR ^ (3 / 2 : ℝ))⁻¹ ≤ b 0 vw m := by
    rw [hb0]
    have hm4 : mR ^ (1 / 4 : ℝ) ≤ nR ^ (1 / 4 : ℝ) :=
      Real.rpow_le_rpow hmpos.le (by rw [hnm]; linarith) (by norm_num)
    have hprod : nR ^ (5 / 4 : ℝ) * nR ^ (1 / 4 : ℝ) = nR ^ (3 / 2 : ℝ) := by
      rw [← Real.rpow_add hnpos]; norm_num
    have hd : nR ^ (5 / 4 : ℝ) * mR ^ (1 / 4 : ℝ) ≤ nR ^ (3 / 2 : ℝ) := by
      rw [← hprod]
      exact mul_le_mul_of_nonneg_left hm4 (by positivity)
    have hdpos : 0 < nR ^ (5 / 4 : ℝ) * mR ^ (1 / 4 : ℝ) := by positivity
    calc (nR ^ (3 / 2 : ℝ))⁻¹ ≤ (nR ^ (5 / 4 : ℝ) * mR ^ (1 / 4 : ℝ))⁻¹ :=
          inv_anti₀ hdpos hd
      _ = 1 / (nR ^ (5 / 4 : ℝ) * mR ^ (1 / 4 : ℝ)) := (one_div _).symm
      _ ≤ (2 : ℝ) ^ k / (nR ^ (5 / 4 : ℝ) * mR ^ (1 / 4 : ℝ)) :=
          div_le_div_of_nonneg_right h1k hdpos.le
  have hlog_up : Real.log (b 0 vw m) ≤ 0 := Real.log_nonpos hbpos.le hupper
  have hlog_low : -(3 / 2) * Real.log nR ≤ Real.log (b 0 vw m) := by
    have := Real.log_le_log (by positivity) hlower
    rw [Real.log_inv, Real.log_rpow hnpos] at this
    linarith
  have hlogn : Real.log nR ≤ nR ^ (1 / 8 : ℝ) / (1 / 8) :=
    Real.log_le_rpow_div hnpos.le (by norm_num)
  have hK : Kw (5 / 4) ((m : ℕ) + 1) * nR ^ (1 / 8 : ℝ) = Kw (9 / 8) ((m : ℕ) + 1) := by
    unfold Kw
    rw [← hnR]
    have h98 : nR ^ (5 / 4 : ℝ) = nR ^ (9 / 8 : ℝ) * nR ^ (1 / 8 : ℝ) := by
      rw [← Real.rpow_add hnpos]; norm_num
    have : 0 < nR ^ (1 / 8 : ℝ) := by positivity
    have : 0 < nR ^ (9 / 8 : ℝ) := by positivity
    rw [h98]; field_simp
  have hbK := b0_vw_le m
  have hKn : 0 ≤ Kw (5 / 4) ((m : ℕ) + 1) := by unfold Kw; positivity
  have habs : |phi (b 0 vw m)| = b 0 vw m * (-Real.log (b 0 vw m)) := by
    unfold phi
    rw [abs_mul, abs_of_pos hbpos, abs_of_nonpos hlog_up]
  rw [habs, ← hK]
  have hn8 : 0 < nR ^ (1 / 8 : ℝ) := by positivity
  calc b 0 vw m * (-Real.log (b 0 vw m))
      ≤ Kw (5 / 4) ((m : ℕ) + 1) * ((3 / 2) * Real.log nR) := by
        refine mul_le_mul hbK (by linarith) (by linarith) hKn
    _ ≤ Kw (5 / 4) ((m : ℕ) + 1) * ((3 / 2) * (nR ^ (1 / 8 : ℝ) / (1 / 8))) := by
        refine mul_le_mul_of_nonneg_left ?_ hKn
        linarith
    _ = 12 * (Kw (5 / 4) ((m : ℕ) + 1) * nR ^ (1 / 8 : ℝ)) := by ring

theorem summable_phi_b0_vw : Summable (fun x => phi (b 0 vw x)) := by
  have hs : Summable (fun m : ℕ+ => 12 * Kw (9 / 8) ((m : ℕ) + 1)) :=
    ((summable_Kw (σ := 9 / 8) (by norm_num)).comp_injective
      (i := fun m : ℕ+ => (m : ℕ) + 1) (fun a b h => PNat.coe_injective (by simpa using h))).mul_left 12
  exact summable_abs_iff.1 (Summable.of_nonneg_of_le (fun _ => abs_nonneg _)
    phi_b0_vw_bound hs)

/-! ## Assembly -/

theorem vw_nonneg (m : ℕ+) : 0 ≤ vw m := by
  rw [vw_eq]; unfold Kw; positivity

theorem b0_restrict_zero (F : Finset ℕ+) (x : ℕ+) (hx : x ∉ F) :
    b 0 (restrict F vw) x = 0 := by
  show restrict F vw x / ((x : ℕ) : ℝ) ^ (1 / 4 : ℝ) = 0
  simp [restrict, hx]

theorem claim : statement := by
  refine ⟨d_le_one, fun p hp => ⟨?_, fun F => ?_⟩⟩
  · exact budgets_of_source vw_nonneg summable_b0_vw summable_phi_b0_vw hp
  · refine budgets_of_source (fun x => ?_) (summable_of_ne_finset_zero (s := F)
      (fun x hx => b0_restrict_zero F x hx)) (summable_of_ne_finset_zero (s := F)
      (fun x hx => by simp [b0_restrict_zero F x hx, phi])) hp
    unfold restrict
    split_ifs
    · exact vw_nonneg x
    · exact le_rfl

end Collatz.L8975
