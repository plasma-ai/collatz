/-
Collatz/SpinePotential/L1542_PositiveSourceHeightEnvelope/Proof.lean -- proof of
claim L1542.

Wiki claim: wiki/theory/spine_potential/L1542_positive_source_height_envelope
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Words: `wordC_append` is the composition law for numerators; `wordQ` is a
  unit residue whenever the odd count is positive (`wordQ_mem_units`), zeros
  appended divide the residue by two (`two_pow_mul_wordQ_replicate`), and two
  has order `2 * 3^(o-1)` modulo `3^o` (`order_two`, by lifting the exponent),
  so every unit is the residue of a word (`exists_word_residue`).
* Orbits: `two_pow_mul_iterate` is the affine identity of the actual
  itinerary `parWord n t`; the normalized completions `completion n t`
  are nondecreasing, constant between odd steps, and equal to `height`
  at the odd times (`completion_succ_odd`, `height_eq_completion`).
* Integer guard: `exists_source` solves `3^o r + C_w = 2^N q` over the
  integers, shows by induction on the word that `r` follows the itinerary `w`
  and ends at `q`, and that `r > 0` because nonpositive integers are forward
  invariant.
* Minimum identity: `envelope_le_height` (the lower bound through the actual
  prefix word), `exists_height_eq_envelope` (an attaining word and its source),
  `bellman_step` (the increment, via the wrap `k >= 0` of the last odd symbol).
* Escape: a bounded completion forbids a repeated state (`not_repeat_of_bounded`),
  hence forces divergence (`diverges_of_bounded`); on a divergent orbit the
  finite-prefix carry bound of L6000 bounds the completion
  (`completion_le_of_diverges`). A bounded envelope has a source attaining it
  infinitely often (`exists_frequent_source`), giving divergence and the limit
  identity.
-/
import Collatz.SpinePotential.L1542_PositiveSourceHeightEnvelope.Statement
import Collatz.ModelsComputation.L6000_FinitePrefixReciprocalBound.Statement
import Collatz.ModelsComputation.L6000_FinitePrefixReciprocalBound.Proof
import Mathlib

namespace Collatz.L1542

open Filter

/-! ## Words -/

theorem wordC_append (u v : List Bool) :
    wordC (u ++ v) = 3 ^ v.count true * wordC u + 2 ^ u.length * wordC v := by
  induction u with
  | nil => simp [wordC]
  | cons a u ih =>
    cases a <;> simp [wordC, ih, List.count_append, pow_add, pow_succ] <;> ring

theorem wordC_eq_zero_of_count {w : List Bool} (h : w.count true = 0) : wordC w = 0 := by
  induction w with
  | nil => rfl
  | cons a w ih =>
    cases a
    · simp only [List.count_cons] at h
      simp [wordC, ih (by simpa using h)]
    · simp at h

theorem wordC_replicate_false (e : ℕ) : wordC (List.replicate e false) = 0 :=
  wordC_eq_zero_of_count (by simp [List.count_replicate])

theorem not_three_dvd_wordC {w : List Bool} (h : 1 ≤ w.count true) : ¬ 3 ∣ wordC w := by
  induction w with
  | nil => simp at h
  | cons a w ih =>
    cases a
    · have h' : 1 ≤ w.count true := by simpa using h
      simp only [wordC]
      intro hd
      exact ih h' (by omega)
    · by_cases ho : w.count true = 0
      · simp [wordC, ho, wordC_eq_zero_of_count ho]
      · have h' : 1 ≤ w.count true := Nat.one_le_iff_ne_zero.mpr ho
        simp only [wordC]
        intro hd
        have h3 : 3 ∣ 3 ^ w.count true := dvd_pow_self 3 ho
        have : 3 ∣ 2 * wordC w := (Nat.dvd_add_right h3).mp hd
        have := (Nat.Coprime.dvd_of_dvd_mul_left (by norm_num : Nat.Coprime 3 2) this)
        exact ih h' this

theorem wordC_pos {w : List Bool} (h : 1 ≤ w.count true) : 0 < wordC w := by
  rcases Nat.eq_zero_or_pos (wordC w) with h0 | h0
  · exact absurd (by rw [h0]; exact dvd_zero 3) (not_three_dvd_wordC h)
  · exact h0

theorem modEq_mul_add_self (a d m : ℕ) : a * (d + m) ≡ a * d [MOD m] := by
  unfold Nat.ModEq
  rw [mul_add, mul_comm a m]
  exact Nat.add_mul_mod_self_left _ _ _

theorem coprime_two_three (N o : ℕ) : Nat.Coprime (2 ^ N) (3 ^ o) :=
  Nat.Coprime.pow _ _ (by norm_num)

theorem exists_wordQ_set (w : List Bool) :
    ∃ q, 0 < q ∧ 2 ^ w.length * q ≡ wordC w [MOD 3 ^ w.count true] := by
  obtain ⟨m, -, hm⟩ := Nat.exists_mul_mod_eq_of_coprime (wordC w)
    (coprime_two_three w.length (w.count true)) (by positivity)
  refine ⟨m + 3 ^ w.count true, by positivity, ?_⟩
  exact (modEq_mul_add_self _ _ _).trans hm

theorem wordQ_spec (w : List Bool) :
    0 < wordQ w ∧ 2 ^ w.length * wordQ w ≡ wordC w [MOD 3 ^ w.count true] :=
  Nat.sInf_mem (exists_wordQ_set w)

theorem wordQ_le {w : List Bool} {y : ℕ} (hy : 0 < y)
    (h : 2 ^ w.length * y ≡ wordC w [MOD 3 ^ w.count true]) : wordQ w ≤ y :=
  Nat.sInf_le ⟨hy, h⟩

