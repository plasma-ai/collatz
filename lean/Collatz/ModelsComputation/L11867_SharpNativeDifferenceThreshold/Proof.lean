/-
Collatz/ModelsComputation/L11867_SharpNativeDifferenceThreshold/Proof.lean
-- proof of claim L11867.

Wiki claim: wiki/theory/models_computation/L11867_sharp_native_difference_threshold
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Native step and the difference identity: `8 ΔK_n = K_n + Δe_n`
  (`K_step`), the remainder recursion `R_(q+1)(n) = Δe_n + 8 ΔR_q(n)`
  (`remainder_succ`), and the identity by induction on `q`
  (`identity`).
* Coefficient form: `R_q(e;n) = ∑_i c_(q,i) e_(n+i)` with the integer
  coefficients of `∑_j 8^(j-1) (x-1)^j`, defined by the recursion
  `R_(q+1)(x) = (x-1)(1 + 8 R_q(x))` (`coef`, `remainder_eq_sum`).
* Sign pattern and total mass: `(-1)^(q+i) c_(q,i) ≥ 0` with the
  `i = 0` entry positive (`sign_coef`), `∑ c_(q,i) = 0` (`sum_coef`) and
  `∑ |c_(q,i)| = 2 T_q` (`sum_dcoef`), so the positive and negative
  masses are both `T_q` (`mass_eq`); a binary word then gives
  `|R_q| ≤ T_q` (`abs_remainder_le`) with equality on the two sign words
  (`remainder_pos_word`, `remainder_neg_word`, `remainder_alt`).
* Monotonicity of `K` and the positivity consequence (`K_ge_one`,
  `K_mono`, `fdiffN_pos`).
* Sharpness: the 2-adic integrality of the native source
  `17 g_i = 9^i 2^(4q+3-3i) - 8 - e_i` for `i ≤ q+1`
  (`srcSeq_inv`, `source_exists`), and then `K_0 = T_q`, `Δ^q K_0 = 0` from the
  identity and the extreme word.
-/
import Collatz.ModelsComputation.L11867_SharpNativeDifferenceThreshold.Statement

namespace Collatz.L11867

/-- The native step: `8 (K_(m+1) - K_m) = K_m + (e_(m+1) - e_m)`. -/
lemma K_step {g e : ℕ → ℤ} {a b : ℕ} (h : IsNativeData g e a b) {m : ℕ}
    (ham : a ≤ m) (hm : m + 1 < b) :
    8 * (K g e (m + 1) - K g e m) = K g e m + ((e (m + 1) : ℚ) - e m) := by
  have h1 : (8 : ℚ) * g (m + 1) = 9 * g m + e m := by
    exact_mod_cast (h.1 m ham (by omega)).1
  unfold K
  linarith

/-- The remainder as a sum over `range`. -/
lemma remainder_eq_range (e : ℕ → ℤ) (q n : ℕ) :
    remainder e q n =
      ∑ j ∈ Finset.range q, (8 : ℚ) ^ j * fdiffN (fun i => (e i : ℚ)) (j + 1) n := by
  induction q with
  | zero => simp [remainder]
  | succ q ih =>
    rw [Finset.sum_range_succ, ← ih]
    unfold remainder
    rw [Finset.sum_Icc_succ_top (by omega)]
    simp

/-- The remainder recursion `R_(q+1)(n) = Δe_n + 8 (R_q(n+1) - R_q(n))`. -/
lemma remainder_succ (e : ℕ → ℤ) (q n : ℕ) :
    remainder e (q + 1) n =
      ((e (n + 1) : ℚ) - e n) + 8 * (remainder e q (n + 1) - remainder e q n) := by
  rw [remainder_eq_range, remainder_eq_range, remainder_eq_range, Finset.sum_range_succ',
    ← Finset.sum_sub_distrib, Finset.mul_sum]
  have h0 : fdiffN (fun i => (e i : ℚ)) 1 n = (e (n + 1) : ℚ) - e n := by simp [fdiffN]
  simp only [pow_zero, one_mul, h0, add_comm _ ((e (n + 1) : ℚ) - e n)]
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  have : fdiffN (fun i => (e i : ℚ)) (j + 1 + 1) n =
      fdiffN (fun i => (e i : ℚ)) (j + 1) (n + 1) - fdiffN (fun i => (e i : ℚ)) (j + 1) n :=
    rfl
  rw [this]
  ring

