/-
Collatz/ModelsComputation/L13280_QuadraticSourceFullSpark/Proof.lean
-- proof of claim L13280.

Wiki claim: wiki/theory/models_computation/L13280_quadratic_source_full_spark
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Exact valuations: `h_k = 2^(38k+E_k) N_k / (5 * 3^(30k+E_k+15))` with
  `N_k` odd, so `v2(h_k) = 38k + E_k` (`sourceCoeff_val`) and the entry
  valuation follows (`entry_val`).
* Strict swap: the entry valuation `f(a,b)` is strictly anti-Monge on
  increasing rows and columns (`f_swap_lt`), so the reversing assignment
  is the unique minimiser over permutations (`termVal_rev_lt`).
* Ultrametric dominance: a sum with one strictly-smallest-valuation term
  is nonzero with that valuation (`val_add_sum`), applied to the
  permutation expansion of the determinant (`minor_det_val`).
* Pivot: the reversing terms of the identity block sum to the displayed
  valuation (`pivot_val`); other increasing column sets dominate
  entrywise with a strict step (`other_minor_val`).
* Integrality: Cramer's rule, with columns sorted by `Tuple.sort`
  (`pivot_cramer`).
-/
import Collatz.ModelsComputation.L13280_QuadraticSourceFullSpark.Statement

namespace Collatz.L13280

/-! ### Exact valuations of the source coefficients -/

lemma tapeSum_succ (ε : ℕ → Bool) (k : ℕ) :
    tapeSum ε (k + 1) = tapeSum ε k + if ε (k + 1) then 1 else 0 := by
  unfold tapeSum
  rw [Finset.sum_range_succ _ (k + 1)]

lemma tapeSum_step (ε : ℕ → Bool) (x d : ℕ) :
    tapeSum ε x ≤ tapeSum ε (x + d) ∧ tapeSum ε (x + d) ≤ tapeSum ε x + d := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [← add_assoc, tapeSum_succ]
    split_ifs <;> omega