theorem wordQ_eq {w : List Bool} {q : ℕ} (hq : 0 < q) (hq' : q < 3 ^ w.count true)
    (h : 2 ^ w.length * q ≡ wordC w [MOD 3 ^ w.count true]) : wordQ w = q := by
  obtain ⟨h0, h1⟩ := wordQ_spec w
  have hle := wordQ_le hq h
  have h2 : wordQ w ≡ q [MOD 3 ^ w.count true] :=
    Nat.ModEq.cancel_left_of_coprime (coprime_two_three _ _).symm.gcd_eq_one (h1.trans h.symm)
  exact Nat.ModEq.eq_of_lt_of_lt h2 (lt_of_le_of_lt hle hq') hq'

theorem wordQ_mem_units {w : List Bool} (hw : 1 ≤ w.count true) :
    wordQ w ∈ unitResidues (w.count true) := by
  obtain ⟨h0, h1⟩ := wordQ_spec w
  have h3 : 3 ∣ 3 ^ w.count true := dvd_pow_self 3 (by omega)
  have hno : ¬ 3 ∣ wordQ w := by
    intro hd
    apply not_three_dvd_wordC hw
    have h4 : 2 ^ w.length * wordQ w ≡ wordC w [MOD 3] := h1.of_dvd h3
    have h5 : 2 ^ w.length * wordQ w ≡ 0 [MOD 3] :=
      Nat.modEq_zero_iff_dvd.mpr (Dvd.dvd.mul_left hd _)
    exact Nat.modEq_zero_iff_dvd.mp (h4.symm.trans h5)
  have hcop : Nat.Coprime (3 ^ w.count true) (wordQ w) :=
    Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr hno)
  have hlt : wordQ w < 3 ^ w.count true := by
    by_contra hge
    push Not at hge
    have hne : wordQ w ≠ 3 ^ w.count true := fun h => hno (h ▸ h3)
    have hgt : 3 ^ w.count true < wordQ w := lt_of_le_of_ne hge (Ne.symm hne)
    obtain ⟨d, hd⟩ : ∃ d, wordQ w = d + 3 ^ w.count true := ⟨wordQ w - 3 ^ w.count true, by omega⟩
    have hmod : 2 ^ w.length * d ≡ wordC w [MOD 3 ^ w.count true] :=
      (modEq_mul_add_self _ _ _).symm.trans (hd ▸ h1)
    have hdpos : 0 < d := by omega
    have := wordQ_le hdpos hmod
    have : 0 < 3 ^ w.count true := by positivity
    omega
  simp only [unitResidues, Finset.mem_filter, Finset.mem_range]
  exact ⟨hlt, hcop⟩

theorem count_append_replicate_false (w : List Bool) (e : ℕ) :
    (w ++ List.replicate e false).count true = w.count true := by
  simp [List.count_append, List.count_replicate]

theorem wordC_append_replicate_false (w : List Bool) (e : ℕ) :
    wordC (w ++ List.replicate e false) = wordC w := by
  rw [wordC_append, wordC_replicate_false]
  simp [List.count_replicate]

theorem two_pow_mul_wordQ_replicate (w : List Bool) (e : ℕ) :
    2 ^ e * wordQ (w ++ List.replicate e false) ≡ wordQ w [MOD 3 ^ w.count true] := by
  obtain ⟨-, h1⟩ := wordQ_spec (w ++ List.replicate e false)
  obtain ⟨-, h0⟩ := wordQ_spec w
  rw [count_append_replicate_false, wordC_append_replicate_false, List.length_append,
    List.length_replicate, pow_add] at h1
  have h2 : 2 ^ w.length * (2 ^ e * wordQ (w ++ List.replicate e false)) ≡
      2 ^ w.length * wordQ w [MOD 3 ^ w.count true] := by
    rw [← mul_assoc]; exact h1.trans h0.symm
  exact Nat.ModEq.cancel_left_of_coprime (coprime_two_three _ _).symm.gcd_eq_one h2

/-! ## The order of two modulo `3^o` and the reachable residues -/

theorem order_two {o m : ℕ} (ho : 1 ≤ o) (hm : 0 < m) (h : 2 ^ m ≡ 1 [MOD 3 ^ o]) :
    2 * 3 ^ (o - 1) ∣ m := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have h3 : 2 ^ m ≡ 1 [MOD 3] := h.of_dvd (dvd_pow_self 3 (by omega))
  have hfour : ∀ k : ℕ, 4 ^ k % 3 = 1 := fun k => by
    rw [Nat.pow_mod]; simp
  obtain ⟨k, hk⟩ : Even m := by
    rcases Nat.even_or_odd m with he | ho'
    · exact he
    · exfalso
      obtain ⟨k, rfl⟩ := ho'
      have : 2 ^ (2 * k + 1) = 2 * 4 ^ k := by rw [pow_succ, pow_mul]; norm_num; ring
      rw [this] at h3
      unfold Nat.ModEq at h3
      have := hfour k
      omega
  have hk0 : k ≠ 0 := by omega
  have h4 : 4 ^ k ≡ 1 [MOD 3 ^ o] := by
    have : (4 : ℕ) ^ k = 2 ^ m := by rw [hk, ← two_mul, pow_mul]; norm_num
    rw [this]; exact h
  have hd : 3 ^ o ∣ 4 ^ k - 1 := by
    have := (Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ (by norm_num))).mp h4.symm
    exact this
  have hlte := padicValNat.pow_sub_pow (p := 3) (by decide : Odd 3) (x := 4) (y := 1)
    (by norm_num) (by norm_num) (by norm_num) hk0
  rw [one_pow] at hlte
  have hne : 4 ^ k - 1 ≠ 0 := by
    have : 1 < 4 ^ k := Nat.one_lt_pow hk0 (by norm_num)
    omega
  have hle : o ≤ padicValNat 3 (4 ^ k - 1) := (padicValNat_dvd_iff_le hne).mp hd
  have h31 : padicValNat 3 (4 - 1) = 1 := by norm_num
  have hle2 : o - 1 ≤ padicValNat 3 k := by omega
  have : 3 ^ (o - 1) ∣ k := (padicValNat_dvd_iff_le hk0).mpr hle2
  rw [hk, ← two_mul]
  exact Nat.mul_dvd_mul_left 2 this

theorem card_unitResidues {o : ℕ} (ho : 1 ≤ o) : (unitResidues o).card = 2 * 3 ^ (o - 1) := by
  have := Nat.totient_prime_pow Nat.prime_three (by omega : 0 < o)
  rw [Nat.totient_eq_card_coprime] at this
  rw [unitResidues, this]; ring

theorem exists_pow_two_mod {o c : ℕ} (ho : 1 ≤ o) (hc : c ∈ unitResidues o) :
    ∃ e, 2 ^ e % 3 ^ o = c := by
  set φ := 2 * 3 ^ (o - 1) with hφ
  have hφpos : 0 < φ := by positivity
  have hmaps : ∀ e ∈ Finset.range φ, 2 ^ e % 3 ^ o ∈ unitResidues o := by
    intro e _
    simp only [unitResidues, Finset.mem_filter, Finset.mem_range]
    refine ⟨Nat.mod_lt _ (by positivity), ?_⟩
    have hcop : Nat.Coprime (3 ^ o) (2 ^ e) := (coprime_two_three e o).symm
    unfold Nat.Coprime at hcop ⊢
    rw [Nat.gcd_rec, Nat.gcd_comm] at hcop
    rw [Nat.gcd_comm] at hcop
    rw [← hcop]
    exact Nat.gcd_comm _ _
  have key : ∀ a b : ℕ, a < b → b < φ → 2 ^ a % 3 ^ o = 2 ^ b % 3 ^ o → False := by
    intro a b hlt hb hab
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt hlt
    have h1 : 2 ^ a * 2 ^ (d + 1) ≡ 2 ^ a * 1 [MOD 3 ^ o] := by
      rw [← pow_add, mul_one]
      exact hab.symm
    have h2 : 2 ^ (d + 1) ≡ 1 [MOD 3 ^ o] :=
      Nat.ModEq.cancel_left_of_coprime (coprime_two_three a o).symm.gcd_eq_one h1
    have := order_two ho (by omega) h2
    have := Nat.le_of_dvd (by omega) this
    omega
  have hinj : Set.InjOn (fun e => 2 ^ e % 3 ^ o) (Finset.range φ : Set ℕ) := by
    intro a ha b hb hab
    simp only [Finset.coe_range, Set.mem_Iio] at ha hb
    rcases lt_trichotomy a b with h | h | h
    · exact (key a b h hb hab).elim
    · exact h
    · exact (key b a h ha hab.symm).elim
  have himg : (Finset.range φ).image (fun e => 2 ^ e % 3 ^ o) = unitResidues o := by
    apply Finset.eq_of_subset_of_card_le
    · intro x hx
      obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp hx
      exact hmaps e he
    · rw [Finset.card_image_of_injOn hinj, Finset.card_range, card_unitResidues ho]
  rw [← himg] at hc
  obtain ⟨e, -, he⟩ := Finset.mem_image.mp hc
  exact ⟨e, he⟩

theorem exists_word_residue {o u : ℕ} (ho : 1 ≤ o) (hu : u ∈ unitResidues o) :
    ∃ w : List Bool, w.count true = o ∧ wordQ w = u := by
  have hcw : (List.replicate o true).count true = o := by simp
  set w0 := List.replicate o true with hw0
  have hs := wordQ_mem_units (w := w0) (by omega)
  rw [hcw] at hs
  obtain ⟨hs0, hs1⟩ := wordQ_spec w0
  rw [hcw] at hs1
  obtain ⟨eu, heu⟩ := exists_pow_two_mod ho hu
  obtain ⟨es, hes⟩ := exists_pow_two_mod ho hs
  have hφ : 2 ^ (2 * 3 ^ (o - 1)) ≡ 1 [MOD 3 ^ o] := by
    have := Nat.ModEq.pow_totient (Nat.Coprime.pow_right o (by norm_num : Nat.Coprime 2 3))
    rwa [Nat.totient_prime_pow Nat.prime_three (by omega : 0 < o),
      show 3 ^ (o - 1) * (3 - 1) = 2 * 3 ^ (o - 1) by ring] at this
  have hu_lt : u < 3 ^ o := (Finset.mem_filter.mp hu).1 |> Finset.mem_range.mp
  have hu_pos : 0 < u := by
    rcases Nat.eq_zero_or_pos u with h | h
    · exfalso
      have h0 : Nat.gcd (3 ^ o) 0 = 1 := h ▸ (Finset.mem_filter.mp hu).2
      have h1 : 3 ^ o = 1 := by rwa [Nat.gcd_zero_right] at h0
      have : 3 ^ 1 ≤ 3 ^ o := Nat.pow_le_pow_right (by norm_num) ho
      omega
    · exact h
  have hlen : w0.length = o := by simp [hw0]
  rw [hlen] at hs1
  have hu2 : 2 ^ eu ≡ u [MOD 3 ^ o] := by
    unfold Nat.ModEq; rw [heu, Nat.mod_eq_of_lt hu_lt]
  have hs2 : 2 ^ es ≡ wordQ w0 [MOD 3 ^ o] := by
    unfold Nat.ModEq; rw [hes, Nat.mod_eq_of_lt (Finset.mem_range.mp (Finset.mem_filter.mp hs).1)]
  have hφpos : 1 ≤ 2 * 3 ^ (o - 1) := Nat.succ_le_of_lt (by positivity)
  have hkey : 2 ^ (es + (2 * 3 ^ (o - 1) - 1) * eu) * u ≡ wordQ w0 [MOD 3 ^ o] := by
    have h1 : 2 ^ (es + (2 * 3 ^ (o - 1) - 1) * eu) * 2 ^ eu ≡ 2 ^ es [MOD 3 ^ o] := by
      rw [← pow_add]
      have : es + (2 * 3 ^ (o - 1) - 1) * eu + eu = es + 2 * 3 ^ (o - 1) * eu := by
        zify [hφpos]; ring
      rw [this, pow_add, pow_mul]
      calc 2 ^ es * (2 ^ (2 * 3 ^ (o - 1))) ^ eu ≡ 2 ^ es * 1 ^ eu [MOD 3 ^ o] :=
            Nat.ModEq.mul_left _ (hφ.pow _)
        _ = 2 ^ es := by simp
    exact ((Nat.ModEq.mul_left _ hu2.symm).trans h1).trans hs2
  refine ⟨w0 ++ List.replicate (es + (2 * 3 ^ (o - 1) - 1) * eu) false,
    by rw [count_append_replicate_false, hcw], ?_⟩
  apply wordQ_eq hu_pos
  · rw [count_append_replicate_false, hcw]; exact hu_lt
  · rw [count_append_replicate_false, hcw, wordC_append_replicate_false, List.length_append,
      List.length_replicate, List.length_replicate, pow_add, mul_assoc]
    exact (Nat.ModEq.mul_left _ hkey).trans hs1

