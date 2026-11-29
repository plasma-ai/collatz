/-
Collatz/SpinePotential/L8997_OriginalSourceRepetitionToll/Proof.lean -- proof of
claim L8997.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L8997_original_source_repetition_toll
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Runs: `Run x W y` chains the native-three steps `2 x' = 3 x + 1` /
  `2 x' = x` along a word in any commutative ring; it satisfies the affine
  identity `2^|W| y = P_W x + B_W` (`Run.affine`), splits along `++`
  (`Run.append_iff`) and gives the period identity along `V^r`
  (`Run.rep_pow`). The concatenation laws for `P`, `Q`, `B` are
  `wordP_append`, `wordQ_append`, `wordB_append`.
* The repetition toll (`part_toll`): the shortcut orbit of `m` is a run in
  ℤ (`run_of_follows`, `orbit_follows`); at the entry `x_a` the integer
  `R = Q_U (D x_a + B_V)` is positive, `2^L` divides `P_V^r R` and `P_V` is
  odd, and `R = P_(UV) m + B_(UV) - Q_V (P_U m + B_U)`.
* The Thue-Morse code: `thueMorse (2^k + j) = !thueMorse j` gives that the
  code begins `U V V` with `ℓ = 2^k` blocks each (`seg_code_decomp`); every
  block word has `P = 27`, `Q = 16`, `B ≤ 23`, and the invariant
  `11 B + 23 · 16^n ≤ 23 · 27^n` bounds the full carry by `23/11`
  (`flat_stats`, `tm_stats`).
* The agreement bound (`part_bound`): the toll gives `(4096/729)^ℓ <
  m + 23/11` for `ℓ = 2^k` with `H/24 < ℓ ≤ H/12`, then logarithms.
* The 2-adic source: existence by compatible integer approximants and
  adic completeness of ℤ_[2] (`fits_step`, `lim_exists`, `exists_source`);
  uniqueness since `P (z - z')` is divisible by every `2^n`
  (`hasCode_unique`).
* Irrationality (`part_irr`): for `z q = p` the integer `R_q` is divisible
  by `2^(12ℓ)` (`irr_dvd`), nonzero since zero would make the 2-adic orbit
  eventually periodic and hence Thue-Morse eventually periodic with period
  `2^k` (`irr_ne_zero`, `tm_not_periodic`), and `11 |R_q| ≤ 729^ℓ (11 |p| +
  23 |q|)` (`irr_bound`); `(4096/729)^ℓ` outgrows this as `ℓ → ∞`.
-/
import Collatz.SpinePotential.L8997_OriginalSourceRepetitionToll.Statement
import Mathlib

namespace Collatz.L8997

/-! ## Runs of the native-three shortcut step in a commutative ring -/

/-- `Run x W y`: the ring element `y` is reached from `x` by the steps
`2 x' = 3 x + 1` (letter 1) or `2 x' = x` (letter 0) along `W`. -/
def Run {R : Type*} [CommRing R] : R → List Bool → R → Prop
  | x, [], y => x = y
  | x, e :: W, y => ∃ x', 2 * x' = (if e then 3 * x + 1 else x) ∧ Run x' W y

section Ring
variable {R : Type*} [CommRing R]

theorem Run.affine : ∀ (W : List Bool) {x y : R}, Run x W y →
    (2 : R) ^ W.length * y = (wordP W : R) * x + (wordB W : R)
  | [], x, y, h => by
    simp only [Run] at h
    subst h
    simp [wordP, wordB]
  | e :: W, x, y, h => by
    obtain ⟨x', h2, hr⟩ := h
    have ih := Run.affine W hr
    cases e
    · simp only [Bool.false_eq_true, ite_false] at h2
      simp only [wordP, wordB, List.length_cons, List.count_cons] at ih ⊢
      simp only [beq_iff_eq, Bool.false_eq_true, ite_false, add_zero, zero_add]
      push_cast at ih ⊢
      linear_combination 2 * ih + (3 : R) ^ List.count true W * h2
    · simp only [ite_true] at h2
      simp only [wordP, wordB, List.length_cons, List.count_cons] at ih ⊢
      simp only [beq_self_eq_true, ite_true]
      push_cast at ih ⊢
      linear_combination 2 * ih + (3 : R) ^ List.count true W * h2

theorem Run.append_iff : ∀ (U V : List Bool) (x y : R),
    Run x (U ++ V) y ↔ ∃ z, Run x U z ∧ Run z V y
  | [], V, x, y => by
    simp only [List.nil_append, Run]
    exact ⟨fun h => ⟨x, rfl, h⟩, fun ⟨z, hz, h⟩ => hz ▸ h⟩
  | e :: U, V, x, y => by
    simp only [List.cons_append, Run]
    constructor
    · rintro ⟨x', h2, hr⟩
      obtain ⟨z, hz, hv⟩ := (Run.append_iff U V x' y).1 hr
      exact ⟨z, ⟨x', h2, hz⟩, hv⟩
    · rintro ⟨z, ⟨x', h2, hz⟩, hv⟩
      exact ⟨x', h2, (Run.append_iff U V x' y).2 ⟨z, hz, hv⟩⟩

theorem Run.single {e : Bool} {x y : R} :
    Run x [e] y ↔ 2 * y = (if e then 3 * x + 1 else x) := by
  simp only [Run]
  constructor
  · rintro ⟨x', h2, rfl⟩
    exact h2
  · intro h
    exact ⟨y, h, rfl⟩

/-- `Run` along `r` copies of `V`: the period identity. -/
theorem Run.rep_pow (V : List Bool) : ∀ (r : ℕ) {x y : R},
    Run x (List.replicate r V).flatten y →
    (wordQ V : R) ^ r * (((wordP V : R) - wordQ V) * y + wordB V) =
      (wordP V : R) ^ r * (((wordP V : R) - wordQ V) * x + wordB V)
  | 0, x, y, h => by
    simp only [List.replicate_zero, List.flatten_nil, Run] at h
    subst h
    simp
  | r + 1, x, y, h => by
    rw [List.replicate_succ, List.flatten_cons] at h
    obtain ⟨z, hz, hr⟩ := (Run.append_iff _ _ x y).1 h
    have h1 := Run.affine V hz
    have ih := Run.rep_pow V r hr
    simp only [wordQ, wordP] at h1 ih ⊢
    push_cast at h1 ih ⊢
    linear_combination ((2 : R) ^ V.length) * ih +
      ((3 : R) ^ V.count true) ^ r * ((3 : R) ^ V.count true - 2 ^ V.length) * h1

end Ring

theorem wordP_append (U V : List Bool) : wordP (U ++ V) = wordP U * wordP V := by
  simp [wordP, List.count_append, pow_add]

theorem wordQ_append (U V : List Bool) : wordQ (U ++ V) = wordQ U * wordQ V := by
  simp [wordQ, pow_add]

theorem wordB_append : ∀ (U V : List Bool),
    wordB (U ++ V) = wordP V * wordB U + wordQ U * wordB V
  | [], V => by simp [wordB, wordQ]
  | e :: U, V => by
    have ih := wordB_append U V
    simp only [List.cons_append, wordB, wordP_append, wordQ, List.length_cons, ih]
    cases e <;> simp [wordP, List.count_cons, pow_succ] <;> ring

