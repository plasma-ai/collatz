/-
Collatz/G1Tower/L3903_WordConditionedConductorMeasure/Proof.lean -- proof of
claim L3903.

Wiki claim: wiki/theory/g1_tower/L3903_word_conditioned_conductor_measure
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Word algebra: the front recursion `wordC_cons` of the guard numerator
  `C_w` and the characterization `mem_guard_iff` of `B_w` as a ball
  `a + 3^s Z_3` of `Z_3` (`guard_eq_ball`); dropping the first letter
  enlarges the guard (`guard_cons_subset`, `guard_append_subset`).
* Haar mass of balls: the fibers of `Z_3 → Z/3^k` are `3^k` translates
  of one another, so each ball has mass `3^(-k)` (`measure_ball`); two
  balls are nested or disjoint (`ball_subset_of_inter`), which gives the
  conditional mass of `B_v` on `B_w` (`part_one`).
* Unconditional bound: the first-crossing inverse words `Qset c` are
  prefix-free and cover the admitting endpoints (`exists_stopped`,
  `admitSet_subset`); their Bernoulli weights `wt` (odd `3/4`, even
  `1/4`) sum to at most one (`kraft`), and `3^(-S) <= c^(-2) wt`
  (`real_ineq`), so the union bound gives `c^(-2)` (`measure_admit`).
  Conditioning on a ball of mass `3^(-s)` gives `min(1, 3^s c^(-2))`
  (`part_two`).
* The no-decay family: parity words of the shortcut map for the odd runs
  (`iter_true`, `two_pow_dvd`), then the realizers of `1^D 0 0` are
  `n + 1 = 2^D m` with `3^D m = 1 mod 4`, and `u = (n-1)/2` realizes
  `1^(D-1) 0 1` at the same endpoint (`counter`); the two guards then
  coincide (`guard_wordD_subset`, `mass_one`) while `A_w = 3^D / 2^(D+2)`
  tends to infinity (`tendsto_aClock`).
-/
import Collatz.G1Tower.L3903_WordConditionedConductorMeasure.Statement

namespace Collatz.L3903

open MeasureTheory Set Filter
open scoped ENNReal

theorem oddCount_cons (a : Bool) (w : List Bool) :
    oddCount (a :: w) = (if a then 1 else 0) + oddCount w := by
  cases a <;> simp [oddCount, List.count_cons] <;> omega

theorem foldl_fst (w : List Bool) : ∀ c j : ℕ,
    (w.foldl (fun (p : ℕ × ℕ) a => if a then (3 * p.1, p.2 + 1) else (p.1 + 2 ^ p.2, p.2 + 1))
      (c, j)).1 = 3 ^ oddCount w * c + 2 ^ j * wordC w := by
  induction w with
  | nil => intro c j; simp [oddCount, wordC]
  | cons a w ih =>
    intro c j
    have h0 := ih (if a then 0 else 1) 1
    have h1 : wordC (a :: w) = (if a then 0 else 3 ^ oddCount w) + 2 * wordC w := by
      unfold wordC
      simp only [List.foldl_cons]
      cases a <;> simp [ih, pow_zero] <;> ring
    simp only [List.foldl_cons]
    cases a
    · simp only [Bool.false_eq_true, if_false] at *
      rw [ih, h1]; simp [oddCount_cons]; ring
    · simp only [if_true] at *
      rw [ih, h1]; simp [oddCount_cons]; ring

theorem wordC_cons (a : Bool) (w : List Bool) :
    wordC (a :: w) = (if a then 0 else 3 ^ oddCount w) + 2 * wordC w := by
  unfold wordC
  simp only [List.foldl_cons]
  cases a <;> simp [foldl_fst, pow_zero] <;> ring


theorem coe_two : ((2 : ℤ_[3]) : ℚ_[3]) = 2 := by
  exact_mod_cast PadicInt.coe_natCast (p := 3) 2

theorem coe_three : ((3 : ℤ_[3]) : ℚ_[3]) = 3 := by
  exact_mod_cast PadicInt.coe_natCast (p := 3) 3

theorem isUnit_two : IsUnit (2 : ℤ_[3]) := by
  rw [PadicInt.isUnit_iff]
  have : ‖((2 : ℕ) : ℤ_[3])‖ = 1 := by
    rw [PadicInt.norm_natCast_eq_one_iff]
    norm_num
  simpa using this

/-- Balls `a + 3^k Z_3`. -/
def Ball (a : ℤ_[3]) (k : ℕ) : Set ℤ_[3] :=
  {y | (3 : ℤ_[3]) ^ k ∣ y - a}

