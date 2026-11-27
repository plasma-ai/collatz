/-
Collatz/ModelsComputation/L5272_RestrictedSiblingRoots/Proof.lean -- proof of
claim L5272.

Wiki claim: wiki/theory/models_computation/source_elimination/L5272_restricted_sibling_roots
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Arithmetic of `kappa`: `kappa (3^v * m) = 2^v * m` for `3 ∤ m`, hence
  `kappa a = 2^i * w ↔ a = 3^i * w` for odd `a`, `w` with `3 ∤ w`
  (`kappa_eq_iff`), and `kappa (2 * a) = 2 * kappa a`.
* Preimage classification: for a rank `R` and `Q = 2^i * w`, the equations
  `Phi R = Q` and `Sigma R = Q` are the linear conditions `2 R = 3^i w + 1`
  (with `R = 2 mod 3`), `i = 1 ∧ 2 R = w + 1`, and `2 R = 3^(i-1) w + 1`
  (`Phi_iff`, `Sigma_iff`, `pred_iff`).
* Residue arithmetic mod 4, 12 and 24 turns these into the injectivity of
  `Phi`, the `Phi` root classification, the indegree bound and the root
  classification `Q = 22 mod 24` for the enlarged graph.
* Unbounded descent obstruction: in any graph on ranks with indegree at most
  one and infinitely many roots, the forward rays of distinct roots are
  disjoint, so the attained ray minima are distinct and unbounded; a start at
  an attained minimum never reaches a smaller rank
  (`obstruction`).
-/
import Collatz.ModelsComputation.L5272_RestrictedSiblingRoots.Statement

namespace Collatz.L5272

/-! Arithmetic of `kappa` -/

theorem padicValNat_three_mul {v m : ℕ} (hm : ¬ 3 ∣ m) :
    padicValNat 3 (3 ^ v * m) = v := by
  have hm0 : m ≠ 0 := by
    rintro rfl
    exact hm (dvd_zero 3)
  rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) hm0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hm, add_zero]

theorem kappa_pow_mul {v m : ℕ} (hm : ¬ 3 ∣ m) : kappa (3 ^ v * m) = 2 ^ v * m := by
  rw [kappa, padicValNat_three_mul hm, Nat.mul_div_cancel_left _ (by positivity)]

theorem two_pow_mul_odd_inj {v i m w : ℕ} (hm : Odd m) (hw : Odd w)
    (h : 2 ^ v * m = 2 ^ i * w) : v = i ∧ m = w := by
  have hm0 : m ≠ 0 := by rcases hm with ⟨j, hj⟩; omega
  have hw0 : w ≠ 0 := by rcases hw with ⟨j, hj⟩; omega
  have hmd : ¬ 2 ∣ m := by have := Nat.odd_iff.mp hm; omega
  have hwd : ¬ 2 ∣ w := by have := Nat.odd_iff.mp hw; omega
  have hv : padicValNat 2 (2 ^ v * m) = v := by
    rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) hm0, padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd hmd, add_zero]
  have hi : padicValNat 2 (2 ^ i * w) = i := by
    rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) hw0, padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd hwd, add_zero]
  have hvi : v = i := by rw [← hv, ← hi, h]
  subst hvi
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_left (by positivity) h⟩

theorem kappa_decomp {a : ℕ} (ha : Odd a) :
    ∃ v m, ¬ 3 ∣ m ∧ Odd m ∧ a = 3 ^ v * m ∧ kappa a = 2 ^ v * m := by
  have ha0 : a ≠ 0 := by rcases ha with ⟨j, hj⟩; omega
  obtain ⟨v, m, hm, hav⟩ := Nat.exists_eq_pow_mul_and_not_dvd ha0 3 (by norm_num)
  have hmo : Odd m := by
    rw [hav] at ha
    exact (Nat.odd_mul.mp ha).2
  exact ⟨v, m, hm, hmo, hav, by rw [hav, kappa_pow_mul hm]⟩