theorem wordP_pos (W : List Bool) : 0 < wordP W := by simp [wordP]
theorem wordQ_pos (W : List Bool) : 0 < wordQ W := by simp [wordQ]

/-- Segments of an infinite word. -/
def seg (w : ℕ → Bool) (k n : ℕ) : List Bool := (List.range n).map (fun i => w (k + i))

theorem length_seg (w : ℕ → Bool) (k n : ℕ) : (seg w k n).length = n := by simp [seg]

theorem seg_succ (w : ℕ → Bool) (k n : ℕ) : seg w k (n + 1) = seg w k n ++ [w (k + n)] := by
  simp [seg, List.range_succ]

theorem seg_add (w : ℕ → Bool) (k n : ℕ) : ∀ m, seg w k (n + m) = seg w k n ++ seg w (k + n) m
  | 0 => by simp [seg]
  | m + 1 => by
    rw [← Nat.add_assoc, seg_succ, seg_succ, seg_add w k n m, List.append_assoc,
      Nat.add_assoc k n m]

theorem seg_getD (w : ℕ → Bool) (k n j : ℕ) (hj : j < n) : (seg w k n).getD j false = w (k + j) := by
  simp [seg, List.getD_eq_getElem?_getD, hj]

theorem seg_self (W : List Bool) : seg (fun j => W.getD j false) 0 W.length = W := by
  apply List.ext_getElem (by simp [length_seg])
  intro i h1 h2
  simp [seg, List.getElem_range, List.getElem_map, List.getElem?_eq_getElem h2]

theorem run_of_follows {R : Type*} [CommRing R] (x : ℕ → R) (w : ℕ → Bool) (H : ℕ)
    (h : ∀ j < H, 2 * x (j + 1) = if w j then 3 * x j + 1 else x j) :
    ∀ n k, k + n ≤ H → Run (x k) (seg w k n) (x (k + n))
  | 0, k, _ => by simp [seg, Run]
  | n + 1, k, hk => by
    rw [seg_succ, Run.append_iff]
    exact ⟨x (k + n), run_of_follows x w H h n k (by omega), Run.single.2 (h (k + n) (by omega))⟩

