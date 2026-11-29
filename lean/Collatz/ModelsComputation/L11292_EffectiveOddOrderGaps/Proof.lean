/-
Collatz/ModelsComputation/L11292_EffectiveOddOrderGaps/Proof.lean --
proof of claim L11292.

Wiki claim: wiki/theory/models_computation/fixed_source_rigidity/L11292_effective_odd_order_gaps
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Growth and digit identities of the ordinary path: positivity,
  strict increase, `y_j < 2^(B+j)`, and for two equal digit factors the
  identity `q^l (y_(b+l) - y_(a+l)) = p^l (y_b - y_a)`, whence
  `q^l <= y_b - y_a` by coprimality and `l < B + b` (`IsPath.gap_bound`;
  the all-zero-digit version is `IsPath.zero_bound`).
* Hankel determinants over `F_2`: row reduction by a fitted recurrence
  turns `H_(m0+1)` into a block upper-triangular matrix with an
  anti-triangular corner, so an invertible `H_d` and a first
  recurrence failure at `m0 >= d` give an invertible `H_(m0+1)`
  (`hankel_step`; the case `d = 0` is the first-order step).
* The first discrepancy is bounded by a pigeonhole on `d`-bit states:
  a repeated state makes two digit factors equal up to the first
  failure, and `gap_bound` caps their length (`fitted_bound`).
* The first order comes from the first nonzero digit (`first_order`),
  the next order from the fitted recurrence (`next_order`), and
  unboundedness by induction on the next-order step.
-/

import Mathlib
import Collatz.ModelsComputation.L11292_EffectiveOddOrderGaps.Statement

namespace Collatz.L11292

theorem triangular_det_ne_zero {F : Type} [Field F] (f : ℕ) (δ : ℕ → F) (d : ℕ)
    (h0 : ∀ m < d + f, δ m = 0) (h1 : δ (d + f) ≠ 0) :
    (Matrix.of fun u v : Fin (f + 1) => δ (u + d + v)).det ≠ 0 := by
  set C : Matrix (Fin (f + 1)) (Fin (f + 1)) F := Matrix.of fun u v : Fin (f + 1) => δ (u + d + v)
  have hperm := Matrix.det_permute' (Fin.revPerm : Equiv.Perm (Fin (f + 1))) C
  have hlow : (C.submatrix id Fin.revPerm).BlockTriangular OrderDual.toDual := by
    intro u v huv
    simp only [Matrix.submatrix_apply, id, C, Matrix.of_apply, Fin.revPerm_apply, Fin.val_rev]
    apply h0
    have : (OrderDual.toDual v) < (OrderDual.toDual u) := huv
    have : (u : ℕ) < v := by exact_mod_cast huv
    omega
  rw [Matrix.det_of_isLowerTriangular _ hlow] at hperm
  intro hC
  rw [hC, mul_zero] at hperm
  have : ∏ i : Fin (f + 1), (C.submatrix id Fin.revPerm) i i ≠ 0 := by
    rw [Finset.prod_ne_zero_iff]
    intro u _
    simp only [Matrix.submatrix_apply, id, C, Matrix.of_apply, Fin.revPerm_apply, Fin.val_rev]
    have : (u : ℕ) + d + (f + 1 - (u + 1)) = d + f := by omega
    rw [this]; exact h1
  exact this hperm

