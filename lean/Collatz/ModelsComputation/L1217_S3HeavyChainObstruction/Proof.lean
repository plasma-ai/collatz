/-
Collatz/ModelsComputation/L1217_S3HeavyChainObstruction/Proof.lean
-- proof of claim L1217.

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1217_s3_heavy_chain_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The automaton: the layer totals satisfy `a = 1`, `h = 2^(zeros since the
  last 1)`, and `b` grows by `h` at each 1 (`tot_step_*`), so a word with no
  zero run longer than `a` has value at most `1 + |w| 2^a` (`wordValue_le`,
  `NoRun`); an entry 1, a run of `r` zeros and an exit 1 with the right
  phase at the end contribute at least `2^r` (`window_lower`).
* The weak-pair obstruction (PA): weakness composes along a guarded
  segment, so a strict increase of `Y` along a guarded chain forces a strict
  drop of a finite-range `U` (`no_lexWeak_of_chain`).
* The guarded path: the points `2^(9 + 3 (L - j)) 9^j t - 5` follow three
  shortcut steps (parities 110) from one to the next, stay off 7 modulo 8
  six steps ahead and off multiples of 3 (`pt`, `chain_path`).
* The construction of `t`: stage values (lower buffer, heavy block with
  `2^R = 1 mod 9^(i+1)`, upper buffer) packed in binary, with the common
  carry `floor(9^L t / 2^s)` equal to `9^(L-i-1)` after stage `i`
  (`stage_carry`, `carry_all`); the slices of `9^e t` are the block
  outputs at endpoint `e` (`heavy_slice_zero`, `heavy_slice_pos`,
  `upper_slice`, `lower_slice`).
* Zero runs: at endpoint `e` the heavy blocks of stages below `e` are zero,
  the others are the periodic digits of `-1/9^m` (`noRun_heavy`), so the
  value is bounded by `1 + Len 2^(sum of heavy lengths + Cst)`
  (`endpoint_noRun`, `value_le`).
* Windows: the numeral of endpoint `i + 1` splits as
  `bin Z, padded u, 1, zeros, 1, rest, tail` (`word_at_stage`); `Z` and the
  residue do not depend on the sample coordinate `i` (`update_indep`), and
  `u` runs over a progression modulo `9^(i+1)`.
* Mixing: the arithmetic-progression estimate L1216 puts each phase
  target within at least a quarter of the progression (`mixing`,
  `accC_count`), and an averaging over the sample space gives a sample
  with at least `L / 4` accepted windows (`exists_many`); their values are
  strictly increasing along the guarded path (`accepted_lt`), so a chain
  longer than the range of `U` exists (`claim`).
-/
import Collatz.ModelsComputation.L1217_S3HeavyChainObstruction.Statement
import Collatz.ModelsComputation.L1216_S3ArithmeticProgressionMixing.Proof

namespace Collatz.L1217

open Equiv

/-! ## The automaton: layer totals, the run bound and the window lower bound -/

/-- One step of the weight vector on the digit `d`. -/
def step (d : ℕ) (v : Fin 3 × Fin 3 → ℕ) : Fin 3 × Fin 3 → ℕ :=
  fun s' => ∑ s, v s * edgeWt d s s'

lemma stateVec_snoc (w : List ℕ) (d : ℕ) : stateVec (w ++ [d]) = step d (stateVec w) := by
  unfold stateVec
  rw [List.foldl_append]
  rfl

/-- The total weight on a layer. -/
def tot (v : Fin 3 × Fin 3 → ℕ) (l : Fin 3) : ℕ := ∑ q, v (l, q)

lemma tot_step_zero_a (v : Fin 3 × Fin 3 → ℕ) : tot (step 0 v) 0 = tot v 0 := by
  simp [tot, step, Fin.sum_univ_three, Fintype.sum_prod_type, edgeWt, Equiv.swap_apply_def]
  ring

lemma tot_step_zero_h (v : Fin 3 × Fin 3 → ℕ) : tot (step 0 v) 1 = 2 * tot v 1 := by
  simp [tot, step, Fin.sum_univ_three, Fintype.sum_prod_type, edgeWt, Equiv.swap_apply_def]
  ring

lemma tot_step_zero_b (v : Fin 3 × Fin 3 → ℕ) : tot (step 0 v) 2 = tot v 2 := by
  simp [tot, step, Fin.sum_univ_three, Fintype.sum_prod_type, edgeWt, Equiv.swap_apply_def]
  ring

lemma edgeWt_ne {d : ℕ} (hd : d ≠ 0) : edgeWt d = edgeWt 1 := by
  funext s s'
  simp [edgeWt, hd]

lemma tot_step_one_a (v : Fin 3 × Fin 3 → ℕ) : tot (step 1 v) 0 = tot v 0 := by
  simp [tot, step, Fin.sum_univ_three, Fintype.sum_prod_type, edgeWt]
  ring


lemma tot_step_one_h (v : Fin 3 × Fin 3 → ℕ) : tot (step 1 v) 1 = tot v 0 := by
  simp [tot, step, Fin.sum_univ_three, Fintype.sum_prod_type, edgeWt]

lemma tot_step_one_b (v : Fin 3 × Fin 3 → ℕ) : tot (step 1 v) 2 = tot v 2 + tot v 1 := by
  simp [tot, step, Fin.sum_univ_three, Fintype.sum_prod_type, edgeWt]
  ring

lemma step_ne {d : ℕ} (hd : d ≠ 0) : step d = step 1 := by
  funext v s'
  simp [step, edgeWt_ne hd]


/-- Every run of zero digits of `w` has length at most `a`. -/
def NoRun (a : ℕ) (w : List ℕ) : Prop := ¬ (List.replicate (a + 1) 0 <:+: w)

lemma tot_a (w : List ℕ) : tot (stateVec w) 0 = 1 := by
  induction w using List.reverseRecOn with
  | nil => simp [tot, stateVec]
  | append_singleton w d ih =>
    rw [stateVec_snoc]
    by_cases hd : d = 0
    · subst hd; rw [tot_step_zero_a, ih]
    · rw [step_ne hd, tot_step_one_a, ih]

lemma hh_le (w : List ℕ) : ∀ k, ¬ (List.replicate (k + 1) 0 <:+ w) →
    tot (stateVec w) 1 ≤ 2 ^ k := by
  induction w using List.reverseRecOn with
  | nil => intro k _; simp [tot, stateVec]
  | append_singleton w d ih =>
    intro k hk
    rw [stateVec_snoc]
    by_cases hd : d = 0
    · subst hd
      rw [tot_step_zero_h]
      cases k with
      | zero => exact absurd ⟨w, by simp⟩ hk
      | succ k =>
        have e : List.replicate (k + 1 + 1) 0 = List.replicate (k + 1) 0 ++ [0] :=
          List.replicate_succ'
        have h1 := ih k (fun h => hk (by
          obtain ⟨t, ht⟩ := h
          exact ⟨t, by rw [e, ← List.append_assoc, ht]⟩))
        calc 2 * tot (stateVec w) 1 ≤ 2 * 2 ^ k := Nat.mul_le_mul_left 2 h1
          _ = 2 ^ (k + 1) := by ring
    · rw [step_ne hd, tot_step_one_h, tot_a]
      exact Nat.one_le_two_pow

lemma bb_le (a : ℕ) (w : List ℕ) (h : NoRun a w) : tot (stateVec w) 2 ≤ w.length * 2 ^ a := by
  induction w using List.reverseRecOn with
  | nil => simp [tot, stateVec]
  | append_singleton w d ih =>
    have hw : NoRun a w := fun hi => h (hi.trans (List.prefix_append w [d]).isInfix)
    have h1 := ih hw
    have h2 := hh_le w a (fun hs => hw (hs.isInfix))
    rw [stateVec_snoc, List.length_append]
    by_cases hd : d = 0
    · subst hd
      rw [tot_step_zero_b]
      calc tot (stateVec w) 2 ≤ w.length * 2 ^ a := h1
        _ ≤ (w.length + [0].length) * 2 ^ a := Nat.mul_le_mul_right _ (by simp)
    · rw [step_ne hd, tot_step_one_b]
      calc tot (stateVec w) 2 + tot (stateVec w) 1 ≤ w.length * 2 ^ a + 2 ^ a := Nat.add_le_add h1 h2
        _ = (w.length + [d].length) * 2 ^ a := by simp; ring

/-- The run bound: a word with no zero run longer than `a` has value at
most `1 + |w| 2^a`. -/
lemma wordValue_le (a : ℕ) (w : List ℕ) (h : NoRun a w) :
    wordValue w ≤ 1 + w.length * 2 ^ a := by
  unfold wordValue
  have h1 : stateVec w (0, 0) ≤ tot (stateVec w) 0 :=
    Finset.single_le_sum (f := fun q => stateVec w (0, q)) (fun _ _ => Nat.zero_le _)
      (Finset.mem_univ 0)
  have h2 : stateVec w (2, 1) ≤ tot (stateVec w) 2 :=
    Finset.single_le_sum (f := fun q => stateVec w (2, q)) (fun _ _ => Nat.zero_le _)
      (Finset.mem_univ 1)
  have := tot_a w
  have := bb_le a w h
  omega

lemma noRun_of_length_le {a : ℕ} {w : List ℕ} (h : w.length ≤ a) : NoRun a w := by
  intro hi
  have := hi.length_le
  simp at this
  omega

lemma rep_infix {m n : ℕ} (h : m ≤ n) : List.replicate m (0 : ℕ) <:+: List.replicate n 0 := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le h
  exact ⟨[], List.replicate k 0, by simp⟩

lemma noRun_append {a b : ℕ} {u v : List ℕ} (hu : NoRun a u) (hv : NoRun b v) :
    NoRun (a + b) (u ++ v) := by
  intro hi
  obtain ⟨s, t, hst⟩ := hi
  have h0 : s ++ (List.replicate (a + b + 1) 0 ++ t) = u ++ v := by
    rw [← List.append_assoc]; exact hst
  rcases List.append_eq_append_iff.mp h0 with ⟨x, hux, hrest⟩ | ⟨y, hsy, hvy⟩
  · rcases List.append_eq_append_iff.mp hrest with ⟨z, hxz, htz⟩ | ⟨y, hry, hvy⟩
    · apply hu
      refine (rep_infix (m := a + 1) (n := a + b + 1) (by omega)).trans ⟨s, z, ?_⟩
      rw [hux, hxz]; simp
    · obtain ⟨hl, hx, hy⟩ := List.replicate_eq_append_iff.mp hry
      by_cases hxa : a + 1 ≤ x.length
      · apply hu
        refine (rep_infix hxa).trans ?_
        rw [← hx, hux]
        exact (List.suffix_append s x).isInfix
      · apply hv
        have : b + 1 ≤ y.length := by omega
        refine (rep_infix this).trans ?_
        rw [← hy, hvy]
        exact (List.prefix_append y t).isInfix
  · apply hv
    refine (rep_infix (m := b + 1) (n := a + b + 1) (by omega)).trans ⟨y, t, ?_⟩
    rw [hvy, List.append_assoc]

/-- The phase map of a digit: the transposition `(0 1)` on the digit 0
and the cycle `(0 1 2)` on every other digit. -/
def act (d : ℕ) : Perm (Fin 3) := if d = 0 then swap 0 1 else finRotate 3

/-- The phase reached from `p` after reading `w`. -/
def phase (p : Fin 3) (w : List ℕ) : Fin 3 := w.foldl (fun q d => act d q) p

lemma phase_append (p : Fin 3) (u v : List ℕ) : phase p (u ++ v) = phase (phase p u) v := by
  unfold phase; rw [List.foldl_append]

lemma phase_snoc (p : Fin 3) (w : List ℕ) (d : ℕ) : phase p (w ++ [d]) = act d (phase p w) := by
  rw [phase_append]; rfl