theorem kappa_eq_iff {a i w : ℕ} (ha : Odd a) (hw : Odd w) (hw3 : ¬ 3 ∣ w) :
    kappa a = 2 ^ i * w ↔ a = 3 ^ i * w := by
  constructor
  · intro h
    obtain ⟨v, m, hm, hmo, hav, hk⟩ := kappa_decomp ha
    rw [hk] at h
    obtain ⟨h1, h2⟩ := two_pow_mul_odd_inj hmo hw h
    rw [hav, h1, h2]
  · rintro rfl
    exact kappa_pow_mul hw3

theorem kappa_two_mul (a : ℕ) : kappa (2 * a) = 2 * kappa a := by
  rcases Nat.eq_zero_or_pos a with rfl | ha
  · simp [kappa]
  have hv : padicValNat 3 (2 * a) = padicValNat 3 a := by
    rw [padicValNat.mul (by norm_num) ha.ne', padicValNat.eq_zero_of_not_dvd (by norm_num),
      zero_add]
  rw [kappa, kappa, hv, Nat.mul_div_assoc _ pow_padicValNat_dvd]
  ring

/-! Ranks -/

theorem isRank_iff {R : ℕ} : IsRank R ↔ 0 < R ∧ R % 2 = 0 ∧ R % 3 ≠ 0 := by
  unfold IsRank
  rw [Nat.even_iff]
  omega

theorem isRank_two_pow_mul {k m : ℕ} (hk : 1 ≤ k) (hm : Odd m) (hm3 : ¬ 3 ∣ m) :
    IsRank (2 ^ k * m) := by
  have hm0 : m ≠ 0 := by rcases hm with ⟨j, hj⟩; omega
  refine ⟨by positivity, ?_, ?_⟩
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le' hk
    rw [pow_succ]
    exact ⟨2 ^ j * m, by ring⟩
  · intro h
    rcases (Nat.Prime.dvd_mul Nat.prime_three).mp h with h | h
    · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
      omega
    · exact hm3 h

theorem exists_two_pow_mul {Q : ℕ} (hQ : IsRank Q) :
    ∃ i w, 1 ≤ i ∧ Odd w ∧ ¬ 3 ∣ w ∧ Q = 2 ^ i * w := by
  obtain ⟨hpos, heven, h3⟩ := hQ
  obtain ⟨i, w, hw, hQw⟩ := Nat.exists_eq_two_pow_mul_odd hpos.ne'
  refine ⟨i, w, ?_, hw, ?_, hQw⟩
  · rcases Nat.eq_zero_or_pos i with rfl | hi
    · rw [hQw] at heven
      simp at heven
      exact absurd heven (Nat.not_even_iff_odd.mpr hw)
    · exact hi
  · intro h
    exact h3 (hQw ▸ Dvd.dvd.mul_left h _)

theorem coprime_six_iff {w : ℕ} : Nat.Coprime w 6 ↔ w % 2 = 1 ∧ w % 3 ≠ 0 := by
  rw [Nat.Coprime, Nat.gcd_comm, Nat.gcd_rec]
  have h6 : w % 6 < 6 := Nat.mod_lt _ (by norm_num)
  have h2 : w % 2 = (w % 6) % 2 := by omega
  have h3 : w % 3 = (w % 6) % 3 := by omega
  rw [h2, h3]
  generalize w % 6 = r at h6 ⊢
  interval_cases r <;> decide

/-! Preimage equations -/

theorem two_mul_sub_one_odd {R : ℕ} (hR : 0 < R) : Odd (2 * R - 1) :=
  ⟨R - 1, by omega⟩

theorem Phi_of_mod_one {R : ℕ} (h : R % 3 = 1) : Phi R = 4 * R - 2 := by
  simp [Phi, h]

theorem Phi_of_mod_ne {R : ℕ} (h : ¬ R % 3 = 1) : Phi R = kappa (2 * R - 1) := by
  simp [Phi, h]

