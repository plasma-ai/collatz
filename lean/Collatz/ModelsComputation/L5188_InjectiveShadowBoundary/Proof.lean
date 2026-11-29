/-
Collatz/ModelsComputation/L5188_InjectiveShadowBoundary/Proof.lean -- proof of
claim L5188.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5188_injective_shadow_boundary
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The word recursion: the carry `B` of a word is `cB` by the front recursion;
  a word is followed from `x` exactly when `2^|w|` divides `3^(#O) x + cB w`,
  and then `2^|w| T^|w| x = 3^(#O) x + cB w` (`carry_forward`,
  `carry_converse`); this gives `wordShape_holds` and `wordFormula_holds`.
* The `D P^p` stage: the source word of `D P^p` is followed exactly on a
  cylinder of `L5184`, both words are followed there, the arrival counts add
  along the chain of `P` rules, and the endpoints satisfy
  `2^(11 p) (z + 61) = 3^(7 p) (y + 61)` (`chainP`, `dp_facts`, `exit_core`).
* The boundary: from `z = 2^(3q+r) u - 5` the `q` source blocks `OOE` and
  companion blocks `OE` are literal and give `X`, `Y` and the clocks
  (`blocks`, `blocksC`, `exit_srcQ`, `exit_cmpQ`, `boundary_holds`).
* The original condition: the exit determines `n = (2^L z - B)/3^a`; the
  congruence modulo `3^(a+1)` is exactly integrality with `3 | n`, which
  yields the full source-word cylinder, hence the original progression
  (`exit_n_eq`, `cong_of_exit`, `exit_of_cong`, `originalCondition_holds`).
* Realizations: the congruence has a positive odd solution above any bound,
  by Euler's theorem (`realization_holds`).
* Injectivity: `X + 1` is prime to 3, so `pi(X)` recovers `X`; the 2- and
  3-adic valuations of `X + 5` and of `z + 61` recover `r`, `q`, `u` and `p`
  (`rank_boundaryX`, `val3_exit`, `inj_holds`).
* The windows: the `Q`-states at the clocks of the window are `pi` of the
  block endpoints (`clockIsQ_holds`), whose ranks are explicit
  (`rank_val1`, `rank_val3`, `src_rank`, `cmp_rank`) and separated by the
  size bounds `t > 6 R` (`exit_big`) (`noCommonState_holds`,
  `sourceAboveRank_holds`).
-/
import Collatz.ModelsComputation.L5188_InjectiveShadowBoundary.Statement
import Mathlib
import Collatz.ModelsComputation.L5184_MixedTranslationReturns.Proof

namespace Collatz.L5188

open Collatz Collatz.L5150
open Collatz.L5184 hiding statement claim

/-! ## The word recursion -/

theorem count_cons_true (w : List Bool) : (true :: w).count true = w.count true + 1 := by simp

theorem count_cons_false (w : List Bool) : (false :: w).count true = w.count true := by simp

/-- The carry of a word by the front recursion. -/
def cB : List Bool → ℕ
  | [] => 0
  | b :: w => (if b then 3 ^ (w.count true) else 0) + 2 * cB w

theorem foldl_carry (w : List Bool) : ∀ a B t : ℕ,
    w.foldl carryStep (a, B, t) =
      (a + w.count true, 3 ^ (w.count true) * B + 2 ^ t * cB w, t + w.length) := by
  induction w with
  | nil => intro a B t; simp [cB]
  | cons b w ih =>
    intro a B t
    cases b
    · simp only [List.foldl_cons, carryStep, Bool.false_eq_true, ite_false, ih, List.count_cons,
        cB, List.length_cons]
      simp only [zero_add]
      ext <;> simp <;> ring
    · simp only [List.foldl_cons, carryStep, ite_true, ih, List.count_cons, cB, List.length_cons]
      simp only [beq_self_eq_true, ite_true]
      ext <;> simp <;> ring

theorem wordCarry_eq (w : List Bool) :
    wordCarry w = (w.count true, cB w, w.length) := by
  unfold wordCarry
  rw [foldl_carry]; simp

theorem cB_cons_true (w : List Bool) : cB (true :: w) = 3 ^ (w.count true) + 2 * cB w := by
  simp [cB]

theorem cB_cons_false (w : List Bool) : cB (false :: w) = 2 * cB w := by simp [cB]

theorem carry_forward (w : List Bool) : ∀ x : ℕ, parityWord x w.length = w →
    2 ^ w.length * collatzT^[w.length] x = 3 ^ (w.count true) * x + cB w := by
  induction w with
  | nil => intro x _; simp [cB]
  | cons b w ih =>
    intro x h
    rw [List.length_cons, parityWord_succ, List.cons.injEq] at h
    obtain ⟨hb, hw⟩ := h
    have h1 := ih (collatzT x) hw
    rw [List.length_cons, Function.iterate_succ_apply]
    rcases Nat.mod_two_eq_zero_or_one x with hx | hx
    · have : b = false := by simpa [hx] using hb.symm
      subst this
      have h3 : collatzT x = x / 2 := collatzT_of_even hx
      have h4 : 2 * (x / 2) = x := by omega
      rw [h3] at h1 ⊢
      rw [count_cons_false, cB_cons_false, pow_succ]
      generalize collatzT^[w.length] (x / 2) = A at h1 ⊢
      generalize x / 2 = y at h1 h4 ⊢
      subst h4
      zify at h1 ⊢
      linear_combination 2 * h1
    · have : b = true := by simpa [hx] using hb.symm
      subst this
      have h3 : collatzT x = (3 * x + 1) / 2 := collatzT_of_odd hx
      have h4 : 2 * ((3 * x + 1) / 2) = 3 * x + 1 := by omega
      rw [h3] at h1 ⊢
      rw [count_cons_true, cB_cons_true, pow_succ, pow_succ]
      generalize collatzT^[w.length] ((3 * x + 1) / 2) = A at h1 ⊢
      generalize (3 * x + 1) / 2 = y at h1 h4 ⊢
      zify at h1 h4 ⊢
      linear_combination 2 * h1 + (3 : ℤ) ^ (w.count true) * h4

theorem carry_converse (w : List Bool) : ∀ x : ℕ,
    2 ^ w.length ∣ 3 ^ (w.count true) * x + cB w → parityWord x w.length = w := by
  induction w with
  | nil => intro x _; simp [parityWord_zero]
  | cons b w ih =>
    intro x h
    rw [List.length_cons, parityWord_succ, List.cons.injEq]
    rw [List.length_cons, pow_succ] at h
    have h3odd : 3 ^ (w.count true) % 2 = 1 := by
      rw [Nat.pow_mod]; norm_num
    cases b
    · rw [count_cons_false, cB_cons_false] at h
      obtain ⟨k, hk⟩ := h
      have hx : x % 2 = 0 := by
        rcases Nat.mod_two_eq_zero_or_one x with hx | hx
        · exact hx
        · exfalso
          have : (3 ^ (w.count true) * x) % 2 = 1 := by rw [Nat.mul_mod, h3odd, hx]
          have hk' : 3 ^ (w.count true) * x + 2 * cB w = 2 * (2 ^ w.length * k) := by
            rw [hk]; ring
          generalize 3 ^ (w.count true) * x = a at this hk'
          generalize 2 ^ w.length * k = K at hk'
          omega
      refine ⟨by simp [hx], ?_⟩
      rw [collatzT_of_even hx]
      apply ih
      refine ⟨k, ?_⟩
      have h4 : 2 * (x / 2) = x := by omega
      have : 2 * (3 ^ (w.count true) * (x / 2) + cB w) = 2 * (2 ^ w.length * k) := by
        generalize x / 2 = y at h4 ⊢
        subst h4
        zify at hk ⊢
        linear_combination hk
      exact Nat.eq_of_mul_eq_mul_left (by norm_num) this
    · rw [count_cons_true, cB_cons_true] at h
      obtain ⟨k, hk⟩ := h
      have hx : x % 2 = 1 := by
        rcases Nat.mod_two_eq_zero_or_one x with hx | hx
        · exfalso
          have hk' : 3 ^ (w.count true) * 3 * x + (3 ^ (w.count true) + 2 * cB w) =
              2 * (2 ^ w.length * k) := by
            rw [pow_succ] at hk; rw [hk]; ring
          have e : 3 ^ (w.count true) * 3 * x = 2 * (3 ^ (w.count true) * 3 * (x / 2)) := by
            have : x = 2 * (x / 2) := by omega
            conv_lhs => rw [this]
            ring
          generalize 3 ^ (w.count true) * 3 * (x / 2) = a at e
          generalize 2 ^ w.length * k = K at hk'
          omega
        · exact hx
      refine ⟨by simp [hx], ?_⟩
      rw [collatzT_of_odd hx]
      apply ih
      refine ⟨k, ?_⟩
      have h4 : 2 * ((3 * x + 1) / 2) = 3 * x + 1 := by omega
      have : 2 * (3 ^ (w.count true) * ((3 * x + 1) / 2) + cB w) = 2 * (2 ^ w.length * k) := by
        generalize (3 * x + 1) / 2 = y at h4 ⊢
        rw [pow_succ] at hk
        zify at hk h4 ⊢
        linear_combination hk + (3 : ℤ) ^ (w.count true) * h4
      exact Nat.eq_of_mul_eq_mul_left (by norm_num) this

/-! ## The words of `D P^p` -/

