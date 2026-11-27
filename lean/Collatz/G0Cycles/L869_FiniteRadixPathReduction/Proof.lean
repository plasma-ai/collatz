/-
Collatz/G0Cycles/L869_FiniteRadixPathReduction/Proof.lean -- proof of
claim L869.

Wiki claim: wiki/theory/g0_cycles/L869_finite_radix_path_reduction (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Exact word evaluation: the displayed sum is the least-significant-first
  recursion `lval`, equal to `nl l / 2^L` for the integer numerator `nl`
  (`wordVal_eq_num`), with the append law `nl_append` and the digit law
  `wordVal_append_digit` (identity (2)).
* Uniqueness: equal-length digit lists whose numerators agree modulo
  `3^L` are equal (`nl_eq_of_dvd`, the mod-three digit forcing); padding
  with leading zeros gives injectivity of `[.]` on `W` (`wordVal_inj`).
* The partial halving rule: the carry table (`carryStep_spec`) and the
  telescoped identity (4) (`halveRun_spec`); an accepted run outputs the
  H target (`hEdge_of_halve`), and an H target forces the padded output
  and a zero terminal carry (`halve_of_hEdge`).
* The fractional rank: `rk w`, the 2-adic valuation of the numerator, is
  `R` (`rankR_eq`), and `[w]` is an integer exactly when `L ≤ rk w`
  (`isIntVal_iff`); A keeps `rk` (`rk_append_one`), H lowers it by
  `L + 1 - |v|` (`rk_hEdge`), and every edge from a noninteger word
  raises `L - rk` by one (`edge_frac`, `frac_from`).
* Path bound: the first non-A edge comes within `M + 1` edges and lowers
  the rank, so strong induction on the rank gives `(M+1)R+M`
  (`bound_aux`, `frac_bound`).
* Integer legality: a bounded-climb infinite path cannot visit a
  noninteger word (`infinite_int`), a cycle cannot either since `L - rk`
  would grow along it (`cycle_int`), and an edge between integer words
  is the actual shortcut step (`shortcutStep_of_int`).
* Canonical words: `rep n` lies in `W` with value `n`, its length is
  monotone, and the shortcut step of a positive integer is an edge
  between canonical words (`edge_rep`).
-/
import Collatz.G0Cycles.L869_FiniteRadixPathReduction.Statement
import Mathlib

namespace Collatz.L869

/-! Least-significant-first evaluation and numerators -/

/-- The value of a digit list read least significant digit first. -/
def lval : List ℕ → ℚ
  | [] => 0
  | d :: t => (d : ℚ) / 2 + 3 / 2 * lval t

/-- The numerator `2^L * lval l` of a digit list read least significant
digit first. -/
def nl : List ℕ → ℕ
  | [] => 0
  | d :: t => 2 ^ t.length * d + 3 * nl t

theorem sum_getD_eq_lval (l : List ℕ) :
    ∑ i ∈ Finset.range l.length, ((l.getD i 0 : ℕ) : ℚ) / 2 * (3 / 2) ^ i = lval l := by
  induction l with
  | nil => simp [lval]
  | cons d t ih =>
    rw [List.length_cons, Finset.sum_range_succ', lval, ← ih, Finset.mul_sum]
    simp only [List.getD_cons_succ, List.getD_cons_zero, pow_zero, mul_one]
    rw [add_comm]
    congr 1
    apply Finset.sum_congr rfl
    intro i _
    ring

theorem wordVal_eq_lval (w : List ℕ) : wordVal w = lval w.reverse := by
  have h := sum_getD_eq_lval w.reverse
  rw [List.length_reverse] at h
  exact h

theorem lval_eq_nl (l : List ℕ) : lval l = (nl l : ℚ) / 2 ^ l.length := by
  induction l with
  | nil => simp [lval, nl]
  | cons d t ih =>
    rw [lval, ih, nl, List.length_cons]
    push_cast
    field_simp
    ring

theorem nl_append (l l' : List ℕ) :
    nl (l ++ l') = 2 ^ l'.length * nl l + 3 ^ l.length * nl l' := by
  induction l with
  | nil => simp [nl]
  | cons d t ih =>
    simp only [List.cons_append, nl, List.length_append, List.length_cons, ih, pow_add,
      pow_succ]
    ring

theorem nl_replicate_zero (k : ℕ) : nl (List.replicate k 0) = 0 := by
  induction k with
  | zero => rfl
  | succ k ih => simp [List.replicate_succ, nl, ih]

/-- The numerator `2^L [w]` of a word. -/
def num (w : List ℕ) : ℕ :=
  nl w.reverse

theorem wordVal_eq_num (w : List ℕ) : wordVal w = (num w : ℚ) / 2 ^ w.length := by
  rw [wordVal_eq_lval, lval_eq_nl, List.length_reverse, num]

theorem num_pos {w : List ℕ} (hw : IsWord w) : 0 < num w := by
  obtain ⟨hne, -, hhd⟩ := hw
  obtain ⟨d, t, rfl⟩ := List.exists_cons_of_ne_nil hne
  have hd : d ≠ 0 := by simpa using hhd
  have h3 : 0 < 3 ^ t.reverse.length * d := Nat.mul_pos (by positivity) (Nat.pos_of_ne_zero hd)
  have : num (d :: t) = 2 * nl t.reverse + 3 ^ t.reverse.length * d := by
    simp [num, nl_append, nl]
  omega

theorem wordVal_pos {w : List ℕ} (hw : IsWord w) : 0 < wordVal w := by
  rw [wordVal_eq_num]
  have := num_pos hw
  positivity

theorem wordVal_append_digit (w : List ℕ) (d : ℕ) :
    wordVal (w ++ [d]) = (3 * wordVal w + d) / 2 := by
  rw [wordVal_eq_lval, wordVal_eq_lval, List.reverse_append]
  simp [lval]
  ring

theorem num_replicate_append (k : ℕ) (v : List ℕ) :
    num (List.replicate k 0 ++ v) = 2 ^ k * num v := by
  simp only [num, List.reverse_append, List.reverse_replicate, nl_append, nl_replicate_zero,
    List.length_replicate]
  ring

theorem wordVal_replicate_append (k : ℕ) (v : List ℕ) :
    wordVal (List.replicate k 0 ++ v) = wordVal v := by
  rw [wordVal_eq_num, wordVal_eq_num, num_replicate_append, List.length_append,
    List.length_replicate, pow_add]
  push_cast
  have h1 : (2 : ℚ) ^ k ≠ 0 := by positivity
  have h2 : (2 : ℚ) ^ v.length ≠ 0 := by positivity
  field_simp

/-! Words -/

theorem isWord_append {w : List ℕ} (hw : IsWord w) {d : ℕ} (hd : d < 3) :
    IsWord (w ++ [d]) := by
  obtain ⟨hne, hdig, hhd⟩ := hw
  obtain ⟨a, t, rfl⟩ := List.exists_cons_of_ne_nil hne
  refine ⟨by simp, ?_, by simpa using hhd⟩
  intro e he
  rcases List.mem_append.mp he with h | h
  · exact hdig e h
  · simp at h; omega

theorem isWord_of_edge {w v : List ℕ} (h : Edge w v) : IsWord v := by
  rcases h with ⟨hw, rfl⟩ | ⟨-, hv, -⟩
  · exact isWord_append hw (by norm_num)
  · exact hv

theorem not_aEdge_of_hEdge {w v : List ℕ} (h : HEdge w v) : ¬ AEdge w v := by
  rintro ⟨-, rfl⟩
  have := h.2.2.1
  simp at this

/-! Uniqueness: mod-three digit forcing -/

theorem nl_eq_of_dvd : ∀ l l' : List ℕ, l.length = l'.length → (∀ d ∈ l, d < 3) →
    (∀ d ∈ l', d < 3) → (3 : ℤ) ^ l.length ∣ (nl l : ℤ) - nl l' → l = l'
  | [], [], _, _, _, _ => rfl
  | [], _ :: _, h, _, _, _ => by simp at h
  | _ :: _, [], h, _, _, _ => by simp at h
  | d :: t, d' :: t', hlen, hl, hl', hdvd => by
    have hlen' : t.length = t'.length := by simpa using hlen
    have hd : d < 3 := hl d (by simp)
    have hd' : d' < 3 := hl' d' (by simp)
    simp only [nl, List.length_cons] at hdvd
    rw [← hlen'] at hdvd
    push_cast at hdvd
    have h3 : (3 : ℤ) ∣ 2 ^ t.length * ((d : ℤ) - d') := by
      have h1 : (3 : ℤ) ∣ 3 ^ (t.length + 1) := dvd_pow_self 3 (by omega)
      have h2 := h1.trans hdvd
      have h4 : (3 : ℤ) ∣ 3 * ((nl t : ℤ) - nl t') := dvd_mul_right 3 _
      have := dvd_sub h2 h4
      convert this using 1
      ring
    have hc : IsCoprime (3 : ℤ) (2 ^ t.length) := by
      apply IsCoprime.pow_right
      rw [Int.isCoprime_iff_gcd_eq_one]
      rfl
    have h5 : (3 : ℤ) ∣ (d : ℤ) - d' := hc.dvd_of_dvd_mul_left h3
    have hdd : d = d' := by omega
    subst hdd
    have h6 : (3 : ℤ) ^ t.length ∣ (nl t : ℤ) - nl t' := by
      have : (3 : ℤ) * 3 ^ t.length ∣ 3 * ((nl t : ℤ) - nl t') := by
        convert hdvd using 1 <;> ring
      exact (mul_dvd_mul_iff_left (by norm_num)).mp this
    rw [nl_eq_of_dvd t t' hlen' (fun e he => hl e (by simp [he]))
      (fun e he => hl' e (by simp [he])) h6]

theorem replicate_append_eq {k : ℕ} {v v' : List ℕ} (h : List.replicate k 0 ++ v = v')
    (hv' : v'.headI ≠ 0) : k = 0 := by
  cases k with
  | zero => rfl
  | succ k =>
    subst h
    simp [List.replicate_succ] at hv'

theorem wordVal_inj_of_le {v v' : List ℕ} (hv : IsWord v) (hv' : IsWord v')
    (hle : v.length ≤ v'.length) (h : wordVal v = wordVal v') : v = v' := by
  obtain ⟨k, hk⟩ : ∃ k, v'.length = v.length + k := ⟨v'.length - v.length, by omega⟩
  have hnum : num v' = 2 ^ k * num v := by
    rw [wordVal_eq_num, wordVal_eq_num, hk, pow_add] at h
    have h2 : (2 : ℚ) ^ v.length ≠ 0 := by positivity
    have h3 : (2 : ℚ) ^ k ≠ 0 := by positivity
    have : (num v' : ℚ) = 2 ^ k * num v := by
      field_simp at h
      linarith
    exact_mod_cast this
  have hlen : (List.replicate k 0 ++ v).length = v'.length := by simp [hk]; omega
  have hnu : num (List.replicate k 0 ++ v) = num v' := by rw [num_replicate_append, hnum]
  have hrev : (List.replicate k 0 ++ v).reverse = v'.reverse := by
    refine nl_eq_of_dvd _ _ (by rw [List.length_reverse, List.length_reverse, hlen]) ?_ ?_ ?_
    · intro d hd
      rw [List.mem_reverse, List.mem_append] at hd
      rcases hd with hd | hd
      · rw [List.eq_of_mem_replicate hd]; norm_num
      · exact hv.2.1 d hd
    · intro d hd
      exact hv'.2.1 d (List.mem_reverse.mp hd)
    · show (3 : ℤ) ^ _ ∣ ((num (List.replicate k 0 ++ v) : ℕ) : ℤ) - (num v' : ℕ)
      rw [hnu, sub_self]
      exact dvd_zero _
  have huv : List.replicate k 0 ++ v = v' := List.reverse_injective hrev
  have hk0 : k = 0 := replicate_append_eq huv hv'.2.2
  subst hk0
  simpa using huv

theorem wordVal_inj {v v' : List ℕ} (hv : IsWord v) (hv' : IsWord v')
    (h : wordVal v = wordVal v') : v = v' := by
  rcases le_total v.length v'.length with hle | hle
  · exact wordVal_inj_of_le hv hv' hle h
  · exact (wordVal_inj_of_le hv' hv hle h.symm).symm

/-! The partial halving rule -/

theorem carryStep_spec {c a : ℕ} (hc : c < 3) (ha : a < 3) :
    (carryStep c a).1 < 3 ∧ (carryStep c a).2 < 3 ∧
      a + 3 * (carryStep c a).2 = 2 * (carryStep c a).1 + 2 * c := by
  simp only [carryStep]
  omega

theorem halveRun_spec : ∀ (l : List ℕ) (c : ℕ), c < 3 → (∀ d ∈ l, d < 3) →
    (halveRun c l).1.length = l.length ∧ (∀ b ∈ (halveRun c l).1, b < 3) ∧
      (halveRun c l).2 < 3 ∧
      (nl l : ℤ) + 3 ^ l.length * (halveRun c l).2 =
        2 * nl (halveRun c l).1 + c * 2 ^ l.length
  | [], c, hc, _ => by simp [halveRun, nl, hc]
  | a :: t, c, hc, hl => by
    have ha : a < 3 := hl a (by simp)
    obtain ⟨hb, hc', hloc⟩ := carryStep_spec hc ha
    obtain ⟨ihlen, ihdig, ihc, ihid⟩ :=
      halveRun_spec t (carryStep c a).2 hc' (fun d hd => hl d (by simp [hd]))
    refine ⟨by simp [halveRun, ihlen], ?_, by simpa [halveRun] using ihc, ?_⟩
    · intro b hbm
      simp only [halveRun, List.mem_cons] at hbm
      rcases hbm with rfl | hbm
      · exact hb
      · exact ihdig b hbm
    · simp only [halveRun, nl, List.length_cons, ihlen]
      push_cast
      have hloc' : (a : ℤ) + 3 * (carryStep c a).2 = 2 * (carryStep c a).1 + 2 * c := by
        exact_mod_cast hloc
      linear_combination 3 * ihid + 2 ^ t.length * hloc'

theorem dropWhile_spec : ∀ m : List ℕ, ∃ k, m = List.replicate k 0 ++ m.dropWhile (· == 0) ∧
    (m.dropWhile (· == 0) = [] ∨ (m.dropWhile (· == 0)).headI ≠ 0)
  | [] => ⟨0, by simp⟩
  | d :: t => by
    by_cases hd : d = 0
    · subst hd
      obtain ⟨k, hk, hh⟩ := dropWhile_spec t
      refine ⟨k + 1, ?_, ?_⟩
      · simp only [List.dropWhile_cons, beq_self_eq_true, ite_true, List.replicate_succ,
          List.cons_append]
        exact congrArg (List.cons 0) hk
      · simpa [List.dropWhile_cons] using hh
    · refine ⟨0, ?_, ?_⟩ <;> simp [hd]

theorem dropWhile_replicate_append (k : ℕ) {v : List ℕ} (hv : v.headI ≠ 0) :
    (List.replicate k 0 ++ v).dropWhile (· == 0) = v := by
  induction k with
  | zero =>
    obtain ⟨d, t, rfl⟩ : ∃ d t, v = d :: t := by
      cases v with
      | nil => simp at hv
      | cons d t => exact ⟨d, t, rfl⟩
    have hd : d ≠ 0 := by simpa using hv
    simp [hd]
  | succ k ih =>
    simp only [List.replicate_succ, List.cons_append, List.dropWhile_cons, beq_self_eq_true,
      ite_true]
    exact ih

theorem hEdge_of_halve {w v : List ℕ} (hw : IsWord w) (h : halve w = some v) : HEdge w v := by
  unfold halve at h
  split_ifs at h with hc
  obtain ⟨hlen, hdig, -, hid⟩ :=
    halveRun_spec w.reverse 0 (by norm_num) (fun d hd => hw.2.1 d (List.mem_reverse.mp hd))
  set out := (halveRun 0 w.reverse).1 with hout
  have hv : out.reverse.dropWhile (· == 0) = v := Option.some.inj h
  obtain ⟨k, hk, hh⟩ := dropWhile_spec out.reverse
  rw [hv] at hk hh
  have hnum : num w = 2 * nl out := by
    rw [hc] at hid
    have : (nl w.reverse : ℤ) = 2 * nl out := by simpa using hid
    show nl w.reverse = 2 * nl out
    exact_mod_cast this
  have hval : wordVal v = wordVal w / 2 := by
    have h1 : wordVal out.reverse = wordVal v := by
      rw [hk, wordVal_replicate_append]
    rw [← h1, wordVal_eq_num, wordVal_eq_num, hnum, num, List.reverse_reverse,
      List.length_reverse, hlen, List.length_reverse]
    push_cast
    ring
  have hne : v ≠ [] := by
    rintro rfl
    have h1 := wordVal_pos hw
    have h2 : wordVal ([] : List ℕ) = 0 := by simp [wordVal]
    rw [h2] at hval
    linarith
  have hlenv : v.length ≤ w.length := by
    have := congrArg List.length hk
    simp only [List.length_append, List.length_replicate, List.length_reverse, hlen] at this
    omega
  refine ⟨hw, ⟨hne, ?_, hh.resolve_left hne⟩, hlenv, hval⟩
  intro d hd
  have : d ∈ out.reverse := by rw [hk]; exact List.mem_append_right _ hd
  exact hdig d (List.mem_reverse.mp this)

theorem halve_of_hEdge {w v : List ℕ} (h : HEdge w v) : halve w = some v := by
  obtain ⟨hw, hv, hle, hval⟩ := h
  obtain ⟨hlen, hdig, -, hid⟩ :=
    halveRun_spec w.reverse 0 (by norm_num) (fun d hd => hw.2.1 d (List.mem_reverse.mp hd))
  set out := (halveRun 0 w.reverse).1 with hout
  set cf := (halveRun 0 w.reverse).2 with hcf
  set k := w.length - v.length with hk
  set u := List.replicate k 0 ++ v with hu
  have hulen : u.length = w.length := by simp [hu, hk]; omega
  have hnum : num w = 2 * num u := by
    rw [hu, num_replicate_append]
    rw [wordVal_eq_num, wordVal_eq_num] at hval
    have e : w.length = v.length + k := by omega
    rw [e, pow_add] at hval
    have h2 : (2 : ℚ) ^ v.length ≠ 0 := by positivity
    have h3 : (2 : ℚ) ^ k ≠ 0 := by positivity
    have : (num w : ℚ) = 2 * (2 ^ k * num v) := by
      field_simp at hval
      linarith
    exact_mod_cast this
  rw [List.length_reverse] at hid hlen
  have hid' : (num w : ℤ) + 3 ^ w.length * cf = 2 * nl out := by
    simpa [num] using hid
  have hdvd : (3 : ℤ) ^ w.length ∣ 2 * ((nl out : ℤ) - nl u.reverse) :=
    ⟨cf, by
      have : (num u : ℤ) = nl u.reverse := rfl
      rw [← this]
      have : (num w : ℤ) = 2 * num u := by exact_mod_cast hnum
      linarith⟩
  have hc : IsCoprime ((3 : ℤ) ^ w.length) 2 := by
    apply IsCoprime.pow_left
    rw [Int.isCoprime_iff_gcd_eq_one]
    rfl
  have hdvd' : (3 : ℤ) ^ w.length ∣ (nl out : ℤ) - nl u.reverse :=
    hc.dvd_of_dvd_mul_left hdvd
  have hou : out = u.reverse := by
    refine nl_eq_of_dvd _ _ (by simp [hlen, hulen]) hdig ?_ ?_
    · intro d hd
      rw [List.mem_reverse, hu, List.mem_append] at hd
      rcases hd with hd | hd
      · rw [List.eq_of_mem_replicate hd]; norm_num
      · exact hv.2.1 d hd
    · rw [hlen]; exact hdvd'
  have hcf0 : cf = 0 := by
    have : (3 : ℤ) ^ w.length * cf = 0 := by
      have : (num u : ℤ) = nl u.reverse := rfl
      have h5 : (num w : ℤ) = 2 * num u := by exact_mod_cast hnum
      rw [hou] at hid'
      linarith
    have h3 : (3 : ℤ) ^ w.length ≠ 0 := by positivity
    have := (mul_eq_zero.mp this).resolve_left h3
    exact_mod_cast this
  unfold halve
  split_ifs with hx
  · rw [← hout, hou, List.reverse_reverse, hu]
    exact congrArg some (dropWhile_replicate_append k hv.2.2)
  · exact absurd hcf0 hx

/-! The fractional rank -/

/-- The 2-adic valuation of the numerator; it equals `R = L - s`. -/
def rk (w : List ℕ) : ℕ :=
  padicValNat 2 (num w)

theorem padicValRat_wordVal {w : List ℕ} (hw : IsWord w) :
    padicValRat 2 (wordVal w) = (rk w : ℤ) - w.length := by
  have h0 : (num w : ℚ) ≠ 0 := by exact_mod_cast (num_pos hw).ne'
  have hp : padicValRat 2 ((2 : ℚ) ^ w.length) = w.length := by
    rw [show (2 : ℚ) ^ w.length = ((2 ^ w.length : ℕ) : ℚ) by push_cast; rfl,
      padicValRat.of_nat, padicValNat.prime_pow]
  rw [wordVal_eq_num, padicValRat.div h0 (by positivity), padicValRat.of_nat, hp]
  rfl

theorem rankR_eq {w : List ℕ} (hw : IsWord w) : rankR w = rk w := by
  rw [rankR, sExp, padicValRat_wordVal hw]
  ring

theorem two_pow_dvd_num_iff {w : List ℕ} (hw : IsWord w) :
    2 ^ w.length ∣ num w ↔ w.length ≤ rk w :=
  padicValNat_dvd_iff_le (num_pos hw).ne'

theorem isIntVal_iff {w : List ℕ} (hw : IsWord w) :
    IsIntVal (wordVal w) ↔ w.length ≤ rk w := by
  rw [← two_pow_dvd_num_iff hw]
  constructor
  · rintro ⟨z, hz⟩
    rw [wordVal_eq_num] at hz
    have h2 : (2 : ℚ) ^ w.length ≠ 0 := by positivity
    have : ((num w : ℤ) : ℚ) = ((z * 2 ^ w.length : ℤ) : ℚ) := by
      push_cast
      field_simp at hz
      linarith
    have h3 : (num w : ℤ) = z * 2 ^ w.length := by exact_mod_cast this
    exact Int.natCast_dvd_natCast.mp ⟨z, by rw [h3]; push_cast; ring⟩
  · rintro ⟨q, hq⟩
    refine ⟨q, ?_⟩
    rw [wordVal_eq_num, hq]
    push_cast
    have h2 : (2 : ℚ) ^ w.length ≠ 0 := by positivity
    field_simp

theorem exists_nat_of_int {w : List ℕ} (hw : IsWord w) (h : w.length ≤ rk w) :
    ∃ m : ℕ, wordVal w = m := by
  obtain ⟨q, hq⟩ := (two_pow_dvd_num_iff hw).mpr h
  refine ⟨q, ?_⟩
  rw [wordVal_eq_num, hq]
  push_cast
  have h2 : (2 : ℚ) ^ w.length ≠ 0 := by positivity
  field_simp

theorem padicValNat_two_pow_mul_odd (r m : ℕ) (hm : Odd m) : padicValNat 2 (2 ^ r * m) = r := by
  have hm0 : m ≠ 0 := by rintro rfl; simp at hm
  have hnd : ¬ 2 ∣ m := fun h => (Nat.not_even_iff_odd.mpr hm) (even_iff_two_dvd.mpr h)
  rw [padicValNat.mul (by positivity) hm0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hnd, add_zero]

theorem num_append_one (w : List ℕ) : num (w ++ [1]) = 2 ^ w.length + 3 * num w := by
  simp [num, nl]

theorem rk_append_one {w : List ℕ} (hw : IsWord w) (h : rk w < w.length) :
    rk (w ++ [1]) = rk w := by
  obtain ⟨r, m, hm, hnm⟩ := Nat.exists_eq_two_pow_mul_odd (num_pos hw).ne'
  have hr : rk w = r := by rw [rk, hnm, padicValNat_two_pow_mul_odd r m hm]
  rw [hr] at h ⊢
  have e : num (w ++ [1]) = 2 ^ r * (2 ^ (w.length - r) + 3 * m) := by
    rw [num_append_one, hnm, mul_add, ← pow_add, Nat.add_sub_cancel' h.le]
    ring
  have hev : Even (2 ^ (w.length - r)) := Nat.even_pow.mpr ⟨even_two, by omega⟩
  have hodd : Odd (3 * m) := Odd.mul (by decide) hm
  rw [rk, e, padicValNat_two_pow_mul_odd r _ (hev.add_odd hodd)]

theorem num_hEdge {w v : List ℕ} (h : HEdge w v) :
    num w = 2 ^ (w.length + 1 - v.length) * num v := by
  obtain ⟨hw, hv, hle, hval⟩ := h
  rw [wordVal_eq_num, wordVal_eq_num] at hval
  have e : w.length = v.length + (w.length + 1 - v.length) - 1 := by omega
  have h2 : (2 : ℚ) ^ v.length ≠ 0 := by positivity
  have h3 : (2 : ℚ) ^ w.length ≠ 0 := by positivity
  have e2 : (2 : ℚ) ^ w.length * 2 = 2 ^ v.length * 2 ^ (w.length + 1 - v.length) := by
    rw [← pow_succ, ← pow_add]
    congr 1
    omega
  have : (num w : ℚ) = 2 ^ (w.length + 1 - v.length) * num v := by
    have h4 : (num v : ℚ) * (2 ^ w.length * 2) = num w * 2 ^ v.length := by
      field_simp at hval
      linarith
    rw [e2] at h4
    have h5 : (2 : ℚ) ^ v.length * ((num w : ℚ) - 2 ^ (w.length + 1 - v.length) * num v) = 0 := by
      linarith
    have := (mul_eq_zero.mp h5).resolve_left h2
    linarith
  exact_mod_cast this

theorem rk_hEdge {w v : List ℕ} (h : HEdge w v) :
    rk w = rk v + (w.length + 1 - v.length) := by
  rw [rk, rk, num_hEdge h, padicValNat.mul (by positivity) (num_pos h.2.1).ne',
    padicValNat.prime_pow]
  ring

theorem edge_frac {w v : List ℕ} (he : Edge w v) (hw : rk w < w.length) :
    rk v < v.length ∧ rk v ≤ rk w ∧ (¬ AEdge w v → rk v < rk w) ∧
      (v.length : ℤ) - rk v = (w.length : ℤ) - rk w + 1 := by
  rcases he with ⟨hw', rfl⟩ | hH
  · have := rk_append_one hw' hw
    simp only [List.length_append, List.length_singleton, this]
    refine ⟨by omega, le_rfl, fun h => absurd ⟨hw', rfl⟩ h, by push_cast; ring⟩
  · have := rk_hEdge hH
    have hle := hH.2.2.1
    refine ⟨by omega, by omega, fun _ => by omega, by omega⟩

theorem frac_from {p : ℕ → List ℕ} {n : ℕ} (hp : IsPath p n) {i : ℕ}
    (hi : rk (p i) < (p i).length) :
    ∀ k, i + k ≤ n → rk (p (i + k)) < (p (i + k)).length ∧
      ((p (i + k)).length : ℤ) - rk (p (i + k)) = ((p i).length : ℤ) - rk (p i) + k
  | 0, _ => ⟨hi, by simp⟩
  | k + 1, hk => by
    obtain ⟨h1, h2⟩ := frac_from hp hi k (by omega)
    obtain ⟨h3, -, -, h4⟩ := edge_frac (hp (i + k) (by omega)) h1
    rw [← add_assoc]
    refine ⟨h3, ?_⟩
    push_cast
    linarith

/-! The path bound -/

theorem bound_aux (M R : ℕ) : ∀ (r : ℕ → ℕ) (B : ℕ → Prop) (n : ℕ), r 0 = R →
    (∀ i < n, r (i + 1) ≤ r i) → (∀ i < n, B i → r (i + 1) < r i) →
    (∀ i, i + M + 1 ≤ n → ∃ j, i ≤ j ∧ j ≤ i + M ∧ B j) → n ≤ (M + 1) * R + M := by
  induction R using Nat.strong_induction_on with
  | _ R ih =>
  intro r B n h0 hmono hB hwin
  by_cases hn : n ≤ M
  · have : 0 ≤ (M + 1) * R := Nat.zero_le _
    omega
  obtain ⟨j, -, hjM, hj⟩ := hwin 0 (by omega)
  have hjn : j < n := by omega
  have hrj : ∀ k ≤ j, r k ≤ r 0 := by
    intro k hk
    induction k with
    | zero => exact le_rfl
    | succ k ihk => exact (hmono k (by omega)).trans (ihk (by omega))
  have hlt : r (j + 1) < R := by
    have := hB j hjn hj
    have := hrj j le_rfl
    omega
  have hrec := ih (r (j + 1)) hlt (fun i => r (i + (j + 1))) (fun i => B (i + (j + 1)))
    (n - (j + 1)) (by simp)
    (fun i hi => by
      have := hmono (i + (j + 1)) (by omega)
      rw [show i + 1 + (j + 1) = i + (j + 1) + 1 by omega]
      exact this)
    (fun i hi hBi => by
      have := hB (i + (j + 1)) (by omega) hBi
      rw [show i + 1 + (j + 1) = i + (j + 1) + 1 by omega]
      exact this)
    (fun i hi => by
      obtain ⟨j', hj1, hj2, hj'⟩ := hwin (i + (j + 1)) (by omega)
      refine ⟨j' - (j + 1), by omega, by omega, ?_⟩
      show B (j' - (j + 1) + (j + 1))
      rw [Nat.sub_add_cancel (by omega)]
      exact hj')
  have hmul : (M + 1) * r (j + 1) + (M + 1) ≤ (M + 1) * R := by
    have := Nat.mul_le_mul_left (M + 1) (show r (j + 1) + 1 ≤ R by omega)
    linarith
  omega

theorem frac_bound {M : ℕ} {p : ℕ → List ℕ} {n : ℕ} (hp : IsPath p n)
    (h0 : rk (p 0) < (p 0).length) (hc : ClimbBounded M p n) :
    n ≤ (M + 1) * rk (p 0) + M := by
  have hf : ∀ i ≤ n, rk (p i) < (p i).length := fun i hi => by
    simpa using (frac_from hp h0 i (by omega)).1
  refine bound_aux M (rk (p 0)) (fun i => rk (p i)) (fun j => ¬ AEdge (p j) (p (j + 1))) n rfl
    ?_ ?_ hc
  · intro i hi
    exact (edge_frac (hp i hi) (hf i hi.le)).2.1
  · intro i hi hB
    exact (edge_frac (hp i hi) (hf i hi.le)).2.2.1 hB

/-! Integer legality -/

theorem shortcutStep_of_int {w v : List ℕ} (he : Edge w v) {m : ℕ} (hm : wordVal w = m)
    {m' : ℕ} (hm' : wordVal v = m') : ShortcutStep w v := by
  refine ⟨m, hm, ?_⟩
  rcases he with ⟨hw, rfl⟩ | hH
  · have hm'' := hm'
    rw [wordVal_append_digit, hm] at hm'
    have h1 : 3 * m + 1 = 2 * m' := by
      have : (3 * (m : ℚ) + 1) = 2 * m' := by linarith
      exact_mod_cast this
    have hodd : m % 2 = 1 := by omega
    refine ⟨?_, iff_of_true ⟨hw, rfl⟩ hodd⟩
    rw [hm'', collatzT_of_odd hodd, show (3 * m + 1) / 2 = m' by omega]
  · have hval := hH.2.2.2
    rw [hm, hm'] at hval
    have h1 : m = 2 * m' := by
      have : (m : ℚ) = 2 * m' := by linarith
      exact_mod_cast this
    have hev : m % 2 = 0 := by omega
    refine ⟨?_, iff_of_false (not_aEdge_of_hEdge hH) (by omega)⟩
    rw [hm', collatzT_of_even hev, show m / 2 = m' by omega]

theorem infinite_int {p : ℕ → List ℕ} (hp : ∀ i, Edge (p i) (p (i + 1))) {M : ℕ}
    (hM : ∀ i, ∃ j, i ≤ j ∧ j ≤ i + M ∧ ¬ AEdge (p j) (p (j + 1))) (i : ℕ) :
    (p i).length ≤ rk (p i) := by
  by_contra h
  rw [not_le] at h
  have hq : IsPath (fun k => p (i + k)) ((M + 1) * rk (p i) + M + 1) := fun k _ => by
    show Edge (p (i + k)) (p (i + (k + 1)))
    rw [← add_assoc]
    exact hp (i + k)
  have hcq : ClimbBounded M (fun k => p (i + k)) ((M + 1) * rk (p i) + M + 1) := by
    intro k _
    obtain ⟨j, hj1, hj2, hj⟩ := hM (i + k)
    refine ⟨j - i, by omega, by omega, ?_⟩
    show ¬ AEdge (p (i + (j - i))) (p (i + (j - i + 1)))
    rw [show i + (j - i) = j by omega, show i + (j - i + 1) = j + 1 by omega]
    exact hj
  have := frac_bound hq (by simpa using h) hcq
  simp only [add_zero] at this
  omega

theorem cycle_int {p : ℕ → List ℕ} {n : ℕ} (hn : 0 < n) (hp : IsPath p n) (hc : p n = p 0)
    {i : ℕ} (hi : i ≤ n) : (p i).length ≤ rk (p i) := by
  by_contra h
  rw [not_le] at h
  have h1 := (frac_from hp h (n - i) (by omega)).1
  rw [show i + (n - i) = n by omega, hc] at h1
  have h2 := (frac_from hp h1 n (by omega)).2
  rw [zero_add, hc] at h2
  omega

theorem isWord_of_path {p : ℕ → List ℕ} {n : ℕ} (hn : 0 < n) (hp : IsPath p n) {i : ℕ}
    (hi : i ≤ n) : IsWord (p i) := by
  rcases Nat.lt_or_ge i n with h | h
  · exact (hp i h).elim (fun h => h.1) (fun h => h.1)
  · obtain rfl : i = n := by omega
    have := isWord_of_edge (hp (i - 1) (by omega))
    rwa [Nat.sub_add_cancel hn] at this

/-! Canonical words -/

theorem rep_pos {n : ℕ} (hn : 0 < n) : rep n = rep (2 * n / 3) ++ [2 * n % 3] := by
  rw [rep]
  split_ifs with h
  · omega
  · rfl

theorem rep_zero : rep 0 = [] := by
  rw [rep]
  simp

theorem wordVal_rep (n : ℕ) : wordVal (rep n) = n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · rw [rep_zero]; simp [wordVal]
  · rw [rep_pos hn, wordVal_append_digit, ih _ (by omega)]
    have : 3 * (2 * n / 3) + 2 * n % 3 = 2 * n := Nat.div_add_mod _ _
    have h : (3 * ((2 * n / 3 : ℕ) : ℚ) + ((2 * n % 3 : ℕ) : ℚ)) = 2 * n := by
      exact_mod_cast this
    rw [h]
    ring

theorem isWord_rep {n : ℕ} (hn : 0 < n) : IsWord (rep n) := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
  rw [rep_pos hn]
  rcases Nat.eq_zero_or_pos (2 * n / 3) with h0 | h0
  · have : n = 1 := by omega
    subst this
    rw [rep_zero]
    refine ⟨by simp, ?_, by simp⟩
    intro d hd
    simp at hd
    omega
  · exact isWord_append (ih _ (by omega) h0) (Nat.mod_lt _ (by norm_num))

theorem length_rep_mono : ∀ b a : ℕ, a ≤ b → (rep a).length ≤ (rep b).length := by
  intro b
  induction b using Nat.strong_induction_on with
  | _ b ih =>
  intro a hab
  rcases Nat.eq_zero_or_pos a with rfl | ha
  · rw [rep_zero]; simp
  · rw [rep_pos ha, rep_pos (by omega : 0 < b), List.length_append, List.length_append]
    have := ih (2 * b / 3) (by omega) (2 * a / 3) (by omega)
    simp only [List.length_singleton]
    omega

theorem edge_rep {m : ℕ} (hm : 0 < m) : Edge (rep m) (rep (collatzT m)) := by
  rcases Nat.mod_two_eq_zero_or_one m with hev | hodd
  · rw [collatzT_of_even hev]
    right
    refine ⟨isWord_rep hm, isWord_rep (by omega), length_rep_mono m (m / 2) (by omega), ?_⟩
    rw [wordVal_rep, wordVal_rep]
    have : ((m / 2 : ℕ) : ℚ) * 2 = m := by exact_mod_cast (by omega : m / 2 * 2 = m)
    linarith
  · rw [collatzT_of_odd hodd]
    left
    refine ⟨isWord_rep hm, ?_⟩
    symm
    apply wordVal_inj (isWord_append (isWord_rep hm) (by norm_num)) (isWord_rep (by omega))
    rw [wordVal_append_digit, wordVal_rep, wordVal_rep]
    have : ((3 * m + 1) / 2 : ℕ) * (2 : ℚ) = 3 * m + 1 := by
      exact_mod_cast (by omega : (3 * m + 1) / 2 * 2 = 3 * m + 1)
    push_cast
    linarith

/-! The claim -/

theorem claim : statement := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro w v v' h h'
    exact Option.some.inj ((halve_of_hEdge h).symm.trans (halve_of_hEdge h'))
  · intro w hw v
    exact ⟨halve_of_hEdge, hEdge_of_halve hw⟩
  · intro w hw _
    rw [rankR_eq hw]
    exact_mod_cast Nat.zero_le _
  · intro w hw hfrac
    have h : rk w < w.length := by rw [isIntVal_iff hw] at hfrac; omega
    have hw1 := isWord_append hw (by norm_num : 1 < 3)
    have hr := rk_append_one hw h
    refine ⟨?_, ?_⟩
    · rw [isIntVal_iff hw1, hr]
      simp only [List.length_append, List.length_singleton]
      omega
    · rw [rankR_eq hw1, rankR_eq hw, hr]
  · intro w v hH hfrac
    have h : rk w < w.length := by rw [isIntVal_iff hH.1] at hfrac; omega
    obtain ⟨h1, -, h3, -⟩ := edge_frac (Or.inr hH) h
    refine ⟨by rw [isIntVal_iff hH.2.1]; omega, ?_⟩
    rw [rankR_eq hH.1, rankR_eq hH.2.1]
    have := h3 (not_aEdge_of_hEdge hH)
    omega
  · intro M w hw hfrac p n hp0 hp hc
    have h : rk w < w.length := by rw [isIntVal_iff hw] at hfrac; omega
    have := frac_bound hp (by rw [hp0]; exact h) hc
    rw [hp0] at this
    rw [rankR_eq hw]
    exact_mod_cast this
  · intro p hp ⟨M, hM⟩ i
    have hwi : IsWord (p i) := (hp i).elim (fun h => h.1) (fun h => h.1)
    have hwi1 : IsWord (p (i + 1)) := isWord_of_edge (hp i)
    obtain ⟨m, hm⟩ := exists_nat_of_int hwi (infinite_int hp hM i)
    obtain ⟨m', hm'⟩ := exists_nat_of_int hwi1 (infinite_int hp hM (i + 1))
    exact shortcutStep_of_int (hp i) hm hm'
  · intro p n hn hp hc i hi
    obtain ⟨m, hm⟩ := exists_nat_of_int (isWord_of_path hn hp hi.le) (cycle_int hn hp hc hi.le)
    obtain ⟨m', hm'⟩ := exists_nat_of_int (isWord_of_path hn hp (show i + 1 ≤ n by omega))
      (cycle_int hn hp hc (show i + 1 ≤ n by omega))
    exact shortcutStep_of_int (hp i hi) hm hm'
  · intro x n hn hx hxn
    have hpos : ∀ i ≤ n, 0 < x i := by
      intro i hi
      rcases Nat.lt_or_ge i n with h | h
      · exact (hx i h).1
      · obtain rfl : i = n := by omega
        rw [hxn]
        exact (hx 0 hn).1
    refine ⟨fun i hi => ⟨isWord_rep (hpos i hi), wordVal_rep _⟩, ?_, by rw [hxn]⟩
    intro i hi
    show Edge (rep (x i)) (rep (x (i + 1)))
    rw [(hx i hi).2]
    exact edge_rep (hx i hi).1

end Collatz.L869