lemma step_ge (d : ℕ) (v : Fin 3 × Fin 3 → ℕ) (s s' : Fin 3 × Fin 3) (x : ℕ)
    (h : x ≤ v s) : x * edgeWt d s s' ≤ step d v s' := by
  calc x * edgeWt d s s' ≤ v s * edgeWt d s s' := Nat.mul_le_mul_right _ h
    _ ≤ step d v s' :=
      Finset.single_le_sum (f := fun s => v s * edgeWt d s s') (fun _ _ => Nat.zero_le _)
        (Finset.mem_univ s)

lemma a_layer (u : List ℕ) : 1 ≤ stateVec u (0, phase 0 u) := by
  induction u using List.reverseRecOn with
  | nil => simp [stateVec, phase]
  | append_singleton w d ih =>
    rw [stateVec_snoc, phase_snoc]
    have h := step_ge d (stateVec w) (0, phase 0 w) (0, act d (phase 0 w)) 1 ih
    have e : edgeWt d (0, phase 0 w) (0, act d (phase 0 w)) = 1 := by
      by_cases hd : d = 0
      · subst hd; simp [edgeWt, act]
      · simp [edgeWt, act, hd]
    rw [e] at h
    simpa using h

lemma enter_h (w : List ℕ) (p : Fin 3) (h : 1 ≤ stateVec w (0, p)) :
    1 ≤ stateVec (w ++ [1]) (1, p) := by
  rw [stateVec_snoc]
  have := step_ge 1 (stateVec w) (0, p) (1, p) 1 h
  have e : edgeWt 1 (0, p) (1, p) = 1 := by simp [edgeWt]
  rw [e] at this
  simpa using this

lemma run_h (w : List ℕ) (q : Fin 3) (r : ℕ) (h : 1 ≤ stateVec w (1, q)) :
    2 ^ r ≤ stateVec (w ++ List.replicate r 0) (1, phase q (List.replicate r 0)) := by
  induction r with
  | zero => simpa [phase] using h
  | succ r ih =>
    rw [List.replicate_succ', ← List.append_assoc, stateVec_snoc, phase_snoc]
    have := step_ge 0 (stateVec (w ++ List.replicate r 0)) (1, phase q (List.replicate r 0))
      (1, act 0 (phase q (List.replicate r 0))) (2 ^ r) ih
    have e : edgeWt 0 (1, phase q (List.replicate r 0))
        (1, act 0 (phase q (List.replicate r 0))) = 2 := by
      simp [edgeWt, act]
    rw [e] at this
    calc 2 ^ (r + 1) = 2 ^ r * 2 := by ring
      _ ≤ _ := this

lemma exit_h (w : List ℕ) (q : Fin 3) (x : ℕ) (h : x ≤ stateVec w (1, q)) :
    x ≤ stateVec (w ++ [1]) (2, q) := by
  rw [stateVec_snoc]
  have := step_ge 1 (stateVec w) (1, q) (2, q) x h
  have e : edgeWt 1 (1, q) (2, q) = 1 := by simp [edgeWt]
  rw [e] at this
  simpa using this

lemma run_b (w : List ℕ) (q : Fin 3) (x : ℕ) (h : x ≤ stateVec w (2, q)) (v : List ℕ) :
    x ≤ stateVec (w ++ v) (2, phase q v) := by
  induction v using List.reverseRecOn with
  | nil => simpa [phase] using h
  | append_singleton v d ih =>
    rw [← List.append_assoc, stateVec_snoc, phase_snoc]
    have := step_ge d (stateVec (w ++ v)) (2, phase q v) (2, act d (phase q v)) x ih
    have e : edgeWt d (2, phase q v) (2, act d (phase q v)) = 1 := by
      by_cases hd : d = 0
      · subst hd; simp [edgeWt, act]
      · simp [edgeWt, act, hd]
    rw [e] at this
    simpa using this

/-- The window lower bound: an entry digit 1, a run of `r` zeros and an
exit digit 1, with the required phase at the accepting end, contribute
`2^r`. -/
lemma window_lower (u v : List ℕ) (r : ℕ)
    (h : phase (phase (phase 0 u) (List.replicate r 0)) v = 1) :
    2 ^ r ≤ wordValue (u ++ [1] ++ List.replicate r 0 ++ [1] ++ v) := by
  have h1 := enter_h u (phase 0 u) (a_layer u)
  have h2 := run_h (u ++ [1]) (phase 0 u) r h1
  have h3 := exit_h _ _ _ h2
  have h4 := run_b _ _ _ h3 v
  rw [h] at h4
  unfold wordValue
  omega

/-! ## Binary words: padded numerals and the splitting of a numeral -/

/-- The `t` low binary digits of `x`, most significant first. -/
def padN : ℕ → ℕ → List ℕ
  | 0, _ => []
  | t + 1, x => (if x.testBit t then 1 else 0) :: padN t x

lemma length_padN (t x : ℕ) : (padN t x).length = t := by
  induction t with
  | zero => rfl
  | succ t ih => simp [padN, ih]

lemma padN_add (A S x : ℕ) : padN (A + S) x = padN A (x / 2 ^ S) ++ padN S x := by
  induction A with
  | zero => simp [padN]
  | succ A ih =>
    rw [show A + 1 + S = (A + S) + 1 by omega, padN, ih, padN, List.cons_append,
      Nat.testBit_div_two_pow]

lemma padN_mod (t x : ℕ) : padN t (x % 2 ^ t) = padN t x := by
  induction t generalizing x with
  | zero => rfl
  | succ t ih =>
    have h1 : (x % 2 ^ (t + 1)).testBit t = x.testBit t := by
      rw [Nat.testBit_mod_two_pow]; simp
    have h2 : padN t (x % 2 ^ (t + 1)) = padN t x := by
      rw [← ih (x % 2 ^ (t + 1)), Nat.mod_mod_of_dvd _ (pow_dvd_pow 2 (Nat.le_succ t)), ih x]
    simp only [padN, h1, h2]

lemma length_digits_le (m k : ℕ) (h : m < 2 ^ k) : (Nat.digits 2 m).length ≤ k := by
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · simp
  · by_contra hc
    have h1 := Nat.base_pow_length_digits_le 2 m (by norm_num) hm.ne'
    have h2 : 2 ^ (k + 1) ≤ 2 ^ (Nat.digits 2 m).length := Nat.pow_le_pow_right (by norm_num) (by omega)
    rw [pow_succ] at h2
    omega

lemma padN_zero (t : ℕ) : padN t 0 = List.replicate t 0 := by
  induction t with
  | zero => rfl
  | succ t ih => simp [padN, ih, List.replicate_succ]

lemma padN_succ_snoc (S x : ℕ) : padN (S + 1) x = padN S (x / 2) ++ [x % 2] := by
  rw [padN_add]
  simp only [padN, pow_one]
  rcases Nat.mod_two_eq_zero_or_one x with h | h
  · simp [Nat.testBit_zero, h]
  · simp [Nat.testBit_zero, h]

/-- The padded numeral of a number below `2^S` is leading zeros followed by
its canonical numeral. -/
lemma padN_eq (S x : ℕ) (hx : x < 2 ^ S) :
    padN S x = List.replicate (S - (Nat.digits 2 x).length) 0 ++ bin x := by
  induction S generalizing x with
  | zero =>
    have : x = 0 := by simpa using hx
    subst this; simp [padN, bin]
  | succ S ih =>
    rw [padN_succ_snoc]
    have hx2 : x / 2 < 2 ^ S := by
      rw [Nat.div_lt_iff_lt_mul (by norm_num)]; rw [pow_succ] at hx; exact hx
    rw [ih (x / 2) hx2]
    rcases Nat.eq_zero_or_pos x with h0 | hpos
    · subst h0
      simp [bin, List.replicate_succ']
    · have hd : Nat.digits 2 x = (x % 2) :: Nat.digits 2 (x / 2) := Nat.digits_def' (by norm_num) hpos
      have hlen := length_digits_le (x / 2) S hx2
      have : S + 1 - ((Nat.digits 2 (x / 2)).length + 1) = S - (Nat.digits 2 (x / 2)).length := by
        omega
      simp only [bin, hd, List.length_cons, List.reverse_cons, this, List.append_assoc]

/-- The splitting of a numeral at a bit position. -/
lemma bin_split (S Z ρ : ℕ) (hZ : 0 < Z) (hρ : ρ < 2 ^ S) :
    bin (2 ^ S * Z + ρ) = bin Z ++ padN S ρ := by
  have hlen : (Nat.digits 2 ρ).length ≤ S := length_digits_le ρ S hρ
  have h := Nat.digits_append_zeroes_append_digits (b := 2) (k := S - (Nat.digits 2 ρ).length)
    (m := Z) (n := ρ) (by norm_num) hZ
  rw [show (Nat.digits 2 ρ).length + (S - (Nat.digits 2 ρ).length) = S by omega] at h
  rw [padN_eq S ρ hρ, bin, add_comm (2 ^ S * Z) ρ, ← h]
  simp [bin]

lemma noRun_padN (S x : ℕ) : NoRun S (padN S x) :=
  noRun_of_length_le (by rw [length_padN])

lemma noRun_bin (Z : ℕ) : NoRun (bin Z).length (bin Z) := noRun_of_length_le le_rfl

lemma testBit_false_of_padN (r w : ℕ) (h : padN r w = List.replicate r 0) :
    ∀ i < r, w.testBit i = false := by
  induction r with
  | zero => intro i hi; omega
  | succ r ih =>
    intro i hi
    simp only [padN, List.replicate_succ, List.cons.injEq] at h
    rcases Nat.lt_succ_iff_lt_or_eq.mp hi with h' | rfl
    · exact ih h.2 i h'
    · by_contra hc
      have hc' : w.testBit i = true := by simpa using hc
      simp [hc'] at h

lemma mod_eq_zero_of_padN (r w : ℕ) (h : padN r w = List.replicate r 0) : w % 2 ^ r = 0 := by
  apply Nat.eq_of_testBit_eq
  intro i
  rw [Nat.testBit_mod_two_pow]
  by_cases hi : i < r
  · simp [hi, testBit_false_of_padN r w h i hi]
  · simp [hi]

/-- A zero run of a padded numeral is a block of zero bits. -/
lemma zero_bits_of_infix (R y r : ℕ) (hr : List.replicate r 0 <:+: padN R y) :
    ∃ p, p + r ≤ R ∧ (y / 2 ^ p) % 2 ^ r = 0 := by
  obtain ⟨s, t, hst⟩ := hr
  have hlen := congrArg List.length hst
  simp only [List.length_append, List.length_replicate, length_padN] at hlen
  refine ⟨t.length, by omega, ?_⟩
  have e1 : s ++ List.replicate r 0 ++ t =
      (padN s.length (y / 2 ^ t.length / 2 ^ r) ++ padN r (y / 2 ^ t.length)) ++
        padN t.length y := by
    rw [hst, show R = (s.length + r) + t.length by omega,
      padN_add (s.length + r) t.length, padN_add s.length r]
  have e2 := List.append_inj e1 (by simp [length_padN])
  have e3 := List.append_inj e2.1 (by simp [length_padN])
  exact mod_eq_zero_of_padN r _ e3.2.symm

/-- The digits of `y` with `9^m y = -1 mod 2^R` have no zero run of length
`4 m + 1` (the periodic digits of `-1/9^m`). -/
lemma noRun_heavy (R y m : ℕ) (h : (9 ^ m * y + 1) % 2 ^ R = 0) : NoRun (4 * m) (padN R y) := by
  intro hi
  obtain ⟨p, hp, hz⟩ := zero_bits_of_infix R y (4 * m + 1) hi
  set y0 := y % 2 ^ p with hy0
  have hmod : y % 2 ^ (p + (4 * m + 1)) = y0 := by
    rw [pow_add, Nat.mod_mul, hz]; simp [hy0]
  have h1 : 2 ^ (p + (4 * m + 1)) ∣ 9 ^ m * y + 1 :=
    (pow_dvd_pow 2 hp).trans (Nat.dvd_of_mod_eq_zero h)
  have h5 : y0 < 2 ^ p := Nat.mod_lt _ (by positivity)
  have hmod' : y ≡ y0 [MOD 2 ^ (p + (4 * m + 1))] := by
    unfold Nat.ModEq
    rw [hmod]
    exact (Nat.mod_eq_of_lt (lt_of_lt_of_le h5 (Nat.pow_le_pow_right (by norm_num) (by omega)))).symm
  have h2 : (9 ^ m * y + 1) % 2 ^ (p + (4 * m + 1)) = (9 ^ m * y0 + 1) % 2 ^ (p + (4 * m + 1)) :=
    (hmod'.mul_left (9 ^ m)).add_right 1
  have h3 : 2 ^ (p + (4 * m + 1)) ∣ 9 ^ m * y0 + 1 :=
    Nat.dvd_of_mod_eq_zero (by rw [← h2]; exact Nat.mod_eq_zero_of_dvd h1)
  have h4 := Nat.le_of_dvd (by omega) h3
  have h6 : 9 ^ m * y0 + 1 ≤ 9 ^ m * (2 ^ p - 1) + 1 := by
    have : y0 ≤ 2 ^ p - 1 := by omega
    have := Nat.mul_le_mul_left (9 ^ m) this
    omega
  have h7 : (9 : ℕ) ^ m ≤ 16 ^ m := Nat.pow_le_pow_left (by norm_num) m
  have h8 : (16 : ℕ) ^ m = 2 ^ (4 * m) := by rw [pow_mul]; norm_num
  have h9 : 0 < 9 ^ m := by positivity
  have h11 : 9 ^ m * (2 ^ p - 1) + 1 ≤ 9 ^ m * 2 ^ p := by
    have : 1 ≤ 2 ^ p := Nat.one_le_two_pow
    obtain ⟨c, hc⟩ := Nat.exists_eq_add_of_le this
    rw [hc]
    simp only [Nat.add_sub_cancel_left]
    nlinarith
  have h12 : 9 ^ m * 2 ^ p ≤ 2 ^ (4 * m) * 2 ^ p := Nat.mul_le_mul_right _ (h7.trans h8.le)
  have h13 : 2 ^ (p + (4 * m + 1)) = 2 ^ (4 * m) * 2 ^ p * 2 := by
    rw [pow_add, pow_succ]; ring
  have h14 : 0 < 2 ^ (4 * m) * 2 ^ p := by positivity
  omega

/-! ## The guarded path `2^a m - 5` and the weak-pair obstruction (PA) -/

/-- The path point `2^a m - 5`. -/
def nn (a m : ℕ) : ℕ := 2 ^ a * m - 5

lemma T_block (X : ℕ) (hX : 1 ≤ X) :
    collatzT (8 * X - 5) = 12 * X - 7 ∧ collatzT (12 * X - 7) = 18 * X - 10 ∧
      collatzT (18 * X - 10) = 9 * X - 5 := by
  refine ⟨?_, ?_, ?_⟩ <;> unfold collatzT <;> split_ifs <;> omega

lemma iterate_three (n : ℕ) : collatzT^[3] n = collatzT (collatzT (collatzT n)) := by
  simp [Function.iterate_succ_apply']

lemma iter_block (X : ℕ) (hX : 1 ≤ X) :
    collatzT^[1] (8 * X - 5) = 12 * X - 7 ∧ collatzT^[2] (8 * X - 5) = 18 * X - 10 ∧
      collatzT^[3] (8 * X - 5) = 9 * X - 5 := by
  obtain ⟨h1, h2, h3⟩ := T_block X hX
  refine ⟨by simpa using h1, ?_, ?_⟩
  · simp [Function.iterate_succ_apply', h1, h2]
  · rw [iterate_three, h1, h2, h3]

lemma nn_succ3 (b m : ℕ) : nn (b + 3) m = 8 * (2 ^ b * m) - 5 := by
  unfold nn; rw [pow_add]; ring_nf

lemma nn_iter3 (b m : ℕ) (h : 1 ≤ 2 ^ b * m) : collatzT^[3] (nn (b + 3) m) = nn b (9 * m) := by
  rw [nn_succ3, (iter_block _ h).2.2]
  unfold nn
  ring_nf

/-- Along the path point `2^(b+3) m - 5` with `b ≥ 6` no iterate up to the
sixth is `7` modulo 8. -/
lemma iter_mod8 (b m : ℕ) (hb : 6 ≤ b) (hm : 1 ≤ m) :
    ∀ i ≤ 6, collatzT^[i] (nn (b + 3) m) % 8 ≠ 7 := by
  have hX : 1 ≤ 2 ^ b * m := Nat.mul_pos (by positivity) hm
  have h8 : (2 ^ b * m) % 8 = 0 := by
    have : 2 ^ b * m = 2 ^ (b - 3) * m * 8 := by
      rw [show b = (b - 3) + 3 by omega, pow_add]; simp; ring
    omega
  have hX2 : 1 ≤ 2 ^ (b - 3) * (9 * m) := Nat.mul_pos (by positivity) (by omega)
  have h82 : (2 ^ (b - 3) * (9 * m)) % 8 = 0 := by
    have : 2 ^ (b - 3) * (9 * m) = 2 ^ (b - 6) * (9 * m) * 8 := by
      rw [show b - 3 = (b - 6) + 3 by omega, pow_add]; ring
    omega
  obtain ⟨e1, e2, e3⟩ := iter_block _ hX
  have e4 : nn b (9 * m) = 8 * (2 ^ (b - 3) * (9 * m)) - 5 := by
    rw [show b = (b - 3) + 3 by omega, nn_succ3]; simp [show b - 3 + 3 - 3 = b - 3 by omega]
  have e3' : collatzT^[3] (8 * (2 ^ b * m) - 5) = 8 * (2 ^ (b - 3) * (9 * m)) - 5 := by
    rw [e3, ← e4]; unfold nn
    rw [show 9 * (2 ^ b * m) - 5 = 2 ^ b * (9 * m) - 5 by ring_nf]
  obtain ⟨f1, f2, f3⟩ := iter_block _ hX2
  rw [nn_succ3]
  intro i hi
  have key : ∀ j, collatzT^[j + 3] (8 * (2 ^ b * m) - 5) =
      collatzT^[j] (8 * (2 ^ (b - 3) * (9 * m)) - 5) := fun j => by
    rw [Function.iterate_add_apply, e3']
  have g4 : collatzT^[4] (8 * (2 ^ b * m) - 5) = 12 * (2 ^ (b - 3) * (9 * m)) - 7 := by
    have h := key 1; rw [f1] at h; simpa using h
  have g5 : collatzT^[5] (8 * (2 ^ b * m) - 5) = 18 * (2 ^ (b - 3) * (9 * m)) - 10 := by
    have h := key 2; rw [f2] at h; simpa using h
  have g6 : collatzT^[6] (8 * (2 ^ b * m) - 5) = 9 * (2 ^ (b - 3) * (9 * m)) - 5 := by
    have h := key 3; rw [f3] at h; simpa using h
  interval_cases i
  · simp only [Function.iterate_zero, id]; omega
  · rw [e1]; omega
  · rw [e2]; omega
  · rw [e3']; omega
  · rw [g4]; omega
  · rw [g5]; omega
  · rw [g6]; omega

lemma inOmega_iter (H b m : ℕ) (hb : 6 ≤ b) (hm3 : 3 ∣ m) (hm : 1 ≤ m) (hH : H ≤ 2 ^ b * m) :
    ∀ k ≤ 2, InOmega H (collatzT^[k] (nn (b + 3) m)) := by
  intro k hk
  have hX : 1 ≤ 2 ^ b * m := Nat.mul_pos (by positivity) hm
  have h3X : (2 ^ b * m) % 3 = 0 := Nat.mod_eq_zero_of_dvd (Dvd.dvd.mul_left hm3 _)
  obtain ⟨e1, e2, _⟩ := iter_block _ hX
  rw [nn_succ3]
  refine ⟨?_, ?_, ?_⟩
  · interval_cases k
    · simp only [Function.iterate_zero, id]; omega
    · rw [e1]; omega
    · rw [e2]; omega
  · interval_cases k
    · simp only [Function.iterate_zero, id]; omega
    · rw [e1]; omega
    · rw [e2]; omega
  · intro i hi
    rw [← Function.iterate_add_apply]
    have := iter_mod8 b m hb hm (i + k) (by omega)
    rwa [nn_succ3] at this

/-- The path points: `pt L t j = 2^(9 + 3 (L - j)) 9^j t - 5`. -/
def pt (L t j : ℕ) : ℕ := nn (9 + 3 * (L - j)) (9 ^ j * t)

lemma pt_succ3 (L t j : ℕ) (ht : 1 ≤ t) (hj : j < L) :
    collatzT^[3] (pt L t j) = pt L t (j + 1) := by
  have h1 : 9 + 3 * (L - j) = (9 + 3 * (L - (j + 1))) + 3 := by omega
  unfold pt
  rw [h1]
  have hm : 1 ≤ 2 ^ (9 + 3 * (L - (j + 1))) * (9 ^ j * t) :=
    Nat.mul_pos (by positivity) (Nat.mul_pos (by positivity) ht)
  rw [nn_iter3 _ _ hm]
  have : L - (j + 1 ) = L - (j + 1) := rfl
  congr 1
  ring

lemma pt_omega (H L t j : ℕ) (ht : H ≤ t) (ht1 : 1 ≤ t) (hj1 : 1 ≤ j) (_hjL : j ≤ L) :
    ∀ k ≤ 2, InOmega H (collatzT^[k] (pt L t j)) := by
  have h1 : 9 + 3 * (L - j) = (6 + 3 * (L - j)) + 3 := by omega
  unfold pt
  rw [h1]
  apply inOmega_iter H _ _ (by omega)
  · obtain ⟨c, hc⟩ : ∃ c, j = c + 1 := ⟨j - 1, by omega⟩
    rw [hc, pow_succ]
    exact Dvd.dvd.mul_right (Dvd.dvd.mul_left (by norm_num) _) _
  · exact Nat.mul_pos (by positivity) ht1
  · calc H ≤ t := ht
      _ ≤ 9 ^ j * t := Nat.le_mul_of_pos_left _ (by positivity)
      _ ≤ 2 ^ (6 + 3 * (L - j)) * (9 ^ j * t) := Nat.le_mul_of_pos_left _ (by positivity)

lemma chain_path (H L t : ℕ) (ht : H ≤ t) (ht1 : 1 ≤ t) (d : ℕ) :
    ∀ j, 1 ≤ j → j + d ≤ L →
      collatzT^[3 * d] (pt L t j) = pt L t (j + d) ∧
        ∀ i ≤ 3 * d, InOmega H (collatzT^[i] (pt L t j)) := by
  induction d with
  | zero =>
    intro j hj1 hjL
    refine ⟨by simp, fun i hi => ?_⟩
    have : i = 0 := by omega
    subst this
    exact pt_omega H L t j ht ht1 hj1 (by omega) 0 (by omega)
  | succ d ih =>
    intro j hj1 hjL
    obtain ⟨ih1, ih2⟩ := ih (j + 1) (by omega) (by omega)
    have e3 := pt_succ3 L t j ht1 (by omega)
    refine ⟨?_, fun i hi => ?_⟩
    · rw [show 3 * (d + 1) = 3 * d + 3 by ring, Function.iterate_add_apply, e3, ih1]
      congr 1; ring
    · by_cases hi2 : i ≤ 2
      · exact pt_omega H L t j ht ht1 hj1 (by omega) i hi2
      · obtain ⟨i', rfl⟩ : ∃ i', i = i' + 3 := ⟨i - 3, by omega⟩
        rw [Function.iterate_add_apply, e3]
        exact ih2 i' (by omega)

theorem lexWeak_segment {α β : Type} [LinearOrder α] [LinearOrder β] (H : ℕ) (U : ℕ → α)
    (Y : ℕ → β) (hw : LexWeakOnGuardedSteps H U Y) (n : ℕ) :
    ∀ ell, (∀ i ≤ ell, InOmega H (collatzT^[i] n)) →
      toLex (U (collatzT^[ell] n), Y (collatzT^[ell] n)) ≤ toLex (U n, Y n) := by
  intro ell
  induction ell with
  | zero => intro _; exact le_rfl
  | succ k ih =>
    intro h
    have h1 := hw (collatzT^[k] n) (h k (by omega))
      (by have := h (k + 1) le_rfl; rwa [Function.iterate_succ_apply'] at this)
    rw [Function.iterate_succ_apply']
    exact h1.trans (ih fun i hi => h i (by omega))

/-- (PA): a finite-range upper coordinate admits no guarded chain longer than
its range along which the lower coordinate strictly increases. -/
theorem no_lexWeak_of_chain {α β : Type} [LinearOrder α] [LinearOrder β] (H : ℕ) (U : ℕ → α)
    (Y : ℕ → β) (hU : (Set.range U).Finite) (c : ℕ) (hc : hU.toFinset.card ≤ c)
    (n ell : ℕ → ℕ)
    (hseg : ∀ j < c, collatzT^[ell j] (n j) = n (j + 1) ∧
        ∀ i ≤ ell j, InOmega H (collatzT^[i] (n j)))
    (hY : ∀ j < c, Y (n j) < Y (n (j + 1))) :
    ¬ LexWeakOnGuardedSteps H U Y := by
  intro hw
  have hdrop : ∀ j < c, U (n (j + 1)) < U (n j) := by
    intro j hj
    have h := lexWeak_segment H U Y hw (n j) (ell j) (hseg j hj).2
    rw [(hseg j hj).1, Prod.Lex.toLex_le_toLex] at h
    rcases h with h | ⟨_, h⟩
    · exact h
    · exact absurd (hY j hj) (not_lt.mpr h)
  have hanti : ∀ i j, i < j → j ≤ c → U (n j) < U (n i) := by
    intro i j hij hjL
    induction j with
    | zero => omega
    | succ j ih =>
      rcases Nat.lt_succ_iff_lt_or_eq.mp hij with h | h
      · exact (hdrop j (by omega)).trans (ih h (by omega))
      · rw [h]; exact hdrop j (by omega)
  have hinj : Set.InjOn (fun j => U (n j)) (Finset.range (c + 1)) := by
    intro i hi j hj hij
    simp only [Finset.coe_range, Set.mem_Iio] at hi hj
    by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with h | h
    · exact (hanti i j h (by omega)).ne hij.symm
    · exact (hanti j i h (by omega)).ne hij
  have hsub : (Finset.range (c + 1)).image (fun j => U (n j)) ⊆ hU.toFinset := by
    intro x hx
    obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hx
    exact hU.mem_toFinset.mpr ⟨n j, rfl⟩
  have := Finset.card_le_card hsub
  rw [Finset.card_image_of_injOn hinj, Finset.card_range] at this
  omega

/-! ## The construction: parameters, stages and the common carry -/

/-- The parameters of the construction: the number `L` of stages (and of
endpoints), the buffer width `ℓ` and the heavy-length scale `N`. -/
structure Par where
  L : ℕ
  ℓ : ℕ
  N : ℕ

namespace Par

variable (P : Par)

/-- The heavy length of stage `i`. -/
def R (i : ℕ) : ℕ := P.N * 3 ^ i

/-- The start position of stage `i` in the binary expansion of `t`. -/
def st : ℕ → ℕ
  | 0 => 1
  | i + 1 => st i + 2 * P.ℓ + P.R i

/-- The exponent of the common carry target `9^dd` of stage `i`. -/
def dd (i : ℕ) : ℕ := P.L - (i + 1)

/-- The common carry entering stage `i`. -/
def cin (i : ℕ) : ℕ := if i = 0 then (9 ^ P.L - 1) / 2 else 9 ^ (P.L - i)

/-- The lower buffer input of stage `i`. -/
def lam (i : ℕ) : ℕ := (2 ^ P.ℓ * 9 ^ P.dd i + (9 ^ P.L - 1) - P.cin i) / 9 ^ P.L

/-- The heavy block input of stage `i`. -/
def hh (i : ℕ) : ℕ := (2 ^ P.R i - 1) / 9 ^ (i + 1)

/-- Half the least even upper-buffer input of stage `i`. -/
def mup (i : ℕ) : ℕ := (2 ^ P.ℓ - 1 + 2 * 9 ^ (i + 1) - 1) / (2 * 9 ^ (i + 1))

/-- The upper buffer input of stage `i` for the sample `ω`. -/
def mu (ω : ℕ → ℕ) (i : ℕ) : ℕ := 2 * P.mup i + 2 * ω i

/-- The value of stage `i`: lower buffer, heavy block and upper buffer. -/
def blk (ω : ℕ → ℕ) (i : ℕ) : ℕ :=
  P.lam i + 2 ^ P.ℓ * P.hh i + 2 ^ (P.ℓ + P.R i) * P.mu ω i

/-- The value of `t` below the stage `m`. -/
def tpre (ω : ℕ → ℕ) (m : ℕ) : ℕ :=
  1 + ∑ i ∈ Finset.range m, 2 ^ P.st i * P.blk ω i

/-- The number `t` of the sample `ω`: the stages with a leading bit 1. -/
def tt (ω : ℕ → ℕ) : ℕ := P.tpre ω P.L + 2 ^ P.st P.L

/-- The side conditions on the parameters. -/
structure Good (K : ℕ) : Prop where
  hL : 1 ≤ P.L
  hK : 1 ≤ K
  h6 : 6 ∣ P.ℓ
  hℓ : 2 * 9 ^ P.L * K ≤ 2 ^ P.ℓ
  hN : 2 * 3 ^ P.L ∣ P.N
  hN1 : 1 ≤ P.N

/-- The samples: the stage coordinates are below `K`. -/
def Valid (K : ℕ) (ω : ℕ → ℕ) : Prop := ∀ i < P.L, ω i < K

variable {P} {K : ℕ}

lemma st_succ (i : ℕ) : P.st (i + 1) = P.st i + 2 * P.ℓ + P.R i := rfl

lemma st_mono {i j : ℕ} (h : i ≤ j) : P.st i ≤ P.st j := by
  induction j, h using Nat.le_induction with
  | base => exact le_rfl
  | succ j _ ih => rw [st_succ]; omega

lemma one_le_st (i : ℕ) : 1 ≤ P.st i := by
  have := st_mono (P := P) (Nat.zero_le i)
  simp only [st] at this; omega

lemma two_pow_ℓ_ge (hP : P.Good K) : 18 ≤ 2 ^ P.ℓ := by
  have h2 : 9 ≤ 9 ^ P.L := by
    calc 9 = 9 ^ 1 := by norm_num
      _ ≤ 9 ^ P.L := Nat.pow_le_pow_right (by norm_num) hP.hL
  have h3 := hP.hℓ
  have h4 : 1 ≤ K := hP.hK
  nlinarith

lemma Q_le (hP : P.Good K) : 9 ^ P.L ≤ 2 ^ P.ℓ := by
  have h4 : 1 ≤ K := hP.hK
  have h3 := hP.hℓ
  nlinarith [Nat.one_le_pow P.L 9 (by norm_num)]

lemma heavy_div (hP : P.Good K) {i : ℕ} (hi : i < P.L) : 9 ^ (i + 1) ∣ 2 ^ P.R i - 1 := by
  have hcop : Nat.Coprime 2 (9 ^ (i + 1)) := by
    apply Nat.Coprime.pow_right; norm_num
  have h1 := Nat.ModEq.pow_totient hcop
  have h2 : (9 ^ (i + 1)).totient = 3 ^ (2 * i + 1) * 2 := by
    rw [show (9 : ℕ) ^ (i + 1) = 3 ^ (2 * i + 2) by
      rw [show (9 : ℕ) = 3 ^ 2 by norm_num, ← pow_mul]; ring_nf]
    rw [Nat.totient_prime_pow (by norm_num) (by omega)]
    norm_num
  obtain ⟨c, hc⟩ := hP.hN
  obtain ⟨j, hj⟩ : ∃ j, P.L = i + 1 + j := ⟨P.L - i - 1, by omega⟩
  have hR : P.R i = (3 ^ (2 * i + 1) * 2) * (3 ^ j * c) := by
    unfold R; rw [hc, hj]; ring
  have h3 : 2 ^ P.R i ≡ 1 [MOD 9 ^ (i + 1)] := by
    rw [hR, pow_mul, ← h2]
    simpa using h1.pow (3 ^ j * c)
  exact (Nat.modEq_iff_dvd' (Nat.one_le_two_pow)).mp h3.symm

lemma hh_mul (hP : P.Good K) {i : ℕ} (hi : i < P.L) : 9 ^ (i + 1) * P.hh i = 2 ^ P.R i - 1 :=
  Nat.mul_div_cancel' (heavy_div hP hi)

lemma carry_add (Q t s ℓ' v : ℕ) :
    Q * (t + 2 ^ s * v) / 2 ^ (s + ℓ') = (Q * t / 2 ^ s + Q * v) / 2 ^ ℓ' := by
  have h : Q * (t + 2 ^ s * v) = Q * t + 2 ^ s * (Q * v) := by ring
  rw [h, pow_add, ← Nat.div_div_eq_div_mul, Nat.add_mul_div_left _ _ (by positivity)]

lemma carry_common (L e t s : ℕ) (he : e ≤ L) :
    9 ^ e * t / 2 ^ s = (9 ^ L * t / 2 ^ s) / 9 ^ (L - e) := by
  rw [Nat.div_div_eq_div_mul]
  have h1 : 9 ^ L * t = 9 ^ (L - e) * (9 ^ e * t) := by
    rw [← mul_assoc, ← pow_add]; congr 2; omega
  rw [h1, mul_comm (2 ^ s), Nat.mul_div_mul_left _ _ (by positivity)]

lemma slice_decomp (e t s ℓ' v r : ℕ) :
    9 ^ e * (t + 2 ^ s * (v + 2 ^ ℓ' * r)) / 2 ^ s % 2 ^ ℓ' = (9 ^ e * t / 2 ^ s + 9 ^ e * v) % 2 ^ ℓ' := by
  have h : 9 ^ e * (t + 2 ^ s * (v + 2 ^ ℓ' * r)) = 9 ^ e * t + 2 ^ s * (9 ^ e * v + 2 ^ ℓ' * (9 ^ e * r)) := by
    ring
  rw [h, Nat.add_mul_div_left _ _ (by positivity), ← add_assoc, Nat.add_mul_mod_self_left]

lemma pow_dd {i : ℕ} (hi : i < P.L) : 9 ^ P.L = 9 ^ P.dd i * 9 ^ (i + 1) := by
  rw [← pow_add]; congr 1; unfold dd; omega

lemma lam_bounds (hP : P.Good K) {i : ℕ} (hi : i < P.L) :
    2 ^ P.ℓ * 9 ^ P.dd i ≤ P.cin i + 9 ^ P.L * P.lam i ∧
      P.cin i + 9 ^ P.L * P.lam i < 2 ^ P.ℓ * (9 ^ P.dd i + 1) := by
  have hQ := Q_le hP
  have hpd := pow_dd (P := P) hi
  have h2 := two_pow_ℓ_ge hP
  have hD : 1 ≤ 9 ^ P.dd i := Nat.one_le_pow _ _ (by norm_num)
  have hB : 9 ≤ 9 ^ (i + 1) := by
    calc 9 = 9 ^ 1 := by norm_num
      _ ≤ 9 ^ (i + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hcin : P.cin i ≤ 2 ^ P.ℓ * 9 ^ P.dd i := by
    unfold cin
    split_ifs with h0
    · subst h0
      have : 9 ^ P.L = 9 ^ P.dd 0 * 9 := by rw [hpd]; norm_num
      have : (9 ^ P.L - 1) / 2 ≤ 9 ^ P.dd 0 * 9 := by omega
      nlinarith
    · have : 9 ^ (P.L - i) = 9 ^ P.dd i * 9 := by
        rw [← pow_succ]; congr 1; unfold dd; omega
      rw [this]; nlinarith
  have hpos : 0 < 9 ^ P.L := by positivity
  have h1 := Nat.div_add_mod (2 ^ P.ℓ * 9 ^ P.dd i + (9 ^ P.L - 1) - P.cin i) (9 ^ P.L)
  have h3 := Nat.mod_lt (2 ^ P.ℓ * 9 ^ P.dd i + (9 ^ P.L - 1) - P.cin i) hpos
  have hlam : P.lam i = (2 ^ P.ℓ * 9 ^ P.dd i + (9 ^ P.L - 1) - P.cin i) / 9 ^ P.L := rfl
  rw [← hlam] at h1
  constructor
  · omega
  · have : 2 ^ P.ℓ * (9 ^ P.dd i + 1) = 2 ^ P.ℓ * 9 ^ P.dd i + 2 ^ P.ℓ := by ring
    omega

lemma mup_bounds (_hP : P.Good K) (i : ℕ) :
    2 ^ P.ℓ - 1 ≤ 2 * 9 ^ (i + 1) * P.mup i ∧
      2 * 9 ^ (i + 1) * P.mup i ≤ 2 ^ P.ℓ - 1 + 2 * 9 ^ (i + 1) - 1 := by
  have hpos : 0 < 2 * 9 ^ (i + 1) := by positivity
  have h1 := Nat.div_add_mod (2 ^ P.ℓ - 1 + 2 * 9 ^ (i + 1) - 1) (2 * 9 ^ (i + 1))
  have h3 := Nat.mod_lt (2 ^ P.ℓ - 1 + 2 * 9 ^ (i + 1) - 1) hpos
  have hm : P.mup i = (2 ^ P.ℓ - 1 + 2 * 9 ^ (i + 1) - 1) / (2 * 9 ^ (i + 1)) := rfl
  rw [← hm] at h1
  have := Nat.one_le_two_pow (n := P.ℓ)
  constructor <;> omega

lemma upper_arith (D B m k K T : ℕ) (hm1 : T ≤ 2 * B * m + 1) (hm2 : 2 * B * m + 2 ≤ T + 2 * B)
    (hk : k + 1 ≤ K) (hQ : 2 * D * B * K ≤ T) (hD : 1 ≤ D) :
    T * D ≤ D * (1 + B * (2 * m + 2 * k)) ∧ D * (1 + B * (2 * m + 2 * k)) < (D + 1) * T := by
  constructor
  · have : T ≤ 1 + B * (2 * m + 2 * k) := by nlinarith
    nlinarith
  · have h1 : D * (2 * B * m + 2) ≤ D * (T + 2 * B) := Nat.mul_le_mul_left _ hm2
    have h2 : D * (2 * B * (k + 1)) ≤ D * (2 * B * K) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hk)
    nlinarith

lemma upper_carry (hP : P.Good K) {i : ℕ} (hi : i < P.L) {k : ℕ} (hk : k < K) :
    (9 ^ P.dd i + 9 ^ P.L * (2 * P.mup i + 2 * k)) / 2 ^ P.ℓ = 9 ^ P.dd i := by
  obtain ⟨hm1, hm2⟩ := mup_bounds hP i
  have hpd := pow_dd (P := P) hi
  have hQ2 := hP.hℓ
  have hD : 1 ≤ 9 ^ P.dd i := Nat.one_le_pow _ _ (by norm_num)
  have hpos := Nat.one_le_two_pow (n := P.ℓ)
  have hB : 1 ≤ 9 ^ i := Nat.one_le_pow _ _ (by norm_num)
  have hY : 9 ^ P.dd i + 9 ^ P.L * (2 * P.mup i + 2 * k) =
      9 ^ P.dd i * (1 + 9 ^ (i + 1) * (2 * P.mup i + 2 * k)) := by rw [hpd]; ring
  have hQ3 : 2 * 9 ^ P.dd i * 9 ^ (i + 1) * K ≤ 2 ^ P.ℓ := by
    have : 2 * 9 ^ P.dd i * 9 ^ (i + 1) * K = 2 * 9 ^ P.L * K := by rw [hpd]; ring
    rw [this]; exact hQ2
  obtain ⟨h1, h2⟩ := upper_arith (9 ^ P.dd i) (9 ^ (i + 1)) (P.mup i) k K (2 ^ P.ℓ)
    (by omega) (by omega) (Nat.succ_le_of_lt hk) hQ3 hD
  apply Nat.div_eq_of_lt_le
  · rw [hY]; rw [mul_comm]; exact h1
  · rw [hY]; exact h2

lemma lower_carry (hP : P.Good K) {i : ℕ} (hi : i < P.L) :
    (P.cin i + 9 ^ P.L * P.lam i) / 2 ^ P.ℓ = 9 ^ P.dd i := by
  obtain ⟨h1, h2⟩ := lam_bounds hP hi
  apply Nat.div_eq_of_lt_le
  · rw [mul_comm]; exact h1
  · rw [mul_comm (9 ^ P.dd i + 1)]; exact h2

lemma heavy_carry (hP : P.Good K) {i : ℕ} (hi : i < P.L) :
    (9 ^ P.dd i + 9 ^ P.L * P.hh i) / 2 ^ P.R i = 9 ^ P.dd i := by
  have h := hh_mul hP hi
  have hpd := pow_dd (P := P) hi
  have h1 : 1 ≤ 2 ^ P.R i := Nat.one_le_two_pow
  have : 9 ^ P.dd i + 9 ^ P.L * P.hh i = 9 ^ P.dd i * 2 ^ P.R i := by
    rw [hpd, mul_assoc, h]
    have h3 : 9 ^ P.dd i + 9 ^ P.dd i * (2 ^ P.R i - 1) = 9 ^ P.dd i * 2 ^ P.R i := by
      obtain ⟨c, hc⟩ : ∃ c, 2 ^ P.R i = c + 1 := ⟨2 ^ P.R i - 1, by omega⟩
      rw [hc, Nat.add_sub_cancel]; ring
    exact h3
  rw [this, Nat.mul_div_cancel _ (by positivity)]

lemma tpre_succ (ω : ℕ → ℕ) (i : ℕ) :
    P.tpre ω (i + 1) = P.tpre ω i + 2 ^ P.st i * P.blk ω i := by
  unfold tpre
  rw [Finset.sum_range_succ]; ring

/-- The common carry after each of the three blocks of stage `i`. -/
lemma stage_carry (hP : P.Good K) (ω : ℕ → ℕ) {i : ℕ} (hi : i < P.L) (hk : ω i < K)
    (h0 : 9 ^ P.L * P.tpre ω i / 2 ^ P.st i = P.cin i) :
    9 ^ P.L * (P.tpre ω i + 2 ^ P.st i * P.lam i) / 2 ^ (P.st i + P.ℓ) = 9 ^ P.dd i ∧
    9 ^ P.L * (P.tpre ω i + 2 ^ P.st i * P.lam i + 2 ^ (P.st i + P.ℓ) * P.hh i) /
        2 ^ (P.st i + P.ℓ + P.R i) = 9 ^ P.dd i ∧
    9 ^ P.L * P.tpre ω (i + 1) / 2 ^ P.st (i + 1) = 9 ^ P.dd i := by
  have c1 : 9 ^ P.L * (P.tpre ω i + 2 ^ P.st i * P.lam i) / 2 ^ (P.st i + P.ℓ) = 9 ^ P.dd i := by
    rw [carry_add, h0]; exact lower_carry hP hi
  have c2 : 9 ^ P.L * (P.tpre ω i + 2 ^ P.st i * P.lam i + 2 ^ (P.st i + P.ℓ) * P.hh i) /
      2 ^ (P.st i + P.ℓ + P.R i) = 9 ^ P.dd i := by
    rw [carry_add, c1]; exact heavy_carry hP hi
  refine ⟨c1, c2, ?_⟩
  have e : P.tpre ω (i + 1) = P.tpre ω i + 2 ^ P.st i * P.lam i + 2 ^ (P.st i + P.ℓ) * P.hh i +
      2 ^ (P.st i + P.ℓ + P.R i) * P.mu ω i := by
    rw [tpre_succ]; unfold blk; ring
  rw [e, st_succ, show P.st i + 2 * P.ℓ + P.R i = P.st i + P.ℓ + P.R i + P.ℓ by ring, carry_add, c2]
  exact upper_carry hP hi hk

lemma cin_succ (i : ℕ) : P.cin (i + 1) = 9 ^ P.dd i := by
  simp [cin, dd]

lemma carry_zero (ω : ℕ → ℕ) : 9 ^ P.L * P.tpre ω 0 / 2 ^ P.st 0 = P.cin 0 := by
  simp only [tpre, st, cin, Finset.range_zero, Finset.sum_empty, add_zero, mul_one, ite_true,
    pow_one]
  obtain ⟨c, hc⟩ : Odd (9 ^ P.L) := Odd.pow (by decide)
  rw [hc]
  omega

lemma carry_all (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) :
    ∀ m ≤ P.L, 9 ^ P.L * P.tpre ω m / 2 ^ P.st m = P.cin m := by
  intro m
  induction m with
  | zero => intro _; exact carry_zero ω
  | succ m ih =>
    intro hm
    have := (stage_carry hP ω (by omega) (hω m (by omega)) (ih (by omega))).2.2
    rw [this, cin_succ]

end Par

namespace Par

variable {P : Par} {K : ℕ}

/-! ## Size bounds for the stage values and the number `t` -/

lemma lam_lt (hP : P.Good K) {i : ℕ} (hi : i < P.L) : P.lam i < 2 ^ P.ℓ := by
  obtain ⟨_, h2⟩ := lam_bounds hP hi
  have hpd := pow_dd (P := P) hi
  have hD : 1 ≤ 9 ^ P.dd i := Nat.one_le_pow _ _ (by norm_num)
  have hB : 9 ≤ 9 ^ (i + 1) := by
    calc 9 = 9 ^ 1 := by norm_num
      _ ≤ 9 ^ (i + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
  by_contra hc
  rw [not_lt] at hc
  have h3 : 9 ^ P.L * 2 ^ P.ℓ ≤ 9 ^ P.L * P.lam i := Nat.mul_le_mul_left _ hc
  have h4 : 9 * 9 ^ P.dd i ≤ 9 ^ P.L := by rw [hpd]; nlinarith
  have h5 : 9 * 9 ^ P.dd i * 2 ^ P.ℓ ≤ 9 ^ P.L * 2 ^ P.ℓ := Nat.mul_le_mul_right _ h4
  nlinarith [Nat.one_le_two_pow (n := P.ℓ)]

lemma mu_lt (hP : P.Good K) {i : ℕ} (hi : i < P.L) {k : ℕ} (hk : k < K) :
    2 * P.mup i + 2 * k < 2 ^ P.ℓ := by
  obtain ⟨hm1, hm2⟩ := mup_bounds hP i
  have hpd := pow_dd (P := P) hi
  have hQ2 := hP.hℓ
  have hD : 1 ≤ 9 ^ P.dd i := Nat.one_le_pow _ _ (by norm_num)
  have hB : 9 ≤ 9 ^ (i + 1) := by
    calc 9 = 9 ^ 1 := by norm_num
      _ ≤ 9 ^ (i + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hk1 : 2 * 9 ^ (i + 1) * (k + 1) ≤ 2 * 9 ^ (i + 1) * K :=
    Nat.mul_le_mul_left _ (Nat.succ_le_of_lt hk)
  have hk2 : 2 * 9 ^ (i + 1) * (k + 1) = 2 * 9 ^ (i + 1) * k + 2 * 9 ^ (i + 1) := by ring
  have hpos := Nat.one_le_two_pow (n := P.ℓ)
  have hB1 : 1 ≤ 9 ^ i := Nat.one_le_pow _ _ (by norm_num)
  have hQ3 : 2 * 9 ^ (i + 1) * K ≤ 2 ^ P.ℓ := by
    have : 2 * 9 ^ P.dd i * 9 ^ (i + 1) * K = 2 * 9 ^ P.L * K := by rw [hpd]; ring
    have h2 : 2 * 9 ^ (i + 1) * K ≤ 2 * 9 ^ P.dd i * 9 ^ (i + 1) * K := by
      have := Nat.mul_le_mul_right (9 ^ (i + 1) * K) (show 1 ≤ 9 ^ P.dd i from hD)
      nlinarith
    omega
  have hz : 9 ^ (i + 1) * (2 * P.mup i + 2 * k) =
      2 * 9 ^ (i + 1) * P.mup i + 2 * 9 ^ (i + 1) * k := by ring
  by_contra hc
  rw [not_lt] at hc
  have h3 : 9 ^ (i + 1) * 2 ^ P.ℓ ≤ 9 ^ (i + 1) * (2 * P.mup i + 2 * k) := Nat.mul_le_mul_left _ hc
  have h4 : 9 * 2 ^ P.ℓ ≤ 9 ^ (i + 1) * 2 ^ P.ℓ := Nat.mul_le_mul_right _ hB
  omega

lemma hh_lt (hP : P.Good K) {i : ℕ} (hi : i < P.L) : P.hh i < 2 ^ P.R i := by
  have h := hh_mul hP hi
  have hB : 1 ≤ 9 ^ (i + 1) := Nat.one_le_pow _ _ (by norm_num)
  have h1 : P.hh i ≤ 9 ^ (i + 1) * P.hh i := Nat.le_mul_of_pos_left _ (by omega)
  have h2 : 1 ≤ 2 ^ P.R i := Nat.one_le_two_pow
  omega

lemma blk_lt (hP : P.Good K) {ω : ℕ → ℕ} {i : ℕ} (hi : i < P.L) (hk : ω i < K) :
    P.blk ω i < 2 ^ (2 * P.ℓ + P.R i) := by
  have h1 := lam_lt hP hi
  have h2 := hh_lt hP hi
  have h3 := mu_lt hP hi hk
  unfold blk mu
  set A := 2 ^ P.ℓ
  set B := 2 ^ P.R i
  have e1 : 2 ^ (2 * P.ℓ + P.R i) = A * A * B := by
    rw [show 2 * P.ℓ + P.R i = P.ℓ + P.ℓ + P.R i by ring, pow_add, pow_add]
  have e2 : 2 ^ (P.ℓ + P.R i) = A * B := by rw [pow_add]
  rw [e1, e2]
  have h4 : A * (P.hh i + 1) ≤ A * B := Nat.mul_le_mul_left _ (Nat.succ_le_of_lt h2)
  have h5 : A * B * (2 * P.mup i + 2 * ω i + 1) ≤ A * B * A :=
    Nat.mul_le_mul_left _ (Nat.succ_le_of_lt h3)
  nlinarith

lemma tpre_lt (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) :
    ∀ m ≤ P.L, P.tpre ω m < 2 ^ P.st m := by
  intro m
  induction m with
  | zero => intro _; simp [tpre, st]
  | succ m ih =>
    intro hm
    have h1 := ih (by omega)
    have h2 := blk_lt hP (ω := ω) (by omega : m < P.L) (hω m (by omega))
    rw [tpre_succ, st_succ, show P.st m + 2 * P.ℓ + P.R m = P.st m + (2 * P.ℓ + P.R m) by ring,
      pow_add]
    have h3 : 2 ^ P.st m * P.blk ω m + 2 ^ P.st m ≤ 2 ^ P.st m * 2 ^ (2 * P.ℓ + P.R m) := by
      have := Nat.mul_le_mul_left (2 ^ P.st m) (Nat.succ_le_of_lt h2)
      nlinarith
    omega

lemma tpre_odd (ω : ℕ → ℕ) : ∀ m, P.tpre ω m % 2 = 1 := by
  intro m
  induction m with
  | zero => simp [tpre]
  | succ m ih =>
    rw [tpre_succ]
    have : 2 ∣ 2 ^ P.st m * P.blk ω m := by
      apply Dvd.dvd.mul_right
      have := one_le_st (P := P) m
      exact dvd_pow_self 2 (by omega)
    omega

lemma tpre_split (ω : ℕ → ℕ) {m n : ℕ} (h : m ≤ n) :
    ∃ B, P.tpre ω n = P.tpre ω m + 2 ^ P.st m * B := by
  induction n, h using Nat.le_induction with
  | base => exact ⟨0, by simp⟩
  | succ n hn ih =>
    obtain ⟨B, hB⟩ := ih
    refine ⟨B + 2 ^ (P.st n - P.st m) * P.blk ω n, ?_⟩
    rw [tpre_succ, hB]
    have : 2 ^ P.st n = 2 ^ P.st m * 2 ^ (P.st n - P.st m) := by
      rw [← pow_add]; congr 1; have := st_mono (P := P) hn; omega
    rw [this]; ring

lemma tt_split (ω : ℕ → ℕ) {m : ℕ} (h : m ≤ P.L) :
    ∃ B, P.tt ω = P.tpre ω m + 2 ^ P.st m * B := by
  obtain ⟨B, hB⟩ := tpre_split ω h
  refine ⟨B + 2 ^ (P.st P.L - P.st m), ?_⟩
  unfold tt
  rw [hB]
  have : 2 ^ P.st P.L = 2 ^ P.st m * 2 ^ (P.st P.L - P.st m) := by
    rw [← pow_add]; congr 1; have := st_mono (P := P) h; omega
  rw [this]; ring

lemma tt_odd (ω : ℕ → ℕ) : P.tt ω % 2 = 1 := by
  unfold tt
  have h1 := tpre_odd (P := P) ω P.L
  have : 2 ∣ 2 ^ P.st P.L := dvd_pow_self 2 (by have := one_le_st (P := P) P.L; omega)
  omega

lemma tt_lt (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) :
    2 ^ P.st P.L ≤ P.tt ω ∧ P.tt ω < 2 * 2 ^ P.st P.L := by
  have := tpre_lt hP hω P.L le_rfl
  unfold tt
  constructor <;> omega

end Par

lemma noRun_mono {a b : ℕ} {w : List ℕ} (h : NoRun a w) (hab : a ≤ b) : NoRun b w := by
  intro hi
  exact h ((rep_infix (by omega : a + 1 ≤ b + 1)).trans hi)

lemma sub_one_div (θ s : ℕ) (hθ : θ % 2 = 1) (hs : 1 ≤ s) : (θ - 1) / 2 ^ s = θ / 2 ^ s := by
  obtain ⟨s', rfl⟩ : ∃ s', s = s' + 1 := ⟨s - 1, by omega⟩
  obtain ⟨k, rfl⟩ : ∃ k, θ = 2 * k + 1 := ⟨θ / 2, by omega⟩
  rw [pow_succ', ← Nat.div_div_eq_div_mul, ← Nat.div_div_eq_div_mul]
  congr 1
  omega

lemma padN_stage (ℓ R z : ℕ) :
    padN (2 * ℓ + R) z = padN ℓ (z / 2 ^ ℓ / 2 ^ R) ++ (padN R (z / 2 ^ ℓ) ++ padN ℓ z) := by
  rw [show 2 * ℓ + R = (ℓ + R) + ℓ by ring, padN_add, padN_add, List.append_assoc]

namespace Par

variable {P : Par} {K : ℕ}

lemma tt_stage (ω : ℕ → ℕ) {m : ℕ} (hm : m < P.L) :
    ∃ B, P.tt ω = P.tpre ω m + 2 ^ P.st m * (P.blk ω m + 2 ^ (2 * P.ℓ + P.R m) * B) := by
  obtain ⟨B, hB⟩ := tt_split (P := P) ω (show m + 1 ≤ P.L by omega)
  refine ⟨B, ?_⟩
  rw [hB, tpre_succ, st_succ, pow_add]; ring

/-- The slice of `9^e t` at the heavy block of stage `m`. -/
lemma heavy_slice (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {e : ℕ} (he : e ≤ P.L)
    {m : ℕ} (hm : m < P.L) :
    9 ^ e * P.tt ω / 2 ^ (P.st m + P.ℓ) % 2 ^ P.R m =
      (9 ^ P.dd m / 9 ^ (P.L - e) + 9 ^ e * P.hh m) % 2 ^ P.R m := by
  obtain ⟨B, hB⟩ := tt_stage ω hm
  obtain ⟨c1, _, _⟩ := stage_carry hP ω hm (hω m hm) (carry_all hP hω m hm.le)
  have e1 : P.tt ω = (P.tpre ω m + 2 ^ P.st m * P.lam m) +
      2 ^ (P.st m + P.ℓ) * (P.hh m + 2 ^ P.R m * (P.mu ω m + 2 ^ P.ℓ * B)) := by
    rw [hB]; unfold blk; ring
  rw [e1, slice_decomp, carry_common P.L e _ _ he, c1]

lemma heavy_slice_zero (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {e : ℕ} (he : e ≤ P.L)
    {m : ℕ} (hm : m < P.L) (hme : m + 1 ≤ e) :
    9 ^ e * P.tt ω / 2 ^ (P.st m + P.ℓ) % 2 ^ P.R m = 0 := by
  rw [heavy_slice hP hω he hm]
  have h1 : 9 ^ P.dd m / 9 ^ (P.L - e) = 9 ^ (e - m - 1) := by
    rw [Nat.pow_div (by unfold dd; omega) (by norm_num)]
    congr 1; unfold dd; omega
  have h2 : 9 ^ e = 9 ^ (e - m - 1) * 9 ^ (m + 1) := by
    rw [← pow_add]; congr 1; omega
  have h3 := hh_mul hP hm
  have h4 : 1 ≤ 2 ^ P.R m := Nat.one_le_two_pow
  rw [h1, h2]
  have h5 : 9 ^ (e - m - 1) + 9 ^ (e - m - 1) * 9 ^ (m + 1) * P.hh m =
      9 ^ (e - m - 1) * 2 ^ P.R m := by
    calc _ = 9 ^ (e - m - 1) * (1 + 9 ^ (m + 1) * P.hh m) := by ring
      _ = _ := by rw [show 1 + 9 ^ (m + 1) * P.hh m = 2 ^ P.R m by omega]
  rw [h5]; simp

lemma heavy_slice_pos (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {e : ℕ} (he : e ≤ P.L)
    {m : ℕ} (hm : m < P.L) (hme : e ≤ m) :
    9 ^ e * P.tt ω / 2 ^ (P.st m + P.ℓ) % 2 ^ P.R m = (9 ^ e * P.hh m) % 2 ^ P.R m ∧
      (9 ^ (m + 1 - e) * ((9 ^ e * P.hh m) % 2 ^ P.R m) + 1) % 2 ^ P.R m = 0 := by
  have h1 : 9 ^ P.dd m / 9 ^ (P.L - e) = 0 :=
    Nat.div_eq_of_lt (Nat.pow_lt_pow_right (by norm_num) (by unfold dd; omega))
  have h3 := hh_mul hP hm
  have h4 : 1 ≤ 2 ^ P.R m := Nat.one_le_two_pow
  refine ⟨by rw [heavy_slice hP hω he hm, h1, zero_add], ?_⟩
  have h2 : 9 ^ (m + 1 - e) * 9 ^ e = 9 ^ (m + 1) := by
    rw [← pow_add]; congr 1; omega
  have h5 : 9 ^ (m + 1 - e) * ((9 ^ e * P.hh m) % 2 ^ P.R m) + 1 ≡ 9 ^ (m + 1 - e) * (9 ^ e * P.hh m) + 1
      [MOD 2 ^ P.R m] :=
    ((Nat.mod_modEq _ _).mul_left _).add_right 1
  have h6 : 9 ^ (m + 1 - e) * (9 ^ e * P.hh m) + 1 = 2 ^ P.R m := by
    rw [← mul_assoc, h2]; omega
  unfold Nat.ModEq at h5
  rw [h5, h6]; simp

end Par

namespace Par

variable {P : Par} {K : ℕ}

lemma theta_odd (ω : ℕ → ℕ) (e : ℕ) : (9 ^ e * P.tt ω) % 2 = 1 := by
  have h1 : 9 ^ e % 2 = 1 := by
    obtain ⟨c, hc⟩ : Odd (9 ^ e) := Odd.pow (by decide)
    omega
  rw [Nat.mul_mod, h1, tt_odd, ]

lemma heavy_noRun (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {e : ℕ} (he : e ≤ P.L)
    {m : ℕ} (hm : m < P.L) :
    NoRun ((if m + 1 ≤ e then P.R m else 0) + 4 * P.L)
      (padN (P.R m) (9 ^ e * P.tt ω / 2 ^ (P.st m + P.ℓ))) := by
  rw [← padN_mod (P.R m)]
  by_cases hme : m + 1 ≤ e
  · have hi : (if m + 1 ≤ e then P.R m else 0) = P.R m := by simp [hme]
    rw [hi, heavy_slice_zero hP hω he hm hme, padN_zero]
    refine noRun_mono (a := P.R m) ?_ (by omega)
    exact noRun_of_length_le (by simp)
  · have hi : (if m + 1 ≤ e then P.R m else 0) = 0 := by simp [hme]
    rw [hi]
    have hme' : e ≤ m := by omega
    obtain ⟨h1, h2⟩ := heavy_slice_pos hP hω he hm hme'
    rw [h1]
    exact noRun_mono (noRun_heavy (P.R m) _ (m + 1 - e) h2) (by omega)

lemma stage_noRun (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {e : ℕ} (he : e ≤ P.L)
    {m : ℕ} (hm : m < P.L) :
    NoRun (P.ℓ + ((if m + 1 ≤ e then P.R m else 0) + 4 * P.L + P.ℓ))
      (padN (2 * P.ℓ + P.R m) ((9 ^ e * P.tt ω - 1) / 2 ^ P.st m)) := by
  rw [padN_stage]
  have hs : 1 ≤ P.st m + P.ℓ := by have := one_le_st (P := P) m; omega
  have e1 : (9 ^ e * P.tt ω - 1) / 2 ^ P.st m / 2 ^ P.ℓ = 9 ^ e * P.tt ω / 2 ^ (P.st m + P.ℓ) := by
    rw [Nat.div_div_eq_div_mul, ← pow_add, sub_one_div _ _ (theta_odd ω e) hs]
  rw [e1]
  exact noRun_append (noRun_padN _ _) (noRun_append (heavy_noRun hP hω he hm) (noRun_padN _ _))

lemma prefix_noRun (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {e : ℕ} (he : e ≤ P.L) :
    ∀ m ≤ P.L, NoRun (1 + m * (2 * P.ℓ + 4 * P.L) +
        ∑ j ∈ Finset.range m, (if j + 1 ≤ e then P.R j else 0))
      (padN (P.st m) (9 ^ e * P.tt ω - 1)) := by
  intro m
  induction m with
  | zero => intro _; simpa [st] using noRun_of_length_le (by simp [length_padN] : (padN 1 (9 ^ e * P.tt ω - 1)).length ≤ 1)
  | succ m ih =>
    intro hm
    have h1 := ih (by omega)
    have h2 := stage_noRun hP hω he (show m < P.L by omega)
    have h3 := noRun_append h2 h1
    rw [st_succ, show P.st m + 2 * P.ℓ + P.R m = (2 * P.ℓ + P.R m) + P.st m by ring, padN_add]
    refine noRun_mono h3 ?_
    rw [Finset.sum_range_succ]
    have : (m + 1) * (2 * P.ℓ + 4 * P.L) = m * (2 * P.ℓ + 4 * P.L) + (2 * P.ℓ + 4 * P.L) := by ring
    omega

end Par

lemma sub_five_split (A θ : ℕ) (hA : 8 ≤ A) (hθ : 1 ≤ θ) : A * θ - 5 = A * (θ - 1) + (A - 5) := by
  obtain ⟨t, rfl⟩ : ∃ t, θ = t + 1 := ⟨θ - 1, by omega⟩
  simp only [Nat.add_sub_cancel, Nat.mul_add, Nat.mul_one]
  omega

namespace Par

variable {P : Par} {K : ℕ}

/-- The constant part of the zero-run bound of an endpoint. -/
def Cst (P : Par) : ℕ := (4 * P.L + 1) + (1 + P.L * (2 * P.ℓ + 4 * P.L)) + (9 + 3 * P.L)

/-- The length bound of an endpoint numeral. -/
def Len (P : Par) : ℕ := P.st P.L + (4 * P.L + 1) + (9 + 3 * P.L)

lemma Ztop_lt (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {e : ℕ} (he : e ≤ P.L) :
    (9 ^ e * P.tt ω - 1) / 2 ^ P.st P.L < 2 ^ (4 * P.L + 1) := by
  obtain ⟨h1, h2⟩ := tt_lt hP hω
  have h3 : 9 ^ e * P.tt ω < 9 ^ e * (2 * 2 ^ P.st P.L) :=
    Nat.mul_lt_mul_of_pos_left h2 (by positivity)
  have h4 : (9 ^ e * P.tt ω - 1) / 2 ^ P.st P.L < 2 * 9 ^ e := by
    rw [Nat.div_lt_iff_lt_mul (by positivity)]
    have : 2 * 9 ^ e * 2 ^ P.st P.L = 9 ^ e * (2 * 2 ^ P.st P.L) := by ring
    omega
  have h5 : 9 ^ e ≤ 9 ^ P.L := Nat.pow_le_pow_right (by norm_num) he
  have h6 : 9 ^ P.L ≤ 2 ^ (4 * P.L) := by
    rw [pow_mul]; exact Nat.pow_le_pow_left (by norm_num) _
  have h7 : 2 ^ (4 * P.L + 1) = 2 * 2 ^ (4 * P.L) := by rw [pow_succ]; ring
  omega

lemma endpoint_word (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {e : ℕ} (_he : e ≤ P.L)
    (he1 : 1 ≤ e) :
    bin (pt P.L (P.tt ω) e) =
      bin ((9 ^ e * P.tt ω - 1) / 2 ^ P.st P.L) ++ padN (P.st P.L) (9 ^ e * P.tt ω - 1) ++
        padN (9 + 3 * (P.L - e)) (2 ^ (9 + 3 * (P.L - e)) - 5) := by
  obtain ⟨h1, h2⟩ := tt_lt hP hω
  have h9 : 9 ≤ 9 ^ e := by
    calc 9 = 9 ^ 1 := by norm_num
      _ ≤ 9 ^ e := Nat.pow_le_pow_right (by norm_num) he1
  have hθ : 9 * 2 ^ P.st P.L ≤ 9 ^ e * P.tt ω := Nat.mul_le_mul h9 h1
  have h8 : 8 ≤ 2 ^ (9 + 3 * (P.L - e)) := by
    calc 8 = 2 ^ 3 := by norm_num
      _ ≤ 2 ^ (9 + 3 * (P.L - e)) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hS : 1 ≤ 2 ^ P.st P.L := Nat.one_le_two_pow
  set θ := 9 ^ e * P.tt ω with hθdef
  set a := 9 + 3 * (P.L - e) with ha
  have hpt : pt P.L (P.tt ω) e = 2 ^ a * (θ - 1) + (2 ^ a - 5) := by
    unfold pt nn
    exact sub_five_split _ _ h8 (by omega)
  rw [hpt, bin_split a (θ - 1) (2 ^ a - 5) (by omega) (by omega)]
  have hdm : 2 ^ P.st P.L * ((θ - 1) / 2 ^ P.st P.L) + (θ - 1) % 2 ^ P.st P.L = θ - 1 :=
    Nat.div_add_mod _ _
  have hZ : 0 < (θ - 1) / 2 ^ P.st P.L := by
    apply Nat.div_pos _ (by positivity)
    omega
  have := bin_split (P.st P.L) ((θ - 1) / 2 ^ P.st P.L) ((θ - 1) % 2 ^ P.st P.L) hZ
    (Nat.mod_lt _ (by positivity))
  rw [hdm, padN_mod] at this
  rw [this]

lemma endpoint_noRun (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {e : ℕ} (he : e ≤ P.L)
    (he1 : 1 ≤ e) :
    NoRun (∑ j ∈ Finset.range e, P.R j + P.Cst) (bin (pt P.L (P.tt ω) e)) := by
  rw [endpoint_word hP hω he he1]
  have hZ := Ztop_lt hP hω he
  have hZl : (bin ((9 ^ e * P.tt ω - 1) / 2 ^ P.st P.L)).length ≤ 4 * P.L + 1 := by
    rw [bin, List.length_reverse]
    exact length_digits_le _ _ hZ
  have n1 : NoRun (4 * P.L + 1) (bin ((9 ^ e * P.tt ω - 1) / 2 ^ P.st P.L)) :=
    noRun_of_length_le hZl
  have n2 := prefix_noRun hP hω he P.L le_rfl
  have n3 : NoRun (9 + 3 * P.L) (padN (9 + 3 * (P.L - e)) (2 ^ (9 + 3 * (P.L - e)) - 5)) :=
    noRun_of_length_le (by rw [length_padN]; omega)
  have hsum : ∑ j ∈ Finset.range P.L, (if j + 1 ≤ e then P.R j else 0) =
      ∑ j ∈ Finset.range e, P.R j := by
    rw [← Finset.sum_filter]
    congr 1
    ext j; simp; omega
  rw [hsum] at n2
  refine noRun_mono (noRun_append (noRun_append n1 n2) n3) ?_
  unfold Cst
  omega

lemma endpoint_len (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {e : ℕ} (he : e ≤ P.L)
    (he1 : 1 ≤ e) : (bin (pt P.L (P.tt ω) e)).length ≤ P.Len := by
  rw [endpoint_word hP hω he he1]
  have hZ := Ztop_lt hP hω he
  have hZl : (bin ((9 ^ e * P.tt ω - 1) / 2 ^ P.st P.L)).length ≤ 4 * P.L + 1 := by
    rw [bin, List.length_reverse]
    exact length_digits_le _ _ hZ
  simp only [List.length_append, length_padN]
  unfold Len
  omega

/-- The upper bound for the value at an endpoint. -/
lemma value_le (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {e : ℕ} (he : e ≤ P.L)
    (he1 : 1 ≤ e) :
    value (pt P.L (P.tt ω) e) ≤
      1 + P.Len * 2 ^ (∑ j ∈ Finset.range e, P.R j + P.Cst) := by
  unfold value
  refine (wordValue_le _ _ (endpoint_noRun hP hω he he1)).trans ?_
  have := endpoint_len hP hω he he1
  have := Nat.mul_le_mul_right (2 ^ (∑ j ∈ Finset.range e, P.R j + P.Cst)) this
  omega

end Par

namespace Par

variable {P : Par} {K : ℕ}

/-- The least value `u` of the upper buffer window of stage `i`: the window
of the numeral of endpoint `i + 1` is `2 u + 1`. -/
def u0 (P : Par) (i : ℕ) : ℕ := 9 ^ (i + 1) * P.mup i - 2 ^ (P.ℓ - 1)

/-- The value `u` of the upper buffer window for the sample coordinate `k`. -/
def uval (P : Par) (i k : ℕ) : ℕ := P.u0 i + 9 ^ (i + 1) * k

/-- The start of the heavy block of stage `i`. -/
def Mlo (P : Par) (i : ℕ) : ℕ := P.st i + P.ℓ

/-- The start of the upper buffer of stage `i`. -/
def Sup (P : Par) (i : ℕ) : ℕ := P.st i + P.ℓ + P.R i

/-- The digits above the upper buffer window of stage `i` at endpoint `i + 1`. -/
def Zi (P : Par) (ω : ℕ → ℕ) (i : ℕ) : ℕ := 9 ^ (i + 1) * P.tt ω / 2 ^ (P.Sup i + P.ℓ)

/-- The residue below the heavy block of stage `i` at endpoint `i + 1`. -/
def rho (P : Par) (ω : ℕ → ℕ) (i : ℕ) : ℕ := 9 ^ (i + 1) * P.tt ω % 2 ^ P.Mlo i

lemma pow9_ge (i : ℕ) : 9 ≤ 9 ^ (i + 1) := by
  calc 9 = 9 ^ 1 := by norm_num
    _ ≤ 9 ^ (i + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)

lemma ell_pos (hP : P.Good K) : 1 ≤ P.ℓ := by
  rcases Nat.eq_zero_or_pos P.ℓ with h | h
  · have := two_pow_ℓ_ge hP
    rw [h] at this
    norm_num at this
  · exact h

lemma mu_window (hP : P.Good K) {i : ℕ} (hi : i < P.L) {k : ℕ} (hk : k < K) :
    2 ^ P.ℓ ≤ 1 + 9 ^ (i + 1) * (2 * P.mup i + 2 * k) ∧
      1 + 9 ^ (i + 1) * (2 * P.mup i + 2 * k) < 2 * 2 ^ P.ℓ := by
  obtain ⟨hm1, hm2⟩ := mup_bounds hP i
  have hpd := pow_dd (P := P) hi
  have hQ2 := hP.hℓ
  have hD : 1 ≤ 9 ^ P.dd i := Nat.one_le_pow _ _ (by norm_num)
  have hpos := Nat.one_le_two_pow (n := P.ℓ)
  have hB : 1 ≤ 9 ^ i := Nat.one_le_pow _ _ (by norm_num)
  have hQ3 : 2 * 9 ^ P.dd i * 9 ^ (i + 1) * K ≤ 2 ^ P.ℓ := by
    have : 2 * 9 ^ P.dd i * 9 ^ (i + 1) * K = 2 * 9 ^ P.L * K := by rw [hpd]; ring
    rw [this]; exact hQ2
  obtain ⟨h1, h2⟩ := upper_arith (9 ^ P.dd i) (9 ^ (i + 1)) (P.mup i) k K (2 ^ P.ℓ)
    (by omega) (by omega) (Nat.succ_le_of_lt hk) hQ3 hD
  constructor
  · rw [mul_comm] at h1
    exact Nat.le_of_mul_le_mul_left h1 hD
  · have h3 : (9 ^ P.dd i + 1) * 2 ^ P.ℓ ≤ 2 * 9 ^ P.dd i * 2 ^ P.ℓ :=
      Nat.mul_le_mul_right _ (by omega)
    have h4 : 9 ^ P.dd i * (1 + 9 ^ (i + 1) * (2 * P.mup i + 2 * k)) < 9 ^ P.dd i * (2 * 2 ^ P.ℓ) := by
      nlinarith
    exact Nat.lt_of_mul_lt_mul_left h4

/-- The window of the upper buffer at endpoint `i + 1` is `2 u + 1`. -/
lemma upper_slice (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {i : ℕ} (hi : i < P.L) :
    9 ^ (i + 1) * P.tt ω / 2 ^ P.Sup i % 2 ^ P.ℓ = 2 * P.uval i (ω i) + 1 := by
  obtain ⟨B, hB⟩ := tt_stage (P := P) ω hi
  obtain ⟨_, c2, _⟩ := stage_carry hP ω hi (hω i hi) (carry_all hP hω i hi.le)
  have e1 : P.tt ω = (P.tpre ω i + 2 ^ P.st i * P.lam i + 2 ^ (P.st i + P.ℓ) * P.hh i) +
      2 ^ (P.st i + P.ℓ + P.R i) * (P.mu ω i + 2 ^ P.ℓ * B) := by
    rw [hB]; unfold blk; ring
  have hL : P.L - (i + 1) = P.dd i := rfl
  have hc : 9 ^ (i + 1) * (P.tpre ω i + 2 ^ P.st i * P.lam i + 2 ^ (P.st i + P.ℓ) * P.hh i) /
      2 ^ (P.st i + P.ℓ + P.R i) = 1 := by
    rw [carry_common P.L (i + 1) _ _ (by omega), c2, hL, Nat.div_self (by positivity)]
  unfold Sup
  rw [e1, slice_decomp, hc]
  have hk := hω i hi
  obtain ⟨hz2, hz⟩ := mu_window hP hi hk
  have hmu : P.mu ω i = 2 * P.mup i + 2 * ω i := rfl
  rw [hmu]
  obtain ⟨hm1, hm2⟩ := mup_bounds hP i
  have hℓ := ell_pos hP
  have e1 : 9 ^ (i + 1) * (2 * P.mup i + 2 * ω i) =
      2 * (9 ^ (i + 1) * P.mup i) + 2 * (9 ^ (i + 1) * ω i) := by ring
  have e2 : 2 * 9 ^ (i + 1) * P.mup i = 2 * (9 ^ (i + 1) * P.mup i) := by ring
  have e3 : 2 ^ P.ℓ = 2 * 2 ^ (P.ℓ - 1) := by
    rw [← pow_succ']; congr 1; omega
  rw [Nat.mod_eq_sub_mod hz2, Nat.mod_eq_of_lt (by omega)]
  unfold uval u0
  omega

end Par

lemma bin_eq_cons (x : ℕ) (hx : 0 < x) : ∃ rest, bin x = 1 :: rest := by
  have hne : Nat.digits 2 x ≠ [] := Nat.digits_ne_nil_iff_ne_zero.mpr hx.ne'
  have hl := Nat.getLast_digit_ne_zero 2 hx.ne'
  have hlt : (Nat.digits 2 x).getLast hne < 2 :=
    Nat.digits_lt_base (by norm_num) (List.getLast_mem hne)
  refine ⟨((Nat.digits 2 x).dropLast).reverse, ?_⟩
  unfold bin
  conv_lhs => rw [← List.dropLast_append_getLast hne]
  rw [List.reverse_append]
  have : (Nat.digits 2 x).getLast hne = 1 := by omega
  simp [this]

lemma sub_one_mod (θ n : ℕ) (h : θ % n ≠ 0) : (θ - 1) % n = θ % n - 1 := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp
  · have h1 := Nat.div_add_mod θ n
    have h2 := Nat.mod_lt θ hn
    have : θ - 1 = n * (θ / n) + (θ % n - 1) := by omega
    rw [this, Nat.mul_add_mod]
    exact Nat.mod_eq_of_lt (by omega)

namespace Par

variable {P : Par} {K : ℕ}

lemma two_pow_ℓ_mod9 (hP : P.Good K) : 2 ^ P.ℓ % 9 = 1 := by
  obtain ⟨j, hj⟩ := hP.h6
  rw [hj, pow_mul, Nat.pow_mod]
  norm_num

lemma lower_slice (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {i : ℕ} (hi : i < P.L) :
    9 ^ (i + 1) * P.tt ω / 2 ^ P.st i % 2 ^ P.ℓ ≠ 0 := by
  obtain ⟨B, hB⟩ := tt_stage (P := P) ω hi
  obtain ⟨c1, _, _⟩ := stage_carry hP ω hi (hω i hi) (carry_all hP hω i hi.le)
  have h0 := carry_all hP hω i hi.le
  have e1 : P.tt ω = P.tpre ω i + 2 ^ P.st i * (P.lam i + 2 ^ P.ℓ *
      (P.hh i + 2 ^ P.R i * (P.mu ω i + 2 ^ P.ℓ * B))) := by
    rw [hB]; unfold blk; ring
  have hL : P.L - (i + 1) = P.dd i := rfl
  have hc : 9 ^ (i + 1) * P.tpre ω i / 2 ^ P.st i = P.cin i / 9 ^ P.dd i := by
    rw [carry_common P.L (i + 1) _ _ (by omega), h0, hL]
  have hq : (P.cin i / 9 ^ P.dd i + 9 ^ (i + 1) * P.lam i) / 2 ^ P.ℓ = 1 := by
    have := carry_add (9 ^ (i + 1)) (P.tpre ω i) (P.st i) P.ℓ (P.lam i)
    rw [carry_common P.L (i + 1) _ _ (by omega), c1, hL, Nat.div_self (by positivity), hc] at this
    exact this.symm
  have hcm : P.cin i / 9 ^ P.dd i % 9 = 4 ∨ P.cin i / 9 ^ P.dd i % 9 = 0 := by
    have hpd := pow_dd (P := P) hi
    have hD : 1 ≤ 9 ^ P.dd i := Nat.one_le_pow _ _ (by norm_num)
    unfold cin
    split_ifs with h
    · subst h
      left
      have : (9 ^ P.L - 1) / 2 / 9 ^ P.dd 0 = 4 := by
        apply Nat.div_eq_of_lt_le <;> omega
      rw [this]
    · right
      have : 9 ^ (P.L - i) = 9 ^ P.dd i * 9 := by
        rw [← pow_succ]; congr 1; unfold dd; omega
      rw [this, Nat.mul_div_cancel_left _ (by positivity)]
  rw [e1, slice_decomp, hc]
  intro hz
  have h1 := Nat.div_add_mod (P.cin i / 9 ^ P.dd i + 9 ^ (i + 1) * P.lam i) (2 ^ P.ℓ)
  rw [hq, hz] at h1
  have h9 : (9 ^ (i + 1) * P.lam i) % 9 = 0 := by
    rw [pow_succ, mul_comm (9 ^ i), mul_assoc]
    exact Nat.mul_mod_right 9 _
  have := two_pow_ℓ_mod9 hP
  omega

lemma rho_facts (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {i : ℕ} (hi : i < P.L) :
    9 ^ (i + 1) * P.tt ω % 2 ^ P.Sup i = P.rho ω i ∧ 2 ^ P.st i ≤ P.rho ω i ∧
      P.rho ω i < 2 ^ P.Mlo i := by
  have hz := heavy_slice_zero hP hω (e := i + 1) (by omega) hi (by omega)
  refine ⟨?_, ?_, Nat.mod_lt _ (by positivity)⟩
  · unfold Sup rho Mlo
    rw [show 2 ^ (P.st i + P.ℓ + P.R i) = 2 ^ (P.st i + P.ℓ) * 2 ^ P.R i from pow_add _ _ _,
      Nat.mod_mul, hz]; simp
  · have hl := lower_slice hP hω hi
    unfold rho Mlo
    rw [show 2 ^ (P.st i + P.ℓ) = 2 ^ P.st i * 2 ^ P.ℓ from pow_add _ _ _, Nat.mod_mul]
    have : 1 ≤ 9 ^ (i + 1) * P.tt ω / 2 ^ P.st i % 2 ^ P.ℓ := by omega
    have := Nat.mul_le_mul_left (2 ^ P.st i) this
    omega

end Par

namespace Par

variable {P : Par} {K : ℕ}

/-- The low `3 + ...` digits of the endpoint `i + 1`: the fixed tail. -/
def tailW (P : Par) (i : ℕ) : List ℕ :=
  padN (9 + 3 * (P.L - (i + 1))) (2 ^ (9 + 3 * (P.L - (i + 1))) - 5)

/-- The number of zeros between the heavy block and the exit digit 1. -/
def zlen (P : Par) (i ρ : ℕ) : ℕ := P.Mlo i - (Nat.digits 2 (ρ - 1)).length

/-- The acceptance condition of the window of stage `i`: the entry digit 1,
the run of zeros and the exit digit 1 are on an accepted path. -/
def accC (P : Par) (i Z ρ k : ℕ) : Prop :=
  phase (phase (phase 0 (bin Z ++ padN (P.ℓ - 1) (P.uval i k)))
    (List.replicate (P.R i + P.zlen i ρ) 0)) ((bin (ρ - 1)).tail ++ P.tailW i) = 1

instance instDecidableAccC1217 (i Z ρ k : ℕ) : Decidable (P.accC i Z ρ k) := by
  unfold accC; infer_instance

lemma word_at_stage (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {i : ℕ} (hi : i < P.L) :
    bin (pt P.L (P.tt ω) (i + 1)) =
      (bin (P.Zi ω i) ++ padN (P.ℓ - 1) (P.uval i (ω i))) ++ [1] ++
        List.replicate (P.R i + P.zlen i (P.rho ω i)) 0 ++ [1] ++
          ((bin (P.rho ω i - 1)).tail ++ P.tailW i) := by
  obtain ⟨hr1, hr2, hr3⟩ := rho_facts hP hω hi
  obtain ⟨h1, h2⟩ := tt_lt hP hω
  have hs := one_le_st (P := P) i
  have hθodd := theta_odd (P := P) ω (i + 1)
  have hl := ell_pos hP
  have hSup : 1 ≤ P.Sup i := by unfold Sup; omega
  have hMlo : 1 ≤ P.Mlo i := by unfold Mlo; omega
  have h9 := pow9_ge i
  have h8 : 8 ≤ 2 ^ (9 + 3 * (P.L - (i + 1))) := by
    calc 8 = 2 ^ 3 := by norm_num
      _ ≤ _ := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hθ : 9 * 2 ^ P.st P.L ≤ 9 ^ (i + 1) * P.tt ω := Nat.mul_le_mul h9 h1
  have hst : P.Sup i + P.ℓ = P.st (i + 1) := by unfold Sup; rw [st_succ]; omega
  have hstL : 2 ^ P.st (i + 1) ≤ 2 ^ P.st P.L :=
    Nat.pow_le_pow_right (by norm_num) (st_mono (by omega))
  set θ := 9 ^ (i + 1) * P.tt ω with hθdef
  -- the tail
  have hpt : pt P.L (P.tt ω) (i + 1) =
      2 ^ (9 + 3 * (P.L - (i + 1))) * (θ - 1) + (2 ^ (9 + 3 * (P.L - (i + 1))) - 5) := by
    unfold pt nn
    exact sub_five_split _ _ h8 (by omega)
  rw [hpt, bin_split _ (θ - 1) _ (by omega) (by omega)]
  -- split at the top of the upper buffer window
  have hdm : 2 ^ (P.Sup i + P.ℓ) * ((θ - 1) / 2 ^ (P.Sup i + P.ℓ)) +
      (θ - 1) % 2 ^ (P.Sup i + P.ℓ) = θ - 1 := Nat.div_add_mod _ _
  have hZ : 0 < (θ - 1) / 2 ^ (P.Sup i + P.ℓ) := by
    apply Nat.div_pos _ (by positivity)
    rw [hst]; omega
  have e1 := bin_split (P.Sup i + P.ℓ) ((θ - 1) / 2 ^ (P.Sup i + P.ℓ))
    ((θ - 1) % 2 ^ (P.Sup i + P.ℓ)) hZ (Nat.mod_lt _ (by positivity))
  rw [hdm, padN_mod] at e1
  rw [e1, sub_one_div _ _ hθodd (by omega)]
  have hZi : θ / 2 ^ (P.Sup i + P.ℓ) = P.Zi ω i := rfl
  rw [hZi]
  unfold tailW
  -- the upper buffer window
  rw [show padN (P.Sup i + P.ℓ) (θ - 1) = padN (P.ℓ + P.Sup i) (θ - 1) by rw [add_comm], padN_add]
  have e2 : padN P.ℓ ((θ - 1) / 2 ^ P.Sup i) = padN (P.ℓ - 1) (P.uval i (ω i)) ++ [1] := by
    rw [sub_one_div _ _ hθodd hSup, ← padN_mod P.ℓ, upper_slice hP hω hi]
    rw [show P.ℓ = (P.ℓ - 1) + 1 by omega, padN_succ_snoc]
    simp only [show (P.ℓ - 1 + 1 - 1) = P.ℓ - 1 by omega]
    congr 2
    · omega
    · omega
  rw [e2]
  -- the heavy block and the residue
  have e3 : P.Sup i = P.R i + P.Mlo i := by unfold Sup Mlo; ring
  rw [show padN (P.Sup i) (θ - 1) = padN (P.R i + P.Mlo i) (θ - 1) by rw [e3], padN_add]
  have hz := heavy_slice_zero hP hω (e := i + 1) (by omega) hi (by omega)
  have e4 : padN (P.R i) ((θ - 1) / 2 ^ P.Mlo i) = List.replicate (P.R i) 0 := by
    rw [sub_one_div _ _ hθodd hMlo, ← padN_mod (P.R i)]
    unfold Mlo
    rw [hz, padN_zero]
  rw [e4]
  have hρ1 : (θ - 1) % 2 ^ P.Mlo i = P.rho ω i - 1 := by
    apply sub_one_mod
    have : 2 ≤ 2 ^ P.st i := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ P.st i := Nat.pow_le_pow_right (by norm_num) hs
    have hρd : P.rho ω i = θ % 2 ^ P.Mlo i := rfl
    rw [hρd] at hr2
    omega
  have hρpos : 0 < P.rho ω i - 1 := by
    have : 2 ≤ 2 ^ P.st i := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ P.st i := Nat.pow_le_pow_right (by norm_num) hs
    omega
  rw [← padN_mod (P.Mlo i) (θ - 1), hρ1, padN_eq _ _ (by omega : P.rho ω i - 1 < 2 ^ P.Mlo i)]
  obtain ⟨rest, hrest⟩ := bin_eq_cons _ hρpos
  rw [hrest]
  unfold zlen
  rw [List.replicate_add]
  simp only [List.tail_cons, List.append_assoc, List.cons_append, List.nil_append]

end Par

namespace Par

variable {P : Par} {K : ℕ}

lemma accept (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {i : ℕ} (hi : i < P.L)
    (h : P.accC i (P.Zi ω i) (P.rho ω i) (ω i)) :
    2 ^ P.R i ≤ value (pt P.L (P.tt ω) (i + 1)) := by
  unfold value
  rw [word_at_stage hP hω hi]
  exact (Nat.pow_le_pow_right (by norm_num) (Nat.le_add_right _ _)).trans (window_lower _ _ _ h)

lemma valid_update {ω : ℕ → ℕ} (hω : P.Valid K ω) (i : ℕ) {x : ℕ} (hx : x < K) :
    P.Valid K (Function.update ω i x) := by
  intro j hj
  by_cases h : j = i
  · subst h; simpa using hx
  · simpa [Function.update_of_ne h] using hω j hj

lemma tt_update (ω : ℕ → ℕ) {i : ℕ} (hi : i < P.L) (x : ℕ) :
    (P.tt (Function.update ω i x) : ℤ) =
      P.tt ω + 2 ^ (P.Sup i + 1) * ((x : ℤ) - ω i) := by
  unfold tt tpre
  push_cast
  have hmem : i ∈ Finset.range P.L := Finset.mem_range.mpr hi
  rw [← Finset.add_sum_erase _ _ hmem, ← Finset.add_sum_erase _ (fun j => (2 : ℤ) ^ P.st j * (P.blk ω j : ℤ)) hmem]
  have hs : ∑ j ∈ (Finset.range P.L).erase i, (2 : ℤ) ^ P.st j * (P.blk (Function.update ω i x) j : ℤ) =
      ∑ j ∈ (Finset.range P.L).erase i, (2 : ℤ) ^ P.st j * (P.blk ω j : ℤ) := by
    apply Finset.sum_congr rfl
    intro j hj
    have hji : j ≠ i := Finset.ne_of_mem_erase hj
    unfold blk mu
    simp [Function.update_of_ne hji]
  rw [hs]
  unfold blk mu Sup
  simp only [Function.update_self]
  push_cast
  ring

lemma theta_decomp (S ℓ θ : ℕ) :
    θ = 2 ^ (S + ℓ) * (θ / 2 ^ (S + ℓ)) + (2 ^ S * (θ / 2 ^ S % 2 ^ ℓ) + θ % 2 ^ S) := by
  have h1 := Nat.div_add_mod θ (2 ^ (S + ℓ))
  have h2 : θ % 2 ^ (S + ℓ) = θ % 2 ^ S + 2 ^ S * (θ / 2 ^ S % 2 ^ ℓ) := by
    rw [pow_add, Nat.mod_mul]
  omega

/-- The quantities `Z` and `ρ` at stage `i` do not depend on the coordinate `ω i`. -/
lemma update_indep (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω) {i : ℕ} (hi : i < P.L)
    {x : ℕ} (hx : x < K) :
    P.Zi (Function.update ω i x) i = P.Zi ω i ∧
      P.rho (Function.update ω i x) i = P.rho ω i := by
  have hv' : P.Valid K (Function.update ω i x) := valid_update hω i hx
  have hrel := tt_update ω hi x
  have hMS : P.Mlo i ≤ P.Sup i + 1 := by unfold Mlo Sup; omega
  -- the residue
  have hrho : P.rho (Function.update ω i x) i = P.rho ω i := by
    unfold rho
    have hc : ((9 ^ (i + 1) * P.tt (Function.update ω i x) : ℕ) : ℤ) =
        ((9 ^ (i + 1) * P.tt ω : ℕ) : ℤ) +
          2 ^ P.Mlo i * (9 ^ (i + 1) * 2 ^ (P.Sup i + 1 - P.Mlo i) * ((x : ℤ) - ω i)) := by
      push_cast
      rw [hrel]
      have : (2 : ℤ) ^ (P.Sup i + 1) = 2 ^ P.Mlo i * 2 ^ (P.Sup i + 1 - P.Mlo i) := by
        rw [← pow_add]; congr 1; omega
      rw [this]; ring
    have : ((9 ^ (i + 1) * P.tt (Function.update ω i x) % 2 ^ P.Mlo i : ℕ) : ℤ) =
        ((9 ^ (i + 1) * P.tt ω % 2 ^ P.Mlo i : ℕ) : ℤ) := by
      push_cast
      rw [Int.natCast_mul, Int.natCast_pow] at hc
      push_cast at hc
      rw [hc, Int.add_mul_emod_self_left]
    exact_mod_cast this
  refine ⟨?_, hrho⟩
  -- the digits above the window
  obtain ⟨_, _, _⟩ := rho_facts hP hω hi
  have hr1 := (rho_facts hP hω hi).1
  have hr1' := (rho_facts hP hv' hi).1
  have ho := upper_slice hP hω hi
  have ho' := upper_slice hP hv' hi
  simp only [Function.update_self] at ho'
  have d1 := theta_decomp (P.Sup i) P.ℓ (9 ^ (i + 1) * P.tt ω)
  have d2 := theta_decomp (P.Sup i) P.ℓ (9 ^ (i + 1) * P.tt (Function.update ω i x))
  rw [ho, hr1] at d1
  rw [ho', hr1', hrho] at d2
  unfold Zi
  have hu : (P.uval i x : ℤ) = P.uval i (ω i) + 9 ^ (i + 1) * ((x : ℤ) - ω i) := by
    unfold uval; push_cast; ring
  have hA : (2 : ℤ) ^ (P.Sup i) ≠ 0 := by positivity
  have hB : (2 : ℤ) ^ P.ℓ ≠ 0 := by positivity
  have hc : ((9 ^ (i + 1) * P.tt (Function.update ω i x) : ℕ) : ℤ) =
      ((9 ^ (i + 1) * P.tt ω : ℕ) : ℤ) + 9 ^ (i + 1) * 2 ^ (P.Sup i + 1) * ((x : ℤ) - ω i) := by
    push_cast; rw [hrel]; ring
  generalize 9 ^ (i + 1) * P.tt ω = a at d1 hc ⊢
  generalize 9 ^ (i + 1) * P.tt (Function.update ω i x) = a' at d2 hc ⊢
  generalize a / 2 ^ (P.Sup i + P.ℓ) = q at d1 ⊢
  generalize a' / 2 ^ (P.Sup i + P.ℓ) = q' at d2 ⊢
  have d1z : (a : ℤ) = 2 ^ (P.Sup i + P.ℓ) * q +
      (2 ^ (P.Sup i) * (2 * (P.uval i (ω i) : ℤ) + 1) + (P.rho ω i : ℤ)) := by
    exact_mod_cast d1
  have d2z : (a' : ℤ) = 2 ^ (P.Sup i + P.ℓ) * q' +
      (2 ^ (P.Sup i) * (2 * (P.uval i x : ℤ) + 1) + (P.rho ω i : ℤ)) := by
    exact_mod_cast d2
  have key : (2 : ℤ) ^ (P.Sup i) * 2 ^ P.ℓ * ((q' : ℤ) - q) = 0 := by
    rw [hu] at d2z
    have e1 : (2 : ℤ) ^ (P.Sup i + 1) = 2 * 2 ^ P.Sup i := by rw [pow_succ]; ring
    have e2 : (2 : ℤ) ^ (P.Sup i + P.ℓ) = 2 ^ P.Sup i * 2 ^ P.ℓ := pow_add _ _ _
    rw [e1] at hc
    rw [e2] at d1z d2z
    linear_combination d1z - d2z + hc
  have := (mul_eq_zero.mp key).resolve_left (mul_ne_zero hA hB)
  have h5 : (q' : ℤ) = q := by linarith
  exact_mod_cast h5

end Par

/-! ## The mixing input from the arithmetic-progression estimate (L1216) -/

lemma alpha_bounds : 0 ≤ Collatz.L1216.alpha ∧ Collatz.L1216.alpha < 1 := by
  unfold Collatz.L1216.alpha
  have h1 : Real.logb 2 3 < 2 := by
    rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
    rw [Real.rpow_two]; norm_num
  have h2 : 0 ≤ Real.logb 2 3 := Real.logb_nonneg (by norm_num) (by norm_num)
  constructor <;> linarith

lemma exists_K0 (C : ℝ) (Mmax : ℕ) : ∃ K0 : ℕ, 1 ≤ K0 ∧ ∀ K : ℕ, K0 ≤ K → ∀ M : ℕ, 1 ≤ M →
    M ≤ Mmax → C * ((M * K : ℕ) : ℝ) ^ Collatz.L1216.alpha ≤ (K : ℝ) / 24 := by
  obtain ⟨hα0, hα1⟩ := alpha_bounds
  set α := Collatz.L1216.alpha with hα
  have hβ : 0 < 1 - α := by linarith
  set D : ℝ := 24 * |C| * (Mmax : ℝ) ^ α + 1 with hD
  have hDpos : 0 < D := by positivity
  obtain ⟨N, hN⟩ := Filter.eventually_atTop.mp ((tendsto_rpow_atTop hβ).eventually_ge_atTop D)
  refine ⟨max 1 ⌈N⌉₊, le_max_left _ _, fun K hK M hM hMm => ?_⟩
  have hK1 : 1 ≤ K := le_trans (le_max_left _ _) hK
  have hKpos : (0 : ℝ) < K := by exact_mod_cast hK1
  have hKN : N ≤ (K : ℝ) := by
    have : ⌈N⌉₊ ≤ K := le_trans (le_max_right _ _) hK
    exact (Nat.le_ceil N).trans (by exact_mod_cast this)
  have h1 := hN K hKN
  have h2 : ((M * K : ℕ) : ℝ) ^ α ≤ ((Mmax : ℝ) * K) ^ α := by
    apply Real.rpow_le_rpow (by positivity) _ hα0
    push_cast
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast hMm) hKpos.le
  rw [Real.mul_rpow (by positivity) hKpos.le] at h2
  have h3 : (K : ℝ) ^ α * (K : ℝ) ^ (1 - α) = K := by
    rw [← Real.rpow_add hKpos]; simp
  have h4 : C * ((M * K : ℕ) : ℝ) ^ α ≤ |C| * ((Mmax : ℝ) ^ α * (K : ℝ) ^ α) :=
    (mul_le_mul_of_nonneg_right (le_abs_self C) (by positivity)).trans
      (mul_le_mul_of_nonneg_left h2 (abs_nonneg C))
  have h5 : (K : ℝ) ^ α * D ≤ K := by
    calc (K : ℝ) ^ α * D ≤ (K : ℝ) ^ α * (K : ℝ) ^ (1 - α) :=
          mul_le_mul_of_nonneg_left h1 (by positivity)
      _ = K := h3
  have h6 : 0 ≤ (K : ℝ) ^ α := by positivity
  have h7 : 0 ≤ (Mmax : ℝ) ^ α := by positivity
  nlinarith [mul_nonneg (abs_nonneg C) (mul_nonneg h7 h6)]

lemma card_two (x0 y0 : Fin 3) :
    (Finset.univ.filter (fun h : Perm (Fin 3) => h x0 = y0)).card = 2 := by
  revert x0 y0
  decide

lemma progression_eq (M a K : ℕ) (hM : 1 ≤ M) (hK : 1 ≤ K) :
    (Finset.Icc a (a + M * (K - 1))).filter (fun n => n ≡ a [MOD M]) =
      (Finset.range K).image (fun k => a + M * k) := by
  ext n
  simp only [Finset.mem_filter, Finset.mem_Icc, Finset.mem_image, Finset.mem_range]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩
    have hd : M ∣ n - a := (Nat.modEq_iff_dvd' h1).mp h3.symm
    obtain ⟨k, hk⟩ := hd
    refine ⟨k, ?_, by omega⟩
    by_contra hc
    have : K ≤ k := by omega
    have := Nat.mul_le_mul_left M this
    have h5 : M * (K - 1) < M * K := by
      apply Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
    omega
  · rintro ⟨k, hk, rfl⟩
    refine ⟨⟨by omega, ?_⟩, ?_⟩
    · have := Nat.mul_le_mul_left M (show k ≤ K - 1 by omega)
      omega
    · exact (Nat.modEq_iff_dvd' (by omega)).mpr (by simp) |>.symm

theorem mixing (Mmax : ℕ) : ∃ K0 : ℕ, 1 ≤ K0 ∧ ∀ K : ℕ, K0 ≤ K → ∀ M a w : ℕ, 1 ≤ M →
    M ≤ Mmax → (∀ n ∈ Finset.Icc a (a + M * (K - 1)), (Collatz.L1216.bin n).length ≤ w) →
    ∀ x0 y0 : Fin 3, K ≤ 4 * ((Finset.range K).filter
      (fun k => Collatz.L1216.gWord (Collatz.L1216.padBin w (a + M * k)) x0 = y0)).card := by
  obtain ⟨C, hC⟩ := Collatz.L1216.claim
  obtain ⟨K0, hK01, hK0⟩ := exists_K0 C Mmax
  refine ⟨K0, hK01, fun K hK M a w hM hMm hlen x0 y0 => ?_⟩
  have hK1 : 1 ≤ K := le_trans hK01 hK
  set I := Finset.Icc a (a + M * (K - 1)) with hI
  have hIcard : I.card ≤ M * K := by
    rw [hI, Nat.card_Icc]
    have : M * (K - 1) + M = M * K := by
      rw [← Nat.mul_succ]; congr 1; omega
    omega
  have hIpos : (I.card : ℝ) ≤ ((M * K : ℕ) : ℝ) := by exact_mod_cast hIcard
  have hE : C * (I.card : ℝ) ^ Collatz.L1216.alpha ≤ (K : ℝ) / 24 := by
    have hk24 : 0 ≤ (K : ℝ) / 24 := by positivity
    rcases le_or_gt 0 C with hC0 | hC0
    · refine le_trans ?_ (hK0 K hK M hM hMm)
      exact mul_le_mul_of_nonneg_left
        (Real.rpow_le_rpow (by positivity) hIpos alpha_bounds.1) hC0
    · have : 0 ≤ (I.card : ℝ) ^ Collatz.L1216.alpha := by positivity
      nlinarith
  have hFcard : (I.filter (fun n => n ≡ a [MOD M])).card = K := by
    rw [hI, progression_eq M a K hM hK1, Finset.card_image_of_injective _ (by
      intro k1 k2 h; simpa [Nat.pos_iff_ne_zero.mp hM] using h), Finset.card_range]
  set g : ℕ → Perm (Fin 3) := fun n => Collatz.L1216.gWord (Collatz.L1216.padBin w n) with hg
  -- the count of each fibre
  have hfib : ∀ h : Perm (Fin 3), (K : ℝ) / 8 ≤
      ((I.filter (fun n => n ≡ a [MOD M] ∧ g n = h)).card : ℝ) := by
    intro h
    have hd := (hC a (a + M * (K - 1)) (by omega) M hM a h 1 1).2 w hlen
    unfold Collatz.L1216.disc at hd
    rw [← hI, hFcard] at hd
    have hd2 : |((I.filter (fun n => n ≡ a [MOD M] ∧ 1 * g n * 1 = h)).card : ℝ) - 1 / 6 * (K : ℝ)|
        ≤ (K : ℝ) / 24 := le_trans hd hE
    simp only [one_mul, mul_one] at hd2
    have := (abs_le.mp hd2).1
    linarith
  -- sum over the permutations sending x0 to y0
  set H := Finset.univ.filter (fun h : Perm (Fin 3) => h x0 = y0) with hH
  set T := I.filter (fun n => n ≡ a [MOD M] ∧ g n x0 = y0) with hT
  have hTcard : T.card = ∑ h ∈ H, (I.filter (fun n => n ≡ a [MOD M] ∧ g n = h)).card := by
    rw [Finset.card_eq_sum_card_fiberwise (f := g) (t := H) (fun n hn => by
      simp only [hT, Finset.coe_filter, Set.mem_ofPred_eq] at hn
      simp [hH, hn.2.2])]
    apply Finset.sum_congr rfl
    intro h hh
    congr 1
    ext n
    simp only [hT, Finset.mem_filter, hH, Finset.mem_univ, true_and] at hh ⊢
    constructor
    · rintro ⟨⟨h1, h2, h3⟩, h4⟩; exact ⟨h1, h2, h4⟩
    · rintro ⟨h1, h2, h4⟩; exact ⟨⟨h1, h2, by rw [h4]; exact hh⟩, h4⟩
  have hTreal : (K : ℝ) / 4 ≤ (T.card : ℝ) := by
    rw [hTcard]; push_cast
    calc (K : ℝ) / 4 = (H.card : ℝ) * ((K : ℝ) / 8) := by
          rw [hH, card_two]; push_cast; ring
      _ = ∑ h ∈ H, (K : ℝ) / 8 := by simp
      _ ≤ _ := Finset.sum_le_sum (fun h _ => hfib h)
  -- translate to the count over `k`
  have hcnt : ((Finset.range K).filter (fun k => g (a + M * k) x0 = y0)).card = T.card := by
    rw [hT, ← Finset.filter_filter, show I.filter (fun n => n ≡ a [MOD M]) =
        (Finset.range K).image (fun k => a + M * k) from by
      rw [hI]; exact progression_eq M a K hM hK1, Finset.filter_image,
      Finset.card_image_of_injective _ (by
        intro k1 k2 h; simpa [Nat.pos_iff_ne_zero.mp hM] using h)]
  have : (K : ℝ) ≤ 4 * (((Finset.range K).filter (fun k => g (a + M * k) x0 = y0)).card : ℝ) := by
    rw [hcnt]; linarith
  exact_mod_cast this

/-! ## Phases as permutations and the bridge to the mixing statement -/

/-- The phase permutation of a word read most significant digit first. -/
def ph (w : List ℕ) : Perm (Fin 3) := (w.reverse.map act).prod

lemma ph_snoc (w : List ℕ) (d : ℕ) : ph (w ++ [d]) = act d * ph w := by
  simp [ph]

lemma ph_append (u v : List ℕ) : ph (u ++ v) = ph v * ph u := by
  simp [ph]

lemma phase_eq_ph (w : List ℕ) (p : Fin 3) : phase p w = ph w p := by
  induction w using List.reverseRecOn with
  | nil => simp [phase, ph]
  | append_singleton w d ih => rw [phase_snoc, ih, ph_snoc]; rfl

lemma act_conj (d : ℕ) : swap 0 1 * (act d)⁻¹ * swap 0 1 = act d := by
  unfold act
  split_ifs <;> decide

lemma ph_eq_gWord (w : List ℕ) :
    ph w = swap 0 1 * (Collatz.L1216.gWord w)⁻¹ * swap 0 1 := by
  induction w using List.reverseRecOn with
  | nil => simp [ph, Collatz.L1216.gWord]
  | append_singleton w d ih =>
    rw [ph_snoc, ih]
    have hg : Collatz.L1216.gWord (w ++ [d]) = Collatz.L1216.gWord w * act d := by
      simp [Collatz.L1216.gWord, Collatz.L1216.act, act, Collatz.L1216.S, Collatz.L1216.R]
    rw [hg, mul_inv_rev]
    have h1 := act_conj d
    have h2 : swap (0 : Fin 3) 1 * swap 0 1 = 1 := by decide
    calc act d * (swap 0 1 * (Collatz.L1216.gWord w)⁻¹ * swap 0 1)
        = (swap 0 1 * (act d)⁻¹ * swap 0 1) * (swap 0 1 * (Collatz.L1216.gWord w)⁻¹ * swap 0 1) := by
          rw [h1]
      _ = swap 0 1 * ((act d)⁻¹ * (Collatz.L1216.gWord w)⁻¹) * swap 0 1 := by
          simp only [mul_assoc]
          rw [← mul_assoc (swap 0 1) (swap 0 1), h2, one_mul]

lemma padN_eq_padBin (w n : ℕ) (hw : 1 ≤ w) (hn : n < 2 ^ w) :
    padN w n = Collatz.L1216.padBin w n := by
  unfold Collatz.L1216.padBin Collatz.L1216.bin
  rcases Nat.eq_zero_or_pos n with rfl | hpos
  · simp only [ite_true, List.length_singleton, padN_zero]
    obtain ⟨w', rfl⟩ : ∃ w', w = w' + 1 := ⟨w - 1, by omega⟩
    simp [List.replicate_succ']
  · have hn0 : n ≠ 0 := hpos.ne'
    rw [padN_eq w n hn]
    simp [bin, hn0]

lemma bin1216_length_le (n w : ℕ) (hw : 1 ≤ w) (hn : n < 2 ^ w) :
    (Collatz.L1216.bin n).length ≤ w := by
  unfold Collatz.L1216.bin
  rcases Nat.eq_zero_or_pos n with rfl | hpos
  · simpa using hw
  · have hn0 : n ≠ 0 := hpos.ne'
    simp only [hn0, ↓reduceIte, List.length_reverse]
    exact length_digits_le n w hn

namespace Par

variable {P : Par} {K : ℕ}

lemma uval_lt (hP : P.Good K) {i : ℕ} (hi : i < P.L) {k : ℕ} (hk : k < K) :
    P.uval i k < 2 ^ (P.ℓ - 1) := by
  have h := upper_slice hP (ω := fun _ => k) (fun j _ => hk) hi
  have h2 := Nat.mod_lt (9 ^ (i + 1) * P.tt (fun _ => k) / 2 ^ P.Sup i) (show 0 < 2 ^ P.ℓ by positivity)
  rw [h] at h2
  have hl := ell_pos hP
  have e3 : 2 ^ P.ℓ = 2 * 2 ^ (P.ℓ - 1) := by
    rw [← pow_succ']; congr 1; omega
  omega

lemma perm_cond (g : Perm (Fin 3)) (p q : Fin 3) :
    (swap (0 : Fin 3) 1 * g⁻¹ * swap 0 1 : Perm (Fin 3)) p = q ↔ g (swap 0 1 q) = swap 0 1 p := by
  simp only [Perm.mul_apply]
  constructor
  · intro h
    have h1 : g⁻¹ (swap 0 1 p) = swap 0 1 q := by
      rw [← h]; simp
    rw [← h1]; simp
  · intro h
    rw [← h]; simp

lemma accC_iff (hP : P.Good K) {i : ℕ} (hi : i < P.L) {k : ℕ} (hk : k < K) (Z ρ : ℕ) :
    P.accC i Z ρ k ↔
      (Collatz.L1216.gWord (Collatz.L1216.padBin (P.ℓ - 1) (P.uval i k)))
        (swap 0 1 ((ph (List.replicate (P.R i + P.zlen i ρ) 0 ++
          ((bin (ρ - 1)).tail ++ P.tailW i)))⁻¹ 1)) = swap 0 1 (phase 0 (bin Z)) := by
  have hl := ell_pos hP
  have hw : 1 ≤ P.ℓ - 1 := by
    have := two_pow_ℓ_ge hP
    by_contra hc
    have : P.ℓ ≤ 1 := by omega
    have : 2 ^ P.ℓ ≤ 2 ^ 1 := Nat.pow_le_pow_right (by norm_num) this
    omega
  unfold accC
  set pre := padN (P.ℓ - 1) (P.uval i k) with hpre
  set rep := List.replicate (P.R i + P.zlen i ρ) 0 with hrep
  set v := (bin (ρ - 1)).tail ++ P.tailW i with hv
  have e : phase (phase (phase 0 (bin Z ++ pre)) rep) v =
      ph (rep ++ v) (ph pre (phase 0 (bin Z))) := by
    rw [← phase_append (phase 0 (bin Z ++ pre)) rep v, phase_append 0 (bin Z) pre,
      phase_eq_ph (rep ++ v), phase_eq_ph pre]
  rw [e, ← Equiv.eq_symm_apply, ← Perm.inv_def]
  rw [hpre, padN_eq_padBin _ _ hw (uval_lt hP hi hk), ph_eq_gWord]
  rw [← perm_cond]

end Par

/-! ## Averaging over the sample space -/

lemma sum_update (L K : ℕ) (i : Fin L) (φ : (Fin L → Fin K) → ℕ) :
    ∑ f : Fin L → Fin K, ∑ x : Fin K, φ (Function.update f i x) = K * ∑ f, φ f := by
  let e := Equiv.piSplitAt i (fun _ : Fin L => Fin K)
  have key : ∀ (x : Fin K) (f : Fin L → Fin K),
      Function.update f i x = e.symm (x, (e f).2) := by
    intro x f
    funext j
    by_cases h : j = i
    · subst h; simp [e, Equiv.piSplitAt_symm_apply]
    · simp [e, Equiv.piSplitAt_symm_apply, h, Equiv.piSplitAt_apply]
  calc ∑ f : Fin L → Fin K, ∑ x : Fin K, φ (Function.update f i x)
      = ∑ f : Fin L → Fin K, ∑ x : Fin K, φ (e.symm (x, (e f).2)) := by
        apply Finset.sum_congr rfl; intro f _; apply Finset.sum_congr rfl; intro x _; rw [key]
    _ = ∑ p : Fin K × ({j // j ≠ i} → Fin K), ∑ x : Fin K, φ (e.symm (x, p.2)) :=
        Fintype.sum_equiv e _ _ (fun f => rfl)
    _ = K * ∑ r : ({j // j ≠ i} → Fin K), ∑ x : Fin K, φ (e.symm (x, r)) := by
        rw [Fintype.sum_prod_type]
        simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin, Finset.mul_sum]
    _ = K * ∑ f, φ f := by
        congr 1
        rw [← Fintype.sum_equiv e.symm (fun p => φ (e.symm p)) φ (fun p => rfl),
          Fintype.sum_prod_type, Finset.sum_comm]

theorem exists_many (L K : ℕ) (hK : 1 ≤ K) (A : ℕ → (ℕ → ℕ) → Prop)
    [∀ i ω, Decidable (A i ω)]
    (hA : ∀ i < L, ∀ ω : ℕ → ℕ, (∀ j < L, ω j < K) →
      K ≤ 4 * ((Finset.range K).filter (fun x => A i (Function.update ω i x))).card) :
    ∃ ω : ℕ → ℕ, (∀ j < L, ω j < K) ∧
      L ≤ 4 * ((Finset.range L).filter (fun i => A i ω)).card := by
  let ext : (Fin L → Fin K) → ℕ → ℕ := fun f j => if h : j < L then (f ⟨j, h⟩ : ℕ) else 0
  have hext_valid : ∀ f, ∀ j < L, ext f j < K := by
    intro f j hj
    simp only [ext, hj, ↓reduceDIte]
    exact (f ⟨j, hj⟩).isLt
  have hext_upd : ∀ (f : Fin L → Fin K) (i : Fin L) (x : Fin K),
      ext (Function.update f i x) = Function.update (ext f) i x := by
    intro f i x
    funext j
    by_cases hj : j < L
    · by_cases h : j = (i : ℕ)
      · subst h; simp [ext]
      · have : (⟨j, hj⟩ : Fin L) ≠ i := fun h' => h (by rw [← h'])
        rw [Function.update_of_ne h]
        simp only [ext, hj, ↓reduceDIte]
        rw [Function.update_of_ne this]
    · have h : j ≠ (i : ℕ) := fun h' => hj (h' ▸ i.isLt)
      rw [Function.update_of_ne h]
      simp [ext, hj]
  let ind : Fin L → (Fin L → Fin K) → ℕ := fun i f => if A i (ext f) then 1 else 0
  have h1 : ∀ i : Fin L, K ^ L ≤ 4 * ∑ f, ind i f := by
    intro i
    have h2 := sum_update L K i (ind i)
    have h3 : ∀ f : Fin L → Fin K, K ≤ 4 * ∑ x : Fin K, ind i (Function.update f i x) := by
      intro f
      have := hA i i.isLt (ext f) (hext_valid f)
      simp only [ind, hext_upd]
      rw [Fin.sum_univ_eq_sum_range (fun x => if A i (Function.update (ext f) i x) then 1 else 0) K,
        ← Finset.card_filter]
      exact this
    have h4 : K * K ^ L ≤ 4 * ∑ f : Fin L → Fin K, ∑ x : Fin K, ind i (Function.update f i x) := by
      calc K * K ^ L = ∑ f : Fin L → Fin K, K := by simp [Finset.sum_const, mul_comm]
        _ ≤ ∑ f : Fin L → Fin K, 4 * ∑ x : Fin K, ind i (Function.update f i x) :=
            Finset.sum_le_sum (fun f _ => h3 f)
        _ = _ := by rw [Finset.mul_sum]
    rw [h2] at h4
    have : K * K ^ L ≤ K * (4 * ∑ f, ind i f) := by linarith
    exact Nat.le_of_mul_le_mul_left this (by omega)
  by_contra hcon
  push Not at hcon
  have hN : ∀ f : Fin L → Fin K,
      4 * ((Finset.range L).filter (fun i => A i (ext f))).card < L := fun f =>
    hcon (ext f) (hext_valid f)
  have hnonempty : (Finset.univ : Finset (Fin L → Fin K)).Nonempty := by
    have : Nonempty (Fin K) := ⟨⟨0, by omega⟩⟩
    exact Finset.univ_nonempty
  have h5 : ∑ f : Fin L → Fin K, 4 * ((Finset.range L).filter (fun i => A i (ext f))).card <
      ∑ f : Fin L → Fin K, L := Finset.sum_lt_sum_of_nonempty hnonempty (fun f _ => hN f)
  have h6 : ∀ f : Fin L → Fin K, ((Finset.range L).filter (fun i => A i (ext f))).card =
      ∑ i : Fin L, ind i f := by
    intro f
    rw [Finset.card_filter, ← Fin.sum_univ_eq_sum_range (fun i => if A i (ext f) then 1 else 0) L]
  have h7 : L * K ^ L ≤ 4 * ∑ f : Fin L → Fin K, ((Finset.range L).filter (fun i => A i (ext f))).card := by
    simp only [h6]
    rw [Finset.sum_comm]
    calc L * K ^ L = ∑ i : Fin L, K ^ L := by simp
      _ ≤ ∑ i : Fin L, 4 * ∑ f, ind i f := Finset.sum_le_sum (fun i _ => h1 i)
      _ = _ := by rw [Finset.mul_sum]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fun, Fintype.card_fin,
    smul_eq_mul] at h5
  rw [← Finset.mul_sum] at h5
  linarith

lemma sq_le_two_pow (n : ℕ) (h : 4 ≤ n) : n * n ≤ 2 ^ n := by
  induction n, h using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    rw [pow_succ]
    nlinarith

lemma exp_dom (a b : ℕ) : ∃ N1 : ℕ, ∀ N : ℕ, N1 ≤ N → a * N + b ≤ 2 ^ N := by
  refine ⟨max 4 (a + b + 1), fun N hN => ?_⟩
  have h4 : 4 ≤ N := le_trans (le_max_left _ _) hN
  have hab : a + b + 1 ≤ N := le_trans (le_max_right _ _) hN
  have h1 := sq_le_two_pow N h4
  have h2 : a * N + b ≤ N * N := by
    nlinarith
  omega

namespace Par

variable {P : Par}

lemma st_eq (m : ℕ) : P.st m = 1 + 2 * P.ℓ * m + ∑ j ∈ Finset.range m, P.R j := by
  induction m with
  | zero => simp [st]
  | succ m ih =>
    rw [st_succ, ih, Finset.sum_range_succ]; ring

lemma sumR_closed (m : ℕ) : 2 * ∑ j ∈ Finset.range m, P.R j + P.N = P.R m := by
  induction m with
  | zero => simp [R]
  | succ m ih =>
    rw [Finset.sum_range_succ, mul_add]
    unfold R at *
    rw [pow_succ]
    nlinarith

lemma st_L_le : P.st P.L ≤ 1 + 2 * P.ℓ * P.L + P.N * 3 ^ P.L := by
  rw [st_eq]
  have h1 := sumR_closed (P := P) P.L
  have hR : P.R P.L = P.N * 3 ^ P.L := rfl
  omega

lemma N_le_st (hL : 1 ≤ P.L) : P.N ≤ P.st P.L := by
  rw [st_eq]
  have h1 : P.R 0 ≤ ∑ j ∈ Finset.range P.L, P.R j :=
    Finset.single_le_sum (f := P.R) (fun _ _ => Nat.zero_le _) (Finset.mem_range.mpr (by omega))
  have hR : P.R 0 = P.N := by simp [R]
  omega

end Par

namespace Par

variable {P : Par} {K : ℕ}

lemma accC_count (hP : P.Good K) {i : ℕ} (hi : i < P.L)
    (hmix : ∀ M a w : ℕ, 1 ≤ M → M ≤ 9 ^ P.L →
      (∀ n ∈ Finset.Icc a (a + M * (K - 1)), (Collatz.L1216.bin n).length ≤ w) →
      ∀ x0 y0 : Fin 3, K ≤ 4 * ((Finset.range K).filter
        (fun k => Collatz.L1216.gWord (Collatz.L1216.padBin w (a + M * k)) x0 = y0)).card)
    (Z ρ : ℕ) :
    K ≤ 4 * ((Finset.range K).filter (fun k => P.accC i Z ρ k)).card := by
  have hl := ell_pos hP
  have hw : 1 ≤ P.ℓ - 1 := by
    have := two_pow_ℓ_ge hP
    by_contra hc
    have : P.ℓ ≤ 1 := by omega
    have : 2 ^ P.ℓ ≤ 2 ^ 1 := Nat.pow_le_pow_right (by norm_num) this
    omega
  have hK1 := hP.hK
  have h := hmix (9 ^ (i + 1)) (P.u0 i) (P.ℓ - 1) (Nat.one_le_pow _ _ (by norm_num))
    (Nat.pow_le_pow_right (by norm_num) (by omega))
    (fun n hn => bin1216_length_le n _ hw
      (lt_of_le_of_lt (Finset.mem_Icc.mp hn).2 (uval_lt hP hi (k := K - 1) (by omega))))
    (swap 0 1 ((ph (List.replicate (P.R i + P.zlen i ρ) 0 ++
      ((bin (ρ - 1)).tail ++ P.tailW i)))⁻¹ 1)) (swap 0 1 (phase 0 (bin Z)))
  have e : (Finset.range K).filter (fun k => P.accC i Z ρ k) =
      (Finset.range K).filter (fun k =>
        Collatz.L1216.gWord (Collatz.L1216.padBin (P.ℓ - 1) (P.u0 i + 9 ^ (i + 1) * k))
          (swap 0 1 ((ph (List.replicate (P.R i + P.zlen i ρ) 0 ++
            ((bin (ρ - 1)).tail ++ P.tailW i)))⁻¹ 1)) = swap 0 1 (phase 0 (bin Z))) := by
    apply Finset.filter_congr
    intro k hk
    exact accC_iff hP hi (Finset.mem_range.mp hk) Z ρ
  rw [e]
  exact h

lemma exists_valid_accepted (hP : P.Good K)
    (hmix : ∀ M a w : ℕ, 1 ≤ M → M ≤ 9 ^ P.L →
      (∀ n ∈ Finset.Icc a (a + M * (K - 1)), (Collatz.L1216.bin n).length ≤ w) →
      ∀ x0 y0 : Fin 3, K ≤ 4 * ((Finset.range K).filter
        (fun k => Collatz.L1216.gWord (Collatz.L1216.padBin w (a + M * k)) x0 = y0)).card) :
    ∃ ω : ℕ → ℕ, P.Valid K ω ∧ P.L ≤ 4 * ((Finset.range P.L).filter
      (fun i => P.accC i (P.Zi ω i) (P.rho ω i) (ω i))).card := by
  classical
  obtain ⟨ω, hv, h⟩ := exists_many P.L K hP.hK
    (fun i ω => P.accC i (P.Zi ω i) (P.rho ω i) (ω i)) (by
      intro i hi ω hω
      have e : (Finset.range K).filter (fun x => P.accC i (P.Zi (Function.update ω i x) i)
            (P.rho (Function.update ω i x) i) (Function.update ω i x i)) =
          (Finset.range K).filter (fun x => P.accC i (P.Zi ω i) (P.rho ω i) x) := by
        apply Finset.filter_congr
        intro x hx
        obtain ⟨h1, h2⟩ := update_indep hP hω hi (Finset.mem_range.mp hx)
        simp only [h1, h2, Function.update_self]
      rw [e]
      exact accC_count hP hi hmix _ _)
  exact ⟨ω, hv, h⟩

end Par

namespace Par

variable {P : Par} {K : ℕ}

/-- The accepted endpoints give a strictly increasing chain of values along
the guarded path. -/
lemma accepted_lt (hP : P.Good K) {ω : ℕ → ℕ} (hω : P.Valid K ω)
    (hbig : P.Len * 2 ^ P.Cst + 2 ≤ 2 ^ P.N) {i i' : ℕ} (hi : i < P.L) (hi' : i' < P.L)
    (hii : i < i') (hacc : P.accC i' (P.Zi ω i') (P.rho ω i') (ω i')) :
    value (pt P.L (P.tt ω) (i + 1)) < value (pt P.L (P.tt ω) (i' + 1)) := by
  have hlow := accept hP hω hi' hacc
  have hup := value_le hP hω (e := i + 1) (by omega) (by omega)
  have hS : ∑ j ∈ Finset.range (i + 1), P.R j ≤ ∑ j ∈ Finset.range i', P.R j :=
    Finset.sum_le_sum_of_subset (Finset.range_mono (by omega))
  have hRi := sumR_closed (P := P) i'
  set S := ∑ j ∈ Finset.range (i + 1), P.R j with hSdef
  set S' := ∑ j ∈ Finset.range i', P.R j with hS'def
  set A := P.Len * 2 ^ P.Cst with hA
  have h1 : 1 + P.Len * 2 ^ (S + P.Cst) ≤ (A + 1) * 2 ^ S := by
    rw [pow_add, hA]
    have : 1 ≤ 2 ^ S := Nat.one_le_two_pow
    nlinarith
  have h2 : (A + 1) * 2 ^ S < 2 ^ P.N * 2 ^ S :=
    Nat.mul_lt_mul_of_pos_right (by omega) (by positivity)
  have h3 : 2 ^ P.N * 2 ^ S ≤ 2 ^ P.N * 2 ^ (2 * S') :=
    Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by norm_num) (by omega))
  have h4 : 2 ^ P.R i' = 2 ^ P.N * 2 ^ (2 * S') := by
    rw [← hRi, add_comm, pow_add]
  omega

end Par

theorem claim : statement := by
  intro H α _ U hU
  -- the number of stages and the sample size
  set cardU := hU.toFinset.card with hcardU
  set L := 4 * cardU + 4 with hL
  obtain ⟨K, hK1, hmixK⟩ := mixing (9 ^ L)
  set ℓ := 6 * (9 ^ L * K + 1) with hℓdef
  have hℓ : 2 * 9 ^ L * K ≤ 2 ^ ℓ := by
    have h1 := Nat.lt_two_pow_self (n := ℓ)
    have h2 : 2 * 9 ^ L * K = 2 * (9 ^ L * K) := by ring
    omega
  -- the heavy-length scale
  set Cst0 := (4 * L + 1) + (1 + L * (2 * ℓ + 4 * L)) + (9 + 3 * L) with hCst0
  set c0 := 1 + 2 * ℓ * L + (4 * L + 1) + (9 + 3 * L) with hc0
  obtain ⟨N1, hN1⟩ := exp_dom (3 ^ L * 2 ^ Cst0) (c0 * 2 ^ Cst0 + 2)
  set N' := max H N1 + 1 with hN'
  set N := 2 * 3 ^ L * N' with hN
  have h3L : 1 ≤ 3 ^ L := Nat.one_le_pow _ _ (by norm_num)
  have hNge : N' ≤ N := by
    rw [hN]; nlinarith
  have hHN : H ≤ N := by
    have : H ≤ N' := by rw [hN']; omega
    omega
  have hN1N : N1 ≤ N := by
    have : N1 ≤ N' := by rw [hN']; omega
    omega
  let P : Par := ⟨L, ℓ, N⟩
  have hP : P.Good K := by
    refine ⟨by show 1 ≤ L; omega, hK1, ⟨_, rfl⟩, hℓ, ⟨N', ?_⟩, by show 1 ≤ N; omega⟩
    show N = 2 * 3 ^ L * N'
    rfl
  have hbig : P.Len * 2 ^ P.Cst + 2 ≤ 2 ^ P.N := by
    have h1 : P.st P.L ≤ 1 + 2 * ℓ * L + N * 3 ^ L := Par.st_L_le (P := P)
    have h2 : P.Len ≤ c0 + 3 ^ L * N := by
      unfold Par.Len
      have : N * 3 ^ L = 3 ^ L * N := by ring
      show P.st P.L + (4 * L + 1) + (9 + 3 * L) ≤ c0 + 3 ^ L * N
      omega
    have h3 : P.Cst = Cst0 := rfl
    rw [h3]
    have h4 := hN1 N hN1N
    have h5 : P.Len * 2 ^ Cst0 ≤ (c0 + 3 ^ L * N) * 2 ^ Cst0 := Nat.mul_le_mul_right _ h2
    have h6 : (c0 + 3 ^ L * N) * 2 ^ Cst0 + 2 = 3 ^ L * 2 ^ Cst0 * N + (c0 * 2 ^ Cst0 + 2) := by
      ring
    show P.Len * 2 ^ Cst0 + 2 ≤ 2 ^ N
    omega
  -- a sample with many accepted windows
  obtain ⟨ω, hv, hcount⟩ := Par.exists_valid_accepted hP (hmixK K le_rfl)
  set Acc := (Finset.range P.L).filter
    (fun i => P.accC i (P.Zi ω i) (P.rho ω i) (ω i)) with hAcc
  have hcard : cardU + 1 ≤ Acc.card := by
    have : L ≤ 4 * Acc.card := hcount
    omega
  -- the number `t` of the sample
  have ht : H ≤ P.tt ω ∧ 1 ≤ P.tt ω := by
    obtain ⟨h1, _⟩ := Par.tt_lt hP hv
    have h2 := Par.N_le_st (P := P) (by show 1 ≤ L; omega)
    have h3 : P.st P.L < 2 ^ P.st P.L := Nat.lt_two_pow_self
    have hHN' : H ≤ P.N := hHN
    constructor <;> omega
  -- the chain of accepted endpoints
  have hm : Acc.card = Acc.card := rfl
  let emb := Acc.orderEmbOfFin hm
  let ε : ℕ → ℕ := fun a => if h : a < Acc.card then emb ⟨a, h⟩ else 0
  have hεmem : ∀ a < Acc.card, ε a ∈ Acc := by
    intro a ha
    simp only [ε, ha, ↓reduceDIte]
    exact Finset.orderEmbOfFin_mem Acc hm _
  have hεlt : ∀ a b, a < b → b < Acc.card → ε a < ε b := by
    intro a b hab hb
    have hab' := lt_trans hab hb
    simp only [ε, hb, hab', ↓reduceDIte]
    exact emb.strictMono (by exact Fin.mk_lt_mk.mpr hab)
  have hεL : ∀ a < Acc.card, ε a < L := fun a ha =>
    Finset.mem_range.mp (Finset.mem_filter.mp (hεmem a ha)).1
  refine no_lexWeak_of_chain H U value hU (Acc.card - 1) (by omega)
    (fun a => pt L (P.tt ω) (ε a + 1)) (fun a => 3 * (ε (a + 1) - ε a)) ?_ ?_
  · intro a ha
    have hlt := hεlt a (a + 1) (by omega) (by omega)
    have hL1 := hεL (a + 1) (by omega)
    have := chain_path H L (P.tt ω) ht.1 ht.2 (ε (a + 1) - ε a) (ε a + 1) (by omega) (by omega)
    rw [show ε a + 1 + (ε (a + 1) - ε a) = ε (a + 1) + 1 by omega] at this
    exact this
  · intro a ha
    have hlt := hεlt a (a + 1) (by omega) (by omega)
    have h2 := hεmem (a + 1) (by omega)
    exact Par.accepted_lt hP hv hbig (hεL a (by omega)) (hεL (a + 1) (by omega)) hlt
      (Finset.mem_filter.mp h2).2

end Collatz.L1217