/-- The difference identity `8^q Δ^q K_n = K_n + R_q(e;n)`. -/
lemma identity {g e : ℕ → ℤ} {a b : ℕ} (h : IsNativeData g e a b) (q : ℕ) :
    ∀ n, a ≤ n → n + q < b →
      (8 : ℚ) ^ q * fdiffN (K g e) q n = K g e n + remainder e q n := by
  induction q with
  | zero => intro n _ _; simp [fdiffN, remainder]
  | succ q ih =>
    intro n han hn
    have h1 := ih n han (by omega)
    have h2 := ih (n + 1) (by omega) (by omega)
    have h3 := K_step h han (by omega)
    have : fdiffN (K g e) (q + 1) n = fdiffN (K g e) q (n + 1) - fdiffN (K g e) q n := rfl
    rw [this, remainder_succ, pow_succ]
    linear_combination 8 * h2 - 8 * h1 + h3

/-- The coefficients of `R_q(x) = ∑_j 8^(j-1) (x-1)^j`, from
`R_(q+1)(x) = (x-1)(1 + 8 R_q(x))`. -/
def coef : ℕ → ℕ → ℤ
  | 0, _ => 0
  | q + 1, 0 => -1 - 8 * coef q 0
  | q + 1, i + 1 => 8 * (coef q i - coef q (i + 1)) + (if i = 0 then 1 else 0)

lemma coef_eq_zero (q : ℕ) : ∀ i, q < i → coef q i = 0 := by
  induction q with
  | zero => intro i _; simp [coef]
  | succ q ih =>
    intro i hi
    cases i with
    | zero => omega
    | succ i =>
      have h1 := ih i (by omega)
      have h2 := ih (i + 1) (by omega)
      have hi0 : i ≠ 0 := by omega
      simp [coef, h1, h2, hi0]

