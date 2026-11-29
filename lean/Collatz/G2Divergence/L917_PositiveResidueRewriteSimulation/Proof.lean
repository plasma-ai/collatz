/-
Collatz/G2Divergence/L917_PositiveResidueRewriteSimulation/Proof.lean -- proof of claim L917.

Wiki claim: wiki/theory/g2_divergence/L917_positive_residue_rewrite_simulation (see
Statement.lean for the statement transcription; the card's _proof.md page carries the prose
proof this module renders).

Proof route:

* Digit calculus: validity and value of a digit list split along
  concatenation (`digitsFrom_append`); a valid word is `L ds R`, and
  rule occurrences in it split the digit list (`split_noLR`,
  `split_left`, `split_term`).
* Rule identities: exchanges, left rules and terminal rules preserve
  validity; exchanges and left rules preserve value; terminal rules
  realize `T` (`aux_step`, `term_step_info`); the guard `2q+1 != -1`
  is the exclusion of the two residues (`odd_guard_iff`).
* Counting the 8M+1 rules: the rule set is the injective image of a
  sum type (`ruleCount_holds`).
* Auxiliary rank: an exchange lowers the inversion count and a left
  rule lowers the trit count (`aux_rank`), so auxiliary rewriting
  terminates (`aux_terminates`).
* Simulation: a good word (valid, with value orbit avoiding -1 and one)
  has a rule successor that is again good (`good_succ`); choosing
  successors gives the infinite rewrite, whose terminal times are
  enumerated by `Nat.nth` (`lift_orbit`); conversely the values of an
  infinite valid rewrite at its terminal steps form such an orbit
  (`project_inf`), and the two give the equivalence.
* Depth one: the rank `(h(x), trits, inversions)` drops at every step
  (`depth_one_rank`).
-/
import Collatz.G2Divergence.L917_PositiveResidueRewriteSimulation.Statement
import Mathlib

namespace Collatz.L917

variable {B : ℕ}

/-! Digit calculus -/

theorem le_foldl_letterVal (xs : List (Letter B)) : ∀ p : ℕ, p ≤ xs.foldl letterVal p := by
  induction xs with
  | nil => intro p; simp
  | cons a t ih =>
    intro p
    refine le_trans ?_ (ih _)
    cases a <;> simp [letterVal] <;> omega

theorem digitsFrom_append : ∀ (xs ys : List (Letter B)) (p : ℕ),
    DigitsFrom B p (xs ++ ys) ↔ DigitsFrom B p xs ∧ DigitsFrom B (xs.foldl letterVal p) ys
  | [], ys, p => by simp [DigitsFrom]
  | a :: t, ys, p => by
    cases a with
    | L => simp [DigitsFrom]
    | R => simp [DigitsFrom]
    | bin b q =>
      simp only [List.cons_append, DigitsFrom, List.foldl_cons, letterVal]
      rw [digitsFrom_append t ys]; tauto
    | tern d q =>
      simp only [List.cons_append, DigitsFrom, List.foldl_cons, letterVal]
      rw [digitsFrom_append t ys]; tauto

theorem digitsFrom_digit : ∀ (ds : List (Letter B)) (p : ℕ), DigitsFrom B p ds →
    ∀ a ∈ ds, (∃ b q, a = Letter.bin b q) ∨ (∃ d q, a = Letter.tern d q)
  | [], _, _, a, ha => by simp at ha
  | x :: t, p, h, a, ha => by
    cases x with
    | L => simp [DigitsFrom] at h
    | R => simp [DigitsFrom] at h
    | bin b q =>
      rcases List.mem_cons.mp ha with rfl | ha
      · exact Or.inl ⟨b, q, rfl⟩
      · exact digitsFrom_digit t _ h.2 a ha
    | tern d q =>
      rcases List.mem_cons.mp ha with rfl | ha
      · exact Or.inr ⟨d, q, rfl⟩
      · exact digitsFrom_digit t _ h.2 a ha

theorem digitsFrom_noLR {ds : List (Letter B)} {p : ℕ} (h : DigitsFrom B p ds) :
    ∀ a ∈ ds, a ≠ Letter.L ∧ a ≠ Letter.R := by
  intro a ha
  rcases digitsFrom_digit ds p h a ha with ⟨b, q, rfl⟩ | ⟨d, q, rfl⟩ <;> simp

theorem wordValue_valid (ds : List (Letter B)) :
    wordValue (Letter.L :: (ds ++ [Letter.R])) = ds.foldl letterVal 1 := by
  simp [wordValue, letterVal]

theorem foldl_two_le {ds : List (Letter B)} {p : ℕ} (h : DigitsFrom B p ds) (hp : 1 ≤ p)
    (hne : ds ≠ []) : 2 ≤ ds.foldl letterVal p := by
  cases ds with
  | nil => exact absurd rfl hne
  | cons a t =>
    cases a with
    | L => simp [DigitsFrom] at h
    | R => simp [DigitsFrom] at h
    | bin b q =>
      simp only [List.foldl_cons, letterVal]
      exact le_trans (by omega) (le_foldl_letterVal t _)
    | tern d q =>
      simp only [List.foldl_cons, letterVal]
      exact le_trans (by omega) (le_foldl_letterVal t _)

theorem one_le_foldl {ds : List (Letter B)} (p : ℕ) (hp : 1 ≤ p) : 1 ≤ ds.foldl letterVal p :=
  le_trans hp (le_foldl_letterVal ds p)

/-! Splitting a valid word along a rule occurrence -/