theorem hankel_transform {F : Type} [Field F] (z : ℕ → F) (d f : ℕ) (r : ℕ → F) :
    ∃ P : Matrix (Fin (d + (f + 1))) (Fin (d + (f + 1))) F,
      P * (Matrix.of fun i j : Fin (d + (f + 1)) => z (i + j)) =
        Matrix.of fun i j : Fin (d + (f + 1)) =>
          if (i : ℕ) < d then z (i + j)
          else z ((i - d + j) + d) - ∑ t ∈ Finset.range d, r t * z ((i - d + j) + t) := by
  classical
  let n := d + (f + 1)
  let Q : Matrix (Fin n) (Fin n) F := Matrix.of fun i j =>
    if d ≤ (i : ℕ) ∧ (i : ℕ) - d ≤ j ∧ (j : ℕ) < i then r ((j : ℕ) + d - i) else 0
  refine ⟨1 - Q, ?_⟩
  ext i c
  rw [sub_mul, one_mul, Matrix.sub_apply, Matrix.mul_apply]
  simp only [Q, Matrix.of_apply]
  by_cases hi : (i : ℕ) < d
  · have : ∀ j : Fin n, (if d ≤ (i : ℕ) ∧ (i : ℕ) - d ≤ j ∧ (j : ℕ) < i then r ((j : ℕ) + d - i) else 0) * z (j + c) = 0 := by
      intro j
      have : ¬ (d ≤ (i : ℕ) ∧ (i : ℕ) - d ≤ j ∧ (j : ℕ) < i) := by omega
      simp only [this, ite_false, zero_mul]
    simp only [this, Finset.sum_const_zero, hi, ite_true, sub_zero]
  · simp only [hi, ite_false]
    have hdi : d ≤ (i : ℕ) := by omega
    have key : ∑ j : Fin n, (if d ≤ (i : ℕ) ∧ (i : ℕ) - d ≤ j ∧ (j : ℕ) < i then r ((j : ℕ) + d - i) else 0) * z (j + c)
        = ∑ t ∈ Finset.range d, r t * z ((i - d + c) + t) := by
      rw [Fin.sum_univ_eq_sum_range (fun j => (if d ≤ (i : ℕ) ∧ (i : ℕ) - d ≤ j ∧ j < (i : ℕ) then r (j + d - i) else 0) * z (j + (c : ℕ))) n]
      have hin : (i : ℕ) ≤ n := i.2.le
      have : ∀ j ∈ Finset.range n, (if d ≤ (i : ℕ) ∧ (i : ℕ) - d ≤ j ∧ j < (i : ℕ) then r (j + d - i) else 0) * z (j + (c : ℕ))
          = if j ∈ Finset.Ico ((i : ℕ) - d) i then r (j + d - i) * z (j + (c : ℕ)) else 0 := by
        intro j _
        by_cases h : (i : ℕ) - d ≤ j ∧ j < (i : ℕ)
        · have h2 := Finset.mem_Ico.2 h
          simp only [h2, h, hdi, and_self, ite_true]
        · have h2 : j ∉ Finset.Ico ((i : ℕ) - d) i := fun h' => h (Finset.mem_Ico.1 h')
          have h3 : ¬ (d ≤ (i : ℕ) ∧ (i : ℕ) - d ≤ j ∧ j < (i : ℕ)) := fun h' => h h'.2
          simp only [h2, h3, ite_false, zero_mul]
      rw [Finset.sum_congr rfl this, ← Finset.sum_filter]
      have hf : Finset.filter (fun j => j ∈ Finset.Ico ((i : ℕ) - d) i) (Finset.range n) = Finset.Ico ((i : ℕ) - d) i := by
        ext j; simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_Ico]; omega
      rw [hf, Finset.sum_Ico_eq_sum_range]
      have hlen : (i : ℕ) - ((i : ℕ) - d) = d := by omega
      rw [hlen]
      apply Finset.sum_congr rfl
      intro t ht
      have ht' := Finset.mem_range.1 ht
      have e1 : (i : ℕ) - d + t + d - i = t := by omega
      rw [e1]
      congr 2
      omega
    rw [key]
    have e2 : (i : ℕ) + c = (i - d + c) + d := by omega
    rw [e2]