/-! ## The envelope as a minimum over unit residues -/

theorem ell_spec {o u : ℕ} (ho : 1 ≤ o) (hu : u ∈ unitResidues o) :
    ∃ w : List Bool, w.length = ell o u ∧ w.count true = o ∧ wordQ w = u := by
  obtain ⟨w, hw1, hw2⟩ := exists_word_residue ho hu
  exact Nat.sInf_mem (s := {N : ℕ | ∃ w : List Bool, w.length = N ∧ w.count true = o ∧ wordQ w = u})
    ⟨w.length, w, rfl, hw1, hw2⟩

theorem ell_le {o u : ℕ} {w : List Bool} (hc : w.count true = o) (hq : wordQ w = u) :
    ell o u ≤ w.length :=
  Nat.sInf_le ⟨w, rfl, hc, hq⟩

theorem one_mem_unitResidues {o : ℕ} (ho : 1 ≤ o) : 1 ∈ unitResidues o := by
  simp only [unitResidues, Finset.mem_filter, Finset.mem_range]
  refine ⟨?_, Nat.coprime_one_right _⟩
  have : 3 ^ 1 ≤ 3 ^ o := Nat.pow_le_pow_right (by norm_num) ho
  omega

theorem envelope_le {o u : ℕ} (hu : u ∈ unitResidues o) :
    envelope o ≤ (2 : ℝ) ^ ell o u * u / 3 ^ o :=
  csInf_le ((Set.Finite.image _ (Finset.finite_toSet _)).bddBelow) ⟨u, hu, rfl⟩

theorem exists_envelope_eq {o : ℕ} (ho : 1 ≤ o) :
    ∃ u ∈ unitResidues o, envelope o = (2 : ℝ) ^ ell o u * u / 3 ^ o := by
  have hne : ((fun q : ℕ => (2 : ℝ) ^ ell o q * q / 3 ^ o) '' (unitResidues o : Set ℕ)).Nonempty :=
    ⟨_, 1, one_mem_unitResidues ho, rfl⟩
  obtain ⟨u, hu, h⟩ := Set.Nonempty.csInf_mem hne (Set.Finite.image _ (Finset.finite_toSet _))
  exact ⟨u, hu, h.symm⟩

/-! ## Orbits and itineraries -/

theorem oddBefore_succ (n t : ℕ) :
    oddBefore n (t + 1) = oddBefore n t + collatzT^[t] n % 2 := by
  unfold oddBefore
  rw [Finset.range_add_one, Finset.filter_insert]
  have := Nat.mod_two_eq_zero_or_one (collatzT^[t] n)
  split_ifs with h <;>
    [rw [Finset.card_insert_of_notMem (by simp)]; skip] <;> omega

theorem oddBefore_mono (n : ℕ) : Monotone (oddBefore n) :=
  monotone_nat_of_le_succ fun t => by rw [oddBefore_succ]; omega

theorem two_mul_collatzT (x : ℕ) : 2 * collatzT x = 3 ^ (x % 2) * x + x % 2 := by
  have := Nat.mod_two_eq_zero_or_one x
  rcases this with h | h
  · rw [collatzT_of_even h, h]; omega
  · rw [collatzT_of_odd h, h]; omega