theorem split_noLR (ds u m v : List (Letter B)) (hm : ∀ a ∈ m, a ≠ Letter.L ∧ a ≠ Letter.R)
    (hm0 : m ≠ []) (h : Letter.L :: (ds ++ [Letter.R]) = u ++ m ++ v) :
    ∃ ds1 ds2, u = Letter.L :: ds1 ∧ v = ds2 ++ [Letter.R] ∧ ds = ds1 ++ m ++ ds2 := by
  cases u with
  | nil =>
    obtain ⟨a, m', rfl⟩ := List.exists_cons_of_ne_nil hm0
    simp only [List.nil_append, List.cons_append, List.cons.injEq] at h
    exact absurd h.1.symm (hm a (by simp)).1
  | cons a u' =>
    simp only [List.cons_append, List.cons.injEq] at h
    obtain ⟨rfl, h⟩ := h
    rcases List.eq_nil_or_concat' v with rfl | ⟨v', a', rfl⟩
    · exfalso
      obtain ⟨m', a'', rfl⟩ := (List.eq_nil_or_concat' m).resolve_left hm0
      have h2 : ds ++ [Letter.R] = (u' ++ m') ++ [a''] := by rw [h]; simp
      have := (List.append_inj' h2 (by simp)).2
      simp only [List.cons.injEq, and_true] at this
      exact (hm a'' (by simp)).2 this.symm
    · have h2 : ds ++ [Letter.R] = (u' ++ m ++ v') ++ [a'] := by rw [h]; simp
      have := List.append_inj' h2 (by simp)
      simp only [List.cons.injEq, and_true] at this
      refine ⟨u', v', rfl, ?_, this.1⟩
      rw [← this.2]

theorem split_left (ds u v : List (Letter B)) (d : Fin 3) (hds : ∀ a ∈ ds, a ≠ Letter.L)
    (h : Letter.L :: (ds ++ [Letter.R]) = u ++ [Letter.L, Letter.tern d 1] ++ v) :
    u = [] ∧ ∃ ds2, ds = Letter.tern d 1 :: ds2 ∧ v = ds2 ++ [Letter.R] := by
  cases u with
  | nil =>
    refine ⟨rfl, ?_⟩
    simp only [List.nil_append, List.cons_append, List.cons.injEq, true_and] at h
    cases ds with
    | nil => simp at h
    | cons a ds' =>
      simp only [List.cons_append, List.cons.injEq] at h
      exact ⟨ds', by rw [h.1], h.2.symm⟩
  | cons a u' =>
    exfalso
    simp only [List.cons_append, List.cons.injEq] at h
    have hm : Letter.L ∈ ds ++ [Letter.R] := by rw [h.2]; simp
    rcases List.mem_append.mp hm with h1 | h1
    · exact hds _ h1 rfl
    · simp at h1

theorem split_term (ds u v : List (Letter B)) (x : Letter B) (hx : x ≠ Letter.L)
    (hds : ∀ a ∈ ds, a ≠ Letter.L ∧ a ≠ Letter.R)
    (h : Letter.L :: (ds ++ [Letter.R]) = u ++ [x, Letter.R] ++ v) :
    v = [] ∧ ∃ ds1, u = Letter.L :: ds1 ∧ ds = ds1 ++ [x] := by
  rcases List.eq_nil_or_concat' v with rfl | ⟨v', a', rfl⟩
  · refine ⟨rfl, ?_⟩
    cases u with
    | nil =>
      simp only [List.nil_append, List.append_nil, List.cons.injEq] at h
      exact absurd h.1.symm hx
    | cons a u' =>
      simp only [List.cons_append, List.append_nil, List.cons.injEq] at h
      obtain ⟨rfl, h⟩ := h
      have h2 : ds ++ [Letter.R] = (u' ++ [x]) ++ [Letter.R] := by rw [h]; simp
      exact ⟨u', rfl, (List.append_inj' h2 (by simp)).1⟩
  · exfalso
    have h2 : Letter.L :: (ds ++ [Letter.R]) = (u ++ [x, Letter.R] ++ v') ++ [a'] := by
      rw [h]; simp
    have h3 := List.append_inj' (by simpa using h2 : (Letter.L :: ds) ++ [Letter.R] =
      (u ++ [x, Letter.R] ++ v') ++ [a']) (by simp)
    have hR : Letter.R ∈ Letter.L :: ds := by rw [h3.1]; simp
    rcases List.mem_cons.mp hR with h4 | h4
    · simp at h4
    · exact (hds _ h4).2 rfl

/-! Rule identities -/

theorem exch_digits (ds1 ds2 : List (Letter B)) (q : ZMod (2 ^ (B + 1))) (b : Fin 2) (d : Fin 3)
    (h : DigitsFrom B 1 (ds1 ++ [Letter.bin b q, Letter.tern d (2 * q + (b.val : ZMod (2 ^ (B + 1))))]
      ++ ds2)) :
    DigitsFrom B 1 (ds1 ++ [Letter.tern (exchJ b d) q,
      Letter.bin (exchC b d) (3 * q + ((exchJ b d).val : ZMod (2 ^ (B + 1))))] ++ ds2) ∧
    (ds1 ++ [Letter.tern (exchJ b d) q,
      Letter.bin (exchC b d) (3 * q + ((exchJ b d).val : ZMod (2 ^ (B + 1))))] ++ ds2).foldl
        letterVal 1 =
    (ds1 ++ [Letter.bin b q, Letter.tern d (2 * q + (b.val : ZMod (2 ^ (B + 1))))]
      ++ ds2).foldl letterVal 1 := by
  have hj : 2 * (exchJ b d).val + (exchC b d).val = 3 * b.val + d.val := by
    simp only [exchJ, exchC]; omega
  rw [digitsFrom_append, digitsFrom_append] at h
  rw [digitsFrom_append, digitsFrom_append]
  simp only [DigitsFrom, List.foldl_append, List.foldl_cons, List.foldl_nil, letterVal,
    and_true] at h ⊢
  obtain ⟨⟨h1, hq, _⟩, h2⟩ := h
  refine ⟨⟨⟨h1, hq, ?_⟩, ?_⟩, ?_⟩
  · rw [hq]; push_cast; rfl
  · have : 2 * (3 * List.foldl letterVal 1 ds1 + (exchJ b d).val) + (exchC b d).val =
        3 * (2 * List.foldl letterVal 1 ds1 + b.val) + d.val := by omega
    rw [this]; exact h2
  · have : 2 * (3 * List.foldl letterVal 1 ds1 + (exchJ b d).val) + (exchC b d).val =
        3 * (2 * List.foldl letterVal 1 ds1 + b.val) + d.val := by omega
    rw [this]

theorem valid_of_digits {w' : List (Letter B)} {ds ds' : List (Letter B)}
    (e : w' = Letter.L :: (ds' ++ [Letter.R])) (hd : DigitsFrom B 1 ds')
    (hf : ds'.foldl letterVal 1 = ds.foldl letterVal 1) :
    ValidWord B w' ∧ wordValue w' = wordValue (Letter.L :: (ds ++ [Letter.R])) := by
  refine ⟨⟨ds', e, hd⟩, ?_⟩
  rw [e, wordValue_valid, wordValue_valid, hf]

theorem left_digits (ds2 : List (Letter B)) :
    (DigitsFrom B 1 (Letter.tern 0 1 :: ds2) →
      DigitsFrom B 1 (Letter.bin 1 1 :: ds2) ∧
        (Letter.bin 1 1 :: ds2).foldl letterVal 1 = (Letter.tern 0 1 :: ds2).foldl letterVal 1) ∧
    (DigitsFrom B 1 (Letter.tern 1 1 :: ds2) →
      DigitsFrom B 1 (Letter.bin 0 1 :: Letter.bin 0 2 :: ds2) ∧
        (Letter.bin 0 1 :: Letter.bin 0 2 :: ds2).foldl letterVal 1 =
          (Letter.tern 1 1 :: ds2).foldl letterVal 1) ∧
    (DigitsFrom B 1 (Letter.tern 2 1 :: ds2) →
      DigitsFrom B 1 (Letter.bin 0 1 :: Letter.bin 1 2 :: ds2) ∧
        (Letter.bin 0 1 :: Letter.bin 1 2 :: ds2).foldl letterVal 1 =
          (Letter.tern 2 1 :: ds2).foldl letterVal 1) := by
  refine ⟨fun h => ?_, fun h => ?_, fun h => ?_⟩ <;>
    simp only [DigitsFrom, List.foldl_cons, letterVal] at h ⊢ <;>
    norm_num at h ⊢ <;> tauto

theorem aux_step {w w' : List (Letter B)} (hv : ValidWord B w) (hs : Step (IsAuxRule B) w w') :
    ValidWord B w' ∧ wordValue w' = wordValue w := by
  obtain ⟨ds, rfl, hd⟩ := hv
  obtain ⟨u, v, r, hr, hw, hw'⟩ := hs
  rcases hr with (⟨q, b, d, rfl⟩ | hl)
  · simp only [exchRule] at hw hw'
    obtain ⟨ds1, ds2, rfl, rfl, rfl⟩ := split_noLR ds u _ v (by simp) (by simp) hw
    obtain ⟨h1, h2⟩ := exch_digits ds1 ds2 q b d hd
    refine valid_of_digits (ds' := ds1 ++ _ ++ ds2) ?_ h1 h2
    rw [hw']; simp
  · have hds := digitsFrom_noLR hd
    rcases hl with rfl | rfl | rfl
    · simp only at hw hw'
      obtain ⟨rfl, ds2, rfl, rfl⟩ := split_left ds u v 0 (fun a ha => (hds a ha).1) hw
      obtain ⟨h1, h2⟩ := (left_digits ds2).1 hd
      refine valid_of_digits (ds' := Letter.bin 1 1 :: ds2) ?_ h1 h2
      rw [hw']; simp
    · simp only at hw hw'
      obtain ⟨rfl, ds2, rfl, rfl⟩ := split_left ds u v 1 (fun a ha => (hds a ha).1) hw
      obtain ⟨h1, h2⟩ := (left_digits ds2).2.1 hd
      refine valid_of_digits (ds' := Letter.bin 0 1 :: Letter.bin 0 2 :: ds2) ?_ h1 h2
      rw [hw']; simp
    · simp only at hw hw'
      obtain ⟨rfl, ds2, rfl, rfl⟩ := split_left ds u v 2 (fun a ha => (hds a ha).1) hw
      obtain ⟨h1, h2⟩ := (left_digits ds2).2.2 hd
      refine valid_of_digits (ds' := Letter.bin 0 1 :: Letter.bin 1 2 :: ds2) ?_ h1 h2
      rw [hw']; simp

theorem term_step_info {w w' : List (Letter B)} (hv : ValidWord B w) (hs : Step (IsTermRule B) w w') :
    ValidWord B w' ∧ ∃ P : ℕ, 1 ≤ P ∧
      ((wordValue w = 2 * P ∧ wordValue w' = P) ∨
       (wordValue w = 2 * P + 1 ∧ wordValue w' = 3 * P + 2 ∧
         (P : ZMod (2 ^ (B + 1))) ≠ ((2 ^ (B + 1) / 2 - 1 : ℕ) : ZMod (2 ^ (B + 1))) ∧
         (P : ZMod (2 ^ (B + 1))) ≠ ((2 ^ (B + 1) - 1 : ℕ) : ZMod (2 ^ (B + 1))))) := by
  obtain ⟨ds, rfl, hd⟩ := hv
  obtain ⟨u, v, r, hr, hw, hw'⟩ := hs
  have hds := digitsFrom_noLR hd
  rcases hr with (⟨q, rfl⟩ | ⟨q, hq1, hq2, rfl⟩)
  · simp only at hw hw'
    obtain ⟨rfl, ds1, rfl, rfl⟩ := split_term ds u v (Letter.bin 0 q) (by simp) hds hw
    rw [digitsFrom_append] at hd
    simp only [DigitsFrom, and_true] at hd
    obtain ⟨h1, hq⟩ := hd
    refine ⟨⟨ds1, ?_, h1⟩, List.foldl letterVal 1 ds1, one_le_foldl 1 le_rfl, Or.inl ⟨?_, ?_⟩⟩
    · rw [hw']; simp
    · rw [wordValue_valid]; simp [letterVal]
    · rw [hw', show (Letter.L :: ds1) ++ [Letter.R] ++ [] = Letter.L :: (ds1 ++ [Letter.R]) by simp,
        wordValue_valid]
  · simp only at hw hw'
    obtain ⟨rfl, ds1, rfl, rfl⟩ := split_term ds u v (Letter.bin 1 q) (by simp) hds hw
    rw [digitsFrom_append] at hd
    simp only [DigitsFrom, and_true] at hd
    obtain ⟨h1, hq⟩ := hd
    refine ⟨⟨ds1 ++ [Letter.tern 2 q], ?_, ?_⟩, List.foldl letterVal 1 ds1,
      one_le_foldl 1 le_rfl, Or.inr ⟨?_, ?_, ?_, ?_⟩⟩
    · rw [hw']; simp
    · rw [digitsFrom_append]
      simp only [DigitsFrom, and_true]
      exact ⟨h1, hq⟩
    · rw [wordValue_valid]; simp [letterVal]
    · rw [hw', show (Letter.L :: ds1) ++ [Letter.tern 2 q, Letter.R] ++ [] =
        Letter.L :: ((ds1 ++ [Letter.tern 2 q]) ++ [Letter.R]) by simp, wordValue_valid]
      simp [letterVal]
    · rw [← hq]; exact hq1
    · rw [← hq]; exact hq2

/-! Auxiliary rank -/

/-- The number of binary symbols. -/
def binCount : List (Letter B) → ℕ
  | [] => 0
  | Letter.bin _ _ :: t => binCount t + 1
  | _ :: t => binCount t

theorem trits_append (u v : List (Letter B)) : trits (u ++ v) = trits u + trits v := by
  induction u with
  | nil => simp [trits]
  | cons a t ih => cases a <;> simp [trits, ih]; omega

theorem binCount_append (u v : List (Letter B)) :
    binCount (u ++ v) = binCount u + binCount v := by
  induction u with
  | nil => simp [binCount]
  | cons a t ih => cases a <;> simp [binCount, ih]; omega

theorem inversions_append (u v : List (Letter B)) :
    inversions (u ++ v) = inversions u + inversions v + binCount u * trits v := by
  induction u with
  | nil => simp [inversions, binCount]
  | cons a t ih =>
    cases a <;> simp [inversions, binCount, trits_append, ih, add_mul]; omega

theorem aux_rank {w w' : List (Letter B)} (hs : Step (IsAuxRule B) w w') :
    Prod.Lex (· < ·) (· < ·) (trits w', inversions w') (trits w, inversions w) := by
  obtain ⟨u, v, r, hr, rfl, rfl⟩ := hs
  rcases hr with (⟨q, b, d, rfl⟩ | hl)
  · simp only [exchRule]
    have ht : trits (u ++ [Letter.tern (exchJ b d) q,
        Letter.bin (exchC b d) (3 * q + ((exchJ b d).val : ZMod (2 ^ (B + 1))))] ++ v) =
        trits (u ++ [Letter.bin b q, Letter.tern d (2 * q + (b.val : ZMod (2 ^ (B + 1))))] ++ v) := by
      simp only [trits_append, trits]
    rw [ht]
    refine Prod.Lex.right _ ?_
    simp only [inversions_append, binCount_append, trits, inversions, binCount]
    omega
  · have : trits (u ++ r.2 ++ v) < trits (u ++ r.1 ++ v) := by
      rcases hl with rfl | rfl | rfl <;>
        simp only [trits_append, trits] <;> omega
    exact Prod.Lex.left _ _ this

theorem aux_terminates_core : ∀ s : ℕ → List (Letter B), ¬ ∀ n : ℕ, Step (IsAuxRule B) (s n) (s (n + 1)) := by
  intro s hs
  have hwf : WellFounded (Prod.Lex (· < ·) (· < ·) : ℕ × ℕ → ℕ × ℕ → Prop) :=
    Prod.Lex.instWellFounded
  obtain ⟨n, hn⟩ := @WellFounded.not_rel_apply_succ _ _ ⟨hwf.apply⟩
    (fun n => (trits (s n), inversions (s n)))
  exact hn (aux_rank (hs n))

/-! The odd guard -/

theorem guard_nat (N P : ℕ) (hN : 1 ≤ N) :
    (2 * P + 1) % (2 * N) = (2 * N - 1) % (2 * N) ↔
      P % (2 * N) = (N - 1) % (2 * N) ∨ P % (2 * N) = (2 * N - 1) % (2 * N) := by
  have hr : P % (2 * N) < 2 * N := Nat.mod_lt _ (by omega)
  have e : (2 * P + 1) % (2 * N) = (2 * (P % (2 * N)) + 1) % (2 * N) := by
    conv_lhs => rw [← Nat.mod_add_div P (2 * N)]
    have : 2 * (P % (2 * N) + 2 * N * (P / (2 * N))) + 1 =
        (2 * (P % (2 * N)) + 1) + 2 * N * (2 * (P / (2 * N))) := by ring
    rw [this, Nat.add_mul_mod_self_left]
  rw [e, Nat.mod_eq_of_lt (show 2 * N - 1 < 2 * N by omega), Nat.mod_eq_of_lt (show N - 1 < 2 * N by omega)]
  generalize P % (2 * N) = r at hr ⊢
  rcases Nat.lt_or_ge r N with h | h
  · rw [Nat.mod_eq_of_lt (by omega)]; omega
  · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]; omega

theorem cast_pred (B : ℕ) : ((2 ^ (B + 1) - 1 : ℕ) : ZMod (2 ^ (B + 1))) = -1 := by
  rw [Nat.cast_sub Nat.one_le_two_pow, ZMod.natCast_self]; simp

theorem odd_guard_iff (P : ℕ) :
    ((P : ZMod (2 ^ (B + 1))) = ((2 ^ (B + 1) / 2 - 1 : ℕ) : ZMod (2 ^ (B + 1))) ∨
      (P : ZMod (2 ^ (B + 1))) = ((2 ^ (B + 1) - 1 : ℕ) : ZMod (2 ^ (B + 1)))) ↔
    ((2 * P + 1 : ℕ) : ZMod (2 ^ (B + 1))) = -1 := by
  have hM : 2 ^ (B + 1) = 2 * 2 ^ B := by ring
  have hH : 2 ^ (B + 1) / 2 = 2 ^ B := by rw [hM]; omega
  rw [← cast_pred B, ZMod.natCast_eq_natCast_iff', ZMod.natCast_eq_natCast_iff',
    ZMod.natCast_eq_natCast_iff', hH, hM]
  exact (guard_nat (2 ^ B) P Nat.one_le_two_pow).symm

theorem even_ne_neg_one (P : ℕ) : ((2 * P : ℕ) : ZMod (2 ^ (B + 1))) ≠ -1 := by
  intro h
  have h0 : ((2 * P + 1 : ℕ) : ZMod (2 ^ (B + 1))) = 0 := by
    push_cast at h ⊢; linear_combination h
  rw [ZMod.natCast_eq_zero_iff] at h0
  have h2 : 2 ∣ 2 ^ (B + 1) := dvd_pow_self 2 (by omega)
  have := dvd_trans h2 h0
  omega

theorem term_step {w w' : List (Letter B)} (hv : ValidWord B w) (hs : Step (IsTermRule B) w w') :
    ValidWord B w' ∧ wordValue w' = collatzT (wordValue w) ∧ 2 ≤ wordValue w ∧
      ((wordValue w : ℕ) : ZMod (2 ^ (B + 1))) ≠ -1 := by
  obtain ⟨hv', P, hP, h | h⟩ := term_step_info hv hs
  · obtain ⟨h1, h2⟩ := h
    refine ⟨hv', ?_, by omega, ?_⟩
    · rw [h2, h1, collatzT_of_even (by omega)]; omega
    · rw [h1]; exact even_ne_neg_one P
  · obtain ⟨h1, h2, h3, h4⟩ := h
    refine ⟨hv', ?_, by omega, ?_⟩
    · rw [h2, h1, collatzT_of_odd (by omega)]; omega
    · rw [h1]
      intro hc
      rcases (odd_guard_iff (B := B) P).mpr hc with hh | hh
      exacts [h3 hh, h4 hh]

/-! Steps by the whole rule set -/

theorem step_rule_cases {w w' : List (Letter B)} (h : Step (IsRule B) w w') :
    Step (IsAuxRule B) w w' ∨ Step (IsTermRule B) w w' := by
  obtain ⟨u, v, r, hr, h1, h2⟩ := h
  rcases hr with hr | hr
  exacts [Or.inl ⟨u, v, r, hr, h1, h2⟩, Or.inr ⟨u, v, r, hr, h1, h2⟩]

theorem step_rule_of_aux {w w' : List (Letter B)} (h : Step (IsAuxRule B) w w') :
    Step (IsRule B) w w' := by
  obtain ⟨u, v, r, hr, h1, h2⟩ := h
  exact ⟨u, v, r, Or.inl hr, h1, h2⟩

theorem step_rule_of_term {w w' : List (Letter B)} (h : Step (IsTermRule B) w w') :
    Step (IsRule B) w w' := by
  obtain ⟨u, v, r, hr, h1, h2⟩ := h
  exact ⟨u, v, r, Or.inr hr, h1, h2⟩

theorem valid_preserved (B : ℕ) : validPreserved B := by
  intro w w' hv hs
  rcases step_rule_cases hs with h | h
  · exact (aux_step hv h).1
  · exact (term_step hv h).1

theorem aux_preserves_value (B : ℕ) : auxPreservesValue B :=
  fun _ _ hv hs => (aux_step hv hs).2

theorem term_realizes_T (B : ℕ) : termRealizesT B :=
  fun _ _ hv hs => (term_step hv hs).2.1

theorem aux_terminates (B : ℕ) : auxTerminates B :=
  ⟨fun _ _ hs => aux_rank hs, aux_terminates_core⟩

/-! Depth one -/

theorem depth_one_rank_holds : depthOneRank := by
  intro w w' hv hs
  rcases step_rule_cases hs with ha | ht
  · rw [aux_preserves_value 1 w w' hv ha]
    exact Prod.Lex.right _ (aux_rank ha)
  · obtain ⟨hv', P, hP, h | h⟩ := term_step_info hv ht
    · obtain ⟨h1, h2⟩ := h
      apply Prod.Lex.left
      rw [h2, h1]
      unfold hWeight
      split_ifs <;> omega
    · obtain ⟨h1, h2, h3, h4⟩ := h
      apply Prod.Lex.left
      have e : 2 ^ (1 + 1) / 2 - 1 = 1 := by norm_num
      rw [e] at h3
      have hev : P % 2 = 0 := by
        by_contra hodd
        have h13 : P % 4 = 1 ∨ P % 4 = 3 := by omega
        rcases h13 with h13 | h13
        · exact h3 ((ZMod.natCast_eq_natCast_iff' P 1 (2 ^ (1 + 1))).mpr (by norm_num; omega))
        · refine h4 ((ZMod.natCast_eq_natCast_iff' P (2 ^ (1 + 1) - 1) (2 ^ (1 + 1))).mpr ?_)
          norm_num; omega
      rw [h2, h1]
      unfold hWeight
      split_ifs <;> omega

/-! Good words and their successors -/

/-- A valid word whose value orbit avoids -1 modulo M and never reaches one. -/
def Good (B : ℕ) (w : List (Letter B)) : Prop :=
  ValidWord B w ∧
    (∀ n : ℕ, ((collatzT^[n] (wordValue w) : ℕ) : ZMod (2 ^ (B + 1))) ≠ -1) ∧
    ∀ n : ℕ, collatzT^[n] (wordValue w) ≠ 1

theorem good_of_term {w w' : List (Letter B)} (hg : Good B w) (hs : Step (IsTermRule B) w w') :
    Good B w' ∧ wordValue w' = collatzT (wordValue w) := by
  obtain ⟨hv, hn1, hn2⟩ := hg
  obtain ⟨hv', hT, -, -⟩ := term_step hv hs
  refine ⟨⟨hv', fun n => ?_, fun n => ?_⟩, hT⟩
  · rw [hT, ← Function.iterate_succ_apply]; exact hn1 (n + 1)
  · rw [hT, ← Function.iterate_succ_apply]; exact hn2 (n + 1)

theorem good_of_aux {w w' : List (Letter B)} (hg : Good B w) (hs : Step (IsAuxRule B) w w') :
    Good B w' ∧ wordValue w' = wordValue w := by
  obtain ⟨hv, hn1, hn2⟩ := hg
  obtain ⟨hv', hT⟩ := aux_step hv hs
  refine ⟨⟨hv', fun n => ?_, fun n => ?_⟩, hT⟩
  · rw [hT]; exact hn1 n
  · rw [hT]; exact hn2 n

/-- Splitting digits at the last binary symbol. -/
theorem last_bin_split : ∀ ds : List (Letter B),
    (∀ a ∈ ds, (∃ b q, a = Letter.bin b q) ∨ (∃ d q, a = Letter.tern d q)) →
    (∀ a ∈ ds, ∃ d q, a = Letter.tern d q) ∨
      ∃ (ds1 : List (Letter B)) (b : Fin 2) (q : ZMod (2 ^ (B + 1))) (tds : List (Letter B)),
        ds = ds1 ++ Letter.bin b q :: tds ∧ ∀ a ∈ tds, ∃ d q, a = Letter.tern d q := by
  intro ds
  induction ds using List.reverseRecOn with
  | nil => intro _; exact Or.inl (by simp)
  | append_singleton ds0 a ih =>
    intro h
    rcases h a (by simp) with ⟨b, qa, rfl⟩ | ⟨d, qa, rfl⟩
    · exact Or.inr ⟨ds0, b, qa, [], by simp, by simp⟩
    · rcases ih (fun x hx => h x (by simp [hx])) with h1 | ⟨ds1, b, q, tds, h1, h2⟩
      · refine Or.inl fun x hx => ?_
        rcases List.mem_append.mp hx with hx | hx
        · exact h1 x hx
        · exact ⟨d, qa, by simpa using hx⟩
      · refine Or.inr ⟨ds1, b, q, tds ++ [Letter.tern d qa], by simp [h1], fun x hx => ?_⟩
        rcases List.mem_append.mp hx with hx | hx
        · exact h2 x hx
        · exact ⟨d, qa, by simpa using hx⟩

theorem exists_step {w : List (Letter B)} (hg : Good B w) :
    (∃ w', Step (IsTermRule B) w w') ∨ ∃ w', Step (IsAuxRule B) w w' := by
  obtain ⟨⟨ds, rfl, hd⟩, hn1, hn2⟩ := hg
  have hdig := digitsFrom_digit ds 1 hd
  have hne : ds ≠ [] := by
    rintro rfl
    exact hn2 0 (by simp [wordValue, letterVal])
  rcases List.eq_nil_or_concat' ds with h0 | ⟨ds', a, rfl⟩
  · exact absurd h0 hne
  rcases hdig a (by simp) with ⟨c, q, rfl⟩ | ⟨d, q, rfl⟩
  · -- last symbol binary: a terminal step
    left
    rw [digitsFrom_append] at hd
    simp only [DigitsFrom, and_true] at hd
    obtain ⟨h1, hq⟩ := hd
    have hc : c = 0 ∨ c = 1 := by fin_cases c <;> simp
    rcases hc with rfl | rfl
    · exact ⟨_, Letter.L :: ds', [], ([Letter.bin 0 q, Letter.R], [Letter.R]), Or.inl ⟨q, rfl⟩,
        by simp, rfl⟩
    · have hnm := hn1 0
      rw [Function.iterate_zero_apply, wordValue_valid] at hnm
      simp only [List.foldl_append, List.foldl_cons, List.foldl_nil, letterVal, Fin.val_one] at hnm
      refine ⟨_, Letter.L :: ds', [], ([Letter.bin 1 q, Letter.R], [Letter.tern 2 q, Letter.R]),
        Or.inr ⟨q, ?_, ?_, rfl⟩, by simp, rfl⟩
      · intro hq1
        apply hnm
        rw [← odd_guard_iff (B := B)]
        left; rw [← hq]; exact hq1
      · intro hq1
        apply hnm
        rw [← odd_guard_iff (B := B)]
        right; rw [← hq]; exact hq1
  · -- last symbol ternary: an auxiliary step
    right
    rcases last_bin_split (ds' ++ [Letter.tern d q]) (fun x hx => hdig x hx) with
      h1 | ⟨ds1, b, q1, tds, h1, h2⟩
    · -- no binary symbol: a left rule at the front
      obtain ⟨a0, rest, hrest⟩ := List.exists_cons_of_ne_nil hne
      rw [hrest] at hd h1 ⊢
      obtain ⟨d0, q0, rfl⟩ := h1 a0 (by simp)
      have hq0 : q0 = 1 := by simpa [DigitsFrom] using hd.1
      subst hq0
      have hd0 : d0 = 0 ∨ d0 = 1 ∨ d0 = 2 := by fin_cases d0 <;> simp
      rcases hd0 with rfl | rfl | rfl
      · exact ⟨_, [], rest ++ [Letter.R], ([Letter.L, Letter.tern 0 1], [Letter.L, Letter.bin 1 1]),
          Or.inr (Or.inl rfl), by simp, rfl⟩
      · exact ⟨_, [], rest ++ [Letter.R],
          ([Letter.L, Letter.tern 1 1], [Letter.L, Letter.bin 0 1, Letter.bin 0 2]),
          Or.inr (Or.inr (Or.inl rfl)), by simp, rfl⟩
      · exact ⟨_, [], rest ++ [Letter.R],
          ([Letter.L, Letter.tern 2 1], [Letter.L, Letter.bin 0 1, Letter.bin 1 2]),
          Or.inr (Or.inr (Or.inr rfl)), by simp, rfl⟩
    · -- an exchange
      cases tds with
      | nil =>
        exfalso
        have := (List.append_inj' (show ds' ++ [Letter.tern d q] = ds1 ++ [Letter.bin b q1] by
          simp at h1) (by simp)).2
        simp at this
      | cons x tds' =>
        obtain ⟨d2, q2, rfl⟩ := h2 x (by simp)
        rw [h1] at hd ⊢
        rw [digitsFrom_append] at hd
        simp only [DigitsFrom] at hd
        obtain ⟨-, hq1, hq2, -⟩ := hd
        have hq2' : q2 = 2 * q1 + (b.val : ZMod (2 ^ (B + 1))) := by
          rw [hq2, hq1]; push_cast; ring
        subst hq2'
        exact ⟨_, Letter.L :: ds1, tds' ++ [Letter.R], exchRule B q1 b d2,
          Or.inl ⟨q1, b, d2, rfl⟩, by simp [exchRule], rfl⟩

theorem good_succ {w : List (Letter B)} (hg : Good B w) :
    ∃ (w' : List (Letter B)) (t : Bool), Good B w' ∧
      (t = true → Step (IsTermRule B) w w' ∧ wordValue w' = collatzT (wordValue w)) ∧
      (t = false → Step (IsAuxRule B) w w' ∧ wordValue w' = wordValue w) := by
  rcases exists_step hg with ⟨w', h⟩ | ⟨w', h⟩
  · exact ⟨w', true, (good_of_term hg h).1, fun _ => ⟨h, (good_of_term hg h).2⟩, by simp⟩
  · exact ⟨w', false, (good_of_aux hg h).1, by simp, fun _ => ⟨h, (good_of_aux hg h).2⟩⟩

/-! Enumerating the terminal steps -/

theorem infinite_of_aux {s : ℕ → List (Letter B)} {p : ℕ → Prop}
    (haux : ∀ n, ¬ p n → Step (IsAuxRule B) (s n) (s (n + 1))) : (Set.ofPred p).Infinite := by
  intro hfin
  obtain ⟨M, hM⟩ := hfin.bddAbove
  refine aux_terminates_core (fun n => s (M + 1 + n)) fun n => ?_
  have h := haux (M + 1 + n) (fun hp => by have := hM hp; omega)
  have e : M + 1 + (n + 1) = M + 1 + n + 1 := by omega
  rw [e]; exact h

theorem enum_terminal (val : ℕ → ℕ) (p : ℕ → Prop) (hinf : (Set.ofPred p).Infinite)
    (hT : ∀ n, p n → val (n + 1) = collatzT (val n)) (hA : ∀ n, ¬ p n → val (n + 1) = val n) :
    StrictMono (Nat.nth p) ∧ (∀ n, p n ↔ n ∈ Set.range (Nat.nth p)) ∧
      ∀ k, val (Nat.nth p k) = collatzT^[k] (val 0) := by
  classical
  refine ⟨Nat.nth_strictMono hinf, fun n => ?_, fun k => ?_⟩
  · rw [Nat.range_nth_of_infinite hinf]; exact Iff.rfl
  · have key : ∀ n, val n = collatzT^[Nat.count p n] (val 0) := by
      intro n
      induction n with
      | zero => simp
      | succ n ih =>
        rw [Nat.count_succ]
        by_cases h : p n
        · rw [hT n h, ih]; simp [h, Function.iterate_succ_apply']
        · rw [hA n h, ih]; simp [h]
    rw [key, Nat.count_nth_of_infinite hinf]

theorem exists_digits (x : ℕ) (hx : 1 ≤ x) :
    ∃ ds : List (Letter B), DigitsFrom B 1 ds ∧ ds.foldl letterVal 1 = x := by
  induction x using Nat.strong_induction_on with
  | _ x ih =>
    by_cases h1 : x = 1
    · exact ⟨[], by simp [DigitsFrom], by simp [h1]⟩
    · obtain ⟨ds0, hd0, hv0⟩ := ih (x / 2) (by omega) (by omega)
      refine ⟨ds0 ++ [Letter.bin ⟨x % 2, Nat.mod_lt _ (by norm_num)⟩ ((x / 2 : ℕ) : ZMod (2 ^ (B + 1)))],
        ?_, ?_⟩
      · rw [digitsFrom_append]
        simp only [DigitsFrom, and_true]
        exact ⟨hd0, by rw [hv0]⟩
      · simp only [List.foldl_append, List.foldl_cons, List.foldl_nil, letterVal, hv0]
        omega

theorem lift_orbit_holds (B : ℕ) : liftOrbit B := by
  intro x hx hn1 hn2
  obtain ⟨ds0, hd0, hv0⟩ := exists_digits (B := B) x hx
  have hg0 : Good B (Letter.L :: (ds0 ++ [Letter.R])) := by
    refine ⟨⟨ds0, rfl, hd0⟩, ?_, ?_⟩ <;> rw [wordValue_valid, hv0]
    exacts [hn1, hn2]
  choose nxt tag hgood hT hA using fun w : {w : List (Letter B) // Good B w} => good_succ w.2
  let st : ℕ → {w : List (Letter B) // Good B w} := fun n =>
    Nat.rec ⟨_, hg0⟩ (fun _ s => ⟨nxt s, hgood s⟩) n
  have hst : ∀ n, (st (n + 1)).1 = nxt (st n) := fun n => rfl
  let p : ℕ → Prop := fun n => tag (st n) = true
  have hs0 : (st 0).1 = Letter.L :: (ds0 ++ [Letter.R]) := rfl
  have haux : ∀ n, ¬ p n → Step (IsAuxRule B) (st n).1 (st (n + 1)).1 := by
    intro n hn
    have : tag (st n) = false := by simpa [p] using hn
    rw [hst]; exact (hA (st n) this).1
  have hinf : (Set.ofPred p).Infinite := infinite_of_aux (s := fun n => (st n).1) haux
  obtain ⟨hmono, hiff, hval⟩ := enum_terminal (fun n => wordValue (st n).1) p hinf
    (fun n hn => by rw [hst]; exact (hT (st n) hn).2)
    (fun n hn => by
      have : tag (st n) = false := by simpa [p] using hn
      rw [hst]; exact (hA (st n) this).2)
  refine ⟨fun n => (st n).1, (st 0).2.1, ?_, fun n => ?_, Nat.nth p, hmono, fun k => ?_,
    fun n hn => haux n (fun hp => hn ((hiff n).mp hp))⟩
  · beta_reduce
    rw [hs0, wordValue_valid, hv0]
  · beta_reduce
    by_cases hp : p n
    · rw [hst]; exact step_rule_of_term (hT (st n) hp).1
    · exact step_rule_of_aux (haux n hp)
  · have hp : p (Nat.nth p k) := (hiff _).mpr ⟨k, rfl⟩
    beta_reduce
    refine ⟨?_, ?_⟩
    · rw [hst]; exact (hT (st _) hp).1
    · have := hval k
      rw [this, hs0, wordValue_valid, hv0]

/-! Projection and the equivalence -/

theorem project_inf_holds (B : ℕ) : projectInf B := by
  intro w hv0 hs
  have hvalid : ∀ n, ValidWord B (w n) := by
    intro n
    induction n with
    | zero => exact hv0
    | succ n ih => exact valid_preserved B _ _ ih (hs n)
  let p : ℕ → Prop := fun n => Step (IsTermRule B) (w n) (w (n + 1))
  have haux : ∀ n, ¬ p n → Step (IsAuxRule B) (w n) (w (n + 1)) :=
    fun n hn => (step_rule_cases (hs n)).resolve_right hn
  have hinf : (Set.ofPred p).Infinite := infinite_of_aux haux
  obtain ⟨hmono, hiff, hval⟩ := enum_terminal (fun n => wordValue (w n)) p hinf
    (fun n hn => (term_step (hvalid n) hn).2.1)
    (fun n hn => (aux_step (hvalid n) (haux n hn)).2)
  have hpos : 0 < wordValue (w 0) := by
    obtain ⟨ds, hw, -⟩ := hv0
    rw [hw, wordValue_valid]
    exact one_le_foldl 1 le_rfl
  have hk : ∀ k, p (Nat.nth p k) := fun k => (hiff _).mpr ⟨k, rfl⟩
  refine ⟨Nat.nth p, hmono, fun n => hiff n, hval, hpos, fun n => ?_, fun n => ?_⟩
  · have := (term_step (hvalid _) (hk n)).2.2.2
    rwa [hval n] at this
  · have := (term_step (hvalid _) (hk n)).2.2.1
    rw [hval n] at this
    omega

theorem termination_equiv_holds (B : ℕ) : terminationEquiv B := by
  constructor
  · intro hterm x hx hn1
    by_contra hno
    push Not at hno
    obtain ⟨w, hv, -, hs, -⟩ := lift_orbit_holds B x hx hn1 hno
    exact hterm (w 0) hv ⟨w, rfl, hs⟩
  · rintro H w hv ⟨s, hs0, hs⟩
    obtain ⟨τ, -, -, -, hpos, hn1, hn2⟩ :=
      project_inf_holds B s (by rw [hs0]; exact hv) hs
    obtain ⟨n, hn⟩ := H _ hpos hn1
    exact hn2 n hn

/-! Counting the rules -/

/-- The left rules, indexed by the ternary digit. -/
def leftRuleOf (B : ℕ) : Fin 3 → Rule B
  | 0 => ([Letter.L, Letter.tern 0 1], [Letter.L, Letter.bin 1 1])
  | 1 => ([Letter.L, Letter.tern 1 1], [Letter.L, Letter.bin 0 1, Letter.bin 0 2])
  | 2 => ([Letter.L, Letter.tern 2 1], [Letter.L, Letter.bin 0 1, Letter.bin 1 2])

/-- Residues allowed for the odd terminal rule. -/
abbrev OddIdx (B : ℕ) : Type :=
  {q : ZMod (2 ^ (B + 1)) //
    q ≠ ((2 ^ (B + 1) / 2 - 1 : ℕ) : ZMod (2 ^ (B + 1))) ∧
    q ≠ ((2 ^ (B + 1) - 1 : ℕ) : ZMod (2 ^ (B + 1)))}

/-- The indexing of all rules by a sum type. -/
def ruleOf (B : ℕ) :
    ((ZMod (2 ^ (B + 1)) × Fin 2 × Fin 3) ⊕ Fin 3 ⊕ ZMod (2 ^ (B + 1)) ⊕ OddIdx B) → Rule B
  | Sum.inl (q, b, d) => exchRule B q b d
  | Sum.inr (Sum.inl d) => leftRuleOf B d
  | Sum.inr (Sum.inr (Sum.inl q)) => ([Letter.bin 0 q, Letter.R], [Letter.R])
  | Sum.inr (Sum.inr (Sum.inr q)) =>
      ([Letter.bin 1 q.1, Letter.R], [Letter.tern 2 q.1, Letter.R])

theorem ruleOf_range (B : ℕ) : Set.range (ruleOf B) = {r : Rule B | IsRule B r} := by
  ext r
  constructor
  · rintro ⟨x, rfl⟩
    rcases x with ⟨q, b, d⟩ | d | q | ⟨q, hq⟩
    · exact Or.inl (Or.inl ⟨q, b, d, rfl⟩)
    · refine Or.inl (Or.inr ?_)
      fin_cases d
      · exact Or.inl rfl
      · exact Or.inr (Or.inl rfl)
      · exact Or.inr (Or.inr rfl)
    · exact Or.inr (Or.inl ⟨q, rfl⟩)
    · exact Or.inr (Or.inr ⟨q, hq.1, hq.2, rfl⟩)
  · rintro ((⟨q, b, d, rfl⟩ | h) | (⟨q, rfl⟩ | ⟨q, h1, h2, rfl⟩))
    · exact ⟨Sum.inl (q, b, d), rfl⟩
    · rcases h with rfl | rfl | rfl
      · exact ⟨Sum.inr (Sum.inl 0), rfl⟩
      · exact ⟨Sum.inr (Sum.inl 1), rfl⟩
      · exact ⟨Sum.inr (Sum.inl 2), rfl⟩
    · exact ⟨Sum.inr (Sum.inr (Sum.inl q)), rfl⟩
    · exact ⟨Sum.inr (Sum.inr (Sum.inr ⟨q, h1, h2⟩)), rfl⟩

theorem ruleOf_injective (B : ℕ) : Function.Injective (ruleOf B) := by
  rintro (⟨q, b, d⟩ | d | q | ⟨q, hq⟩) (⟨q', b', d'⟩ | d' | q' | ⟨q', hq'⟩) h
  all_goals first
    | (fin_cases d <;> simp [ruleOf, leftRuleOf, exchRule] at h; done)
    | (fin_cases d' <;> simp [ruleOf, leftRuleOf, exchRule] at h; done)
    | skip
  · simp_all [ruleOf, exchRule]
  · fin_cases d <;> fin_cases d' <;> simp_all [ruleOf, leftRuleOf]
  · simp_all [ruleOf]
  · simp [ruleOf] at h
  · simp [ruleOf] at h
  · simp_all [ruleOf]

theorem forbidden_ne (B : ℕ) :
    ((2 ^ (B + 1) / 2 - 1 : ℕ) : ZMod (2 ^ (B + 1))) ≠ ((2 ^ (B + 1) - 1 : ℕ) : ZMod (2 ^ (B + 1))) := by
  have hM : 2 ^ (B + 1) = 2 * 2 ^ B := by ring
  have hH : 2 ^ (B + 1) / 2 = 2 ^ B := by rw [hM]; omega
  have hpos : 1 ≤ 2 ^ B := Nat.one_le_two_pow
  intro h
  rw [ZMod.natCast_eq_natCast_iff', hH, hM, Nat.mod_eq_of_lt (by omega),
    Nat.mod_eq_of_lt (by omega)] at h
  omega

theorem oddIdx_card (B : ℕ) : Nat.card (OddIdx B) = 2 ^ (B + 1) - 2 := by
  classical
  rw [Nat.card_eq_fintype_card, Fintype.card_subtype]
  have : (Finset.univ.filter fun q : ZMod (2 ^ (B + 1)) =>
      q ≠ ((2 ^ (B + 1) / 2 - 1 : ℕ) : ZMod (2 ^ (B + 1))) ∧
      q ≠ ((2 ^ (B + 1) - 1 : ℕ) : ZMod (2 ^ (B + 1)))) =
      ({((2 ^ (B + 1) / 2 - 1 : ℕ) : ZMod (2 ^ (B + 1))),
        ((2 ^ (B + 1) - 1 : ℕ) : ZMod (2 ^ (B + 1)))} : Finset _)ᶜ := by
    ext q; simp
  rw [this, Finset.card_compl, Finset.card_pair (forbidden_ne B), ZMod.card]

theorem rule_count_holds (B : ℕ) : ruleCount B := by
  classical
  unfold ruleCount
  rw [← ruleOf_range, Set.ncard_range_of_injective (ruleOf_injective B)]
  have hpos : 2 ≤ 2 ^ (B + 1) := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ (B + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
  simp only [Nat.card_sum, Nat.card_prod, Nat.card_zmod, oddIdx_card, Nat.card_fin]
  omega

theorem depth_one_terminates_holds : depthOneTerminates := by
  rintro w hv ⟨s, hs0, hs⟩
  have hvalid : ∀ n, ValidWord 1 (s n) := by
    intro n
    induction n with
    | zero => rw [hs0]; exact hv
    | succ n ih => exact valid_preserved 1 _ _ ih (hs n)
  have hwf : WellFounded (Prod.Lex (· < ·) (Prod.Lex (· < ·) (· < ·)) : ℕ × ℕ × ℕ → ℕ × ℕ × ℕ → Prop) :=
    Prod.Lex.instWellFounded
  obtain ⟨n, hn⟩ := @WellFounded.not_rel_apply_succ _ _ ⟨hwf.apply⟩
    (fun n => (hWeight (wordValue (s n)), trits (s n), inversions (s n)))
  exact hn (depth_one_rank_holds _ _ (hvalid n) (hs n))

theorem claim : statement :=
  ⟨fun B _ => ⟨rule_count_holds B, valid_preserved B, aux_preserves_value B, term_realizes_T B,
      lift_orbit_holds B, project_inf_holds B, termination_equiv_holds B, aux_terminates B⟩,
    depth_one_rank_holds, depth_one_terminates_holds⟩

end Collatz.L917