theorem srcWord_replicate_P (p : ℕ) :
    (srcWord (List.replicate p Rule.P)).length = 11 * p ∧
      (srcWord (List.replicate p Rule.P)).count true = 7 * p := by
  induction p with
  | zero => simp [srcWord]
  | succ p ih =>
    rw [List.replicate_succ, srcWord_cons, List.length_append, List.count_append, ih.1, ih.2,
      src_len_P, count_P_src]
    constructor <;> ring

theorem srcWord_dp (p : ℕ) :
    (srcWord (Rule.D :: List.replicate p Rule.P)).length = 14 + 11 * p ∧
      (srcWord (Rule.D :: List.replicate p Rule.P)).count true = 8 + 7 * p := by
  rw [srcWord_cons, List.length_append, List.count_append, (srcWord_replicate_P p).1,
    (srcWord_replicate_P p).2, src_len_D, count_D_src]
  exact ⟨rfl, rfl⟩

theorem wordShape_holds : wordShape := by
  intro p
  rw [sourceWord, wordCarry_eq, List.length_append, List.count_append, (srcWord_dp p).1,
    (srcWord_dp p).2]
  simp only [prefixWord, parityWord_length, N0]
  rw [count53]
  constructor <;> ring

theorem sourceWord_length (p : ℕ) : (sourceWord p).length = 67 + 11 * p :=
  (wordShape_holds p).1

theorem carry_count (p : ℕ) : (sourceWord p).count true = 44 + 7 * p :=
  by have := (wordShape_holds p).2; rw [wordCarry_eq] at this; exact this

theorem carryB_eq (p : ℕ) : carryB p = cB (sourceWord p) := by
  unfold carryB; rw [wordCarry_eq]

theorem wordFormula_holds : wordFormula := by
  intro p n h
  have h' := carry_forward (sourceWord p) n (by rw [sourceWord_length]; exact h)
  rw [sourceWord_length, carry_count, ← carryB_eq] at h'
  exact h'

/-! ## Source words give both words -/

theorem words_of_src (R : Rule) (z : ℕ) (h : parityWord z R.src.length = R.src) : WordsOf R z := by
  cases R
  · have := (walk_cyl walk_D_src z).1 (by simpa [src_len_D] using h)
    exact (rule_words_iff .D z).2 (by simpa [src_len_D, Rule.gS] using this)
  · have := (walk_cyl walk_P_src z).1 (by simpa [src_len_P] using h)
    exact (rule_words_iff .P z).2 (by simpa [src_len_P, Rule.gS] using this)
  · have := (walk_cyl walk_E_src z).1 (by simpa [src_len_E] using h)
    exact (rule_words_iff .E z).2 (by simpa [src_len_E, Rule.gS] using this)

theorem source_follows2 (rs : List Rule) (hrs : ∀ R ∈ rs, R ≠ Rule.E) : ∀ z : ℕ,
    parityWord z (srcWord rs).length = srcWord rs → Follows2 rs z := by
  induction rs with
  | nil => intro z _; simp [Follows2, srcWord, cmpWord, parityWord_zero]
  | cons R rs ih =>
    intro z h
    have hR : R ≠ Rule.E := hrs R (List.mem_cons_self ..)
    have hrs' : ∀ R' ∈ rs, R' ≠ Rule.E := fun R' hR' => hrs R' (List.mem_cons_of_mem _ hR')
    rw [follows2_cons_DP R hR]
    rw [srcWord_cons, List.length_append, parityWord_add] at h
    obtain ⟨a1, a2⟩ := List.append_inj h (by rw [parityWord_length])
    exact ⟨words_of_src R z a1, ih hrs' _ a2⟩

theorem dp_ne (p : ℕ) : ∀ R ∈ Rule.D :: List.replicate p Rule.P, R ≠ Rule.E := by
  intro R hR
  simp only [List.mem_cons, List.mem_replicate] at hR
  rcases hR with rfl | ⟨-, rfl⟩ <;> decide

theorem occurs_iff_follows2 (l : ℕ) (rs : List Rule) :
    occurs l rs ↔ Follows2 rs (34961727489583 + 64 * 3 ^ 37 * l) := by
  constructor
  · exact occurs_follows2 l rs
  · rintro ⟨h1, h2⟩
    refine ⟨?_, ?_⟩
    · rw [T53]; exact h1
    · rw [T51, cmpWord_length]; exact h2

/-! ## The chain of `P` rules -/

theorem chainP (k : ℕ) : ∀ z : ℕ, Follows2 (List.replicate k Rule.P) z →
    collatzT^[11 * k] z % 2 = 1 →
    arrivals z (11 * k) = 2 * k ∧ arrivals (z + 6) (11 * k) = 2 * k ∧
      collatzT^[11 * k] (z + 6) = collatzT^[11 * k] z + 6 ∧
      2 ^ (11 * k) * (collatzT^[11 * k] z + 61) = 3 ^ (7 * k) * (z + 61) := by
  induction k with
  | zero => intro z _ _; simp [arrivals_zero]
  | succ k ih =>
    intro z hF hodd
    rw [List.replicate_succ] at hF
    obtain ⟨hw, hrest⟩ := (follows2_cons_DP Rule.P (by decide) _ z).1 hF
    rw [src_len_P] at hrest
    have e : 11 * (k + 1) = 11 + 11 * k := by ring
    rw [e, iter_add] at hodd
    have hodd1 : collatzT^[11] z % 2 = 1 := by
      rcases Nat.eq_zero_or_pos k with rfl | hk
      · simpa using hodd
      · exact follows2_nonempty_odd (List.replicate k Rule.P)
          (by simp [List.replicate_eq_nil_iff]; omega) _ hrest
    obtain ⟨i1, i2, i3, i4⟩ := ih _ hrest hodd
    obtain ⟨c1, c2⟩ := arr_DP Rule.P (by decide) z hw (by rwa [src_len_P])
    have hshift := WordsOf_end_shift Rule.P (by decide) z hw
    rw [src_len_P] at c1 c2 hshift
    have hz := (WordsOf_cyl Rule.P z).1 hw
    obtain ⟨e1, -⟩ := rule_words_end Rule.P z hz
    simp only [src_len_P, Rule.eS, Rule.mult, Rule.gS] at hz e1
    rw [e, arrivals_add, arrivals_add, c1, c2, hshift, i1, i2, iter_add, iter_add, hshift, i3]
    refine ⟨by simp [Rule.aS]; ring, by simp [Rule.aS]; ring, rfl, ?_⟩
    have hz1 : collatzT^[11] z + 61 = 2187 * (z / 2 ^ 11 + 1) := by rw [e1]; ring
    have hz2 : z + 61 = 2048 * (z / 2 ^ 11 + 1) := by omega
    have key : 2 ^ (11 + 11 * k) * (collatzT^[11 * k] (collatzT^[11] z) + 61) =
        2 ^ 11 * (2 ^ (11 * k) * (collatzT^[11 * k] (collatzT^[11] z) + 61)) := by ring
    rw [key, i4, hz1, hz2]
    ring

/-! ## The `D P^p` stage -/

theorem dp_facts (p : ℕ) (hp : 1 ≤ p) (z : ℕ)
    (hF : Follows2 (Rule.D :: List.replicate p Rule.P) z)
    (hodd : collatzT^[14 + 11 * p] z % 2 = 1) :
    ∃ h : ℕ, z = 2031 + 2 ^ 14 * h ∧ collatzT^[14] z = 814 + 6561 * h ∧
      arrivals z (14 + 11 * p) = 3 + 2 * p ∧ arrivals (z + 6) (14 + 11 * p) = 3 + 2 * p ∧
      collatzT^[14 + 11 * p] (z + 6) = collatzT^[14 + 11 * p] z + 6 ∧
      2 ^ (11 * p) * (collatzT^[14 + 11 * p] z + 61) = 3 ^ (7 * p) * (814 + 6561 * h + 61) := by
  obtain ⟨hw, hrest⟩ := (follows2_cons_DP Rule.D (by decide) _ z).1 hF
  rw [src_len_D] at hrest
  have hz := (WordsOf_cyl Rule.D z).1 hw
  obtain ⟨e1, -⟩ := rule_words_end Rule.D z hz
  simp only [src_len_D, Rule.eS, Rule.mult, Rule.gS] at hz e1
  have hy : collatzT^[14] z % 2 = 1 :=
    follows2_nonempty_odd (List.replicate p Rule.P)
      (by simp [List.replicate_eq_nil_iff]; omega) _ hrest
  obtain ⟨c1, c2⟩ := arr_DP Rule.D (by decide) z hw (by rwa [src_len_D])
  have hshift := WordsOf_end_shift Rule.D (by decide) z hw
  simp only [src_len_D] at c1 c2 hshift
  have hodd' : collatzT^[11 * p] (collatzT^[14] z) % 2 = 1 := by
    rw [← iter_add]; exact hodd
  obtain ⟨i1, i2, i3, i4⟩ := chainP p _ hrest hodd'
  refine ⟨z / 2 ^ 14, by omega, by rw [e1], ?_, ?_, ?_, ?_⟩
  · rw [arrivals_add, c1, i1]; simp [Rule.aS]
  · rw [arrivals_add, c2, hshift, i2]; simp [Rule.aS]
  · rw [iter_add, iter_add, hshift, i3]
  · rw [iter_add, ← e1]; exact i4

theorem exitZ_add (q r u : ℕ) (hq : 1 ≤ q) (hr : 1 ≤ r) (hu : 0 < u) :
    exitZ q r u + 5 = 2 ^ (3 * q + r) * u := by
  have h16 : 16 ≤ 2 ^ (3 * q + r) := by
    calc 16 = 2 ^ 4 := by norm_num
      _ ≤ 2 ^ (3 * q + r) := Nat.pow_le_pow_right (by norm_num) (by omega)
  unfold exitZ
  have : 16 ≤ 2 ^ (3 * q + r) * u := le_trans h16 (Nat.le_mul_of_pos_right _ hu)
  omega

theorem exitZ_odd {p q r u : ℕ} (hP : Params p q r u) : exitZ q r u % 2 = 1 := by
  obtain ⟨hp, hq, hr, hu, hu2⟩ := hP
  have h := exitZ_add q r u hq (by omega) hu
  have : 2 ∣ 2 ^ (3 * q + r) * u := Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) _
  omega