theorem orbit_follows {m : ℕ} {w : ℕ → Bool} {H : ℕ} (h : agrees m w H) :
    ∀ j < H, 2 * ((collatzT^[j + 1] m : ℕ) : ℤ) =
      if w j then 3 * ((collatzT^[j] m : ℕ) : ℤ) + 1 else ((collatzT^[j] m : ℕ) : ℤ) := by
  intro j hj
  have hp := h j hj
  simp only [parityVec] at hp
  rw [Function.iterate_succ_apply']
  generalize collatzT^[j] m = n at hp ⊢
  cases hw : w j
  · rw [hw] at hp
    simp only [Bool.false_eq_true, ite_false] at hp ⊢
    rw [collatzT_of_even hp]
    omega
  · rw [hw] at hp
    simp only [ite_true] at hp ⊢
    rw [collatzT_of_odd hp]
    omega

theorem admits_of_agrees {m : ℕ} {w : ℕ → Bool} {H n : ℕ} (h : agrees m w H) (hn : n ≤ H) :
    admits m (seg w 0 n) := by
  intro j hj
  rw [length_seg] at hj
  dsimp only
  simp only [seg_getD w 0 n j hj, Nat.zero_add]
  exact h j (by omega)

/-- The positive-integer part: the repetition toll at an original source. -/
theorem part_toll : ∀ (U V : List Bool) (r m : ℕ), 2 ≤ r → 0 < m →
      admits m (U ++ (List.replicate r V).flatten) → wordQ V < wordP V →
      ∃ R : ℤ, R = ((wordP V : ℤ) - wordQ V) * (wordP U * m + wordB U) + wordQ U * wordB V ∧
        0 < R ∧ (2 : ℤ) ^ (U.length + r * V.length) ∣ R ∧
        (2 : ℤ) ^ (U.length + r * V.length) ≤ R ∧
        R < wordP (U ++ V) * m + wordB (U ++ V) := by
  intro U V r m _ hm hadm hD
  set W := U ++ (List.replicate r V).flatten with hW
  have hrun : Run (m : ℤ) W ((collatzT^[W.length] m : ℕ) : ℤ) := by
    have := run_of_follows (fun j => ((collatzT^[j] m : ℕ) : ℤ)) (fun j => W.getD j false)
      W.length (fun j hj => orbit_follows hadm j hj) W.length 0 (by omega)
    simp only [Nat.zero_add] at this
    rw [seg_self] at this
    exact this
  obtain ⟨z, hU, hV⟩ := (Run.append_iff _ _ _ _).1 hrun
  have h1 := Run.affine U hU
  have h2 := Run.rep_pow V r hV
  have hQU : (wordQ U : ℤ) = 2 ^ U.length := by simp [wordQ]
  have hQV : (wordQ V : ℤ) = 2 ^ V.length := by simp [wordQ]
  have hPV : (wordP V : ℤ) = 3 ^ V.count true := by simp [wordP]
  have hDpos : 0 < (wordP V : ℤ) - wordQ V := by
    have : (wordQ V : ℤ) < wordP V := by exact_mod_cast hD
    linarith
  have hPU : 0 < (wordP U : ℤ) := by exact_mod_cast wordP_pos U
  have hQVpos : 0 < (wordQ V : ℤ) := by exact_mod_cast wordQ_pos V
  have hm' : (0 : ℤ) < m := by exact_mod_cast hm
  have hAU : (0 : ℤ) < wordP U * m + wordB U := by positivity
  have hR : ((wordP V : ℤ) - wordQ V) * (wordP U * m + wordB U) + wordQ U * wordB V =
      wordQ U * (((wordP V : ℤ) - wordQ V) * z + wordB V) := by
    rw [hQU]
    linear_combination (-(((wordP V : ℤ) - wordQ V))) * h1
  have hRpos : (0 : ℤ) < ((wordP V : ℤ) - wordQ V) * (wordP U * m + wordB U) +
      wordQ U * wordB V := by
    have : (0 : ℤ) ≤ wordQ U * wordB V := by positivity
    nlinarith
  have hRdvd : (2 : ℤ) ^ (U.length + r * V.length) ∣
      ((wordP V : ℤ) - wordQ V) * (wordP U * m + wordB U) + wordQ U * wordB V := by
    have hdvd : (2 : ℤ) ^ (U.length + r * V.length) ∣
        (wordP V : ℤ) ^ r * (((wordP V : ℤ) - wordQ V) * (wordP U * m + wordB U) +
          wordQ U * wordB V) := by
      refine ⟨((wordP V : ℤ) - wordQ V) * ((collatzT^[W.length] m : ℕ) : ℤ) + wordB V, ?_⟩
      rw [hR]
      have e : (wordP V : ℤ) ^ r * (↑(wordQ U) * ((↑(wordP V) - ↑(wordQ V)) * z + ↑(wordB V))) =
          ↑(wordQ U) * ((wordP V : ℤ) ^ r * ((↑(wordP V) - ↑(wordQ V)) * z + ↑(wordB V))) := by ring
      rw [e, ← h2, hQU, hQV]
      ring
    have hcop : IsCoprime ((2 : ℤ) ^ (U.length + r * V.length)) ((wordP V : ℤ) ^ r) := by
      rw [hPV, ← pow_mul]
      exact IsCoprime.pow (by exact ⟨-1, 1, by norm_num⟩)
    exact hcop.dvd_of_dvd_mul_left hdvd
  refine ⟨_, rfl, hRpos, hRdvd, Int.le_of_dvd hRpos hRdvd, ?_⟩
  rw [wordP_append, wordB_append]
  push_cast
  have : (0 : ℤ) < wordQ V * (wordP U * m + wordB U) := by positivity
  nlinarith

/-! ## The Thue-Morse code -/

theorem tm_zero : thueMorse 0 = false := by simp [thueMorse]

theorem tm_two_mul (j : ℕ) : thueMorse (2 * j) = thueMorse j := by
  rcases j with _ | i
  · simp [thueMorse]
  · rw [show 2 * (i + 1) = (2 * i + 1) + 1 by ring, thueMorse]
    have h1 : (2 * i + 1 + 1) % 2 = 0 := by omega
    have h2 : (2 * i + 1 + 1) / 2 = i + 1 := by omega
    simp [h1, h2]

theorem tm_two_mul_add_one (j : ℕ) : thueMorse (2 * j + 1) = !thueMorse j := by
  rw [thueMorse]
  have h1 : ¬ (2 * j + 1) % 2 = 0 := by omega
  have h2 : (2 * j + 1) / 2 = j := by omega
  simp [h1, h2]

theorem tm_two_pow_add (k : ℕ) : ∀ j, j < 2 ^ k → thueMorse (2 ^ k + j) = !thueMorse j := by
  induction k with
  | zero =>
    intro j hj
    have : j = 0 := by omega
    subst this
    simpa using tm_two_mul_add_one 0
  | succ k ih =>
    intro j hj
    obtain ⟨i, rfl | rfl⟩ : ∃ i, j = 2 * i ∨ j = 2 * i + 1 := ⟨j / 2, by omega⟩
    · have := ih i (by rw [pow_succ] at hj; omega)
      rw [show 2 ^ (k + 1) + 2 * i = 2 * (2 ^ k + i) by ring, tm_two_mul, tm_two_mul, this]
    · have := ih i (by rw [pow_succ] at hj; omega)
      rw [show 2 ^ (k + 1) + (2 * i + 1) = 2 * (2 ^ k + i) + 1 by ring, tm_two_mul_add_one,
        tm_two_mul_add_one, this]

theorem tm_two_pow_mul (k n : ℕ) : thueMorse (2 ^ k * n) = thueMorse n := by
  induction k with
  | zero => simp
  | succ k ih => rw [pow_succ, mul_comm (2 ^ k) 2, mul_assoc, tm_two_mul, ih]

/-- Thue-Morse is not eventually periodic with period `2 ^ k` from `2 ^ k` on. -/
theorem tm_not_periodic (k : ℕ) (h : ∀ i, 2 ^ k ≤ i → thueMorse (i + 2 ^ k) = thueMorse i) :
    False := by
  have key : ∀ n, 1 ≤ n → thueMorse (n + 1) = thueMorse n := by
    intro n hn
    have := h (2 ^ k * n) (by nlinarith [Nat.one_le_two_pow (n := k)])
    rw [show 2 ^ k * n + 2 ^ k = 2 ^ k * (n + 1) by ring, tm_two_pow_mul, tm_two_pow_mul] at this
    exact this
  have h1 := key 1 le_rfl
  have h2 := key 2 (by norm_num)
  have e1 : thueMorse 1 = true := by simpa [tm_zero] using tm_two_mul_add_one 0
  have e2 : thueMorse 2 = true := by simpa [e1] using tm_two_mul 1
  have e3 : thueMorse 3 = false := by simpa [e1] using tm_two_mul_add_one 1
  simp_all

/-- The Thue-Morse symbols at positions `a, a+1, ..., a+n-1`. -/
def tmSeg (a n : ℕ) : List Bool := (List.range n).map (fun i => thueMorse (a + i))

theorem tmSeg_succ (a n : ℕ) : tmSeg a (n + 1) = tmSeg a n ++ [thueMorse (a + n)] := by
  simp [tmSeg, List.range_succ]

theorem seg_tmCode_block (c : ℕ) : seg tmCode (4 * c) 4 = tmBlock (thueMorse c) := by
  have h0 : (4 * c) / 4 = c := by omega
  have h1 : (4 * c + 1) / 4 = c := by omega
  have h2 : (4 * c + 2) / 4 = c := by omega
  have h3 : (4 * c + 3) / 4 = c := by omega
  have g1 : (4 * c + 1) % 4 = 1 := by omega
  have g2 : (4 * c + 2) % 4 = 2 := by omega
  have g3 : (4 * c + 3) % 4 = 3 := by omega
  have g0 : (4 * c) % 4 = 0 := by omega
  cases hc : thueMorse c <;>
    simp [seg, List.range_succ, tmCode, tmBlock, hc, h0, h1, h2, h3, g0, g1, g2, g3]

theorem seg_tmCode (a : ℕ) : ∀ n, seg tmCode (4 * a) (4 * n) = (tmSeg a n).flatMap tmBlock
  | 0 => by simp [seg, tmSeg]
  | n + 1 => by
    rw [show 4 * (n + 1) = 4 * n + 4 by ring, seg_add, seg_tmCode a n, tmSeg_succ,
      show 4 * a + 4 * n = 4 * (a + n) by ring, seg_tmCode_block]
    simp

theorem length_tmSeg (a n : ℕ) : (tmSeg a n).length = n := by simp [tmSeg]

theorem flat_stats : ∀ bs : List Bool,
    wordP (bs.flatMap tmBlock) = 27 ^ bs.length ∧ wordQ (bs.flatMap tmBlock) = 16 ^ bs.length ∧
      11 * wordB (bs.flatMap tmBlock) + 23 * 16 ^ bs.length ≤ 23 * 27 ^ bs.length
  | [] => by simp [wordP, wordQ, wordB]
  | b :: bs => by
    obtain ⟨hp, hq, hb⟩ := flat_stats bs
    have hblk : wordP (tmBlock b) = 27 ∧ wordQ (tmBlock b) = 16 ∧ wordB (tmBlock b) ≤ 23 := by
      cases b <;> simp [tmBlock, wordP, wordQ, wordB]
    obtain ⟨hp1, hq1, hb1⟩ := hblk
    rw [List.flatMap_cons, List.length_cons, wordP_append, wordQ_append, wordB_append, hp, hq,
      hp1, hq1]
    refine ⟨by ring, by ring, ?_⟩
    have hab := Nat.mul_le_mul_left (27 ^ bs.length) hb1
    rw [pow_succ, pow_succ]
    linarith

/-- The first `ℓ` blocks of the code. -/
def tmU (ℓ : ℕ) : List Bool := (tmSeg 0 ℓ).flatMap tmBlock

/-- The `ℓ` blocks of the code starting at block `ℓ`. -/
def tmV (ℓ : ℕ) : List Bool := (tmSeg ℓ ℓ).flatMap tmBlock

theorem tmSeg_double (k : ℕ) : tmSeg (2 ^ (k + 1)) (2 ^ k) = tmSeg (2 ^ k) (2 ^ k) := by
  apply List.map_congr_left
  intro i hi
  rw [List.mem_range] at hi
  have h1 := tm_two_pow_add (k + 1) i (by rw [pow_succ]; omega)
  have h2 := tm_two_pow_add k i hi
  simp only [h1, h2]

theorem seg_U (ℓ : ℕ) : seg tmCode 0 (4 * ℓ) = tmU ℓ := by
  have := seg_tmCode 0 ℓ
  simp only [Nat.mul_zero] at this
  exact this

theorem seg_V1 (ℓ : ℕ) : seg tmCode (4 * ℓ) (4 * ℓ) = tmV ℓ := seg_tmCode ℓ ℓ

theorem seg_V2 (k : ℕ) : seg tmCode (4 * 2 ^ (k + 1)) (4 * 2 ^ k) = tmV (2 ^ k) := by
  rw [seg_tmCode, tmSeg_double]
  rfl

theorem tm_stats (ℓ : ℕ) :
    wordP (tmU ℓ) = 27 ^ ℓ ∧ wordP (tmV ℓ) = 27 ^ ℓ ∧ wordQ (tmV ℓ) = 16 ^ ℓ ∧
      wordP (tmU ℓ ++ tmV ℓ) = 729 ^ ℓ ∧
      11 * wordB (tmU ℓ ++ tmV ℓ) ≤ 23 * 729 ^ ℓ := by
  obtain ⟨a1, -, -⟩ := flat_stats (tmSeg 0 ℓ)
  obtain ⟨b1, b2, -⟩ := flat_stats (tmSeg ℓ ℓ)
  obtain ⟨c1, -, c3⟩ := flat_stats (tmSeg 0 ℓ ++ tmSeg ℓ ℓ)
  simp only [length_tmSeg, List.length_append] at a1 b1 b2 c1 c3
  have e : (tmSeg 0 ℓ ++ tmSeg ℓ ℓ).flatMap tmBlock = tmU ℓ ++ tmV ℓ := by
    simp [tmU, tmV, List.flatMap_append]
  rw [e] at c1 c3
  have h729 : (729 : ℕ) ^ ℓ = 27 ^ (ℓ + ℓ) := by
    rw [pow_add, ← mul_pow]
    norm_num
  refine ⟨a1, b1, b2, ?_, ?_⟩
  · rw [c1, h729]
  · rw [h729]; omega

theorem seg_code_decomp (k : ℕ) :
    seg tmCode 0 (12 * 2 ^ k) = tmU (2 ^ k) ++ (List.replicate 2 (tmV (2 ^ k))).flatten := by
  have e1 : 12 * 2 ^ k = 4 * 2 ^ k + (4 * 2 ^ k + 4 * 2 ^ k) := by ring
  have e2 : 0 + 4 * 2 ^ k = 4 * 2 ^ k := by ring
  have e3 : 4 * 2 ^ k + 4 * 2 ^ k = 4 * 2 ^ (k + 1) := by ring
  rw [e1, seg_add, seg_add, e2, e3, seg_U, seg_V1, seg_V2]
  simp

theorem length_tmU (ℓ : ℕ) : (tmU ℓ).length = 4 * ℓ := by
  rw [← seg_U, length_seg]

theorem length_tmV (ℓ : ℕ) : (tmV ℓ).length = 4 * ℓ := by
  rw [← seg_V1, length_seg]

theorem exists_scale (H : ℕ) (hH : 12 ≤ H) : ∃ k : ℕ, 12 * 2 ^ k ≤ H ∧ H < 24 * 2 ^ k := by
  have hq : 1 ≤ H / 12 := by omega
  refine ⟨Nat.log 2 (H / 12), ?_, ?_⟩
  · have := Nat.pow_log_le_self 2 (show H / 12 ≠ 0 by omega)
    omega
  · have := Nat.lt_pow_succ_log_self (b := 2) (by norm_num) (H / 12)
    rw [pow_succ] at this
    omega

theorem part_bound : ∀ m H : ℕ, 0 < m → 12 ≤ H → agrees m tmCode H →
      (H : ℝ) < 24 * Real.log (m + 23 / 11) / Real.log (4096 / 729) := by
  intro m H hm hH hag
  obtain ⟨k, hk1, hk2⟩ := exists_scale H hH
  set ℓ := 2 ^ k with hℓ
  have hadm : admits m (tmU ℓ ++ (List.replicate 2 (tmV ℓ)).flatten) := by
    rw [← seg_code_decomp]
    exact admits_of_agrees hag hk1
  obtain ⟨hpU, hpV, hqV, hpUV, hbUV⟩ := tm_stats ℓ
  have hD : wordQ (tmV ℓ) < wordP (tmV ℓ) := by
    rw [hqV, hpV]
    exact Nat.pow_lt_pow_left (by norm_num) (by positivity)
  obtain ⟨R, -, -, -, hlow, hup⟩ := part_toll (tmU ℓ) (tmV ℓ) 2 m le_rfl hm hadm hD
  rw [length_tmU, length_tmV] at hlow
  rw [hpUV] at hup
  have e12 : 4 * ℓ + 2 * (4 * ℓ) = 12 * ℓ := by ring
  rw [e12] at hlow
  have hbU : (11 : ℤ) * wordB (tmU ℓ ++ tmV ℓ) ≤ 23 * 729 ^ ℓ := by exact_mod_cast hbUV
  have hint : (11 : ℤ) * 4096 ^ ℓ < 729 ^ ℓ * (11 * m + 23) := by
    have h2 : (2 : ℤ) ^ (12 * ℓ) = 4096 ^ ℓ := by rw [pow_mul]; norm_num
    rw [h2] at hlow
    push_cast at hup
    nlinarith
  have hreal : (4096 / 729 : ℝ) ^ ℓ < m + 23 / 11 := by
    have h : (11 : ℝ) * 4096 ^ ℓ < 729 ^ ℓ * (11 * m + 23) := by exact_mod_cast hint
    have h729 : (0 : ℝ) < 729 ^ ℓ := by positivity
    rw [div_pow, div_lt_iff₀ h729]
    nlinarith
  have hc : 1 < (4096 / 729 : ℝ) := by norm_num
  have hlog : 0 < Real.log (4096 / 729) := Real.log_pos hc
  have h3 : Real.log ((4096 / 729 : ℝ) ^ ℓ) < Real.log (m + 23 / 11) :=
    Real.log_lt_log (by positivity) hreal
  rw [Real.log_pow] at h3
  rw [lt_div_iff₀ hlog]
  have hH' : (H : ℝ) < 24 * ℓ := by exact_mod_cast hk2
  nlinarith

/-! ## Existence of the 2-adic source -/

theorem lim_exists (z : ℕ → ℤ) (hz : ∀ n, (2 : ℤ) ^ n ∣ z (n + 1) - z n) :
    ∃ L : ℤ_[2], ∀ n, (2 : ℤ_[2]) ^ n ∣ L - (z n : ℤ_[2]) := by
  have hmono : ∀ m n, m ≤ n → (2 : ℤ) ^ m ∣ z n - z m := by
    intro m n hmn
    induction n, hmn using Nat.le_induction with
    | base => simp
    | succ n hmn ih =>
      have h1 := hz n
      have h2 : (2 : ℤ) ^ m ∣ (2 : ℤ) ^ n := pow_dvd_pow 2 hmn
      have : z (n + 1) - z m = (z (n + 1) - z n) + (z n - z m) := by ring
      rw [this]
      exact dvd_add (h2.trans h1) ih
  have hP := (IsAdicComplete.toIsPrecomplete (I := IsLocalRing.maximalIdeal ℤ_[2])
    (M := ℤ_[2])).prec (f := fun n => (z n : ℤ_[2])) (by
    intro m n hmn
    simp only [← Ideal.one_eq_top, smul_eq_mul, mul_one, SModEq.sub_mem,
      PadicInt.maximalIdeal_eq_span_p, Ideal.span_singleton_pow, Ideal.mem_span_singleton]
    have := hmono m n hmn
    have h := (PadicInt.pow_p_dvd_int_iff (p := 2) m (z m - z n)).2 (by
      have := (dvd_neg.2 this)
      simpa using this)
    simpa using h)
  obtain ⟨L, hL⟩ := hP
  refine ⟨L, fun n => ?_⟩
  have := hL n
  simp only [← Ideal.one_eq_top, smul_eq_mul, mul_one, SModEq.sub_mem,
    PadicInt.maximalIdeal_eq_span_p, Ideal.span_singleton_pow, Ideal.mem_span_singleton] at this
  exact dvd_sub_comm.1 (by simpa using this)

theorem wordP_seg_succ (w : ℕ → Bool) (n : ℕ) :
    wordP (seg w 0 (n + 1)) = wordP (seg w 0 n) * (if w n then 3 else 1) := by
  rw [seg_succ, wordP_append, Nat.zero_add]
  cases hw : w n <;> simp [wordP, hw]

theorem wordB_seg_succ (w : ℕ → Bool) (n : ℕ) :
    wordB (seg w 0 (n + 1)) = (if w n then 3 else 1) * wordB (seg w 0 n) +
      (if w n then 2 ^ n else 0) := by
  rw [seg_succ, wordB_append]
  have hq : wordQ (seg w 0 n) = 2 ^ n := by simp [wordQ, length_seg]
  rw [hq, Nat.zero_add]
  cases hw : w n <;> simp [wordP, wordB, hw]

/-- `z` fits the first `n` letters of `w`. -/
def Fits (w : ℕ → Bool) (n : ℕ) (z : ℤ) : Prop :=
  (2 : ℤ) ^ n ∣ (wordP (seg w 0 n) : ℤ) * z + wordB (seg w 0 n)

theorem fits_step (w : ℕ → Bool) (n : ℕ) (z : ℤ) (h : Fits w n z) :
    ∃ z' : ℤ, Fits w (n + 1) z' ∧ (2 : ℤ) ^ n ∣ z' - z := by
  obtain ⟨u, hu⟩ := h
  have hodd : Odd (wordP (seg w 0 n)) := by
    unfold wordP; exact Odd.pow (by decide)
  obtain ⟨t, ht⟩ := hodd
  have ht' : (wordP (seg w 0 n) : ℤ) = 2 * t + 1 := by exact_mod_cast ht
  -- choose the carry bit `c`
  obtain ⟨c, hc0, hc1, hcpar⟩ : ∃ c : ℤ, (c = 0 ∨ c = 1) ∧ 0 ≤ c ∧
      2 ∣ (if w n then 3 * (u + (2 * t + 1) * c) + 1 else u + (2 * t + 1) * c) := by
    cases hw : w n
    · rcases Int.even_or_odd u with ⟨s, hs⟩ | ⟨s, hs⟩
      · exact ⟨0, Or.inl rfl, le_rfl, ⟨s, by simp; omega⟩⟩
      · exact ⟨1, Or.inr rfl, by norm_num, ⟨s + 1 + t, by simp; omega⟩⟩
    · rcases Int.even_or_odd u with ⟨s, hs⟩ | ⟨s, hs⟩
      · exact ⟨1, Or.inr rfl, by norm_num, ⟨3 * s + 3 * t + 2, by simp; omega⟩⟩
      · exact ⟨0, Or.inl rfl, le_rfl, ⟨3 * s + 2, by simp; omega⟩⟩
  obtain ⟨d, hd⟩ := hcpar
  refine ⟨z + 2 ^ n * c, ⟨d, ?_⟩, ⟨c, by ring⟩⟩
  rw [wordP_seg_succ, wordB_seg_succ]
  push_cast
  rw [ht'] at hu ⊢
  cases hw : w n
  · simp only [hw, Bool.false_eq_true, ite_false] at hd ⊢
    linear_combination hu + (2 : ℤ) ^ n * hd
  · simp only [hw, ite_true] at hd ⊢
    linear_combination 3 * hu + (2 : ℤ) ^ n * hd

theorem exists_fits_seq (w : ℕ → Bool) :
    ∃ z : ℕ → ℤ, ∀ n, Fits w n (z n) ∧ (2 : ℤ) ^ n ∣ z (n + 1) - z n := by
  choose f hf1 hf2 using (fun n z (h : Fits w n z) => fits_step w n z h)
  let g : ∀ n, {z : ℤ // Fits w n z} := fun n =>
    Nat.rec ⟨0, by unfold Fits; simp⟩ (fun n a => ⟨f n a.1 a.2, hf1 n a.1 a.2⟩) n
  exact ⟨fun n => (g n).1, fun n => ⟨(g n).2, hf2 n _ _⟩⟩

theorem exists_source (w : ℕ → Bool) : ∃ z : ℤ_[2], HasCode w z := by
  obtain ⟨zs, hzs⟩ := exists_fits_seq w
  obtain ⟨L, hL⟩ := lim_exists zs (fun n => (hzs n).2)
  have hx : ∀ j, ∃ y : ℤ_[2], (2 : ℤ_[2]) ^ j * y =
      (wordP (seg w 0 j) : ℤ_[2]) * L + wordB (seg w 0 j) := by
    intro j
    obtain ⟨u, hu⟩ := (hzs j).1
    obtain ⟨v, hv⟩ := hL j
    refine ⟨(wordP (seg w 0 j) : ℤ_[2]) * v + u, ?_⟩
    have hu' : (wordP (seg w 0 j) : ℤ_[2]) * (zs j : ℤ_[2]) + wordB (seg w 0 j) =
        2 ^ j * (u : ℤ_[2]) := by exact_mod_cast congrArg (Int.cast : ℤ → ℤ_[2]) hu
    linear_combination (-(wordP (seg w 0 j) : ℤ_[2])) * hv - hu'
  choose x hx using hx
  refine ⟨L, x, ?_, ?_⟩
  · have := hx 0
    simpa [seg, wordP, wordB] using this
  · intro j
    have h1 := hx j
    have h2 := hx (j + 1)
    have e1 := congrArg (Nat.cast : ℕ → ℤ_[2]) (wordP_seg_succ w j)
    have e2 := congrArg (Nat.cast : ℕ → ℤ_[2]) (wordB_seg_succ w j)
    push_cast at e1 e2
    have hne : (2 : ℤ_[2]) ^ j ≠ 0 := pow_ne_zero _ two_ne_zero
    apply mul_left_cancel₀ hne
    cases hw : w j
    · simp only [hw, Bool.false_eq_true, ite_false] at e1 e2 ⊢
      rw [e1, e2] at h2
      linear_combination h2 - h1
    · simp only [hw, ite_true] at e1 e2 ⊢
      rw [e1, e2] at h2
      linear_combination h2 - 3 * h1

/-! ## Uniqueness of the 2-adic source -/

theorem norm_wordP (W : List Bool) : ‖(wordP W : ℤ_[2])‖ = 1 := by
  rw [PadicInt.norm_natCast_eq_one_iff]
  have : Odd (wordP W) := by unfold wordP; exact Odd.pow (by decide)
  exact (Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2
    fun h => (Nat.not_even_iff_odd.2 this) (even_iff_two_dvd.2 h)

theorem norm_two : ‖(2 : ℤ_[2])‖ = 1 / 2 := by
  have := PadicInt.norm_p (p := 2)
  simpa using this

theorem hasCode_chain {w : ℕ → Bool} {z : ℤ_[2]} (x : ℕ → ℤ_[2]) (hx0 : x 0 = z)
    (hx : ∀ j, 2 * x (j + 1) = if w j then 3 * x j + 1 else x j) (n : ℕ) :
    (2 : ℤ_[2]) ^ n * x n = (wordP (seg w 0 n) : ℤ_[2]) * z + wordB (seg w 0 n) := by
  have h := run_of_follows x w n (fun j _ => hx j) n 0 (by omega)
  have := Run.affine _ h
  rw [length_seg, hx0, Nat.zero_add] at this
  exact this

theorem hasCode_unique {w : ℕ → Bool} {z z' : ℤ_[2]} (h : HasCode w z) (h' : HasCode w z') :
    z = z' := by
  obtain ⟨x, hx0, hx⟩ := h
  obtain ⟨y, hy0, hy⟩ := h'
  have key : ∀ n : ℕ, ‖z - z'‖ ≤ (1 / 2 : ℝ) ^ n := by
    intro n
    have e1 := hasCode_chain x hx0 hx n
    have e2 := hasCode_chain y hy0 hy n
    have e : (wordP (seg w 0 n) : ℤ_[2]) * (z - z') = 2 ^ n * (x n - y n) := by
      linear_combination e2 - e1
    have hn := congrArg (fun a : ℤ_[2] => ‖a‖) e
    simp only [norm_mul, norm_wordP, one_mul, norm_pow, norm_two] at hn
    rw [hn]
    have : ‖x n - y n‖ ≤ 1 := PadicInt.norm_le_one _
    calc (1 / 2 : ℝ) ^ n * ‖x n - y n‖ ≤ (1 / 2 : ℝ) ^ n * 1 := by gcongr
      _ = (1 / 2 : ℝ) ^ n := by simp
  by_contra hne
  have hpos : 0 < ‖z - z'‖ := norm_pos_iff.2 (sub_ne_zero.2 hne)
  obtain ⟨n, hn⟩ := exists_pow_lt_of_lt_one hpos (by norm_num : (1 / 2 : ℝ) < 1)
  exact absurd (key n) (not_le.2 hn)

/-! ## Irrationality of the source -/

/-- The integer `R_q = D (P_U p + B_U q) + Q_U B_V q` of the irrationality argument. -/
def Rq (U V : List Bool) (p q : ℤ) : ℤ :=
  ((wordP V : ℤ) - wordQ V) * (wordP U * p + wordB U * q) + wordQ U * wordB V * q

theorem irr_chain {z : ℤ_[2]} (x : ℕ → ℤ_[2]) (hx0 : x 0 = z)
    (hx : ∀ j, 2 * x (j + 1) = if tmCode j then 3 * x j + 1 else x j) (k : ℕ) :
    Run z (tmU (2 ^ k)) (x (4 * 2 ^ k)) ∧ Run (x (4 * 2 ^ k)) (tmV (2 ^ k)) (x (4 * 2 ^ (k + 1))) ∧
      Run (x (4 * 2 ^ (k + 1))) (tmV (2 ^ k)) (x (12 * 2 ^ k)) := by
  have h1 := run_of_follows x tmCode (12 * 2 ^ k) (fun j _ => hx j) (4 * 2 ^ k) 0 (by omega)
  have h2 := run_of_follows x tmCode (12 * 2 ^ k) (fun j _ => hx j) (4 * 2 ^ k) (4 * 2 ^ k)
    (by omega)
  have h3 := run_of_follows x tmCode (12 * 2 ^ k) (fun j _ => hx j) (4 * 2 ^ k)
    (4 * 2 ^ (k + 1)) (by rw [pow_succ]; omega)
  have e1 : 0 + 4 * 2 ^ k = 4 * 2 ^ k := by ring
  have e2 : 4 * 2 ^ k + 4 * 2 ^ k = 4 * 2 ^ (k + 1) := by ring
  have e3 : 4 * 2 ^ (k + 1) + 4 * 2 ^ k = 12 * 2 ^ k := by ring
  rw [e1, hx0, seg_U] at h1
  rw [e2, seg_V1] at h2
  rw [e3, seg_V2] at h3
  exact ⟨h1, h2, h3⟩

theorem irr_dvd (k : ℕ) {z : ℤ_[2]} (x : ℕ → ℤ_[2]) (hx0 : x 0 = z)
    (hx : ∀ j, 2 * x (j + 1) = if tmCode j then 3 * x j + 1 else x j) (p q : ℤ)
    (hq : z * q = p) :
    (2 : ℤ) ^ (12 * 2 ^ k) ∣ Rq (tmU (2 ^ k)) (tmV (2 ^ k)) p q := by
  obtain ⟨hU, hV1, hV2⟩ := irr_chain x hx0 hx k
  set U := tmU (2 ^ k)
  set V := tmV (2 ^ k)
  have hA := Run.affine U hU
  have hVV : Run (x (4 * 2 ^ k)) (List.replicate 2 V).flatten (x (12 * 2 ^ k)) := by
    simp only [List.replicate_succ, List.replicate_zero, List.flatten_cons, List.flatten_nil,
      List.append_nil]
    exact (Run.append_iff _ _ _ _).2 ⟨_, hV1, hV2⟩
  have h2 := Run.rep_pow V 2 hVV
  have hlenU : U.length = 4 * 2 ^ k := length_tmU _
  have hlenV : V.length = 4 * 2 ^ k := length_tmV _
  have hdvd : (2 : ℤ_[2]) ^ (12 * 2 ^ k) ∣
      ((wordP V : ℤ_[2]) ^ 2 * (Rq U V p q : ℤ) : ℤ_[2]) := by
    refine ⟨q * (((wordP V : ℤ_[2]) - wordQ V) * x (12 * 2 ^ k) + wordB V), ?_⟩
    have hQU : (wordQ U : ℤ_[2]) = 2 ^ (4 * 2 ^ k) := by simp [wordQ, hlenU]
    have hQV : (wordQ V : ℤ_[2]) = 2 ^ (4 * 2 ^ k) := by simp [wordQ, hlenV]
    rw [hlenU] at hA
    rw [hQV] at h2
    have h3 : (2 : ℤ_[2]) ^ (12 * 2 ^ k) = (2 ^ (4 * 2 ^ k)) ^ 3 := by
      rw [← pow_mul]; ring_nf
    simp only [Rq]
    push_cast
    rw [hQU, hQV, h3]
    linear_combination (-(2 ^ (4 * 2 ^ k) * (q : ℤ_[2]))) * h2 -
      ((wordP V : ℤ_[2]) ^ 2 * ((wordP V : ℤ_[2]) - 2 ^ (4 * 2 ^ k)) * q) * hA -
      ((wordP V : ℤ_[2]) ^ 2 * ((wordP V : ℤ_[2]) - 2 ^ (4 * 2 ^ k)) * wordP U) * hq
  have hdvd' : (2 : ℤ) ^ (12 * 2 ^ k) ∣ (wordP V : ℤ) ^ 2 * Rq U V p q := by
    have := (PadicInt.pow_p_dvd_int_iff (p := 2) (12 * 2 ^ k) ((wordP V : ℤ) ^ 2 * Rq U V p q)).1
      (by simpa using hdvd)
    simpa using this
  have hcop : IsCoprime ((2 : ℤ) ^ (12 * 2 ^ k)) ((wordP V : ℤ) ^ 2) := by
    have : (wordP V : ℤ) ^ 2 = 3 ^ (V.count true * 2) := by simp [wordP, pow_mul]
    rw [this]
    exact IsCoprime.pow (by exact ⟨-1, 1, by norm_num⟩)
  exact hcop.dvd_of_dvd_mul_left hdvd'

theorem two_not_dvd_one : ¬ (2 : ℤ_[2]) ∣ 1 := by
  intro h
  have := PadicInt.isUnit_iff.1 (isUnit_of_dvd_one h)
  rw [norm_two] at this
  norm_num at this

theorem eq_of_eq_code {w : ℕ → Bool} {x : ℕ → ℤ_[2]}
    (hx : ∀ j, 2 * x (j + 1) = if w j then 3 * x j + 1 else x j) {i j : ℕ} (h : x i = x j) :
    w i = w j := by
  have hi := hx i
  have hj := hx j
  rw [h] at hi
  cases hwi : w i <;> cases hwj : w j
  · rfl
  · simp only [hwi, hwj, Bool.false_eq_true, ite_false, ite_true] at hi hj
    exact absurd ⟨x (j + 1) - 3 * x (i + 1), by linear_combination (-1) * hj + 3 * hi⟩
      two_not_dvd_one
  · simp only [hwi, hwj, Bool.false_eq_true, ite_false, ite_true] at hi hj
    exact absurd ⟨x (i + 1) - 3 * x (j + 1), by linear_combination (-1) * hi + 3 * hj⟩
      two_not_dvd_one
  · rfl

theorem x_periodic {w : ℕ → Bool} {x : ℕ → ℤ_[2]}
    (hx : ∀ j, 2 * x (j + 1) = if w j then 3 * x j + 1 else x j) (a b : ℕ)
    (h : x (a + b) = x a) : ∀ i, x (a + b + i) = x (a + i)
  | 0 => by simpa using h
  | i + 1 => by
    have ih := x_periodic hx a b h i
    have hw := eq_of_eq_code hx ih
    have h1 := hx (a + b + i)
    have h2 := hx (a + i)
    rw [hw, ih] at h1
    exact mul_left_cancel₀ two_ne_zero (h1.trans h2.symm)

theorem tmCode_two (i : ℕ) : tmCode (4 * i + 2) = thueMorse i := by
  have h1 : (4 * i + 2) / 4 = i := by omega
  have h2 : (4 * i + 2) % 4 = 2 := by omega
  cases hc : thueMorse i <;> simp [tmCode, tmBlock, hc, h1, h2]

theorem irr_ne_zero (k : ℕ) {z : ℤ_[2]} (x : ℕ → ℤ_[2]) (hx0 : x 0 = z)
    (hx : ∀ j, 2 * x (j + 1) = if tmCode j then 3 * x j + 1 else x j) (p q : ℤ)
    (hq : z * q = p) (hq0 : q ≠ 0) : Rq (tmU (2 ^ k)) (tmV (2 ^ k)) p q ≠ 0 := by
  intro hR
  obtain ⟨hU, hV1, hV2⟩ := irr_chain x hx0 hx k
  have hA := Run.affine _ hU
  have hB := Run.affine _ hV1
  have hlenU : (tmU (2 ^ k)).length = 4 * 2 ^ k := length_tmU _
  rw [hlenU] at hA
  have hQU : (wordQ (tmU (2 ^ k)) : ℤ_[2]) = 2 ^ (4 * 2 ^ k) := by simp [wordQ, hlenU]
  have hQUne : (2 : ℤ_[2]) ^ (4 * 2 ^ k) ≠ 0 := pow_ne_zero _ two_ne_zero
  have hqne : (q : ℤ_[2]) ≠ 0 := by exact_mod_cast hq0
  have hR' : (Rq (tmU (2 ^ k)) (tmV (2 ^ k)) p q : ℤ_[2]) = 0 := by exact_mod_cast hR
  simp only [Rq] at hR'
  push_cast at hR'
  rw [hQU] at hR'
  have hD : ((wordP (tmV (2 ^ k)) : ℤ_[2]) - wordQ (tmV (2 ^ k))) * x (4 * 2 ^ k) +
      wordB (tmV (2 ^ k)) = 0 := by
    have : (2 ^ (4 * 2 ^ k) * (q : ℤ_[2])) * (((wordP (tmV (2 ^ k)) : ℤ_[2]) -
        wordQ (tmV (2 ^ k))) * x (4 * 2 ^ k) + wordB (tmV (2 ^ k))) = 0 := by
      linear_combination hR' + (((wordP (tmV (2 ^ k)) : ℤ_[2]) - wordQ (tmV (2 ^ k))) * q) * hA +
        (((wordP (tmV (2 ^ k)) : ℤ_[2]) - wordQ (tmV (2 ^ k))) * wordP (tmU (2 ^ k))) * hq
    rcases mul_eq_zero.1 this with h | h
    · exact absurd h (mul_ne_zero hQUne hqne)
    · exact h
  have hlenV : (tmV (2 ^ k)).length = 4 * 2 ^ k := length_tmV _
  have hQV : (wordQ (tmV (2 ^ k)) : ℤ_[2]) = 2 ^ (4 * 2 ^ k) := by simp [wordQ, hlenV]
  rw [hlenV] at hB
  rw [hQV] at hD
  have hy : x (4 * 2 ^ (k + 1)) = x (4 * 2 ^ k) := by
    apply mul_left_cancel₀ hQUne
    linear_combination hB + hD
  have hper := x_periodic hx (4 * 2 ^ k) (4 * 2 ^ k)
    (by rw [show 4 * 2 ^ k + 4 * 2 ^ k = 4 * 2 ^ (k + 1) by ring]; exact hy)
  apply tm_not_periodic k
  intro i hi
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hi
  have h1 := eq_of_eq_code hx (hper (4 * m + 2))
  rw [show 4 * 2 ^ k + 4 * 2 ^ k + (4 * m + 2) = 4 * (2 ^ k + 2 ^ k + m) + 2 by ring,
    show 4 * 2 ^ k + (4 * m + 2) = 4 * (2 ^ k + m) + 2 by ring, tmCode_two, tmCode_two] at h1
  rw [show 2 ^ k + m + 2 ^ k = 2 ^ k + 2 ^ k + m by ring]
  exact h1

theorem irr_bound (ℓ : ℕ) (p q : ℤ) :
    11 * |Rq (tmU ℓ) (tmV ℓ) p q| ≤ 729 ^ ℓ * (11 * |p| + 23 * |q|) := by
  obtain ⟨hpU, hpV, hqV, hpUV, hbUV⟩ := tm_stats ℓ
  have hB := wordB_append (tmU ℓ) (tmV ℓ)
  have hbUV' : (11 : ℤ) * (wordP (tmV ℓ) * wordB (tmU ℓ) + wordQ (tmU ℓ) * wordB (tmV ℓ)) ≤
      23 * 729 ^ ℓ := by
    rw [hB] at hbUV
    exact_mod_cast hbUV
  have hD0 : (0 : ℤ) ≤ (wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ) := by
    have : wordQ (tmV ℓ) ≤ wordP (tmV ℓ) := by
      rw [hqV, hpV]; exact Nat.pow_le_pow_left (by norm_num) ℓ
    have : (wordQ (tmV ℓ) : ℤ) ≤ wordP (tmV ℓ) := by exact_mod_cast this
    linarith
  have hDle : (wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ) ≤ wordP (tmV ℓ) := by
    have : (0 : ℤ) ≤ wordQ (tmV ℓ) := by positivity
    linarith
  have hPU : (wordP (tmU ℓ) : ℤ) = 27 ^ ℓ := by exact_mod_cast hpU
  have hPV : (wordP (tmV ℓ) : ℤ) = 27 ^ ℓ := by exact_mod_cast hpV
  have h729 : (27 : ℤ) ^ ℓ * 27 ^ ℓ = 729 ^ ℓ := by rw [← mul_pow]; norm_num
  have hc1 : 0 ≤ ((wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ)) * wordP (tmU ℓ) := by positivity
  have hc2 : 0 ≤ ((wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ)) * wordB (tmU ℓ) +
      wordQ (tmU ℓ) * wordB (tmV ℓ) := by positivity
  have hc1' : ((wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ)) * wordP (tmU ℓ) ≤ 729 ^ ℓ := by
    rw [← h729, hPU]
    calc ((wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ)) * 27 ^ ℓ ≤ (wordP (tmV ℓ) : ℤ) * 27 ^ ℓ := by
          gcongr
      _ = 27 ^ ℓ * 27 ^ ℓ := by rw [hPV]
  have hc2' : ((wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ)) * wordB (tmU ℓ) +
      wordQ (tmU ℓ) * wordB (tmV ℓ) ≤ wordP (tmV ℓ) * wordB (tmU ℓ) +
        wordQ (tmU ℓ) * wordB (tmV ℓ) := by
    have : (0 : ℤ) ≤ wordQ (tmV ℓ) * wordB (tmU ℓ) := by positivity
    nlinarith
  have hRq : Rq (tmU ℓ) (tmV ℓ) p q =
      (((wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ)) * wordP (tmU ℓ)) * p +
        (((wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ)) * wordB (tmU ℓ) +
          wordQ (tmU ℓ) * wordB (tmV ℓ)) * q := by
    simp only [Rq]; ring
  have habs : |Rq (tmU ℓ) (tmV ℓ) p q| ≤
      (((wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ)) * wordP (tmU ℓ)) * |p| +
        (((wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ)) * wordB (tmU ℓ) +
          wordQ (tmU ℓ) * wordB (tmV ℓ)) * |q| := by
    rw [hRq]
    refine (abs_add_le _ _).trans (le_of_eq ?_)
    rw [abs_mul (((wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ)) * wordP (tmU ℓ)) p, abs_of_nonneg hc1,
      abs_mul (((wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ)) * wordB (tmU ℓ) +
        wordQ (tmU ℓ) * wordB (tmV ℓ)) q, abs_of_nonneg hc2]
  have hp0 := abs_nonneg p
  have hq0 := abs_nonneg q
  have e1 : (((wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ)) * wordP (tmU ℓ)) * |p| ≤ 729 ^ ℓ * |p| :=
    mul_le_mul_of_nonneg_right hc1' hp0
  have e2 : (((wordP (tmV ℓ) : ℤ) - wordQ (tmV ℓ)) * wordB (tmU ℓ) +
          wordQ (tmU ℓ) * wordB (tmV ℓ)) * |q| ≤
        (wordP (tmV ℓ) * wordB (tmU ℓ) + wordQ (tmU ℓ) * wordB (tmV ℓ)) * |q| :=
    mul_le_mul_of_nonneg_right hc2' hq0
  have e3 : 11 * ((wordP (tmV ℓ) * wordB (tmU ℓ) + wordQ (tmU ℓ) * wordB (tmV ℓ) : ℤ) * |q|) ≤
      23 * 729 ^ ℓ * |q| := by nlinarith
  nlinarith

theorem part_irr : ∀ z : ℤ_[2], HasCode tmCode z → Irrational2 z := by
  rintro z ⟨x, hx0, hx⟩ ⟨p, q, hqodd, hq⟩
  have hq0 : q ≠ 0 := by rintro rfl; simp at hqodd
  obtain ⟨k, hk⟩ : ∃ k : ℕ, (11 * |p| + 23 * |q|).toNat < 2 ^ k :=
    ⟨_, Nat.lt_two_pow_self⟩
  set ℓ := 2 ^ k with hℓ
  have hdvd := irr_dvd k x hx0 hx p q hq
  have hne := irr_ne_zero k x hx0 hx p q hq hq0
  have hb := irr_bound ℓ p q
  have hle : (2 : ℤ) ^ (12 * ℓ) ≤ |Rq (tmU ℓ) (tmV ℓ) p q| :=
    Int.le_of_dvd (abs_pos.2 hne) ((dvd_abs _ _).2 hdvd)
  have h4096 : (5 : ℤ) ^ ℓ * 729 ^ ℓ ≤ 2 ^ (12 * ℓ) := by
    rw [← mul_pow, pow_mul]
    exact pow_le_pow_left₀ (by norm_num) (by norm_num) ℓ
  have hMle : 11 * |p| + 23 * |q| ≤ ((11 * |p| + 23 * |q|).toNat : ℤ) := Int.self_le_toNat _
  have hk' : ((11 * |p| + 23 * |q|).toNat : ℤ) < ℓ := by exact_mod_cast hk
  have h5 : (ℓ : ℤ) < 5 ^ ℓ := by exact_mod_cast Nat.lt_pow_self (by norm_num : 1 < 5)
  have hpos : (0 : ℤ) < 729 ^ ℓ := by positivity
  have : 729 ^ ℓ * (11 * 5 ^ ℓ) ≤ 729 ^ ℓ * (11 * |p| + 23 * |q|) := by nlinarith
  have := le_of_mul_le_mul_left this hpos
  linarith

theorem claim : statement :=
  ⟨part_toll,
    ⟨(let ⟨z, hz⟩ := exists_source tmCode; ⟨z, hz, fun y hy => hasCode_unique hy hz⟩), part_irr⟩,
    part_bound⟩

end Collatz.L8997