theorem Phi_iff {R i w : ℕ} (hR : IsRank R) (hi : 1 ≤ i) (hw : Odd w) (hw3 : ¬ 3 ∣ w) :
    Phi R = 2 ^ i * w ↔
      (R % 3 = 2 ∧ 2 * R = 3 ^ i * w + 1) ∨ (R % 3 = 1 ∧ i = 1 ∧ 2 * R = w + 1) := by
  obtain ⟨hpos, hev, h3⟩ := isRank_iff.mp hR
  by_cases h1 : R % 3 = 1
  · rw [Phi_of_mod_one h1]
    constructor
    · intro h
      right
      refine ⟨h1, ?_⟩
      obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le' hi
      rcases j with _ | j
      · simp at h ⊢
        omega
      · have : 2 ^ (j + 1 + 1) * w = 4 * (2 ^ j * w) := by ring
        omega
    · rintro (⟨h2, _⟩ | ⟨_, rfl, h⟩)
      · omega
      · simp
        omega
  · rw [Phi_of_mod_ne h1]
    have h2 : R % 3 = 2 := by omega
    rw [kappa_eq_iff (two_mul_sub_one_odd hpos) hw hw3]
    constructor
    · intro h
      left
      exact ⟨h2, by omega⟩
    · rintro (⟨_, h⟩ | ⟨h, _⟩)
      · omega
      · omega

theorem Sigma_iff {R j w : ℕ} (hR : IsRank R) (hw : Odd w) (hw3 : ¬ 3 ∣ w) :
    Sigma R = 2 ^ (j + 1) * w ↔ 2 * R = 3 ^ j * w + 1 := by
  obtain ⟨hpos, hev, h3⟩ := isRank_iff.mp hR
  have h4 : 4 * R - 2 = 2 * (2 * R - 1) := by omega
  unfold Sigma
  rw [h4, kappa_two_mul, pow_succ, mul_comm (2 ^ j) 2, mul_assoc,
    Nat.mul_right_inj (by norm_num), kappa_eq_iff (two_mul_sub_one_odd hpos) hw hw3]
  omega

theorem isRank_Phi {R : ℕ} (hR : IsRank R) : IsRank (Phi R) := by
  obtain ⟨hpos, hev, h3⟩ := isRank_iff.mp hR
  by_cases h1 : R % 3 = 1
  · rw [Phi_of_mod_one h1]
    exact isRank_iff.mpr ⟨by omega, by omega, by omega⟩
  · rw [Phi_of_mod_ne h1]
    obtain ⟨v, m, hm, hmo, hav, hk⟩ := kappa_decomp (two_mul_sub_one_odd hpos)
    rw [hk]
    have hv : 1 ≤ v := by
      rcases Nat.eq_zero_or_pos v with rfl | hv
      · simp at hav
        omega
      · exact hv
    exact isRank_two_pow_mul hv hmo hm