theorem origin_dvd3 (l : ℕ) : 3 ∣ origin l := by
  unfold origin; omega

theorem origin_ge (l : ℕ) : N0 ≤ origin l := by
  unfold origin N0; omega

theorem exit_core {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) :
    ∃ y h : ℕ, parityWord n (67 + 11 * p) = sourceWord p ∧
      collatzT^[67 + 11 * p] n = exitZ q r u ∧ 3 ∣ n ∧ N0 ≤ n ∧
      y = 814 + 6561 * h ∧
      2 ^ (11 * p) * (exitZ q r u + 61) = 3 ^ (7 * p) * (y + 61) ∧
      3 ^ 44 * n ≤ 2 ^ 67 * y ∧
      arrivals n (67 + 11 * p) = 19 + 2 * p ∧
      arrivals (companion n) (65 + 11 * p) = 13 + 2 * p ∧
      collatzT^[65 + 11 * p] (companion n) = exitZ q r u + 6 := by
  have hodd := exitZ_odd hP
  obtain ⟨l, rfl, hocc, hz⟩ := hE
  have hF := (occurs_iff_follows2 l _).1 hocc
  rw [← T53 l] at hF
  have e53 : collatzT^[67 + 11 * p] (origin l) =
      collatzT^[14 + 11 * p] (collatzT^[53] (origin l)) := by
    rw [show 67 + 11 * p = 53 + (14 + 11 * p) by ring, iter_add]
  have hz' : collatzT^[14 + 11 * p] (collatzT^[53] (origin l)) = exitZ q r u := by
    rw [← e53]; exact hz
  obtain ⟨h, h1, h2, h3, h4, h5, h6⟩ := dp_facts p hP.1 _ hF (by rw [hz']; exact hodd)
  have hfam := (family_holds l).2.1
  rw [← T53 l] at hfam
  refine ⟨814 + 6561 * h, h, ?_, hz, ?_, ?_, rfl, ?_, ?_, ?_, ?_, ?_⟩
  · have hpre : parityWord (origin l) 53 = prefixWord :=
      (parityWord_eq_iff 53 _ _).2 (by
        rw [origin_eq l]; unfold N0; exact Nat.add_mul_mod_self_left _ _ _)
    have hsrc : parityWord (collatzT^[53] (origin l)) (14 + 11 * p) =
        srcWord (Rule.D :: List.replicate p Rule.P) := by
      have := hF.1
      rw [(srcWord_dp p).1] at this
      exact this
    rw [show 67 + 11 * p = 53 + (14 + 11 * p) by ring, parityWord_add, sourceWord, hpre, hsrc]
  · exact origin_dvd3 l
  · exact origin_ge l
  · rw [hz'] at h6; exact h6
  · have e : 3 ^ 44 * origin l = 6561 * (3 ^ 36 * origin l) := by ring
    rw [e]
    generalize 3 ^ 36 * origin l = X at hfam ⊢
    rw [h1] at hfam
    norm_num at hfam ⊢
    linarith
  · rw [show 67 + 11 * p = 53 + (14 + 11 * p) by ring, arrivals_add, arrivals_origin l, h3]
    ring
  · rw [show 65 + 11 * p = 51 + (14 + 11 * p) by ring, arrivals_add, arrivals_companion l, T51 l]
    rw [T53 l] at h4
    rw [h4]; ring
  · rw [show 65 + 11 * p = 51 + (14 + 11 * p) by ring, iter_add, T51 l, ← T53 l, h5, hz']

/-! ## Quotient blocks -/

theorem arrivals_three (x : ℕ) (h0 : x % 2 = 1) (h1 : collatzT x % 2 = 1)
    (h2 : collatzT (collatzT x) % 2 = 0) (h3 : collatzT (collatzT (collatzT x)) % 2 = 1) :
    arrivals x 3 = 1 := by
  rw [arrivals_succ, arrivals_succ, arrivals_succ, arrivals_zero]
  simp [h0, h1, h2, h3]

theorem arrivals_two (x : ℕ) (h0 : x % 2 = 1) (h1 : collatzT x % 2 = 0)
    (h2 : collatzT (collatzT x) % 2 = 1) : arrivals x 2 = 1 := by
  rw [arrivals_succ, arrivals_succ, arrivals_zero]
  simp [h0, h1, h2]

theorem block_step (e w x : ℕ) (_hw : 0 < w) (hx : x + 5 = 2 ^ (e + 4) * w) :
    parityWord x 3 = [true, true, false] ∧ collatzT^[3] x + 5 = 2 ^ (e + 1) * (9 * w) ∧
      arrivals x 3 = 1 := by
  have hK : 2 ^ (e + 4) * w = 16 * (2 ^ e * w) := by ring
  have hK2 : 2 ^ (e + 1) * (9 * w) = 18 * (2 ^ e * w) := by ring
  rw [hK2]
  rw [hK] at hx
  generalize 2 ^ e * w = K at hx ⊢
  have hx1 : x % 2 = 1 := by omega
  have e1 : collatzT x = (3 * x + 1) / 2 := collatzT_of_odd hx1
  have hT1 : collatzT x % 2 = 1 := by omega
  have e2 : collatzT (collatzT x) = (3 * collatzT x + 1) / 2 := collatzT_of_odd hT1
  have hT2 : collatzT (collatzT x) % 2 = 0 := by omega
  have e3 : collatzT (collatzT (collatzT x)) = collatzT (collatzT x) / 2 := collatzT_of_even hT2
  have hT3 : collatzT (collatzT (collatzT x)) % 2 = 1 := by omega
  have i3 : collatzT^[3] x = collatzT (collatzT (collatzT x)) := rfl
  have i2 : collatzT^[2] x = collatzT (collatzT x) := rfl
  refine ⟨?_, by omega, ?_⟩
  · simp [parityWord_succ, parityWord_zero, hx1, hT1, hT2]
  · exact arrivals_three x hx1 hT1 hT2 hT3

theorem blocks (k : ℕ) : ∀ (r' w x : ℕ), 1 ≤ r' → 0 < w → x + 5 = 2 ^ (3 * k + r') * w →
    parityWord x (3 * k) = (List.replicate k [true, true, false]).flatten ∧
      collatzT^[3 * k] x + 5 = 2 ^ r' * 9 ^ k * w ∧ arrivals x (3 * k) = k := by
  induction k with
  | zero => intro r' w x _ _ hx; simpa [parityWord_zero, arrivals_zero] using hx
  | succ k ih =>
    intro r' w x hr hw hx
    obtain ⟨r'', rfl⟩ : ∃ r'', r' = r'' + 1 := ⟨r' - 1, by omega⟩
    have hx' : x + 5 = 2 ^ ((3 * k + r'') + 4) * w := by
      rw [hx]; congr 2; ring
    obtain ⟨b1, b2, b3⟩ := block_step (3 * k + r'') w x hw hx'
    have b2' : collatzT^[3] x + 5 = 2 ^ (3 * k + (r'' + 1)) * (9 * w) := by
      rw [b2]; congr 2
    obtain ⟨c1, c2, c3⟩ := ih (r'' + 1) (9 * w) _ (by omega) (by omega) b2'
    have e : 3 * (k + 1) = 3 + 3 * k := by ring
    rw [e, parityWord_add, iter_add, arrivals_add, b1, b3, c1, c3, List.replicate_succ,
      List.flatten_cons]
    refine ⟨rfl, ?_, by ring⟩
    rw [c2]; ring

theorem comp_step (e c y : ℕ) (_hc : 0 < c) (hy : y = 2 ^ (e + 3) * c + 1) :
    parityWord y 2 = [true, false] ∧ collatzT^[2] y = 2 ^ (e + 1) * (3 * c) + 1 ∧
      arrivals y 2 = 1 := by
  have hK : 2 ^ (e + 3) * c = 8 * (2 ^ e * c) := by ring
  have hK2 : 2 ^ (e + 1) * (3 * c) = 6 * (2 ^ e * c) := by ring
  rw [hK2]
  rw [hK] at hy
  generalize 2 ^ e * c = K at hy ⊢
  have hy1 : y % 2 = 1 := by omega
  have e1 : collatzT y = (3 * y + 1) / 2 := collatzT_of_odd hy1
  have hT1 : collatzT y % 2 = 0 := by omega
  have e2 : collatzT (collatzT y) = collatzT y / 2 := collatzT_of_even hT1
  have hT2 : collatzT (collatzT y) % 2 = 1 := by omega
  have i2 : collatzT^[2] y = collatzT (collatzT y) := rfl
  refine ⟨?_, by omega, ?_⟩
  · simp [parityWord_succ, parityWord_zero, hy1, hT1]
  · exact arrivals_two y hy1 hT1 hT2

theorem blocksC (k : ℕ) : ∀ (e c y : ℕ), 0 < c → y = 2 ^ (2 * k + e + 1) * c + 1 →
    parityWord y (2 * k) = (List.replicate k [true, false]).flatten ∧
      collatzT^[2 * k] y = 2 ^ (e + 1) * 3 ^ k * c + 1 ∧ arrivals y (2 * k) = k := by
  induction k with
  | zero => intro e c y _ hy; simpa [parityWord_zero, arrivals_zero] using hy
  | succ k ih =>
    intro e c y hc hy
    have hy' : y = 2 ^ ((2 * k + e) + 3) * c + 1 := by
      rw [hy]; congr 3; ring
    obtain ⟨b1, b2, b3⟩ := comp_step (2 * k + e) c y hc hy'
    have b2' : collatzT^[2] y = 2 ^ (2 * k + e + 1) * (3 * c) + 1 := b2
    obtain ⟨c1, c2, c3⟩ := ih e (3 * c) _ (by omega) b2'
    have e' : 2 * (k + 1) = 2 + 2 * k := by ring
    rw [e', parityWord_add, iter_add, arrivals_add, b1, b3, c1, c3, List.replicate_succ,
      List.flatten_cons]
    refine ⟨rfl, ?_, by ring⟩
    rw [c2]; ring

/-! ## The boundary -/

theorem even_pow_mul (r W : ℕ) (hr : 1 ≤ r) : (2 ^ r * W) % 2 = 0 := by
  have : 2 ∣ 2 ^ r * W := Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) _
  omega

theorem exit_src {p q r u : ℕ} (hP : Params p q r u) (i : ℕ) (hi : i ≤ q) :
    parityWord (exitZ q r u) (3 * i) = (List.replicate i [true, true, false]).flatten ∧
      collatzT^[3 * i] (exitZ q r u) + 5 = 2 ^ (3 * (q - i) + r) * 9 ^ i * u ∧
      arrivals (exitZ q r u) (3 * i) = i := by
  obtain ⟨hp, hq, hr, hu, hu2⟩ := hP
  refine blocks i (3 * (q - i) + r) u _ (by omega) hu ?_
  rw [exitZ_add q r u hq (by omega) hu]
  congr 2; omega

theorem exit_cmp {p q r u : ℕ} (hP : Params p q r u) (j : ℕ) (hj : j ≤ q) :
    parityWord (exitZ q r u + 6) (2 * j) = (List.replicate j [true, false]).flatten ∧
      collatzT^[2 * j] (exitZ q r u + 6) = 2 ^ (3 * q + r - 2 * j) * 3 ^ j * u + 1 ∧
      arrivals (exitZ q r u + 6) (2 * j) = j := by
  obtain ⟨hp, hq, hr, hu, hu2⟩ := hP
  have hz := exitZ_add q r u hq (by omega) hu
  obtain ⟨e, he⟩ : ∃ e, e + 1 = 3 * q + r - 2 * j := ⟨3 * q + r - 2 * j - 1, by omega⟩
  have := blocksC j e u (exitZ q r u + 6) hu (by
    rw [show 2 * j + e + 1 = 3 * q + r by omega, ← hz])
  rw [he] at this
  exact this

theorem exit_srcQ {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) (i : ℕ)
    (hi : i ≤ q) :
    qClock n (67 + 11 * p + 3 * i) = 19 + 2 * p + i ∧
      collatzT^[67 + 11 * p + 3 * i] n + 5 = 2 ^ (3 * (q - i) + r) * 9 ^ i * u ∧
      collatzT^[67 + 11 * p + 3 * i] n % 2 = 1 := by
  obtain ⟨y, h, hpar, hz, h3, hN, hy, hrel, hlow, harr1, harr2, hcend⟩ := exit_core hP hE
  obtain ⟨s1, s2, s3⟩ := exit_src hP i hi
  have hr : 1 ≤ 3 * (q - i) + r := by have := hP.2.2.1; omega
  have hev := even_pow_mul (3 * (q - i) + r) (9 ^ i * u) hr
  have hT : collatzT^[67 + 11 * p + 3 * i] n = collatzT^[3 * i] (exitZ q r u) := by
    rw [iter_add, hz]
  rw [hT]
  have hodd : collatzT^[3 * i] (exitZ q r u) % 2 = 1 := by
    rw [show 2 ^ (3 * (q - i) + r) * 9 ^ i * u = 2 ^ (3 * (q - i) + r) * (9 ^ i * u) by ring]
      at s2
    omega
  refine ⟨?_, s2, hodd⟩
  unfold qClock
  rw [arrivals_add, harr1, hz, s3, if_neg (by omega)]
  omega

theorem exit_cmpQ {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) (j : ℕ)
    (hj : j ≤ q) :
    qClock (companion n) (65 + 11 * p + 2 * j) = 13 + 2 * p + j ∧
      collatzT^[65 + 11 * p + 2 * j] (companion n) = 2 ^ (3 * q + r - 2 * j) * 3 ^ j * u + 1 ∧
      collatzT^[65 + 11 * p + 2 * j] (companion n) % 2 = 1 := by
  obtain ⟨y, h, hpar, hz, h3, hN, hy, hrel, hlow, harr1, harr2, hcend⟩ := exit_core hP hE
  obtain ⟨s1, s2, s3⟩ := exit_cmp hP j hj
  have hr : 1 ≤ 3 * q + r - 2 * j := by have := hP.2.2.1; omega
  have hev := even_pow_mul (3 * q + r - 2 * j) (3 ^ j * u) hr
  have hT : collatzT^[65 + 11 * p + 2 * j] (companion n) = collatzT^[2 * j] (exitZ q r u + 6) := by
    rw [iter_add, hcend]
  have hs2 : collatzT^[65 + 11 * p + 2 * j] (companion n) = 2 ^ (3 * q + r - 2 * j) * 3 ^ j * u + 1 := by
    rw [hT]; exact s2
  have hodd : collatzT^[65 + 11 * p + 2 * j] (companion n) % 2 = 1 := by
    rw [hs2, show 2 ^ (3 * q + r - 2 * j) * 3 ^ j * u = 2 ^ (3 * q + r - 2 * j) * (3 ^ j * u) by ring]
    omega
  refine ⟨?_, hs2, hodd⟩
  unfold qClock
  rw [arrivals_add, harr2, hcend, s3, if_neg (by omega)]
  omega

theorem boundary_holds : boundary := by
  intro p q r u n hP hE
  obtain ⟨y, h, hpar, hz, h3, hN, hy, hrel, hlow, harr1, harr2, hcend⟩ := exit_core hP hE
  have hodd := exitZ_odd hP
  have e65 : 67 + 11 * p - 2 = 65 + 11 * p := by omega
  have hq : q ≤ q := le_refl q
  obtain ⟨a1, a2, a3⟩ := exit_srcQ hP hE q hq
  obtain ⟨b1, b2, b3⟩ := exit_cmpQ hP hE q hq
  obtain ⟨s1, -, -⟩ := exit_src hP q hq
  obtain ⟨c1, -, -⟩ := exit_cmp hP q hq
  have hb : exitZ q r u + 6 = collatzT^[65 + 11 * p] (companion n) := hcend.symm
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold qClock; rw [hz, harr1, if_neg (by omega)]; rfl
  · rw [e65]; unfold qClock; rw [hcend, harr2, if_neg (by omega)]; rfl
  · rw [hz]; exact s1
  · rw [e65, hcend]; exact c1
  · have : collatzT^[67 + 11 * p + 3 * q] n + 5 = 2 ^ r * 3 ^ (2 * q) * u := by
      rw [a2, Nat.sub_self, pow_mul]; norm_num
    unfold boundaryX; omega
  · rw [e65]
    have := b2
    rw [show 3 * q + r - 2 * q = q + r by omega] at this
    unfold boundaryY; rw [this]
  · rw [a1]
  · rw [e65]; exact b1

/-! ## The original condition -/

theorem wordEq {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) :
    2 ^ (67 + 11 * p) * exitZ q r u = 3 ^ (44 + 7 * p) * n + carryB p := by
  obtain ⟨y, h, hpar, hz, -⟩ := exit_core hP hE
  have := wordFormula_holds p n hpar
  rw [hz] at this
  exact this

theorem exit_n_eq {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) :
    n = exitN p q r u := by
  have := wordEq hP hE
  unfold exitN
  rw [this, Nat.add_sub_cancel, Nat.mul_div_cancel_left _ (by positivity)]

theorem cong_of_exit {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) :
    Nat.ModEq (3 ^ (44 + 7 * p + 1)) (u * 2 ^ (67 + 11 * p + 3 * q + r))
      (carryB p + 5 * 2 ^ (67 + 11 * p)) := by
  obtain ⟨y, h, hpar, hz, h3, -⟩ := exit_core hP hE
  have hw := wordEq hP hE
  have hz5 := exitZ_add q r u hP.2.1 (by have := hP.2.2.1; omega) hP.2.2.2.1
  obtain ⟨k, hk⟩ := h3
  have e1 : u * 2 ^ (67 + 11 * p + 3 * q + r) =
      (carryB p + 5 * 2 ^ (67 + 11 * p)) + 3 ^ (44 + 7 * p + 1) * k := by
    calc u * 2 ^ (67 + 11 * p + 3 * q + r)
        = 2 ^ (67 + 11 * p) * (2 ^ (3 * q + r) * u) := by ring
      _ = 2 ^ (67 + 11 * p) * (exitZ q r u + 5) := by rw [hz5]
      _ = 2 ^ (67 + 11 * p) * exitZ q r u + 5 * 2 ^ (67 + 11 * p) := by ring
      _ = (carryB p + 5 * 2 ^ (67 + 11 * p)) + 3 ^ (44 + 7 * p + 1) * k := by
        rw [hw, hk]; ring
  unfold Nat.ModEq
  rw [e1, Nat.add_mul_mod_self_left]

theorem k64 (k : ℕ) (h : (34961727489583 + 3 ^ 36 * k) % 16384 = 2031) : 64 ∣ k := by
  have e : 34961727489583 + 3 ^ 36 * k =
      47 + 17 * k + 64 * (546276992024 + 2345228676515611 * k) := by ring
  rw [e] at h
  generalize 546276992024 + 2345228676515611 * k = m at h
  omega

theorem n_origin (n j : ℕ) (hn : n = 2098057969659 + 2 ^ 53 * (64 * j)) (h3 : 3 ∣ n) :
    ∃ l, n = origin l := by
  have e : n = 3 * (699352656553 + 192153584101141162 * j) + 2 * j := by
    rw [hn]; ring
  rw [e] at h3
  generalize 699352656553 + 192153584101141162 * j = m at h3 e
  obtain ⟨l, hl⟩ : 3 ∣ j := by omega
  refine ⟨l, ?_⟩
  rw [hn, hl]
  unfold origin
  ring

theorem prefix_facts (n : ℕ) (hpar : parityWord n 53 = prefixWord) (hN : N0 ≤ n) :
    ∃ k : ℕ, n = N0 + 2 ^ 53 * k ∧ collatzT^[53] n = 34961727489583 + 3 ^ 36 * k := by
  have hmod : n % 2 ^ 53 = N0 % 2 ^ 53 := (parityWord_eq_iff 53 n N0).1 (by rw [hpar]; rfl)
  obtain ⟨k, hk⟩ := (Nat.modEq_iff_dvd' hN).1 hmod.symm
  have hn : n = N0 + 2 ^ 53 * k := by omega
  refine ⟨k, hn, ?_⟩
  have h1 := carry_forward prefixWord n (by rw [prefixWord, parityWord_length]; exact hpar)
  have h0 := carry_forward prefixWord N0 (by rw [prefixWord, parityWord_length])
  have hl : prefixWord.length = 53 := by rw [prefixWord, parityWord_length]
  have hc : prefixWord.count true = 36 := count53
  have hy0 : collatzT^[53] N0 = 34961727489583 := by
    have := T53 0
    simpa [origin, N0] using this
  rw [hl, hc] at h1 h0
  rw [hy0] at h0
  generalize cB prefixWord = C at h1 h0
  generalize collatzT^[53] n = Z at h1 ⊢
  apply Nat.eq_of_mul_eq_mul_left (show 0 < 2 ^ 53 by positivity)
  calc 2 ^ 53 * Z = 3 ^ 36 * n + C := h1
    _ = 3 ^ 36 * N0 + C + 2 ^ 53 * (3 ^ 36 * k) := by rw [hn]; ring
    _ = 2 ^ 53 * 34961727489583 + 2 ^ 53 * (3 ^ 36 * k) := by rw [h0]
    _ = 2 ^ 53 * (34961727489583 + 3 ^ 36 * k) := by ring

/-! ## The converse of the original condition and the realizations -/

theorem exit_of_cong {p q r u : ℕ} (hP : Params p q r u)
    (hc : Nat.ModEq (3 ^ (44 + 7 * p + 1)) (u * 2 ^ (67 + 11 * p + 3 * q + r))
      (carryB p + 5 * 2 ^ (67 + 11 * p))) (hN : N0 ≤ exitN p q r u) :
    IsExit p q r u (exitN p q r u) := by
  have hz5 := exitZ_add q r u hP.2.1 (by have := hP.2.2.1; omega) hP.2.2.2.1
  have hNpos : 0 < exitN p q r u := lt_of_lt_of_le (by unfold N0; norm_num) hN
  have hle : carryB p < 2 ^ (67 + 11 * p) * exitZ q r u := by
    by_contra hcon
    have h0 : 2 ^ (67 + 11 * p) * exitZ q r u - carryB p = 0 :=
      Nat.sub_eq_zero_of_le (not_lt.1 hcon)
    have : exitN p q r u = 0 := by unfold exitN; rw [h0]; simp
    omega
  obtain ⟨W, hW⟩ : ∃ W, W = 2 ^ (67 + 11 * p) * exitZ q r u - carryB p := ⟨_, rfl⟩
  have hexN : exitN p q r u = W / 3 ^ (44 + 7 * p) := by rw [hW]; rfl
  have hWB : W + carryB p = 2 ^ (67 + 11 * p) * exitZ q r u := by
    rw [hW]; exact Nat.sub_add_cancel hle.le
  have e1 : W + (carryB p + 5 * 2 ^ (67 + 11 * p)) = u * 2 ^ (67 + 11 * p + 3 * q + r) := by
    calc W + (carryB p + 5 * 2 ^ (67 + 11 * p))
        = (W + carryB p) + 5 * 2 ^ (67 + 11 * p) := by ring
      _ = 2 ^ (67 + 11 * p) * (exitZ q r u + 5) := by rw [hWB]; ring
      _ = 2 ^ (67 + 11 * p) * (2 ^ (3 * q + r) * u) := by rw [hz5]
      _ = u * 2 ^ (67 + 11 * p + 3 * q + r) := by ring
  have hmod : Nat.ModEq (3 ^ (44 + 7 * p + 1)) (W + (carryB p + 5 * 2 ^ (67 + 11 * p)))
      (0 + (carryB p + 5 * 2 ^ (67 + 11 * p))) := by
    rw [zero_add, e1]; exact hc
  have hW0 := Nat.ModEq.add_right_cancel' _ hmod
  obtain ⟨k, hk⟩ := (Nat.modEq_zero_iff_dvd).1 hW0
  have hn : exitN p q r u = 3 * k := by
    rw [hexN, hk, show 3 ^ (44 + 7 * p + 1) * k = 3 ^ (44 + 7 * p) * (3 * k) by ring,
      Nat.mul_div_cancel_left _ (by positivity)]
  have hsum : 3 ^ (44 + 7 * p) * exitN p q r u + carryB p = 2 ^ (67 + 11 * p) * exitZ q r u := by
    rw [hn, ← hWB, hk]; ring
  have hpar : parityWord (exitN p q r u) (67 + 11 * p) = sourceWord p := by
    have := carry_converse (sourceWord p) (exitN p q r u) (by
      rw [sourceWord_length, carry_count, ← carryB_eq]; exact ⟨exitZ q r u, hsum⟩)
    rwa [sourceWord_length] at this
  have hT : collatzT^[67 + 11 * p] (exitN p q r u) = exitZ q r u := by
    have := carry_forward (sourceWord p) (exitN p q r u) (by
      rw [sourceWord_length]; exact hpar)
    rw [sourceWord_length, carry_count, ← carryB_eq, hsum] at this
    exact Nat.eq_of_mul_eq_mul_left (by positivity) this
  have hlen : prefixWord.length = 53 := by rw [prefixWord, parityWord_length]
  have hp2 : parityWord (exitN p q r u) 53 = prefixWord ∧
      parityWord (collatzT^[53] (exitN p q r u)) (14 + 11 * p) =
        srcWord (Rule.D :: List.replicate p Rule.P) := by
    have h := hpar
    rw [sourceWord, show 67 + 11 * p = 53 + (14 + 11 * p) by ring, parityWord_add] at h
    exact List.append_inj h (by rw [parityWord_length, hlen])
  obtain ⟨k', hn', hz0⟩ := prefix_facts _ hp2.1 hN
  have hs : parityWord (collatzT^[53] (exitN p q r u))
      (srcWord (Rule.D :: List.replicate p Rule.P)).length =
        srcWord (Rule.D :: List.replicate p Rule.P) := by
    rw [(srcWord_dp p).1]; exact hp2.2
  have hF := source_follows2 (Rule.D :: List.replicate p Rule.P) (dp_ne p) _ hs
  have hD := ((follows2_cons_DP Rule.D (by decide) _ _).1 hF).1
  have hmD := (WordsOf_cyl Rule.D _).1 hD
  simp only [src_len_D, Rule.gS] at hmD
  rw [hz0] at hmD
  norm_num at hmD
  obtain ⟨j, hj⟩ := k64 k' hmD
  obtain ⟨l, hl⟩ := n_origin (exitN p q r u) j (by rw [hn', hj]; rfl) ⟨k, hn⟩
  refine ⟨l, hl, (occurs_iff_follows2 l _).2 ?_, hT⟩
  rw [← T53 l, ← hl]
  exact hF

theorem originalCondition_holds : originalCondition := by
  intro p q r u hP
  refine ⟨fun n hE => exit_n_eq hP hE, ⟨fun hE => ⟨cong_of_exit hP hE, ?_⟩,
    fun h => exit_of_cong hP h.1 h.2⟩⟩
  obtain ⟨-, -, -, -, -, hN, -⟩ := exit_core hP hE
  exact hN

/-! ## Ranks along the windows -/

theorem rank_mul (x : ℕ) :
    rank x * 3 ^ padicValNat 3 (x + 1) = 2 ^ padicValNat 3 (x + 1) * (x + 1) := by
  have hd2 : 2 ^ padicValNat 2 (x + 1) ∣ x + 1 := pow_padicValNat_dvd
  have hd3 : 3 ^ padicValNat 3 (x + 1) ∣ x + 1 := pow_padicValNat_dvd
  unfold rank
  generalize padicValNat 2 (x + 1) = k at hd2 ⊢
  generalize padicValNat 3 (x + 1) = s at hd3 ⊢
  have hco : Nat.Coprime (2 ^ k) (3 ^ s) := Nat.Coprime.pow _ _ (by norm_num)
  obtain ⟨v, hv⟩ := hco.mul_dvd_of_dvd_of_dvd hd2 hd3
  have hdiv : (x + 1) / (2 ^ k * 3 ^ s) = v := by
    rw [hv, Nat.mul_div_cancel_left _ (by positivity)]
  rw [hdiv, hv]
  ring

theorem padicValNat3_eq (m k : ℕ) (hm : m ≠ 0) (h1 : 3 ^ k ∣ m) (h2 : ¬ 3 ^ (k + 1) ∣ m) :
    padicValNat 3 m = k := by
  have a1 := (padicValNat_dvd_iff_le (p := 3) hm).1 h1
  have a2 : ¬ k + 1 ≤ padicValNat 3 m := fun h => h2 ((padicValNat_dvd_iff_le hm).2 h)
  omega

theorem rank_not_dvd (x : ℕ) (h : ¬ 3 ∣ x + 1) : rank x = x + 1 := by
  have := rank_mul x
  rw [padicValNat.eq_zero_of_not_dvd h] at this
  simpa using this

theorem rank_val1 (x : ℕ) (h1 : 3 ∣ x + 1) (h2 : ¬ 9 ∣ x + 1) : 3 * rank x = 2 * (x + 1) := by
  have := rank_mul x
  rw [padicValNat3_eq (x + 1) 1 (by omega) (by simpa using h1) (by simpa using h2)] at this
  simpa [mul_comm] using this

theorem rank_val3 (x : ℕ) (h1 : 27 ∣ x + 1) (h2 : ¬ 81 ∣ x + 1) : 27 * rank x = 8 * (x + 1) := by
  have := rank_mul x
  rw [padicValNat3_eq (x + 1) 3 (by omega) (by simpa using h1) (by simpa using h2)] at this
  simpa [mul_comm] using this

theorem exit_big {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) :
    6 * n + 1 ≤ exitZ q r u := by
  obtain ⟨y, h, hpar, hz, h3, hN, hy, hrel, hlow, -⟩ := exit_core hP hE
  have hn : 0 < n := lt_of_lt_of_le (by unfold N0; norm_num) hN
  have hyz : y ≤ exitZ q r u := by
    have h1 : 2 ^ (11 * p) * (y + 61) ≤ 2 ^ (11 * p) * (exitZ q r u + 61) := by
      rw [hrel]
      have : 2 ^ (11 * p) ≤ 3 ^ (7 * p) := by
        calc 2 ^ (11 * p) = 2048 ^ p := by rw [pow_mul]; norm_num
          _ ≤ 2187 ^ p := Nat.pow_le_pow_left (by norm_num) p
          _ = 3 ^ (7 * p) := by rw [pow_mul]; norm_num
      exact Nat.mul_le_mul_right _ this
    have := Nat.le_of_mul_le_mul_left h1 (by positivity)
    omega
  have hy6 : 6 * n < y := by
    have h2 : 2 ^ 67 * (6 * n) < 2 ^ 67 * y := by
      have : 2 ^ 67 * (6 * n) < 3 ^ 44 * n := by norm_num; omega
      omega
    exact Nat.lt_of_mul_lt_mul_left h2
  omega

theorem exit_mod {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) :
    ∃ s : ℕ, exitZ q r u + 61 = 2187 * s := by
  obtain ⟨y, h, hpar, hz, h3, hN, hy, hrel, -⟩ := exit_core hP hE
  have hp := hP.1
  have h7 : 3 ^ 7 ∣ 2 ^ (11 * p) * (exitZ q r u + 61) := by
    rw [hrel]
    exact Dvd.dvd.mul_right (pow_dvd_pow 3 (by omega)) _
  have hco : Nat.Coprime (3 ^ 7) (2 ^ (11 * p)) := Nat.Coprime.pow _ _ (by norm_num)
  obtain ⟨s, hs⟩ := hco.dvd_of_dvd_mul_left h7
  exact ⟨s, by rw [hs]; norm_num⟩

/-! ## The post-exit windows -/

theorem isExit_odd {p q r u n : ℕ} (hE : IsExit p q r u n) :
    n % 2 = 1 ∧ companion n % 2 = 1 := by
  obtain ⟨l, rfl, -⟩ := hE
  exact ⟨origin_odd l, companion_odd l⟩

theorem window_src {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) (i : ℕ)
    (hi : i ≤ q) :
    burstSucc^[19 + 2 * p + i] (burstAddr n) = burstAddr (collatzT^[67 + 11 * p + 3 * i] n) := by
  obtain ⟨a1, a2, a3⟩ := exit_srcQ hP hE i hi
  have := clockIsQ_holds n (67 + 11 * p + 3 * i) (isExit_odd hE).1
  rw [a1, oddPart_of_odd a3] at this
  exact this

theorem window_cmp {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) (j : ℕ)
    (hj : j ≤ q) :
    burstSucc^[13 + 2 * p + j] (burstAddr (companion n)) =
      burstAddr (collatzT^[65 + 11 * p + 2 * j] (companion n)) := by
  obtain ⟨b1, b2, b3⟩ := exit_cmpQ hP hE j hj
  have := clockIsQ_holds (companion n) (65 + 11 * p + 2 * j) (isExit_odd hE).2
  rw [b1, oddPart_of_odd b3] at this
  exact this

theorem src_rank {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) (i : ℕ)
    (hi : i ≤ q) :
    (i = 0 → 3 * rank (collatzT^[67 + 11 * p + 3 * i] n) = 2 * (exitZ q r u + 1)) ∧
      (1 ≤ i → rank (collatzT^[67 + 11 * p + 3 * i] n) =
          collatzT^[67 + 11 * p + 3 * i] n + 1 ∧
        9 * (exitZ q r u + 5) ≤ 8 * (collatzT^[67 + 11 * p + 3 * i] n + 5)) := by
  obtain ⟨y, h, hpar, hz, -⟩ := exit_core hP hE
  obtain ⟨a1, a2, a3⟩ := exit_srcQ hP hE i hi
  obtain ⟨s, hs⟩ := exit_mod hP hE
  have hz5 := exitZ_add q r u hP.2.1 (by have := hP.2.2.1; omega) hP.2.2.2.1
  refine ⟨?_, ?_⟩
  · rintro rfl
    have e : collatzT^[67 + 11 * p + 3 * 0] n = exitZ q r u := by simpa using hz
    rw [e]
    exact rank_val1 _ (by omega) (by omega)
  · intro hi1
    obtain ⟨i', rfl⟩ : ∃ i', i = i' + 1 := ⟨i - 1, by omega⟩
    have h9 : 9 ∣ 2 ^ (3 * (q - (i' + 1)) + r) * 9 ^ (i' + 1) * u := by
      have : 9 ∣ 9 ^ (i' + 1) := by
        have := pow_dvd_pow 9 (show 1 ≤ i' + 1 by omega)
        simpa using this
      exact Dvd.dvd.mul_right (Dvd.dvd.mul_left this _) _
    refine ⟨rank_not_dvd _ (by omega), ?_⟩
    have hpow : 2 ^ (3 * q + r) = 2 ^ (3 * (q - (i' + 1)) + r) * 8 ^ (i' + 1) := by
      rw [show (8 : ℕ) = 2 ^ 3 by norm_num, ← pow_mul, ← pow_add]
      congr 1; omega
    have h89 : 8 ^ i' ≤ 9 ^ i' := Nat.pow_le_pow_left (by norm_num) i'
    have h89' : 9 * 8 ^ (i' + 1) ≤ 8 * 9 ^ (i' + 1) := by
      rw [pow_succ, pow_succ]; nlinarith [h89]
    have key : 9 * (2 ^ (3 * (q - (i' + 1)) + r) * 8 ^ (i' + 1) * u) ≤
        8 * (2 ^ (3 * (q - (i' + 1)) + r) * 9 ^ (i' + 1) * u) := by
      calc 9 * (2 ^ (3 * (q - (i' + 1)) + r) * 8 ^ (i' + 1) * u)
          = (9 * 8 ^ (i' + 1)) * (2 ^ (3 * (q - (i' + 1)) + r) * u) := by ring
        _ ≤ (8 * 9 ^ (i' + 1)) * (2 ^ (3 * (q - (i' + 1)) + r) * u) :=
          Nat.mul_le_mul_right _ h89'
        _ = 8 * (2 ^ (3 * (q - (i' + 1)) + r) * 9 ^ (i' + 1) * u) := by ring
    rw [hpow] at hz5
    rw [a2]
    omega

theorem cmp_rank {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) (j : ℕ)
    (hj : j ≤ q) :
    (j = 0 → 27 * rank (collatzT^[65 + 11 * p + 2 * j] (companion n)) = 8 * (exitZ q r u + 7)) ∧
      (1 ≤ j → rank (collatzT^[65 + 11 * p + 2 * j] (companion n)) =
          collatzT^[65 + 11 * p + 2 * j] (companion n) + 1 ∧
        4 * collatzT^[65 + 11 * p + 2 * j] (companion n) ≤ 3 * (exitZ q r u + 5) + 4) ∧
      (j = 1 → 3 * (exitZ q r u + 5) + 4 ≤ 4 * collatzT^[65 + 11 * p + 2 * j] (companion n)) ∧
      (2 ≤ j → 16 * collatzT^[65 + 11 * p + 2 * j] (companion n) ≤ 9 * (exitZ q r u + 5) + 16) := by
  obtain ⟨y, h, hpar, hz, h3, hN, hy, hrel, hlow, harr1, harr2, hcend⟩ := exit_core hP hE
  obtain ⟨b1, b2, b3⟩ := exit_cmpQ hP hE j hj
  obtain ⟨s, hs⟩ := exit_mod hP hE
  have hz5 := exitZ_add q r u hP.2.1 (by have := hP.2.2.1; omega) hP.2.2.2.1
  have hr1 := hP.2.2.1
  refine ⟨?_, ?_, ?_, ?_⟩
  · rintro rfl
    have e : collatzT^[65 + 11 * p + 2 * 0] (companion n) = exitZ q r u + 6 := by simpa using hcend
    rw [e]
    exact rank_val3 _ (by omega) (by omega)
  · intro hj1
    obtain ⟨j', rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
    have h3d : 3 ∣ 2 ^ (3 * q + r - 2 * (j' + 1)) * 3 ^ (j' + 1) * u := by
      have : 3 ∣ 3 ^ (j' + 1) := dvd_pow_self 3 (by omega)
      exact Dvd.dvd.mul_right (Dvd.dvd.mul_left this _) _
    refine ⟨rank_not_dvd _ (by omega), ?_⟩
    have hpow : 2 ^ (3 * q + r) = 2 ^ (3 * q + r - 2 * (j' + 1)) * 4 ^ (j' + 1) := by
      rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, ← pow_add]
      congr 1; omega
    have h34 : 3 ^ j' ≤ 4 ^ j' := Nat.pow_le_pow_left (by norm_num) j'
    have h34' : 4 * 3 ^ (j' + 1) ≤ 3 * 4 ^ (j' + 1) := by
      rw [pow_succ, pow_succ]; nlinarith [h34]
    have key : 4 * (2 ^ (3 * q + r - 2 * (j' + 1)) * 3 ^ (j' + 1) * u) ≤
        3 * (2 ^ (3 * q + r - 2 * (j' + 1)) * 4 ^ (j' + 1) * u) := by
      calc 4 * (2 ^ (3 * q + r - 2 * (j' + 1)) * 3 ^ (j' + 1) * u)
          = (4 * 3 ^ (j' + 1)) * (2 ^ (3 * q + r - 2 * (j' + 1)) * u) := by ring
        _ ≤ (3 * 4 ^ (j' + 1)) * (2 ^ (3 * q + r - 2 * (j' + 1)) * u) :=
          Nat.mul_le_mul_right _ h34'
        _ = 3 * (2 ^ (3 * q + r - 2 * (j' + 1)) * 4 ^ (j' + 1) * u) := by ring
    rw [hpow] at hz5
    rw [b2]
    omega
  · rintro rfl
    have hpow : 2 ^ (3 * q + r) = 2 ^ (3 * q + r - 2 * 1) * 4 ^ 1 := by
      rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, ← pow_add]
      congr 1; omega
    rw [hpow] at hz5
    rw [b2]
    have h1 : 2 ^ (3 * q + r - 2 * 1) * 3 ^ 1 * u = 3 * (2 ^ (3 * q + r - 2 * 1) * u) := by ring
    have h2 : 2 ^ (3 * q + r - 2 * 1) * 4 ^ 1 * u = 4 * (2 ^ (3 * q + r - 2 * 1) * u) := by ring
    rw [h2] at hz5
    rw [h1]
    omega
  · intro hj2
    obtain ⟨j', rfl⟩ : ∃ j', j = j' + 2 := ⟨j - 2, by omega⟩
    have hpow : 2 ^ (3 * q + r) = 2 ^ (3 * q + r - 2 * (j' + 2)) * 4 ^ (j' + 2) := by
      rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, ← pow_add]
      congr 1; omega
    have h34 : 3 ^ j' ≤ 4 ^ j' := Nat.pow_le_pow_left (by norm_num) j'
    have h34' : 16 * 3 ^ (j' + 2) ≤ 9 * 4 ^ (j' + 2) := by
      rw [pow_add, pow_add]; nlinarith [h34]
    have key : 16 * (2 ^ (3 * q + r - 2 * (j' + 2)) * 3 ^ (j' + 2) * u) ≤
        9 * (2 ^ (3 * q + r - 2 * (j' + 2)) * 4 ^ (j' + 2) * u) := by
      calc 16 * (2 ^ (3 * q + r - 2 * (j' + 2)) * 3 ^ (j' + 2) * u)
          = (16 * 3 ^ (j' + 2)) * (2 ^ (3 * q + r - 2 * (j' + 2)) * u) := by ring
        _ ≤ (9 * 4 ^ (j' + 2)) * (2 ^ (3 * q + r - 2 * (j' + 2)) * u) :=
          Nat.mul_le_mul_right _ h34'
        _ = 9 * (2 ^ (3 * q + r - 2 * (j' + 2)) * 4 ^ (j' + 2) * u) := by ring
    rw [hpow] at hz5
    rw [b2]
    omega

/-! ## Injectivity at the boundary -/

theorem val2_mul (r m : ℕ) (hm : m % 2 = 1) : padicValNat 2 (2 ^ r * m) = r := by
  have hm0 : m ≠ 0 := by omega
  rw [padicValNat.mul (by positivity) hm0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd (by omega)]
  simp

theorem val3_mul (r m : ℕ) (hm : ¬ 3 ∣ m) : padicValNat 3 (3 ^ r * m) = r := by
  have hm0 : m ≠ 0 := by rintro rfl; exact hm (dvd_zero 3)
  rw [padicValNat.mul (by positivity) hm0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hm]
  simp

theorem boundaryX_add (q r u : ℕ) (hq : 1 ≤ q) (hr : 1 ≤ r) (hu : 0 < u) :
    boundaryX q r u + 5 = 2 ^ r * 3 ^ (2 * q) * u := by
  have h2 : 2 ≤ 2 ^ r := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ r := Nat.pow_le_pow_right (by norm_num) hr
  have h9 : 9 ≤ 3 ^ (2 * q) := by
    calc 9 = 3 ^ 2 := by norm_num
      _ ≤ 3 ^ (2 * q) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have : 18 ≤ 2 ^ r * 3 ^ (2 * q) * u := by
    calc 18 = 2 * 9 * 1 := by norm_num
      _ ≤ 2 ^ r * 3 ^ (2 * q) * u := Nat.mul_le_mul (Nat.mul_le_mul h2 h9) hu
  unfold boundaryX
  omega

theorem rank_boundaryX (q r u : ℕ) (hq : 1 ≤ q) (hr : 1 ≤ r) (hu : 0 < u) :
    rank (boundaryX q r u) = boundaryX q r u + 1 := by
  apply rank_not_dvd
  have h := boundaryX_add q r u hq hr hu
  have h9 : 9 ∣ 2 ^ r * 3 ^ (2 * q) * u := by
    have : 3 ^ 2 ∣ 3 ^ (2 * q) := pow_dvd_pow 3 (by omega)
    have h9' : 9 ∣ 3 ^ (2 * q) := by simpa using this
    exact Dvd.dvd.mul_right (Dvd.dvd.mul_left h9' _) _
  omega

theorem u_not3 {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) : ¬ 3 ∣ u := by
  obtain ⟨s, hs⟩ := exit_mod hP hE
  have hz5 := exitZ_add q r u hP.2.1 (by have := hP.2.2.1; omega) hP.2.2.2.1
  intro h3
  have : 3 ∣ 2 ^ (3 * q + r) * u := Dvd.dvd.mul_left h3 _
  omega

theorem val3_exit {p q r u n : ℕ} (hP : Params p q r u) (hE : IsExit p q r u n) :
    padicValNat 3 (exitZ q r u + 61) = 7 * p := by
  obtain ⟨y, h, hpar, hz, h3, hN, hy, hrel, -⟩ := exit_core hP hE
  have h1 : padicValNat 3 (2 ^ (11 * p) * (exitZ q r u + 61)) = padicValNat 3 (exitZ q r u + 61) := by
    rw [padicValNat.mul (by positivity) (by omega), padicValNat.eq_zero_of_not_dvd (by
      intro h; have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h; omega)]
    simp
  have h2 : padicValNat 3 (3 ^ (7 * p) * (y + 61)) = 7 * p := val3_mul _ _ (by omega)
  rw [← h1, hrel, h2]

theorem inj_holds : injectiveShadow := by
  intro p q r u n p' q' r' u' n' hP hE hP' hE' hπ
  have hrk : rank (boundaryX q r u) = rank (boundaryX q' r' u') := by
    rw [rank_eq, rank_eq, hπ]
  rw [rank_boundaryX q r u hP.2.1 (by have := hP.2.2.1; omega) hP.2.2.2.1,
    rank_boundaryX q' r' u' hP'.2.1 (by have := hP'.2.2.1; omega) hP'.2.2.2.1] at hrk
  have hX := boundaryX_add q r u hP.2.1 (by have := hP.2.2.1; omega) hP.2.2.2.1
  have hX' := boundaryX_add q' r' u' hP'.2.1 (by have := hP'.2.2.1; omega) hP'.2.2.2.1
  have heq : 2 ^ r * 3 ^ (2 * q) * u = 2 ^ r' * 3 ^ (2 * q') * u' := by omega
  have hu3 := u_not3 hP hE
  have hu3' := u_not3 hP' hE'
  have hodd : ∀ q u : ℕ, u % 2 = 1 → (3 ^ (2 * q) * u) % 2 = 1 := by
    intro q u hu
    rw [Nat.mul_mod, Nat.pow_mod]; norm_num [hu]
  have hr : r = r' := by
    have e1 : padicValNat 2 (2 ^ r * (3 ^ (2 * q) * u)) = r := val2_mul _ _ (hodd q u hP.2.2.2.2)
    have e2 : padicValNat 2 (2 ^ r' * (3 ^ (2 * q') * u')) = r' :=
      val2_mul _ _ (hodd q' u' hP'.2.2.2.2)
    rw [← e1, ← e2, ← mul_assoc, ← mul_assoc, heq]
  subst hr
  have heq2 : 3 ^ (2 * q) * u = 3 ^ (2 * q') * u' := by
    have := heq
    rw [mul_assoc, mul_assoc] at this
    exact Nat.eq_of_mul_eq_mul_left (by positivity) this
  have hq : q = q' := by
    have e1 : padicValNat 3 (3 ^ (2 * q) * u) = 2 * q := val3_mul _ _ hu3
    have e2 : padicValNat 3 (3 ^ (2 * q') * u') = 2 * q' := val3_mul _ _ hu3'
    rw [heq2] at e1
    omega
  subst hq
  have hu : u = u' := Nat.eq_of_mul_eq_mul_left (by positivity) heq2
  subst hu
  have hp : p = p' := by
    have := val3_exit hP hE
    have := val3_exit hP' hE'
    omega
  subst hp
  rw [exit_n_eq hP hE, exit_n_eq hP' hE']

/-! ## Realizations -/

theorem realization_holds : realization := by
  intro p q r N hp hq hr
  have hr1 : 1 ≤ r := by omega
  have hz5 : ∀ u : ℕ, 0 < u → exitZ q r u + 5 = 2 ^ (3 * q + r) * u :=
    fun u hu => exitZ_add q r u hq hr1 hu
  obtain ⟨m, hm⟩ : ∃ m, m = 3 ^ (44 + 7 * p + 1) := ⟨_, rfl⟩
  obtain ⟨c, hc⟩ : ∃ c, c = 2 ^ (67 + 11 * p + 3 * q + r) := ⟨_, rfl⟩
  obtain ⟨b, hb⟩ : ∃ b, b = carryB p + 5 * 2 ^ (67 + 11 * p) := ⟨_, rfl⟩
  have hm0 : 0 < m := by rw [hm]; positivity
  have hmodd : m % 2 = 1 := by rw [hm, Nat.pow_mod]; norm_num
  have hcop : Nat.Coprime c m := by
    rw [hc, hm]; exact Nat.Coprime.pow _ _ (by decide)
  have htot : 0 < Nat.totient m := Nat.totient_pos.2 hm0
  have hu1 : b * c ^ (Nat.totient m - 1) * c ≡ b [MOD m] := by
    calc b * c ^ (Nat.totient m - 1) * c = b * c ^ (Nat.totient m) := by
          rw [mul_assoc, ← pow_succ, Nat.sub_add_cancel htot]
      _ ≡ b * 1 [MOD m] := Nat.ModEq.mul_left b (Nat.ModEq.pow_totient hcop)
      _ = b := mul_one b
  obtain ⟨u2, hu2mod, hu2odd⟩ : ∃ u2, u2 ≡ b * c ^ (Nat.totient m - 1) [MOD m] ∧ u2 % 2 = 1 := by
    by_cases h : b * c ^ (Nat.totient m - 1) % 2 = 1
    · exact ⟨_, Nat.ModEq.refl _, h⟩
    · refine ⟨b * c ^ (Nat.totient m - 1) + m, ?_, by omega⟩
      unfold Nat.ModEq
      simp
  obtain ⟨K, hK⟩ : ∃ K, K = N + b + 3 ^ (44 + 7 * p) * N0 + 1 := ⟨_, rfl⟩
  obtain ⟨u, hu⟩ : ∃ u, u = u2 + m * (2 * K) := ⟨_, rfl⟩
  have hmK : K ≤ m * K := Nat.le_mul_of_pos_left _ hm0
  have hmK2 : m * (2 * K) = 2 * (m * K) := by ring
  have huge : 2 * K ≤ u := by omega
  have huodd : u % 2 = 1 := by omega
  have hupos : 0 < u := by omega
  have huN : N ≤ u := by omega
  have humod : u ≡ b * c ^ (Nat.totient m - 1) [MOD m] := by
    refine Nat.ModEq.trans ?_ hu2mod
    unfold Nat.ModEq
    rw [hu, Nat.add_mul_mod_self_left]
  have hcong : Nat.ModEq (3 ^ (44 + 7 * p + 1)) (u * 2 ^ (67 + 11 * p + 3 * q + r))
      (carryB p + 5 * 2 ^ (67 + 11 * p)) := by
    rw [← hm, ← hc, ← hb]
    exact (humod.mul_right c).trans hu1
  have hPu : Params p q r u := ⟨hp, hq, hr, hupos, huodd⟩
  have hN0 : N0 ≤ exitN p q r u := by
    unfold exitN
    rw [Nat.le_div_iff_mul_le (by positivity)]
    have h1 := hz5 u hupos
    have h2 : u ≤ u * c := Nat.le_mul_of_pos_right _ (by rw [hc]; positivity)
    have h3 : 2 ^ (67 + 11 * p) * exitZ q r u + 5 * 2 ^ (67 + 11 * p) = u * c := by
      calc 2 ^ (67 + 11 * p) * exitZ q r u + 5 * 2 ^ (67 + 11 * p)
          = 2 ^ (67 + 11 * p) * (exitZ q r u + 5) := by ring
        _ = 2 ^ (67 + 11 * p) * (2 ^ (3 * q + r) * u) := by rw [h1]
        _ = u * c := by rw [hc]; ring
    have h4 : N0 * 3 ^ (44 + 7 * p) ≤ 2 ^ (67 + 11 * p) * exitZ q r u - carryB p := by
      rw [Nat.le_sub_iff_add_le (by omega)]
      rw [hb] at hK
      nlinarith [h2, h3, huge, hK]
    exact h4
  exact ⟨u, exitN p q r u, huN, hPu, exit_of_cong hPu hcong hN0⟩

/-! ## The windows and the full claim -/

theorem noCommonState_holds : noCommonState := by
  intro p q r u n hP hE c c' hc1 hc2 hc'1 hc'2
  obtain ⟨i, rfl⟩ : ∃ i, c = 19 + 2 * p + i := ⟨c - (19 + 2 * p), by omega⟩
  obtain ⟨j, rfl⟩ : ∃ j, c' = 13 + 2 * p + j := ⟨c' - (13 + 2 * p), by omega⟩
  have hi : i ≤ q := by omega
  have hj : j ≤ q := by omega
  rw [window_src hP hE i hi, window_cmp hP hE j hj]
  intro heq
  have hrk : rank (collatzT^[67 + 11 * p + 3 * i] n) =
      rank (collatzT^[65 + 11 * p + 2 * j] (companion n)) := by
    rw [rank_eq, rank_eq, heq]
  obtain ⟨-, -, -, -, -, hN, -⟩ := exit_core hP hE
  have hbig := exit_big hP hE
  unfold N0 at hN
  obtain ⟨s0, s1⟩ := src_rank hP hE i hi
  obtain ⟨c0, c1, c2, c3⟩ := cmp_rank hP hE j hj
  rcases Nat.eq_zero_or_pos i with rfl | hi0
  · have h0 := s0 rfl
    rcases Nat.eq_zero_or_pos j with rfl | hj0
    · have := c0 rfl
      omega
    · obtain ⟨d1, d2⟩ := c1 hj0
      rcases Nat.lt_or_ge j 2 with hj2 | hj2
      · have hj1 : j = 1 := by omega
        have := c2 hj1
        omega
      · have := c3 hj2
        omega
  · obtain ⟨e1, e2⟩ := s1 hi0
    rcases Nat.eq_zero_or_pos j with rfl | hj0
    · have := c0 rfl
      omega
    · obtain ⟨d1, d2⟩ := c1 hj0
      omega

theorem sourceAboveRank_holds : sourceAboveRank := by
  intro p q r u n hP hE c hc1 hc2
  obtain ⟨i, rfl⟩ : ∃ i, c = 19 + 2 * p + i := ⟨c - (19 + 2 * p), by omega⟩
  have hi : i ≤ q := by omega
  rw [window_src hP hE i hi]
  have hrk : stateRank (burstAddr (collatzT^[67 + 11 * p + 3 * i] n)) =
      rank (collatzT^[67 + 11 * p + 3 * i] n) := (rank_eq _).symm
  rw [hrk]
  have hn : rank n = n + 1 := by
    obtain ⟨l, rfl, -⟩ := hE
    exact rank_origin l
  have hbig := exit_big hP hE
  obtain ⟨s0, s1⟩ := src_rank hP hE i hi
  rw [hn]
  rcases Nat.eq_zero_or_pos i with rfl | hi0
  · have := s0 rfl
    omega
  · obtain ⟨e1, e2⟩ := s1 hi0
    omega

theorem claim : statement :=
  ⟨wordShape_holds, wordFormula_holds, originalCondition_holds, boundary_holds, inj_holds,
    realization_holds, noCommonState_holds, sourceAboveRank_holds⟩

end Collatz.L5188