/-- The remainder as a coefficient sum, over any window of length `> q`. -/
lemma remainder_eq_sum (e : ℕ → ℤ) (q : ℕ) :
    ∀ N n, q < N →
      remainder e q n = ∑ i ∈ Finset.range N, (coef q i : ℚ) * e (n + i) := by
  induction q with
  | zero => intro N n _; simp [remainder, coef]
  | succ q ih =>
    intro N n hN
    obtain ⟨N, rfl⟩ : ∃ N', N = N' + 1 := ⟨N - 1, by omega⟩
    have hq : q < N := by omega
    have h1 := ih N n hq
    have h2 := ih N (n + 1) hq
    have h3 := ih (N + 1) n (by omega)
    rw [remainder_succ, h2, h1]
    rw [Finset.sum_range_succ' _ N]
    have hN : (0 : ℕ) ∈ Finset.range N := Finset.mem_range.2 (by omega)
    have hA : ∑ i ∈ Finset.range N, (coef (q + 1) (i + 1) : ℚ) * e (n + (i + 1)) =
        8 * (∑ i ∈ Finset.range N, (coef q i : ℚ) * e (n + 1 + i) -
          ∑ i ∈ Finset.range N, (coef q (i + 1) : ℚ) * e (n + (i + 1))) +
          (e (n + 1) : ℚ) := by
      have : ∀ i ∈ Finset.range N, (coef (q + 1) (i + 1) : ℚ) * e (n + (i + 1)) =
          8 * ((coef q i : ℚ) * e (n + 1 + i) - (coef q (i + 1) : ℚ) * e (n + (i + 1))) +
            (if i = 0 then (e (n + 1) : ℚ) else 0) := by
        intro i _
        by_cases hi : i = 0
        · subst hi; simp [coef]; ring
        · simp [coef, hi]
          have : n + 1 + i = n + (i + 1) := by omega
          rw [this]; ring
      rw [Finset.sum_congr rfl this, Finset.sum_add_distrib, ← Finset.mul_sum,
        Finset.sum_sub_distrib, Finset.sum_ite_eq']
      simp [hN]
    have hB : ∑ i ∈ Finset.range N, (coef q (i + 1) : ℚ) * e (n + (i + 1)) =
        ∑ i ∈ Finset.range N, (coef q i : ℚ) * e (n + i) - (coef q 0 : ℚ) * e n := by
      rw [Finset.sum_range_succ' (fun i => (coef q i : ℚ) * e (n + i)) N] at h3
      have h5 : n + 0 = n := rfl
      rw [h5] at h3
      linarith
    rw [hA, hB]
    simp [coef]
    ring

/-- The signed coefficients `(-1)^(q+i) c_(q,i)`. -/
def dcoef (q i : ℕ) : ℤ := (-1) ^ (q + i) * coef q i

lemma dcoef_succ_zero (q : ℕ) : dcoef (q + 1) 0 = 8 * dcoef q 0 + (-1) ^ q := by
  simp only [dcoef, coef]
  ring

lemma dcoef_succ_succ (q i : ℕ) :
    dcoef (q + 1) (i + 1) =
      8 * (dcoef q i + dcoef q (i + 1)) + (if i = 0 then (-1) ^ q else 0) := by
  simp only [dcoef, coef]
  by_cases hi : i = 0
  · subst hi
    simp
    ring
  · simp [hi]
    ring

lemma dcoef_eq_zero (q i : ℕ) (h : q < i) : dcoef q i = 0 := by
  simp [dcoef, coef_eq_zero q i h]

/-- The sign pattern: all `(-1)^(q+i) c_(q,i)` are nonnegative, and the
`i = 0` entry is positive once `q ≥ 1`. -/
lemma sign_coef (q : ℕ) : (∀ i, 0 ≤ dcoef q i) ∧ (1 ≤ q → 1 ≤ dcoef q 0) := by
  induction q with
  | zero => simp [dcoef, coef]
  | succ q ih =>
    obtain ⟨ih1, ih2⟩ := ih
    have hq : (-1 : ℤ) ^ q = 1 ∨ (-1 : ℤ) ^ q = -1 := neg_one_pow_eq_or ℤ q
    have h0 : 1 ≤ dcoef (q + 1) 0 := by
      rw [dcoef_succ_zero]
      rcases Nat.eq_zero_or_pos q with rfl | hpos
      · simp [dcoef, coef]
      · have := ih2 hpos
        rcases hq with h | h <;> rw [h] <;> omega
    refine ⟨fun i => ?_, fun _ => h0⟩
    cases i with
    | zero => omega
    | succ i =>
      rw [dcoef_succ_succ]
      by_cases hi : i = 0
      · subst hi
        have a1 := ih1 0
        have a2 := ih1 1
        rcases Nat.eq_zero_or_pos q with rfl | hpos
        · simp
          omega
        · have := ih2 hpos
          rcases hq with h | h <;> simp [h] <;> omega
      · have a1 := ih1 i
        have a2 := ih1 (i + 1)
        simp [hi]
        omega

/-- The positive mass: `∑ |c_(q,i)| = 2 T_q` as `17 * ∑ = 2 (16^q - (-1)^q)`. -/
lemma sum_dcoef (q : ℕ) :
    ∀ N, q < N → 17 * ∑ i ∈ Finset.range N, dcoef q i = 2 * (16 ^ q - (-1) ^ q) := by
  induction q with
  | zero =>
    intro N _
    simp [dcoef, coef]
  | succ q ih =>
    intro N hN
    obtain ⟨N, rfl⟩ : ∃ N', N = N' + 1 := ⟨N - 1, by omega⟩
    have hq : q < N := by omega
    have h1 := ih N hq
    have h2 := ih (N + 1) (by omega)
    have hz : dcoef q N = 0 := dcoef_eq_zero q N hq
    have hN : (0 : ℕ) ∈ Finset.range N := Finset.mem_range.2 (by omega)
    rw [Finset.sum_range_succ' _ N]
    have hB : ∑ i ∈ Finset.range N, dcoef q (i + 1) =
        ∑ i ∈ Finset.range N, dcoef q i - dcoef q 0 := by
      have e1 := Finset.sum_range_succ' (fun i => dcoef q i) N
      have e2 := Finset.sum_range_succ (fun i => dcoef q i) N
      linarith
    have hA : ∑ i ∈ Finset.range N, dcoef (q + 1) (i + 1) =
        8 * (∑ i ∈ Finset.range N, dcoef q i + ∑ i ∈ Finset.range N, dcoef q (i + 1)) +
          (-1) ^ q := by
      simp only [dcoef_succ_succ]
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_add_distrib, Finset.sum_ite_eq']
      simp [hN]
    rw [hA, dcoef_succ_zero, hB]
    have : (-1 : ℤ) ^ (q + 1) = -(-1) ^ q := by ring
    rw [this, pow_succ]
    linear_combination 16 * h1

/-- The coefficients sum to `0`, as `R_q(1) = 0`. -/
lemma sum_coef (q : ℕ) : ∀ N, q < N → ∑ i ∈ Finset.range N, coef q i = 0 := by
  induction q with
  | zero => intro N _; simp [coef]
  | succ q ih =>
    intro N hN
    obtain ⟨N, rfl⟩ : ∃ N', N = N' + 1 := ⟨N - 1, by omega⟩
    have hq : q < N := by omega
    have hz : coef q N = 0 := coef_eq_zero q N hq
    have hN : (0 : ℕ) ∈ Finset.range N := Finset.mem_range.2 (by omega)
    rw [Finset.sum_range_succ' _ N]
    have hB : ∑ i ∈ Finset.range N, coef q (i + 1) =
        ∑ i ∈ Finset.range N, coef q i - coef q 0 := by
      have e1 := Finset.sum_range_succ' (fun i => coef q i) N
      have e2 := Finset.sum_range_succ (fun i => coef q i) N
      linarith
    have hA : ∑ i ∈ Finset.range N, coef (q + 1) (i + 1) =
        8 * (∑ i ∈ Finset.range N, coef q i - ∑ i ∈ Finset.range N, coef q (i + 1)) + 1 := by
      simp only [coef]
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_ite_eq']
      simp [hN]
    rw [hA, hB]
    simp only [coef]
    ring

/-- The positive and negative masses of the coefficients agree and
add to `∑ |c_(q,i)|`. -/
lemma mass_eq (q : ℕ) :
    ∑ i ∈ Finset.range (q + 1), max (-coef q i) 0 =
        ∑ i ∈ Finset.range (q + 1), max (coef q i) 0 ∧
      17 * ∑ i ∈ Finset.range (q + 1), max (coef q i) 0 = 16 ^ q - (-1) ^ q := by
  have h1 := sum_dcoef q (q + 1) (by omega)
  have h2 := sum_coef q (q + 1) (by omega)
  have habs : ∀ i, dcoef q i = max (coef q i) 0 + max (-coef q i) 0 := by
    intro i
    have h := (sign_coef q).1 i
    have h3 : dcoef q i = |coef q i| := by
      calc dcoef q i = |dcoef q i| := (abs_of_nonneg h).symm
        _ = |coef q i| := by simp [dcoef, abs_mul]
    rw [h3, abs_eq_max_neg]
    omega
  have hc : ∀ i, coef q i = max (coef q i) 0 - max (-coef q i) 0 := by
    intro i
    omega
  simp only [habs, Finset.sum_add_distrib] at h1
  rw [Finset.sum_congr rfl fun i _ => hc i, Finset.sum_sub_distrib] at h2
  constructor <;> linarith

lemma pos_mass_rat (q : ℕ) :
    ((∑ i ∈ Finset.range (q + 1), max (coef q i) 0 : ℤ) : ℚ) = Tq q := by
  have h' : (17 : ℚ) * ((∑ i ∈ Finset.range (q + 1), max (coef q i) 0 : ℤ) : ℚ) =
      16 ^ q - (-1) ^ q := by exact_mod_cast (mass_eq q).2
  unfold Tq
  linarith

/-- The remainder as an integer coefficient sum. -/
lemma remainder_eq_int (e : ℕ → ℤ) (q n : ℕ) :
    remainder e q n = ((∑ i ∈ Finset.range (q + 1), coef q i * e (n + i) : ℤ) : ℚ) := by
  rw [remainder_eq_sum e q (q + 1) n (by omega)]
  push_cast
  rfl

/-- The remainder bound `|R_q(e;n)| ≤ T_q` for a binary window. -/
lemma abs_remainder_le (e : ℕ → ℤ) (q n : ℕ)
    (he : ∀ i, i ≤ q → e (n + i) = 0 ∨ e (n + i) = 1) : |remainder e q n| ≤ Tq q := by
  have hle : ∀ i ∈ Finset.range (q + 1),
      -max (-coef q i) 0 ≤ coef q i * e (n + i) ∧ coef q i * e (n + i) ≤ max (coef q i) 0 := by
    intro i hi
    rcases he i (by simpa [Nat.lt_succ_iff] using hi) with h | h <;> rw [h] <;> omega
  have hu : ∑ i ∈ Finset.range (q + 1), coef q i * e (n + i) ≤
      ∑ i ∈ Finset.range (q + 1), max (coef q i) 0 := Finset.sum_le_sum fun i hi => (hle i hi).2
  have hl : -∑ i ∈ Finset.range (q + 1), max (-coef q i) 0 ≤
      ∑ i ∈ Finset.range (q + 1), coef q i * e (n + i) := by
    rw [← Finset.sum_neg_distrib]
    exact Finset.sum_le_sum fun i hi => (hle i hi).1
  rw [(mass_eq q).1] at hl
  rw [remainder_eq_int, ← pos_mass_rat q, abs_le]
  constructor
  · exact_mod_cast hl
  · exact_mod_cast hu

/-- The word `1_(c > 0)` attains `+T_q`. -/
lemma remainder_pos_word (q : ℕ) :
    remainder (fun i => if 0 < coef q i then 1 else 0) q 0 = Tq q := by
  rw [remainder_eq_int, ← pos_mass_rat q]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [zero_add]
  split_ifs <;> omega

/-- The word `1_(c < 0)` attains `-T_q`. -/
lemma remainder_neg_word (q : ℕ) :
    remainder (fun i => if coef q i < 0 then 1 else 0) q 0 = -Tq q := by
  have h : ∑ i ∈ Finset.range (q + 1),
      coef q i * (fun i => if coef q i < 0 then (1 : ℤ) else 0) (0 + i) =
      -∑ i ∈ Finset.range (q + 1), max (coef q i) 0 := by
    rw [← (mass_eq q).1, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [zero_add]
    split_ifs <;> omega
  rw [remainder_eq_int, h, Int.cast_neg, pos_mass_rat]

/-- `K_n` is a positive integer. -/
lemma K_ge_one {g e : ℕ → ℤ} {a b : ℕ} (h : IsNativeData g e a b) {n : ℕ}
    (han : a ≤ n) (hn : n < b) : 1 ≤ K g e n := by
  obtain ⟨h1, h2⟩ := h.1 n han hn
  have hg := h.2 n han hn.le
  have hk : (8 : ℤ) * (g (n + 1) - g n) = g n + e n := by linarith
  have hk1 : 1 ≤ g (n + 1) - g n := by omega
  have hk2 : K g e n = ((g (n + 1) - g n : ℤ) : ℚ) := by
    have : (8 : ℚ) * ((g (n + 1) : ℚ) - g n) = g n + e n := by exact_mod_cast hk
    unfold K
    push_cast
    linarith
  rw [hk2]
  exact_mod_cast hk1

/-- `K` is nondecreasing. -/
lemma K_mono {g e : ℕ → ℤ} {a b : ℕ} (h : IsNativeData g e a b) {n : ℕ}
    (han : a ≤ n) (hn : n + 1 < b) : K g e n ≤ K g e (n + 1) := by
  have h1 := K_step h han hn
  have h2 := K_ge_one h han (by omega)
  have h3 := (h.1 n han (by omega)).2
  have h4 := (h.1 (n + 1) (by omega) hn).2
  have : (-1 : ℚ) ≤ (e (n + 1) : ℚ) - e n := by
    rcases h3 with h3 | h3 <;> rcases h4 with h4 | h4 <;> simp [h3, h4]
  linarith

lemma K_mono_le {g e : ℕ → ℤ} {a b : ℕ} (h : IsNativeData g e a b) {u : ℕ}
    (hau : a ≤ u) : ∀ j, u + j < b → K g e u ≤ K g e (u + j) := by
  intro j
  induction j with
  | zero => intro _; exact le_rfl
  | succ j ih =>
    intro hj
    exact (ih (by omega)).trans (K_mono h (by omega) (by omega))

/-- Positivity of `Δ^q K` above the threshold. -/
lemma fdiffN_pos {g e : ℕ → ℤ} {a b : ℕ} (h : IsNativeData g e a b) (q u j : ℕ)
    (hau : a ≤ u) (hb : u + j + q < b) (hK : Tq q < K g e u) : 0 < fdiffN (K g e) q (u + j) := by
  have h1 := identity h q (u + j) (by omega) hb
  have h2 := abs_remainder_le e q (u + j) fun i hi => by
    exact (h.1 (u + j + i) (by omega) (by omega)).2
  have h3 := K_mono_le h hau j (by omega)
  have h4 := (abs_le.1 h2).1
  have h5 : 0 < (8 : ℚ) ^ q * fdiffN (K g e) q (u + j) := by linarith
  exact (mul_pos_iff_of_pos_left (pow_pos (by norm_num) q)).1 h5

lemma coef_sign_parity (q i : ℕ) :
    ((q + i) % 2 = 0 → 0 ≤ coef q i) ∧ ((q + i) % 2 = 1 → coef q i ≤ 0) := by
  have h := (sign_coef q).1 i
  unfold dcoef at h
  rcases Nat.even_or_odd (q + i) with he | ho
  · have hp := Nat.even_iff.1 he
    rw [he.neg_one_pow] at h
    refine ⟨fun _ => by omega, fun h2 => by omega⟩
  · have hp := Nat.odd_iff.1 ho
    rw [ho.neg_one_pow] at h
    refine ⟨fun h2 => by omega, fun _ => by omega⟩

/-- The alternating word `e_i = (q-i) mod 2` attains `-T_q`. -/
lemma remainder_alt (q : ℕ) (e : ℕ → ℤ) (he : ∀ i, i ≤ q → e i = ((q : ℤ) - i) % 2) :
    remainder e q 0 = -Tq q := by
  rw [← remainder_neg_word q, remainder_eq_int, remainder_eq_int]
  congr 1
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : i ≤ q := by simpa [Nat.lt_succ_iff] using hi
  have hs := coef_sign_parity q i
  simp only [zero_add]
  rw [he i hi']
  by_cases h2 : (q + i) % 2 = 0
  · have := hs.1 h2
    have h3 : ((q : ℤ) - i) % 2 = 0 := by omega
    rw [h3]
    split_ifs <;> omega
  · have := hs.2 (by omega)
    have h3 : ((q : ℤ) - i) % 2 = 1 := by omega
    rw [h3]
    split_ifs <;> omega

/-- The native source with first term `g0`, extended by the native relation. -/
def srcSeq (e : ℕ → ℤ) (g0 : ℤ) : ℕ → ℤ
  | 0 => g0
  | n + 1 => (9 * srcSeq e g0 n + e n) / 8

/-- One native division of the source: for `i ≤ q`, the invariant at `i`
gives `8 g_(i+1) = 9 g_i + e_i` and the invariant at `i + 1`. -/
lemma srcSeq_step (q : ℕ) (e : ℕ → ℤ) (he : ∀ i, i ≤ q → e i = (((q + i) % 2 : ℕ) : ℤ))
    (g0 : ℤ) (i : ℕ) (hi : i ≤ q)
    (hinv : 17 * srcSeq e g0 i =
      9 ^ i * 2 ^ (4 * q + 3 - 3 * i) - 8 - (((q + i) % 2 : ℕ) : ℤ)) :
    8 * srcSeq e g0 (i + 1) = 9 * srcSeq e g0 i + e i ∧
      17 * srcSeq e g0 (i + 1) =
        9 ^ (i + 1) * 2 ^ (4 * q + 3 - 3 * (i + 1)) - 8 - (((q + (i + 1)) % 2 : ℕ) : ℤ) := by
  obtain ⟨k, hk1, hk2⟩ : ∃ k : ℕ, 4 * q + 3 - 3 * i = k + 3 ∧ 4 * q + 3 - 3 * (i + 1) = k :=
    ⟨4 * q - 3 * i, by omega, by omega⟩
  rw [hk1] at hinv
  rw [hk2]
  have hε : (((q + (i + 1)) % 2 : ℕ) : ℤ) = 1 - (((q + i) % 2 : ℕ) : ℤ) := by omega
  have hd : 9 * srcSeq e g0 i + e i = 8 * (9 ^ i * 2 ^ k - 1 - srcSeq e g0 i) := by
    rw [he i hi]
    have : (2 : ℤ) ^ (k + 3) = 8 * 2 ^ k := by ring
    rw [this] at hinv
    linarith
  have hs : srcSeq e g0 (i + 1) = 9 ^ i * 2 ^ k - 1 - srcSeq e g0 i := by
    show (9 * srcSeq e g0 i + e i) / 8 = _
    rw [hd]
    exact Int.mul_ediv_cancel_left _ (by norm_num)
  refine ⟨by rw [hs]; linarith, ?_⟩
  rw [hs, hε]
  have : (2 : ℤ) ^ (k + 3) = 8 * 2 ^ k := by ring
  rw [this] at hinv
  linear_combination (-1 : ℤ) * hinv

/-- The invariant `17 g_i = 9^i 2^(4q+3-3i) - 8 - ε_i` for `i ≤ q + 1`. -/
lemma srcSeq_inv (q : ℕ) (e : ℕ → ℤ) (he : ∀ i, i ≤ q → e i = (((q + i) % 2 : ℕ) : ℤ))
    (g0 : ℤ) (h0 : 17 * g0 = 2 ^ (4 * q + 3) - 8 - (((q + 0) % 2 : ℕ) : ℤ)) :
    ∀ i, i ≤ q + 1 →
      17 * srcSeq e g0 i = 9 ^ i * 2 ^ (4 * q + 3 - 3 * i) - 8 - (((q + i) % 2 : ℕ) : ℤ) := by
  intro i
  induction i with
  | zero =>
    intro _
    simpa [srcSeq] using h0
  | succ i ih =>
    intro hi
    exact (srcSeq_step q e he g0 i (by omega) (ih (by omega))).2

/-- The sharpness witness: the native source `g_0 = 8 T_q - e_0`. -/
lemma source_exists (q : ℕ) (hq : 1 ≤ q) (e : ℕ → ℤ)
    (he : ∀ i, i ≤ q → e i = ((q : ℤ) - i) % 2) :
    ∃ g : ℕ → ℤ, (g 0 : ℚ) = 8 * Tq q - (e 0 : ℚ) ∧ IsNativeData g e 0 (q + 1) ∧
      K g e 0 = Tq q ∧ fdiffN (K g e) q 0 = 0 := by
  have he' : ∀ i, i ≤ q → e i = (((q + i) % 2 : ℕ) : ℤ) := fun i hi => by
    rw [he i hi]
    omega
  obtain ⟨T, hT⟩ : ((16 : ℤ) - (-1)) ∣ 16 ^ q - (-1) ^ q := sub_dvd_pow_sub_pow _ _ _
  have hT' : 16 ^ q - (-1) ^ q = 17 * T := by
    rw [show (17 : ℤ) = 16 - (-1) by norm_num]
    exact hT
  have hTq : Tq q = (T : ℚ) := by
    have : (17 : ℚ) * T = 16 ^ q - (-1) ^ q := by exact_mod_cast hT'.symm
    unfold Tq
    linarith
  have h16 : (16 : ℤ) ≤ 16 ^ q := by
    calc (16 : ℤ) = 16 ^ 1 := by norm_num
      _ ≤ 16 ^ q := pow_le_pow_right₀ (by norm_num) hq
  have hsgn : (-1 : ℤ) ^ q = 1 ∨ (-1 : ℤ) ^ q = -1 := neg_one_pow_eq_or ℤ q
  have hT1 : 1 ≤ T := by rcases hsgn with h | h <;> omega
  have h0 : 17 * (8 * T - e 0) =
      2 ^ (4 * q + 3) - 8 - (((q + 0) % 2 : ℕ) : ℤ) := by
    have h2 : (2 : ℤ) ^ (4 * q + 3) = 8 * 16 ^ q := by
      rw [pow_add, pow_mul]
      norm_num
      ring
    rw [h2, he' 0 (by omega)]
    rcases Nat.even_or_odd q with hev | hod
    · rw [hev.neg_one_pow] at hT'
      have := Nat.even_iff.1 hev
      have h3 : ((q + 0) % 2 : ℕ) = 0 := by omega
      rw [h3]
      push_cast
      linarith
    · rw [hod.neg_one_pow] at hT'
      have := Nat.odd_iff.1 hod
      have h3 : ((q + 0) % 2 : ℕ) = 1 := by omega
      rw [h3]
      push_cast
      linarith
  have hinv := srcSeq_inv q e he' (8 * T - e 0) h0
  have hstep : ∀ i, i ≤ q → 8 * srcSeq e (8 * T - e 0) (i + 1) =
      9 * srcSeq e (8 * T - e 0) i + e i := fun i hi =>
    (srcSeq_step q e he' _ i hi (hinv i (by omega))).1
  have hdata : IsNativeData (srcSeq e (8 * T - e 0)) e 0 (q + 1) := by
    refine ⟨fun n _ hn => ⟨hstep n (by omega), ?_⟩, ?_⟩
    · rw [he' n (by omega)]
      omega
    · intro n _ hn
      induction n with
      | zero =>
        have : srcSeq e (8 * T - e 0) 0 = 8 * T - e 0 := rfl
        rw [this, he' 0 (by omega)]
        omega
      | succ n ih =>
        have h1 := ih (by omega) (by omega)
        have h2 := hstep n (by omega)
        rw [he' n (by omega)] at h2
        omega
  have hG0 : (srcSeq e (8 * T - e 0) 0 : ℚ) = 8 * Tq q - (e 0 : ℚ) := by
    have : srcSeq e (8 * T - e 0) 0 = 8 * T - e 0 := rfl
    rw [this, hTq]
    push_cast
    ring
  have hK0 : K (srcSeq e (8 * T - e 0)) e 0 = Tq q := by
    unfold K
    rw [hG0]
    ring
  refine ⟨srcSeq e (8 * T - e 0), hG0, hdata, hK0, ?_⟩
  have h1 := identity hdata q 0 le_rfl (by omega)
  rw [hK0, remainder_alt q e he] at h1
  have h2 : (8 : ℚ) ^ q * fdiffN (K (srcSeq e (8 * T - e 0)) e) q 0 = 0 := by linarith
  rcases mul_eq_zero.1 h2 with h | h
  · exact absurd h (pow_ne_zero _ (by norm_num))
  · exact h

/-- Claim L11867. -/
theorem claim : statement :=
  ⟨fun _ _ _ _ h q n han hn => ⟨identity h q n han hn,
      abs_remainder_le _ q n fun i hi => (h.1 (n + i) (by omega) (by omega)).2⟩,
    fun q => ⟨⟨_, fun i _ => by split_ifs <;> simp, remainder_pos_word q⟩,
      ⟨_, fun i _ => by split_ifs <;> simp, remainder_neg_word q⟩⟩,
    fun _ _ _ _ h n han hn => K_mono h han hn,
    fun _ _ _ _ h q u j hau hb hK => fdiffN_pos h q u j hau hb hK,
    source_exists⟩

end Collatz.L11867