theorem isRank_Sigma {R : ℕ} (hR : IsRank R) : IsRank (Sigma R) := by
  obtain ⟨hpos, hev, h3⟩ := isRank_iff.mp hR
  have h4 : 4 * R - 2 = 2 * (2 * R - 1) := by omega
  unfold Sigma
  rw [h4, kappa_two_mul]
  obtain ⟨v, m, hm, hmo, hav, hk⟩ := kappa_decomp (two_mul_sub_one_odd hpos)
  rw [hk, ← mul_assoc, ← pow_succ']
  exact isRank_two_pow_mul (by omega) hmo hm

theorem pred_iff {R j w : ℕ} (hR : IsRank R) (hw : Odd w) (hw3 : ¬ 3 ∣ w) :
    (Phi R = 2 ^ (j + 1) * w ∨ Sigma R = 2 ^ (j + 1) * w) ↔
      (R % 3 = 2 ∧ 2 * R = 3 ^ (j + 1) * w + 1) ∨ 2 * R = 3 ^ j * w + 1 := by
  rw [Phi_iff hR (by omega) hw hw3, Sigma_iff hR hw hw3]
  constructor
  · rintro ((h | ⟨_, h1, h⟩) | h)
    · exact Or.inl h
    · have : j = 0 := by omega
      subst this
      right
      simpa using h
    · exact Or.inr h
  · rintro (h | h)
    · exact Or.inl (Or.inl h)
    · exact Or.inr h

/-! The `Phi` graph -/

theorem exists_Phi_pred_iff {i w : ℕ} (hi : 1 ≤ i) (hw : Odd w) (hw3 : ¬ 3 ∣ w) :
    (∃ R, IsRank R ∧ Phi R = 2 ^ i * w) ↔ (3 ^ i * w % 4 = 3 ∨ (i = 1 ∧ w % 12 = 7)) := by
  have hwo : w % 2 = 1 := Nat.odd_iff.mp hw
  have hx3 : 3 ∣ 3 ^ i * w := by
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' hi
    rw [pow_succ]
    exact Dvd.dvd.mul_right (Dvd.dvd.mul_left (dvd_refl 3) _) _
  constructor
  · rintro ⟨R, hR, h⟩
    obtain ⟨hpos, hev, h3⟩ := isRank_iff.mp hR
    rcases (Phi_iff hR hi hw hw3).mp h with ⟨h2, h⟩ | ⟨h1, rfl, h⟩
    · left
      omega
    · right
      omega
  · intro h
    generalize hx : 3 ^ i * w = x at h hx3
    rcases h with h | ⟨rfl, h⟩
    · refine ⟨(x + 1) / 2, isRank_iff.mpr ⟨by omega, by omega, by omega⟩, ?_⟩
      rw [Phi_iff (isRank_iff.mpr ⟨by omega, by omega, by omega⟩) hi hw hw3]
      left
      omega
    · refine ⟨(w + 1) / 2, isRank_iff.mpr ⟨by omega, by omega, by omega⟩, ?_⟩
      rw [Phi_iff (isRank_iff.mpr ⟨by omega, by omega, by omega⟩) (le_refl 1) hw hw3]
      right
      omega

theorem Phi_root_iff {i w : ℕ} (hi : 1 ≤ i) (hcop : Nat.Coprime w 6) :
    (¬ ∃ R, IsRank R ∧ Phi R = 2 ^ i * w) ↔
      (i = 1 ∧ w % 12 = 11 ∨ 2 ≤ i ∧ 3 ^ i * w % 4 = 1) := by
  obtain ⟨hw2, hw3⟩ := coprime_six_iff.mp hcop
  have hw : Odd w := Nat.odd_iff.mpr hw2
  have hw3' : ¬ 3 ∣ w := by omega
  rw [exists_Phi_pred_iff hi hw hw3']
  have hxo : 3 ^ i * w % 2 = 1 :=
    Nat.odd_iff.mp (Odd.mul (Odd.pow (by decide)) hw)
  rcases Nat.eq_or_lt_of_le hi with rfl | hi2
  · simp only [pow_one, true_and] at hxo ⊢
    omega
  · have : ¬ i = 1 := by omega
    simp only [this, false_and, or_false]
    constructor
    · intro h
      right
      exact ⟨by omega, by omega⟩
    · rintro ⟨_, h⟩
      omega

theorem Phi_injOn : Set.InjOn Phi {R | IsRank R} := by
  intro R₁ hR₁ R₂ hR₂ h
  have hR₁' : IsRank R₁ := hR₁
  have hR₂' : IsRank R₂ := hR₂
  obtain ⟨i, w, hi, hw, hw3, hQ⟩ := exists_two_pow_mul (isRank_Phi hR₁')
  have hs₁ := (Phi_iff hR₁' hi hw hw3).mp hQ
  have hs₂ := (Phi_iff hR₂' hi hw hw3).mp (by rw [← h]; exact hQ)
  obtain ⟨hp₁, he₁, h3₁⟩ := isRank_iff.mp hR₁'
  obtain ⟨hp₂, he₂, h3₂⟩ := isRank_iff.mp hR₂'
  rcases hs₁ with ⟨a, b⟩ | ⟨a, e, b⟩ <;> rcases hs₂ with ⟨c, d⟩ | ⟨c, e', d⟩
  · omega
  · subst e'
    simp only [pow_one] at *
    omega
  · subst e
    simp only [pow_one] at *
    omega
  · omega

/-! The enlarged graph -/

theorem exists_pred_iff {j w : ℕ} (hw : Odd w) (hw3 : ¬ 3 ∣ w) :
    (∃ R, IsRank R ∧ (Phi R = 2 ^ (j + 1) * w ∨ Sigma R = 2 ^ (j + 1) * w)) ↔
      ¬ (j = 0 ∧ w % 12 = 11) := by
  have hwo : w % 2 = 1 := Nat.odd_iff.mp hw
  have hy : 3 ^ (j + 1) * w = 3 * (3 ^ j * w) := by ring
  constructor
  · rintro ⟨R, hR, h⟩
    obtain ⟨hpos, hev, h3⟩ := isRank_iff.mp hR
    rw [pred_iff hR hw hw3, hy] at h
    rintro ⟨rfl, h12⟩
    simp only [pow_zero, one_mul] at h
    omega
  · intro h
    have hyo : 3 ^ j * w % 2 = 1 := Nat.odd_iff.mp (Odd.mul (Odd.pow (by decide)) hw)
    have hjz : j = 0 → w % 12 ≠ 11 := fun hj h12 => h ⟨hj, h12⟩
    by_cases hj : j = 0
    · subst hj
      simp only [pow_zero, one_mul] at hy hyo ⊢
      have h12 := hjz rfl
      by_cases h4 : w % 4 = 1
      · refine ⟨(3 * w + 1) / 2, isRank_iff.mpr ⟨by omega, by omega, by omega⟩, ?_⟩
        rw [pred_iff (isRank_iff.mpr ⟨by omega, by omega, by omega⟩) hw hw3]
        left
        omega
      · refine ⟨(w + 1) / 2, isRank_iff.mpr ⟨by omega, by omega, by omega⟩, ?_⟩
        rw [pred_iff (isRank_iff.mpr ⟨by omega, by omega, by omega⟩) hw hw3]
        right
        omega
    · have hx3 : 3 ∣ 3 ^ j * w := by
        obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' (Nat.pos_of_ne_zero hj)
        rw [pow_succ]
        exact Dvd.dvd.mul_right (Dvd.dvd.mul_left (dvd_refl 3) _) _
      generalize hyy : 3 ^ j * w = y at hy hyo hx3
      by_cases h4 : y % 4 = 1
      · refine ⟨(3 * y + 1) / 2, isRank_iff.mpr ⟨by omega, by omega, by omega⟩, ?_⟩
        rw [pred_iff (isRank_iff.mpr ⟨by omega, by omega, by omega⟩) hw hw3, hy]
        left
        omega
      · refine ⟨(y + 1) / 2, isRank_iff.mpr ⟨by omega, by omega, by omega⟩, ?_⟩
        rw [pred_iff (isRank_iff.mpr ⟨by omega, by omega, by omega⟩) hw hw3, hy]
        right
        omega

theorem indegree_le_one {Q R₁ R₂ : ℕ} (h₁ : IsRank R₁) (h₂ : IsRank R₂)
    (p₁ : Phi R₁ = Q ∨ Sigma R₁ = Q) (p₂ : Phi R₂ = Q ∨ Sigma R₂ = Q) : R₁ = R₂ := by
  have hQ : IsRank Q := by
    rcases p₁ with rfl | rfl
    · exact isRank_Phi h₁
    · exact isRank_Sigma h₁
  obtain ⟨i, w, hi, hw, hw3, rfl⟩ := exists_two_pow_mul hQ
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le' hi
  have hy : 3 ^ (j + 1) * w = 3 * (3 ^ j * w) := by ring
  have hyo : 3 ^ j * w % 2 = 1 := Nat.odd_iff.mp (Odd.mul (Odd.pow (by decide)) hw)
  rw [pred_iff h₁ hw hw3, hy] at p₁
  rw [pred_iff h₂ hw hw3, hy] at p₂
  obtain ⟨_, he₁, _⟩ := isRank_iff.mp h₁
  obtain ⟨_, he₂, _⟩ := isRank_iff.mp h₂
  omega

theorem root_iff {Q : ℕ} (hQ : IsRank Q) :
    (¬ ∃ R, IsRank R ∧ (Phi R = Q ∨ Sigma R = Q)) ↔ Q % 24 = 22 := by
  obtain ⟨i, w, hi, hw, hw3, rfl⟩ := exists_two_pow_mul hQ
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le' hi
  have hwo : w % 2 = 1 := Nat.odd_iff.mp hw
  rw [exists_pred_iff hw hw3]
  rcases Nat.eq_zero_or_pos j with rfl | hj
  · simp only [pow_one, zero_add, true_and, not_not]
    omega
  · obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' hj
    have : 2 ^ (k + 1 + 1) * w = 4 * (2 ^ k * w) := by ring
    rw [this]
    omega

/-! The descent obstruction -/

theorem rtg_isRank {step : ℕ → ℕ → Prop} (hcl : ∀ a b, IsRank a → step a b → IsRank b)
    {a b : ℕ} (ha : IsRank a) (h : Relation.ReflTransGen step a b) : IsRank b := by
  induction h with
  | refl => exact ha
  | tail _ hs ih => exact hcl _ _ ih hs

theorem rays_disjoint {step : ℕ → ℕ → Prop} (hcl : ∀ a b, IsRank a → step a b → IsRank b)
    (huniq : ∀ a b c, IsRank a → IsRank b → step a c → step b c → a = b)
    {Q₁ Q₂ x : ℕ} (h₁ : IsRank Q₁) (r₁ : ∀ a, IsRank a → ¬ step a Q₁)
    (h₂ : IsRank Q₂) (r₂ : ∀ a, IsRank a → ¬ step a Q₂)
    (p₁ : Relation.ReflTransGen step Q₁ x) (p₂ : Relation.ReflTransGen step Q₂ x) :
    Q₁ = Q₂ := by
  revert p₂
  induction p₁ with
  | refl =>
    intro p₂
    rcases (Relation.ReflTransGen.cases_tail_iff step Q₂ Q₁).mp p₂ with h | ⟨c, hc, hcb⟩
    · exact h
    · exact absurd hcb (r₁ c (rtg_isRank hcl h₂ hc))
  | tail hy hs ih =>
    intro p₂
    rename_i y x'
    rcases (Relation.ReflTransGen.cases_tail_iff step Q₂ x').mp p₂ with h | ⟨c, hc, hcb⟩
    · subst h
      exact absurd hs (r₂ y (rtg_isRank hcl h₁ hy))
    · have := huniq y c x' (rtg_isRank hcl h₁ hy) (rtg_isRank hcl h₂ hc) hs hcb
      subst this
      exact ih hc

theorem obstruction {step : ℕ → ℕ → Prop} (hcl : ∀ a b, IsRank a → step a b → IsRank b)
    (huniq : ∀ a b c, IsRank a → IsRank b → step a c → step b c → a = b)
    (Q : ℕ → ℕ) (hQ : Function.Injective Q)
    (hroot : ∀ j, IsRank (Q j) ∧ ∀ a, IsRank a → ¬ step a (Q j)) (N : ℕ) :
    ∃ R, IsRank R ∧ N < R ∧ ∀ R', Relation.ReflTransGen step R R' → R ≤ R' := by
  by_contra hcon
  push Not at hcon
  have hex : ∀ j, ∃ n, Relation.ReflTransGen step (Q j) n := fun j => ⟨Q j, .refl⟩
  classical
  let m : ℕ → ℕ := fun j => Nat.find (hex j)
  have hm : ∀ j, Relation.ReflTransGen step (Q j) (m j) := fun j => Nat.find_spec (hex j)
  have hmin : ∀ j n, Relation.ReflTransGen step (Q j) n → m j ≤ n :=
    fun j n h => Nat.find_min' (hex j) h
  have hle : ∀ j, m j ≤ N := by
    intro j
    by_contra hlt
    push Not at hlt
    obtain ⟨R', hR', hlt'⟩ := hcon (m j) (rtg_isRank hcl (hroot j).1 (hm j)) hlt
    have := hmin j R' ((hm j).trans hR')
    omega
  have hinj : Function.Injective (fun j => (⟨m j, Nat.lt_succ_of_le (hle j)⟩ : Fin (N + 1))) := by
    intro i j hij
    have hmij : m i = m j := Fin.mk.inj_iff.mp hij
    apply hQ
    exact rays_disjoint hcl huniq (hroot i).1 (hroot i).2 (hroot j).1 (hroot j).2 (hm i)
      (hmij ▸ hm j)
  exact not_injective_infinite_finite _ hinj

theorem sigmaEdge_iff {a c : ℕ} : SigmaEdge a c ↔ Phi a = c ∨ Sigma a = c := by
  unfold SigmaEdge
  constructor <;> rintro (h | h) <;> simp [h]

theorem claim : statement := by
  refine ⟨fun R hR => isRank_Phi hR, fun R hR => isRank_Sigma hR, Phi_injOn,
    fun i w hi hw => Phi_root_iff hi hw, fun Q R₁ R₂ h₁ h₂ p₁ p₂ => indegree_le_one h₁ h₂ p₁ p₂,
    fun Q hQ => root_iff hQ, ?_, ?_⟩
  · refine obstruction (step := PhiEdge) ?_ ?_ (fun j => 24 * j + 22) ?_ ?_
    · intro a b ha hab
      rw [PhiEdge] at hab
      rw [hab]
      exact isRank_Phi ha
    · intro a b c ha hb hac hbc
      exact Phi_injOn ha hb (by rw [PhiEdge] at hac hbc; rw [← hac, ← hbc])
    · intro i j h
      simp only at h
      omega
    · intro j
      have hr : IsRank (24 * j + 22) := isRank_iff.mpr ⟨by omega, by omega, by omega⟩
      refine ⟨hr, fun a ha hab => ?_⟩
      have hcop : Nat.Coprime (12 * j + 11) 6 := coprime_six_iff.mpr ⟨by omega, by omega⟩
      have := (Phi_root_iff (i := 1) (w := 12 * j + 11) le_rfl hcop).mpr
        (Or.inl ⟨rfl, by omega⟩)
      exact this ⟨a, ha, by rw [PhiEdge] at hab; rw [← hab]; ring⟩
  · refine obstruction (step := SigmaEdge) ?_ ?_ (fun j => 24 * j + 22) ?_ ?_
    · rintro a b ha (hab | hab)
      · rw [hab]
        exact isRank_Phi ha
      · rw [hab]
        exact isRank_Sigma ha
    · intro a b c ha hb hac hbc
      exact indegree_le_one ha hb (sigmaEdge_iff.mp hac) (sigmaEdge_iff.mp hbc)
    · intro i j h
      simp only at h
      omega
    · intro j
      have hr : IsRank (24 * j + 22) := isRank_iff.mpr ⟨by omega, by omega, by omega⟩
      refine ⟨hr, fun a ha hab => ?_⟩
      exact (root_iff hr).mpr (by omega) ⟨a, ha, sigmaEdge_iff.mp hab⟩

end Collatz.L5272
