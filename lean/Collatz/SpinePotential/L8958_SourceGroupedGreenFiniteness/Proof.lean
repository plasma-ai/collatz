/-
Collatz/SpinePotential/L8958_SourceGroupedGreenFiniteness/Proof.lean -- proof of
claim L8958.

Wiki claim: wiki/theory/spine_potential/L8958_source_grouped_green_finiteness (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Dynamics: positive carry `3^(o_t(n)) n <= 2^t T^t(n)` is strict once an odd
  step occurs (`three_pow_mul_lt`), so a positive periodic state has full-period
  carry at most `1 - 2^(-p)` (`lam_cycle_le`); the exact carry identity is
  `y_t = n lambda_t(n) E_t` with `E_t = prod (1 + 1/(3 y_i))` (`carry_eq`).
* Eventually periodic orbits: the shifted Green terms contract by `(1 - 2^(-p))^s`
  after the preperiod, so the partial sums are bounded and `F(n)` is finite
  (`summable_of_contract`, `F_ne_top_of_repeat`); a non-divergent orbit
  repeats a state (`exists_repeat`), which gives L529 => all `F` finite.
* Divergent sources: a repeated state excludes divergence (`not_div_of_repeat`),
  so a divergent orbit has distinct states (`div_injective`); the least
  divergent `n` has `sigma n = infinity` (`exists_sigma_top`, using `D_bounds`
  of L8953), and `n >= 2` since the orbit of `1` is periodic.
* Growth: along distinct positive states `E_t <= 3N` for `t <= N`
  (`Ef_le`, by the harmonic bound and the rearrangement lemma `sum_le_range`),
  and the `N - h` distinct states sum to at least `(k/2)^(1+s)`
  (`range_le_sum`, `sum_rpow_ge`), so the partial sums of `L(n)` grow
  linearly in `N` and `L(n) = infinity` (`L_eq_top`).
* Weight: `b(n) > 0` for `n >= 1` from `b = v + Qb` (`resolvent_pos`), so
  `b(n) L(n)` is finite exactly when `L(n)` is.
-/
import Collatz.SpinePotential.L8953_HalfDescentGreenIdentity.Proof
import Collatz.SpinePotential.L8958_SourceGroupedGreenFiniteness.Statement

open scoped ENNReal

namespace Collatz.L8958

open Collatz.L8953

/-! ### Positivity and the strict carry -/

lemma collatzT_pos {x : ℕ} (hx : 1 ≤ x) : 1 ≤ collatzT x := by
  by_cases h : x % 2 = 0
  · rw [collatzT_of_even h]; omega
  · rw [collatzT_of_odd (by omega)]; omega

lemma iter_pos {n : ℕ} (hn : 1 ≤ n) (k : ℕ) : 1 ≤ collatzT^[k] n := by
  induction k with
  | zero => simpa
  | succ k ih => rw [Function.iterate_succ_apply']; exact collatzT_pos ih

/-- Strict positive carry once an odd step has occurred. -/
lemma three_pow_mul_lt (t n : ℕ) (ht : 1 ≤ oddCount t n) :
    3 ^ oddCount t n * n < 2 ^ t * collatzT^[t] n := by
  induction t with
  | zero => simp [oddCount] at ht
  | succ t ih =>
    have hle := three_pow_mul_le t n
    rw [oddCount_succ] at ht ⊢
    rw [Function.iterate_succ_apply']
    set x := collatzT^[t] n with hx
    by_cases hp : x % 2 = 0
    · rw [hp, add_zero] at ht ⊢
      rw [collatzT_of_even hp, pow_succ]
      have h2 : 2 * (x / 2) = x := by omega
      calc 3 ^ oddCount t n * n < 2 ^ t * x := ih ht
        _ = 2 ^ t * 2 * (x / 2) := by rw [mul_assoc, h2]
    · have hp1 : x % 2 = 1 := by omega
      rw [hp1, collatzT_of_odd hp1, pow_succ 2 t]
      have h2 : 2 * ((3 * x + 1) / 2) = 3 * x + 1 := by omega
      have e1 : 3 ^ (oddCount t n + 1) * n = 3 * (3 ^ oddCount t n * n) := by ring
      rw [e1]
      calc 3 * (3 ^ oddCount t n * n) ≤ 3 * (2 ^ t * x) := Nat.mul_le_mul_left _ hle
        _ < 2 ^ t * (3 * x + 1) := by nlinarith [Nat.one_le_two_pow (n := t)]
        _ = 2 ^ t * 2 * ((3 * x + 1) / 2) := by rw [mul_assoc, h2]

/-- Without odd steps the orbit only halves. -/
lemma two_pow_mul_le_of_even (t x : ℕ) (h : oddCount t x = 0) :
    2 ^ t * collatzT^[t] x ≤ x := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [oddCount_succ] at h
    have h0 : oddCount t x = 0 := by omega
    have hp : collatzT^[t] x % 2 = 0 := by omega
    rw [Function.iterate_succ_apply', collatzT_of_even hp, pow_succ]
    have h2 : 2 * (collatzT^[t] x / 2) = collatzT^[t] x := by omega
    calc 2 ^ t * 2 * (collatzT^[t] x / 2) = 2 ^ t * collatzT^[t] x := by rw [mul_assoc, h2]
      _ ≤ x := ih h0

/-- A positive periodic state has full-period carry at most `1 - 2^(-p)`. -/
lemma lam_cycle_le {x p : ℕ} (hx : 1 ≤ x) (hp : 1 ≤ p) (hc : collatzT^[p] x = x) :
    lam p x ≤ 1 - 1 / 2 ^ p := by
  have h2p : 2 ≤ 2 ^ p := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ p := Nat.pow_le_pow_right (by norm_num) hp
  rcases Nat.eq_zero_or_pos (oddCount p x) with h0 | h0
  · have := two_pow_mul_le_of_even p x h0
    rw [hc] at this
    nlinarith
  · have := three_pow_mul_lt p x h0
    rw [hc] at this
    have h3 : 3 ^ oddCount p x < 2 ^ p := by
      by_contra hcon
      have hcon' : 2 ^ p ≤ 3 ^ oddCount p x := not_lt.1 hcon
      nlinarith
    have h3' : (3 : ℝ) ^ oddCount p x + 1 ≤ 2 ^ p := by exact_mod_cast h3
    unfold lam
    have hpos : (0 : ℝ) < 2 ^ p := by positivity
    rw [div_le_iff₀ hpos, sub_mul, one_div, inv_mul_cancel₀ hpos.ne']
    linarith

/-! ### Summability from a contracting shift -/

lemma summable_of_contract (f : ℕ → ℝ) (hf : ∀ t, 0 ≤ f t) (m p : ℕ) (θ : ℝ)
    (hθ0 : 0 ≤ θ) (hθ : θ < 1) (h : ∀ t, m ≤ t → f (t + p) ≤ θ * f t) : Summable f := by
  set C0 := ∑ x ∈ Finset.range p, f x + ∑ x ∈ Finset.range m, f (x + p) with hC0
  have key : ∀ N, ∑ x ∈ Finset.range N, f x ≤ C0 / (1 - θ) := by
    intro N
    have h1 : ∑ x ∈ Finset.range N, f x ≤ ∑ x ∈ Finset.range (N + p), f x :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono (by omega))
        fun i _ _ => hf i
    have h2 : ∑ x ∈ Finset.range (N + p), f x =
        ∑ x ∈ Finset.range p, f x + ∑ x ∈ Finset.range N, f (p + x) := by
      rw [add_comm N p, Finset.sum_range_add]
    have h3 : ∑ x ∈ Finset.range N, f (p + x) ≤
        ∑ x ∈ Finset.range N, ((if x < m then f (x + p) else 0) + θ * f x) := by
      refine Finset.sum_le_sum fun x _ => ?_
      rw [add_comm p x]
      by_cases hx : x < m
      · simp only [hx, ↓reduceIte]
        nlinarith [hf x]
      · simp only [hx, ↓reduceIte, zero_add]
        exact h x (by omega)
    have h4 : ∑ x ∈ Finset.range N, (if x < m then f (x + p) else 0) ≤
        ∑ x ∈ Finset.range m, f (x + p) := by
      rw [← Finset.sum_filter]
      refine Finset.sum_le_sum_of_subset_of_nonneg ?_ fun i _ _ => hf _
      intro i hi
      simp only [Finset.mem_filter, Finset.mem_range] at hi
      simpa using hi.2
    rw [Finset.sum_add_distrib, ← Finset.mul_sum] at h3
    rw [le_div_iff₀ (by linarith)]
    nlinarith
  exact summable_of_sum_range_le hf key

/-! ### Eventually periodic orbits have finite `F` -/

lemma exists_repeat {n : ℕ}
    (h : ¬ Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop) :
    ∃ m p, 1 ≤ p ∧ collatzT^[m + p] n = collatzT^[m] n := by
  rw [Filter.tendsto_atTop_atTop] at h
  simp only [not_forall, not_exists, not_le] at h
  obtain ⟨B, hB⟩ := h
  have hinf : {k : ℕ | collatzT^[k] n < B}.Infinite := by
    refine Set.infinite_of_forall_exists_gt fun a => ?_
    obtain ⟨b, hb, hlt⟩ := hB (a + 1)
    exact ⟨b, hlt, by omega⟩
  obtain ⟨x, hx, y, hy, hne, hxy⟩ := hinf.exists_ne_map_eq_of_mapsTo
    (f := fun k => collatzT^[k] n) (t := Set.Iio B) (fun k hk => hk) (Set.finite_Iio B)
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · exact ⟨x, y - x, by omega, by rw [show x + (y - x) = y by omega]; exact hxy.symm⟩
  · exact ⟨y, x - y, by omega, by rw [show y + (x - y) = x by omega]; exact hxy⟩

lemma F_ne_top_of_repeat {n m p : ℕ} (hn : 1 ≤ n) (hp : 1 ≤ p)
    (h : collatzT^[m + p] n = collatzT^[m] n) : F n ≠ ⊤ := by
  have hcyc : ∀ t, m ≤ t → collatzT^[p] (collatzT^[t] n) = collatzT^[t] n := by
    intro t ht
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le ht
    have e : collatzT^[p] (collatzT^[m + d] n) = collatzT^[d] (collatzT^[m + p] n) := by
      rw [← Function.iterate_add_apply, ← Function.iterate_add_apply]
      congr 1; omega
    rw [e, h, ← Function.iterate_add_apply]
    congr 1; omega
  set θ : ℝ := (1 - 1 / 2 ^ p) ^ sExp with hθ
  have h2p : (1 : ℝ) ≤ 2 ^ p := one_le_pow₀ (by norm_num)
  have hbase0 : 0 ≤ 1 - 1 / (2 : ℝ) ^ p := by
    have : 1 / (2 : ℝ) ^ p ≤ 1 := by rw [div_le_one (by positivity)]; exact h2p
    linarith
  have hbase1 : 1 - 1 / (2 : ℝ) ^ p < 1 := by
    have : (0 : ℝ) < 1 / 2 ^ p := by positivity
    linarith
  have hθ0 : 0 ≤ θ := Real.rpow_nonneg hbase0 _
  have hθ1 : θ < 1 := Real.rpow_lt_one hbase0 hbase1 sExp_pos
  have hsum : Summable fun t => lam t n ^ sExp := by
    refine summable_of_contract _ (fun t => Real.rpow_nonneg (lam_pos t n).le _) m p θ hθ0 hθ1 ?_
    intro t ht
    have hx : 1 ≤ collatzT^[t] n := iter_pos hn t
    have hl := lam_cycle_le hx hp (hcyc t ht)
    rw [lam_add, Real.mul_rpow (lam_pos t n).le (lam_pos _ _).le, mul_comm]
    exact mul_le_mul_of_nonneg_right
      (Real.rpow_le_rpow (lam_pos _ _).le hl sExp_pos.le) (Real.rpow_nonneg (lam_pos t n).le _)
  unfold F
  rw [← ENNReal.ofReal_tsum_of_nonneg (fun t => Real.rpow_nonneg (lam_pos t n).le _) hsum]
  exact ENNReal.ofReal_ne_top

/-! ### Divergent orbits: no repeated state, and a minimal divergent source -/

/-- The `T`-orbit of `n` tends to infinity. -/
def Div (n : ℕ) : Prop :=
  Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop

lemma not_div_of_repeat {n m p : ℕ} (hp : 1 ≤ p)
    (h : collatzT^[m + p] n = collatzT^[m] n) : ¬ Div n := by
  intro hd
  set B := ∑ r ∈ Finset.range (m + p), collatzT^[r] n with hB
  have hbd : ∀ k, collatzT^[k] n ≤ B := by
    intro k
    induction k using Nat.strong_induction_on with
    | _ k ih =>
      by_cases hk : k < m + p
      · exact Finset.single_le_sum (f := fun r => collatzT^[r] n) (fun _ _ => Nat.zero_le _)
          (Finset.mem_range.2 hk)
      · have hk := not_lt.1 hk
        obtain ⟨d, hd'⟩ := Nat.exists_eq_add_of_le hk
        have e : collatzT^[k] n = collatzT^[d + m] n := by
          rw [hd', show m + p + d = d + (m + p) by ring, Function.iterate_add_apply, h,
            ← Function.iterate_add_apply]
        rw [e]
        exact ih (d + m) (by omega)
  obtain ⟨N, hN⟩ := Filter.eventually_atTop.1 (hd.eventually_ge_atTop (B + 1))
  have := hN N le_rfl
  have := hbd N
  omega

lemma div_injective {n : ℕ} (h : Div n) : Function.Injective fun k => collatzT^[k] n := by
  intro i j hij
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · exact not_div_of_repeat (n := n) (m := i) (p := j - i) (by omega)
      (by rw [show i + (j - i) = j by omega]; exact hij.symm) h
  · exact not_div_of_repeat (n := n) (m := j) (p := i - j) (by omega)
      (by rw [show j + (i - j) = i by omega]; exact hij) h

lemma div_iter {n : ℕ} (k : ℕ) (h : Div n) : Div (collatzT^[k] n) := by
  unfold Div at h ⊢
  have := h.comp (Filter.tendsto_add_atTop_nat k)
  refine this.congr fun j => ?_
  simp only [Function.comp]
  rw [← Function.iterate_add_apply, add_comm]

lemma exists_sigma_top (h : ∃ n : ℕ, 1 ≤ n ∧ Div n) :
    ∃ n : ℕ, 2 ≤ n ∧ Div n ∧ sigma n = ⊤ := by
  classical
  obtain ⟨hn1, hnd⟩ := Nat.find_spec h
  have hmin := @Nat.find_min _ _ h
  generalize Nat.find h = n at hn1 hnd hmin
  refine ⟨n, ?_, hnd, ?_⟩
  · by_contra hlt
    have h1 : n = 1 := by omega
    rw [h1] at hnd
    exact not_div_of_repeat (n := 1) (m := 0) (p := 2) (by norm_num) (by decide) hnd
  · by_contra hs
    have hD := D_bounds hn1 hs
    have hD1 := D_pos hn1 hs
    exact hmin (m := D n) (by omega) ⟨hD1, div_iter _ hnd⟩

/-! ### The exact carry factor -/

/-- `E_t(n) = prod_(i < t, T^i(n) odd) (1 + 1/(3 T^i(n)))`. -/
noncomputable def Ef (t n : ℕ) : ℝ :=
  ∏ i ∈ (Finset.range t).filter (fun i => collatzT^[i] n % 2 = 1),
    (1 + 1 / (3 * (collatzT^[i] n : ℝ)))

lemma lam_succ (t n : ℕ) :
    lam (t + 1) n = lam t n * (3 ^ (collatzT^[t] n % 2) / 2) := by
  rw [lam_add]
  congr 1
  unfold lam
  rw [oddCount_succ]
  simp [oddCount]

lemma carry_eq (t n : ℕ) : (collatzT^[t] n : ℝ) = n * lam t n * Ef t n := by
  induction t with
  | zero => simp [lam_zero, Ef]
  | succ t ih =>
    rw [lam_succ, Function.iterate_succ_apply']
    unfold Ef at ih ⊢
    rw [Finset.range_add_one, Finset.filter_insert]
    set x := collatzT^[t] n with hx
    by_cases hp : x % 2 = 0
    · have h2 : 2 * (x / 2) = x := by omega
      have h2' : (2 : ℝ) * ((x / 2 : ℕ) : ℝ) = x := by exact_mod_cast h2
      rw [collatzT_of_even hp]
      simp only [hp, show ¬ (0 = 1) by omega, ↓reduceIte, pow_zero]
      linarith [ih]
    · have hp1 : x % 2 = 1 := by omega
      have h2 : 2 * ((3 * x + 1) / 2) = 3 * x + 1 := by omega
      have h2' : (2 : ℝ) * (((3 * x + 1) / 2 : ℕ) : ℝ) = 3 * x + 1 := by exact_mod_cast h2
      have hx1 : (1 : ℝ) ≤ x := by exact_mod_cast (show 1 ≤ x by omega)
      rw [collatzT_of_odd hp1]
      simp only [hp1, ↓reduceIte, pow_one]
      rw [Finset.prod_insert (by simp)]
      have hx0 : (x : ℝ) ≠ 0 := by positivity
      have : (((3 * x + 1) / 2 : ℕ) : ℝ) = (3 * x + 1) / 2 := by linarith
      rw [this]
      have ih' : (x : ℝ) = n * lam t n * ∏ i ∈ (Finset.range t).filter (fun i => collatzT^[i] n % 2 = 1),
          (1 + 1 / (3 * (collatzT^[i] n : ℝ))) := ih
      calc ((3 * x + 1) / 2 : ℝ) = (x : ℝ) * (3 / 2) * (1 + 1 / (3 * (x : ℝ))) := by
            field_simp
        _ = _ := by rw [ih']; ring

/-! ### Distinct positive integers: rearrangement bounds -/

lemma sum_le_range (f : ℕ → ℝ) (hf : ∀ x y, 1 ≤ x → x ≤ y → f y ≤ f x) :
    ∀ (k : ℕ) (S : Finset ℕ), S.card = k → (∀ x ∈ S, 1 ≤ x) →
      ∑ x ∈ S, f x ≤ ∑ j ∈ Finset.range k, f (j + 1) := by
  intro k
  induction k with
  | zero => intro S hS _; simp [Finset.card_eq_zero.1 hS]
  | succ k ih =>
    intro S hS hpos
    have hne : S.Nonempty := Finset.card_pos.1 (by omega)
    set m := S.max' hne with hm
    have hmS : m ∈ S := Finset.max'_mem S hne
    have hsub : S ⊆ Finset.Icc 1 m := fun x hx =>
      Finset.mem_Icc.2 ⟨hpos x hx, Finset.le_max' S x hx⟩
    have hcard : k + 1 ≤ m := by
      have := Finset.card_le_card hsub
      simp only [Nat.card_Icc] at this
      omega
    have hcard' : (S.erase m).card = k := by rw [Finset.card_erase_of_mem hmS]; omega
    rw [← Finset.add_sum_erase S f hmS, Finset.sum_range_succ]
    have := ih (S.erase m) hcard' fun x hx => hpos x (Finset.mem_of_mem_erase hx)
    have := hf (k + 1) m (by omega) hcard
    linarith

lemma range_le_sum (f : ℕ → ℝ) (hf : Monotone f) :
    ∀ (k : ℕ) (S : Finset ℕ), S.card = k → (∀ x ∈ S, 1 ≤ x) →
      ∑ j ∈ Finset.range k, f (j + 1) ≤ ∑ x ∈ S, f x := by
  intro k
  induction k with
  | zero => intro S hS _; simp [Finset.card_eq_zero.1 hS]
  | succ k ih =>
    intro S hS hpos
    have hne : S.Nonempty := Finset.card_pos.1 (by omega)
    set m := S.max' hne with hm
    have hmS : m ∈ S := Finset.max'_mem S hne
    have hsub : S ⊆ Finset.Icc 1 m := fun x hx =>
      Finset.mem_Icc.2 ⟨hpos x hx, Finset.le_max' S x hx⟩
    have hcard : k + 1 ≤ m := by
      have := Finset.card_le_card hsub
      simp only [Nat.card_Icc] at this
      omega
    have hcard' : (S.erase m).card = k := by rw [Finset.card_erase_of_mem hmS]; omega
    rw [← Finset.add_sum_erase S f hmS, Finset.sum_range_succ]
    have := ih (S.erase m) hcard' fun x hx => hpos x (Finset.mem_of_mem_erase hx)
    have := hf hcard
    linarith

/-! ### The carry factor grows at most linearly along an injective orbit -/

lemma Ef_le {n : ℕ} (hn : 1 ≤ n) (hinj : Function.Injective fun k => collatzT^[k] n)
    {t N : ℕ} (htN : t ≤ N) (hN : 1 ≤ N) : Ef t n ≤ 3 * N := by
  set S := (Finset.range t).filter (fun i => collatzT^[i] n % 2 = 1) with hS
  set g : ℕ → ℝ := fun x => 1 / (3 * (x : ℝ)) with hg
  have h1 : Ef t n ≤ Real.exp (∑ i ∈ S, g (collatzT^[i] n)) := by
    rw [Real.exp_sum]
    unfold Ef
    refine Finset.prod_le_prod₀ (fun i _ => ?_) (fun i _ => ?_)
    · positivity
    · have := Real.add_one_le_exp (g (collatzT^[i] n))
      simp only [hg] at this ⊢
      linarith
  have himg : ∑ i ∈ S, g (collatzT^[i] n) = ∑ x ∈ S.image (fun i => collatzT^[i] n), g x :=
    (Finset.sum_image (fun a _ b _ h => hinj h)).symm
  have hcard : (S.image (fun i => collatzT^[i] n)).card = S.card :=
    Finset.card_image_of_injective _ hinj
  have hle : S.card ≤ N :=
    (Finset.card_filter_le _ _).trans (by simpa using htN)
  have hpos : ∀ x ∈ S.image (fun i => collatzT^[i] n), 1 ≤ x := by
    intro x hx
    obtain ⟨i, _, rfl⟩ := Finset.mem_image.1 hx
    exact iter_pos hn i
  have hanti : ∀ x y : ℕ, 1 ≤ x → x ≤ y → g y ≤ g x := by
    intro x y hx hxy
    have hx' : (1 : ℝ) ≤ x := by exact_mod_cast hx
    have hxy' : (x : ℝ) ≤ y := by exact_mod_cast hxy
    simp only [hg]
    exact one_div_le_one_div_of_le (by positivity) (by linarith)
  have h2 := sum_le_range g hanti _ _ hcard hpos
  have h3 : ∑ j ∈ Finset.range S.card, g (j + 1) ≤ ∑ j ∈ Finset.range N, g (j + 1) :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hle)
      fun i _ _ => by simp only [hg]; positivity
  have h4 : ∑ j ∈ Finset.range N, g (j + 1) = (harmonic N : ℝ) / 3 := by
    unfold harmonic
    push_cast
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp only [hg]
    push_cast
    field_simp
  have h5 := harmonic_le_one_add_log N
  have hlog : 0 ≤ Real.log N := Real.log_nonneg (by exact_mod_cast hN)
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have h6 : ∑ i ∈ S, g (collatzT^[i] n) ≤ 1 + Real.log N := by
    rw [himg]; linarith
  calc Ef t n ≤ Real.exp (∑ i ∈ S, g (collatzT^[i] n)) := h1
    _ ≤ Real.exp (1 + Real.log N) := Real.exp_le_exp.2 h6
    _ = Real.exp 1 * N := by rw [Real.exp_add, Real.exp_log hN']
    _ ≤ 3 * N := by
      have := Real.exp_one_lt_d9
      nlinarith

/-! ### Linear growth of the late Green sum along an injective orbit -/

lemma sum_rpow_ge (k : ℕ) :
    ((k : ℝ) / 2) * ((k : ℝ) / 2) ^ sExp ≤
      ∑ j ∈ Finset.range k, (((j + 1 : ℕ) : ℝ)) ^ sExp := by
  have hsub : Finset.Ico (k / 2) k ⊆ Finset.range k := fun x hx =>
    Finset.mem_range.2 (Finset.mem_Ico.1 hx).2
  have h1 : ∑ j ∈ Finset.Ico (k / 2) k, (((j + 1 : ℕ) : ℝ)) ^ sExp ≤
      ∑ j ∈ Finset.range k, (((j + 1 : ℕ) : ℝ)) ^ sExp :=
    Finset.sum_le_sum_of_subset_of_nonneg hsub fun i _ _ => Real.rpow_nonneg (by positivity) _
  have hk : (k : ℝ) ≤ 2 * ((k / 2 : ℕ) : ℝ) + 1 := by
    have : k ≤ 2 * (k / 2) + 1 := by omega
    exact_mod_cast this
  have h2 : (Finset.Ico (k / 2) k).card • ((k : ℝ) / 2) ^ sExp ≤
      ∑ j ∈ Finset.Ico (k / 2) k, (((j + 1 : ℕ) : ℝ)) ^ sExp := by
    refine Finset.card_nsmul_le_sum _ _ _ fun j hj => ?_
    have hj' : k / 2 ≤ j := (Finset.mem_Ico.1 hj).1
    have hj'' : ((k / 2 : ℕ) : ℝ) ≤ j := by exact_mod_cast hj'
    refine Real.rpow_le_rpow (by positivity) ?_ sExp_pos.le
    push_cast
    linarith
  rw [Nat.card_Ico, nsmul_eq_mul] at h2
  have hc : (k : ℝ) / 2 ≤ ((k - k / 2 : ℕ) : ℝ) := by
    have : k ≤ 2 * (k - k / 2) := by omega
    have : (k : ℝ) ≤ 2 * ((k - k / 2 : ℕ) : ℝ) := by exact_mod_cast this
    linarith
  have h3 : ((k : ℝ) / 2) * ((k : ℝ) / 2) ^ sExp ≤
      ((k - k / 2 : ℕ) : ℝ) * ((k : ℝ) / 2) ^ sExp :=
    mul_le_mul_of_nonneg_right hc (Real.rpow_nonneg (by positivity) _)
  linarith

lemma L_eq_top {n : ℕ} (hn : 2 ≤ n) (hd : Div n) (hs : sigma n = ⊤) : L n = ⊤ := by
  have hn1 : 1 ≤ n := by omega
  have hinj := div_injective hd
  set h := hgt n with hh
  set c : ℝ := (1 / (12 * (n : ℝ))) ^ sExp with hc
  have hnr : (0 : ℝ) < n := by exact_mod_cast hn1
  have hcpos : 0 < c := Real.rpow_pos_of_pos (by positivity) _
  have key : ∀ N : ℕ, 2 * h ≤ N → 1 ≤ N →
      (N : ℝ) / 4 * c ≤ ∑ t ∈ Finset.Ico h N, lam t n ^ sExp := by
    intro N hN2 hN1
    have hNr : (0 : ℝ) < N := by exact_mod_cast hN1
    set X : ℝ := 3 * n * N with hX
    have hXpos : 0 < X := by positivity
    have hterm : ∀ t ∈ Finset.Ico h N,
        ((collatzT^[t] n : ℕ) : ℝ) ^ sExp / X ^ sExp ≤ lam t n ^ sExp := by
      intro t ht
      have htN : t ≤ N := (Finset.mem_Ico.1 ht).2.le
      have hE := Ef_le hn1 hinj htN hN1
      have hce := carry_eq t n
      have hlam := lam_pos t n
      have hy : ((collatzT^[t] n : ℕ) : ℝ) / X ≤ lam t n := by
        rw [div_le_iff₀ hXpos, hce]
        have := mul_le_mul_of_nonneg_left hE (show 0 ≤ (n : ℝ) * lam t n by positivity)
        nlinarith
      rw [← Real.div_rpow (Nat.cast_nonneg _) hXpos.le]
      exact Real.rpow_le_rpow (by positivity) hy sExp_pos.le
    have hsumlb := Finset.sum_le_sum hterm
    rw [← Finset.sum_div] at hsumlb
    have hdist : ((N - h : ℕ) : ℝ) / 2 * (((N - h : ℕ) : ℝ) / 2) ^ sExp ≤
        ∑ t ∈ Finset.Ico h N, ((collatzT^[t] n : ℕ) : ℝ) ^ sExp := by
      have himg : ∑ t ∈ Finset.Ico h N, ((collatzT^[t] n : ℕ) : ℝ) ^ sExp =
          ∑ x ∈ (Finset.Ico h N).image (fun i => collatzT^[i] n), (x : ℝ) ^ sExp :=
        (Finset.sum_image (f := fun x : ℕ => (x : ℝ) ^ sExp) (s := Finset.Ico h N)
          (g := fun i => collatzT^[i] n) (fun a _ b _ hh => hinj hh)).symm
      have hcard : ((Finset.Ico h N).image (fun i => collatzT^[i] n)).card = N - h := by
        rw [Finset.card_image_of_injective _ hinj, Nat.card_Ico]
      have hpos : ∀ x ∈ (Finset.Ico h N).image (fun i => collatzT^[i] n), 1 ≤ x := by
        intro x hx
        obtain ⟨i, _, rfl⟩ := Finset.mem_image.1 hx
        exact iter_pos hn1 i
      have hmono : Monotone fun x : ℕ => (x : ℝ) ^ sExp := fun x y hxy =>
        Real.rpow_le_rpow (Nat.cast_nonneg _) (by exact_mod_cast hxy) sExp_pos.le
      have := range_le_sum _ hmono (N - h) _ hcard hpos
      rw [himg]
      exact le_trans (sum_rpow_ge _) this
    have hk2 : (N : ℝ) ≤ 2 * ((N - h : ℕ) : ℝ) := by
      have : N ≤ 2 * (N - h) := by omega
      exact_mod_cast this
    have hk0 : (0 : ℝ) ≤ ((N - h : ℕ) : ℝ) := Nat.cast_nonneg _
    have hfin : (N : ℝ) / 4 * c ≤
        ((N - h : ℕ) : ℝ) / 2 * ((((N - h : ℕ) : ℝ) / 2) / X) ^ sExp := by
      refine mul_le_mul (by linarith) ?_ hcpos.le (by positivity)
      refine Real.rpow_le_rpow (by positivity) ?_ sExp_pos.le
      rw [div_le_div_iff₀ (by positivity) hXpos]
      rw [hX]
      nlinarith
    have hrw : ((N - h : ℕ) : ℝ) / 2 * (((N - h : ℕ) : ℝ) / 2) ^ sExp / X ^ sExp =
        ((N - h : ℕ) : ℝ) / 2 * ((((N - h : ℕ) : ℝ) / 2) / X) ^ sExp := by
      rw [mul_div_assoc, Real.div_rpow (by positivity) hXpos.le]
    calc (N : ℝ) / 4 * c ≤ _ := hfin
      _ = _ := hrw.symm
      _ ≤ _ := div_le_div_of_nonneg_right hdist (by positivity)
      _ ≤ _ := hsumlb
  refine ENNReal.eq_top_of_forall_nnreal_le fun r => ?_
  set M : ℕ := max (2 * h) (max 1 ⌈4 * (r : ℝ) / c⌉₊) with hM
  have hM1 : 2 * h ≤ M := le_max_left _ _
  have hM2 : 1 ≤ M := (le_max_left _ _).trans (le_max_right _ _)
  have hM3 : 4 * (r : ℝ) / c ≤ M := by
    have : ⌈4 * (r : ℝ) / c⌉₊ ≤ M := (le_max_right _ _).trans (le_max_right _ _)
    exact (Nat.le_ceil _).trans (by exact_mod_cast this)
  have hr : (r : ℝ) ≤ (M : ℝ) / 4 * c := by
    rw [div_le_iff₀ hcpos] at hM3
    linarith
  have hsum := key M hM1 hM2
  have hL : ∑ t ∈ Finset.range M,
      (if hgt n ≤ t ∧ (t : ℕ∞) < sigma n then ENNReal.ofReal (lam t n ^ sExp) else 0) ≤ L n :=
    ENNReal.sum_le_tsum _
  have hEq : ∑ t ∈ Finset.range M,
      (if hgt n ≤ t ∧ (t : ℕ∞) < sigma n then ENNReal.ofReal (lam t n ^ sExp) else 0) =
      ∑ t ∈ Finset.Ico h M, ENNReal.ofReal (lam t n ^ sExp) := by
    simp only [hs, ENat.natCast_lt_top, and_true]
    rw [← Finset.sum_filter]
    refine Finset.sum_congr ?_ fun _ _ => rfl
    ext t
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_Ico]
    omega
  rw [hEq] at hL
  rw [← ENNReal.ofReal_sum_of_nonneg (fun t _ => Real.rpow_nonneg (lam_pos t n).le _)] at hL
  refine le_trans ?_ hL
  rw [← ENNReal.ofReal_coe_nnreal]
  exact ENNReal.ofReal_le_ofReal (hr.trans hsum)

/-! ### Assembly -/

lemma resolvent_pos {n : ℕ} (hn : 1 ≤ n) : 0 < resolvent n := by
  rw [resolvent_eq n]
  have hv : 0 < v n := by
    rw [v_eq_of_pos hn]
    have : (0 : ℝ) < wv n := by
      unfold wv; exact_mod_cast Nat.two_pow_pos _
    positivity
  exact add_pos_of_pos_of_nonneg hv (Q_nonneg resolvent_nonneg n)

lemma L_le_F (n : ℕ) : L n ≤ F n := by
  unfold L F
  refine ENNReal.tsum_le_tsum fun t => ?_
  split_ifs <;> simp

theorem claim : statement := by
  have h12 : noDivergence → allFinite := by
    intro hno n hn
    obtain ⟨m, p, hp, hmp⟩ := exists_repeat (hno n hn)
    exact F_ne_top_of_repeat hn hp hmp
  have h23 : allFinite → lateFinite := fun hall n hn =>
    ne_top_of_le_ne_top (hall n (by omega)) (L_le_F n)
  have h31 : lateFinite → noDivergence := by
    intro hlate n hn hdiv
    obtain ⟨n', h2, hd, hs⟩ := exists_sigma_top ⟨n, hn, hdiv⟩
    exact hlate n' h2 (L_eq_top h2 hd hs)
  have h34 : lateFinite → weightedFinite := fun hlate n hn =>
    ENNReal.mul_ne_top ENNReal.ofReal_ne_top (hlate n hn)
  have h43 : weightedFinite → lateFinite := by
    intro hw n hn hL
    refine hw n hn ?_
    rw [hL, ENNReal.mul_top]
    exact (ENNReal.ofReal_pos.2 (resolvent_pos (by omega))).ne'
  exact ⟨⟨h12, fun h => h31 (h23 h)⟩, ⟨h23, fun h => h12 (h31 h)⟩, ⟨h34, h43⟩⟩
