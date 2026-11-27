/-
Collatz/Wall/L284_DiagonalExactMu/Proof.lean -- proof of claim L284.

Wiki claim: wiki/theory/wall/wallk/L284_diagonal_exact_mu (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Word reading: `letters` agrees with the word below the depth, so
  Common's `wE` at depth r is the budget (`wE_letters`), and chains,
  partial sums and rho only read letters below the depth
  (`realized_congr`, `wE_congr`, `rho_congr`).
* The margin identity, unrolled: Common's `margin` on a realized
  chain, read on the word (`margin_word`); it forces `v_0`, and the
  exact steps then force every later state (`chain_unique`) -- (ii).
* (i) The composition count: letters of a realized chain are >= 1
  (Common's `Realized.e_pos`), so a budget-r word of depth r is the
  all-ones word (`composition_unique`); the constant chain at 1
  realizes it (`ones_realized`, from Common's `oneLoop_realized`), and
  the geometric telescope (`rhoOf_ones`, from Common's
  `rho_const_one`) evaluates `mu_-(r, r)` (`cell_minus_diag`,
  `mu_minus_diag`).
* (iii) Entry-letter parity: `3 v + 1 = 2^e` with v odd forces e
  even, since `2^(2k+1) = 2 * 4^k == 2 mod 3` (`entry_letter_even`);
  the all-ones word has entry letter 1, so the +1 diagonal is empty
  (`cell_plus_diag`). The forced start face is direct arithmetic
  (`two_pow_succ_lt_three_pow`).
* (iv) The rung: both mu identities from the closed form, and the
  word-extension identities by splitting the last term of rho
  (`rhoOf_snoc`) or its first term (`rhoOf_cons`).
* `claim` composes the four parts.
-/
import Collatz.Wall.L284_DiagonalExactMu.Statement

namespace Collatz.L284

/-! ### Reading a word as Common's letter function -/

theorem letters_lt {r : ℕ} (w : Fin r → ℕ) {i : ℕ} (h : i < r) :
    letters w i = w ⟨i, h⟩ := by
  simp [letters, h]

theorem wE_letters {r : ℕ} (w : Fin r → ℕ) : wE (letters w) r = budget w := by
  unfold budget
  show ∑ i ∈ Finset.range r, letters w i = _
  rw [← Fin.sum_univ_eq_sum_range (fun i => letters w i)]
  exact Finset.sum_congr rfl fun t _ => letters_lt w t.2

theorem realized_congr {c : ℤ} {r : ℕ} {v e e' : ℕ → ℕ} (h : ∀ i < r, e i = e' i)
    (hr : Realized c r v e) : Realized c r v e' :=
  ⟨hr.1, hr.2.1, fun i hi => by rw [← h i hi]; exact hr.2.2 i hi⟩

theorem wE_congr {r : ℕ} {e e' : ℕ → ℕ} (h : ∀ i < r, e i = e' i) {k : ℕ} (hk : k ≤ r) :
    wE e k = wE e' k :=
  Finset.sum_congr rfl fun i hi => h i (lt_of_lt_of_le (Finset.mem_range.mp hi) hk)

theorem rho_congr {r : ℕ} {e e' : ℕ → ℕ} (h : ∀ i < r, e i = e' i) : rho r e = rho r e' :=
  Finset.sum_congr rfl fun i hi => by
    rw [wE_congr h (le_of_lt (Finset.mem_range.mp hi))]

/-- Letters of a realized chain at odd sign are >= 1. -/
theorem one_le_letter {c : ℤ} (hc : c = 1 ∨ c = -1) {r : ℕ} {w : Fin r → ℕ} {v : ℕ → ℕ}
    (h : Realized c r v (letters w)) (t : Fin r) : 1 ≤ w t := by
  have hodd : Odd c := by
    rcases hc with rfl | rfl
    · exact odd_one
    · exact ⟨-1, by norm_num⟩
  have := h.e_pos hodd t.2
  rwa [letters_lt w t.2] at this

/-! ### The margin identity and the forced chain (ii) -/

theorem margin_word {c : ℤ} {r : ℕ} {w : Fin r → ℕ} {v : ℕ → ℕ}
    (h : Realized c r v (letters w)) :
    (3 : ℤ) ^ r * v 0 + c * rhoOf w = 2 ^ budget w := by
  have hm := margin h
  rw [wE_letters] at hm
  unfold rhoOf
  linarith

theorem chain_unique {c : ℤ} {r : ℕ} {w : Fin r → ℕ} {v v' : ℕ → ℕ}
    (h : Realized c r v (letters w)) (h' : Realized c r v' (letters w)) :
    ∀ i ≤ r, v' i = v i := by
  intro i
  induction i with
  | zero =>
    intro _
    have hm := margin_word h
    have hm' := margin_word h'
    have h3 : (3 : ℤ) ^ r * v' 0 = 3 ^ r * v 0 := by linarith
    exact_mod_cast mul_left_cancel₀ (pow_ne_zero r (by norm_num : (3 : ℤ) ≠ 0)) h3
  | succ n ih =>
    intro hn
    have hv := ih (by omega)
    have hs := h.2.2 n (by omega)
    have hs' := h'.2.2 n (by omega)
    rw [hv] at hs'
    have h2 : (2 : ℤ) ^ letters w n * v' (n + 1) = 2 ^ letters w n * v (n + 1) := by
      linarith
    exact_mod_cast mul_left_cancel₀ (pow_ne_zero _ (by norm_num : (2 : ℤ) ≠ 0)) h2

/-! ### The c = -1 diagonal (i) -/

theorem composition_unique {r : ℕ} (w : Fin r → ℕ) (h1 : ∀ t, 1 ≤ w t)
    (hs : budget w = r) : w = ones r := by
  have hsum : ∑ _t : Fin r, (1 : ℕ) = ∑ t, w t := by
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul, mul_one]
    exact hs.symm
  have hall := (Finset.sum_eq_sum_iff_of_le fun t _ => h1 t).mp hsum
  funext t
  exact (hall t (Finset.mem_univ t)).symm

theorem letters_ones {r : ℕ} {i : ℕ} (h : i < r) : letters (ones r) i = 1 := by
  rw [letters_lt _ h]
  rfl

theorem budget_ones (r : ℕ) : budget (ones r) = r := by
  simp [budget, ones]

theorem ones_realized (r : ℕ) : Realized (-1) r (fun _ => 1) (letters (ones r)) :=
  realized_congr (fun _ hi => (letters_ones hi).symm) (oneLoop_realized r)

theorem rhoOf_ones_add (r : ℕ) : rhoOf (ones r) + 2 ^ r = 3 ^ r := by
  unfold rhoOf
  rw [rho_congr (e' := fun _ => 1) fun _ hi => letters_ones hi]
  exact rho_const_one r

theorem rhoOf_ones (r : ℕ) : ((rhoOf (ones r) : ℕ) : ℤ) = 3 ^ r - 2 ^ r := by
  have h := congrArg (Nat.cast (R := ℤ)) (rhoOf_ones_add r)
  push_cast at h
  linarith

theorem cell_minus_diag (r : ℕ) : cell (-1) r r = {ones r} := by
  ext w
  constructor
  · rintro ⟨hb, v, hv⟩
    exact composition_unique w (one_le_letter (Or.inr rfl) hv) hb
  · rintro rfl
    exact ⟨budget_ones r, _, ones_realized r⟩

theorem mu_minus_diag (r : ℕ) : mu (-1) r r = rhoOf (ones r) := by
  unfold mu
  rw [cell_minus_diag, Set.image_singleton, csInf_singleton]

/-! ### The c = +1 diagonal (iii) -/

theorem entry_letter_even {r : ℕ} (hr : 1 ≤ r) {w : Fin r → ℕ} {v : ℕ → ℕ}
    (h : Realized 1 r v (letters w)) : Even (letters w (r - 1)) := by
  have hs := h.2.2 (r - 1) (by omega)
  have hr1 : r - 1 + 1 = r := by omega
  rw [hr1, h.2.1] at hs
  push_cast at hs
  have hn : 3 * v (r - 1) + 1 = 2 ^ letters w (r - 1) := by
    have : ((3 * v (r - 1) + 1 : ℕ) : ℤ) = ((2 ^ letters w (r - 1) : ℕ) : ℤ) := by
      push_cast
      linarith
    exact_mod_cast this
  rcases Nat.even_or_odd (letters w (r - 1)) with he | ⟨k, hk⟩
  · exact he
  · exfalso
    rw [hk, pow_succ, pow_mul] at hn
    have h4 : (2 ^ 2) ^ k % 3 = 1 := by
      rw [Nat.pow_mod]
      norm_num
    omega

theorem cell_plus_diag {r : ℕ} (hr : 1 ≤ r) : cell 1 r r = ∅ := by
  ext w
  simp only [Set.mem_empty_iff_false, iff_false]
  rintro ⟨hb, v, hv⟩
  have hw := composition_unique w (one_le_letter (Or.inl rfl) hv) hb
  have he := entry_letter_even hr hv
  rw [hw, letters_ones (by omega)] at he
  exact Nat.not_even_one he

theorem two_pow_succ_lt_three_pow {r : ℕ} (hr : 2 ≤ r) : 2 ^ (r + 1) < 3 ^ r := by
  induction r, hr using Nat.le_induction with
  | base => norm_num
  | succ n _ ih =>
    rw [pow_succ 2 (n + 1), pow_succ 3 n]
    omega

/-! ### The ladder rung (iv) -/

theorem letters_snoc_lt {r : ℕ} (w : Fin r → ℕ) {i : ℕ} (h : i < r) :
    letters (Fin.snoc (α := fun _ => ℕ) w 1) i = letters w i := by
  rw [letters_lt _ (by omega), letters_lt _ h]
  exact Fin.snoc_castSucc (α := fun _ => ℕ) (p := w) (x := 1) (i := ⟨i, h⟩)

theorem letters_cons_succ {r : ℕ} (w : Fin r → ℕ) {i : ℕ} (h : i < r) :
    letters (Fin.cons (α := fun _ => ℕ) 1 w) (i + 1) = letters w i := by
  rw [letters_lt _ (by omega), letters_lt _ h]
  exact Fin.cons_succ (α := fun _ => ℕ) (x := 1) (p := w) (i := ⟨i, h⟩)

theorem letters_cons_zero {r : ℕ} (w : Fin r → ℕ) :
    letters (Fin.cons (α := fun _ => ℕ) 1 w) 0 = 1 := by
  rw [letters_lt _ (by omega)]
  exact Fin.cons_zero (α := fun _ => ℕ) (x := 1) (p := w)

theorem rhoOf_snoc {r : ℕ} (w : Fin r → ℕ) :
    rhoOf (Fin.snoc (α := fun _ => ℕ) w 1) = 3 * rhoOf w + 2 ^ budget w := by
  have hc : ∀ i < r, letters (Fin.snoc (α := fun _ => ℕ) w 1) i = letters w i :=
    fun i hi => letters_snoc_lt w hi
  unfold rhoOf rho
  rw [Finset.sum_range_succ, Nat.add_sub_cancel, Nat.sub_self, pow_zero, one_mul,
    wE_congr hc le_rfl, wE_letters, Finset.mul_sum]
  congr 1
  refine Finset.sum_congr rfl fun i hi => ?_
  have hlt := Finset.mem_range.mp hi
  rw [wE_congr hc (le_of_lt hlt)]
  have hni : r - i = (r - 1 - i) + 1 := by omega
  rw [hni, pow_succ]
  ring

theorem rhoOf_cons {r : ℕ} (w : Fin r → ℕ) :
    rhoOf (Fin.cons (α := fun _ => ℕ) 1 w) = 3 ^ r + 2 * rhoOf w := by
  have hw : ∀ i ≤ r, wE (letters (Fin.cons (α := fun _ => ℕ) 1 w)) (i + 1)
      = wE (letters w) i + 1 := by
    intro i hi
    show ∑ k ∈ Finset.range (i + 1), _ = ∑ k ∈ Finset.range i, _ + 1
    rw [Finset.sum_range_succ', letters_cons_zero]
    congr 1
    exact Finset.sum_congr rfl fun k hk =>
      letters_cons_succ w (lt_of_lt_of_le (Finset.mem_range.mp hk) hi)
  unfold rhoOf rho
  rw [Finset.sum_range_succ', Nat.add_sub_cancel, Nat.sub_zero]
  have h0 : wE (letters (Fin.cons (α := fun _ => ℕ) 1 w)) 0 = 0 := by simp [wE]
  rw [h0, pow_zero, mul_one, add_comm, Finset.mul_sum]
  congr 1
  refine Finset.sum_congr rfl fun i hi => ?_
  have hlt := Finset.mem_range.mp hi
  rw [hw i (le_of_lt hlt)]
  have hni : r - (i + 1) = r - 1 - i := by omega
  rw [hni, pow_succ]
  ring

theorem snoc_ones (r : ℕ) : Fin.snoc (α := fun _ => ℕ) (ones r) 1 = ones (r + 1) := by
  funext i
  simp [Fin.snoc, ones]

theorem cons_ones (r : ℕ) : Fin.cons (α := fun _ => ℕ) 1 (ones r) = ones (r + 1) := by
  funext i
  refine Fin.cases ?_ (fun j => ?_) i
  · rfl
  · rfl

/-! ### The claim -/

theorem diagonalMinus_holds : diagonalMinus := fun r _ =>
  ⟨fun w h1 hs => composition_unique w h1 hs, cell_minus_diag r, ones_realized r,
    mu_minus_diag r, rhoOf_ones r⟩

theorem chainUnique_holds : chainUnique := fun _ _ _ _ _ _ h =>
  ⟨margin_word h, fun _ h' => chain_unique h h'⟩

theorem diagonalPlusEmpty_holds : diagonalPlusEmpty := by
  refine ⟨fun r hr => cell_plus_diag hr, fun r hr w v h => entry_letter_even hr h,
    fun r hr => letters_ones (by omega), fun r _ => ?_, by norm_num, fun r hr => ?_⟩
  · rw [rhoOf_ones]
    ring
  · have := two_pow_succ_lt_three_pow hr
    have hz : ((2 ^ (r + 1) : ℕ) : ℤ) < ((3 ^ r : ℕ) : ℤ) := by exact_mod_cast this
    push_cast at hz
    linarith

theorem ladderRung_holds : ladderRung := by
  refine ⟨fun r _ => ?_, fun r _ w => ⟨rhoOf_snoc w, rhoOf_cons w⟩,
    fun r _ => ⟨snoc_ones r, cons_ones r⟩⟩
  rw [mu_minus_diag, mu_minus_diag]
  have h0 := rhoOf_ones_add r
  have h1 := rhoOf_ones_add (r + 1)
  rw [pow_succ 2 r, pow_succ 3 r] at h1
  omega

theorem claim : statement :=
  ⟨diagonalMinus_holds, chainUnique_holds, diagonalPlusEmpty_holds, ladderRung_holds⟩

end Collatz.L284
