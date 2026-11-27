/-
Collatz/ModelsComputation/L5184_MixedTranslationReturns/Proof.lean -- proof of
claim L5184.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5184_mixed_translation_returns
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Parity words: `parityWord x t` is the parity word of the shortcut orbit; two
  integers have the same word of length `t` exactly when they agree modulo `2^t`
  (`parityWord_eq_iff`), and a word is followed from a cylinder
  `c + 2^|w| h` with the endpoint `c' + 3^(#O) h` (`walk_spec`, `walk_cyl`).
* The rule table: the three rules are checked on their base cylinders by
  evaluation (`rule_gen`), giving the joint guards, the affine endpoints and
  the shifts six or zero (`ruleGuards_holds`, `ruleEndpoints_holds`); the
  `(nu, w)` classification is `guardValuations_holds`.
* The family: the actual clocks `53/51`, the closed form of `z`, the rank
  `n + 1` and the completed clocks `16` and `10` follow from the base
  evaluation and `walk_spec`; arrivals depend only on the word
  (`arrivals_congr`, `family_holds`).
* Quotient clocks: `qClock` counts `Q`-steps (`clockIsQ_holds`, via the
  bursts of an odd number, `burstAddr_T_odd`, `burstSucc_T_odd`).
* Codes: the words of a code `D P^(p_1) ... D P^(p_r) E` are followed exactly
  along the chain of rules (`follows2_cons_DP`); arrival counts add along the
  chain (`arrivals_add`, `chain_facts`) and give the clocks
  (`codeClocks_holds`).
* The correction: the telescoping vector `occ x q - occ y q'` has
  `delta_x - delta_y = (I - L) k` and `l1` norm at most `q + q'`
  (`corr_exists`) once the two `Q`-orbits merge.
* The logarithmic cost: each group `D P^p` has exact integral maps
  (`group_step`); `t < u`, `2^(11 p) | t` give `4 p <= ln u`,
  `ln u' <= (101/100) ln u` for every `p` and `ln u' <= ln u - 1/20` for
  `p <= 13` (`group_bounds`); the potential along the code gives
  `ln u_r <= Gamma^K ln u_0 - (r - K)/20` and
  `4 S <= 52 (r - K) + K Gamma^K ln u_0` (`inv_chain`), whence the bound
  `1212 ln R + 2483` (`guardedCost_holds`).
* Realization: the cylinder of a `D`/`P` code with a prescribed odd residue
  is a residue class modulo a power of two (`real_aux`, `class_step`,
  `lin_solve`), which meets the progression at arbitrarily large `l`
  (`prog_solve`, `realization_holds`).
-/
import Collatz.ModelsComputation.L5184_MixedTranslationReturns.Statement
import Mathlib
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Proof

namespace Collatz.L5184

open Collatz Collatz.L5150

/-! ## Parity words -/

theorem T_two_mul_add (a b : ℕ) (hb : b < 2) :
    collatzT (2 * a + b) = if b = 1 then 3 * a + 2 else a := by
  rcases (by omega : b = 0 ∨ b = 1) with rfl | rfl
  · rw [collatzT_of_even (by omega)]; simp
  · rw [collatzT_of_odd (by omega)]; simp; omega

theorem parityWord_zero (x : ℕ) : parityWord x 0 = [] := rfl

theorem parityWord_succ (x t : ℕ) :
    parityWord x (t + 1) = decide (x % 2 = 1) :: parityWord (collatzT x) t := by
  unfold parityWord
  rw [List.range_succ_eq_map]
  simp only [List.map_cons, List.map_map, Function.comp_def, Function.iterate_succ_apply,
    Function.iterate_zero, id]
  rfl

theorem parityWord_length (x t : ℕ) : (parityWord x t).length = t := by
  simp [parityWord]

theorem parityWord_add (x t s : ℕ) :
    parityWord x (t + s) = parityWord x t ++ parityWord (collatzT^[t] x) s := by
  induction t generalizing x with
  | zero => simp [parityWord_zero]
  | succ t ih =>
    rw [show t + 1 + s = (t + s) + 1 by omega, parityWord_succ, parityWord_succ, ih,
      Function.iterate_succ_apply]
    rfl

theorem mod_two_mul_add (a b P : ℕ) (hb : b < 2) : (2 * a + b) % (2 * P) = 2 * (a % P) + b := by
  rcases Nat.eq_zero_or_pos P with rfl | hP
  · simp
  · have := Nat.mod_lt a hP
    conv_lhs => rw [← Nat.div_add_mod a P]
    rw [show 2 * (P * (a / P) + a % P) + b = (2 * (a % P) + b) + (2 * P) * (a / P) by ring,
      Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]

theorem mod_three_cancel (a c t : ℕ) :
    (3 * a + 2) % 2 ^ t = (3 * c + 2) % 2 ^ t ↔ a % 2 ^ t = c % 2 ^ t := by
  have hco : Nat.Coprime (2 ^ t) 3 := Nat.Coprime.pow_left _ (by norm_num)
  constructor
  · intro h
    have h' : Nat.ModEq (2 ^ t) (3 * a + 2) (3 * c + 2) := h
    have h'' := Nat.ModEq.add_right_cancel' 2 h'
    exact Nat.ModEq.cancel_left_of_coprime (by simpa [Nat.gcd_comm] using hco) h''
  · intro h
    exact Nat.ModEq.add_right 2 (Nat.ModEq.mul_left 3 h)

theorem parityWord_eq_iff (t : ℕ) : ∀ x y : ℕ,
    parityWord x t = parityWord y t ↔ x % 2 ^ t = y % 2 ^ t := by
  induction t with
  | zero => intro x y; simp [parityWord_zero, Nat.mod_one]
  | succ t ih =>
    intro x y
    rw [parityWord_succ, parityWord_succ, List.cons.injEq, ih, decide_eq_decide, pow_succ,
      mul_comm (2 ^ t) 2]
    obtain ⟨a, b, hb, rfl⟩ : ∃ a b, b < 2 ∧ x = 2 * a + b := ⟨x / 2, x % 2, by omega, by omega⟩
    obtain ⟨c, d, hd, rfl⟩ : ∃ c d, d < 2 ∧ y = 2 * c + d := ⟨y / 2, y % 2, by omega, by omega⟩
    rw [T_two_mul_add a b hb, T_two_mul_add c d hd, mod_two_mul_add a b _ hb,
      mod_two_mul_add c d _ hd]
    have hb2 : (2 * a + b) % 2 = b := by omega
    have hd2 : (2 * c + d) % 2 = d := by omega
    rw [hb2, hd2]
    rcases (by omega : b = 0 ∨ b = 1) with rfl | rfl <;>
      rcases (by omega : d = 0 ∨ d = 1) with rfl | rfl
    · simp
    · simp; omega
    · simp; omega
    · simp [mod_three_cancel]

/-! ## Walks and affine cylinders -/

/-- Follow a parity word from `x`, giving the endpoint if every parity matches. -/
def walk : List Bool → ℕ → Option ℕ
  | [], x => some x
  | b :: w, x => if decide (x % 2 = 1) = b then walk w (collatzT x) else none