theorem iterate_pos {n : ℕ} (hn : 0 < n) (t : ℕ) : 0 < collatzT^[t] n := by
  induction t with
  | zero => exact hn
  | succ t ih =>
    rw [Function.iterate_succ_apply']
    have := two_mul_collatzT (collatzT^[t] n)
    have : 0 < 3 ^ (collatzT^[t] n % 2) * collatzT^[t] n := by positivity
    omega

/-- The actual itinerary of `n`: its first `t` parities, chronologically. -/
def parWord (n t : ℕ) : List Bool :=
  (List.range t).map (fun i => decide (collatzT^[i] n % 2 = 1))

theorem length_parWord (n t : ℕ) : (parWord n t).length = t := by simp [parWord]

theorem parWord_succ (n t : ℕ) :
    parWord n (t + 1) = parWord n t ++ [decide (collatzT^[t] n % 2 = 1)] := by
  simp [parWord, List.range_succ]

theorem count_parWord (n t : ℕ) : (parWord n t).count true = oddBefore n t := by
  induction t with
  | zero => simp [parWord, oddBefore]
  | succ t ih =>
    rw [parWord_succ, List.count_append, ih, oddBefore_succ]
    have := Nat.mod_two_eq_zero_or_one (collatzT^[t] n)
    rcases this with h | h <;> simp [h]

theorem two_pow_mul_iterate (n t : ℕ) :
    2 ^ t * collatzT^[t] n = 3 ^ oddBefore n t * n + wordC (parWord n t) := by
  induction t with
  | zero => simp [oddBefore, parWord, wordC]
  | succ t ih =>
    have hb := Nat.mod_two_eq_zero_or_one (collatzT^[t] n)
    have h2 := two_mul_collatzT (collatzT^[t] n)
    rw [Function.iterate_succ_apply', parWord_succ, wordC_append, oddBefore_succ]
    rcases hb with h | h
    · have h2' : 2 * collatzT (collatzT^[t] n) = collatzT^[t] n := by simpa [h] using h2
      have : 2 ^ (t + 1) * collatzT (collatzT^[t] n) = 2 ^ t * collatzT^[t] n := by
        rw [pow_succ]
        calc _ = 2 ^ t * (2 * collatzT (collatzT^[t] n)) := by ring
          _ = _ := by rw [h2']
      rw [this, ih]; simp [h, wordC]
    · have h2' : 2 * collatzT (collatzT^[t] n) = 3 * collatzT^[t] n + 1 := by simpa [h] using h2
      have : 2 ^ (t + 1) * collatzT (collatzT^[t] n) = 2 ^ t * (3 * collatzT^[t] n + 1) := by
        rw [pow_succ]
        calc _ = 2 ^ t * (2 * collatzT (collatzT^[t] n)) := by ring
          _ = _ := by rw [h2']
      rw [this]
      simp [h, wordC, pow_succ, length_parWord]
      nlinarith [ih]

/-! ## The integer guard -/

/-- The shortcut map on the integers. -/
def Tz (x : ℤ) : ℤ := if x % 2 = 0 then x / 2 else (3 * x + 1) / 2

theorem Tz_natCast (n : ℕ) : Tz (n : ℤ) = ((collatzT n : ℕ) : ℤ) := by
  unfold Tz collatzT
  split_ifs <;> omega

theorem Tz_iterate_natCast (n t : ℕ) : Tz^[t] (n : ℤ) = ((collatzT^[t] n : ℕ) : ℤ) := by
  induction t with
  | zero => rfl
  | succ t ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih, Tz_natCast]

theorem Tz_nonpos {x : ℤ} (h : x ≤ 0) : Tz x ≤ 0 := by
  unfold Tz; split_ifs <;> omega

theorem Tz_iterate_nonpos {x : ℤ} (h : x ≤ 0) (t : ℕ) : Tz^[t] x ≤ 0 := by
  induction t with
  | zero => exact h
  | succ t ih => rw [Function.iterate_succ_apply']; exact Tz_nonpos ih

/-- The itinerary of an integer under `Tz`. -/
def parWordZ (r : ℤ) (t : ℕ) : List Bool :=
  (List.range t).map (fun i => decide (Tz^[i] r % 2 = 1))

theorem parWordZ_succ (r : ℤ) (t : ℕ) :
    parWordZ r (t + 1) = decide (r % 2 = 1) :: parWordZ (Tz r) t := by
  simp [parWordZ, List.range_succ_eq_map, Function.iterate_succ_apply, Function.comp_def]
  exact ⟨rfl, fun _ _ => rfl⟩

theorem parWordZ_natCast (n t : ℕ) : parWordZ (n : ℤ) t = parWord n t := by
  unfold parWordZ parWord
  apply List.map_congr_left
  intro i _
  rw [Tz_iterate_natCast]
  simp only [decide_eq_decide]
  omega

theorem odd_three_pow_mul_even {k : ℕ} {a : ℤ} (h : Even ((3 : ℤ) ^ k * a)) : Even a := by
  rcases Int.even_mul.mp h with h | h
  · exfalso
    have : Even (3 : ℤ) := (Int.even_pow.mp h).1
    revert this; decide
  · exact h

/-- Solving the affine equation over the integers: the solution follows the
itinerary of the word and ends at `q`. -/
theorem source_aux : ∀ (w : List Bool) (r q : ℤ),
    3 ^ w.count true * r + (wordC w : ℤ) = 2 ^ w.length * q →
      parWordZ r w.length = w ∧ Tz^[w.length] r = q := by
  intro w
  induction w with
  | nil =>
    intro r q h
    simp [wordC] at h
    simp [parWordZ, h]
  | cons a w ih =>
    intro r q h
    cases a
    · have hc : (false :: w).count true = w.count true := by simp
      have hC : wordC (false :: w) = 2 * wordC w := rfl
      rw [hc, hC, List.length_cons] at h
      push_cast at h
      have heven : Even r := by
        have : Even ((3 : ℤ) ^ w.count true * r) := ⟨2 ^ w.length * q - wordC w, by
          rw [pow_succ] at h; linarith⟩
        exact odd_three_pow_mul_even this
      obtain ⟨r1, hr1⟩ := heven
      have hTz : Tz r = r1 := by unfold Tz; split_ifs <;> omega
      have := ih r1 q (by
        rw [pow_succ] at h
        rw [hr1] at h
        linarith)
      refine ⟨?_, ?_⟩
      · rw [List.length_cons, parWordZ_succ, hTz, this.1]
        simp [hr1]
        omega
      · rw [List.length_cons, Function.iterate_succ_apply, hTz]; exact this.2
    · have hc : (true :: w).count true = w.count true + 1 := by simp
      have hC : wordC (true :: w) = 3 ^ w.count true + 2 * wordC w := rfl
      rw [hc, hC, List.length_cons] at h
      push_cast at h
      have hodd : Even (3 * r + 1) := by
        have : Even ((3 : ℤ) ^ w.count true * (3 * r + 1)) := ⟨2 ^ w.length * q - wordC w, by
          simp only [pow_succ] at h; linear_combination h⟩
        exact odd_three_pow_mul_even this
      obtain ⟨m, hm⟩ := hodd
      have hr : r % 2 = 1 := by omega
      have hTz : Tz r = m := by unfold Tz; split_ifs <;> omega
      have := ih m q (by
        have h4 : (2 : ℤ) * (3 ^ w.count true * m + wordC w) = 2 * (2 ^ w.length * q) := by
          simp only [pow_succ] at h
          linear_combination h - (3 : ℤ) ^ w.count true * hm
        exact mul_left_cancel₀ two_ne_zero h4)
      refine ⟨?_, ?_⟩
      · rw [List.length_cons, parWordZ_succ, hTz, this.1]
        simp [hr]
      · rw [List.length_cons, Function.iterate_succ_apply, hTz]; exact this.2

theorem exists_source {w : List Bool} {q : ℕ} (hq : 0 < q)
    (h : 2 ^ w.length * q ≡ wordC w [MOD 3 ^ w.count true]) :
    ∃ r : ℕ, 1 ≤ r ∧ parWord r w.length = w ∧ collatzT^[w.length] r = q := by
  obtain ⟨k, hk⟩ := (Nat.modEq_iff_dvd.mp h)
  have hr := source_aux w (-k) q (by push_cast at hk ⊢; linarith)
  have hpos : 0 < -k := by
    by_contra hle
    push Not at hle
    have := Tz_iterate_nonpos hle w.length
    rw [hr.2] at this
    exact absurd this (by exact_mod_cast not_le.mpr hq)
  obtain ⟨r, hr0⟩ := Int.eq_ofNat_of_zero_le hpos.le
  refine ⟨r, by omega, ?_, ?_⟩
  · rw [← parWordZ_natCast, ← hr0]; exact hr.1
  · have := hr.2
    rw [hr0, Tz_iterate_natCast] at this
    exact_mod_cast this

theorem oddBefore_le (n t : ℕ) : oddBefore n t ≤ t := by
  unfold oddBefore
  calc _ ≤ (Finset.range t).card := Finset.card_filter_le _ _
    _ = t := Finset.card_range t

theorem exists_odd_after {n : ℕ} (hn : 0 < n) (t0 : ℕ) :
    ∃ t, t0 ≤ t ∧ collatzT^[t] n % 2 = 1 := by
  by_contra hcon
  push Not at hcon
  have hk : ∀ k, 2 ^ k * collatzT^[t0 + k] n = collatzT^[t0] n := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      have hev : collatzT^[t0 + k] n % 2 = 0 := by
        have := hcon (t0 + k) (by omega); omega
      have h2 := two_mul_collatzT (collatzT^[t0 + k] n)
      rw [hev] at h2
      simp only [pow_zero, one_mul, add_zero] at h2
      rw [← add_assoc, Function.iterate_succ_apply']
      calc 2 ^ (k + 1) * collatzT (collatzT^[t0 + k] n)
          = 2 ^ k * (2 * collatzT (collatzT^[t0 + k] n)) := by ring
        _ = 2 ^ k * collatzT^[t0 + k] n := by rw [h2]
        _ = _ := ih
  have hpos := iterate_pos hn (t0 + collatzT^[t0] n)
  have h1 := hk (collatzT^[t0] n)
  have h2 : 2 ^ collatzT^[t0] n ≤ collatzT^[t0] n := by
    calc 2 ^ collatzT^[t0] n = 2 ^ collatzT^[t0] n * 1 := (mul_one _).symm
      _ ≤ 2 ^ collatzT^[t0] n * collatzT^[t0 + collatzT^[t0] n] n := Nat.mul_le_mul_left _ hpos
      _ = _ := h1
  exact absurd (Nat.lt_two_pow_self (n := collatzT^[t0] n)) (not_lt.mpr h2)

theorem oddBefore_add_eq (n t0 k : ℕ) (h : ∀ i < k, collatzT^[t0 + i] n % 2 = 0) :
    oddBefore n (t0 + k) = oddBefore n t0 := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [← add_assoc, oddBefore_succ, ih (fun i hi => h i (by omega)), h k (by omega)]
    rfl

theorem exists_oddBefore_eq {n : ℕ} (hn : 0 < n) (o : ℕ) : ∃ t, oddBefore n t = o := by
  induction o with
  | zero => exact ⟨0, by simp [oddBefore]⟩
  | succ o ih =>
    obtain ⟨t0, h0⟩ := ih
    have hex := exists_odd_after hn t0
    classical
    set s := Nat.find hex with hs
    obtain ⟨hs1, hs2⟩ := Nat.find_spec hex
    have hmin : ∀ i, t0 ≤ i → i < s → collatzT^[i] n % 2 = 0 := by
      intro i hi his
      have := Nat.find_min hex his
      have h3 := Nat.mod_two_eq_zero_or_one (collatzT^[i] n)
      by_contra hne
      exact this ⟨hi, by omega⟩
    obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le hs1
    have hb : oddBefore n s = o := by
      have hk' : s = t0 + k := hk
      rw [hk', oddBefore_add_eq n t0 k (fun i hi => hmin (t0 + i) (by omega) (by omega)), h0]
    exact ⟨s + 1, by rw [oddBefore_succ, hb, hs2]⟩

theorem oddTime_spec {n : ℕ} (hn : 0 < n) (o : ℕ) : oddBefore n (oddTime o n) = o :=
  Nat.sInf_mem (s := {t : ℕ | oddBefore n t = o}) (exists_oddBefore_eq hn o)

theorem oddTime_le {n o t : ℕ} (h : oddBefore n t = o) : oddTime o n ≤ t :=
  Nat.sInf_le h

theorem le_oddTime {n : ℕ} (hn : 0 < n) (o : ℕ) : o ≤ oddTime o n := by
  have := oddBefore_le n (oddTime o n)
  rwa [oddTime_spec hn] at this

/-! ## The normalized completions -/

theorem completion_zero (n : ℕ) : completion n 0 = n := by
  simp [completion, oddBefore]

theorem completion_succ_even {n t : ℕ} (h : collatzT^[t] n % 2 = 0) :
    completion n (t + 1) = completion n t := by
  have h2 : (2 : ℝ) * (collatzT (collatzT^[t] n) : ℝ) = (collatzT^[t] n : ℝ) := by
    have := two_mul_collatzT (collatzT^[t] n)
    rw [h] at this
    exact_mod_cast (by simpa using this : 2 * collatzT (collatzT^[t] n) = collatzT^[t] n)
  unfold completion
  rw [oddBefore_succ, h, add_zero, Function.iterate_succ_apply', pow_succ]
  calc (2 : ℝ) ^ t * 2 * (collatzT (collatzT^[t] n) : ℝ) / 3 ^ oddBefore n t
      = 2 ^ t * (2 * (collatzT (collatzT^[t] n) : ℝ)) / 3 ^ oddBefore n t := by ring
    _ = _ := by rw [h2]

theorem completion_succ_odd {n t : ℕ} (h : collatzT^[t] n % 2 = 1) :
    completion n (t + 1) = completion n t + 2 ^ t / 3 ^ (oddBefore n t + 1) := by
  have h2 : (2 : ℝ) * (collatzT (collatzT^[t] n) : ℝ) = 3 * (collatzT^[t] n : ℝ) + 1 := by
    have := two_mul_collatzT (collatzT^[t] n)
    rw [h] at this
    exact_mod_cast (by simpa using this : 2 * collatzT (collatzT^[t] n) = 3 * collatzT^[t] n + 1)
  unfold completion
  rw [oddBefore_succ, h, Function.iterate_succ_apply', pow_succ]
  have h3 : (3 : ℝ) ^ oddBefore n t ≠ 0 := by positivity
  calc (2 : ℝ) ^ t * 2 * (collatzT (collatzT^[t] n) : ℝ) / 3 ^ (oddBefore n t + 1)
      = 2 ^ t * (2 * (collatzT (collatzT^[t] n) : ℝ)) / 3 ^ (oddBefore n t + 1) := by ring
    _ = _ := by rw [h2, pow_succ]; field_simp

theorem completion_mono (n : ℕ) : Monotone (completion n) := by
  apply monotone_nat_of_le_succ
  intro t
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[t] n) with h | h
  · exact (completion_succ_even h).ge
  · rw [completion_succ_odd h]
    have : (0 : ℝ) < 2 ^ t / 3 ^ (oddBefore n t + 1) := by positivity
    linarith

theorem completion_lt_succ_of_odd {n t : ℕ} (h : collatzT^[t] n % 2 = 1) :
    completion n t < completion n (t + 1) := by
  rw [completion_succ_odd h]
  have : (0 : ℝ) < 2 ^ t / 3 ^ (oddBefore n t + 1) := by positivity
  linarith

theorem completion_eq_of_oddBefore_eq {n s t : ℕ} (hst : s ≤ t)
    (h : oddBefore n s = oddBefore n t) : completion n s = completion n t := by
  induction t, hst using Nat.le_induction with
  | base => rfl
  | succ t hst ih =>
    have h1 := oddBefore_mono n hst
    have h2 := oddBefore_mono n (Nat.le_succ t)
    have h3 := oddBefore_succ n t
    have hev : collatzT^[t] n % 2 = 0 := by omega
    rw [ih (by omega), completion_succ_even hev]

theorem completion_pos {n : ℕ} (hn : 0 < n) (t : ℕ) : 0 < completion n t := by
  unfold completion
  have := iterate_pos hn t
  positivity

theorem height_eq_completion {n : ℕ} (hn : 0 < n) (o : ℕ) :
    height o n = completion n (oddTime o n) := by
  unfold height completion
  rw [oddTime_spec hn]

theorem height_le_completion {n : ℕ} (hn : 0 < n) {o t : ℕ} (h : oddTime o n ≤ t) :
    height o n ≤ completion n t := by
  rw [height_eq_completion hn]; exact completion_mono n h

theorem completion_le_height {n : ℕ} (hn : 0 < n) {o t : ℕ} (h : t ≤ oddTime o n) :
    completion n t ≤ height o n := by
  rw [height_eq_completion hn]; exact completion_mono n h

/-! ## The minimum identity -/

theorem envelope_le_height {o n : ℕ} (ho : 1 ≤ o) (hn : 1 ≤ n) :
    envelope o ≤ height o n ∧ (n : ℝ) < height o n := by
  set t := oddTime o n with ht
  set y := collatzT^[t] n with hy
  have hn0 : 0 < n := hn
  have hcount : (parWord n t).count true = o := by rw [count_parWord, ht, oddTime_spec hn0]
  have hlen : (parWord n t).length = t := length_parWord n t
  have haff := two_pow_mul_iterate n t
  have hO : oddBefore n t = o := by rw [ht]; exact oddTime_spec hn0 o
  rw [hO] at haff
  have hypos : 0 < y := iterate_pos hn0 t
  have hCpos : 0 < wordC (parWord n t) := wordC_pos (by omega)
  have hmod : 2 ^ (parWord n t).length * y ≡ wordC (parWord n t) [MOD 3 ^ (parWord n t).count true] := by
    rw [hlen, hcount, haff]
    unfold Nat.ModEq
    rw [Nat.mul_add_mod]
  have hq := wordQ_le hypos hmod
  have hmem := wordQ_mem_units (w := parWord n t) (by omega)
  rw [hcount] at hmem
  have hell : ell o (wordQ (parWord n t)) ≤ t := (ell_le hcount rfl).trans hlen.le
  have hhaff : (2 : ℝ) ^ t * (y : ℝ) = 3 ^ o * n + wordC (parWord n t) := by exact_mod_cast haff
  have hheight : height o n = (2 : ℝ) ^ t * (y : ℝ) / 3 ^ o := rfl
  constructor
  · calc envelope o ≤ (2 : ℝ) ^ ell o (wordQ (parWord n t)) * (wordQ (parWord n t) : ℝ) / 3 ^ o :=
          envelope_le hmem
      _ ≤ (2 : ℝ) ^ t * (y : ℝ) / 3 ^ o := by
          gcongr
          norm_num
      _ = height o n := hheight.symm
  · rw [hheight, hhaff, lt_div_iff₀ (by positivity)]
    have : (0 : ℝ) < wordC (parWord n t) := by exact_mod_cast hCpos
    linarith

theorem exists_height_eq_envelope {o : ℕ} (ho : 1 ≤ o) :
    ∃ n : ℕ, 1 ≤ n ∧ height o n = envelope o := by
  obtain ⟨u, hu, hB⟩ := exists_envelope_eq ho
  obtain ⟨w, hlen, hcount, hq⟩ := ell_spec ho hu
  obtain ⟨hq0, hq1⟩ := wordQ_spec w
  rw [hq] at hq0 hq1
  obtain ⟨r, hr1, hrw, hrT⟩ := exists_source hq0 hq1
  have hr0 : 0 < r := hr1
  have hO : oddBefore r w.length = o := by rw [← count_parWord, hrw, hcount]
  have hle : oddTime o r ≤ w.length := oddTime_le hO
  refine ⟨r, hr1, ?_⟩
  rw [height_eq_completion hr0, completion_eq_of_oddBefore_eq hle (by rw [hO]; exact oddTime_spec hr0 o),
    hB]
  unfold completion
  rw [hO, hrT, hlen]

/-! ## The Bellman increment -/

theorem exists_decomp : ∀ {w : List Bool}, 1 ≤ w.count true →
    ∃ (v : List Bool) (e : ℕ), w = v ++ true :: List.replicate e false ∧
      v.count true + 1 = w.count true := by
  intro w
  induction w with
  | nil => intro h; simp at h
  | cons a w ih =>
    intro h
    cases a
    · have h' : 1 ≤ w.count true := by simpa using h
      obtain ⟨v, e, hw, hc⟩ := ih h'
      refine ⟨false :: v, e, by simp [hw], ?_⟩
      simp [hc]
    · by_cases h0 : w.count true = 0
      · refine ⟨[], w.length, ?_, by simp [h0]⟩
        have : w = List.replicate w.length false := by
          rw [List.eq_replicate_iff]
          refine ⟨rfl, fun b hb => ?_⟩
          cases b
          · rfl
          · exact absurd (List.count_pos_iff.mpr hb) (by omega)
        simp only [List.nil_append]
        rw [← this]
      · obtain ⟨v, e, hw, hc⟩ := ih (Nat.one_le_iff_ne_zero.mpr h0)
        refine ⟨true :: v, e, by simp [hw], ?_⟩
        simp only [List.count_cons, beq_self_eq_true, ite_true] at hc ⊢
        omega

theorem bellman_step {p : ℕ} (hp : 1 ≤ p) :
    envelope p + (2 : ℝ) ^ p / 3 ^ (p + 1) ≤ envelope (p + 1) := by
  obtain ⟨u, hu, hB⟩ := exists_envelope_eq (o := p + 1) (by omega)
  obtain ⟨w, hlen, hcount, hq⟩ := ell_spec (by omega) hu
  obtain ⟨v, e, hw, hvc⟩ := exists_decomp (w := w) (by omega)
  have hvcount : v.count true = p := by omega
  set h := v.length with hh
  set r := wordQ v with hr
  have hrmem := wordQ_mem_units (w := v) (by omega)
  rw [hvcount] at hrmem
  have hrlt : r < 3 ^ p := Finset.mem_range.mp (Finset.mem_filter.mp hrmem).1
  obtain ⟨hr0, hr1⟩ := wordQ_spec v
  rw [hvcount] at hr1
  obtain ⟨hu0, hu1⟩ := wordQ_spec w
  rw [hq, hcount] at hu1
  rw [hq] at hu0
  have hN : w.length = h + 1 + e := by rw [hw]; simp [hh]; omega
  have hCw : wordC w = 3 * wordC v + 2 ^ h := by
    rw [hw, wordC_append]
    simp [wordC, List.count_replicate, wordC_replicate_false, hh]
  rw [hN, hCw] at hu1
  -- 2^(e+1) u ≡ 3 r + 1 mod 3^(p+1)
  have h3 : 2 ^ h * (2 ^ (e + 1) * u) ≡ 2 ^ h * (3 * r + 1) [MOD 3 ^ (p + 1)] := by
    have h4 : 3 * (2 ^ h * r) ≡ 3 * wordC v [MOD 3 * 3 ^ p] := Nat.ModEq.mul_left' 3 hr1
    rw [← pow_succ'] at h4
    have h5 : 2 ^ (h + 1 + e) * u = 2 ^ h * (2 ^ (e + 1) * u) := by ring
    rw [h5] at hu1
    calc 2 ^ h * (2 ^ (e + 1) * u) ≡ 3 * wordC v + 2 ^ h [MOD 3 ^ (p + 1)] := hu1
      _ ≡ 3 * (2 ^ h * r) + 2 ^ h [MOD 3 ^ (p + 1)] := Nat.ModEq.add_right _ h4.symm
      _ = 2 ^ h * (3 * r + 1) := by ring
  have h6 : 2 ^ (e + 1) * u ≡ 3 * r + 1 [MOD 3 ^ (p + 1)] :=
    Nat.ModEq.cancel_left_of_coprime (coprime_two_three h (p + 1)).symm.gcd_eq_one h3
  have hlt : 3 * r + 1 < 3 ^ (p + 1) := by rw [pow_succ]; omega
  obtain ⟨k, hk⟩ : ∃ k, 2 ^ (e + 1) * u = 3 * r + 1 + 3 ^ (p + 1) * k := by
    refine ⟨2 ^ (e + 1) * u / 3 ^ (p + 1), ?_⟩
    have := Nat.div_add_mod (2 ^ (e + 1) * u) (3 ^ (p + 1))
    have h7 : 2 ^ (e + 1) * u % 3 ^ (p + 1) = 3 * r + 1 := by
      rw [h6]; exact Nat.mod_eq_of_lt hlt
    omega
  have hellr : ell p r ≤ h := ell_le hvcount rfl
  have hhp : p ≤ h := hvcount ▸ List.count_le_length
  have hBp := envelope_le hrmem
  have hX1 : (2 : ℝ) ^ ell p r ≤ 2 ^ h := pow_le_pow_right₀ (by norm_num) hellr
  have hX2 : (2 : ℝ) ^ p ≤ 2 ^ h := pow_le_pow_right₀ (by norm_num) hhp
  have hkR : (2 : ℝ) ^ (e + 1) * u = 3 * r + 1 + 3 ^ (p + 1) * k := by exact_mod_cast hk
  have hB' : envelope p ≤ (2 : ℝ) ^ h * r / 3 ^ p := by
    refine hBp.trans ?_
    gcongr
  have hE : envelope (p + 1) = (2 : ℝ) ^ h * (3 * r + 1 + 3 ^ (p + 1) * k) / 3 ^ (p + 1) := by
    rw [hB, ← hlen, hN, ← hkR]
    rw [show h + 1 + e = h + (e + 1) by ring, pow_add]
    ring
  rw [hE]
  have e1 : (2 : ℝ) ^ h * (3 * r + 1 + 3 ^ (p + 1) * k) / 3 ^ (p + 1) =
      2 ^ h * r / 3 ^ p + 2 ^ h / 3 ^ (p + 1) + 2 ^ h * k := by
    field_simp
    ring
  rw [e1]
  have : (2 : ℝ) ^ p / 3 ^ (p + 1) ≤ 2 ^ h / 3 ^ (p + 1) := by gcongr
  have : (0 : ℝ) ≤ 2 ^ h * k := by positivity
  linarith

/-! ## Repeated states -/

theorem periodic_of_repeat {n i a : ℕ} (h : collatzT^[i + a] n = collatzT^[i] n) :
    ∀ t, i ≤ t → collatzT^[t + a] n = collatzT^[t] n := by
  intro t ht
  induction t, ht using Nat.le_induction with
  | base => exact h
  | succ t ht ih =>
    rw [show t + 1 + a = (t + a) + 1 by ring, Function.iterate_succ_apply',
      Function.iterate_succ_apply', ih]

theorem completion_period {n i a : ℕ} (h : collatzT^[i + a] n = collatzT^[i] n) :
    ∃ b : ℕ, ∀ t, i ≤ t → collatzT^[t + a] n = collatzT^[t] n ∧
      oddBefore n (t + a) = oddBefore n t + b := by
  have hper := periodic_of_repeat h
  have hmono : oddBefore n i ≤ oddBefore n (i + a) := oddBefore_mono n (by omega)
  refine ⟨oddBefore n (i + a) - oddBefore n i, fun t ht => ⟨hper t ht, ?_⟩⟩
  induction t, ht using Nat.le_induction with
  | base => omega
  | succ t ht ih =>
    rw [show t + 1 + a = (t + a) + 1 by ring, oddBefore_succ, oddBefore_succ, ih, hper t ht]
    omega

theorem completion_period_ratio {n i a : ℕ}
    (h : collatzT^[i + a] n = collatzT^[i] n) :
    ∃ b : ℕ, ∀ t, i ≤ t → completion n (t + a) = completion n t * (2 ^ a / 3 ^ b) := by
  obtain ⟨b, hb⟩ := completion_period h
  refine ⟨b, fun t ht => ?_⟩
  obtain ⟨h1, h2⟩ := hb t ht
  unfold completion
  rw [h1, h2, pow_add, pow_add]
  field_simp

theorem not_repeat_of_bounded {n : ℕ} (hn : 0 < n) {R : ℝ}
    (hR : ∀ t, completion n t ≤ R) {i j : ℕ} (hij : i < j)
    (h : collatzT^[j] n = collatzT^[i] n) : False := by
  obtain ⟨a, rfl⟩ := Nat.exists_eq_add_of_lt hij
  obtain ⟨b, hb⟩ := completion_period_ratio (a := a + 1) (by simpa [add_assoc] using h)
  set ρ : ℝ := 2 ^ (a + 1) / 3 ^ b with hρ
  have hc0 : 0 < completion n i := completion_pos hn i
  have hρ1 : 1 < ρ := by
    have hge : completion n i ≤ completion n (i + (a + 1)) := completion_mono n (by omega)
    have hrat := hb i le_rfl
    have hge' : 1 ≤ ρ := by
      by_contra hlt
      push Not at hlt
      nlinarith
    rcases hge'.lt_or_eq with hlt | heq
    · exact hlt
    · exfalso
      have h23 : (2 : ℝ) ^ (a + 1) = 3 ^ b := by
        rw [hρ, eq_comm, div_eq_one_iff_eq (by positivity)] at heq
        exact heq
      have h23' : 2 ^ (a + 1) = 3 ^ b := by exact_mod_cast h23
      have h2 : 2 ∣ 2 ^ (a + 1) := dvd_pow_self 2 (by omega)
      have h3 : ¬ 2 ∣ 3 ^ b := by
        intro hd
        have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_two hd)
        omega
      rw [h23'] at h2
      exact h3 h2
  have hk : ∀ k : ℕ, completion n (i + k * (a + 1)) = completion n i * ρ ^ k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [show i + (k + 1) * (a + 1) = (i + k * (a + 1)) + (a + 1) by ring,
        hb _ (by nlinarith), ih, pow_succ]
      ring
  obtain ⟨k, hk'⟩ := pow_unbounded_of_one_lt (R / completion n i) hρ1
  have := hR (i + k * (a + 1))
  rw [hk] at this
  rw [div_lt_iff₀ hc0] at hk'
  nlinarith

theorem diverges_of_bounded {n : ℕ} (hn : 0 < n) {R : ℝ}
    (hR : ∀ t, completion n t ≤ R) : Diverges n := by
  by_contra hdiv
  unfold Diverges at hdiv
  rw [tendsto_atTop_atTop] at hdiv
  push Not at hdiv
  obtain ⟨M, hM⟩ := hdiv
  have hinf : {t : ℕ | collatzT^[t] n < M}.Infinite := by
    apply Set.infinite_of_forall_exists_gt
    intro a
    obtain ⟨t, ht, htM⟩ := hM (a + 1)
    exact ⟨t, htM, by omega⟩
  obtain ⟨i, hi, j, hj, hne, heq⟩ := hinf.exists_ne_map_eq_of_mapsTo
    (f := fun t => collatzT^[t] n) (t := Set.Iio M) (fun t ht => ht) (Set.finite_Iio M)
  rcases lt_or_gt_of_ne hne with h | h
  · exact not_repeat_of_bounded hn hR h heq.symm
  · exact not_repeat_of_bounded hn hR h heq

theorem injective_of_diverges {n : ℕ} (hd : Diverges n) {i j : ℕ}
    (h : collatzT^[i] n = collatzT^[j] n) : i = j := by
  by_contra hne
  wlog hlt : i < j generalizing i j
  · exact this h.symm (Ne.symm hne) (by omega)
  obtain ⟨a, rfl⟩ := Nat.exists_eq_add_of_lt hlt
  have hper := periodic_of_repeat (n := n) (i := i) (a := a + 1) (by simpa [add_assoc] using h.symm)
  have hk : ∀ k : ℕ, collatzT^[i + k * (a + 1)] n = collatzT^[i] n := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [show i + (k + 1) * (a + 1) = (i + k * (a + 1)) + (a + 1) by ring,
        hper _ (by nlinarith), ih]
  obtain ⟨N, hN⟩ := (tendsto_atTop_atTop.mp hd) (collatzT^[i] n + 1)
  have := hN (i + N * (a + 1)) (by nlinarith)
  rw [hk] at this
  omega

theorem completion_eq_exp_carry {n : ℕ} (hn : 0 < n) (L : ℕ) :
    completion n L = n * Real.exp (Collatz.L6000.prefixCarry L (fun i => collatzT^[i] n)) := by
  induction L with
  | zero => simp [completion_zero, Collatz.L6000.prefixCarry]
  | succ t ih =>
    have hxpos : (0 : ℝ) < (collatzT^[t] n : ℝ) := by exact_mod_cast iterate_pos hn t
    have hcar : Collatz.L6000.prefixCarry (t + 1) (fun i => collatzT^[i] n) =
        Collatz.L6000.prefixCarry t (fun i => collatzT^[i] n) +
          (if collatzT^[t] n % 2 = 1 then Real.log (1 + 1 / (3 * (collatzT^[t] n : ℝ))) else 0) := by
      unfold Collatz.L6000.prefixCarry
      rw [Finset.range_add_one, Finset.filter_insert]
      split_ifs with h
      · rw [Finset.sum_insert (by simp)]; ring
      · simp
    rw [hcar]
    rcases Nat.mod_two_eq_zero_or_one (collatzT^[t] n) with h | h
    · rw [completion_succ_even h, ih]; simp [h]
    · rw [completion_succ_odd h, ih]
      simp only [h, ite_true, Real.exp_add]
      rw [Real.exp_log (by positivity)]
      have h3 : completion n t = n * Real.exp (Collatz.L6000.prefixCarry t fun i => collatzT^[i] n) := ih
      have hc : completion n t = 2 ^ t * (collatzT^[t] n : ℝ) / 3 ^ oddBefore n t := rfl
      have : (2 : ℝ) ^ t / 3 ^ (oddBefore n t + 1) = completion n t * (1 / (3 * (collatzT^[t] n : ℝ))) := by
        rw [hc, pow_succ]; field_simp
      rw [this, h3]
      ring

theorem completion_le_of_diverges {n : ℕ} (hn : 0 < n) (hd : Diverges n) (t : ℕ) :
    completion n t ≤ n * Real.exp (Collatz.L6000.reciprocalConst / 3) := by
  rw [completion_eq_exp_carry hn]
  have hx : Collatz.L6000.IsDistinctPrefix t (fun i => collatzT^[i] n) :=
    ⟨fun i _ => iterate_pos hn i, fun i _ j _ h => injective_of_diverges hd h,
      fun i _ => Function.iterate_succ_apply' collatzT i n⟩
  have hc := Collatz.L6000.carry hx (M := 1) le_rfl
    (fun i _ => Nat.one_le_cast.mpr (iterate_pos hn i))
  rw [Real.one_rpow, mul_one] at hc
  have : (0 : ℝ) < n := by exact_mod_cast hn
  gcongr

theorem exists_limit_of_diverges {n : ℕ} (hn : 0 < n) (hd : Diverges n) :
    ∃ ℓ : ℝ, Tendsto (completion n) atTop (nhds ℓ) :=
  ⟨_, tendsto_atTop_ciSup (completion_mono n)
    ⟨_, by rintro _ ⟨t, rfl⟩; exact completion_le_of_diverges hn hd t⟩⟩

theorem envelope_le_limit {n : ℕ} (hn : 1 ≤ n) {ℓ : ℝ} (h : Tendsto (completion n) atTop (nhds ℓ))
    {o : ℕ} (ho : 1 ≤ o) : envelope o ≤ ℓ :=
  (envelope_le_height ho hn).1.trans
    ((height_eq_completion hn o).le.trans ((completion_mono n).ge_of_tendsto h _))

theorem envelope_mono_succ {o : ℕ} (ho : 1 ≤ o) : envelope o ≤ envelope (o + 1) := by
  have := bellman_step ho
  have : (0 : ℝ) < 2 ^ o / 3 ^ (o + 1) := by positivity
  linarith

theorem envelope_shift_mono : Monotone (fun o => envelope (o + 1)) :=
  monotone_nat_of_le_succ fun o => envelope_mono_succ (by omega)

theorem exists_frequent_source {R : ℝ} (hR : ∀ o, 1 ≤ o → envelope o ≤ R) :
    ∃ n : ℕ, 1 ≤ n ∧ ∀ o0 : ℕ, ∃ o, o0 < o ∧ height o n = envelope o := by
  choose src hsrc using fun o : ℕ => exists_height_eq_envelope (o := o + 1) (by omega)
  have hbd : ∀ o, src o ∈ Set.Icc 1 ⌊R⌋₊ := by
    intro o
    refine ⟨(hsrc o).1, ?_⟩
    have h1 := (envelope_le_height (o := o + 1) (by omega) (hsrc o).1).2
    rw [(hsrc o).2] at h1
    have := hR (o + 1) (by omega)
    exact Nat.le_floor (by linarith)
  obtain ⟨y, hy⟩ := Finite.exists_infinite_fiber
    (fun o : ℕ => (⟨src o, hbd o⟩ : Set.Icc 1 ⌊R⌋₊))
  have hinf : (( fun o : ℕ => (⟨src o, hbd o⟩ : Set.Icc 1 ⌊R⌋₊)) ⁻¹' {y}).Infinite :=
    Set.infinite_coe_iff.mp hy
  refine ⟨y.1, y.2.1, fun o0 => ?_⟩
  obtain ⟨o, ho, hlt⟩ := hinf.exists_gt o0
  have : src o = y.1 := by
    have := ho
    simp only [Set.mem_preimage, Set.mem_singleton_iff] at this
    rw [← this]
  refine ⟨o + 1, by omega, ?_⟩
  rw [← this]
  exact (hsrc o).2

theorem completion_le_of_frequent {n : ℕ} (hn : 1 ≤ n) {R : ℝ}
    (hR : ∀ o, 1 ≤ o → envelope o ≤ R)
    (hf : ∀ o0 : ℕ, ∃ o, o0 < o ∧ height o n = envelope o) (t : ℕ) :
    completion n t ≤ R := by
  obtain ⟨o, ho, hh⟩ := hf t
  have hn0 : 0 < n := hn
  have := completion_le_height hn0 (o := o) (t := t) ((by omega : t ≤ o).trans (le_oddTime hn0 o))
  rw [hh] at this
  exact this.trans (hR o (by omega))

/-! ## The claim -/

theorem wordQ_singleton_true : wordQ [true] = 2 :=
  wordQ_eq (by norm_num) (by simp) (by simp [wordC, Nat.ModEq])

theorem envelope_one : envelope 1 = 4 / 3 := by
  apply le_antisymm
  · have hu : 2 ∈ unitResidues 1 := by decide
    have hell : ell 1 2 ≤ 1 := ell_le (w := [true]) (by simp) wordQ_singleton_true
    have h1 := envelope_le hu
    have h2 : (2 : ℝ) ^ ell 1 2 ≤ 2 ^ 1 := pow_le_pow_right₀ (by norm_num) hell
    have : envelope 1 ≤ (2 : ℝ) ^ ell 1 2 * (2 : ℕ) / 3 ^ 1 := h1
    push_cast at this
    nlinarith
  · obtain ⟨u, hu, hB⟩ := exists_envelope_eq (o := 1) le_rfl
    obtain ⟨w, hlen, hcount, hq⟩ := ell_spec (by omega) hu
    have hge : 1 ≤ ell 1 u := by
      rw [← hlen]
      have := List.count_le_length (a := true) (l := w)
      omega
    have hu12 : u = 1 ∨ u = 2 := by
      have h := Finset.mem_filter.mp hu
      have hlt : u < 3 := by simpa using Finset.mem_range.mp h.1
      interval_cases u
      · exact absurd h.2 (by decide)
      · exact Or.inl rfl
      · exact Or.inr rfl
    rcases hu12 with rfl | rfl
    · have h2 : 2 ≤ ell 1 1 := by
        by_contra hlt
        have h1 : w.length = 1 := by omega
        obtain ⟨a, rfl⟩ := List.length_eq_one_iff.mp h1
        cases a
        · simp at hcount
        · rw [wordQ_singleton_true] at hq
          omega
      have : (2 : ℝ) ^ 2 ≤ 2 ^ ell 1 1 := pow_le_pow_right₀ (by norm_num) h2
      rw [hB]
      push_cast
      rw [div_le_div_iff₀ (by norm_num) (by norm_num)]
      nlinarith
    · have : (2 : ℝ) ^ 1 ≤ 2 ^ ell 1 2 := pow_le_pow_right₀ (by norm_num) hge
      rw [hB]
      push_cast
      rw [div_le_div_iff₀ (by norm_num) (by norm_num)]
      nlinarith

theorem escape_equivalence : escapeEquivalence := by
  constructor
  · rintro hT ⟨n, hn, hd⟩
    obtain ⟨ℓ, hℓ⟩ := exists_limit_of_diverges hn hd
    obtain ⟨N, hN⟩ := eventually_atTop.mp ((tendsto_atTop.mp hT) (ℓ + 1))
    have h1 := hN (max N 1) (le_max_left _ _)
    have h2 := envelope_le_limit hn hℓ (le_max_right N 1)
    linarith
  · intro hno
    rw [← Filter.tendsto_add_atTop_iff_nat 1]
    apply tendsto_atTop_atTop_of_monotone envelope_shift_mono
    intro b
    by_contra hcon
    push Not at hcon
    have hR : ∀ o, 1 ≤ o → envelope o ≤ b := by
      intro o ho
      have := hcon (o - 1)
      rw [Nat.sub_add_cancel ho] at this
      exact this.le
    obtain ⟨n, hn, hf⟩ := exists_frequent_source hR
    exact hno ⟨n, hn, diverges_of_bounded hn (completion_le_of_frequent hn hR hf)⟩

theorem divergent_completion : divergentCompletion := by
  refine ⟨fun n hn hd => exists_limit_of_diverges hn hd, ?_⟩
  rintro ⟨n0, hn0, hd0⟩
  obtain ⟨ℓ0, hℓ0⟩ := exists_limit_of_diverges hn0 hd0
  have hbdd : BddAbove (Set.range fun o => envelope (o + 1)) :=
    ⟨ℓ0, by rintro _ ⟨o, rfl⟩; exact envelope_le_limit hn0 hℓ0 (by omega)⟩
  have hshift := tendsto_atTop_ciSup envelope_shift_mono hbdd
  set ℓ := ⨆ o, envelope (o + 1) with hℓdef
  have hlim : Tendsto envelope atTop (nhds ℓ) := (Filter.tendsto_add_atTop_iff_nat 1).mp hshift
  have hle : ∀ o, 1 ≤ o → envelope o ≤ ℓ := by
    intro o ho
    have := envelope_shift_mono.ge_of_tendsto hshift (o - 1)
    rwa [Nat.sub_add_cancel ho] at this
  obtain ⟨n, hn, hf⟩ := exists_frequent_source hle
  have hbound := completion_le_of_frequent hn hle hf
  have hd : Diverges n := diverges_of_bounded hn hbound
  obtain ⟨ℓn, hℓn⟩ := exists_limit_of_diverges hn hd
  have h1 : ℓn ≤ ℓ := le_of_tendsto' hℓn hbound
  have h2 : ℓ ≤ ℓn :=
    le_of_tendsto hlim (eventually_atTop.mpr ⟨1, fun o ho => envelope_le_limit hn hℓn ho⟩)
  have hEq : ℓn = ℓ := le_antisymm h1 h2
  refine ⟨n, ℓ, hn, hd, hEq ▸ hℓn, hlim, ?_⟩
  intro m hm hdm ℓ' hℓ'
  exact le_of_tendsto hlim (eventually_atTop.mpr ⟨1, fun o ho => envelope_le_limit hm hℓ' ho⟩)

theorem claim : statement := by
  refine ⟨?_, ?_, ?_, escape_equivalence, divergent_completion⟩
  · intro o ho
    exact ⟨exists_height_eq_envelope ho, fun n hn => envelope_le_height ho hn⟩
  · intro o ho U hU
    obtain ⟨n, hn, hh⟩ := exists_height_eq_envelope ho
    refine ⟨n, hn, Nat.le_floor ?_, hh⟩
    have := (envelope_le_height ho hn).2
    rw [hh] at this
    linarith
  · refine ⟨envelope_one, fun o ho => ?_⟩
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' ho
    have h : k + 2 - 1 = k + 1 := by omega
    rw [h]
    exact bellman_step (by omega)

end Collatz.L1542
