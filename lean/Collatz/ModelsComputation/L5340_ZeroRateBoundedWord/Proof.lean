/-
Collatz/ModelsComputation/L5340_ZeroRateBoundedWord/Proof.lean
-- proof of claim L5340.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5340_zero_rate_bounded_word
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The uniform mean over words of length `n` is the recursion `avg`
  (`fairMean_eq_avg`); it is linear, monotone, and splits a word into a
  prefix and a suffix (`avg_append`, `avg_mono`), and the aligned-block
  count of a fixed word has mean `N / 2 ^ m` (`avg_cnt`).
* Scalar rigidity (the card's (BR)): a real function of defect `d` and zero
  fair rate that is bounded below by `-d` on all words is bounded above by
  `3 d` (`upper_bound`), by marking the aligned blocks equal to a word of
  value above `3 d` and bounding the gap words below (`count_bound`).
* A word with value below `-d` has concatenation powers of arbitrarily
  negative value (`exists_pow_neg`), so the directions `z` along which
  `⟪z, V w⟫` is bounded (the subspace `boundedDir`) give the two-sided
  bound `3 d` (`bounded_upper`), hence a uniform bound on the component of
  `V w` in `boundedDir` (`perp_bound`), and every unit vector of its
  orthogonal complement `S` has a block of value below `-(D + 1)`
  (`exists_block`).
* Compactness of the unit sphere of `S` gives finitely many blocks serving
  every direction (`exists_family`), the card's feedback family.
* The feedback step: appending a block of the family against the
  `S`-projection of the current value decreases its squared norm outside a
  ball (`step_bound`), so the `S`-projection along the feedback words stays
  bounded (`path_exists`); the infinite word is the limit of the nested
  feedback words (`exists_word_prefix`) and the proper block prefixes are
  bounded by finiteness (`prefix_bound`, `bounded_word_claim`).
* The lattice consequence: fair rates exist for scalars of bounded defect
  by Fekete's lemma (`exists_rate`); the centered vector `centered` has
  zero fair rate, the bounded-word part gives a word on which every
  `U_i(w)` is `|w| lam_i + O(1)`, and homogeneity and the sup-norm
  Lipschitz property of lattice expressions (`evalHom_smul`,
  `evalHom_lip`, `eval_close`) turn uniform properness into
  `0 < Phi(lam)` (`positive_rate_claim`).
-/
import Collatz.ModelsComputation.L5340_ZeroRateBoundedWord.Statement

namespace Collatz.L5340

open Filter Topology

noncomputable def avg : ℕ → (List Bool → ℝ) → ℝ
  | 0, F => F []
  | n + 1, F => (avg n (fun w => F (false :: w)) + avg n (fun w => F (true :: w))) / 2

theorem fairMean_eq_avg (N : ℕ) : ∀ F : List Bool → ℝ, fairMean F N = avg N F := by
  induction N with
  | zero => intro F; simp [fairMean, avg]
  | succ N ih =>
    intro F
    have hsum : ∑ f : Fin (N + 1) → Bool, F (List.ofFn f) =
        ∑ g : Fin N → Bool, F (false :: List.ofFn g) +
          ∑ g : Fin N → Bool, F (true :: List.ofFn g) := by
      rw [← (Fin.consEquiv (fun _ : Fin (N + 1) => Bool)).sum_comp, Fintype.sum_prod_type,
        Fintype.sum_bool, add_comm]
      simp [Fin.consEquiv, List.ofFn_succ]
    have h1 := ih (fun w => F (false :: w))
    have h2 := ih (fun w => F (true :: w))
    simp only [fairMean, smul_eq_mul] at h1 h2 ⊢
    rw [avg, ← h1, ← h2, hsum, pow_succ]
    field_simp


theorem avg_congr (n : ℕ) : ∀ {F G : List Bool → ℝ},
    (∀ w : List Bool, w.length = n → F w = G w) → avg n F = avg n G := by
  induction n with
  | zero => intro F G h; simpa [avg] using h []  rfl
  | succ n ih =>
    intro F G h
    simp only [avg]
    rw [ih (F := fun w => F (false :: w)) (G := fun w => G (false :: w))
        (fun w hw => h _ (by simp [hw])),
      ih (F := fun w => F (true :: w)) (G := fun w => G (true :: w))
        (fun w hw => h _ (by simp [hw]))]

theorem avg_const (n : ℕ) (c : ℝ) : avg n (fun _ => c) = c := by
  induction n with
  | zero => simp [avg]
  | succ n ih => simp only [avg, ih]; ring

theorem avg_add (n : ℕ) : ∀ F G : List Bool → ℝ,
    avg n (fun w => F w + G w) = avg n F + avg n G := by
  induction n with
  | zero => intro F G; simp [avg]
  | succ n ih =>
    intro F G
    simp only [avg]
    rw [ih (fun w => F (false :: w)) (fun w => G (false :: w)),
      ih (fun w => F (true :: w)) (fun w => G (true :: w))]
    ring

theorem avg_mul_left (n : ℕ) (c : ℝ) : ∀ F : List Bool → ℝ,
    avg n (fun w => c * F w) = c * avg n F := by
  induction n with
  | zero => intro F; simp [avg]
  | succ n ih =>
    intro F
    simp only [avg]
    rw [ih (fun w => F (false :: w)), ih (fun w => F (true :: w))]
    ring

theorem avg_sub (n : ℕ) (F G : List Bool → ℝ) :
    avg n (fun w => F w - G w) = avg n F - avg n G := by
  have h := avg_add n F (fun w => (-1 : ℝ) * G w)
  rw [avg_mul_left] at h
  simp only [neg_mul, one_mul, ← sub_eq_add_neg] at h
  exact h

theorem avg_mono (n : ℕ) : ∀ {F G : List Bool → ℝ},
    (∀ w : List Bool, w.length = n → F w ≤ G w) → avg n F ≤ avg n G := by
  induction n with
  | zero => intro F G h; simpa [avg] using h [] rfl
  | succ n ih =>
    intro F G h
    simp only [avg]
    have h1 := ih (F := fun w => F (false :: w)) (G := fun w => G (false :: w))
      (fun w hw => h _ (by simp [hw]))
    have h2 := ih (F := fun w => F (true :: w)) (G := fun w => G (true :: w))
      (fun w hw => h _ (by simp [hw]))
    linarith

theorem avg_append (m : ℕ) : ∀ (n : ℕ) (F : List Bool → ℝ),
    avg (m + n) F = avg m (fun u => avg n (fun w => F (u ++ w))) := by
  induction m with
  | zero => intro n F; simp [avg]
  | succ m ih =>
    intro n F
    rw [Nat.succ_add]
    simp only [avg]
    rw [ih n (fun w => F (false :: w)), ih n (fun w => F (true :: w))]
    simp

theorem avg_indicator (m : ℕ) : ∀ v : List Bool, v.length = m →
    avg m (fun u => if u = v then (1 : ℝ) else 0) = 1 / 2 ^ m := by
  induction m with
  | zero =>
    intro v hv
    have : v = [] := List.length_eq_zero_iff.mp hv
    subst this
    simp [avg]
  | succ m ih =>
    intro v hv
    obtain ⟨b, t, rfl⟩ : ∃ b t, v = b :: t := by
      cases v with
      | nil => simp at hv
      | cons b t => exact ⟨b, t, rfl⟩
    have ht : t.length = m := by simpa using hv
    simp only [avg]
    cases b
    · have e1 : avg m (fun w => if false :: w = false :: t then (1 : ℝ) else 0) =
          avg m (fun u => if u = t then (1 : ℝ) else 0) := by
        apply avg_congr; intro w _; simp
      have e2 : avg m (fun w => if true :: w = false :: t then (1 : ℝ) else 0) = 0 := by
        have : (fun w : List Bool => if true :: w = false :: t then (1 : ℝ) else 0) =
            fun _ => 0 := by funext w; simp
        rw [this, avg_const]
      rw [e1, e2, ih t ht, pow_succ]; field_simp; ring
    · have e1 : avg m (fun w => if true :: w = true :: t then (1 : ℝ) else 0) =
          avg m (fun u => if u = t then (1 : ℝ) else 0) := by
        apply avg_congr; intro w _; simp
      have e2 : avg m (fun w => if false :: w = true :: t then (1 : ℝ) else 0) = 0 := by
        have : (fun w : List Bool => if false :: w = true :: t then (1 : ℝ) else 0) =
            fun _ => 0 := by funext w; simp
        rw [this, avg_const]
      rw [e1, e2, ih t ht, pow_succ]; field_simp; ring


/-- The number of the first `N` aligned length-`m` blocks of `w` equal to `v`. -/
def cnt (m : ℕ) (v : List Bool) : ℕ → List Bool → ℕ
  | 0, _ => 0
  | N + 1, w => (if w.take m = v then 1 else 0) + cnt m v N (w.drop m)

theorem avg_cnt (m : ℕ) (v : List Bool) (hv : v.length = m) (N : ℕ) :
    avg (N * m) (fun w => (cnt m v N w : ℝ)) = N / 2 ^ m := by
  induction N with
  | zero => simp [cnt, avg]
  | succ N ih =>
    rw [Nat.succ_mul, add_comm, avg_append]
    have hu : ∀ u : List Bool, u.length = m →
        avg (N * m) (fun w => (cnt m v (N + 1) (u ++ w) : ℝ)) =
          (if u = v then 1 else 0) + N / 2 ^ m := by
      intro u hu
      rw [avg_congr (N * m) (G := fun w => (if u = v then (1 : ℝ) else 0) + (cnt m v N w : ℝ))
        (by
          intro w _
          simp only [cnt, List.take_left' hu, List.drop_left' hu]
          push_cast
          rfl),
        avg_add, avg_const, ih]
    rw [avg_congr m (G := fun u => (if u = v then (1 : ℝ) else 0) + N / 2 ^ m)
      (fun u hu' => hu u hu'), avg_add, avg_indicator m v hv, avg_const]
    push_cast
    ring

theorem count_bound (q : List Bool → ℝ) (d : ℝ)
    (hd : ∀ u v : List Bool, |q (u ++ v) - q u - q v| ≤ d)
    (hlow : ∀ x : List Bool, -d ≤ q x) (m : ℕ) (v : List Bool) (N : ℕ) : ∀ (g w : List Bool), w.length = N * m →
      (q v - 3 * d) * (cnt m v N w : ℝ) - d ≤ q (g ++ w) := by
  induction N with
  | zero =>
    intro g w hw
    have : w = [] := List.length_eq_zero_iff.mp (by simpa using hw)
    subst this
    simpa [cnt] using hlow g
  | succ N ih =>
    intro g w hw
    have hb : (w.take m).length = m := by
      rw [List.length_take]; rw [hw, Nat.succ_mul]; omega
    have hw' : (w.drop m).length = N * m := by
      rw [List.length_drop, hw, Nat.succ_mul]; omega
    have hsplit : w = w.take m ++ w.drop m := (List.take_append_drop m w).symm
    by_cases hbv : w.take m = v
    · have h1 := ih [] (w.drop m) hw'
      simp only [List.nil_append] at h1
      have h2 := abs_le.mp (hd (g ++ v) (w.drop m))
      have h3 := abs_le.mp (hd g v)
      have h4 := hlow g
      have e : g ++ w = (g ++ v) ++ w.drop m := by
        rw [List.append_assoc, ← hbv, ← hsplit]
      have hc : (cnt m v (N + 1) w : ℝ) = 1 + (cnt m v N (w.drop m) : ℝ) := by
        simp [cnt, hbv]
      rw [e, hc]
      linarith [h2.1, h3.1]
    · have h1 := ih (g ++ w.take m) (w.drop m) hw'
      have e : g ++ w = (g ++ w.take m) ++ w.drop m := by
        rw [List.append_assoc, ← hsplit]
      have hc : (cnt m v (N + 1) w : ℝ) = (cnt m v N (w.drop m) : ℝ) := by
        simp [cnt, hbv]
      rw [e, hc]
      exact h1

/-- Upper bound once the lower bound `-d` holds on all words. -/
theorem upper_bound (q : List Bool → ℝ) (d : ℝ)
    (hd : ∀ u v : List Bool, |q (u ++ v) - q u - q v| ≤ d)
    (hrate : Tendsto (fun N : ℕ => avg N q / N) atTop (𝓝 0))
    (hlow : ∀ x : List Bool, -d ≤ q x) : ∀ v : List Bool, q v ≤ 3 * d := by
  intro v
  by_contra hcon
  replace hcon := not_le.mp hcon
  have hd0 : 0 ≤ d := le_trans (abs_nonneg _) (hd [] [])
  obtain ⟨m, hm⟩ : ∃ m, v.length = m := ⟨_, rfl⟩
  have hm0 : 0 < m := by
    rcases Nat.eq_zero_or_pos m with h | h
    · have hv : v = [] := List.length_eq_zero_iff.mp (hm.trans h)
      subst hv
      have := abs_le.mp (hd [] [])
      simp only [List.append_nil] at this
      linarith [this.1, this.2]
    · exact h
  set a := q v - 3 * d with ha
  have hapos : 0 < a := by linarith
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm0
  have hsub : Tendsto (fun N : ℕ => N * m) atTop atTop :=
    tendsto_atTop_mono (fun N => Nat.le_mul_of_pos_right N hm0) tendsto_id
  have hlim : Tendsto (fun N : ℕ => avg (N * m) q / ((N * m : ℕ) : ℝ)) atTop (𝓝 0) :=
    hrate.comp hsub
  have hR : Tendsto (fun N : ℕ => a / (2 ^ m * m) - (d / m) / N) atTop
      (𝓝 (a / (2 ^ m * m) - 0)) :=
    tendsto_const_nhds.sub (tendsto_const_div_atTop_nhds_zero_nat (d / m))
  have hle : ∀ N : ℕ, 1 ≤ N → a / (2 ^ m * m) - (d / m) / N ≤
      avg (N * m) q / ((N * m : ℕ) : ℝ) := by
    intro N hN
    have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
    have hmono : avg (N * m) (fun w => a * (cnt m v N w : ℝ) - d) ≤ avg (N * m) q := by
      apply avg_mono
      intro w hw
      have := count_bound q d hd hlow m v N [] w hw
      simpa using this
    have hcalc : avg (N * m) (fun w => a * (cnt m v N w : ℝ) - d) = a * (N / 2 ^ m) - d := by
      have h1 := avg_sub (N * m) (fun w => a * (cnt m v N w : ℝ)) (fun _ => d)
      rw [avg_mul_left, avg_cnt m v hm N, avg_const] at h1
      exact h1
    rw [hcalc] at hmono
    push_cast
    rw [le_div_iff₀ (by positivity)]
    have : (a / (2 ^ m * m) - d / m / N) * (N * m) = a * (N / 2 ^ m) - d := by
      field_simp
    linarith
  have := le_of_tendsto_of_tendsto hR hlim (eventually_atTop.2 ⟨1, hle⟩)
  have hpos : 0 < a / (2 ^ m * (m : ℝ)) := by positivity
  linarith


/-! Power words and the scalar dichotomy -/

/-- The `k`-fold concatenation power of a word. -/
def wpow (x : List Bool) (k : ℕ) : List Bool := (List.replicate k x).flatten

theorem wpow_succ (x : List Bool) (k : ℕ) : wpow x (k + 1) = x ++ wpow x k := by
  simp [wpow, List.replicate_succ]

theorem wpow_upper (q : List Bool → ℝ) (d : ℝ)
    (hd : ∀ u v : List Bool, |q (u ++ v) - q u - q v| ≤ d) (x : List Bool) (k : ℕ) :
    q (wpow x (k + 1)) ≤ (k + 1) * q x + k * d := by
  induction k with
  | zero => simp [wpow]
  | succ k ih =>
    rw [wpow_succ]
    have := (abs_le.mp (hd x (wpow x (k + 1)))).2
    push_cast
    nlinarith

/-- A word with `q x < -d` has powers with arbitrarily negative `q`. -/
theorem exists_pow_neg (q : List Bool → ℝ) (d : ℝ)
    (hd : ∀ u v : List Bool, |q (u ++ v) - q u - q v| ≤ d) (x : List Bool)
    (hx : q x < -d) (a : ℝ) : ∃ k : ℕ, q (wpow x (k + 1)) < -a := by
  have hε : 0 < -(q x + d) := by linarith
  obtain ⟨n, hn⟩ := exists_nat_gt ((a + |d|) / -(q x + d))
  refine ⟨n, ?_⟩
  have h1 := wpow_upper q d hd x n
  rw [div_lt_iff₀ hε] at hn
  have : -d ≤ |d| := neg_le_abs d
  have hn1 : (0 : ℝ) ≤ n := Nat.cast_nonneg n
  nlinarith

/-! The scalar functions `z ↦ ⟪z, V w⟫` -/

theorem scalar_defect {r : ℕ} (V : List Bool → EuclideanSpace ℝ (Fin r)) (D : ℝ)
    (hD : ∀ u v : List Bool, ‖V (u ++ v) - V u - V v‖ ≤ D)
    (z : EuclideanSpace ℝ (Fin r)) (u v : List Bool) :
    |inner ℝ z (V (u ++ v)) - inner ℝ z (V u) - inner ℝ z (V v)| ≤ ‖z‖ * D := by
  have : inner ℝ z (V (u ++ v)) - inner ℝ z (V u) - inner ℝ z (V v) =
      inner ℝ z (V (u ++ v) - V u - V v) := by
    rw [inner_sub_right, inner_sub_right]
  rw [this]
  exact (abs_real_inner_le_norm _ _).trans
    (mul_le_mul_of_nonneg_left (hD u v) (norm_nonneg z))

theorem fairMean_inner {r : ℕ} (V : List Bool → EuclideanSpace ℝ (Fin r))
    (z : EuclideanSpace ℝ (Fin r)) (N : ℕ) :
    inner ℝ z (fairMean V N) = fairMean (fun w => inner ℝ z (V w)) N := by
  simp [fairMean, inner_smul_right, inner_sum]

theorem scalar_rate {r : ℕ} (V : List Bool → EuclideanSpace ℝ (Fin r))
    (hrate : Tendsto (fun N : ℕ => (1 / (N : ℝ)) • fairMean V N) atTop (𝓝 0))
    (z : EuclideanSpace ℝ (Fin r)) :
    Tendsto (fun N : ℕ => avg N (fun w => inner ℝ z (V w)) / N) atTop (𝓝 0) := by
  have h := ((innerSL ℝ z).continuous.tendsto 0).comp hrate
  simp only [map_zero] at h
  refine h.congr (fun N => ?_)
  simp only [Function.comp, innerSL_apply_apply, inner_smul_right, fairMean_inner,
    fairMean_eq_avg]
  ring


/-- The directions `z` along which `⟪z, V w⟫` is bounded over all words. -/
def boundedDir {r : ℕ} (V : List Bool → EuclideanSpace ℝ (Fin r)) :
    Submodule ℝ (EuclideanSpace ℝ (Fin r)) where
  carrier := {z | ∃ C : ℝ, ∀ w, |inner ℝ z (V w)| ≤ C}
  zero_mem' := ⟨0, by simp⟩
  add_mem' := by
    rintro x y ⟨C1, h1⟩ ⟨C2, h2⟩
    exact ⟨C1 + C2, fun w => by
      rw [inner_add_left]
      exact (abs_add_le _ _).trans (add_le_add (h1 w) (h2 w))⟩
  smul_mem' := by
    rintro c x ⟨C, h⟩
    exact ⟨|c| * C, fun w => by
      rw [real_inner_smul_left, abs_mul]
      exact mul_le_mul_of_nonneg_left (h w) (abs_nonneg c)⟩

theorem bounded_upper {r : ℕ} (V : List Bool → EuclideanSpace ℝ (Fin r)) (D : ℝ)
    (hD : ∀ u v : List Bool, ‖V (u ++ v) - V u - V v‖ ≤ D)
    (hrate : Tendsto (fun N : ℕ => (1 / (N : ℝ)) • fairMean V N) atTop (𝓝 0))
    (z : EuclideanSpace ℝ (Fin r)) (hz : z ∈ boundedDir V) (w : List Bool) :
    inner ℝ z (V w) ≤ 3 * (‖z‖ * D) := by
  obtain ⟨C, hC⟩ := hz
  refine upper_bound (fun w => inner ℝ z (V w)) (‖z‖ * D) (scalar_defect V D hD z)
    (scalar_rate V hrate z) ?_ w
  intro x
  by_contra hx
  replace hx := not_le.mp hx
  obtain ⟨k, hk⟩ := exists_pow_neg (fun w => inner ℝ z (V w)) (‖z‖ * D)
    (scalar_defect V D hD z) x hx C
  have := (abs_le.mp (hC (wpow x (k + 1)))).1
  linarith

theorem exists_block {r : ℕ} (V : List Bool → EuclideanSpace ℝ (Fin r)) (D : ℝ)
    (hV0 : V [] = 0) (hD : ∀ u v : List Bool, ‖V (u ++ v) - V u - V v‖ ≤ D)
    (hrate : Tendsto (fun N : ℕ => (1 / (N : ℝ)) • fairMean V N) atTop (𝓝 0))
    (z : EuclideanSpace ℝ (Fin r)) (hzS : z ∈ (boundedDir V)ᗮ) (hz1 : ‖z‖ = 1) :
    ∃ B : List Bool, B ≠ [] ∧ inner ℝ z (V B) < -(D + 1) := by
  by_contra hcon
  have hD0 : 0 ≤ D := le_trans (norm_nonneg _) (hD [] [])
  have hall : ∀ B : List Bool, -(D + 1) ≤ inner ℝ z (V B) := by
    intro B
    by_cases hB : B = []
    · subst hB; simp [hV0]; linarith
    · by_contra h
      exact hcon ⟨B, hB, not_le.mp h⟩
  have hlow : ∀ x : List Bool, -(‖z‖ * D) ≤ inner ℝ z (V x) := by
    intro x
    by_contra hx
    replace hx := not_le.mp hx
    obtain ⟨k, hk⟩ := exists_pow_neg (fun w => inner ℝ z (V w)) (‖z‖ * D)
      (scalar_defect V D hD z) x hx (D + 1)
    have := hall (wpow x (k + 1))
    linarith
  have hzT : z ∈ boundedDir V := by
    refine ⟨D + 1 + 3 * D, fun w => abs_le.mpr ⟨?_, ?_⟩⟩
    · linarith [hall w]
    · have := upper_bound (fun w => inner ℝ z (V w)) (‖z‖ * D) (scalar_defect V D hD z)
        (scalar_rate V hrate z) hlow w
      rw [hz1] at this
      linarith
  have h0 : inner ℝ z z = 0 := Submodule.inner_right_of_mem_orthogonal hzT hzS
  have : z = 0 := inner_self_eq_zero.mp h0
  rw [this, norm_zero] at hz1
  exact zero_ne_one hz1


theorem perp_bound {r : ℕ} (V : List Bool → EuclideanSpace ℝ (Fin r)) (D : ℝ)
    (hD : ∀ u v : List Bool, ‖V (u ++ v) - V u - V v‖ ≤ D)
    (hrate : Tendsto (fun N : ℕ => (1 / (N : ℝ)) • fairMean V N) atTop (𝓝 0))
    (w : List Bool) :
    ‖V w - (boundedDir V)ᗮ.starProjection (V w)‖ ≤ 3 * D := by
  have hD0 : 0 ≤ D := le_trans (norm_nonneg _) (hD [] [])
  set P := (boundedDir V)ᗮ.starProjection with hP
  set t := V w - P (V w) with ht
  have htS : t ∈ (boundedDir V)ᗮᗮ := Submodule.sub_starProjection_mem_orthogonal (V w)
  have htT : t ∈ boundedDir V := by rwa [Submodule.orthogonal_orthogonal] at htS
  have h1 : inner ℝ (P (V w)) t = 0 :=
    Submodule.inner_right_of_mem_orthogonal (Submodule.starProjection_apply_mem _ _) htS
  have h2 : inner ℝ t (V w) = ‖t‖ ^ 2 := by
    have : V w = t + P (V w) := by rw [ht]; abel
    rw [this, inner_add_right, real_inner_self_eq_norm_sq, real_inner_comm (P (V w)) t, h1,
      add_zero]
  have h3 := bounded_upper V D hD hrate t htT w
  rw [h2] at h3
  by_contra hcon
  replace hcon := not_le.mp hcon
  have hpos : 0 < ‖t‖ := by linarith
  nlinarith

theorem exists_family {r : ℕ} (V : List Bool → EuclideanSpace ℝ (Fin r)) (D : ℝ)
    (hV0 : V [] = 0) (hD : ∀ u v : List Bool, ‖V (u ++ v) - V u - V v‖ ≤ D)
    (hrate : Tendsto (fun N : ℕ => (1 / (N : ℝ)) • fairMean V N) atTop (𝓝 0)) :
    ∃ F : Finset (List Bool), F.Nonempty ∧ (∀ B ∈ F, B ≠ []) ∧
      ∀ z ∈ (boundedDir V)ᗮ, ‖z‖ = 1 → ∃ B ∈ F, inner ℝ z (V B) < -(D + 1) := by
  classical
  set S := (boundedDir V)ᗮ with hS
  set K : Set (EuclideanSpace ℝ (Fin r)) := {z | z ∈ S ∧ ‖z‖ = 1} with hKdef
  have hK : IsCompact K := by
    have : K = Metric.sphere 0 1 ∩ (S : Set (EuclideanSpace ℝ (Fin r))) := by
      ext z
      rw [Set.mem_inter_iff, mem_sphere_zero_iff_norm]
      exact ⟨fun h => ⟨h.2, h.1⟩, fun h => ⟨h.2, h.1⟩⟩
    rw [this]
    exact (isCompact_sphere 0 1).inter_right (Submodule.closed_of_finiteDimensional S)
  let Bz : EuclideanSpace ℝ (Fin r) → List Bool := fun z =>
    if h : z ∈ K then Classical.choose (exists_block V D hV0 hD hrate z h.1 h.2) else []
  have hBz : ∀ z ∈ K, Bz z ≠ [] ∧ inner ℝ z (V (Bz z)) < -(D + 1) := by
    intro z hz
    simp only [Bz, hz, dite_true]
    exact Classical.choose_spec (exists_block V D hV0 hD hrate z hz.1 hz.2)
  let U : EuclideanSpace ℝ (Fin r) → Set (EuclideanSpace ℝ (Fin r)) := fun z =>
    {y | inner ℝ y (V (Bz z)) < -(D + 1)}
  have hU : ∀ z ∈ K, U z ∈ 𝓝 z := fun z hz =>
    (isOpen_lt (continuous_id.inner continuous_const) continuous_const).mem_nhds (hBz z hz).2
  obtain ⟨t, htK, hcov⟩ := hK.elim_nhds_subcover U hU
  refine ⟨insert [false] (t.image Bz), by simp, ?_, ?_⟩
  · intro B hB
    rcases Finset.mem_insert.mp hB with h | h
    · rw [h]; simp
    · obtain ⟨z, hz, rfl⟩ := Finset.mem_image.mp h
      exact (hBz z (htK z hz)).1
  · intro z hzS hz1
    have hzK : z ∈ K := ⟨hzS, hz1⟩
    obtain ⟨y, hy, hzy⟩ := Set.mem_iUnion₂.mp (hcov hzK)
    exact ⟨Bz y, Finset.mem_insert_of_mem (Finset.mem_image_of_mem _ hy), hzy⟩


theorem step_bound {r : ℕ} (V : List Bool → EuclideanSpace ℝ (Fin r)) (D : ℝ)
    (hD : ∀ u v : List Bool, ‖V (u ++ v) - V u - V v‖ ≤ D)
    (F : Finset (List Bool)) (hFne : F.Nonempty)
    (hF : ∀ z ∈ (boundedDir V)ᗮ, ‖z‖ = 1 → ∃ B ∈ F, inner ℝ z (V B) < -(D + 1))
    (Bm : ℝ) (hBm : ∀ B ∈ F, ‖V B‖ ≤ Bm) (u : List Bool) :
    ∃ B ∈ F, ‖(boundedDir V)ᗮ.starProjection (V (u ++ B))‖ ^ 2 ≤
      ‖(boundedDir V)ᗮ.starProjection (V u)‖ ^ 2 -
        2 * ‖(boundedDir V)ᗮ.starProjection (V u)‖ + (Bm + D) ^ 2 := by
  set P := (boundedDir V)ᗮ.starProjection with hP
  set z := P (V u) with hz
  have hD0 : 0 ≤ D := le_trans (norm_nonneg _) (hD [] [])
  have hzS : z ∈ (boundedDir V)ᗮ := Submodule.starProjection_apply_mem _ _
  have hex : ∃ B ∈ F, inner ℝ z (V B) ≤ -(D + 1) * ‖z‖ := by
    by_cases hz0 : z = 0
    · obtain ⟨B, hB⟩ := hFne
      exact ⟨B, hB, by simp [hz0]⟩
    · have hnz : 0 < ‖z‖ := norm_pos_iff.mpr hz0
      have hmem : ‖z‖⁻¹ • z ∈ (boundedDir V)ᗮ := Submodule.smul_mem _ _ hzS
      have hn1 : ‖‖z‖⁻¹ • z‖ = 1 := by
        rw [norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ hnz.ne']
      obtain ⟨B, hB, hlt⟩ := hF _ hmem hn1
      refine ⟨B, hB, ?_⟩
      rw [real_inner_smul_left] at hlt
      have h' : inner ℝ z (V B) = ‖z‖ * (‖z‖⁻¹ * inner ℝ z (V B)) := by field_simp
      rw [h']
      nlinarith
  obtain ⟨B, hBF, hB⟩ := hex
  refine ⟨B, hBF, ?_⟩
  set e := V (u ++ B) - V u - V B with he
  have heD : ‖e‖ ≤ D := hD u B
  have hx : V (u ++ B) = V u + V B + e := by rw [he]; abel
  have hPz : P z = z := Submodule.starProjection_eq_self_iff.mpr hzS
  have hPx : P (V (u ++ B)) = z + (P (V B) + P e) := by
    rw [hx, map_add, map_add, ← add_assoc]
  have hy : ‖P (V B) + P e‖ ≤ Bm + D :=
    (norm_add_le _ _).trans (add_le_add
      ((Submodule.norm_starProjection_apply_le _ _).trans (hBm B hBF))
      ((Submodule.norm_starProjection_apply_le _ _).trans heD))
  have hin1 : inner ℝ z (P (V B)) = inner ℝ z (V B) := by
    have := Submodule.inner_starProjection_left_eq_right (K := (boundedDir V)ᗮ) z (V B)
    rw [← hP, hPz] at this
    exact this.symm
  have hin2 : inner ℝ z (P e) ≤ ‖z‖ * D :=
    (real_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_left
      ((Submodule.norm_starProjection_apply_le _ _).trans heD) (norm_nonneg z))
  have hsq : ‖P (V B) + P e‖ ^ 2 ≤ (Bm + D) ^ 2 :=
    pow_le_pow_left₀ (norm_nonneg _) hy 2
  rw [hPx, norm_add_sq_real, inner_add_right]
  nlinarith


/-- The feedback path: nested words, each extending the last by a block of a
finite family, with `V` bounded along them. -/
theorem path_exists {r : ℕ} (V : List Bool → EuclideanSpace ℝ (Fin r)) (D : ℝ)
    (hV0 : V [] = 0) (hD : ∀ u v : List Bool, ‖V (u ++ v) - V u - V v‖ ≤ D)
    (hrate : Tendsto (fun N : ℕ => (1 / (N : ℝ)) • fairMean V N) atTop (𝓝 0)) :
    ∃ (u : ℕ → List Bool) (F : Finset (List Bool)),
      u 0 = [] ∧ (∀ k, ∃ B ∈ F, u (k + 1) = u k ++ B) ∧ (∀ B ∈ F, B ≠ []) ∧
        ∃ C : ℝ, ∀ k, ‖V (u k)‖ ≤ C := by
  obtain ⟨F, hFne, hFne', hF⟩ := exists_family V D hV0 hD hrate
  have hD0 : 0 ≤ D := le_trans (norm_nonneg _) (hD [] [])
  set Bm : ℝ := ∑ B ∈ F, ‖V B‖ with hBmdef
  have hBm : ∀ B ∈ F, ‖V B‖ ≤ Bm := fun B hB =>
    Finset.single_le_sum (f := fun B => ‖V B‖) (fun _ _ => norm_nonneg _) hB
  have hBm0 : 0 ≤ Bm := Finset.sum_nonneg (fun _ _ => norm_nonneg _)
  have hstep := step_bound V D hD F hFne hF Bm hBm
  choose Bsel hBsel hineq using hstep
  set P := (boundedDir V)ᗮ.starProjection with hP
  let u : ℕ → List Bool := fun k => (fun x => x ++ Bsel x)^[k] []
  have hu0 : u 0 = [] := rfl
  have hu : ∀ k, u (k + 1) = u k ++ Bsel (u k) := fun k =>
    Function.iterate_succ_apply' _ _ _
  set c := Bm + D with hc
  have hc0 : 0 ≤ c := by linarith
  have hinv : ∀ k, ‖P (V (u k))‖ ≤ c ^ 2 / 2 + c := by
    intro k
    induction k with
    | zero =>
      rw [hu0, hV0, map_zero, norm_zero]
      positivity
    | succ k ih =>
      have h1 := hineq (u k)
      rw [← hu k] at h1
      set s := ‖P (V (u k))‖ with hs
      set s' := ‖P (V (u (k + 1)))‖ with hs'
      have hs0 : 0 ≤ s := norm_nonneg _
      have hs'0 : 0 ≤ s' := norm_nonneg _
      by_cases hbig : c ^ 2 / 2 ≤ s
      · have : s' ≤ s := by nlinarith
        linarith
      · have : s' ≤ s + c := by nlinarith
        linarith
  refine ⟨u, F, hu0, fun k => ⟨Bsel (u k), hBsel _, hu k⟩, hFne', c ^ 2 / 2 + c + 3 * D, ?_⟩
  intro k
  have h1 := perp_bound V D hD hrate (u k)
  have h2 : V (u k) = P (V (u k)) + (V (u k) - P (V (u k))) := by abel
  calc ‖V (u k)‖ = ‖P (V (u k)) + (V (u k) - P (V (u k)))‖ := by rw [← h2]
    _ ≤ ‖P (V (u k))‖ + ‖V (u k) - P (V (u k))‖ := norm_add_le _ _
    _ ≤ c ^ 2 / 2 + c + 3 * D := add_le_add (hinv k) h1


/-- Nested words of growing length have a limit word whose length-`n` prefix is
the length-`n` prefix of the `n`-th word. -/
theorem exists_word_prefix (u : ℕ → List Bool) (F : Finset (List Bool))
    (hstep : ∀ k, ∃ B ∈ F, u (k + 1) = u k ++ B) (hne : ∀ B ∈ F, B ≠ []) :
    ∃ f : ℕ → Bool, ∀ n, prefixWord f n = (u n).take n := by
  have hlen : ∀ k, k ≤ (u k).length := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      obtain ⟨B, hB, e⟩ := hstep k
      rw [e, List.length_append]
      have : 0 < B.length := List.length_pos_of_ne_nil (hne B hB)
      omega
  have hpre : ∀ k l, k ≤ l → u k <+: u l := by
    intro k l hkl
    induction l, hkl using Nat.le_induction with
    | base => exact List.prefix_refl _
    | succ l hl ih =>
      obtain ⟨B, hB, e⟩ := hstep l
      rw [e]
      exact ih.trans (List.prefix_append _ _)
  refine ⟨fun n => ((u (n + 1))[n]?).getD false, fun n => ?_⟩
  apply List.ext_getElem?
  intro i
  by_cases hi : i < n
  · have hn := hlen n
    have h1 : i < (u (i + 1)).length := by have := hlen (i + 1); omega
    have h2 : (u (i + 1))[i] = (u n)[i]'(by omega) :=
      List.IsPrefix.getElem (hpre (i + 1) n (by omega)) h1
    rw [List.getElem?_take_of_lt hi, List.getElem?_eq_getElem (l := u n) (by omega), ← h2]
    simp [prefixWord, hi, List.getElem?_eq_getElem h1]
  · rw [List.getElem?_eq_none (by simp only [prefixWord, List.length_ofFn]; omega),
      List.getElem?_eq_none (by rw [List.length_take]; omega)]


theorem prefix_bound {r : ℕ} (V : List Bool → EuclideanSpace ℝ (Fin r)) (D : ℝ)
    (hV0 : V [] = 0) (hD : ∀ u v : List Bool, ‖V (u ++ v) - V u - V v‖ ≤ D)
    (u : ℕ → List Bool) (F : Finset (List Bool)) (hu0 : u 0 = [])
    (hstep : ∀ k, ∃ B ∈ F, u (k + 1) = u k ++ B) (C : ℝ) (hC : ∀ k, ‖V (u k)‖ ≤ C) :
    ∃ C1 : ℝ, ∀ k n, ‖V ((u k).take n)‖ ≤ C1 := by
  have hD0 : 0 ≤ D := le_trans (norm_nonneg _) (hD [] [])
  obtain ⟨M, hMdef⟩ : ∃ M : ℝ,
      M = ∑ B ∈ F, ∑ j ∈ Finset.range (B.length + 1), ‖V (B.take j)‖ := ⟨_, rfl⟩
  have hM0 : 0 ≤ M := by
    rw [hMdef]
    exact Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => norm_nonneg _
  have hM' : ∀ B ∈ F, ∀ j, j ≤ B.length → ‖V (B.take j)‖ ≤ M := by
    intro B hB j hj
    have h1 : ‖V (B.take j)‖ ≤ ∑ j ∈ Finset.range (B.length + 1), ‖V (B.take j)‖ :=
      Finset.single_le_sum (f := fun j => ‖V (B.take j)‖) (fun _ _ => norm_nonneg _)
        (Finset.mem_range.mpr (by omega))
    have h2 : ∑ j ∈ Finset.range (B.length + 1), ‖V (B.take j)‖ ≤ M := by
      rw [hMdef]
      exact Finset.single_le_sum (s := F) (a := B)
        (f := fun B : List Bool => ∑ j ∈ Finset.range (B.length + 1), ‖V (B.take j)‖)
        (fun B' _ => Finset.sum_nonneg fun j _ => norm_nonneg (V (B'.take j))) hB
    exact h1.trans h2
  have hM : ∀ B ∈ F, ∀ j, ‖V (B.take j)‖ ≤ M := by
    intro B hB j
    by_cases hj : j ≤ B.length
    · exact hM' B hB j hj
    · have : B.take j = B.take B.length := by
        rw [List.take_of_length_le (by omega), List.take_length]
      rw [this]
      exact hM' B hB _ le_rfl
  have hC0 : 0 ≤ C := le_trans (norm_nonneg _) (hC 0)
  refine ⟨C + M + D, fun k => ?_⟩
  induction k with
  | zero =>
    intro n
    rw [hu0, List.take_nil, hV0, norm_zero]
    linarith
  | succ k ih =>
    intro n
    obtain ⟨B, hB, e⟩ := hstep k
    rw [e]
    by_cases hn : n ≤ (u k).length
    · rw [List.take_append_of_le_length hn]
      exact ih n
    · rw [List.take_append, List.take_of_length_le (by omega)]
      set t := B.take (n - (u k).length) with ht
      have h1 : V (u k ++ t) = V (u k) + V t + (V (u k ++ t) - V (u k) - V t) := by abel
      calc ‖V (u k ++ t)‖
          = ‖V (u k) + V t + (V (u k ++ t) - V (u k) - V t)‖ := by rw [← h1]
        _ ≤ ‖V (u k)‖ + ‖V t‖ + ‖V (u k ++ t) - V (u k) - V t‖ := by
          have h2 := norm_add_le (V (u k) + V t) (V (u k ++ t) - V (u k) - V t)
          have h3 := norm_add_le (V (u k)) (V t)
          linarith
        _ ≤ C + M + D := add_le_add (add_le_add (hC k) (hM B hB _)) (hD _ _)

/-- The first part of the claim. -/
theorem bounded_word_claim : boundedWord := by
  intro r V hV0 hD hrate
  obtain ⟨D, hD⟩ := hD
  obtain ⟨u, F, hu0, hstep, hne, C, hC⟩ := path_exists V D hV0 hD hrate
  obtain ⟨f, hf⟩ := exists_word_prefix u F hstep hne
  obtain ⟨C1, hC1⟩ := prefix_bound V D hV0 hD u F hu0 hstep C hC
  refine ⟨f, isBounded_iff_forall_norm_le.mpr ⟨C1, ?_⟩⟩
  rintro _ ⟨n, rfl⟩
  show ‖V (prefixWord f n)‖ ≤ C1
  rw [hf n]
  exact hC1 n n

/-! The lattice expressions -/

theorem evalHom_smul {r : ℕ} (e : LatticeExpr r) (c : ℝ) (hc : 0 ≤ c) (x : Fin r → ℝ) :
    e.evalHom (fun i => c * x i) = c * e.evalHom x := by
  induction e with
  | var i => rfl
  | min a b iha ihb => simp only [LatticeExpr.evalHom, iha, ihb, mul_min_of_nonneg _ _ hc]
  | max a b iha ihb => simp only [LatticeExpr.evalHom, iha, ihb, mul_max_of_nonneg _ _ hc]
  | addConst a c' iha => simpa only [LatticeExpr.evalHom] using iha

theorem evalHom_lip {r : ℕ} (e : LatticeExpr r) (x y : Fin r → ℝ) (ε : ℝ)
    (h : ∀ i, |x i - y i| ≤ ε) : |e.evalHom x - e.evalHom y| ≤ ε := by
  induction e with
  | var i => exact h i
  | min a b iha ihb =>
    exact (abs_min_sub_min_le_max _ _ _ _).trans (max_le iha ihb)
  | max a b iha ihb =>
    exact (abs_max_sub_max_le_max _ _ _ _).trans (max_le iha ihb)
  | addConst a c iha => exact iha

theorem eval_close {r : ℕ} (e : LatticeExpr r) :
    ∃ K : ℝ, 0 ≤ K ∧ ∀ x : Fin r → ℝ, |e.eval x - e.evalHom x| ≤ K := by
  induction e with
  | var i => exact ⟨0, le_rfl, fun x => by simp [LatticeExpr.eval, LatticeExpr.evalHom]⟩
  | min a b iha ihb =>
    obtain ⟨Ka, hKa, ha⟩ := iha
    obtain ⟨Kb, hKb, hb⟩ := ihb
    refine ⟨Ka + Kb, add_nonneg hKa hKb, fun x => ?_⟩
    refine (abs_min_sub_min_le_max _ _ _ _).trans (max_le ?_ ?_)
    · linarith [ha x]
    · linarith [hb x]
  | max a b iha ihb =>
    obtain ⟨Ka, hKa, ha⟩ := iha
    obtain ⟨Kb, hKb, hb⟩ := ihb
    refine ⟨Ka + Kb, add_nonneg hKa hKb, fun x => ?_⟩
    refine (abs_max_sub_max_le_max _ _ _ _).trans (max_le ?_ ?_)
    · linarith [ha x]
    · linarith [hb x]
  | addConst a c iha =>
    obtain ⟨Ka, hKa, ha⟩ := iha
    refine ⟨Ka + |c|, add_nonneg hKa (abs_nonneg c), fun x => ?_⟩
    have h1 : LatticeExpr.eval (LatticeExpr.addConst a c) x - LatticeExpr.evalHom
        (LatticeExpr.addConst a c) x = (a.eval x - a.evalHom x) + c := by
      simp only [LatticeExpr.eval, LatticeExpr.evalHom]; ring
    rw [h1]
    exact (abs_add_le _ _).trans (add_le_add (ha x) le_rfl)

/-! Existence of the fair rate of a scalar of bounded defect -/

theorem avg_affine (n : ℕ) (F : List Bool → ℝ) (c : ℝ) :
    avg n (fun w => F w + c) = avg n F + c := by
  rw [avg_add, avg_const]

theorem avg_length (n : ℕ) : avg n (fun w => (w.length : ℝ)) = n := by
  rw [avg_congr n (G := fun _ => (n : ℝ)) (fun w hw => by simp [hw]), avg_const]

theorem rate_additive (U : List Bool → ℝ) (D : ℝ)
    (hD : ∀ u v : List Bool, |U (u ++ v) - U u - U v + U []| ≤ D) (N M : ℕ) :
    |avg (N + M) (fun w => U w - U []) - avg N (fun w => U w - U []) -
      avg M (fun w => U w - U [])| ≤ D := by
  set Ut : List Bool → ℝ := fun w => U w - U [] with hUt
  have hdef : ∀ u v : List Bool, |Ut (u ++ v) - Ut u - Ut v| ≤ D := by
    intro u v
    have : Ut (u ++ v) - Ut u - Ut v = U (u ++ v) - U u - U v + U [] := by
      simp only [hUt]; ring
    rw [this]
    exact hD u v
  rw [avg_append N M Ut, abs_le]
  have key : ∀ u : List Bool, |avg M (fun w => Ut (u ++ w)) - (Ut u + avg M Ut)| ≤ D := by
    intro u
    have hc : ∀ c : ℝ, avg M (fun w => Ut u + Ut w + c) = Ut u + avg M Ut + c := by
      intro c
      rw [avg_affine, avg_add, avg_const]
    rw [abs_le]
    constructor
    · have := avg_mono M (F := fun w => Ut u + Ut w + (-D)) (G := fun w => Ut (u ++ w))
        (fun w _ => by linarith [(abs_le.mp (hdef u w)).1])
      rw [hc] at this
      linarith
    · have := avg_mono M (F := fun w => Ut (u ++ w)) (G := fun w => Ut u + Ut w + D)
        (fun w _ => by linarith [(abs_le.mp (hdef u w)).2])
      rw [hc] at this
      linarith
  constructor
  · have := avg_mono N (F := fun u => Ut u + avg M Ut + (-D))
      (G := fun u => avg M (fun w => Ut (u ++ w)))
      (fun u _ => by linarith [(abs_le.mp (key u)).1])
    rw [avg_affine, avg_affine] at this
    linarith
  · have := avg_mono N (F := fun u => avg M (fun w => Ut (u ++ w)))
      (G := fun u => Ut u + avg M Ut + D)
      (fun u _ => by linarith [(abs_le.mp (key u)).2])
    rw [avg_affine, avg_affine] at this
    linarith

theorem exists_rate (U : List Bool → ℝ) (D : ℝ)
    (hD : ∀ u v : List Bool, |U (u ++ v) - U u - U v + U []| ≤ D) :
    ∃ lam : ℝ, Tendsto (fun N : ℕ => fairMean U N / N) atTop (𝓝 lam) := by
  set a : ℕ → ℝ := fun N => avg N (fun w => U w - U []) with ha
  have hD0 : 0 ≤ D := le_trans (abs_nonneg _) (hD [] [])
  have hadd : ∀ N M, |a (N + M) - a N - a M| ≤ D := rate_additive U D hD
  have hsub : Subadditive (fun N => a N + D) := by
    intro m n
    have := (abs_le.mp (hadd m n)).2
    linarith
  have ha0 : a 0 = 0 := by simp [ha, avg]
  have hlow : ∀ N : ℕ, (N : ℝ) * (a 1 - D) ≤ a N := by
    intro N
    induction N with
    | zero => simp [ha0]
    | succ N ih =>
      have := (abs_le.mp (hadd N 1)).1
      push_cast
      linarith
  have hbdd : BddBelow (Set.range fun N : ℕ => (a N + D) / N) := by
    refine ⟨min 0 (a 1 - D), ?_⟩
    rintro _ ⟨N, rfl⟩
    rcases Nat.eq_zero_or_pos N with h | h
    · subst h; simp
    · have hN : (0 : ℝ) < N := by exact_mod_cast h
      refine le_trans (min_le_right _ _) ?_
      rw [le_div_iff₀ hN]
      have := hlow N
      nlinarith
  have hlim := hsub.tendsto_lim hbdd
  refine ⟨hsub.lim, ?_⟩
  have h2 : Tendsto (fun N : ℕ => (D - U []) / (N : ℝ)) atTop (𝓝 0) :=
    tendsto_const_div_atTop_nhds_zero_nat _
  have h3 := hlim.sub h2
  rw [sub_zero] at h3
  refine h3.congr (fun N => ?_)
  rw [fairMean_eq_avg]
  have h4 := avg_sub N U (fun _ => U [])
  rw [avg_const] at h4
  simp only [ha]
  rw [h4]
  ring

/-! The second part: positive fair lattice rate -/

theorem norm_le_sum_abs {r : ℕ} (x : EuclideanSpace ℝ (Fin r)) : ‖x‖ ≤ ∑ i, |x.ofLp i| := by
  rw [EuclideanSpace.norm_eq]
  refine Real.sqrt_le_iff.mpr ⟨Finset.sum_nonneg (fun _ _ => abs_nonneg _), ?_⟩
  have := Finset.sum_sq_le_sq_sum_of_nonneg (s := Finset.univ) (f := fun i => |x.ofLp i|)
    (fun i _ => abs_nonneg _)
  simpa [Real.norm_eq_abs, sq_abs] using this

/-- The centered vector `U_i(w) - U_i(empty) - lam_i |w|`. -/
noncomputable def centered {r : ℕ} (U : Fin r → List Bool → ℝ) (lam : Fin r → ℝ)
    (w : List Bool) : EuclideanSpace ℝ (Fin r) :=
  WithLp.toLp 2 fun i => U i w - U i [] - lam i * w.length

theorem centered_apply {r : ℕ} (U : Fin r → List Bool → ℝ) (lam : Fin r → ℝ)
    (w : List Bool) (i : Fin r) :
    (centered U lam w).ofLp i = U i w - U i [] - lam i * w.length := by
  simp [centered]

theorem centered_rate {r : ℕ} (U : Fin r → List Bool → ℝ) (lam : Fin r → ℝ)
    (hlam : ∀ i : Fin r,
      Tendsto (fun N : ℕ => fairMean (U i) N / N) atTop (𝓝 (lam i))) :
    Tendsto (fun N : ℕ => (1 / (N : ℝ)) • fairMean (centered U lam) N) atTop (𝓝 0) := by
  have hcoord : ∀ i : Fin r, Tendsto
      (fun N : ℕ => ((1 / (N : ℝ)) • fairMean (centered U lam) N).ofLp i) atTop (𝓝 0) := by
    intro i
    have h1 : Tendsto (fun N : ℕ => fairMean (U i) N / N - U i [] / N - lam i) atTop
        (𝓝 (lam i - 0 - lam i)) :=
      ((hlam i).sub (tendsto_const_div_atTop_nhds_zero_nat (U i []))).sub tendsto_const_nhds
    rw [sub_zero, sub_self] at h1
    refine h1.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with N hN
    have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
    have e1 : (fairMean (centered U lam) N).ofLp i =
        fairMean (fun w => (centered U lam w).ofLp i) N := by
      simp [fairMean]
    have e2 : avg N (fun w => U i w - U i [] - lam i * w.length) =
        avg N (U i) - U i [] - lam i * N := by
      rw [avg_sub N (fun w => U i w - U i []) (fun w => lam i * w.length),
        avg_sub N (U i) (fun _ => U i []), avg_mul_left, avg_length, avg_const]
    simp only [PiLp.smul_apply, smul_eq_mul, e1]
    rw [show (fun w => (centered U lam w).ofLp i) =
        fun w => U i w - U i [] - lam i * w.length from funext (centered_apply U lam · i),
      fairMean_eq_avg N (fun w => U i w - U i [] - lam i * w.length), e2,
      fairMean_eq_avg N (U i)]
    field_simp
  have h2 : Tendsto (fun N : ℕ => WithLp.toLp 2 (fun i : Fin r =>
      ((1 / (N : ℝ)) • fairMean (centered U lam) N).ofLp i)) atTop
        (𝓝 (WithLp.toLp 2 (fun _ : Fin r => (0 : ℝ)))) :=
    ((PiLp.continuous_toLp 2 (fun _ : Fin r => ℝ)).tendsto _).comp (tendsto_pi_nhds.mpr hcoord)
  have h3 : (WithLp.toLp 2 (fun _ : Fin r => (0 : ℝ)) : EuclideanSpace ℝ (Fin r)) = 0 := rfl
  rw [h3] at h2
  exact h2

/-- The second part of the claim. -/
theorem positive_rate_claim : positiveLatticeRate := by
  intro r U Phi hBD hproper
  choose Dd hDd using hBD
  choose lam hlam using fun i => exists_rate (U i) (Dd i) (hDd i)
  refine ⟨lam, hlam, ?_⟩
  have hV0 : centered U lam [] = 0 := by
    ext i
    simp [centered_apply]
  have hD : ∀ u v : List Bool, ‖centered U lam (u ++ v) - centered U lam u -
      centered U lam v‖ ≤ ∑ i, Dd i := by
    intro u v
    refine (norm_le_sum_abs _).trans (Finset.sum_le_sum fun i _ => ?_)
    have : (centered U lam (u ++ v) - centered U lam u - centered U lam v).ofLp i =
        U i (u ++ v) - U i u - U i v + U i [] := by
      simp only [PiLp.sub_apply, centered_apply, List.length_append]
      push_cast
      ring
    rw [this]
    exact hDd i u v
  obtain ⟨f, hf⟩ := bounded_word_claim r (centered U lam) hV0 ⟨_, hD⟩
    (centered_rate U lam hlam)
  obtain ⟨C, hC⟩ := isBounded_iff_forall_norm_le.mp hf
  set Z : ℝ := C + ∑ j, |U j []| with hZ
  have hbd : ∀ (n : ℕ) (i : Fin r), |U i (prefixWord f n) - n * lam i| ≤ Z := by
    intro n i
    have h1 : ‖centered U lam (prefixWord f n)‖ ≤ C := hC _ ⟨n, rfl⟩
    have h2 : |(centered U lam (prefixWord f n)).ofLp i| ≤ C := by
      have := PiLp.norm_apply_le (centered U lam (prefixWord f n)) i
      rw [Real.norm_eq_abs] at this
      linarith
    have h3 : |U i []| ≤ ∑ j, |U j []| :=
      Finset.single_le_sum (f := fun j => |U j []|) (fun _ _ => abs_nonneg _)
        (Finset.mem_univ i)
    have h4 : U i (prefixWord f n) - n * lam i =
        (centered U lam (prefixWord f n)).ofLp i + U i [] := by
      rw [centered_apply, prefixWord, List.length_ofFn]
      ring
    rw [h4]
    exact (abs_add_le _ _).trans (by linarith)
  obtain ⟨K, hK0, hK⟩ := eval_close Phi
  by_contra hH
  replace hH := not_lt.mp hH
  obtain ⟨L, hL⟩ := hproper (Z + K + 1)
  have hw : (prefixWord f L).length = L := by simp [prefixWord]
  have h1 := hL _ hw.ge
  have h2 := evalHom_lip Phi (fun i => U i (prefixWord f L)) (fun i => (L : ℝ) * lam i) Z
    (fun i => hbd L i)
  have h3 := evalHom_smul Phi (L : ℝ) (Nat.cast_nonneg L) lam
  have h4 := hK (fun i => U i (prefixWord f L))
  have h5 : (L : ℝ) * Phi.evalHom lam ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (Nat.cast_nonneg L) hH
  rw [h3] at h2
  have := (abs_le.mp h2).2
  have := (abs_le.mp h4).2
  linarith

/-- The claim. -/
theorem claim : statement := ⟨bounded_word_claim, positive_rate_claim⟩

end Collatz.L5340