theorem walk_spec (w : List Bool) : ∀ (c c' h : ℕ), walk w c = some c' →
    parityWord (c + 2 ^ w.length * h) w.length = w ∧
      collatzT^[w.length] (c + 2 ^ w.length * h) = c' + 3 ^ (w.count true) * h := by
  induction w with
  | nil => intro c c' h hw; simp [walk] at hw; subst hw; simp [parityWord_zero]
  | cons b w ih =>
    intro c c' h hw
    simp only [walk] at hw
    split_ifs at hw with hb
    have hx : (c + 2 ^ (w.length + 1) * h) % 2 = c % 2 := by
      have : 2 ^ (w.length + 1) * h = 2 * (2 ^ w.length * h) := by ring
      omega
    have hT : collatzT (c + 2 ^ (w.length + 1) * h) =
        collatzT c + 2 ^ w.length * (if b then 3 * h else h) := by
      obtain ⟨a, d, hd, rfl⟩ : ∃ a d, d < 2 ∧ c = 2 * a + d := ⟨c / 2, c % 2, by omega, by omega⟩
      have e1 : 2 * a + d + 2 ^ (w.length + 1) * h = 2 * (a + 2 ^ w.length * h) + d := by
        rw [pow_succ]; ring
      rw [e1, T_two_mul_add _ _ hd, T_two_mul_add _ _ hd]
      by_cases hd1 : d = 1
      · have : b = true := by simpa [hd1] using hb.symm
        subst this; simp [hd1]; try ring
      · have : b = false := by
          have h0 : d = 0 := by omega
          simpa [h0] using hb.symm
        subst this; simp [hd1]; try ring
    obtain ⟨h1, h2⟩ := ih (collatzT c) c' (if b then 3 * h else h) hw
    refine ⟨?_, ?_⟩
    · rw [List.length_cons, parityWord_succ, hT, h1]
      simp [hx, ← hb]
    · rw [List.length_cons, Function.iterate_succ_apply, hT, h2]
      cases b <;> simp [List.count_cons, pow_succ] <;> ring

theorem walk_cyl {w : List Bool} {c c' : ℕ} (hw : walk w c = some c') (z : ℕ) :
    parityWord z w.length = w ↔ z % 2 ^ w.length = c % 2 ^ w.length := by
  have h0 : parityWord c w.length = w := by simpa using (walk_spec w c c' 0 hw).1
  constructor
  · intro h
    exact (parityWord_eq_iff _ _ _).1 (h.trans h0.symm)
  · intro h
    exact ((parityWord_eq_iff _ _ _).2 h).trans h0

/-! ## The rule table -/

theorem rule_gen (src cmp : List Bool) (L gS eS eC a : ℕ) (hL : src.length = L)
    (hLc : cmp.length = L) (hs : walk src gS = some eS) (hc : walk cmp (gS + 6) = some eC)
    (hgS : gS < 2 ^ L) (ha : src.count true = a) (hac : cmp.count true = a) (z : ℕ) :
    ((parityWord z src.length = src ∧ parityWord (z + 6) cmp.length = cmp) ↔
        z % 2 ^ L = gS) ∧
      (z % 2 ^ L = gS → collatzT^[src.length] z = eS + 3 ^ a * (z / 2 ^ L) ∧
        collatzT^[cmp.length] (z + 6) = eC + 3 ^ a * (z / 2 ^ L)) := by
  subst hL
  have hmod : gS % 2 ^ src.length = gS := Nat.mod_eq_of_lt hgS
  have hLc' : cmp.length = src.length := hLc
  refine ⟨?_, fun hz => ?_⟩
  · rw [hLc', ← hmod]
    constructor
    · rintro ⟨h1, -⟩
      exact (walk_cyl hs z).1 h1
    · intro h
      refine ⟨(walk_cyl hs z).2 h, ?_⟩
      have hm : (z + 6) % 2 ^ cmp.length = (gS + 6) % 2 ^ cmp.length := by
        rw [hLc']; exact Nat.ModEq.add_right 6 h
      rw [← hLc']
      exact (walk_cyl hc (z + 6)).2 hm
  · have hz' : z = gS + 2 ^ src.length * (z / 2 ^ src.length) := by
      have := Nat.mod_add_div z (2 ^ src.length)
      rw [hz] at this; omega
    have h1 := (walk_spec src gS eS (z / 2 ^ src.length) hs).2
    have h2 := (walk_spec cmp (gS + 6) eC (z / 2 ^ src.length) hc).2
    rw [ha] at h1
    rw [hac, hLc'] at h2
    refine ⟨?_, ?_⟩
    · rw [← hz'] at h1; exact h1
    · rw [hLc']
      have e : z + 6 = gS + 6 + 2 ^ src.length * (z / 2 ^ src.length) := by omega
      rw [e]; exact h2

theorem src_len_D : (Rule.src .D).length = 14 := by decide
theorem src_len_P : (Rule.src .P).length = 11 := by decide
theorem src_len_E : (Rule.src .E).length = 14 := by decide
theorem cmp_len_D : (Rule.cmp .D).length = 14 := by decide
theorem cmp_len_P : (Rule.cmp .P).length = 11 := by decide
theorem cmp_len_E : (Rule.cmp .E).length = 14 := by decide

theorem walk_D_src : walk (Rule.src .D) 2031 = some 814 := by decide +kernel
theorem walk_D_cmp : walk (Rule.cmp .D) (2031 + 6) = some 820 := by decide +kernel
theorem walk_P_src : walk (Rule.src .P) 1987 = some 2126 := by decide +kernel
theorem walk_P_cmp : walk (Rule.cmp .P) (1987 + 6) = some 2132 := by decide +kernel
theorem walk_E_src : walk (Rule.src .E) 3075 = some 1235 := by decide +kernel
theorem walk_E_cmp : walk (Rule.cmp .E) (3075 + 6) = some 1235 := by decide +kernel

theorem count_D_src : (Rule.src .D).count true = 8 := by decide
theorem count_D_cmp : (Rule.cmp .D).count true = 8 := by decide
theorem count_P_src : (Rule.src .P).count true = 7 := by decide
theorem count_P_cmp : (Rule.cmp .P).count true = 7 := by decide
theorem count_E_src : (Rule.src .E).count true = 8 := by decide
theorem count_E_cmp : (Rule.cmp .E).count true = 8 := by decide

theorem ruleGuards_holds : ruleGuards := by
  intro R z
  cases R
  · obtain ⟨h1, h2⟩ := rule_gen (Rule.src .D) (Rule.cmp .D) 14 2031 814 820 8 src_len_D
      cmp_len_D walk_D_src walk_D_cmp (by norm_num) count_D_src count_D_cmp z
    simp only [src_len_D, cmp_len_D] at h1 h2
    simp only [Rule.modulus, Rule.residue, src_len_D, cmp_len_D]
    constructor
    · rintro ⟨a, b, c⟩
      have hz := h1.1 ⟨a, b⟩
      have := (h2 hz).1
      have c' := c (by decide)
      omega
    · intro hz
      have hz' : z % 2 ^ 14 = 2031 := by omega
      have := (h2 hz').1
      refine ⟨(h1.2 hz').1, (h1.2 hz').2, fun _ => ?_⟩
      omega
  · obtain ⟨h1, h2⟩ := rule_gen (Rule.src .P) (Rule.cmp .P) 11 1987 2126 2132 7 src_len_P
      cmp_len_P walk_P_src walk_P_cmp (by norm_num) count_P_src count_P_cmp z
    simp only [src_len_P, cmp_len_P] at h1 h2
    simp only [Rule.modulus, Rule.residue, src_len_P, cmp_len_P]
    constructor
    · rintro ⟨a, b, c⟩
      have hz := h1.1 ⟨a, b⟩
      have := (h2 hz).1
      have c' := c (by decide)
      omega
    · intro hz
      have hz' : z % 2 ^ 11 = 1987 := by omega
      have := (h2 hz').1
      refine ⟨(h1.2 hz').1, (h1.2 hz').2, fun _ => ?_⟩
      omega
  · obtain ⟨h1, h2⟩ := rule_gen (Rule.src .E) (Rule.cmp .E) 14 3075 1235 1235 8 src_len_E
      cmp_len_E walk_E_src walk_E_cmp (by norm_num) count_E_src count_E_cmp z
    simp only [src_len_E, cmp_len_E] at h1 h2
    simp only [Rule.modulus, Rule.residue, src_len_E, cmp_len_E]
    constructor
    · rintro ⟨a, b, -⟩
      have := h1.1 ⟨a, b⟩
      omega
    · intro hz
      have hz' : z % 2 ^ 14 = 3075 := by omega
      exact ⟨(h1.2 hz').1, (h1.2 hz').2, fun h => absurd rfl h⟩

theorem ruleEndpoints_holds : ruleEndpoints := by
  intro R z hz
  cases R
  · obtain ⟨h1, h2⟩ := rule_gen (Rule.src .D) (Rule.cmp .D) 14 2031 814 820 8 src_len_D
      cmp_len_D walk_D_src walk_D_cmp (by norm_num) count_D_src count_D_cmp z
    simp only [src_len_D, cmp_len_D] at h1 h2
    simp only [Rule.modulus, Rule.residue, src_len_D, cmp_len_D, Rule.mult, Rule.srcCarry,
      Rule.cmpCarry] at hz ⊢
    have hz' : z % 2 ^ 14 = 2031 := by omega
    obtain ⟨e1, e2⟩ := h2 hz'
    rw [e1, e2]
    refine ⟨?_, ?_, ?_⟩ <;> simp <;> omega
  · obtain ⟨h1, h2⟩ := rule_gen (Rule.src .P) (Rule.cmp .P) 11 1987 2126 2132 7 src_len_P
      cmp_len_P walk_P_src walk_P_cmp (by norm_num) count_P_src count_P_cmp z
    simp only [src_len_P, cmp_len_P] at h1 h2
    simp only [Rule.modulus, Rule.residue, src_len_P, cmp_len_P, Rule.mult, Rule.srcCarry,
      Rule.cmpCarry] at hz ⊢
    have hz' : z % 2 ^ 11 = 1987 := by omega
    obtain ⟨e1, e2⟩ := h2 hz'
    rw [e1, e2]
    refine ⟨?_, ?_, ?_⟩ <;> simp <;> omega
  · obtain ⟨h1, h2⟩ := rule_gen (Rule.src .E) (Rule.cmp .E) 14 3075 1235 1235 8 src_len_E
      cmp_len_E walk_E_src walk_E_cmp (by norm_num) count_E_src count_E_cmp z
    simp only [src_len_E, cmp_len_E] at h1 h2
    simp only [Rule.modulus, Rule.residue, src_len_E, cmp_len_E, Rule.mult, Rule.srcCarry,
      Rule.cmpCarry] at hz ⊢
    have hz' : z % 2 ^ 14 = 3075 := by omega
    obtain ⟨e1, e2⟩ := h2 hz'
    rw [e1, e2]
    refine ⟨?_, ?_, ?_⟩ <;> simp <;> omega

/-! ## Guard valuations -/

theorem guardValuations_holds : guardValuations := by
  intro z nu w hw hN
  by_cases h12 : 12 ≤ nu
  · obtain ⟨q, hq⟩ : ∃ q, z + 61 = 4096 * q :=
      ⟨2 ^ (nu - 12) * w, by
        rw [hN, show (4096 : ℕ) = 2 ^ 12 by norm_num, ← mul_assoc, ← pow_add,
          show 12 + (nu - 12) = nu by omega]⟩
    refine ⟨?_, ?_, ?_⟩ <;> omega
  · have hnu : nu < 12 := by omega
    interval_cases nu <;> norm_num at hN <;> refine ⟨?_, ?_, ?_⟩ <;> omega

/-! ## Arrivals depend on the parity word -/

theorem par_iter_congr {x y : ℕ} (i : ℕ) (h : x % 2 ^ (i + 1) = y % 2 ^ (i + 1)) :
    collatzT^[i] x % 2 = collatzT^[i] y % 2 := by
  have h1 := (parityWord_eq_iff (i + 1) x y).2 h
  have h2 : parityWord x i = parityWord y i := by
    rw [parityWord_eq_iff]
    have : x % 2 ^ i = y % 2 ^ i := by
      have := congrArg (· % 2 ^ i) h
      simpa [pow_succ, Nat.mod_mod_of_dvd, Nat.mul_comm] using this
    exact this
  rw [show i + 1 = i + 1 from rfl, parityWord_add x i 1, parityWord_add y i 1, h2] at h1
  have h3 := List.append_cancel_left h1
  simp [parityWord] at h3
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[i] x) with hx | hx <;>
    rcases Nat.mod_two_eq_zero_or_one (collatzT^[i] y) with hy | hy <;>
    simp [hx, hy] at h3 <;> omega

theorem arrivals_congr {x y : ℕ} (t : ℕ) (h : x % 2 ^ (t + 1) = y % 2 ^ (t + 1)) :
    arrivals x t = arrivals y t := by
  unfold arrivals
  congr 1
  apply Finset.filter_congr
  intro i hi
  have hi' : i < t := Finset.mem_range.1 hi
  have hmod : ∀ j, j ≤ t → x % 2 ^ (j + 1) = y % 2 ^ (j + 1) := by
    intro j hj
    have := congrArg (· % 2 ^ (j + 1)) h
    simpa [Nat.mod_mod_of_dvd, pow_dvd_pow 2 (by omega : j + 1 ≤ t + 1)] using this
  rw [par_iter_congr i (hmod i hi'.le), par_iter_congr (i + 1) (hmod (i + 1) hi')]

/-! ## Quotient clocks -/

theorem oddPart_of_odd {a : ℕ} (ha : a % 2 = 1) : oddPart a = a := by
  unfold oddPart
  rw [padicValNat.eq_zero_of_not_dvd (by omega)]
  simp

theorem oddPart_of_even_half {a b : ℕ} (hb : a = 2 * b) : oddPart a = oddPart b := by
  rcases Nat.eq_zero_or_pos b with h | h
  · subst h; simp at hb; subst hb; rfl
  · rw [hb, show 2 * b = 2 ^ 1 * b by ring, oddPart_two_pow_mul' 1 (by omega)]

theorem decomp_odd_succ {a : ℕ} (ha : a % 2 = 1) :
    ∃ k s v : ℕ, Nat.Coprime v 6 ∧ a + 1 = 2 ^ (k + 1) * 3 ^ s * v := by
  obtain ⟨k, s, v, hv, hk⟩ := exists_decomp (show a + 1 ≠ 0 by omega)
  cases k with
  | zero =>
    exfalso
    have : Odd (3 ^ s * v) :=
      Odd.mul (Odd.pow (by decide)) (Nat.odd_iff.2 (coprime_six_mod hv).1)
    have h1 := Nat.odd_iff.1 this
    simp at hk
    omega
  | succ k => exact ⟨k, s, v, hv, hk⟩

theorem burstAddr_T_odd {a : ℕ} (ha : a % 2 = 1) : burstAddr ((3 * a + 1) / 2) = burstAddr a := by
  obtain ⟨k, s, v, hv, hk⟩ := decomp_odd_succ ha
  have hX : a + 1 = 2 * (2 ^ k * 3 ^ s * v) := by rw [hk]; ring
  have hb : (3 * a + 1) / 2 + 1 = 2 ^ k * 3 ^ (s + 1) * v := by
    rw [show 2 ^ k * 3 ^ (s + 1) * v = 3 * (2 ^ k * 3 ^ s * v) by ring]
    omega
  rw [burstAddr_eq, burstAddr_eq, hb, hk, addr_eq _ _ _ hv, addr_eq _ _ _ hv]
  simp only [Prod.mk.injEq, and_true]
  omega

theorem burstSucc_T_odd {a : ℕ} (ha : a % 2 = 1) (hb : (3 * a + 1) / 2 % 2 = 0) :
    burstSucc (burstAddr a) = burstAddr (oddPart ((3 * a + 1) / 2)) := by
  obtain ⟨k, s, v, hv, hk⟩ := decomp_odd_succ ha
  have hX : a + 1 = 2 * (2 ^ k * 3 ^ s * v) := by rw [hk]; ring
  have hk0 : k = 0 := by
    rcases Nat.eq_zero_or_pos k with h | h
    · exact h
    · exfalso
      have : 2 ∣ 2 ^ k * 3 ^ s * v := Dvd.dvd.mul_right (Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) _) _
      omega
  subst hk0
  have hk' : a + 1 = 2 ^ 1 * 3 ^ s * v := by simpa using hk
  rw [burstAddr_eq, hk', addr_eq _ _ _ hv]
  simp only [pow_zero, one_mul] at hX
  have e : 3 ^ (1 + s) * v - 1 = (3 * a + 1) / 2 := by
    have : 3 ^ (1 + s) * v = 3 * (3 ^ s * v) := by ring
    omega
  show burstAddr (oddPart (3 ^ (1 + s) * v - 1)) = _
  rw [e]

theorem arrivals_succ (x t : ℕ) : arrivals x (t + 1) = arrivals x t +
    (if collatzT^[t] x % 2 = 0 ∧ collatzT^[t + 1] x % 2 = 1 then 1 else 0) := by
  unfold arrivals
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs
  · rw [Finset.card_insert_of_notMem
      (fun h => lt_irrefl _ (Finset.mem_range.1 (Finset.mem_filter.1 h).1))]
  · simp

theorem clockIsQ_holds : clockIsQ := by
  intro x t hx
  induction t with
  | zero =>
    have h0 : qClock x 0 = 0 := by
      unfold qClock arrivals
      rw [Finset.range_zero, Finset.filter_empty, Finset.card_empty]
      simp [hx]
    rw [h0]; simp [oddPart_of_odd hx]
  | succ t ih =>
    have hq : qClock x (t + 1) = arrivals x t +
        (if collatzT^[t] x % 2 = 0 ∧ collatzT^[t + 1] x % 2 = 1 then 1 else 0) +
        (if collatzT^[t + 1] x % 2 = 0 then 1 else 0) := by
      unfold qClock; rw [arrivals_succ]
    have hb : collatzT^[t + 1] x = collatzT (collatzT^[t] x) := Function.iterate_succ_apply' _ _ _
    unfold qClock at ih
    generalize collatzT^[t] x = a at ih hq hb
    rw [hb] at hq ⊢
    rw [hq]
    generalize arrivals x t = A at ih ⊢
    rcases Nat.mod_two_eq_zero_or_one a with ha | ha
    · have hab : a = 2 * collatzT a := by rw [collatzT_of_even ha]; omega
      have e1 : A + (if a % 2 = 0 ∧ collatzT a % 2 = 1 then 1 else 0) +
          (if collatzT a % 2 = 0 then 1 else 0) = A + (if a % 2 = 0 then 1 else 0) := by
        split_ifs <;> omega
      rw [e1, ih, oddPart_of_even_half hab]
    · by_cases hb2 : collatzT a % 2 = 0
      · have hb' : (3 * a + 1) / 2 % 2 = 0 := by rw [← collatzT_of_odd ha]; exact hb2
        have e1 : A + (if a % 2 = 0 ∧ collatzT a % 2 = 1 then 1 else 0) +
            (if collatzT a % 2 = 0 then 1 else 0) = (A + (if a % 2 = 0 then 1 else 0)) + 1 := by
          split_ifs <;> omega
        rw [e1, Function.iterate_succ_apply', ih, oddPart_of_odd ha, collatzT_of_odd ha,
          burstSucc_T_odd ha hb']
      · have hb1 : collatzT a % 2 = 1 := by omega
        have e1 : A + (if a % 2 = 0 ∧ collatzT a % 2 = 1 then 1 else 0) +
            (if collatzT a % 2 = 0 then 1 else 0) = A + (if a % 2 = 0 then 1 else 0) := by
          split_ifs <;> omega
        rw [e1, ih, oddPart_of_odd ha, oddPart_of_odd hb1, collatzT_of_odd ha,
          burstAddr_T_odd ha]

/-! ## The family -/

/-- `n + 1 = 4 v` for the original `n` of index `l`. -/
def vOf (l : ℕ) : ℕ :=
  524514492415 + 432345564227567616 * l

theorem origin_eq_v (l : ℕ) : origin l = 4 * vOf l - 1 := by
  unfold origin vOf; norm_num; omega

theorem companion_eq_v (l : ℕ) : companion (origin l) = 3 * vOf l + 2 := by
  unfold companion origin vOf; norm_num; omega

theorem vOf_odd (l : ℕ) : vOf l % 2 = 1 := by unfold vOf; omega

theorem vOf_mod3 (l : ℕ) : vOf l % 3 = 1 := by unfold vOf; omega

theorem vOf_coprime (l : ℕ) : Nat.Coprime (vOf l) 6 := by
  rw [coprime_six_iff]
  have := vOf_odd l; have := vOf_mod3 l
  constructor <;> omega

theorem burstAddr_origin (l : ℕ) : burstAddr (origin l) = (2, vOf l) := by
  rw [burstAddr_eq, show origin l + 1 = 2 ^ 2 * 3 ^ 0 * vOf l by
    rw [origin_eq_v]; have : 1 ≤ vOf l := by unfold vOf; omega
    omega, addr_eq _ _ _ (vOf_coprime l)]

theorem rank_eq (x : ℕ) : rank x = 2 ^ (burstAddr x).1 * (burstAddr x).2 := rfl

theorem rank_origin (l : ℕ) : rank (origin l) = origin l + 1 := by
  rw [rank_eq, burstAddr_origin]
  have : 1 ≤ vOf l := by unfold vOf; omega
  rw [origin_eq_v]
  simp only
  omega

theorem rank_companion (l : ℕ) : rank (companion (origin l)) = 2 * (vOf l + 1) := by
  have hv3 := vOf_mod3 l
  obtain ⟨a, b, q, hq, hd⟩ := exists_decomp (show vOf l + 1 ≠ 0 by omega)
  have hb : b = 0 := by
    rcases Nat.eq_zero_or_pos b with h | h
    · exact h
    · exfalso
      have : 3 ∣ 2 ^ a * 3 ^ b * q :=
        Dvd.dvd.mul_right (Dvd.dvd.mul_left (dvd_pow_self 3 (by omega)) _) _
      omega
  subst hb
  rw [rank_eq, burstAddr_eq, companion_eq_v, show 3 * vOf l + 2 + 1 = 2 ^ a * 3 ^ 1 * q by
    have : vOf l + 1 = 2 ^ a * q := by simpa using hd
    rw [show 2 ^ a * 3 ^ 1 * q = 3 * (2 ^ a * q) by ring, ← this]; ring,
    addr_eq _ _ _ hq]
  have : vOf l + 1 = 2 ^ a * q := by simpa using hd
  simp only
  rw [show a + 1 = a + 1 from rfl, pow_succ]
  nlinarith

theorem walk53 : walk (parityWord 2098057969659 53) 2098057969659 = some 34961727489583 := by
  decide +kernel

theorem walk51 : walk (parityWord 1573543477247 51) 1573543477247 = some 34961727489589 := by
  decide +kernel

theorem arrivals53 : arrivals 2098057969659 53 = 16 := by decide +kernel
theorem arrivals51 : arrivals 1573543477247 51 = 10 := by decide +kernel

theorem origin_eq (l : ℕ) : origin l = 2098057969659 + 2 ^ 53 * (192 * l) := by
  unfold origin; ring

theorem companion_eq (l : ℕ) : companion (origin l) = 1573543477247 + 2 ^ 51 * (576 * l) := by
  rw [companion_eq_v]; unfold vOf; norm_num; omega

theorem count53 : (parityWord 2098057969659 53).count true = 36 := by decide +kernel
theorem count51 : (parityWord 1573543477247 51).count true = 35 := by decide +kernel

theorem T53 (l : ℕ) : collatzT^[53] (origin l) = 34961727489583 + 64 * 3 ^ 37 * l := by
  have h := walk_spec _ _ _ (192 * l) walk53
  rw [parityWord_length] at h
  rw [origin_eq, h.2, count53]; ring

theorem T51 (l : ℕ) :
    collatzT^[51] (companion (origin l)) = 34961727489583 + 64 * 3 ^ 37 * l + 6 := by
  have h := walk_spec _ _ _ (576 * l) walk51
  rw [parityWord_length] at h
  rw [companion_eq, h.2, count51]; ring

theorem T53_odd (l : ℕ) : collatzT^[53] (origin l) % 2 = 1 := by
  rw [T53]; norm_num; omega

theorem T51_odd (l : ℕ) : collatzT^[51] (companion (origin l)) % 2 = 1 := by
  rw [T51]; norm_num; omega

theorem arrivals_origin (l : ℕ) : arrivals (origin l) 53 = 16 := by
  rw [← arrivals53]
  apply arrivals_congr
  rw [origin_eq, show (53 : ℕ) + 1 = 54 from rfl,
    show 2 ^ 53 * (192 * l) = 2 ^ 54 * (96 * l) by ring, Nat.add_mul_mod_self_left]

theorem arrivals_companion (l : ℕ) : arrivals (companion (origin l)) 51 = 10 := by
  rw [← arrivals51]
  apply arrivals_congr
  rw [companion_eq, show (51 : ℕ) + 1 = 52 from rfl,
    show 2 ^ 51 * (576 * l) = 2 ^ 52 * (288 * l) by ring, Nat.add_mul_mod_self_left]

theorem family_holds : family := by
  intro l
  refine ⟨rank_origin l, ?_, T53 l, T51 l, ?_, ?_⟩
  · unfold origin; ring
  · unfold qClock
    rw [arrivals_origin, T53_odd l]; simp
  · unfold qClock
    rw [arrivals_companion, T51_odd l]; simp

/-! ## Rules as data -/

def Rule.gS : Rule → ℕ
  | .D => 2031
  | .P => 1987
  | .E => 3075

def Rule.eS : Rule → ℕ
  | .D => 814
  | .P => 2126
  | .E => 1235

theorem Rule.cmp_length (R : Rule) : R.cmp.length = R.src.length := by
  cases R <;> decide

theorem rule_words_iff (R : Rule) (z : ℕ) :
    (parityWord z R.src.length = R.src ∧ parityWord (z + 6) R.cmp.length = R.cmp) ↔
      z % 2 ^ R.src.length = R.gS := by
  cases R
  · obtain ⟨h1, -⟩ := rule_gen (Rule.src .D) (Rule.cmp .D) 14 2031 814 820 8 src_len_D
      cmp_len_D walk_D_src walk_D_cmp (by norm_num) count_D_src count_D_cmp z
    simpa only [src_len_D, cmp_len_D, Rule.gS] using h1
  · obtain ⟨h1, -⟩ := rule_gen (Rule.src .P) (Rule.cmp .P) 11 1987 2126 2132 7 src_len_P
      cmp_len_P walk_P_src walk_P_cmp (by norm_num) count_P_src count_P_cmp z
    simpa only [src_len_P, cmp_len_P, Rule.gS] using h1
  · obtain ⟨h1, -⟩ := rule_gen (Rule.src .E) (Rule.cmp .E) 14 3075 1235 1235 8 src_len_E
      cmp_len_E walk_E_src walk_E_cmp (by norm_num) count_E_src count_E_cmp z
    simpa only [src_len_E, cmp_len_E, Rule.gS] using h1

theorem rule_words_end (R : Rule) (z : ℕ) (h : z % 2 ^ R.src.length = R.gS) :
    collatzT^[R.src.length] z = R.eS + R.mult * (z / 2 ^ R.src.length) ∧
      collatzT^[R.cmp.length] (z + 6) =
        R.eS + (if R = Rule.E then 0 else 6) + R.mult * (z / 2 ^ R.src.length) := by
  cases R
  · obtain ⟨-, h2⟩ := rule_gen (Rule.src .D) (Rule.cmp .D) 14 2031 814 820 8 src_len_D
      cmp_len_D walk_D_src walk_D_cmp (by norm_num) count_D_src count_D_cmp z
    simp only [src_len_D, cmp_len_D] at h2 h ⊢
    obtain ⟨e1, e2⟩ := h2 h
    rw [e1, e2]; simp [Rule.eS, Rule.mult] <;> omega
  · obtain ⟨-, h2⟩ := rule_gen (Rule.src .P) (Rule.cmp .P) 11 1987 2126 2132 7 src_len_P
      cmp_len_P walk_P_src walk_P_cmp (by norm_num) count_P_src count_P_cmp z
    simp only [src_len_P, cmp_len_P] at h2 h ⊢
    obtain ⟨e1, e2⟩ := h2 h
    rw [e1, e2]; simp [Rule.eS, Rule.mult] <;> omega
  · obtain ⟨-, h2⟩ := rule_gen (Rule.src .E) (Rule.cmp .E) 14 3075 1235 1235 8 src_len_E
      cmp_len_E walk_E_src walk_E_cmp (by norm_num) count_E_src count_E_cmp z
    simp only [src_len_E, cmp_len_E] at h2 h ⊢
    obtain ⟨e1, e2⟩ := h2 h
    rw [e1, e2]; simp [Rule.eS, Rule.mult]

/-! ## Words of rule sequences -/

theorem srcWord_cons (R : Rule) (rs : List Rule) : srcWord (R :: rs) = R.src ++ srcWord rs := by
  simp [srcWord]

theorem cmpWord_cons (R : Rule) (rs : List Rule) : cmpWord (R :: rs) = R.cmp ++ cmpWord rs := by
  simp [cmpWord]

theorem srcWord_append (rs rs' : List Rule) :
    srcWord (rs ++ rs') = srcWord rs ++ srcWord rs' := by
  simp [srcWord]

theorem cmpWord_append (rs rs' : List Rule) :
    cmpWord (rs ++ rs') = cmpWord rs ++ cmpWord rs' := by
  simp [cmpWord]

theorem cmpWord_length (rs : List Rule) : (cmpWord rs).length = (srcWord rs).length := by
  induction rs with
  | nil => simp [cmpWord, srcWord]
  | cons R rs ih => simp [cmpWord_cons, srcWord_cons, ih, R.cmp_length]

/-- Both words of `rs` are followed by the paths from `z` and `z + 6`. -/
def Follows2 (rs : List Rule) (z : ℕ) : Prop :=
  parityWord z (srcWord rs).length = srcWord rs ∧
    parityWord (z + 6) (srcWord rs).length = cmpWord rs

/-- Both words of the rule `R` are followed at `z` and `z + 6`. -/
def WordsOf (R : Rule) (z : ℕ) : Prop :=
  parityWord z R.src.length = R.src ∧ parityWord (z + 6) R.cmp.length = R.cmp

theorem WordsOf_end_shift (R : Rule) (hR : R ≠ Rule.E) (z : ℕ) (hw : WordsOf R z) :
    collatzT^[R.src.length] (z + 6) = collatzT^[R.src.length] z + 6 := by
  have hz := (rule_words_iff R z).1 hw
  obtain ⟨e1, e2⟩ := rule_words_end R z hz
  rw [Rule.cmp_length] at e2
  rw [e2, e1]
  simp [hR]
  ring

theorem follows2_cons_DP (R : Rule) (hR : R ≠ Rule.E) (rs : List Rule) (z : ℕ) :
    Follows2 (R :: rs) z ↔ WordsOf R z ∧ Follows2 rs (collatzT^[R.src.length] z) := by
  have hlen : R.cmp.length = R.src.length := R.cmp_length
  unfold Follows2 WordsOf
  rw [srcWord_cons, cmpWord_cons, List.length_append]
  rw [parityWord_add z]
  rw [parityWord_add (z + 6)]
  rw [hlen]
  constructor
  · rintro ⟨h1, h2⟩
    obtain ⟨a1, a2⟩ := List.append_inj h1 (by rw [parityWord_length])
    obtain ⟨b1, b2⟩ := List.append_inj h2 (by rw [parityWord_length, hlen])
    have hw : WordsOf R z := ⟨a1, by rw [hlen]; exact b1⟩
    have hshift := WordsOf_end_shift R hR z hw
    rw [hshift] at b2
    exact ⟨⟨a1, b1⟩, a2, b2⟩
  · rintro ⟨⟨a1, b1⟩, a2, b2⟩
    have hw : WordsOf R z := ⟨a1, by rw [hlen]; exact b1⟩
    have hshift := WordsOf_end_shift R hR z hw
    exact ⟨by rw [a1, a2], by rw [hshift, b1, b2]⟩

theorem follows2_E (z : ℕ) : Follows2 [Rule.E] z ↔ WordsOf Rule.E z := by
  have hlen : Rule.E.cmp.length = Rule.E.src.length := Rule.E.cmp_length
  unfold Follows2 WordsOf
  simp only [srcWord, cmpWord, List.map_cons, List.map_nil, List.flatten_cons, List.flatten_nil,
    List.append_nil]
  rw [hlen]

/-! ## Arrival counts along codes -/

theorem arrivals_zero (x : ℕ) : arrivals x 0 = 0 := by
  unfold arrivals
  rw [Finset.range_zero, Finset.filter_empty, Finset.card_empty]

theorem arrivals_add (x t s : ℕ) :
    arrivals x (t + s) = arrivals x t + arrivals (collatzT^[t] x) s := by
  have e : ∀ j, collatzT^[j] (collatzT^[t] x) = collatzT^[t + j] x := by
    intro j; rw [← Function.iterate_add_apply, add_comm]
  induction s with
  | zero => simp [arrivals_zero]
  | succ s ih =>
    rw [← add_assoc, arrivals_succ, arrivals_succ, ih, e, e, add_assoc, ← add_assoc t s 1]

/-- The number of completed bursts of a rule's word (`E` counts the source side). -/
def Rule.aS : Rule → ℕ
  | .D => 3
  | .P => 2
  | .E => 4

theorem WordsOf_cyl (R : Rule) (z : ℕ) : WordsOf R z ↔ z % 2 ^ R.src.length = R.gS :=
  rule_words_iff R z

theorem WordsOf_odd (R : Rule) (z : ℕ) (h : WordsOf R z) : z % 2 = 1 := by
  have := (WordsOf_cyl R z).1 h
  cases R <;> simp only [src_len_D, src_len_P, src_len_E, Rule.gS] at this <;> omega

theorem arr_DP (R : Rule) (hR : R ≠ Rule.E) (z : ℕ) (hw : WordsOf R z)
    (hodd : collatzT^[R.src.length] z % 2 = 1) :
    arrivals z R.src.length = R.aS ∧ arrivals (z + 6) R.src.length = R.aS := by
  have hz := (WordsOf_cyl R z).1 hw
  obtain ⟨e1, -⟩ := rule_words_end R z hz
  rw [e1] at hodd
  cases R
  · simp only [src_len_D, Rule.gS, Rule.eS, Rule.mult] at hz hodd ⊢
    have h1 : arrivals z 14 = arrivals 18415 14 := arrivals_congr 14 (by norm_num; omega)
    have h2 : arrivals (z + 6) 14 = arrivals (18415 + 6) 14 :=
      arrivals_congr 14 (by norm_num; omega)
    rw [h1, h2]
    exact ⟨by decide +kernel, by decide +kernel⟩
  · simp only [src_len_P, Rule.gS, Rule.eS, Rule.mult] at hz hodd ⊢
    have h1 : arrivals z 11 = arrivals 4035 11 := arrivals_congr 11 (by norm_num; omega)
    have h2 : arrivals (z + 6) 11 = arrivals (4035 + 6) 11 :=
      arrivals_congr 11 (by norm_num; omega)
    rw [h1, h2]
    exact ⟨by decide +kernel, by decide +kernel⟩
  · exact absurd rfl hR

theorem arr_E (z : ℕ) (hw : WordsOf Rule.E z) :
    arrivals z Rule.E.src.length = 4 ∧
      arrivals (z + 6) Rule.E.src.length =
        3 + (if collatzT^[Rule.E.src.length] z % 2 = 1 then 1 else 0) := by
  have hz := (WordsOf_cyl Rule.E z).1 hw
  obtain ⟨e1, -⟩ := rule_words_end Rule.E z hz
  rw [e1]
  simp only [src_len_E, Rule.gS, Rule.eS, Rule.mult] at hz ⊢
  by_cases hodd : (1235 + 6561 * (z / 2 ^ 14)) % 2 = 1
  · have h1 : arrivals z 14 = arrivals 3075 14 := arrivals_congr 14 (by norm_num at hz ⊢; omega)
    have h2 : arrivals (z + 6) 14 = arrivals (3075 + 6) 14 :=
      arrivals_congr 14 (by norm_num at hz hodd ⊢; omega)
    rw [h1, h2]
    refine ⟨by decide +kernel, ?_⟩
    simp only [hodd, ↓reduceIte]
    decide +kernel
  · have h1 : arrivals z 14 = arrivals 19459 14 := arrivals_congr 14 (by norm_num at hz hodd ⊢; omega)
    have h2 : arrivals (z + 6) 14 = arrivals (19459 + 6) 14 :=
      arrivals_congr 14 (by norm_num at hz hodd ⊢; omega)
    rw [h1, h2]
    refine ⟨by decide +kernel, ?_⟩
    simp only [hodd, ↓reduceIte]
    decide +kernel

/-! ## Chains of rules -/

theorem iter_add (t s x : ℕ) : collatzT^[t + s] x = collatzT^[s] (collatzT^[t] x) := by
  rw [add_comm, Function.iterate_add_apply]

theorem Rule.src_head (R : Rule) : R.src.head? = some true := by cases R <;> decide

theorem Rule.src_len_pos (R : Rule) : 0 < R.src.length := by cases R <;> decide

theorem parityWord_head (z t : ℕ) (ht : 0 < t) :
    (parityWord z t).head? = some (decide (z % 2 = 1)) := by
  obtain ⟨t', rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : t ≠ 0)
  rw [parityWord_succ]; rfl

theorem follows2_cons_odd (S : Rule) (rs : List Rule) (z : ℕ) (h : Follows2 (S :: rs) z) :
    z % 2 = 1 := by
  have h1 := h.1
  rw [srcWord_cons, List.length_append, parityWord_add] at h1
  obtain ⟨a1, -⟩ := List.append_inj h1 (by rw [parityWord_length])
  have := congrArg List.head? a1
  rw [parityWord_head z _ S.src_len_pos, S.src_head] at this
  simpa using this

theorem follows2_nonempty_odd (rs : List Rule) (hrs : rs ≠ []) (z : ℕ) (h : Follows2 rs z) :
    z % 2 = 1 := by
  cases rs with
  | nil => exact absurd rfl hrs
  | cons S rs => exact follows2_cons_odd S rs z h

theorem chain_facts (ds : List Rule) (hds : ∀ R ∈ ds, R ≠ Rule.E) : ∀ z : ℕ,
    Follows2 (ds ++ [Rule.E]) z →
      arrivals z (srcWord (ds ++ [Rule.E])).length = (ds.map Rule.aS).sum + 4 ∧
      arrivals (z + 6) (srcWord (ds ++ [Rule.E])).length =
        (ds.map Rule.aS).sum + 3 +
          (if collatzT^[(srcWord (ds ++ [Rule.E])).length] z % 2 = 1 then 1 else 0) ∧
      collatzT^[(srcWord (ds ++ [Rule.E])).length] (z + 6) =
        collatzT^[(srcWord (ds ++ [Rule.E])).length] z := by
  induction ds with
  | nil =>
    intro z h
    have hs : srcWord ([] ++ [Rule.E]) = Rule.E.src := by simp [srcWord]
    have h' : Follows2 [Rule.E] z := by simpa using h
    rw [hs]
    have hw : WordsOf Rule.E z := (follows2_E z).1 h'
    obtain ⟨a1, a2⟩ := arr_E z hw
    have hz := (WordsOf_cyl Rule.E z).1 hw
    obtain ⟨e1, e2⟩ := rule_words_end Rule.E z hz
    rw [Rule.cmp_length] at e2
    refine ⟨by simpa using a1, by simpa using a2, ?_⟩
    rw [e1, e2]; simp
  | cons R ds ih =>
    intro z h
    have hR : R ≠ Rule.E := hds R (List.mem_cons_self ..)
    have hds' : ∀ R ∈ ds, R ≠ Rule.E := fun R' hR' => hds R' (List.mem_cons_of_mem _ hR')
    rw [List.cons_append] at h ⊢
    obtain ⟨hw, hrest⟩ := (follows2_cons_DP R hR _ z).1 h
    have hodd := follows2_nonempty_odd (ds ++ [Rule.E]) (by simp) _ hrest
    obtain ⟨i1, i2, i3⟩ := ih hds' _ hrest
    obtain ⟨c1, c2⟩ := arr_DP R hR z hw hodd
    have hshift := WordsOf_end_shift R hR z hw
    rw [srcWord_cons, List.length_append, arrivals_add, arrivals_add, c1, c2, hshift, i1, i2,
      iter_add, iter_add, hshift, i3]
    refine ⟨?_, ?_, rfl⟩
    · simp only [List.map_cons, List.sum_cons]; omega
    · simp only [List.map_cons, List.sum_cons]; omega

/-- The group rules `D P^k` of a list of exponents. -/
def groupRules (p : List ℕ) : List Rule :=
  p.flatMap fun k => Rule.D :: List.replicate k Rule.P

theorem codeRules_eq (p : List ℕ) : codeRules p = groupRules p ++ [Rule.E] := rfl

theorem groupRules_ne (p : List ℕ) : ∀ R ∈ groupRules p, R ≠ Rule.E := by
  intro R hR
  unfold groupRules at hR
  simp only [List.mem_flatMap, List.mem_cons, List.mem_replicate] at hR
  obtain ⟨k, -, h⟩ := hR
  rcases h with rfl | ⟨-, rfl⟩ <;> decide

theorem groupRules_sum (p : List ℕ) :
    ((groupRules p).map Rule.aS).sum = 3 * p.length + 2 * p.sum := by
  induction p with
  | nil => simp [groupRules]
  | cons k p ih =>
    unfold groupRules at ih ⊢
    simp only [List.flatMap_cons, List.map_append, List.sum_append, List.map_cons, List.sum_cons,
      List.map_replicate, List.sum_replicate, ih, List.length_cons]
    simp [Rule.aS]
    ring

theorem occurs_follows2 (l : ℕ) (rs : List Rule) (h : occurs l rs) :
    Follows2 rs (34961727489583 + 64 * 3 ^ 37 * l) := by
  obtain ⟨h1, h2⟩ := h
  rw [T53] at h1
  rw [T51, cmpWord_length] at h2
  exact ⟨h1, h2⟩

theorem codeClocks_holds : codeClocks := by
  intro l p hp hocc
  have hF := occurs_follows2 l _ hocc
  rw [codeRules_eq] at hF hocc ⊢
  obtain ⟨i1, i2, i3⟩ := chain_facts (groupRules p) (groupRules_ne p) _ hF
  rw [groupRules_sum] at i1 i2
  have e1 : ∀ L, collatzT^[53 + L] (origin l) = collatzT^[L] (34961727489583 + 64 * 3 ^ 37 * l) := by
    intro L; rw [iter_add, T53]
  have e2 : ∀ L, collatzT^[51 + L] (companion (origin l)) =
      collatzT^[L] (34961727489583 + 64 * 3 ^ 37 * l + 6) := by
    intro L; rw [iter_add, T51]
  rw [cmpWord_length]
  rw [e1, e2, i3]
  refine ⟨rfl, ?_, ?_⟩
  · unfold qClock
    rw [arrivals_add, arrivals_origin, T53, e1, i1]
    split_ifs <;> omega
  · unfold qClock
    rw [arrivals_add, arrivals_companion, T51, e2, i2, i3]
    split_ifs <;> omega

/-! ## The correction vector of a merger -/

/-- The unit mass at a pair, as a function on states. -/
noncomputable def dl (c : ℕ × ℕ) : State → ℝ :=
  fun y => if y.1 = c then 1 else 0

/-- A pair is a state or the absorbing point. -/
def Inv (c : ℕ × ℕ) : Prop :=
  (∃ s : State, s.1 = c) ∨ c = (1, 1)

theorem inv_succ {c : ℕ × ℕ} (h : Inv c) : Inv (burstSucc c) := by
  rcases h with ⟨s, rfl⟩ | rfl
  · rcases succ_cases s with h | ⟨y, hy⟩
    · exact Or.inr h
    · exact Or.inl ⟨y, hy⟩
  · exact Or.inr burstSucc_origin

theorem inv_iter {c : ℕ × ℕ} (h : Inv c) (i : ℕ) : Inv (burstSucc^[i] c) := by
  induction i with
  | zero => exact h
  | succ i ih => rw [Function.iterate_succ_apply']; exact inv_succ ih

theorem dl_summable (c : ℕ × ℕ) : Summable (dl c) := by
  by_cases h : ∃ s : State, s.1 = c
  · obtain ⟨s, rfl⟩ := h
    have : dl s.1 = fun y => if y = s then (1 : ℝ) else 0 := by
      funext y; unfold dl; simp [Subtype.ext_iff]
    rw [this]
    exact (hasSum_ite_eq s (1 : ℝ)).summable
  · have : dl c = fun _ => 0 := by
      funext y; unfold dl
      rw [if_neg (fun hy => h ⟨y, hy⟩)]
    rw [this]; exact summable_zero

theorem dl_nonneg (c : ℕ × ℕ) (y : State) : 0 ≤ dl c y := by
  unfold dl; split_ifs <;> norm_num

theorem dl_tsum_le (c : ℕ × ℕ) : ∑' y, dl c y ≤ 1 := by
  by_cases h : ∃ s : State, s.1 = c
  · obtain ⟨s, rfl⟩ := h
    have : dl s.1 = fun y => if y = s then (1 : ℝ) else 0 := by
      funext y; unfold dl; simp [Subtype.ext_iff]
    rw [this, tsum_ite_eq]
  · have : dl c = fun _ => 0 := by
      funext y; unfold dl
      rw [if_neg (fun hy => h ⟨y, hy⟩)]
    rw [this]; simp

theorem pushL_dl {c : ℕ × ℕ} (h : Inv c) : pushL (dl c) = dl (burstSucc c) := by
  funext y
  unfold pushL dl
  rcases h with ⟨s, rfl⟩ | rfl
  · rw [tsum_eq_single s]
    · simp [eq_comm]
    · intro x hx
      have : x.1 ≠ s.1 := fun h => hx (Subtype.ext h)
      simp [this]
  · rw [burstSucc_origin]
    have hy : y.1 ≠ (1, 1) := y.2.2.2.2
    have hx : ∀ x : State, x.1 ≠ (1, 1) := fun x => x.2.2.2.2
    simp [hy, hx]

/-- The occupation `sum_{i<q} delta_(Q^i c)`. -/
noncomputable def occ (c : ℕ × ℕ) (q : ℕ) : State → ℝ :=
  fun y => ∑ i ∈ Finset.range q, dl (burstSucc^[i] c) y

theorem occ_summable (c : ℕ × ℕ) (q : ℕ) : Summable (occ c q) :=
  summable_sum (fun i _ => dl_summable _)

theorem occ_nonneg (c : ℕ × ℕ) (q : ℕ) (y : State) : 0 ≤ occ c q y :=
  Finset.sum_nonneg (fun i _ => dl_nonneg _ y)

theorem occ_succ (c : ℕ × ℕ) (q : ℕ) :
    occ c (q + 1) = occ c q + dl (burstSucc^[q] c) := by
  funext y; simp [occ, Finset.sum_range_succ]

theorem occ_telescope {c : ℕ × ℕ} (hc : Inv c) (q : ℕ) (y : State) :
    occ c q y - pushL (occ c q) y = dl c y - dl (burstSucc^[q] c) y := by
  induction q generalizing y with
  | zero => simp [occ, pushL]
  | succ q ih =>
    have h1 := congrFun (pushL_add (occ_summable c q) (dl_summable (burstSucc^[q] c))) y
    rw [occ_succ, h1, pushL_dl (inv_iter hc q)]
    have := ih y
    simp only [Pi.add_apply] at *
    rw [Function.iterate_succ_apply']
    linarith

theorem l1norm_occ_le (c : ℕ × ℕ) (q : ℕ) : l1norm (occ c q) ≤ q := by
  unfold l1norm
  have : ∀ y, |occ c q y| = occ c q y := fun y => abs_of_nonneg (occ_nonneg c q y)
  simp only [this]
  unfold occ
  rw [Summable.tsum_finsetSum (fun i _ => dl_summable _)]
  calc ∑ i ∈ Finset.range q, ∑' y, dl (burstSucc^[i] c) y ≤ ∑ i ∈ Finset.range q, 1 :=
        Finset.sum_le_sum (fun i _ => dl_tsum_le _)
    _ = q := by simp

theorem l1norm_sub_le {f g : State → ℝ} (hf : Summable f) (hg : Summable g) :
    l1norm (f - g) ≤ l1norm f + l1norm g := by
  unfold l1norm
  rw [← hf.abs.tsum_add hg.abs]
  refine Summable.tsum_le_tsum (fun y => ?_) (hf.sub hg).abs (hf.abs.add hg.abs)
  have := abs_add_le (f y) (-g y)
  simpa [sub_eq_add_neg] using this

theorem corr_exists {x0 y0 : ℕ × ℕ} (hx : Inv x0) (hy : Inv y0) {q1 q2 : ℕ}
    (h : burstSucc^[q1] x0 = burstSucc^[q2] y0) :
    ∃ k : State → ℝ, Summable k ∧ (∀ y : State, dl x0 y - dl y0 y = k y - pushL k y) ∧
      l1norm k ≤ ((q1 + q2 : ℕ) : ℝ) := by
  refine ⟨occ x0 q1 - occ y0 q2, (occ_summable _ _).sub (occ_summable _ _), ?_, ?_⟩
  · intro y
    have h1 := congrFun (pushL_sub (occ_summable x0 q1) (occ_summable y0 q2)) y
    rw [h1]
    have a := occ_telescope hx q1 y
    have b := occ_telescope hy q2 y
    rw [h] at a
    simp only [Pi.sub_apply]
    linarith
  · calc l1norm (occ x0 q1 - occ y0 q2) ≤ l1norm (occ x0 q1) + l1norm (occ y0 q2) :=
        l1norm_sub_le (occ_summable _ _) (occ_summable _ _)
      _ ≤ q1 + q2 := add_le_add (l1norm_occ_le _ _) (l1norm_occ_le _ _)
      _ = ((q1 + q2 : ℕ) : ℝ) := by push_cast; ring

/-! ## The group inequalities -/

theorem three_pow_700_lt : (3 : ℕ) ^ 700 < 2 ^ 1111 := by decide +kernel

theorem log_ineq_gamma : 700 * Real.log 3 < 1111 * Real.log 2 := by
  have h := Real.log_lt_log (by positivity) (show ((3 : ℕ) ^ 700 : ℝ) < ((2 : ℕ) ^ 1111 : ℝ) by
    exact_mod_cast three_pow_700_lt)
  simpa [Real.log_pow] using h

theorem four_le_log_two : 4 ≤ 11 * Real.log 2 := by
  have := Real.log_two_gt_d9
  linarith

theorem group_small_nat (u t u' p : ℕ) (hu : 4619 ≤ u) (ht : 16384 * t = 6561 * u + 152597)
    (hp : p ≤ 13) (hu' : 2 ^ (11 * p) * u' = 3 ^ (7 * p) * t) : 20 * u' ≤ 19 * u := by
  have hkey2 : t * 75677696 ≤ 30457856 * u := by
    have := Nat.mul_le_mul_right 152597 hu
    clear hu' hp
    linarith
  obtain ⟨j, hj13⟩ : ∃ j, 13 = p + j := ⟨13 - p, by omega⟩
  have hj : 2 ^ (11 * j) ≤ 3 ^ (7 * j) := by
    rw [pow_mul, pow_mul]; exact Nat.pow_le_pow_left (by norm_num) j
  have e143 : (2 : ℕ) ^ 143 = 2 ^ (11 * p) * 2 ^ (11 * j) := by
    rw [← pow_add]; congr 1; omega
  have e91 : (3 : ℕ) ^ 91 = 3 ^ (7 * p) * 3 ^ (7 * j) := by
    rw [← pow_add]; congr 1; omega
  have key : u' * 2 ^ 143 ≤ 3 ^ 91 * t := by
    calc u' * 2 ^ 143 = (2 ^ (11 * p) * u') * 2 ^ (11 * j) := by rw [e143]; ring
      _ = (3 ^ (7 * p) * t) * 2 ^ (11 * j) := by rw [hu']
      _ ≤ (3 ^ (7 * p) * t) * 3 ^ (7 * j) := Nat.mul_le_mul_left _ hj
      _ = 3 ^ 91 * t := by rw [e91]; ring
  have hnum : 20 * (3 ^ 91 * 30457856) ≤ 19 * (2 ^ 143 * 75677696) := by decide +kernel
  have h1 : u' * (2 ^ 143 * 75677696) ≤ (3 ^ 91 * 30457856) * u := by
    calc u' * (2 ^ 143 * 75677696) = (u' * 2 ^ 143) * 75677696 := by ring
      _ ≤ (3 ^ 91 * t) * 75677696 := Nat.mul_le_mul_right _ key
      _ = 3 ^ 91 * (t * 75677696) := by ring
      _ ≤ 3 ^ 91 * (30457856 * u) := Nat.mul_le_mul_left _ hkey2
      _ = (3 ^ 91 * 30457856) * u := by ring
  have h2 : 20 * u' * (2 ^ 143 * 75677696) ≤ 19 * u * (2 ^ 143 * 75677696) := by
    calc 20 * u' * (2 ^ 143 * 75677696) = 20 * (u' * (2 ^ 143 * 75677696)) := by ring
      _ ≤ 20 * ((3 ^ 91 * 30457856) * u) := Nat.mul_le_mul_left _ h1
      _ = (20 * (3 ^ 91 * 30457856)) * u := by ring
      _ ≤ (19 * (2 ^ 143 * 75677696)) * u := Nat.mul_le_mul_right _ hnum
      _ = 19 * u * (2 ^ 143 * 75677696) := by ring
  exact Nat.le_of_mul_le_mul_right h2 (by positivity)

theorem group_bounds (u t u' p : ℕ) (hu : 4619 ≤ u) (ht : 16384 * t = 6561 * u + 152597)
    (hdiv : 2 ^ (11 * p) ∣ t) (hu' : 2 ^ (11 * p) * u' = 3 ^ (7 * p) * t) :
    1 ≤ u' ∧ (4 * p : ℝ) ≤ Real.log u ∧ Real.log u' ≤ (101 / 100) * Real.log u ∧
      (p ≤ 13 → Real.log u' ≤ Real.log u - 1 / 20) := by
  have htu : t < u := by omega
  have ht0 : 0 < t := by omega
  have hu0 : 0 < u := by omega
  have hpow : 2 ^ (11 * p) ≤ t := Nat.le_of_dvd ht0 hdiv
  have hu'0 : 0 < u' := by
    rcases Nat.eq_zero_or_pos u' with h | h
    · rw [h] at hu'; simp at hu'; omega
    · exact h
  have hlogt : (11 * p : ℝ) * Real.log 2 ≤ Real.log t := by
    have h := Real.log_le_log (by positivity) (show ((2 ^ (11 * p) : ℕ) : ℝ) ≤ t by
      exact_mod_cast hpow)
    simpa [Real.log_pow] using h
  have hlogtu : Real.log t ≤ Real.log u :=
    Real.log_le_log (by exact_mod_cast ht0) (by exact_mod_cast htu.le)
  have hp0 : (0 : ℝ) ≤ p := Nat.cast_nonneg p
  have hl2 := four_le_log_two
  have hl2' : 0 < Real.log 2 := Real.log_pos (by norm_num)
  refine ⟨hu'0, ?_, ?_, ?_⟩
  · nlinarith
  · -- the logarithm of `u'`
    have hlog : (11 * p : ℝ) * Real.log 2 + Real.log u' = (7 * p : ℝ) * Real.log 3 + Real.log t := by
      have h := congrArg (fun n : ℕ => Real.log (n : ℝ)) hu'
      simp only [Nat.cast_mul, Nat.cast_pow] at h
      rw [Real.log_mul (by positivity) (by exact_mod_cast hu'0.ne'),
        Real.log_mul (by positivity) (by exact_mod_cast ht0.ne'), Real.log_pow,
        Real.log_pow] at h
      push_cast at h
      linarith
    have hg := log_ineq_gamma
    have := mul_le_mul_of_nonneg_left hg.le hp0
    nlinarith
  · intro hp
    have h20 := group_small_nat u t u' p hu ht hp hu'
    have hr : (u' : ℝ) ≤ 19 / 20 * u := by
      have : (20 : ℝ) * u' ≤ 19 * u := by exact_mod_cast h20
      linarith
    have h := Real.log_le_log (by exact_mod_cast hu'0) hr
    rw [Real.log_mul (by norm_num) (by exact_mod_cast hu0.ne')] at h
    have h3 : Real.log (19 / 20 : ℝ) ≤ 19 / 20 - 1 := Real.log_le_sub_one_of_pos (by norm_num)
    linarith

/-! ## Groups `D P^p` -/

theorem codeRules_nil : codeRules [] = [Rule.E] := rfl

theorem codeRules_cons (p0 : ℕ) (ps : List ℕ) :
    codeRules (p0 :: ps) = Rule.D :: (List.replicate p0 Rule.P ++ codeRules ps) := by
  simp [codeRules]

theorem codeRules_ne_nil (ps : List ℕ) : codeRules ps ≠ [] := by
  unfold codeRules; simp

theorem replicate_append_ne_nil (p : ℕ) (ps : List ℕ) :
    List.replicate p Rule.P ++ codeRules ps ≠ [] :=
  fun h => codeRules_ne_nil ps (List.append_eq_nil_iff.1 h).2

theorem codeRules_front (ps : List ℕ) (z : ℕ) (h : Follows2 (codeRules ps) z) :
    4 ∣ z + 61 ∧ 784 ≤ (z + 61) / 4 ∧
      (ps ≠ [] → z % 32768 = 18415 ∧ 4619 ≤ (z + 61) / 4) := by
  cases ps with
  | nil =>
    rw [codeRules_nil] at h
    have hw := (follows2_E z).1 h
    have hz := (WordsOf_cyl Rule.E z).1 hw
    simp only [src_len_E, Rule.gS] at hz
    refine ⟨by omega, by omega, fun hne => absurd rfl hne⟩
  | cons p0 ps =>
    rw [codeRules_cons] at h
    obtain ⟨hw, hrest⟩ := (follows2_cons_DP Rule.D (by decide) _ z).1 h
    have hodd := follows2_nonempty_odd _ (replicate_append_ne_nil p0 ps) _ hrest
    simp only [src_len_D] at hodd
    have hz := (WordsOf_cyl Rule.D z).1 hw
    obtain ⟨e1, -⟩ := rule_words_end Rule.D z hz
    simp only [src_len_D, Rule.gS, Rule.eS, Rule.mult] at hz e1
    rw [e1] at hodd
    have h32 : z % 32768 = 18415 := by omega
    exact ⟨by omega, by omega, fun _ => ⟨h32, by omega⟩⟩

theorem pchain (p : ℕ) (rest : List Rule) : ∀ z : ℕ,
    Follows2 (List.replicate p Rule.P ++ rest) z →
      ∃ z', Follows2 rest z' ∧ 2 ^ (11 * p) * (z' + 61) = 3 ^ (7 * p) * (z + 61) := by
  induction p with
  | zero => intro z h; exact ⟨z, by simpa using h, by simp⟩
  | succ p ih =>
    intro z h
    rw [List.replicate_succ, List.cons_append] at h
    obtain ⟨hw, hrest⟩ := (follows2_cons_DP Rule.P (by decide) _ z).1 h
    obtain ⟨z', hz', heq⟩ := ih _ hrest
    simp only [src_len_P] at heq
    refine ⟨z', hz', ?_⟩
    have hc := (WordsOf_cyl Rule.P z).1 hw
    obtain ⟨e1, -⟩ := rule_words_end Rule.P z hc
    simp only [src_len_P, Rule.gS, Rule.eS, Rule.mult] at hc e1
    have h2 : 2 ^ 11 * (collatzT^[11] z + 61) = 3 ^ 7 * (z + 61) := by
      rw [e1]; norm_num; omega
    calc 2 ^ (11 * (p + 1)) * (z' + 61) = 2 ^ 11 * (2 ^ (11 * p) * (z' + 61)) := by
          rw [show 11 * (p + 1) = 11 + 11 * p by ring, pow_add]; ring
      _ = 2 ^ 11 * (3 ^ (7 * p) * (collatzT^[11] z + 61)) := by rw [heq]
      _ = 3 ^ (7 * p) * (2 ^ 11 * (collatzT^[11] z + 61)) := by ring
      _ = 3 ^ (7 * p) * (3 ^ 7 * (z + 61)) := by rw [h2]
      _ = 3 ^ (7 * (p + 1)) * (z + 61) := by
          rw [show 7 * (p + 1) = 7 * p + 7 by ring, pow_add]; ring

theorem group_step (p0 : ℕ) (ps : List ℕ) (z : ℕ) (h : Follows2 (codeRules (p0 :: ps)) z) :
    ∃ z' u t u' : ℕ, Follows2 (codeRules ps) z' ∧ 4 * u = z + 61 ∧ 4619 ≤ u ∧
      4 * u' = z' + 61 ∧ 16384 * t = 6561 * u + 152597 ∧ 2 ^ (11 * p0) ∣ t ∧
      2 ^ (11 * p0) * u' = 3 ^ (7 * p0) * t := by
  obtain ⟨hd4, -, hpos⟩ := codeRules_front (p0 :: ps) z h
  obtain ⟨h32, h4619⟩ := hpos (by simp)
  rw [codeRules_cons] at h
  obtain ⟨hw, hrest⟩ := (follows2_cons_DP Rule.D (by decide) _ z).1 h
  obtain ⟨z', hz', heq⟩ := pchain p0 _ _ hrest
  have hz := (WordsOf_cyl Rule.D z).1 hw
  obtain ⟨e1, -⟩ := rule_words_end Rule.D z hz
  simp only [src_len_D, Rule.gS, Rule.eS, Rule.mult] at hz e1 heq
  have hz1 : 16384 * collatzT^[14] z = 6561 * z + 11185 := by
    rw [e1]; omega
  obtain ⟨hd4', -, -⟩ := codeRules_front ps z' hz'
  obtain ⟨c, hc⟩ := hd4'
  have h2 : 2 ^ (11 * p0 + 2) ∣ 3 ^ (7 * p0) * (collatzT^[14] z + 61) := by
    refine ⟨c, ?_⟩
    rw [← heq, hc, pow_add]; ring
  have hcop : Nat.Coprime (2 ^ (11 * p0 + 2)) (3 ^ (7 * p0)) :=
    Nat.Coprime.pow _ _ (by norm_num)
  have h3 : 2 ^ (11 * p0 + 2) ∣ collatzT^[14] z + 61 := hcop.dvd_of_dvd_mul_left h2
  rw [pow_add] at h3
  obtain ⟨t, ht⟩ : ∃ t, collatzT^[14] z + 61 = 4 * t ∧ 2 ^ (11 * p0) ∣ t := by
    obtain ⟨d, hd⟩ := h3
    exact ⟨2 ^ (11 * p0) * d, by rw [hd]; ring, ⟨d, rfl⟩⟩
  refine ⟨z', (z + 61) / 4, t, c, hz', by omega, by omega, by omega, ?_, ht.2, ?_⟩
  · omega
  · have : 4 * (2 ^ (11 * p0) * c) = 4 * (3 ^ (7 * p0) * t) := by
      calc 4 * (2 ^ (11 * p0) * c) = 2 ^ (11 * p0) * (4 * c) := by ring
        _ = 2 ^ (11 * p0) * (z' + 61) := by rw [hc]
        _ = 3 ^ (7 * p0) * (collatzT^[14] z + 61) := heq
        _ = 4 * (3 ^ (7 * p0) * t) := by rw [ht.1]; ring
    exact Nat.eq_of_mul_eq_mul_left (by norm_num) this

/-! ## The logarithmic potential along a code -/

/-- The number of expanding groups `p_i >= 14`. -/
def bigCount (ps : List ℕ) : ℕ :=
  (ps.filter fun k => 14 ≤ k).length

theorem bigCount_cons_large {p0 : ℕ} (ps : List ℕ) (hp : 14 ≤ p0) :
    bigCount (p0 :: ps) = bigCount ps + 1 := by
  simp [bigCount, List.filter_cons, hp]

theorem bigCount_cons_small {p0 : ℕ} (ps : List ℕ) (hp : ¬ 14 ≤ p0) :
    bigCount (p0 :: ps) = bigCount ps := by
  simp [bigCount, List.filter_cons, hp]

theorem bigCount_le (ps : List ℕ) : bigCount ps ≤ ps.length := List.length_filter_le _ _

theorem inv_chain (ps : List ℕ) : ∀ z : ℕ, Follows2 (codeRules ps) z →
    ∃ ur : ℕ, 2 ≤ ur ∧
      Real.log ur ≤ (101 / 100 : ℝ) ^ (bigCount ps) * Real.log (((z + 61) / 4 : ℕ) : ℝ) -
        ((ps.length : ℝ) - bigCount ps) / 20 ∧
      4 * (ps.sum : ℝ) ≤ 52 * ((ps.length : ℝ) - bigCount ps) +
        (bigCount ps : ℝ) * (101 / 100 : ℝ) ^ (bigCount ps) * Real.log (((z + 61) / 4 : ℕ) : ℝ) := by
  induction ps with
  | nil =>
    intro z h
    obtain ⟨-, h784, -⟩ := codeRules_front [] z h
    exact ⟨(z + 61) / 4, by omega, by simp [bigCount], by simp [bigCount]⟩
  | cons p0 ps ih =>
    intro z h
    obtain ⟨z', u, t, u', hz', hu4, hu, hu'4, ht, hdiv, hu'⟩ := group_step p0 ps z h
    obtain ⟨ur, hur2, i1, i2⟩ := ih z' hz'
    have eu : (z + 61) / 4 = u := by omega
    have eu' : (z' + 61) / 4 = u' := by omega
    rw [eu'] at i1 i2
    rw [eu]
    obtain ⟨g0, g1, g2, g3⟩ := group_bounds u t u' p0 hu ht hdiv hu'
    have hh : 0 ≤ Real.log (u : ℝ) := Real.log_nonneg (by exact_mod_cast (by omega : 1 ≤ u))
    refine ⟨ur, hur2, ?_⟩
    set K := bigCount ps with hK
    have hG1 : (1 : ℝ) ≤ (101 / 100 : ℝ) ^ K := one_le_pow₀ (by norm_num)
    have hG0 : (0 : ℝ) ≤ (101 / 100 : ℝ) ^ K := by linarith
    have hK0 : (0 : ℝ) ≤ K := Nat.cast_nonneg K
    by_cases hp : 14 ≤ p0
    · rw [bigCount_cons_large ps hp]
      rw [← hK]
      simp only [List.length_cons, List.sum_cons, Nat.cast_add, Nat.cast_one]
      have m1 := mul_le_mul_of_nonneg_left g2 hG0
      have m2 := mul_le_mul_of_nonneg_left m1 hK0
      have hp4 : (4 * p0 : ℝ) ≤ Real.log u := g1
      constructor
      · rw [pow_succ]; nlinarith
      · rw [pow_succ]
        have : Real.log u ≤ (101 / 100 : ℝ) ^ K * (101 / 100) * Real.log u := by nlinarith
        nlinarith
    · rw [bigCount_cons_small ps hp]
      rw [← hK]
      simp only [List.length_cons, List.sum_cons, Nat.cast_add, Nat.cast_one]
      have hp13 : (p0 : ℝ) ≤ 13 := by exact_mod_cast (by omega : p0 ≤ 13)
      have g3' := g3 (by omega)
      have m1 := mul_le_mul_of_nonneg_left (show Real.log u' ≤ Real.log u by linarith) hG0
      have m2 := mul_le_mul_of_nonneg_left m1 hK0
      have m3 := mul_le_mul_of_nonneg_left g3' hG0
      constructor
      · nlinarith
      · nlinarith

/-! ## The guarded logarithmic cost -/

theorem inv_burstAddr {x : ℕ} (hx : x % 2 = 1) : Inv (burstAddr x) := by
  obtain ⟨h1, h2, h3⟩ := burstAddr_mem (Nat.odd_iff.2 hx)
  by_cases h : burstAddr x = (1, 1)
  · exact Or.inr h
  · exact Or.inl ⟨⟨burstAddr x, h1, h2, h3, h⟩, rfl⟩

theorem origin_odd (l : ℕ) : origin l % 2 = 1 := by
  have := vOf_odd l
  have : 1 ≤ vOf l := by unfold vOf; omega
  rw [origin_eq_v]; omega

theorem companion_odd (l : ℕ) : companion (origin l) % 2 = 1 := by
  have := vOf_odd l
  rw [companion_eq_v]; omega

theorem u0_lt (l : ℕ) :
    (34961727489583 + 64 * 3 ^ 37 * l + 61) / 4 < 5 * (origin l + 1) := by
  unfold origin; norm_num; omega

theorem log_five_lt_two : Real.log 5 < 2 := by
  rw [Real.log_lt_iff_lt_exp (by norm_num)]
  have h := Real.exp_one_gt_d9
  have : Real.exp 2 = Real.exp 1 * Real.exp 1 := by rw [← Real.exp_add]; norm_num
  rw [this]; nlinarith

theorem rank_companion_le (l : ℕ) :
    (rank (companion (origin l)) : ℝ) ≤ 8 / 9 * rank (origin l) := by
  rw [rank_companion, rank_origin, origin_eq_v]
  have : 2 ≤ vOf l := by unfold vOf; omega
  have h : 18 * (vOf l + 1) ≤ 8 * (4 * vOf l - 1 + 1) := by omega
  have h' : (18 : ℝ) * (vOf l + 1) ≤ 8 * (4 * vOf l - 1 + 1 : ℕ) := by exact_mod_cast h
  push_cast [Nat.cast_sub (by omega : 1 ≤ 4 * vOf l)] at h' ⊢
  linarith

theorem guardedCost_holds : guardedCost := by
  intro l p hp hocc hK
  have hF := occurs_follows2 l _ hocc
  have hpne : p ≠ [] := by
    intro h; rw [h] at hp; simp at hp
  obtain ⟨hd4, h784, hpos⟩ := codeRules_front p _ hF
  obtain ⟨-, h4619⟩ := hpos hpne
  obtain ⟨ur, hur2, i1, i2⟩ := inv_chain p _ hF
  obtain ⟨hend, hqn, hqm⟩ := codeClocks_holds l p hp hocc
  -- the correction vector
  have hQ : burstSucc^[qClock (origin l) (53 + (srcWord (codeRules p)).length)]
        (burstAddr (origin l)) =
      burstSucc^[qClock (companion (origin l)) (51 + (cmpWord (codeRules p)).length)]
        (burstAddr (companion (origin l))) := by
    rw [clockIsQ_holds _ _ (origin_odd l), clockIsQ_holds _ _ (companion_odd l), hend]
  obtain ⟨k, hks, hkid, hkl⟩ := corr_exists (inv_burstAddr (origin_odd l))
    (inv_burstAddr (companion_odd l)) hQ
  refine ⟨k, hks, fun y => hkid y, hkl, ?_, rank_companion_le l⟩
  -- the numerical bound
  set u0 : ℕ := (34961727489583 + 64 * 3 ^ 37 * l + 61) / 4 with hu0
  have hR : rank (origin l) = origin l + 1 := rank_origin l
  have hu0lt := u0_lt l
  have hu0ge : 4619 ≤ u0 := h4619
  set K := bigCount p with hKdef
  have hK4 : (K : ℝ) ≤ 4 := by exact_mod_cast hK
  have hKr : (K : ℝ) ≤ p.length := by exact_mod_cast bigCount_le p
  have hG1 : (1 : ℝ) ≤ (101 / 100 : ℝ) ^ K := one_le_pow₀ (by norm_num)
  have hGle : (101 / 100 : ℝ) ^ K ≤ (101 / 100 : ℝ) ^ 4 :=
    pow_le_pow_right₀ (by norm_num) hK
  have hΓ4 : 1164 * (101 / 100 : ℝ) ^ 4 ≤ 1212 := by norm_num
  have hh0 : 0 ≤ Real.log (u0 : ℝ) := Real.log_nonneg (by exact_mod_cast (by omega : 1 ≤ u0))
  have hlogur : 0 < Real.log (ur : ℝ) :=
    Real.log_pos (by exact_mod_cast (by omega : 1 < ur))
  have hlogu0 : Real.log (u0 : ℝ) < 2 + Real.log (rank (origin l) : ℝ) := by
    have h1 : (u0 : ℝ) < 5 * (rank (origin l) : ℝ) := by
      rw [hR]; exact_mod_cast hu0lt
    have h2 := Real.log_lt_log (by exact_mod_cast (by omega : 0 < u0)) h1
    rw [Real.log_mul (by norm_num) (by rw [hR]; positivity)] at h2
    linarith [log_five_lt_two]
  -- the clocks
  have hsum : (((qClock (origin l) (53 + (srcWord (codeRules p)).length) +
        qClock (companion (origin l)) (51 + (cmpWord (codeRules p)).length) : ℕ)) : ℝ) ≤
      35 + 6 * (p.length : ℝ) + 4 * (p.sum : ℝ) := by
    rw [hqn, hqm]
    split_ifs <;> push_cast <;> linarith
  have b1 : (101 / 100 : ℝ) ^ K * Real.log u0 ≤ (101 / 100 : ℝ) ^ 4 * Real.log u0 :=
    mul_le_mul_of_nonneg_right hGle hh0
  have b2 : (K : ℝ) * (101 / 100 : ℝ) ^ K * Real.log u0 ≤ 4 * ((101 / 100 : ℝ) ^ 4 * Real.log u0) := by
    calc (K : ℝ) * (101 / 100 : ℝ) ^ K * Real.log u0 = K * ((101 / 100 : ℝ) ^ K * Real.log u0) := by ring
      _ ≤ 4 * ((101 / 100 : ℝ) ^ 4 * Real.log u0) :=
        mul_le_mul hK4 b1 (by positivity) (by norm_num)
  have b3 : 1164 * ((101 / 100 : ℝ) ^ 4 * Real.log u0) ≤ 1212 * Real.log u0 := by
    nlinarith
  have hr20 : ((p.length : ℝ) - K) < 20 * ((101 / 100 : ℝ) ^ K * Real.log u0) := by
    linarith
  linarith

/-! ## Linear congruences modulo powers of two -/

theorem lin_solve (e c u m : ℕ) (he : e % 2 = 1) (hc : c % 2 = 1) (hu : u % 2 = 1)
    (hm : 1 ≤ m) : ∃ h : ℕ, (e + 2 * u * h) % 2 ^ m = c % 2 ^ m := by
  obtain ⟨Q', hQ⟩ : ∃ Q', 2 ^ m = Q' + 1 := ⟨2 ^ m - 1, by have := Nat.one_le_two_pow (n := m); omega⟩
  have hQeven : 2 ∣ 2 ^ m := dvd_pow_self 2 (by omega)
  have hQ'odd : Q' % 2 = 1 := by omega
  have hcop : Nat.Coprime u (2 ^ m) :=
    Nat.Coprime.pow_right _ (Nat.coprime_comm.1 ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2
      (by omega)))
  obtain ⟨y, -, hy⟩ := Nat.exists_mul_mod_eq_one_of_coprime hcop (by omega)
  obtain ⟨t, ht⟩ : ∃ t, 2 * t = c + Q' * e := ⟨(c + Q' * e) / 2, by
    have : (Q' * e) % 2 = 1 := by rw [Nat.mul_mod, hQ'odd, he]
    omega⟩
  refine ⟨y * t, ?_⟩
  have h1 : Nat.ModEq (2 ^ m) (u * y) 1 := by
    unfold Nat.ModEq
    rw [hy, Nat.mod_eq_of_lt (by omega : 1 < 2 ^ m)]
  have h2 : Nat.ModEq (2 ^ m) (2 * u * (y * t)) (2 * t) := by
    have := Nat.ModEq.mul_left (2 * t) h1
    calc 2 * u * (y * t) = (2 * t) * (u * y) := by ring
      _ ≡ (2 * t) * 1 [MOD 2 ^ m] := this
      _ = 2 * t := by ring
  have h3 : Nat.ModEq (2 ^ m) (e + 2 * t) c := by
    rw [ht]
    have : e + (c + Q' * e) = c + (Q' + 1) * e := by ring
    rw [this, ← hQ]
    unfold Nat.ModEq
    rw [Nat.add_mul_mod_self_left]
  exact (Nat.ModEq.add_left e h2).trans h3

theorem lin_solve1 (e c u m : ℕ) (hu : u % 2 = 1) :
    ∃ h : ℕ, (e + u * h) % 2 ^ m = c % 2 ^ m := by
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · exact ⟨0, by rw [pow_zero, Nat.mod_one, Nat.mod_one]⟩
  obtain ⟨Q', hQ⟩ : ∃ Q', 2 ^ m = Q' + 1 := ⟨2 ^ m - 1, by have := Nat.one_le_two_pow (n := m); omega⟩
  have hcop : Nat.Coprime u (2 ^ m) :=
    Nat.Coprime.pow_right _ (Nat.coprime_comm.1 ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2
      (by omega)))
  have hQ2 : 1 < 2 ^ m := Nat.one_lt_two_pow (by omega)
  obtain ⟨y, -, hy⟩ := Nat.exists_mul_mod_eq_one_of_coprime hcop hQ2
  refine ⟨y * (c + Q' * e), ?_⟩
  have h1 : Nat.ModEq (2 ^ m) (u * y) 1 := by
    unfold Nat.ModEq
    rw [hy, Nat.mod_eq_of_lt hQ2]
  have h2 : Nat.ModEq (2 ^ m) (u * (y * (c + Q' * e))) (c + Q' * e) := by
    have := Nat.ModEq.mul_left (c + Q' * e) h1
    calc u * (y * (c + Q' * e)) = (c + Q' * e) * (u * y) := by ring
      _ ≡ (c + Q' * e) * 1 [MOD 2 ^ m] := this
      _ = c + Q' * e := by ring
  have h3 : Nat.ModEq (2 ^ m) (e + (c + Q' * e)) c := by
    have : e + (c + Q' * e) = c + (Q' + 1) * e := by ring
    rw [this, ← hQ]
    unfold Nat.ModEq
    rw [Nat.add_mul_mod_self_left]
  exact (Nat.ModEq.add_left e h2).trans h3

theorem mod_mul_add (k a b P : ℕ) (hb : b < k) :
    (k * a + b) % (k * P) = k * (a % P) + b := by
  rcases Nat.eq_zero_or_pos P with rfl | hP
  · simp
  · have h1 := Nat.mod_lt a hP
    have h2 : k * (a % P) + b < k * P := by
      have := Nat.mul_le_mul_left k (show a % P + 1 ≤ P by omega)
      rw [Nat.mul_add, Nat.mul_one] at this
      omega
    conv_lhs => rw [← Nat.div_add_mod a P]
    rw [show k * (P * (a / P) + a % P) + b = (k * (a % P) + b) + (k * P) * (a / P) by ring,
      Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt h2]

theorem prog_solve (z0 c0 w' a N : ℕ) (ha : 6 ≤ a) (hw' : w' % 2 = 1)
    (h : z0 % 64 = c0 % 64) :
    ∃ l, N ≤ l ∧ (z0 + 64 * w' * l) % 2 ^ a = c0 % 2 ^ a := by
  obtain ⟨b, rfl⟩ : ∃ b, a = 6 + b := ⟨a - 6, by omega⟩
  obtain ⟨l0, hl0⟩ := lin_solve1 (z0 / 64) (c0 / 64) w' b hw'
  have hP : 0 < 2 ^ b := pow_pos (by norm_num) _
  refine ⟨l0 + 2 ^ b * N, ?_, ?_⟩
  · have : N ≤ 2 ^ b * N := Nat.le_mul_of_pos_left N hP
    omega
  · have e1 : z0 = 64 * (z0 / 64) + z0 % 64 := (Nat.div_add_mod z0 64).symm
    have e2 : c0 = 64 * (c0 / 64) + c0 % 64 := (Nat.div_add_mod c0 64).symm
    have h64 : 2 ^ (6 + b) = 64 * 2 ^ b := by rw [pow_add]; norm_num
    have hl : (z0 / 64 + w' * (l0 + 2 ^ b * N)) % 2 ^ b = (c0 / 64) % 2 ^ b := by
      rw [← hl0]
      rw [show z0 / 64 + w' * (l0 + 2 ^ b * N) = (z0 / 64 + w' * l0) + 2 ^ b * (w' * N) by ring,
        Nat.add_mul_mod_self_left]
    have e3 : z0 + 64 * w' * (l0 + 2 ^ b * N) =
        64 * (z0 / 64 + w' * (l0 + 2 ^ b * N)) + z0 % 64 := by
      nth_rewrite 1 [e1]; ring
    rw [e3, h64, mod_mul_add 64 _ _ _ (Nat.mod_lt _ (by norm_num)), hl, h]
    conv_rhs => rw [e2, mod_mul_add 64 _ _ _ (Nat.mod_lt _ (by norm_num))]

theorem class_step (m g ε A : ℕ) (F : ℕ → ℕ) (hm : 1 ≤ m) (hg : g < 2 ^ m) (hgodd : g % 2 = 1)
    (hε : ε % 2 = 1) (hA : A % 2 = 1)
    (hF : ∀ z, z % 2 ^ m = g → F z = ε + 2 * A * (z / 2 ^ m)) (a' c' : ℕ) (ha' : 1 ≤ a')
    (hc' : c' % 2 = 1) (hc'lt : c' < 2 ^ a') :
    ∃ a c0, 1 ≤ a ∧ c0 < 2 ^ a ∧ c0 % 2 = 1 ∧
      ∀ z, z % 2 ^ a = c0 → z % 2 ^ m = g ∧ F z % 2 ^ a' = c' := by
  obtain ⟨h, hh⟩ := lin_solve ε c' A a' hε hc' hA ha'
  rw [Nat.mod_eq_of_lt hc'lt] at hh
  obtain ⟨a'', rfl⟩ : ∃ a'', a' = a'' + 1 := ⟨a' - 1, by omega⟩
  have hM : 0 < 2 ^ m := pow_pos (by norm_num) _
  have hP : 0 < 2 ^ a'' := pow_pos (by norm_num) _
  have h2P : 2 ^ (a'' + 1) = 2 * 2 ^ a'' := by rw [pow_succ]; ring
  set M := 2 ^ m with hMdef
  set P := 2 ^ a'' with hPdef
  have hr : h % P < P := Nat.mod_lt _ hP
  refine ⟨m + a'', g + M * (h % P), by omega, ?_, ?_, ?_⟩
  · have := Nat.mul_le_mul_left M (show h % P + 1 ≤ P by omega)
    rw [Nat.mul_add, Nat.mul_one] at this
    have e : 2 ^ (m + a'') = M * P := pow_add 2 m a''
    rw [e]
    linarith
  · have hMe : Even M := (Nat.even_pow.2 ⟨even_two, by omega⟩)
    exact Nat.odd_iff.1 (Odd.add_even (Nat.odd_iff.2 hgodd) (hMe.mul_right _))
  · intro z hz
    rw [pow_add] at hz
    have hz1 : z % M = g := by
      have := Nat.mod_mod_of_dvd z (Dvd.intro P rfl : M ∣ M * P)
      rw [hz, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hg] at this
      exact this.symm
    refine ⟨hz1, ?_⟩
    have hq : z / M % P = h % P := by
      have := Nat.mod_mul_right_div_self z M P
      rw [hz, Nat.add_mul_div_left _ _ hM, Nat.div_eq_of_lt hg, zero_add] at this
      exact this.symm
    rw [hF z hz1, h2P]
    have hmod : Nat.ModEq (2 * P) (2 * (z / M)) (2 * h) := by
      have : Nat.ModEq P (z / M) h := hq
      exact Nat.ModEq.mul_left' 2 this
    have hmod2 := Nat.ModEq.add_left ε (Nat.ModEq.mul_left A hmod)
    rw [h2P] at hh hc'lt
    have e1 : ε + A * (2 * (z / M)) = ε + 2 * A * (z / M) := by ring
    have e2 : ε + A * (2 * h) = ε + 2 * A * h := by ring
    rw [e1, e2] at hmod2
    have hh' : Nat.ModEq (2 * P) (ε + 2 * A * h) c' := by
      unfold Nat.ModEq
      rw [hh, Nat.mod_eq_of_lt hc'lt]
    have key : (ε + 2 * A * (z / M)) % (2 * P) = c' % (2 * P) := hmod2.trans hh'
    rw [key, Nat.mod_eq_of_lt hc'lt]

/-! ## Realization of `D`/`P` codes -/

/-- A `D`/`P` code occurs at `z` and ends at an odd value. -/
def GoodDP (ds : List Rule) (z : ℕ) : Prop :=
  Follows2 ds z ∧ collatzT^[(srcWord ds).length] z % 2 = 1

theorem goodDP_odd (ds : List Rule) (z : ℕ) (h : GoodDP ds z) : z % 2 = 1 := by
  cases ds with
  | nil => simpa [srcWord] using h.2
  | cons S rs => exact follows2_cons_odd S rs z h.1

theorem goodDP_cons (R : Rule) (hR : R ≠ Rule.E) (rs : List Rule) (z : ℕ) :
    GoodDP (R :: rs) z ↔
      z % R.modulus = R.residue ∧ GoodDP rs (collatzT^[R.src.length] z) := by
  unfold GoodDP
  rw [follows2_cons_DP R hR, srcWord_cons, List.length_append, iter_add]
  have hg := ruleGuards_holds R z
  constructor
  · rintro ⟨⟨hw, hf⟩, hodd⟩
    have he := goodDP_odd rs _ ⟨hf, hodd⟩
    refine ⟨hg.1 ⟨hw.1, hw.2, fun _ => he⟩, hf, hodd⟩
  · rintro ⟨hz, hf, hodd⟩
    obtain ⟨h1, h2, -⟩ := hg.2 hz
    exact ⟨⟨⟨h1, h2⟩, hf⟩, hodd⟩

theorem rule_class (R : Rule) (hR : R ≠ Rule.E) (a' c' : ℕ) (ha' : 1 ≤ a') (hc' : c' % 2 = 1)
    (hc'lt : c' < 2 ^ a') :
    ∃ a c0, 1 ≤ a ∧ c0 < 2 ^ a ∧ c0 % 2 = 1 ∧
      ∀ z, z % 2 ^ a = c0 →
        z % R.modulus = R.residue ∧ collatzT^[R.src.length] z % 2 ^ a' = c' := by
  cases R with
  | D =>
    obtain ⟨a, c0, h1, h2, h3, h4⟩ := class_step 15 18415 7375 6561 (fun z => collatzT^[14] z)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
      (by
        intro z hz
        have hz' : z % 2 ^ 14 = 2031 := by norm_num at hz ⊢; omega
        obtain ⟨e1, -⟩ := rule_words_end Rule.D z (by simpa only [src_len_D, Rule.gS] using hz')
        simp only [src_len_D, Rule.gS, Rule.eS, Rule.mult] at e1
        rw [e1]; norm_num at hz ⊢; omega)
      a' c' ha' hc' hc'lt
    refine ⟨a, c0, h1, h2, h3, fun z hz => ?_⟩
    obtain ⟨k1, k2⟩ := h4 z hz
    simp only [src_len_D, Rule.modulus, Rule.residue]
    exact ⟨by norm_num at k1; exact k1, k2⟩
  | P =>
    obtain ⟨a, c0, h1, h2, h3, h4⟩ := class_step 12 4035 4313 2187 (fun z => collatzT^[11] z)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
      (by
        intro z hz
        have hz' : z % 2 ^ 11 = 1987 := by norm_num at hz ⊢; omega
        obtain ⟨e1, -⟩ := rule_words_end Rule.P z (by simpa only [src_len_P, Rule.gS] using hz')
        simp only [src_len_P, Rule.gS, Rule.eS, Rule.mult] at e1
        rw [e1]; norm_num at hz ⊢; omega)
      a' c' ha' hc' hc'lt
    refine ⟨a, c0, h1, h2, h3, fun z hz => ?_⟩
    obtain ⟨k1, k2⟩ := h4 z hz
    simp only [src_len_P, Rule.modulus, Rule.residue]
    exact ⟨by norm_num at k1; exact k1, k2⟩
  | E => exact absurd rfl hR

theorem real_aux (ds : List Rule) (hds : ∀ R ∈ ds, R ≠ Rule.E) : ∀ K ρ : ℕ, 1 ≤ K →
    ρ < 2 ^ K → ρ % 2 = 1 →
      ∃ a c0, 1 ≤ a ∧ c0 < 2 ^ a ∧ c0 % 2 = 1 ∧ ∀ z, z % 2 ^ a = c0 →
        GoodDP ds z ∧ collatzT^[(srcWord ds).length] z % 2 ^ K = ρ := by
  induction ds with
  | nil =>
    intro K ρ hK hρ hodd
    refine ⟨K, ρ, hK, hρ, hodd, fun z hz => ?_⟩
    have h2 : z % 2 = 1 := by
      have := Nat.mod_mod_of_dvd z (dvd_pow_self 2 (by omega) : 2 ∣ 2 ^ K)
      rw [hz] at this; omega
    refine ⟨⟨by simp [Follows2, srcWord, cmpWord, parityWord], by simpa [srcWord] using h2⟩, ?_⟩
    simpa [srcWord] using hz
  | cons R ds ih =>
    intro K ρ hK hρ hodd
    have hR : R ≠ Rule.E := hds R (List.mem_cons_self ..)
    obtain ⟨a', c0', ha', hc0'lt, hc0'odd, hcl⟩ :=
      ih (fun R' hR' => hds R' (List.mem_cons_of_mem _ hR')) K ρ hK hρ hodd
    obtain ⟨a, c0, h1, h2, h3, h4⟩ := rule_class R hR a' c0' ha' hc0'odd hc0'lt
    refine ⟨a, c0, h1, h2, h3, fun z hz => ?_⟩
    obtain ⟨k1, k2⟩ := h4 z hz
    obtain ⟨g1, g2⟩ := hcl _ k2
    refine ⟨(goodDP_cons R hR ds z).2 ⟨k1, g1⟩, ?_⟩
    rw [srcWord_cons, List.length_append, iter_add]
    exact g2

theorem follows2_occurs (l : ℕ) (rs : List Rule)
    (h : Follows2 rs (34961727489583 + 64 * 3 ^ 37 * l)) : occurs l rs := by
  obtain ⟨h1, h2⟩ := h
  unfold occurs
  rw [T53, T51, cmpWord_length]
  exact ⟨h1, h2⟩

theorem realization_holds : realization := by
  intro c K ρ hhead hρ hodd N
  have hK : 1 ≤ K := by
    rcases Nat.eq_zero_or_pos K with rfl | h
    · simp at hρ; omega
    · exact h
  have hds : ∀ R ∈ (c.map fun b => if b then Rule.D else Rule.P), R ≠ Rule.E := by
    intro R hR
    simp only [List.mem_map] at hR
    obtain ⟨b, -, rfl⟩ := hR
    cases b <;> simp
  obtain ⟨a, c0, ha, hc0lt, hc0odd, hall⟩ := real_aux _ hds K ρ hK hρ hodd
  have hc0 : c0 % 32768 = 18415 := by
    cases c with
    | nil => simp at hhead
    | cons b c' =>
      simp at hhead
      subst hhead
      have := (hall c0 (Nat.mod_eq_of_lt hc0lt)).1
      simp only [List.map_cons, if_true] at this
      have := ((goodDP_cons Rule.D (by decide) _ c0).1 this).1
      simpa [Rule.modulus, Rule.residue] using this
  have ha6 : 6 ≤ a := by
    by_contra hlt
    have : 2 ^ a ≤ 2 ^ 5 := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  obtain ⟨l, hl, hmod⟩ := prog_solve 34961727489583 c0 (3 ^ 37) a N ha6 (by norm_num)
    (by omega)
  rw [Nat.mod_eq_of_lt hc0lt] at hmod
  obtain ⟨hg, hend⟩ := hall _ hmod
  refine ⟨l, hl, follows2_occurs l _ hg.1, ?_⟩
  rw [iter_add, T53]
  exact hend

/-! ## The claim -/

theorem rankIsRecord_holds : rankIsRecord := by
  intro x _ h
  rfl

theorem claim : statement :=
  ⟨rankIsRecord_holds, clockIsQ_holds, family_holds, ruleGuards_holds, ruleEndpoints_holds,
    guardValuations_holds, codeClocks_holds, guardedCost_holds, realization_holds⟩

end Collatz.L5184