lemma odd_val_zero {m : ℤ} (hm : Odd m) : padicValRat 2 (m : ℚ) = 0 := by
  have hm' : ¬ (2 : ℤ) ∣ m := by
    intro h
    exact (Int.not_even_iff_odd.mpr hm) (even_iff_two_dvd.mpr h)
  rw [padicValRat.of_int, padicValInt.eq_zero_of_not_dvd (by exact_mod_cast hm')]
  simp

lemma val_two : padicValRat 2 (2 : ℚ) = 1 := by
  simpa using padicValRat.self (p := 2) (by norm_num)

lemma source_algebra (a b : ℚ) (_ha : a ≠ 0) (hb : b ≠ 0) (E k : ℕ) :
    (a / b) ^ E * (-51 / 5 * (a ^ 38 / b ^ 27) ^ k +
        7 * a ^ 28 / (5 * b ^ 15) * (a ^ 43 / b ^ 30) ^ k) =
      a ^ (38 * k + E) * (-51 * b ^ (3 * k + 15) + 7 * a ^ (5 * k + 28)) /
        (5 * b ^ (30 * k + E + 15)) := by
  simp only [div_pow]
  field_simp
  ring

lemma sourceCoeff_eq (ε : ℕ → Bool) (k : ℕ) :
    sourceCoeff ε k = (2 : ℚ) ^ (38 * k + tapeSum ε k) *
      ((-51 * 3 ^ (3 * k + 15) + 7 * 2 ^ (5 * k + 28) : ℤ) : ℚ) /
        (5 * 3 ^ (30 * k + tapeSum ε k + 15)) := by
  have hz1 : z1 = 2 ^ 43 / 3 ^ 30 := by unfold z1 z0; norm_num
  have hc1 : c1 = 7 * 2 ^ 28 / (5 * 3 ^ 15) := by unfold c1; norm_num
  have h := source_algebra 2 3 (by norm_num) (by norm_num) (tapeSum ε k) k
  unfold sourceCoeff rr c0
  rw [hz1, hc1]
  unfold z0
  rw [h]
  push_cast
  ring

lemma numer_odd (k : ℕ) : Odd (-51 * 3 ^ (3 * k + 15) + 7 * 2 ^ (5 * k + 28) : ℤ) := by
  have h1 : Odd (51 * 3 ^ (3 * k + 15) : ℤ) := Odd.mul (⟨25, by norm_num⟩ : Odd (51 : ℤ)) (Odd.pow (⟨1, by norm_num⟩ : Odd (3 : ℤ)))
  have h2 : Even (7 * 2 ^ (5 * k + 28) : ℤ) := by
    refine Even.mul_left ?_ _
    exact (Nat.even_pow.mpr ⟨even_two, by omega⟩ : Even (2 ^ (5 * k + 28) : ℕ)) |>.natCast
  have : (-51 * 3 ^ (3 * k + 15) : ℤ) = -(51 * 3 ^ (3 * k + 15)) := by ring
  rw [this]
  exact h1.neg.add_even h2

lemma sourceCoeff_val (ε : ℕ → Bool) (k : ℕ) :
    sourceCoeff ε k ≠ 0 ∧
      padicValRat 2 (sourceCoeff ε k) = ((38 * k + tapeSum ε k : ℕ) : ℤ) := by
  have hN := numer_odd k
  have hN0 : ((-51 * 3 ^ (3 * k + 15) + 7 * 2 ^ (5 * k + 28) : ℤ) : ℚ) ≠ 0 := by
    intro h
    have : (-51 * 3 ^ (3 * k + 15) + 7 * 2 ^ (5 * k + 28) : ℤ) = 0 := by exact_mod_cast h
    rw [this] at hN
    exact (Int.not_even_iff_odd.mpr hN) (by simp)
  have h5 : Odd (5 * 3 ^ (30 * k + tapeSum ε k + 15) : ℤ) :=
    Odd.mul (⟨2, by norm_num⟩ : Odd (5 : ℤ)) (Odd.pow (⟨1, by norm_num⟩ : Odd (3 : ℤ)))
  have h50 : ((5 * 3 ^ (30 * k + tapeSum ε k + 15) : ℤ) : ℚ) ≠ 0 := by
    push_cast; positivity
  have h2 : (2 : ℚ) ^ (38 * k + tapeSum ε k) ≠ 0 := by positivity
  rw [sourceCoeff_eq]
  have e : ((5 * 3 ^ (30 * k + tapeSum ε k + 15) : ℤ) : ℚ) =
      5 * 3 ^ (30 * k + tapeSum ε k + 15) := by push_cast; ring
  rw [← e]
  refine ⟨div_ne_zero (mul_ne_zero h2 hN0) h50, ?_⟩
  rw [padicValRat.div (mul_ne_zero h2 hN0) h50, padicValRat.mul h2 hN0,
    padicValRat.pow, odd_val_zero hN, odd_val_zero h5, val_two]
  simp

lemma qq_pow_val (m : ℕ) :
    (qq ^ m : ℚ) ≠ 0 ∧ padicValRat 2 (qq ^ m) = ((10 * m : ℕ) : ℤ) := by
  have h3 : Odd ((3 : ℤ) ^ 8) := Odd.pow (⟨1, by norm_num⟩ : Odd (3 : ℤ))
  have h30 : ((3 ^ 8 : ℤ) : ℚ) ≠ 0 := by push_cast; positivity
  have hq0 : qq ≠ 0 := by unfold qq; positivity
  refine ⟨pow_ne_zero _ hq0, ?_⟩
  rw [padicValRat.pow]
  have : padicValRat 2 qq = 10 := by
    unfold qq
    have e : ((2 : ℚ) ^ 10 / 3 ^ 8) = (2 : ℚ) ^ 10 / ((3 ^ 8 : ℤ) : ℚ) := by push_cast; ring
    rw [e, padicValRat.div (by positivity) h30, padicValRat.pow, odd_val_zero h3,
      val_two]
    simp
  rw [this]
  push_cast
  ring

lemma entry_val (ε : ℕ → Bool) (J t j : ℕ) :
    entry ε J t j ≠ 0 ∧
      padicValRat 2 (entry ε J t j) =
        10 * (t * j : ℕ) + 38 * (J + t + j : ℕ) + tapeSum ε (J + t + j) := by
  obtain ⟨hq0, hq⟩ := qq_pow_val (t * j)
  obtain ⟨hs0, hs⟩ := sourceCoeff_val ε (J + t + j)
  unfold entry
  refine ⟨mul_ne_zero hq0 hs0, ?_⟩
  rw [padicValRat.mul hq0 hs0, hq, hs]
  push_cast
  ring

/-! ### Ultrametric dominance -/

lemma val_add_sum {ι : Type} (s : Finset ι) (x : ℚ) (F : ι → ℚ) (hx : x ≠ 0)
    (hF : ∀ i ∈ s, F i = 0 ∨ padicValRat 2 x < padicValRat 2 (F i)) :
    x + ∑ i ∈ s, F i ≠ 0 ∧ padicValRat 2 (x + ∑ i ∈ s, F i) = padicValRat 2 x := by
  have hpos : 0 < padicNorm 2 x := by
    rcases (padicNorm.nonneg x).lt_or_eq with h | h
    · exact h
    · exact absurd ((padicNorm.zero_of_padicNorm_eq_zero h.symm)) hx
  have hlt : padicNorm 2 (∑ i ∈ s, F i) < padicNorm 2 x := by
    refine padicNorm.sum_lt' (fun i hi => ?_) hpos
    by_cases h0 : F i = 0
    · rw [h0]; simpa using hpos
    · have h := (hF i hi).resolve_left h0
      have hFi := h0
      rw [padicNorm.eq_zpow_of_nonzero hx, padicNorm.eq_zpow_of_nonzero hFi]
      exact zpow_lt_zpow_right₀ (by norm_num) (by omega)
  have hmax := padicNorm.add_eq_max_of_ne (p := 2) (ne_of_gt hlt)
  rw [max_eq_left hlt.le] at hmax
  have hne : x + ∑ i ∈ s, F i ≠ 0 := by
    intro h0
    rw [h0] at hmax
    simp at hmax
    rw [← hmax] at hpos
    exact lt_irrefl _ hpos
  refine ⟨hne, ?_⟩
  rw [padicNorm.eq_zpow_of_nonzero hne, padicNorm.eq_zpow_of_nonzero hx] at hmax
  have := (zpow_right_injective₀ (by norm_num : (0 : ℚ) < ((2 : ℕ) : ℚ)) (by norm_num)) hmax
  omega

/-! ### The strict swap -/

/-- The valuation of the entry `A_(t,j)`. -/
def fv (ε : ℕ → Bool) (J t j : ℕ) : ℤ :=
  10 * (t * j : ℕ) + 38 * (J + t + j : ℕ) + tapeSum ε (J + t + j)

lemma termVal_eq (ε : ℕ → Bool) (J : ℕ) {k : ℕ} (t j : Fin k → ℕ)
    (σ : Equiv.Perm (Fin k)) :
    termVal ε J t j σ = ∑ i, fv ε J (t i) (j (σ i)) := by
  unfold termVal
  refine Finset.sum_congr rfl fun i _ => ?_
  exact (entry_val ε J _ _).2

lemma fv_swap_lt (ε : ℕ → Bool) (J : ℕ) {t t' j j' : ℕ} (ht : t < t') (hj : j < j') :
    fv ε J t j' + fv ε J t' j < fv ε J t j + fv ε J t' j' := by
  obtain ⟨u, rfl⟩ : ∃ u, t' = t + (u + 1) := ⟨t' - t - 1, by omega⟩
  obtain ⟨v, rfl⟩ : ∃ v, j' = j + (v + 1) := ⟨j' - j - 1, by omega⟩
  unfold fv
  have hP : J + t + (j + (v + 1)) = (J + t + j) + (v + 1) := by ring
  have hS : J + (t + (u + 1)) + j = (J + t + j) + (u + 1) := by ring
  have hQ : J + (t + (u + 1)) + (j + (v + 1)) = (J + t + j) + (u + 1) + (v + 1) := by ring
  rw [hP, hS, hQ]
  have h1 := tapeSum_step ε (J + t + j) (v + 1)
  have h2 := tapeSum_step ε (J + t + j) (u + 1)
  have h3 := tapeSum_step ε ((J + t + j) + (u + 1)) (v + 1)
  have h4 := tapeSum_step ε ((J + t + j) + (v + 1)) (u + 1)
  have hc : (J + t + j) + (v + 1) + (u + 1) = (J + t + j) + (u + 1) + (v + 1) := by ring
  rw [hc] at h4
  push_cast
  have huv : (0 : ℤ) ≤ (u : ℤ) * v := by positivity
  nlinarith [h1, h2, h3, h4]

/-- A bijection that is antitone is the reversal. -/
lemma perm_antitone_eq_rev {k : ℕ} (σ : Equiv.Perm (Fin k)) (h : Antitone σ) :
    σ = Fin.revPerm := by
  have hm : Monotone (fun i => Fin.rev (σ i)) := fun a b hab =>
    Fin.rev_le_rev.mpr (h hab)
  have hs : StrictMono (fun i => Fin.rev (σ i)) :=
    hm.strictMono_of_injective (fun a b hab => σ.injective (Fin.rev_injective hab))
  have hid : (fun i => Fin.rev (σ i)) = id := by
    exact hs.eq_id
  refine Equiv.ext fun i => ?_
  have := congrFun hid i
  simp only [id_eq] at this
  show σ i = Fin.rev i
  have h2 := congrArg Fin.rev this
  rwa [Fin.rev_rev] at h2

lemma sum_swap_diff {k : ℕ} (H K : Fin k → ℤ) (a a' : Fin k) (haa : a ≠ a')
    (hrest : ∀ i, i ≠ a → i ≠ a' → H i = K i) :
    ∑ i, H i - ∑ i, K i = (H a + H a') - (K a + K a') := by
  have key : ∀ G : Fin k → ℤ, ∑ i, G i = G a + G a' + ∑ i ∈ (Finset.univ.erase a).erase a', G i := by
    intro G
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ a),
      ← Finset.add_sum_erase _ _ (Finset.mem_erase.mpr ⟨haa.symm, Finset.mem_univ a'⟩)]
    ring
  rw [key H, key K]
  have : ∑ i ∈ (Finset.univ.erase a).erase a', H i = ∑ i ∈ (Finset.univ.erase a).erase a', K i := by
    refine Finset.sum_congr rfl fun i hi => ?_
    simp only [Finset.mem_erase, Finset.mem_univ, and_true] at hi
    exact hrest i hi.2 hi.1
  rw [this]
  ring

lemma exists_better {k : ℕ} (F : Fin k → Fin k → ℤ)
    (hF : ∀ a a' b b' : Fin k, a < a' → b < b' → F a b' + F a' b < F a b + F a' b')
    (σ : Equiv.Perm (Fin k)) (hσ : σ ≠ Fin.revPerm) :
    ∃ σ' : Equiv.Perm (Fin k), ∑ i, F i (σ' i) < ∑ i, F i (σ i) := by
  have hna : ¬ Antitone σ := fun h => hσ (perm_antitone_eq_rev σ h)
  simp only [Antitone, not_forall, not_le] at hna
  obtain ⟨a, a', haa, hlt⟩ := hna
  have hlt' : a < a' := by
    refine lt_of_le_of_ne haa ?_
    rintro rfl
    exact lt_irrefl _ hlt
  refine ⟨σ * Equiv.swap a a', ?_⟩
  have hd := sum_swap_diff (fun i => F i ((σ * Equiv.swap a a') i)) (fun i => F i (σ i)) a a'
    hlt'.ne (fun i h1 h2 => by simp [Equiv.swap_apply_of_ne_of_ne h1 h2])
  simp only [Equiv.Perm.coe_mul, Function.comp_apply, Equiv.swap_apply_left,
    Equiv.swap_apply_right] at hd
  have := hF a a' (σ a) (σ a') hlt' hlt
  simp only [Equiv.Perm.coe_mul, Function.comp_apply]
  omega

lemma rev_lt_of_swap {k : ℕ} (F : Fin k → Fin k → ℤ)
    (hF : ∀ a a' b b' : Fin k, a < a' → b < b' → F a b' + F a' b < F a b + F a' b')
    (σ : Equiv.Perm (Fin k)) (hσ : σ ≠ Fin.revPerm) :
    ∑ i, F i (Fin.revPerm i) < ∑ i, F i (σ i) := by
  have hne : (Finset.univ : Finset (Equiv.Perm (Fin k))).Nonempty := Finset.univ_nonempty
  obtain ⟨m, -, hm⟩ := Finset.exists_min_image Finset.univ (fun σ : Equiv.Perm (Fin k) => ∑ i, F i (σ i)) hne
  have hmrev : m = Fin.revPerm := by
    by_contra hmr
    obtain ⟨σ', hσ'⟩ := exists_better F hF m hmr
    exact absurd (hm σ' (Finset.mem_univ _)) (not_le.mpr hσ')
  obtain ⟨σ', hσ'⟩ := exists_better F hF σ hσ
  have := hm σ' (Finset.mem_univ _)
  rw [hmrev] at this
  omega

/-! ### Minors -/

lemma val_prod {ι : Type} (s : Finset ι) (F : ι → ℚ) (h : ∀ i ∈ s, F i ≠ 0) :
    (∏ i ∈ s, F i) ≠ 0 ∧ padicValRat 2 (∏ i ∈ s, F i) = ∑ i ∈ s, padicValRat 2 (F i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    have h1 : F a ≠ 0 := h a (Finset.mem_insert_self _ _)
    obtain ⟨h2, h3⟩ := ih (fun i hi => h i (Finset.mem_insert_of_mem hi))
    rw [Finset.prod_insert ha, Finset.sum_insert ha]
    exact ⟨mul_ne_zero h1 h2, by rw [padicValRat.mul h1 h2, h3]⟩

lemma minor_det_expand (ε : ℕ → Bool) (J : ℕ) {k : ℕ} (t j : Fin k → ℕ) :
    (minor ε J t j).det =
      ∑ σ : Equiv.Perm (Fin k), (((Equiv.Perm.sign σ : ℤˣ) : ℤ) : ℚ) *
        ∏ i, entry ε J (t i) (j (σ i)) := by
  rw [← Matrix.det_transpose, Matrix.det_apply']
  rfl

lemma term_val (ε : ℕ → Bool) (J : ℕ) {k : ℕ} (t j : Fin k → ℕ) (σ : Equiv.Perm (Fin k)) :
    (((Equiv.Perm.sign σ : ℤˣ) : ℤ) : ℚ) * ∏ i, entry ε J (t i) (j (σ i)) ≠ 0 ∧
      padicValRat 2 ((((Equiv.Perm.sign σ : ℤˣ) : ℤ) : ℚ) *
        ∏ i, entry ε J (t i) (j (σ i))) = termVal ε J t j σ := by
  obtain ⟨hp0, hp⟩ := val_prod Finset.univ (fun i => entry ε J (t i) (j (σ i)))
    (fun i _ => (entry_val ε J _ _).1)
  have hs : (((Equiv.Perm.sign σ : ℤˣ) : ℤ) : ℚ) ≠ 0 := by
    rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> rw [h] <;> simp
  have hs1 : padicValRat 2 (((Equiv.Perm.sign σ : ℤˣ) : ℤ) : ℚ) = 0 := by
    rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> rw [h] <;> simp
  refine ⟨mul_ne_zero hs hp0, ?_⟩
  rw [padicValRat.mul hs hp0, hs1, hp]
  simp [termVal]

lemma minor_det_val (ε : ℕ → Bool) (J : ℕ) {k : ℕ} (t j : Fin k → ℕ)
    (ht : StrictMono t) (hj : StrictMono j) :
    (∀ σ : Equiv.Perm (Fin k), σ ≠ Fin.revPerm →
      termVal ε J t j Fin.revPerm < termVal ε J t j σ) ∧
    (minor ε J t j).det ≠ 0 ∧
    padicValRat 2 (minor ε J t j).det = termVal ε J t j Fin.revPerm := by
  have hlt : ∀ σ : Equiv.Perm (Fin k), σ ≠ Fin.revPerm →
      termVal ε J t j Fin.revPerm < termVal ε J t j σ := by
    intro σ hσ
    rw [termVal_eq, termVal_eq]
    refine rev_lt_of_swap (fun a b => fv ε J (t a) (j b)) ?_ σ hσ
    intro a a' b b' hab hbb
    exact fv_swap_lt ε J (ht hab) (hj hbb)
  refine ⟨hlt, ?_⟩
  rw [minor_det_expand,
    ← Finset.add_sum_erase _ _ (Finset.mem_univ (Fin.revPerm : Equiv.Perm (Fin k)))]
  obtain ⟨hx, hxv⟩ := term_val ε J t j (Fin.revPerm : Equiv.Perm (Fin k))
  have := val_add_sum (Finset.univ.erase (Fin.revPerm : Equiv.Perm (Fin k))) _
    (fun σ => (((Equiv.Perm.sign σ : ℤˣ) : ℤ) : ℚ) * ∏ i, entry ε J (t i) (j (σ i))) hx
    (fun σ hσ => Or.inr (by
      rw [hxv, (term_val ε J t j σ).2]
      exact hlt σ (Finset.ne_of_mem_erase hσ)))
  exact ⟨this.1, this.2.trans hxv⟩

/-! ### The binary pivot -/

lemma sum_mul_rev (n : ℕ) :
    6 * ∑ i ∈ Finset.range n, i * (n - 1 - i) = n * (n - 1) * (n - 2) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h1 : ∑ i ∈ Finset.range (n + 1), i * (n + 1 - 1 - i) =
        ∑ i ∈ Finset.range n, i * (n - 1 - i) + ∑ i ∈ Finset.range n, i := by
      rw [Finset.sum_range_succ]
      simp only [Nat.add_sub_cancel, Nat.sub_self, mul_zero, add_zero]
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i hi => ?_
      have := Finset.mem_range.mp hi
      obtain ⟨m, hm⟩ : ∃ m, n - i = m + 1 := ⟨n - i - 1, by omega⟩
      have e : n - 1 - i = m := by omega
      rw [hm, e]
      ring
    have h2 := Finset.sum_range_id_mul_two n
    rw [h1, mul_add, ih]
    rcases n with _ | _ | m
    · simp
    · simp
    · simp only [Nat.add_sub_cancel] at h2 ⊢
      rw [show m + 1 + 1 - 2 = m by omega, show m + 1 + 1 + 1 - 2 = m + 1 by omega]
      have h3 : 6 * ∑ i ∈ Finset.range (m + 1 + 1), i = 3 * ((m + 1 + 1) * (m + 1)) := by
        omega
      rw [h3]
      ring

lemma fv_mono (ε : ℕ → Bool) (J t : ℕ) {b b' : ℕ} (h : b ≤ b') :
    fv ε J t b ≤ fv ε J t b' := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
  have := (tapeSum_step ε (J + t + b) d).1
  have e : J + t + (b + d) = J + t + b + d := by ring
  unfold fv
  rw [e]
  push_cast
  have : (0 : ℤ) ≤ (t : ℤ) * d := by positivity
  nlinarith

lemma fv_lt (ε : ℕ → Bool) (J t : ℕ) {b b' : ℕ} (h : b < b') :
    fv ε J t b < fv ε J t b' := by
  obtain ⟨d, rfl⟩ : ∃ d, b' = b + (d + 1) := ⟨b' - b - 1, by omega⟩
  have := (tapeSum_step ε (J + t + b) (d + 1)).1
  have e : J + t + (b + (d + 1)) = J + t + b + (d + 1) := by ring
  unfold fv
  rw [e]
  push_cast
  have : (0 : ℤ) ≤ (t : ℤ) * (d + 1) := by positivity
  nlinarith

lemma strictMono_ge {n : ℕ} (j : Fin n → ℕ) (hj : StrictMono j) :
    ∀ b : Fin n, (b : ℕ) ≤ j b := by
  intro b
  obtain ⟨m, hm⟩ : ∃ m, (b : ℕ) = m := ⟨b, rfl⟩
  induction m generalizing b with
  | zero => omega
  | succ m ih =>
    have hb : m < n := by omega
    have h1 := ih ⟨m, hb⟩ rfl
    have h2 : j ⟨m, hb⟩ < j b := hj (by simp [Fin.lt_def]; omega)
    simp only at h1
    omega

lemma pivot_termVal (ε : ℕ → Bool) (J n : ℕ) :
    termVal ε J (fun i : Fin n => (i : ℕ)) (fun i : Fin n => (i : ℕ)) Fin.revPerm =
      10 * (n * (n - 1) * (n - 2) / 6 : ℕ) + 38 * (n * (J + n - 1) : ℕ) +
        n * tapeSum ε (J + n - 1) := by
  rw [termVal_eq]
  have hs : ∀ i : Fin n, fv ε J (i : ℕ) ((Fin.revPerm i : Fin n) : ℕ) =
      10 * ((i : ℕ) * (n - 1 - i) : ℕ) + 38 * (J + n - 1 : ℕ) + tapeSum ε (J + n - 1) := by
    intro i
    have hi := i.isLt
    have e1 : ((Fin.revPerm i : Fin n) : ℕ) = n - 1 - i := by
      show ((Fin.rev i : Fin n) : ℕ) = _
      rw [Fin.val_rev]; omega
    have e2 : J + (i : ℕ) + (n - 1 - i) = J + n - 1 := by omega
    unfold fv
    rw [e1, e2]
  rw [Finset.sum_congr rfl (fun i _ => hs i)]
  simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul, ← Finset.mul_sum]
  have h6 := sum_mul_rev n
  have hS : ∑ i : Fin n, ((i : ℕ) * (n - 1 - i) : ℕ) = n * (n - 1) * (n - 2) / 6 := by
    rw [Fin.sum_univ_eq_sum_range (fun i => i * (n - 1 - i)) n]
    omega
  rw [← Nat.cast_sum, hS]
  push_cast
  ring

lemma pivot_val (ε : ℕ → Bool) (J n : ℕ) :
    padicValRat 2 (minor ε J (fun i : Fin n => (i : ℕ)) (fun i : Fin n => (i : ℕ))).det =
      10 * (n * (n - 1) * (n - 2) / 6 : ℕ) + 38 * (n * (J + n - 1) : ℕ) +
        n * tapeSum ε (J + n - 1) := by
  rw [(minor_det_val ε J _ _ (fun a b h => h) (fun a b h => h)).2.2, pivot_termVal ε J n]

lemma other_minor_val (ε : ℕ → Bool) (J n : ℕ) (j : Fin n → ℕ)
    (hj : StrictMono j) :
    (minor ε J (fun i : Fin n => (i : ℕ)) j).det ≠ 0 ∧
      (j = (fun i : Fin n => (i : ℕ)) →
        padicValRat 2 (minor ε J (fun i : Fin n => (i : ℕ)) j).det =
          padicValRat 2 (minor ε J (fun i : Fin n => (i : ℕ)) (fun i : Fin n => (i : ℕ))).det) ∧
      (j ≠ (fun i : Fin n => (i : ℕ)) →
        padicValRat 2 (minor ε J (fun i : Fin n => (i : ℕ)) (fun i : Fin n => (i : ℕ))).det <
          padicValRat 2 (minor ε J (fun i : Fin n => (i : ℕ)) j).det) := by
  obtain ⟨-, hne, hv⟩ := minor_det_val ε J (fun i : Fin n => (i : ℕ)) j (fun a b h => h) hj
  obtain ⟨-, -, hv0⟩ := minor_det_val ε J (fun i : Fin n => (i : ℕ)) (fun i : Fin n => (i : ℕ))
    (fun a b h => h) (fun a b h => h)
  refine ⟨hne, ?_, ?_⟩
  · intro h
    subst h
    rfl
  · intro hne'
    rw [hv0, hv, termVal_eq, termVal_eq]
    have hge := strictMono_ge j hj
    have hex : ∃ b : Fin n, (b : ℕ) ≠ j b := by
      by_contra hall
      exact hne' (funext fun b => (by_contra fun h => hall ⟨b, h⟩ : (b : ℕ) = j b).symm)
    obtain ⟨b0, hb0⟩ := hex
    refine Finset.sum_lt_sum (fun i _ => fv_mono ε J _ (hge _)) ⟨Fin.revPerm.symm b0, Finset.mem_univ _, ?_⟩
    simp only [Equiv.apply_symm_apply]
    exact fv_lt ε J _ (lt_of_le_of_ne (hge b0) hb0)

/-! ### Integrality of the Cramer basis -/

lemma norm_le_of_val {x y : ℚ} (hx : x ≠ 0) (hy : y ≠ 0)
    (h : padicValRat 2 y ≤ padicValRat 2 x) : padicNorm 2 x ≤ padicNorm 2 y := by
  rw [padicNorm.eq_zpow_of_nonzero hx, padicNorm.eq_zpow_of_nonzero hy]
  exact zpow_le_zpow_right₀ (by norm_num) (by omega)

lemma minor_ge (ε : ℕ → Bool) (J n : ℕ) (j : Fin n → ℕ) (hj : StrictMono j) :
    (minor ε J (fun i : Fin n => (i : ℕ)) j).det ≠ 0 ∧
      padicValRat 2 (minor ε J (fun i : Fin n => (i : ℕ)) (fun i : Fin n => (i : ℕ))).det ≤
        padicValRat 2 (minor ε J (fun i : Fin n => (i : ℕ)) j).det := by
  obtain ⟨h0, h1, h2⟩ := other_minor_val ε J n j hj
  refine ⟨h0, ?_⟩
  by_cases h : j = (fun i : Fin n => (i : ℕ))
  · exact (h1 h).symm.le
  · exact (h2 h).le

lemma norm_sign_mul {n : ℕ} (τ : Equiv.Perm (Fin n)) (x : ℚ) :
    padicNorm 2 ((((Equiv.Perm.sign τ : ℤˣ) : ℤ) : ℚ) * x) = padicNorm 2 x := by
  rcases Int.units_eq_one_or (Equiv.Perm.sign τ) with h | h <;> rw [h] <;> simp

lemma updateCol_det_norm (ε : ℕ → Bool) (J n : ℕ) (j : ℕ) (i : Fin n) :
    padicNorm 2 ((Matrix.updateCol (minor ε J (fun i : Fin n => (i : ℕ))
        (fun i : Fin n => (i : ℕ))) i (fun a : Fin n => entry ε J a j)).det) ≤
      padicNorm 2 (minor ε J (fun i : Fin n => (i : ℕ)) (fun i : Fin n => (i : ℕ))).det := by
  set cj : Fin n → ℕ := fun b => if b = i then j else (b : ℕ) with hcj
  have hM : Matrix.updateCol (minor ε J (fun i : Fin n => (i : ℕ))
      (fun i : Fin n => (i : ℕ))) i (fun a : Fin n => entry ε J a j) =
        minor ε J (fun i : Fin n => (i : ℕ)) cj := by
    ext a b
    by_cases hb : b = i
    · subst hb; simp [minor, hcj]
    · simp [minor, hcj, hb]
  rw [hM]
  by_cases hinj : Function.Injective cj
  · set τ := Tuple.sort cj with hτ
    have hmono : Monotone (cj ∘ τ) := Tuple.monotone_sort cj
    have hsm : StrictMono (cj ∘ τ) :=
      hmono.strictMono_of_injective (hinj.comp τ.injective)
    obtain ⟨h0, hle⟩ := minor_ge ε J n (cj ∘ τ) hsm
    have hdet := Matrix.det_permute' τ (minor ε J (fun i : Fin n => (i : ℕ)) cj)
    have hsub : (minor ε J (fun i : Fin n => (i : ℕ)) cj).submatrix id τ =
        minor ε J (fun i : Fin n => (i : ℕ)) (cj ∘ τ) := rfl
    have hB0 := (minor_det_val ε J (fun i : Fin n => (i : ℕ)) (fun i : Fin n => (i : ℕ))
      (fun a b h => h) (fun a b h => h)).2.1
    rw [hsub] at hdet
    have h1 := norm_le_of_val h0 hB0 hle
    rw [hdet, norm_sign_mul] at h1
    exact h1
  · have : (minor ε J (fun i : Fin n => (i : ℕ)) cj).det = 0 := by
      unfold Function.Injective at hinj
      push Not at hinj
      obtain ⟨b, b', hbb, hne⟩ := hinj
      exact Matrix.det_zero_of_column_eq hne (fun a => by simp [minor, hbb])
    rw [this, padicNorm.zero]
    exact padicNorm.nonneg _

lemma pivot_cramer (ε : ℕ → Bool) (J n : ℕ) (j : ℕ) (i : Fin n) :
    padicNorm 2 (((minor ε J (fun i : Fin n => (i : ℕ))
        (fun i : Fin n => (i : ℕ)))⁻¹.mulVec (fun a : Fin n => entry ε J a j)) i) ≤ 1 := by
  set B := minor ε J (fun i : Fin n => (i : ℕ)) (fun i : Fin n => (i : ℕ)) with hB
  have hB0 : B.det ≠ 0 := (minor_det_val ε J (fun i : Fin n => (i : ℕ))
    (fun i : Fin n => (i : ℕ)) (fun a b h => h) (fun a b h => h)).2.1
  have e : (B⁻¹.mulVec (fun a : Fin n => entry ε J a j)) i =
      (Matrix.updateCol B i (fun a : Fin n => entry ε J a j)).det / B.det := by
    rw [Matrix.inv_def, Ring.inverse_eq_inv', Matrix.smul_mulVec, ← Matrix.cramer_eq_adjugate_mulVec,
      Pi.smul_apply, Matrix.cramer_apply, smul_eq_mul]
    ring
  rw [e, padicNorm.div]
  have h := updateCol_det_norm ε J n j i
  have hpos : 0 < padicNorm 2 B.det := by
    rcases (padicNorm.nonneg B.det).lt_or_eq with h | h
    · exact h
    · exact absurd ((padicNorm.zero_of_padicNorm_eq_zero h.symm)) hB0
  rw [div_le_one hpos]
  exact h

/-! ### The claim -/

theorem claim : statement := by
  intro ε J
  refine ⟨fun t j => entry_val ε J t j, ?_, ?_⟩
  · intro k t j _ ht hj
    exact minor_det_val ε J t j ht hj
  · intro n _
    refine ⟨pivot_val ε J n, ?_, fun j i => pivot_cramer ε J n j i⟩
    intro j hj hne
    obtain ⟨h0, -, h2⟩ := other_minor_val ε J n j hj
    exact ⟨h0, h2 hne⟩

end Collatz.L13280