theorem guard_eq_ball' (w : List Bool) : ∃ a : ℤ_[3], (2 : ℤ_[3]) ^ w.length * a = wordC w ∧
    endpointGuard w = Ball a (oddCount w) := by
  obtain ⟨u, hu⟩ := (isUnit_two.pow w.length)
  refine ⟨(wordC w : ℤ_[3]) * ((u⁻¹ : ℤ_[3]ˣ) : ℤ_[3]), ?_, ?_⟩
  · rw [← hu]; calc (u : ℤ_[3]) * ((wordC w : ℤ_[3]) * ((u⁻¹ : ℤ_[3]ˣ) : ℤ_[3])) = (wordC w : ℤ_[3]) * ((u : ℤ_[3]) * ((u⁻¹ : ℤ_[3]ˣ) : ℤ_[3])) := by ring
      _ = wordC w := by simp
  have hinv : (u : ℤ_[3]) * ((u⁻¹ : ℤ_[3]ˣ) : ℤ_[3]) = 1 := by simp
  have h2 : ((2 : ℚ_[3]) ^ w.length) ≠ 0 := pow_ne_zero _ (by norm_num)
  have hu' : (((u : ℤ_[3]) : ℚ_[3])) = 2 ^ w.length := by
    rw [hu]; simp [coe_two]
  ext y
  simp only [endpointGuard, Ball, mem_setOf_eq]
  constructor
  · rintro ⟨z, hz⟩
    refine ⟨z, ?_⟩
    apply Subtype.ext
    simp only [PadicInt.coe_mul, PadicInt.coe_add, PadicInt.coe_sub, PadicInt.coe_pow,
      PadicInt.coe_natCast, coe_three]
    have hinv' : (((u⁻¹ : ℤ_[3]ˣ) : ℤ_[3]) : ℚ_[3]) = ((2 : ℚ_[3]) ^ w.length)⁻¹ := by
      have := congrArg (fun t : ℤ_[3] => (t : ℚ_[3])) hinv
      simp only [PadicInt.coe_mul, PadicInt.coe_one] at this
      rw [← hu']
      exact eq_inv_of_mul_eq_one_right this
    rw [hinv']
    linear_combination hz
  · rintro ⟨z, hz⟩
    refine ⟨z, ?_⟩
    have hinv' : (((u⁻¹ : ℤ_[3]ˣ) : ℤ_[3]) : ℚ_[3]) = ((2 : ℚ_[3]) ^ w.length)⁻¹ := by
      have := congrArg (fun t : ℤ_[3] => (t : ℚ_[3])) hinv
      simp only [PadicInt.coe_mul, PadicInt.coe_one] at this
      rw [← hu']
      exact eq_inv_of_mul_eq_one_right this
    have h5 := congrArg (fun t : ℤ_[3] => (t : ℚ_[3])) hz
    simp only [PadicInt.coe_mul, PadicInt.coe_add, PadicInt.coe_sub, PadicInt.coe_pow,
      PadicInt.coe_natCast, coe_three] at h5
    rw [hinv'] at h5
    linear_combination h5

theorem guard_eq_ball (w : List Bool) : ∃ a : ℤ_[3], endpointGuard w = Ball a (oddCount w) :=
  (guard_eq_ball' w).imp fun _ h => h.2

theorem mem_guard_iff (w : List Bool) (y : ℤ_[3]) :
    y ∈ endpointGuard w ↔ (3 : ℤ_[3]) ^ oddCount w ∣ (2 : ℤ_[3]) ^ w.length * y - wordC w := by
  obtain ⟨a, ha, hg⟩ := guard_eq_ball' w
  rw [hg]
  show (3 : ℤ_[3]) ^ oddCount w ∣ y - a ↔ _
  have : (2 : ℤ_[3]) ^ w.length * y - wordC w = (2 : ℤ_[3]) ^ w.length * (y - a) := by
    rw [mul_sub, ha]
  rw [this, (isUnit_two.pow w.length).dvd_mul_left]

theorem guard_cons_subset (a : Bool) (w : List Bool) :
    endpointGuard (a :: w) ⊆ endpointGuard w := by
  intro y hy
  rw [mem_guard_iff] at hy ⊢
  rw [oddCount_cons, wordC_cons, List.length_cons] at hy
  have key : (3 : ℤ_[3]) ^ oddCount w ∣ 2 * ((2 : ℤ_[3]) ^ w.length * y - wordC w) := by
    cases a
    · simp only [Bool.false_eq_true, if_false, zero_add, Nat.cast_add, Nat.cast_mul, Nat.cast_pow,
        Nat.cast_ofNat] at hy
      have h3 : (3 : ℤ_[3]) ^ oddCount w ∣ 3 ^ oddCount w := dvd_rfl
      have := hy.add h3
      convert this using 1
      ring
    · simp only [if_true, Nat.cast_add, Nat.cast_mul, Nat.cast_zero, Nat.cast_ofNat,
        zero_add, pow_succ] at hy
      have h3 : (3 : ℤ_[3]) ^ oddCount w ∣ 3 ^ oddCount w * 3 := dvd_mul_right _ _
      exact h3.trans (by convert hy using 1 <;> ring)
  exact (isUnit_two.dvd_mul_left).mp key

theorem guard_append_subset (r w : List Bool) : endpointGuard (r ++ w) ⊆ endpointGuard w := by
  induction r with
  | nil => exact subset_rfl
  | cons a r ih => exact (guard_cons_subset a (r ++ w)).trans ih


theorem ball_zero_mem (k : ℕ) (y : ℤ_[3]) : y ∈ Ball 0 k ↔ (3 : ℤ_[3]) ^ k ∣ y := by
  simp [Ball]

theorem isClosed_ball (a : ℤ_[3]) (k : ℕ) : IsClosed (Ball a k) := by
  have : Ball a k = {y : ℤ_[3] | ‖y - a‖ ≤ ((3 : ℕ) : ℝ) ^ (-(k : ℤ))} := by
    ext y
    simp only [Ball, mem_setOf_eq]
    rw [PadicInt.norm_le_pow_iff_mem_span_pow, Ideal.mem_span_singleton]
    norm_num
  rw [this]
  exact isClosed_le (continuous_norm.comp (continuous_id.sub continuous_const)) continuous_const

theorem ball_eq_fiber (a : ℤ_[3]) (k : ℕ) :
    Ball a k = (PadicInt.toZModPow (p := 3) k) ⁻¹' {PadicInt.toZModPow (p := 3) k a} := by
  ext y
  simp only [Ball, mem_setOf_eq, mem_preimage, mem_singleton_iff]
  rw [← sub_eq_zero, ← map_sub, ← RingHom.mem_ker, PadicInt.ker_toZModPow, Ideal.mem_span_singleton]
  norm_num

section Haar

variable [MeasurableSpace ℤ_[3]] [BorelSpace ℤ_[3]] (μ : Measure ℤ_[3]) [μ.IsAddHaarMeasure]

theorem measure_ball_eq_zero (a : ℤ_[3]) (k : ℕ) : μ (Ball a k) = μ (Ball 0 k) := by
  have : Ball a k = (fun y => y + (-a)) ⁻¹' Ball 0 k := by
    ext y; simp [Ball, sub_eq_add_neg]
  rw [this, measure_preimage_add_right]

theorem measure_ball (h1 : μ univ = 1) (a : ℤ_[3]) (k : ℕ) : μ (Ball a k) = ((3 : ℝ≥0∞) ^ k)⁻¹ := by
  rw [measure_ball_eq_zero]
  set f := PadicInt.toZModPow (p := 3) k with hf
  have hsurj : Function.Surjective f := by
    intro x
    obtain ⟨r, hr⟩ := ZMod.natCast_zmod_surjective x
    exact ⟨(r : ℤ_[3]), by rw [hf, map_natCast, hr]⟩
  have hmeas : ∀ x : ZMod (3 ^ k), MeasurableSet (f ⁻¹' {x}) := by
    intro x
    obtain ⟨a, rfl⟩ := hsurj x
    rw [← ball_eq_fiber]
    exact (isClosed_ball a k).measurableSet
  have hconst : ∀ x : ZMod (3 ^ k), μ (f ⁻¹' {x}) = μ (Ball 0 k) := by
    intro x
    obtain ⟨a, rfl⟩ := hsurj x
    rw [← ball_eq_fiber, measure_ball_eq_zero]
  have hsum := sum_measure_preimage_singleton (μ := μ) (f := f)
    (Finset.univ : Finset (ZMod (3 ^ k))) (fun x _ => hmeas x)
  simp only [hconst, Finset.sum_const, Finset.card_univ, ZMod.card, Finset.coe_univ,
    preimage_univ, h1, nsmul_eq_mul] at hsum
  have h3 : ((3 ^ k : ℕ) : ℝ≥0∞) = 3 ^ k := by push_cast; rfl
  rw [h3] at hsum
  rw [mul_comm] at hsum
  exact ENNReal.eq_inv_of_mul_eq_one_left hsum


omit [MeasurableSpace ℤ_[3]] [BorelSpace ℤ_[3]] [μ.IsAddHaarMeasure] in
theorem ball_subset_of_inter {a b : ℤ_[3]} {k j : ℕ} (hkj : j ≤ k)
    (hne : (Ball a k ∩ Ball b j).Nonempty) : Ball a k ⊆ Ball b j := by
  obtain ⟨y, hya, hyb⟩ := hne
  intro z hz
  have h1 : (3 : ℤ_[3]) ^ j ∣ z - a := (pow_dvd_pow 3 hkj).trans hz
  have h2 : (3 : ℤ_[3]) ^ j ∣ y - a := (pow_dvd_pow 3 hkj).trans hya
  have h3 : z - b = (z - a) - (y - a) + (y - b) := by ring
  show (3 : ℤ_[3]) ^ j ∣ z - b
  rw [h3]
  exact ((h1.sub h2).add hyb)

theorem measure_guard (h1 : μ univ = 1) (w : List Bool) :
    μ (endpointGuard w) = ((3 : ℝ≥0∞) ^ oddCount w)⁻¹ := by
  obtain ⟨a, ha⟩ := guard_eq_ball w
  rw [ha, measure_ball μ h1]

theorem part_one (h1 : μ univ = 1) (w v : List Bool) :
    (endpointGuard v ∩ endpointGuard w = ∅ → condMass μ w (endpointGuard v) = 0) ∧
      ((endpointGuard v ∩ endpointGuard w).Nonempty →
        condMass μ w (endpointGuard v) = ((3 : ℝ≥0∞) ^ (oddCount v - oddCount w))⁻¹) := by
  have hw := measure_guard μ h1 w
  have hv := measure_guard μ h1 v
  refine ⟨fun h => ?_, fun hne => ?_⟩
  · simp [condMass, h]
  · obtain ⟨a, ha⟩ := guard_eq_ball v
    obtain ⟨b, hb⟩ := guard_eq_ball w
    have hne' := hne
    rw [ha, hb] at hne'
    unfold condMass
    rcases le_total (oddCount w) (oddCount v) with hle | hle
    · have hsub : endpointGuard v ⊆ endpointGuard w := by
        rw [ha, hb]; exact ball_subset_of_inter hle hne'
      rw [inter_eq_left.mpr hsub, hv, hw]
      obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le hle
      rw [hd, Nat.add_sub_cancel_left, pow_add,
        ENNReal.mul_inv (Or.inl (by positivity)) (Or.inl (by simp))]
      rw [ENNReal.div_eq_inv_mul, inv_inv]
      rw [← mul_assoc, ENNReal.mul_inv_cancel (by positivity) (by simp), one_mul]
    · have hsub : endpointGuard w ⊆ endpointGuard v := by
        rw [ha, hb]; exact ball_subset_of_inter hle (by rwa [inter_comm])
      rw [inter_eq_right.mpr hsub, Nat.sub_eq_zero_of_le hle, pow_zero, inv_one]
      exact ENNReal.div_self (by rw [hw]; simp) (by rw [hw]; simp)


end Haar

/-- Bernoulli weight of an inverse word: odd letters `3/4`, even letters `1/4`. -/
noncomputable def wt (q : List Bool) : ℝ :=
  3 ^ oddCount q / 4 ^ q.length

theorem wt_nil : wt [] = 1 := by simp [wt, oddCount]

theorem wt_cons (a : Bool) (q : List Bool) :
    wt (a :: q) = (if a then 3 / 4 else 1 / 4) * wt q := by
  unfold wt
  rw [oddCount_cons, List.length_cons]
  cases a <;> simp [pow_succ, pow_add] <;> field_simp

theorem wt_nonneg (q : List Bool) : 0 ≤ wt q := by unfold wt; positivity

theorem sum_head (a : Bool) (F : Finset (List Bool)) :
    ∑ q ∈ F.filter (fun q => q.head? = some a), wt q =
      (if a then 3 / 4 else 1 / 4) *
        ∑ q ∈ (F.filter (fun q => q.head? = some a)).image List.tail, wt q := by
  rw [Finset.sum_image, Finset.mul_sum]
  · apply Finset.sum_congr rfl
    intro q hq
    rw [Finset.mem_filter] at hq
    obtain ⟨_, hq⟩ := hq
    have : q = a :: q.tail := by
      cases q with
      | nil => simp at hq
      | cons b t => simp at hq; simp [hq]
    conv_lhs => rw [this]
    rw [wt_cons]
  · intro p hp q hq hpq
    rw [Finset.mem_coe, Finset.mem_filter] at hp hq
    have hp' : p = a :: p.tail := by
      cases p with
      | nil => simp at hp
      | cons b t => simp at hp; simp [hp.2]
    have hq' : q = a :: q.tail := by
      cases q with
      | nil => simp at hq
      | cons b t => simp at hq; simp [hq.2]
    rw [hp', hq', hpq]

theorem kraft : ∀ (N : ℕ) (F : Finset (List Bool)), (∀ q ∈ F, q.length ≤ N) →
    (∀ p ∈ F, ∀ q ∈ F, p <+: q → p = q) → ∑ q ∈ F, wt q ≤ 1 := by
  intro N
  induction N with
  | zero =>
    intro F hl _
    have hsub : F ⊆ {[]} := by
      intro q hq
      have := hl q hq
      simpa using this
    calc ∑ q ∈ F, wt q ≤ ∑ q ∈ ({[]} : Finset (List Bool)), wt q :=
          Finset.sum_le_sum_of_subset_of_nonneg hsub (fun q _ _ => wt_nonneg q)
      _ = 1 := by simp [wt_nil]
  | succ N ih =>
    intro F hl hp
    by_cases h0 : [] ∈ F
    · have : F = {[]} := by
        ext q
        constructor
        · intro hq
          have := hp [] h0 q hq (List.nil_prefix)
          simp [← this]
        · intro hq
          rw [Finset.mem_singleton] at hq
          rw [hq]; exact h0
      simp [this, wt_nil]
    · rw [← Finset.sum_filter_add_sum_filter_not F (fun q => q.head? = some true)]
      have hnot : F.filter (fun q => ¬ q.head? = some true) =
          F.filter (fun q => q.head? = some false) := by
        apply Finset.filter_congr
        intro q hq
        cases q with
        | nil => exact absurd hq h0
        | cons b t => cases b <;> simp
      rw [hnot, sum_head true, sum_head false]
      have hbound : ∀ a : Bool,
          ∑ q ∈ (F.filter (fun q => q.head? = some a)).image List.tail, wt q ≤ 1 := by
        intro a
        apply ih
        · intro q hq
          rw [Finset.mem_image] at hq
          obtain ⟨p, hpF, rfl⟩ := hq
          rw [Finset.mem_filter] at hpF
          have := hl p hpF.1
          cases p with
          | nil => simp
          | cons b t => simpa using this
        · intro p hp' q hq' hpq
          rw [Finset.mem_image] at hp' hq'
          obtain ⟨p0, hp0, rfl⟩ := hp'
          obtain ⟨q0, hq0, rfl⟩ := hq'
          rw [Finset.mem_filter] at hp0 hq0
          have e1 : p0 = a :: p0.tail := by
            cases p0 with
            | nil => simp at hp0
            | cons b t => simp at hp0; simp [hp0.2]
          have e2 : q0 = a :: q0.tail := by
            cases q0 with
            | nil => simp at hq0
            | cons b t => simp at hq0; simp [hq0.2]
          have := hp p0 hp0.1 q0 hq0.1 (by
            rw [e1, e2]; exact (List.cons_prefix_cons.mpr ⟨rfl, hpq⟩))
          rw [e1, e2] at this
          exact (List.cons.inj this).2
      have h1 := hbound true
      have h2 := hbound false
      simp only [if_true, Bool.false_eq_true, if_false]
      nlinarith

theorem aClock_reverse (q : List Bool) : aClock q.reverse = aClock q := by
  simp [aClock, oddCount, List.count_reverse]

/-- First-crossing inverse words: the stopped words, in inverse order. -/
def Qset (c : ℝ) : Set (List Bool) :=
  {q | c ≤ aClock q ∧ ∀ q', q' <+: q → q' ≠ q → aClock q' < c}

theorem exists_stopped (c : ℝ) (q : List Bool) (hq : c ≤ aClock q) :
    ∃ q0 ∈ Qset c, q0 <+: q := by
  classical
  have hex : ∃ k, c ≤ aClock (q.take k) :=
    ⟨q.length, by rwa [List.take_of_length_le le_rfl]⟩
  have hk := Nat.find_spec hex
  have hkle : Nat.find hex ≤ q.length := Nat.find_min' hex (by rwa [List.take_of_length_le le_rfl])
  refine ⟨q.take (Nat.find hex), ⟨hk, ?_⟩, List.take_prefix _ _⟩
  intro q' hpre hne
  have hlen0 : (q.take (Nat.find hex)).length = Nat.find hex := by
    rw [List.length_take]; exact min_eq_left hkle
  have hle : q'.length ≤ Nat.find hex := hlen0 ▸ hpre.length_le
  have hlt : q'.length < Nat.find hex := by
    rcases hle.lt_or_eq with h | h
    · exact h
    · exact absurd (hpre.eq_of_length (h.trans hlen0.symm)) hne
  have hq' : q' = q.take q'.length := by
    rw [List.prefix_iff_eq_take] at hpre
    have hpre : q' = (q.take (Nat.find hex)).take q'.length := hpre
    calc q' = (q.take (Nat.find hex)).take q'.length := hpre
      _ = q.take (min q'.length (Nat.find hex)) := List.take_take
      _ = q.take q'.length := by rw [min_eq_left hle]
  have := Nat.find_min hex hlt
  rw [← hq'] at this
  exact not_le.mp this

theorem qset_prefix_free (c : ℝ) {p q : List Bool} (hp : p ∈ Qset c) (hq : q ∈ Qset c)
    (h : p <+: q) : p = q := by
  by_contra hne
  exact absurd (hq.2 p h hne) (not_lt.mpr hp.1)

theorem admitSet_subset (c : ℝ) :
    admitSet c ⊆ ⋃ q ∈ Qset c, endpointGuard q.reverse := by
  intro y hy
  simp only [admitSet, mem_iUnion] at hy
  obtain ⟨v, hv, hyv⟩ := hy
  obtain ⟨q0, hq0, r, hr⟩ := exists_stopped c v.reverse (by rwa [aClock_reverse])
  simp only [mem_iUnion]
  refine ⟨q0, hq0, ?_⟩
  have : v = r.reverse ++ q0.reverse := by
    rw [← List.reverse_append, hr, List.reverse_reverse]
  rw [this] at hyv
  exact guard_append_subset _ _ hyv

theorem real_ineq (c : ℝ) (hc : 1 ≤ c) (q : List Bool) (hq : c ≤ aClock q) :
    ((3 : ℝ) ^ oddCount q)⁻¹ ≤ (c ^ 2)⁻¹ * wt q := by
  have hc0 : 0 < c := by linarith
  have h3 : (0 : ℝ) < 3 ^ oddCount q := by positivity
  have h4' : (4 : ℝ) ^ q.length = ((2 : ℝ) ^ q.length) ^ 2 := by
    rw [← pow_mul, mul_comm, pow_mul]; norm_num
  have hr : aClock q ^ 2 * ((3 : ℝ) ^ oddCount q)⁻¹ = wt q := by
    unfold aClock wt
    rw [h4']
    field_simp
  have h4 : c ^ 2 ≤ aClock q ^ 2 := by nlinarith
  have h5 : 1 ≤ aClock q ^ 2 * (c ^ 2)⁻¹ := by
    rw [← div_eq_mul_inv]; exact (one_le_div (by positivity)).2 h4
  rw [← hr]
  have h6 : (0 : ℝ) ≤ ((3 : ℝ) ^ oddCount q)⁻¹ := by positivity
  calc ((3 : ℝ) ^ oddCount q)⁻¹ = 1 * ((3 : ℝ) ^ oddCount q)⁻¹ := (one_mul _).symm
    _ ≤ (aClock q ^ 2 * (c ^ 2)⁻¹) * ((3 : ℝ) ^ oddCount q)⁻¹ :=
        mul_le_mul_of_nonneg_right h5 h6
    _ = (c ^ 2)⁻¹ * (aClock q ^ 2 * ((3 : ℝ) ^ oddCount q)⁻¹) := by ring


theorem ennreal_inv_pow3 (S : ℕ) : ((3 : ℝ≥0∞) ^ S)⁻¹ = ENNReal.ofReal (((3 : ℝ) ^ S)⁻¹) := by
  rw [ENNReal.ofReal_inv_of_pos (by positivity), ENNReal.ofReal_pow (by norm_num)]
  simp

theorem oddCount_reverse (q : List Bool) : oddCount q.reverse = oddCount q := by
  simp [oddCount, List.count_reverse]

section Haar2

variable [MeasurableSpace ℤ_[3]] [BorelSpace ℤ_[3]] (μ : Measure ℤ_[3]) [μ.IsAddHaarMeasure]

theorem measure_admit (h1 : μ univ = 1) (c : ℝ) (hc : 1 ≤ c) :
    μ (admitSet c) ≤ ENNReal.ofReal ((c ^ 2)⁻¹) := by
  have hc0 : 0 < c := by linarith
  calc μ (admitSet c) ≤ μ (⋃ q ∈ Qset c, endpointGuard q.reverse) :=
        measure_mono (admitSet_subset c)
    _ ≤ ∑' q : Qset c, μ (endpointGuard q.1.reverse) :=
        measure_biUnion_le μ (Set.to_countable _) _
    _ ≤ ENNReal.ofReal ((c ^ 2)⁻¹) := by
      rw [ENNReal.tsum_eq_iSup_sum]
      refine iSup_le fun s => ?_
      have hterm : ∀ q : Qset c, μ (endpointGuard q.1.reverse) ≤
          ENNReal.ofReal ((c ^ 2)⁻¹ * wt q.1) := by
        intro q
        rw [measure_guard μ h1, oddCount_reverse, ennreal_inv_pow3]
        exact ENNReal.ofReal_le_ofReal (real_ineq c hc q.1 q.2.1)
      calc ∑ q ∈ s, μ (endpointGuard q.1.reverse)
          ≤ ∑ q ∈ s, ENNReal.ofReal ((c ^ 2)⁻¹ * wt q.1) := Finset.sum_le_sum fun q _ => hterm q
        _ = ENNReal.ofReal (∑ q ∈ s, (c ^ 2)⁻¹ * wt q.1) :=
            (ENNReal.ofReal_sum_of_nonneg fun q _ => by
              have := wt_nonneg q.1; positivity).symm
        _ ≤ ENNReal.ofReal ((c ^ 2)⁻¹) := by
          apply ENNReal.ofReal_le_ofReal
          rw [← Finset.mul_sum]
          have hk : ∑ q ∈ s, wt q.1 ≤ 1 := by
            have himg : ∑ q ∈ s, wt q.1 = ∑ q ∈ s.image Subtype.val, wt q :=
              (Finset.sum_image (fun a _ b _ h => Subtype.ext h)).symm
            rw [himg]
            apply kraft ((s.image Subtype.val).sup List.length)
            · intro q hq; exact Finset.le_sup (f := List.length) hq
            · intro p hp q hq hpq
              obtain ⟨p', _, rfl⟩ := Finset.mem_image.mp hp
              obtain ⟨q', _, rfl⟩ := Finset.mem_image.mp hq
              exact qset_prefix_free c p'.2 q'.2 hpq
          have : (0 : ℝ) ≤ (c ^ 2)⁻¹ := by positivity
          nlinarith

end Haar2

section Haar3

variable [MeasurableSpace ℤ_[3]] [BorelSpace ℤ_[3]] (μ : Measure ℤ_[3]) [μ.IsAddHaarMeasure]

theorem part_two (h1 : μ univ = 1) (c : ℝ) (hc : 1 ≤ c) (w : List Bool) :
    condMass μ w (admitSet c) ≤ ENNReal.ofReal (min 1 (3 ^ oddCount w * (c ^ 2)⁻¹)) := by
  have hw := measure_guard μ h1 w
  unfold condMass
  have hb1 : μ (admitSet c ∩ endpointGuard w) ≤ ENNReal.ofReal 1 * μ (endpointGuard w) := by
    rw [ENNReal.ofReal_one, one_mul]; exact measure_mono inter_subset_right
  have hb2 : μ (admitSet c ∩ endpointGuard w) ≤
      ENNReal.ofReal (3 ^ oddCount w * (c ^ 2)⁻¹) * μ (endpointGuard w) := by
    rw [hw, ennreal_inv_pow3, ← ENNReal.ofReal_mul (by positivity)]
    have : (3 : ℝ) ^ oddCount w * (c ^ 2)⁻¹ * ((3 : ℝ) ^ oddCount w)⁻¹ = (c ^ 2)⁻¹ := by
      field_simp
    rw [this]
    exact (measure_mono inter_subset_left).trans (measure_admit μ h1 c hc)
  rcases min_choice (1 : ℝ) (3 ^ oddCount w * (c ^ 2)⁻¹) with h | h
  · rw [h]; exact ENNReal.div_le_of_le_mul hb1
  · rw [h]; exact ENNReal.div_le_of_le_mul hb2

end Haar3

/-! ## Shortcut-map parity words -/

theorem collatzT_odd {x : ℕ} (h : x % 2 = 1) : 2 * collatzT x = 3 * x + 1 := by
  unfold collatzT; rw [if_neg (by omega)]; omega

theorem collatzT_even {x : ℕ} (h : x % 2 = 0) : 2 * collatzT x = x := by
  unfold collatzT; rw [if_pos h]; omega

theorem parityWord_zero (x : ℕ) : parityWord 0 x = [] := by simp [parityWord]

theorem parityWord_length (k x : ℕ) : (parityWord k x).length = k := by simp [parityWord]

theorem parityWord_succ_left (k x : ℕ) :
    parityWord (k + 1) x = decide (x % 2 = 1) :: parityWord k (collatzT x) := by
  unfold parityWord
  rw [List.range_succ_eq_map]
  simp only [List.map_cons, List.map_map, Function.iterate_zero, id_eq, List.cons.injEq,
    Function.comp_def, Function.iterate_succ_apply, true_and]
  exact ⟨rfl, rfl⟩

theorem parityWord_add (a b x : ℕ) :
    parityWord (a + b) x = parityWord a x ++ parityWord b (collatzT^[a] x) := by
  induction a generalizing x with
  | zero => simp [parityWord_zero]
  | succ a ih =>
    rw [Nat.succ_add, parityWord_succ_left, parityWord_succ_left, ih, Function.iterate_succ_apply]
    rfl

theorem iter_true : ∀ (k x m : ℕ), x + 1 = 2 ^ k * m →
    parityWord k x = List.replicate k true ∧ collatzT^[k] x + 1 = 3 ^ k * m := by
  intro k
  induction k with
  | zero => intro x m h; simp [parityWord_zero] at *; omega
  | succ k ih =>
    intro x m h
    have hN : x + 1 = 2 * (2 ^ k * m) := by rw [h]; ring
    have hx : x % 2 = 1 := by omega
    have hT := collatzT_odd hx
    obtain ⟨h1, h2⟩ := ih (collatzT x) (3 * m) (by
      have : collatzT x + 1 = 3 * (2 ^ k * m) := by omega
      rw [this]; ring)
    refine ⟨?_, ?_⟩
    · rw [parityWord_succ_left, h1, List.replicate_succ]
      simp [hx]
    · rw [Function.iterate_succ_apply, h2]; ring

theorem two_pow_dvd : ∀ (k x : ℕ), parityWord k x = List.replicate k true → 2 ^ k ∣ x + 1 := by
  intro k
  induction k with
  | zero => intro x _; simp
  | succ k ih =>
    intro x h
    rw [parityWord_succ_left, List.replicate_succ] at h
    obtain ⟨h1, h2⟩ := List.cons.inj h
    have hx : x % 2 = 1 := by simpa using h1
    obtain ⟨c, hc⟩ := ih (collatzT x) h2
    have hT := collatzT_odd hx
    have h3 : 2 ^ (k + 1) ∣ 3 * (x + 1) := ⟨c, by
      have : 3 * (x + 1) = 2 * (collatzT x + 1) := by omega
      rw [this, hc]; ring⟩
    exact (Nat.Coprime.pow_left (k + 1) (by norm_num : Nat.Coprime 2 3)).dvd_of_dvd_mul_left h3


/-! ## The counterexample family -/

theorem oddCount_append (a b : List Bool) : oddCount (a ++ b) = oddCount a + oddCount b := by
  simp [oddCount, List.count_append]

theorem oddCount_replicate_true (k : ℕ) : oddCount (List.replicate k true) = k := by
  simp [oddCount]

theorem wordC_replicate_append (k : ℕ) (w : List Bool) :
    wordC (List.replicate k true ++ w) = 2 ^ k * wordC w := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [List.replicate_succ, List.cons_append, wordC_cons, ih]
    simp only [if_true, zero_add]; ring

theorem invD_succ (e : ℕ) : invD (e + 1) = List.replicate e true ++ [false, true] := by
  simp [invD]

theorem wordC_wordD (e : ℕ) : wordC (wordD (e + 1)) = 2 ^ (e + 1) * 3 := by
  unfold wordD
  rw [wordC_replicate_append]
  congr 1

theorem wordC_invD (e : ℕ) : wordC (invD (e + 1)) = 2 ^ e * 3 := by
  rw [invD_succ, wordC_replicate_append]
  congr 1

theorem oddCount_wordD (D : ℕ) : oddCount (wordD D) = D := by
  simp [wordD, oddCount_append, oddCount_replicate_true, oddCount]

theorem oddCount_invD (e : ℕ) : oddCount (invD (e + 1)) = e + 1 := by
  rw [invD_succ]
  simp [oddCount_append, oddCount_replicate_true, oddCount]

theorem length_wordD (D : ℕ) : (wordD D).length = D + 2 := by simp [wordD]

theorem length_invD (e : ℕ) : (invD (e + 1)).length = e + 2 := by simp [invD_succ]

theorem parityWord_two (y : ℕ) :
    parityWord 2 y = [decide (y % 2 = 1), decide (collatzT y % 2 = 1)] := by
  rw [show (2 : ℕ) = 0 + 1 + 1 from rfl, parityWord_succ_left, parityWord_succ_left,
    parityWord_zero]


theorem counter (D : ℕ) (hD : 3 ≤ D) (n : ℕ) (hn : 0 < n) (hr : parityWord (D + 2) n = wordD D) :
    1 ≤ (n - 1) / 2 ∧ (n - 1) / 2 < n ∧
    parityWord (invD D).length ((n - 1) / 2) = invD D ∧
    Fmap (invD D) (((n - 1) / 2 : ℕ) + 1) = Fmap (wordD D) (n + 1) ∧
    ((2 : ℚ) ^ (invD D).length / 3 ^ oddCount (invD D)) /
      ((2 : ℚ) ^ (wordD D).length / 3 ^ oddCount (wordD D)) = 1 / 2 := by
  obtain ⟨e, rfl⟩ : ∃ e, D = e + 1 := ⟨D - 1, by omega⟩
  have he : 2 ≤ e := by omega
  unfold wordD at hr
  rw [show e + 1 + 2 = (e + 1) + 2 from rfl, parityWord_add] at hr
  obtain ⟨hr1, hr2⟩ := List.append_inj hr (by rw [parityWord_length, List.length_replicate])
  obtain ⟨m, hm⟩ := two_pow_dvd (e + 1) n hr1
  obtain ⟨-, hy⟩ := iter_true (e + 1) n m hm
  set y := collatzT^[e + 1] n with hydef
  rw [parityWord_two] at hr2
  obtain ⟨hy0, hy1⟩ := List.cons.inj hr2
  have hy1' := (List.cons.inj (List.cons.inj hr2).2).1
  have hy0' : y % 2 = 0 := by simpa using hy0
  have hTy : collatzT y % 2 = 0 := by simpa using hy1'
  have hT2 := collatzT_even hy0'
  set t := 3 ^ e * m with htdef
  have hyt : y + 1 = 3 * t := by rw [hy, htdef]; ring
  have ht4 : t % 4 = 3 := by omega
  have hP : n + 1 = 2 * (2 ^ e * m) := by rw [hm]; ring
  have hm0 : 0 < m := by
    rcases Nat.eq_zero_or_pos m with h | h
    · rw [h] at hm; omega
    · exact h
  have h2e : 4 ≤ 2 ^ e := by
    calc 4 = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ e := Nat.pow_le_pow_right (by norm_num) he
  have hPge : 4 ≤ 2 ^ e * m := by nlinarith
  have hu : (n - 1) / 2 + 1 = 2 ^ e * m := by omega
  obtain ⟨hu1, hu2⟩ := iter_true e ((n - 1) / 2) m hu
  set y' := collatzT^[e] ((n - 1) / 2) with hy'def
  have hyt' : y' + 1 = t := by rw [hu2, htdef]
  have e1 : y' % 2 = 0 := by omega
  have e2 : collatzT y' % 2 = 1 := by have := collatzT_even e1; omega
  refine ⟨by omega, by omega, ?_, ?_, ?_⟩
  · rw [length_invD, invD_succ, show e + 2 = e + 2 from rfl, parityWord_add, hu1, parityWord_two]
    simp
    exact ⟨e1, e2⟩
  · unfold Fmap
    rw [oddCount_invD, oddCount_wordD, wordC_invD, wordC_wordD, length_invD, length_wordD]
    have hc : ((((n - 1) / 2 : ℕ) : ℚ) + 1) = 2 ^ e * m := by exact_mod_cast hu
    have hc2 : ((n : ℚ) + 1) = 2 * (2 ^ e * m) := by exact_mod_cast hP
    rw [hc, hc2]
    push_cast
    field_simp
    ring
  · rw [length_invD, length_wordD, oddCount_invD, oddCount_wordD]
    field_simp
    ring


theorem guard_wordD_subset (e : ℕ) :
    endpointGuard (wordD (e + 1)) ⊆ endpointGuard (invD (e + 1)) := by
  intro y hy
  rw [mem_guard_iff] at hy ⊢
  rw [oddCount_wordD, wordC_wordD, length_wordD] at hy
  rw [oddCount_invD, wordC_invD, length_invD]
  refine (isUnit_two.dvd_mul_left).mp ?_
  convert hy using 1
  push_cast
  ring

section Haar4

variable [MeasurableSpace ℤ_[3]] [BorelSpace ℤ_[3]] (μ : Measure ℤ_[3]) [μ.IsAddHaarMeasure]

theorem mass_one (h1 : μ univ = 1) (e : ℕ) :
    condMass μ (wordD (e + 1)) (endpointGuard (invD (e + 1))) = 1 := by
  obtain ⟨a, ha⟩ := guard_eq_ball (wordD (e + 1))
  have hne : (endpointGuard (invD (e + 1)) ∩ endpointGuard (wordD (e + 1))).Nonempty := by
    refine ⟨a, guard_wordD_subset e ?_, ?_⟩
    · rw [ha]; show (3 : ℤ_[3]) ^ _ ∣ a - a; simp
    · rw [ha]; show (3 : ℤ_[3]) ^ _ ∣ a - a; simp
  rw [(part_one μ h1 (wordD (e + 1)) (invD (e + 1))).2 hne, oddCount_invD, oddCount_wordD,
    Nat.sub_self, pow_zero, inv_one]

end Haar4

theorem tendsto_aClock : Tendsto (fun D : ℕ => aClock (wordD D)) atTop atTop := by
  have : (fun D : ℕ => aClock (wordD D)) = fun D : ℕ => (1 / 4 : ℝ) * (3 / 2 : ℝ) ^ D := by
    funext D
    unfold aClock
    rw [oddCount_wordD, length_wordD, div_pow, pow_add]
    field_simp
    norm_num
  rw [this]
  exact (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1 : ℝ) < 3 / 2)).const_mul_atTop
    (by norm_num)

theorem claim : statement := by
  refine ⟨?_, ?_, tendsto_aClock⟩
  · intro _ _ μ hμ
    obtain ⟨hH, h1⟩ := hμ
    exact ⟨fun w v => part_one μ h1 w v,
      fun c hc => ⟨measure_admit μ h1 c hc, fun w => part_two μ h1 c hc w⟩⟩
  · intro D hD n hn hr
    obtain ⟨a, b, c, d, f⟩ := counter D hD n hn hr
    refine ⟨a, b, c, d, f, ?_⟩
    intro _ _ μ hμ
    obtain ⟨hH, h1⟩ := hμ
    obtain ⟨e, rfl⟩ : ∃ e, D = e + 1 := ⟨D - 1, by omega⟩
    exact mass_one μ h1 e

end Collatz.L3903
