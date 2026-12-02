/-
Collatz/G0Cycles/L9073_VariableHeightDivisorTransport/Proof.lean -- proof of
claim L9073.

Wiki claim: wiki/theory/g0_cycles/L9073_variable_height_divisor_transport (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Rotated numerators: splitting each rotated numerator at its first and
  last terms gives `2^(e_i) N_(i+1) = 3 N_i + D` (`prefix_last`,
  `prefix_first`, `numerator_last`, `numerator_first`, `Word.step`).
* Forward direction: telescoping the height changes gives
  `M = 2^(h_0) N(f)`; since `G` is odd, divisibility propagates through
  every rotation and gives exact, positive odd labels, and a height below
  `L` makes `C_0` positive, which the carry recurrence propagates
  (`source_divides`, `source_labels`, `carry_positive`, `forward_proof`).
* Converse: the difference `G (q X_i - C_i) - 2^(h_i) N_i(f)` satisfies a
  homogeneous recurrence; over one period it is multiplied by both `2^A`
  and `3^K`, and `2^A > 3^K` makes it vanish, so `G` divides `N(f)`
  (`weighted_step`, `homogeneous_iterate`, `homogeneous_zero`,
  `strict_weight_bound`, `converse_proof`).
-/
import Collatz.G0Cycles.L9073_VariableHeightDivisorTransport.Statement
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Collatz.L9073

namespace VariableHeight

open Collatz.L9073 Finset

def phase (K : ℕ) (w : ℕ → ℕ) (i : ℕ) : ℕ :=
  cyclicNumerator K (rotation w i)

structure Word (K A : ℕ) (w : ℕ → ℕ) : Prop where
  periodic : ∀ i, w (i + K) = w i
  positive : ∀ i, 0 < w i
  total : partialSum w K = A

@[simp] theorem rotation_zero (w : ℕ → ℕ) : rotation w 0 = w := by
  funext j
  simp [rotation]

@[simp] theorem phase_zero (K : ℕ) (w : ℕ → ℕ) :
    phase K w 0 = cyclicNumerator K w := by simp [phase]

theorem phase_periodic {K : ℕ} {w : ℕ → ℕ} (hp : ∀ i, w (i + K) = w i) (i : ℕ) :
    phase K w (i + K) = phase K w i := by
  apply congrArg (cyclicNumerator K)
  funext j
  simpa [rotation, Nat.add_right_comm] using hp (i + j)

theorem prefix_last (w : ℕ → ℕ) (n : ℕ) :
    partialSum w (n + 1) = partialSum w n + w n := sum_range_succ w n

theorem prefix_first (w : ℕ → ℕ) (i n : ℕ) :
    partialSum (rotation w i) (n + 1) = w i + partialSum (rotation w (i + 1)) n := by
  rw [partialSum, sum_range_succ']
  simp only [partialSum, rotation, Nat.add_zero]
  rw [add_comm]
  congr 1
  apply sum_congr rfl
  intro j _
  congr 1
  omega

theorem Word.rotated_total {K A : ℕ} {w : ℕ → ℕ} (v : Word K A w) (i : ℕ) :
    partialSum (rotation w i) K = A := by
  induction i with
  | zero => simpa using v.total
  | succ i ih =>
    have eqn := prefix_first w i K
    rw [prefix_last, ih] at eqn
    change A + w (i + K) = w i + _ at eqn
    rw [v.periodic] at eqn
    omega

/-- Extending the length multiplies every old coefficient by three. -/
theorem numerator_last (w : ℕ → ℕ) (n : ℕ) :
    cyclicNumerator (n + 1) w = 3 * cyclicNumerator n w + 2 ^ partialSum w n := by
  unfold cyclicNumerator
  rw [sum_range_succ, mul_sum]
  simp only [Nat.add_sub_cancel, Nat.sub_self, pow_zero, one_mul]
  congr 1
  apply sum_congr rfl
  intro j hj
  have hj' := mem_range.mp hj
  rw [show n - j = n - 1 - j + 1 by omega, pow_succ]
  ring

/-- Reading the first letter factors its power of two out of the tail. -/
theorem numerator_first (w : ℕ → ℕ) (i n : ℕ) :
    phase (n + 1) w i = 3 ^ n + 2 ^ w i * phase n w (i + 1) := by
  unfold phase cyclicNumerator
  rw [sum_range_succ', mul_sum]
  simp only [partialSum, range_zero, sum_empty, pow_zero, mul_one,
    Nat.add_sub_cancel, Nat.sub_zero]
  rw [add_comm]
  congr 1
  apply sum_congr rfl
  intro j _
  change 3 ^ (n - (j + 1)) * 2 ^ partialSum (rotation w i) (j + 1) =
    2 ^ w i * (3 ^ (n - 1 - j) * 2 ^ partialSum (rotation w (i + 1)) j)
  rw [prefix_first, pow_add, show n - (j + 1) = n - 1 - j by omega]
  ring

theorem Word.step {K A D : ℕ} {w : ℕ → ℕ} (v : Word K A w)
    (hd : 3 ^ K + D = 2 ^ A) (i : ℕ) :
    2 ^ w i * phase K w (i + 1) = 3 * phase K w i + D := by
  have eqn := (numerator_first w i K).symm.trans (numerator_last (rotation w i) K)
  rw [v.rotated_total i, ← hd] at eqn
  change 3 ^ K + _ = 3 * phase K w i + (3 ^ K + D) at eqn
  omega

theorem phase_odd {K : ℕ} {w : ℕ → ℕ} (hk : 0 < K) (hw : ∀ i, 0 < w i) (i : ℕ) :
    Odd (phase K w i) := by
  obtain ⟨n, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (ne_of_gt hk)
  rw [numerator_first]
  apply Odd.add_even (show Odd (3 : ℕ) from ⟨1, rfl⟩).pow
  exact (even_two.pow_of_ne_zero (ne_of_gt (hw i))).mul_right _

theorem positive_of_odd {n : ℕ} (h : Odd n) : 0 < n := by
  obtain ⟨j, hj⟩ := h
  omega

theorem prefix_transport {e h f : ℕ → ℕ} (hf : ∀ i, f i + h i = e i + h (i + 1))
    (n : ℕ) : partialSum f n + h 0 = partialSum e n + h n := by
  induction n with
  | zero => simp [partialSum]
  | succ n ih =>
    rw [prefix_last, prefix_last]
    have := hf n
    omega

theorem target_word {K A : ℕ} {e h f : ℕ → ℕ} (v : Word K A e)
    (hp : ∀ i, h (i + K) = h i) (hpos : ∀ i, 0 < f i)
    (hf : ∀ i, f i + h i = e i + h (i + 1)) : Word K A f := by
  refine ⟨?_, hpos, ?_⟩
  · intro i
    have eqn := hf (i + K)
    rw [hp, v.periodic, show i + K + 1 = i + 1 + K by omega, hp] at eqn
    have := hf i
    omega
  · have eqn := prefix_transport hf K
    have hK : h K = h 0 := by simpa using hp 0
    rw [hK, v.total] at eqn
    omega

theorem weighted_numerator {e h f : ℕ → ℕ} (hf : ∀ i, f i + h i = e i + h (i + 1))
    (K : ℕ) :
    (∑ i ∈ range K, 2 ^ h i * (3 ^ (K - 1 - i) * 2 ^ partialSum e i)) =
      2 ^ h 0 * cyclicNumerator K f := by
  rw [cyclicNumerator, mul_sum]
  apply sum_congr rfl
  intro i _
  calc
    _ = 3 ^ (K - 1 - i) * 2 ^ (partialSum e i + h i) := by rw [pow_add]; ring
    _ = 3 ^ (K - 1 - i) * 2 ^ (partialSum f i + h 0) := by rw [prefix_transport hf]
    _ = _ := by rw [pow_add]; ring

structure Coefficients (K A D G δ : ℕ) : Prop where
  balance : 3 ^ K + D = 2 ^ A
  factor : D = G * δ
  odd : Odd G

structure Labels (K G δ : ℕ) (w Z : ℕ → ℕ) : Prop where
  factor : ∀ i, phase K w i = G * Z i
  odd : ∀ i, Odd (Z i)
  step : ∀ i, (2 : ℤ) ^ w i * (Z (i + 1) : ℤ) = 3 * (Z i : ℤ) + δ

theorem Labels.facts {K G δ : ℕ} {w Z : ℕ → ℕ} (z : Labels K G δ w Z) (i : ℕ) :
    G ∣ cyclicNumerator K (rotation w i) ∧ Odd (Z i) ∧ 0 < Z i :=
  ⟨⟨Z i, z.factor i⟩, z.odd i, positive_of_odd (z.odd i)⟩

theorem make_labels {K A D G δ : ℕ} {w Z : ℕ → ℕ} (v : Word K A w) (hk : 0 < K)
    (d : Coefficients K A D G δ) (hdiv : G ∣ cyclicNumerator K w)
    (hZ : ∀ i, Z i = phase K w i / G) : Labels K G δ w Z := by
  have hrot (i : ℕ) : G ∣ phase K w i := by
    induction i with
    | zero => simpa using hdiv
    | succ i ih =>
      apply (d.odd.coprime_two_right.pow_right (w i)).dvd_of_dvd_mul_left
      rw [v.step d.balance]
      exact dvd_add (dvd_mul_of_dvd_right ih 3) ⟨δ, d.factor⟩
  have hfac (i : ℕ) : phase K w i = G * Z i := by
    rw [hZ]
    exact (Nat.mul_div_cancel' (hrot i)).symm
  refine ⟨hfac, ?_, ?_⟩
  · intro i
    have ho := phase_odd hk v.positive i
    rw [hfac i] at ho
    exact (Nat.odd_mul.mp ho).2
  · intro i
    have hn := v.step d.balance i
    rw [hfac (i + 1), hfac i, d.factor] at hn
    have heq : G * (2 ^ w i * Z (i + 1)) = G * (3 * Z i + δ) := by
      simpa only [Nat.mul_add, Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using hn
    exact_mod_cast Nat.eq_of_mul_eq_mul_left (positive_of_odd d.odd) heq

section SourceData

variable {K A D N G δ : ℕ} {e X : ℕ → ℕ} (s : Source K e A D N G δ X)
include s

theorem source_word : Word K A e := ⟨s.periodic, s.pos, s.total.symm⟩

theorem source_divides : G ∣ cyclicNumerator K e := by
  rw [← s.numer, s.gcd]
  exact Nat.gcd_dvd_left N D

theorem source_coefficients : Coefficients K A D G δ := by
  refine ⟨?_, ?_, ?_⟩
  · have hpos := s.D_pos
    rw [s.denom]
    omega
  · have hd : G ∣ D := s.gcd ▸ Nat.gcd_dvd_right N D
    rw [s.delta, Nat.mul_div_cancel' hd]
  · have hn : Odd (cyclicNumerator K e) := by
      simpa using phase_odd s.K_pos s.pos 0
    obtain ⟨b, hb⟩ := source_divides s
    rw [hb] at hn
    exact (Nat.odd_mul.mp hn).1

theorem source_labels : Labels K G δ e X :=
  make_labels (source_word s) s.K_pos (source_coefficients s) (source_divides s) s.label

theorem source_label_periodic (i : ℕ) : X (i + K) = X i := by
  calc
    _ = phase K e (i + K) / G := s.label _
    _ = phase K e i / G := by rw [phase_periodic s.periodic]
    _ = _ := (s.label _).symm

end SourceData

/-- Conjugating a target recurrence by the powers of two changes its exponents to e. -/
theorem weighted_step {e h f : ℕ → ℕ} {T : ℕ → ℤ} {b : ℤ}
    (hf : ∀ i, f i + h i = e i + h (i + 1))
    (ht : ∀ i, (2 : ℤ) ^ f i * T (i + 1) = 3 * T i + b) (i : ℕ) :
    (2 : ℤ) ^ e i * (2 ^ h (i + 1) * T (i + 1)) =
      3 * (2 ^ h i * T i) + b * 2 ^ h i := by
  have hexp : (2 : ℤ) ^ e i * 2 ^ h (i + 1) = 2 ^ h i * 2 ^ f i := by
    rw [← pow_add, ← pow_add, ← hf i, Nat.add_comm (f i)]
  calc
    _ = 2 ^ h i * (2 ^ f i * T (i + 1)) := by rw [← mul_assoc, hexp, mul_assoc]
    _ = _ := by rw [ht]; ring

theorem homogeneous_iterate {e : ℕ → ℕ} {F : ℕ → ℤ}
    (hF : ∀ i, (2 : ℤ) ^ e i * F (i + 1) = 3 * F i) (i n : ℕ) :
    (2 : ℤ) ^ partialSum (rotation e i) n * F (i + n) = 3 ^ n * F i := by
  induction n with
  | zero => simp [partialSum]
  | succ n ih =>
    rw [prefix_last, pow_add, pow_succ (3 : ℤ)]
    change ((2 : ℤ) ^ partialSum (rotation e i) n * 2 ^ e (i + n)) * F (i + n + 1) = _
    rw [mul_assoc, hF]
    linear_combination 3 * ih

theorem homogeneous_zero {K A : ℕ} {e : ℕ → ℕ} {F : ℕ → ℤ}
    (v : Word K A e) (hlt : 3 ^ K < 2 ^ A) (hp : ∀ i, F (i + K) = F i)
    (hF : ∀ i, (2 : ℤ) ^ e i * F (i + 1) = 3 * F i) (i : ℕ) : F i = 0 := by
  have heq := homogeneous_iterate hF i K
  rw [v.rotated_total, hp] at heq
  have hc : (3 : ℤ) ^ K < 2 ^ A := by exact_mod_cast hlt
  by_contra hn
  exact hc.ne (mul_right_cancel₀ hn heq).symm

theorem strict_weight_bound {K L : ℕ} {h r : ℕ → ℕ} (hb : ∀ i, h i ≤ L)
    (hr : ∀ i, 0 < r i) (hs : ∃ i < K, h i < L) :
    (∑ i ∈ range K, 2 ^ h i * r i) < 2 ^ L * ∑ i ∈ range K, r i := by
  rw [mul_sum]
  apply sum_lt_sum
  · intro i _
    exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) (hb i))
  · obtain ⟨i, hi, hlt⟩ := hs
    exact ⟨i, mem_range.mpr hi, (Nat.mul_lt_mul_right (hr i)).mpr
      (Nat.pow_lt_pow_right (by decide) hlt)⟩

theorem carry_positive {e h : ℕ → ℕ} {C : ℕ → ℤ} {δ q : ℕ} (hb : ∀ i, 2 ^ h i ≤ q)
    (hc : ∀ i, (2 : ℤ) ^ e i * C (i + 1) = 3 * C i + δ * ((q : ℤ) - 2 ^ h i))
    (hzero : 0 < C 0) (i : ℕ) : 0 < C i := by
  induction i with
  | zero => exact hzero
  | succ i ih =>
    have hpow : (2 : ℤ) ^ h i ≤ q := by exact_mod_cast hb i
    have hterm := mul_nonneg (Int.natCast_nonneg δ) (sub_nonneg.mpr hpow)
    have hprod : 0 < (2 : ℤ) ^ e i * C (i + 1) := by rw [hc]; linarith
    exact pos_of_mul_pos_right hprod (by positivity)

theorem forward_proof : forward := by
  intro K e A D N G δ X s L q h f r M P _ hq hper hb hpos hf hr hM hP
  have d := source_coefficients s
  have zx := source_labels s
  have vf := target_word (source_word s) hper hpos hf
  have hm : M = 2 ^ h 0 * cyclicNumerator K f := by
    simpa only [hM, hr] using weighted_numerator hf K
  constructor
  · refine ⟨hm, ?_, ?_⟩
    · rw [hm]
      exact (d.odd.coprime_two_right.pow_right (h 0)).dvd_mul_left.symm
    · have hGN : G ∣ N := s.numer ▸ source_divides s
      have hz : (G : ℤ) ∣ (N : ℤ) := by exact_mod_cast hGN
      rw [hP, dvd_sub_right (dvd_mul_of_dvd_right hz (q : ℤ))]
      exact Int.natCast_dvd_natCast.symm
  · intro hdvd Y C hY hC
    have zy := make_labels vf s.K_pos d hdvd hY
    have hc (i : ℕ) :
        (2 : ℤ) ^ e i * C (i + 1) = 3 * C i + δ * ((q : ℤ) - 2 ^ h i) := by
      have ht := weighted_step (T := fun j => (Y j : ℤ)) hf zy.step i
      rw [hC (i + 1), hC i]
      linear_combination (q : ℤ) * zx.step i - ht
    refine ⟨zy.facts, hc, ?_⟩
    intro hs
    have hsum : (∑ i ∈ range K, r i) = N := by simp only [s.numer, cyclicNumerator, hr]
    have hrpos (i : ℕ) : 0 < r i := by rw [hr]; positivity
    have hlt := strict_weight_bound hb hrpos hs
    rw [← hM, hsum, ← hq, hm] at hlt
    have hn : N = G * X 0 := s.numer.trans (by simpa using zx.factor 0)
    have hn' : cyclicNumerator K f = G * Y 0 := by simpa using zy.factor 0
    rw [hn, hn'] at hlt
    have hscaled : G * (2 ^ h 0 * Y 0) < G * (q * X 0) := by
      simpa only [Nat.mul_left_comm, Nat.mul_comm, Nat.mul_assoc] using hlt
    have hinit := (Nat.mul_lt_mul_left (positive_of_odd d.odd)).mp hscaled
    have hzero : 0 < C 0 := by
      rw [hC, sub_pos]
      exact_mod_cast hinit
    have hbq (i : ℕ) : 2 ^ h i ≤ q := hq ▸ Nat.pow_le_pow_right (by decide) (hb i)
    intro i
    refine ⟨carry_positive hbq hc hzero i, ?_⟩
    rw [hC]
    have hi : (0 : ℤ) < Y i := by exact_mod_cast positive_of_odd (zy.odd i)
    exact sub_lt_self _ (mul_pos (by positivity) hi)

theorem converse_proof : converse := by
  intro K e A D N G δ X s L q C h f _ _ cp hc hdecode _ _ _ hpos hf
  have ve := source_word s
  have d := source_coefficients s
  have zx := source_labels s
  have hper (i : ℕ) : h (i + K) = h i := by
    rw [hdecode (i + K), cp, ← hdecode]
  have hb (i : ℕ) : h i ≤ L := by
    rw [hdecode, decodeHeight]
    split
    · rename_i hlt
      exact hlt.2.le
    · rfl
  have vf := target_word ve hper hpos hf
  have ft (i : ℕ) : (2 : ℤ) ^ f i * (phase K f (i + 1) : ℤ) =
      3 * (phase K f i : ℤ) + D := by exact_mod_cast vf.step d.balance i
  have hd : (D : ℤ) = G * (δ : ℤ) := by exact_mod_cast d.factor
  -- Both terms below have the same inhomogeneous term after one step.
  let E (i : ℕ) : ℤ := G * ((q : ℤ) * X i - C i) - 2 ^ h i * (phase K f i : ℤ)
  have ep (i : ℕ) : E (i + K) = E i := by
    dsimp only [E]
    rw [source_label_periodic s, cp, hper, phase_periodic vf.periodic]
  have er (i : ℕ) : (2 : ℤ) ^ e i * E (i + 1) = 3 * E i := by
    have ht := weighted_step (T := fun j => (phase K f j : ℤ)) hf ft i
    rw [hd] at ht
    dsimp only [E]
    linear_combination (G : ℤ) * (q : ℤ) * zx.step i - (G : ℤ) * hc i - ht
  have ident (i : ℕ) : (2 : ℤ) ^ h i * (phase K f i : ℤ) = G * ((q : ℤ) * X i - C i) := by
    have hz : E i = 0 := homogeneous_zero ve s.D_pos ep er i
    exact (sub_eq_zero.mp hz).symm
  have hdiv : G ∣ cyclicNumerator K f := by
    apply (d.odd.coprime_two_right.pow_right (h 0)).dvd_of_dvd_mul_left
    have h0 := ident 0
    rw [phase_zero] at h0
    have hz : (G : ℤ) ∣ (2 : ℤ) ^ h 0 * (cyclicNumerator K f : ℤ) := ⟨_, h0⟩
    exact_mod_cast hz
  refine ⟨hb, vf.total, hdiv, ?_⟩
  intro Y hY
  have zy := make_labels vf s.K_pos d hdiv hY
  have hzero : cyclicNumerator K f = G * Y 0 := by simpa using zy.factor 0
  refine ⟨zy.facts, ?_, hzero, ?_, ?_⟩
  · intro i
    have hfac : (phase K f i : ℤ) = G * (Y i : ℤ) := by exact_mod_cast zy.factor i
    have heq := ident i
    rw [hfac] at heq
    have heq' : (G : ℤ) * (2 ^ h i * (Y i : ℤ)) = G * ((q : ℤ) * X i - C i) := by
      simpa only [mul_comm, mul_left_comm, mul_assoc] using heq
    have hG : (G : ℤ) ≠ 0 := by exact_mod_cast (ne_of_gt (positive_of_odd d.odd))
    have hcan := mul_left_cancel₀ hG heq'
    linarith only [hcan]
  · rw [hzero, d.factor, Nat.gcd_mul_left]
  · intro hδ
    simpa only [d.factor, hδ, Nat.mul_one] using hdiv

end VariableHeight

/-- Claim L9073. -/
theorem claim : statement :=
  ⟨VariableHeight.forward_proof, VariableHeight.converse_proof⟩

end Collatz.L9073