theorem hankel_step {F : Type} [Field F] (z : ℕ → F) (d f : ℕ) (r : ℕ → F)
    (hdet : (Matrix.of fun i j : Fin d => z (i + j)).det ≠ 0)
    (h0 : ∀ m < d + f, z (m + d) = ∑ t ∈ Finset.range d, r t * z (m + t))
    (h1 : z (d + f + d) ≠ ∑ t ∈ Finset.range d, r t * z (d + f + t)) :
    (Matrix.of fun i j : Fin (d + (f + 1)) => z (i + j)).det ≠ 0 := by
  classical
  obtain ⟨P, hP⟩ := hankel_transform z d f r
  set δ : ℕ → F := fun m => z (m + d) - ∑ t ∈ Finset.range d, r t * z (m + t) with hδ
  have hδ0 : ∀ m < d + f, δ m = 0 := fun m hm => by simp only [hδ, h0 m hm, sub_self]
  have hδ1 : δ (d + f) ≠ 0 := by
    simp only [hδ]; exact sub_ne_zero.2 h1
  have hC := triangular_det_ne_zero f δ d hδ0 hδ1
  set H' : Matrix (Fin (d + (f + 1))) (Fin (d + (f + 1))) F :=
    Matrix.of fun i j : Fin (d + (f + 1)) =>
      if (i : ℕ) < d then z (i + j)
      else z ((i - d + j) + d) - ∑ t ∈ Finset.range d, r t * z ((i - d + j) + t) with hH'
  have hblock : H'.submatrix finSumFinEquiv finSumFinEquiv =
      Matrix.fromBlocks (Matrix.of fun i j : Fin d => z (i + j))
        (Matrix.of fun (i : Fin d) (v : Fin (f + 1)) => z (i + (d + v))) 0
        (Matrix.of fun u v : Fin (f + 1) => δ (u + d + v)) := by
    ext i j
    rcases i with i | i <;> rcases j with j | j
    · simp [hH']
    · simp [hH']
    · simp only [hH', Matrix.submatrix_apply, finSumFinEquiv_apply_right, finSumFinEquiv_apply_left,
        Matrix.of_apply, Fin.val_natAdd, Fin.val_castAdd, Matrix.fromBlocks_apply₂₁, Matrix.zero_apply]
      have : ¬ (d + (i : ℕ) < d) := by omega
      simp only [this, ite_false]
      have e1 : d + (i : ℕ) - d + j = i + j := by omega
      rw [e1]
      have := hδ0 (i + j) (by have := i.2; have := j.2; omega)
      simpa [hδ, add_comm] using this
    · simp only [hH', Matrix.submatrix_apply, finSumFinEquiv_apply_right,
        Matrix.of_apply, Fin.val_natAdd, Matrix.fromBlocks_apply₂₂]
      have : ¬ (d + (i : ℕ) < d) := by omega
      simp only [this, ite_false]
      have e1 : d + (i : ℕ) - d + (d + j) = i + d + j := by omega
      rw [e1]
  have hdetH' : H'.det ≠ 0 := by
    rw [← Matrix.det_submatrix_equiv_self finSumFinEquiv H', hblock,
      Matrix.det_fromBlocks_zero₂₁]
    exact mul_ne_zero hdet hC
  intro hH
  apply hdetH'
  have := congrArg Matrix.det hP
  rw [Matrix.det_mul, hH, mul_zero] at this
  exact this.symm

/-- The hypotheses on the path. -/
structure IsPath (p q : ℕ) (y e : ℕ → ℤ) : Prop where
  two_le : 2 ≤ q
  lt : q < p
  lt_two : p < 2 * q
  coprime : Nat.Coprime p q
  pos0 : 0 < y 0
  digit : ∀ j, e j = 0 ∨ e j = 1
  step : ∀ j, (q : ℤ) * y (j + 1) = p * y j + ((p : ℤ) - q) * e j

variable {p q : ℕ} {y e : ℕ → ℤ}

theorem IsPath.y_pos (h : IsPath p q y e) : ∀ j, 0 < y j := by
  intro j
  induction j with
  | zero => exact h.pos0
  | succ j ih =>
    have h1 := h.step j
    have h2 : (q : ℤ) < p := by exact_mod_cast h.lt
    have h3 : 0 ≤ e j := by rcases h.digit j with h | h <;> simp [h]
    have h4 : (0 : ℤ) < q := by have := h.two_le; omega
    nlinarith

theorem IsPath.y_lt_succ (h : IsPath p q y e) (j : ℕ) : y j < y (j + 1) := by
  have h1 := h.step j
  have h2 : (q : ℤ) < p := by exact_mod_cast h.lt
  have h3 : 0 ≤ e j := by rcases h.digit j with h | h <;> simp [h]
  have h4 : (0 : ℤ) < q := by have := h.two_le; omega
  have := h.y_pos j
  have : (q : ℤ) * y j < q * y (j + 1) := by nlinarith
  exact lt_of_mul_lt_mul_left this h4.le

theorem IsPath.y_lt_pow (h : IsPath p q y e) {B : ℕ} (hB : y 0 < 2 ^ B) :
    ∀ j, y j < 2 ^ (B + j) := by
  have key : ∀ j, y j + 1 ≤ 2 ^ (B + j) := by
    intro j
    induction j with
    | zero => simpa using hB
    | succ j ih =>
      have h1 := h.step j
      have h2 : (q : ℤ) < p := by exact_mod_cast h.lt
      have h2' : (p : ℤ) < 2 * q := by exact_mod_cast h.lt_two
      have h3 : e j ≤ 1 := by rcases h.digit j with h | h <;> simp [h]
      have h4 : (0 : ℤ) < q := by have := h.two_le; omega
      have h5 := h.y_pos j
      have h6 : (q : ℤ) * (y (j + 1) + 1) ≤ p * (y j + 1) := by nlinarith
      have h7 : (q : ℤ) * (y (j + 1) + 1) < q * (2 * (y j + 1)) := by nlinarith
      have h8 := lt_of_mul_lt_mul_left h7 h4.le
      rw [show B + (j + 1) = (B + j) + 1 by ring, pow_succ]
      omega
  intro j; have := key j; omega

theorem IsPath.digits_eq (h : IsPath p q y e) {a b : ℕ} :
    ∀ l, (∀ i < l, e (a + i) = e (b + i)) →
      (q : ℤ) ^ l * (y (b + l) - y (a + l)) = (p : ℤ) ^ l * (y b - y a) := by
  intro l
  induction l with
  | zero => intro _; simp
  | succ l ih =>
    intro hd
    have ih' := ih (fun i hi => hd i (by omega))
    have hl := hd l (by omega)
    have r1 := h.step (a + l)
    have r2 := h.step (b + l)
    have : (q : ℤ) * (y (b + (l + 1)) - y (a + (l + 1))) = p * (y (b + l) - y (a + l)) := by
      rw [← add_assoc, ← add_assoc]; rw [hl] at r1; linear_combination r2 - r1
    calc (q : ℤ) ^ (l + 1) * (y (b + (l + 1)) - y (a + (l + 1)))
        = q ^ l * (q * (y (b + (l + 1)) - y (a + (l + 1)))) := by ring
      _ = q ^ l * (p * (y (b + l) - y (a + l))) := by rw [this]
      _ = p * (q ^ l * (y (b + l) - y (a + l))) := by ring
      _ = p * (p ^ l * (y b - y a)) := by rw [ih']
      _ = (p : ℤ) ^ (l + 1) * (y b - y a) := by ring

theorem IsPath.gap_bound (h : IsPath p q y e) {B : ℕ} (hB : y 0 < 2 ^ B) {a b l : ℕ}
    (hab : a < b) (hd : ∀ i < l, e (a + i) = e (b + i)) : l < B + b := by
  have hid := h.digits_eq l hd
  have hcop : IsCoprime ((q : ℤ) ^ l) ((p : ℤ) ^ l) :=
    (Nat.isCoprime_iff_coprime.2 h.coprime.symm).pow
  have hd0 : (q : ℤ) ^ l ∣ (y b - y a) * (p : ℤ) ^ l := by
    rw [mul_comm]; exact Dvd.intro _ hid
  have hdvd : (q : ℤ) ^ l ∣ y b - y a := hcop.dvd_of_dvd_mul_right hd0
  have hmono : ∀ j k, j < k → y j < y k := by
    intro j k hjk
    induction k, hjk using Nat.le_induction with
    | base => exact h.y_lt_succ j
    | succ k hk ih => exact lt_trans ih (h.y_lt_succ k)
  have hpos : 0 < y b - y a := by have := hmono a b hab; omega
  have hle := Int.le_of_dvd hpos hdvd
  have h1 : (2 : ℤ) ^ l ≤ (q : ℤ) ^ l :=
    pow_le_pow_left₀ (by norm_num) (by exact_mod_cast h.two_le) l
  have h2 := h.y_lt_pow hB b
  have h3 := h.y_pos a
  have : (2 : ℤ) ^ l < 2 ^ (B + b) := by omega
  exact (pow_lt_pow_iff_right₀ (by norm_num : (1 : ℤ) < 2)).1 this

theorem IsPath.zero_bound (h : IsPath p q y e) {B : ℕ} (hB : y 0 < 2 ^ B) {a l : ℕ}
    (hd : ∀ i < l, e (a + i) = 0) : l < B + a := by
  have hid := h.digits_eq (a := a) (b := a) l (fun _ _ => rfl)
  -- compare against the zero-digit path via a direct induction
  have key : ∀ l, (∀ i < l, e (a + i) = 0) → (q : ℤ) ^ l * y (a + l) = (p : ℤ) ^ l * y a := by
    intro l
    induction l with
    | zero => intro _; simp
    | succ l ih =>
      intro hd
      have ih' := ih (fun i hi => hd i (by omega))
      have r1 := h.step (a + l)
      rw [hd l (by omega)] at r1
      have r1' : (q : ℤ) * y (a + (l + 1)) = p * y (a + l) := by rw [← add_assoc, r1]; ring
      calc (q : ℤ) ^ (l + 1) * y (a + (l + 1)) = q ^ l * (q * y (a + (l + 1))) := by ring
        _ = q ^ l * (p * y (a + l)) := by rw [r1']
        _ = p * (q ^ l * y (a + l)) := by ring
        _ = p * (p ^ l * y a) := by rw [ih']
        _ = (p : ℤ) ^ (l + 1) * y a := by ring
  have hid := key l hd
  have hcop : IsCoprime ((q : ℤ) ^ l) ((p : ℤ) ^ l) :=
    (Nat.isCoprime_iff_coprime.2 h.coprime.symm).pow
  have hd0 : (q : ℤ) ^ l ∣ y a * (p : ℤ) ^ l := by
    rw [mul_comm]; exact Dvd.intro _ hid
  have hdvd : (q : ℤ) ^ l ∣ y a := hcop.dvd_of_dvd_mul_right hd0
  have hle := Int.le_of_dvd (h.y_pos a) hdvd
  have h1 : (2 : ℤ) ^ l ≤ (q : ℤ) ^ l :=
    pow_le_pow_left₀ (by norm_num) (by exact_mod_cast h.two_le) l
  have h2 := h.y_lt_pow hB a
  have : (2 : ℤ) ^ l < 2 ^ (B + a) := by omega
  exact (pow_lt_pow_iff_right₀ (by norm_num : (1 : ℤ) < 2)).1 this

/-- The digit sequence read from index `s + 1`, over `F_2`. -/
def digitF2 (e : ℕ → ℤ) (s : ℕ) (j : ℕ) : ZMod 2 := ((e (s + 1 + j) : ℤ) : ZMod 2)

theorem digit_cast_eq {a b : ℤ} (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1)
    (h : (a : ZMod 2) = (b : ZMod 2)) : a = b := by
  rcases ha with ha | ha <;> rcases hb with hb | hb <;> subst ha <;> subst hb <;>
    first | rfl | (exfalso; revert h; decide)

theorem digit_cast_ne_zero {a : ℤ} (ha : a = 0 ∨ a = 1) (h : (a : ZMod 2) ≠ 0) : a = 1 := by
  rcases ha with ha | ha
  · subst ha; exact absurd (by simp) h
  · exact ha

theorem odd_iff_cast_ne_zero (n : ℤ) : Odd n ↔ (n : ZMod 2) ≠ 0 := by
  rw [Ne, ZMod.intCast_eq_zero_iff_even, Int.not_even_iff_odd]

theorem hankelDet_cast (e : ℕ → ℤ) (s d : ℕ) :
    ((hankelDet e s d : ℤ) : ZMod 2) =
      (Matrix.of fun i j : Fin d => digitF2 e s (i + j)).det := by
  unfold hankelDet
  rw [show (((Matrix.of fun i j : Fin d => e (s + i + j + 1)).det : ℤ) : ZMod 2) =
    Int.castRingHom (ZMod 2) (Matrix.of fun i j : Fin d => e (s + i + j + 1)).det from rfl,
    RingHom.map_det]
  congr 1
  ext i j
  simp only [RingHom.mapMatrix_apply, Matrix.map_apply, Matrix.of_apply, eq_intCast, digitF2]
  rw [show s + (i : ℕ) + j + 1 = s + 1 + (i + j) by omega]


/-- A fitted recurrence of order `d` that holds on `m < K` forces `K + d` to be
short: a repeated `d`-bit state makes two digit factors equal. -/
theorem fitted_bound (h : IsPath p q y e) {B : ℕ} (hB : y 0 < 2 ^ B) (s d : ℕ)
    (r : ℕ → ZMod 2) {K : ℕ}
    (hK : ∀ m < K, digitF2 e s (m + d) = ∑ t ∈ Finset.range d, r t * digitF2 e s (m + t)) :
    K + d ≤ B + s + 2 ^ (d + 1) := by
  classical
  let f : Fin (2 ^ d + 1) → (Fin d → ZMod 2) := fun a i => digitF2 e s (a + i)
  have hcard : Fintype.card (Fin d → ZMod 2) < Fintype.card (Fin (2 ^ d + 1)) := by
    simp
  obtain ⟨x, x', hne, hfx⟩ := Fintype.exists_ne_map_eq_of_card_lt f hcard
  -- order the two indices
  obtain ⟨a, b, hab, hbd, hst⟩ : ∃ a b : ℕ, a < b ∧ b ≤ 2 ^ d ∧
      ∀ i < d, digitF2 e s (a + i) = digitF2 e s (b + i) := by
    rcases lt_or_gt_of_ne (Fin.val_ne_of_ne hne) with hlt | hlt
    · exact ⟨x, x', hlt, by have := x'.2; omega, fun i hi => congrFun hfx ⟨i, hi⟩⟩
    · exact ⟨x', x, hlt, by have := x.2; omega, fun i hi => (congrFun hfx ⟨i, hi⟩).symm⟩
  have heq : ∀ i, i < K + d - b → digitF2 e s (a + i) = digitF2 e s (b + i) := by
    intro i
    induction i using Nat.strong_induction_on with
    | _ i ih =>
      intro hi
      by_cases hid : i < d
      · exact hst i hid
      · obtain ⟨m, rfl⟩ : ∃ m, i = m + d := ⟨i - d, by omega⟩
        have e1 : a + (m + d) = (a + m) + d := by ring
        have e2 : b + (m + d) = (b + m) + d := by ring
        rw [e1, e2, hK (a + m) (by omega), hK (b + m) (by omega)]
        apply Finset.sum_congr rfl
        intro t ht
        have ht' := Finset.mem_range.1 ht
        rw [show a + m + t = a + (m + t) by ring, show b + m + t = b + (m + t) by ring,
          ih (m + t) (by omega) (by omega)]
  have hd : ∀ i < K + d - b, e (s + 1 + a + i) = e (s + 1 + b + i) := by
    intro i hi
    have := heq i hi
    simp only [digitF2] at this
    rw [show s + 1 + a + i = s + 1 + (a + i) by ring, show s + 1 + b + i = s + 1 + (b + i) by ring]
    exact digit_cast_eq (h.digit _) (h.digit _) this
  have := h.gap_bound hB (a := s + 1 + a) (b := s + 1 + b) (l := K + d - b) (by omega) hd
  rw [pow_succ]
  omega

/-- The next order: an invertible `H_d` over `F_2` extends to an invertible
`H_D` with `d < D <= 2^(d+1) + B + s + 2`. -/
theorem next_order (h : IsPath p q y e) {B : ℕ} (hB : y 0 < 2 ^ B) (s d : ℕ)
    (hdet : (Matrix.of fun i j : Fin d => digitF2 e s (i + j)).det ≠ 0) :
    ∃ D, d < D ∧ D ≤ 2 ^ (d + 1) + B + s + 2 ∧
      (Matrix.of fun i j : Fin D => digitF2 e s (i + j)).det ≠ 0 := by
  classical
  set z : ℕ → ZMod 2 := digitF2 e s with hz
  set Hd : Matrix (Fin d) (Fin d) (ZMod 2) := Matrix.of fun i j : Fin d => z (i + j) with hHd
  have hunit : IsUnit Hd.det := isUnit_iff_ne_zero.2 hdet
  set rvec : Fin d → ZMod 2 := Matrix.mulVec Hd⁻¹ (fun t : Fin d => z (t + d)) with hrvec
  have hsolve : Matrix.mulVec Hd rvec = fun t : Fin d => z (t + d) := by
    rw [hrvec, Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ hunit, Matrix.one_mulVec]
  set r : ℕ → ZMod 2 := fun i => if hi : i < d then rvec ⟨i, hi⟩ else 0 with hr
  have hfit : ∀ t < d, z (t + d) = ∑ i ∈ Finset.range d, r i * z (t + i) := by
    intro t ht
    have := congrFun hsolve ⟨t, ht⟩
    simp only [Matrix.mulVec, dotProduct, hHd, Matrix.of_apply] at this
    rw [← this, ← Fin.sum_univ_eq_sum_range (fun i => r i * z (t + i)) d]
    apply Finset.sum_congr rfl
    intro i _
    simp only [hr, i.2, ↓reduceDIte]
    ring
  set δ : ℕ → ZMod 2 := fun m => z (m + d) - ∑ i ∈ Finset.range d, r i * z (m + i) with hδ
  have hex : ∃ m, δ m ≠ 0 := by
    by_contra hcon
    have hcon : ∀ m, δ m = 0 := fun m => not_not.1 (fun hm => hcon ⟨m, hm⟩)
    have := fitted_bound h hB s d r (K := B + s + 2 ^ (d + 1) + 1) (fun m _ => by
      have := hcon m
      simp only [hδ] at this
      exact sub_eq_zero.1 this)
    omega
  obtain ⟨m0, hm0, hmin⟩ : ∃ m0, δ m0 ≠ 0 ∧ ∀ m < m0, δ m = 0 :=
    ⟨Nat.find hex, Nat.find_spec hex, fun m hm => not_not.1 (Nat.find_min hex hm)⟩
  have hdm0 : d ≤ m0 := by
    by_contra hlt
    have hlt := not_le.1 hlt
    apply hm0
    simp only [hδ]
    rw [hfit m0 hlt, sub_self]
  have hm0le : m0 < B + s + 2 ^ (d + 1) + 1 := by
    by_contra hge
    have hge := not_lt.1 hge
    have := fitted_bound h hB s d r (K := B + s + 2 ^ (d + 1) + 1) (fun m hm => by
      have := hmin m (by omega)
      simp only [hδ] at this
      exact sub_eq_zero.1 this)
    omega
  obtain ⟨f, rfl⟩ : ∃ f, m0 = d + f := ⟨m0 - d, by omega⟩
  refine ⟨d + (f + 1), by omega, by omega, ?_⟩
  apply hankel_step z d f r hdet
  · intro m hm
    have := hmin m hm
    simp only [hδ] at this
    exact sub_eq_zero.1 this
  · intro hcon
    apply hm0
    simp only [hδ]
    rw [hcon, sub_self]

/-- The first order: the first nonzero digit gives an invertible `H_(k+1)`. -/
theorem first_order (h : IsPath p q y e) {B : ℕ} (hB : y 0 < 2 ^ B) (s : ℕ) :
    ∃ D, 0 < D ∧ D ≤ B + s + 1 ∧
      (Matrix.of fun i j : Fin D => digitF2 e s (i + j)).det ≠ 0 := by
  classical
  have hzero : ∀ i, digitF2 e s i = 0 → e (s + 1 + i) = 0 := by
    intro i hi
    simp only [digitF2] at hi
    exact digit_cast_eq (h.digit _) (Or.inl rfl) (by simpa using hi)
  have hex : ∃ k, digitF2 e s k ≠ 0 := by
    by_contra hcon
    have hz : ∀ k, digitF2 e s k = 0 := fun k => not_not.1 (fun hk => hcon ⟨k, hk⟩)
    have := h.zero_bound hB (a := s + 1) (l := B + s + 1) (fun i hi => by
      have := hzero i (hz i)
      simpa [add_assoc] using this)
    omega
  obtain ⟨k, hk, hmin⟩ : ∃ k, digitF2 e s k ≠ 0 ∧ ∀ m < k, digitF2 e s m = 0 :=
    ⟨Nat.find hex, Nat.find_spec hex, fun m hm => not_not.1 (Nat.find_min hex hm)⟩
  have hkb : k ≤ B + s := by
    by_contra hlt
    have hlt := not_le.1 hlt
    have := h.zero_bound hB (a := s + 1) (l := B + s + 1) (fun i hi => by
      have := hzero i (hmin i (by omega))
      simpa [add_assoc] using this)
    omega
  refine ⟨0 + (k + 1), by omega, by omega, ?_⟩
  apply hankel_step (digitF2 e s) 0 k (fun _ => 0)
  · simp
  · intro m hm
    simp [hmin m (by omega)]
  · simpa using hk

/-- Claim L11292. -/
theorem claim : statement := by
  intro p q hq hqp hp2 hcop y0 hy0 y e hy he hrec s
  have hpath : IsPath p q y e :=
    ⟨hq, hqp, hp2, hcop, by rw [hy]; exact_mod_cast hy0, he, hrec⟩
  have hB : y 0 < 2 ^ Nat.size y0 := by
    rw [hy]; exact_mod_cast Nat.lt_size_self y0
  have hodd : ∀ d, Odd (hankelDet e s d) ↔
      (Matrix.of fun i j : Fin d => digitF2 e s (i + j)).det ≠ 0 := by
    intro d; rw [odd_iff_cast_ne_zero, hankelDet_cast]
  have hnext : ∀ d, Odd (hankelDet e s d) →
      ∃ d', d < d' ∧ d' ≤ 2 ^ (d + 1) + Nat.size y0 + s + 2 ∧ Odd (hankelDet e s d') := by
    intro d hd
    obtain ⟨D, h1, h2, h3⟩ := next_order hpath hB s d ((hodd d).1 hd)
    exact ⟨D, h1, h2, (hodd D).2 h3⟩
  obtain ⟨D1, hD1, hD1b, hD1o⟩ := first_order hpath hB s
  refine ⟨?_, ⟨D1, hD1, hD1b, (hodd D1).2 hD1o⟩, fun d _ hd => hnext d hd⟩
  intro N
  induction N with
  | zero => exact ⟨D1, hD1, (hodd D1).2 hD1o⟩
  | succ N ih =>
    obtain ⟨d, hd, hdo⟩ := ih
    obtain ⟨d', h1, _, h3⟩ := hnext d hdo
    exact ⟨d', by omega, h3⟩

end Collatz.L11292
