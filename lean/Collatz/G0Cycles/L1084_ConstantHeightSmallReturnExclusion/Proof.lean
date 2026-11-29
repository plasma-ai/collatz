/-
Collatz/G0Cycles/L1084_ConstantHeightSmallReturnExclusion/Proof.lean --
proof of claim L1084.

Wiki claim: wiki/theory/g0_cycles/L1084_constant_height_small_return_exclusion
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Normal return estimate: along a chain `2^(alpha_i) z_(i+1) = 3 z_i - c`
  the numerator `R_n = sum_(j<n) 3^(n-1-j) 2^(E_j)` of the exponent word
  satisfies the unrolling `2^(E_n) z_n = 3^n z_0 - c R_n` (`unroll`).
  An induction over the prefix classifies the three states of the initial segment: all
  letters 1, all 1 then a 2, or `R >= 3^n` (`numer_inv`, `numer_cases`).
  The two exceptional states force `2^n | c - r` (resp. `2^(n-1)`) and
  hence `n < H`, and with `R >= 3^n` they give `2 * 3^n < 2^(E_n)`,
  the prose's `mu < 1/2` (`chain`).
* Strict decrease: unrolling the sum recurrence and eliminating `R_n`
  gives `c B 2^A Y' = c B 3^n Y + B 3^n r + 2^A s`, so the retained
  source value `Y` strictly decreases between consecutive reversals
  (`segment`).
* Descent along reversals: a reversal output that is nonpositive is
  followed by a positive output at the next reversal, a positive seed
  cannot be followed by an immediate reversal, and between reversals
  the normal transitions stay negative (`neg_prop`, `rev_pos`);
  reversals exist in every window by the half-period antisymmetry
  (`descent`). If every reversal output were a crossing seed, the
  retained values `Y` would be an infinite strictly decreasing
  sequence of positive integers.
* The integer model: the half-coordinate recurrences become
  `2^(alpha_i) U_(i+1) = 3 U_i - s_i (2^H - 1)` and
  `2^(alpha_i) S_(i+1) = 3 S_i + 2^H + 1` for the normalized integers
  `U_i`, `S_i` (`Model.rec_V`, `Model.rec_T`), by cases on the four
  height-sign patterns; `U_(i+t) = -U_i` (`Model.V_add`) and the
  exponent total `a` over a half cycle (`Model.sum_alpha`) give
  `(2^a + 3^t) U_i = (2^H - 1) N` (`Model.dvd_main`), so the 3-part `b`
  of `2^H - 1` divides `U_i` and `W_i` is an integer (`Model.main`).
* The claim identifies the rational `U_i`, `W_i`, `b`, `c` of the
  statement with the integer model (`hU_eq`, `hW_eq`) and applies
  `Model.main`.
-/
import Collatz.G0Cycles.L1084_ConstantHeightSmallReturnExclusion.Statement
import Collatz.G0Cycles.L1069_HalfArcConductorSplit.Proof

namespace Collatz.L1084

/-! The normal return estimate -/

/-- `E_n = α_0 + ... + α_(n-1)`. -/
def pre (α : ℕ → ℕ) (n : ℕ) : ℕ :=
  ∑ i ∈ Finset.range n, α i

/-- The numerator `R_n = sum_(j<n) 3^(n-1-j) 2^(E_j)`, by back recursion. -/
def numer (α : ℕ → ℕ) : ℕ → ℤ
  | 0 => 0
  | n + 1 => 3 * numer α n + 2 ^ pre α n

theorem pre_succ (α : ℕ → ℕ) (n : ℕ) : pre α (n + 1) = pre α n + α n := by
  simp [pre, Finset.sum_range_succ]

theorem unroll (α : ℕ → ℕ) (d : ℤ) (z : ℕ → ℤ) (n : ℕ)
    (hz : ∀ i < n, 2 ^ α i * z (i + 1) = 3 * z i + d) :
    2 ^ pre α n * z n = 3 ^ n * z 0 + d * numer α n := by
  induction n with
  | zero => simp [pre, numer]
  | succ n ih =>
    have h₁ := ih fun i hi => hz i (by omega)
    have h₂ := hz n (by omega)
    rw [pre_succ, pow_add, numer, pow_succ]
    linear_combination 2 ^ pre α n * h₂ + 3 * h₁

theorem numer_inv (α : ℕ → ℕ) (hα : ∀ i, 1 ≤ α i) (j : ℕ) :
    (pre α j = j ∧ numer α j = 3 ^ j - 2 ^ j) ∨
      (1 ≤ j ∧ pre α j = j + 1 ∧ numer α j = 3 ^ j - 2 ^ j) ∨
      3 * (3 ^ j - numer α j) ≤ 2 ^ pre α j := by
  induction j with
  | zero => left; simp [pre, numer]
  | succ j ih =>
    have hs := pre_succ α j
    have hn : numer α (j + 1) = 3 * numer α j + 2 ^ pre α j := rfl
    have h1 := hα j
    rcases ih with ⟨h₁, h₂⟩ | ⟨hj, h₁, h₂⟩ | h
    · rcases (show α j = 1 ∨ α j = 2 ∨ 3 ≤ α j by omega) with h3 | h3 | h3
      · left
        refine ⟨by omega, ?_⟩
        rw [hn, h₁, h₂]
        ring
      · right; left
        refine ⟨by omega, by omega, ?_⟩
        rw [hn, h₁, h₂]
        ring
      · right; right
        rw [hs, hn, h₁, h₂]
        have : (2 : ℤ) ^ (j + 3) ≤ 2 ^ (j + α j) :=
          pow_le_pow_right₀ (by norm_num) (by omega)
        have h4 : (2 : ℤ) ^ (j + 3) = 8 * 2 ^ j := by ring
        have h5 : (0 : ℤ) < 2 ^ j := by positivity
        have h6 : (3 : ℤ) ^ (j + 1) = 3 * 3 ^ j := by ring
        have h7 : (2 : ℤ) ^ (j + 1) = 2 * 2 ^ j := by ring
        nlinarith
    · right; right
      rw [hs, hn, h₁, h₂]
      have : (2 : ℤ) ^ (j + 2) ≤ 2 ^ (j + 1 + α j) :=
        pow_le_pow_right₀ (by norm_num) (by omega)
      have h4 : (2 : ℤ) ^ (j + 2) = 4 * 2 ^ j := by ring
      have h5 : (0 : ℤ) < 2 ^ j := by positivity
      have h6 : (3 : ℤ) ^ (j + 1) = 3 * 3 ^ j := by ring
      have h7 : (2 : ℤ) ^ (j + 1) = 2 * 2 ^ j := by ring
      nlinarith
    · right; right
      rw [hn]
      have h5 : (0 : ℤ) < 2 ^ pre α (j + 1) := by positivity
      have h6 : (3 : ℤ) ^ (j + 1) = 3 * 3 ^ j := by ring
      nlinarith

theorem numer_cases (α : ℕ → ℕ) (hα : ∀ i, 1 ≤ α i) (m : ℕ) :
    3 ^ (m + 1) ≤ numer α (m + 1) ∨
      (pre α m = m ∧ numer α (m + 1) = 3 ^ (m + 1) - 2 ^ (m + 1)) ∨
      (1 ≤ m ∧ pre α m = m + 1 ∧ numer α (m + 1) = 3 ^ (m + 1) - 2 ^ m) := by
  have hn : numer α (m + 1) = 3 * numer α m + 2 ^ pre α m := rfl
  rcases numer_inv α hα m with ⟨h₁, h₂⟩ | ⟨hm, h₁, h₂⟩ | h
  · right; left
    refine ⟨h₁, ?_⟩
    rw [hn, h₁, h₂]
    ring
  · right; right
    refine ⟨hm, h₁, ?_⟩
    rw [hn, h₁, h₂]
    ring
  · left
    rw [hn]
    have h6 : (3 : ℤ) ^ (m + 1) = 3 * 3 ^ m := by ring
    linarith


theorem pow_lt_of_dvd {H n : ℕ} {u : ℤ} (hu0 : 0 < u) (hu : u < 2 ^ H) (hd : (2 : ℤ) ^ n ∣ u) :
    n < H := by
  have h₁ : (2 : ℤ) ^ n ≤ u := Int.le_of_dvd hu0 hd
  have h₂ : (2 : ℤ) ^ n < 2 ^ H := lt_of_le_of_lt h₁ hu
  exact (pow_lt_pow_iff_right₀ (by norm_num : (1 : ℤ) < 2)).1 h₂

theorem dvd_of_three_pow {n k : ℕ} {u : ℤ} (h : (2 : ℤ) ^ n ∣ 3 ^ k * u) :
    (2 : ℤ) ^ n ∣ u := by
  have hc : IsCoprime ((2 : ℤ) ^ n) (3 ^ k) := by
    apply IsCoprime.pow
    norm_num
  exact hc.dvd_of_dvd_mul_left h

theorem two_mul_three_pow_lt {n P : ℕ} (hn : 1 ≤ n) (h : 2 * n + 1 ≤ P) :
    2 * (3 : ℤ) ^ n < 2 ^ P := by
  have h₁ : (2 : ℤ) ^ (2 * n + 1) ≤ 2 ^ P := pow_le_pow_right₀ (by norm_num) h
  have h₂ : (3 : ℤ) ^ n < 4 ^ n := pow_lt_pow_left₀ (by norm_num) (by norm_num) (by omega)
  have h₃ : (2 : ℤ) ^ (2 * n + 1) = 2 * 4 ^ n := by
    rw [pow_succ, pow_mul]; norm_num; ring
  linarith

theorem chain (H m : ℕ) (c : ℤ) (hc : c < 2 ^ H) (α : ℕ → ℕ) (hα : ∀ i, 1 ≤ α i)
    (hl : H < α m) (z : ℕ → ℤ) (hz : ∀ i < m + 1, 2 ^ α i * z (i + 1) = 3 * z i - c)
    (r s : ℤ) (hr : z 0 = r) (hs : z (m + 1) = -s) (hr0 : 0 < r) (hr1 : 3 * r < c)
    (hs1 : 3 * s < c) :
    (2 : ℤ) * 3 ^ (m + 1) < 2 ^ pre α (m + 1) ∧
      c * numer α (m + 1) = 3 ^ (m + 1) * r + 2 ^ pre α (m + 1) * s := by
  have hu := unroll α (-c) z (m + 1) (fun i hi => by have := hz i hi; linarith)
  rw [hr, hs] at hu
  have hE : c * numer α (m + 1) = 3 ^ (m + 1) * r + 2 ^ pre α (m + 1) * s := by linarith
  refine ⟨?_, hE⟩
  have hc0 : 0 < c := by linarith
  have hP : (0 : ℤ) < 2 ^ pre α (m + 1) := by positivity
  have h3 : (0 : ℤ) < 3 ^ (m + 1) := by positivity
  have hs' := pre_succ α m
  rcases numer_cases α hα m with h | ⟨h₁, h₂⟩ | ⟨hm, h₁, h₂⟩
  · have h₄ : 3 ^ (m + 1) * (c - r) ≤ 2 ^ pre α (m + 1) * s := by nlinarith
    have h₅ : 3 ^ (m + 1) * (2 * c) < 3 ^ (m + 1) * (3 * (c - r)) :=
      mul_lt_mul_of_pos_left (by linarith) h3
    have h₆ : 2 ^ pre α (m + 1) * (3 * s) < 2 ^ pre α (m + 1) * c :=
      mul_lt_mul_of_pos_left hs1 hP
    have : (2 * 3 ^ (m + 1)) * c < 2 ^ pre α (m + 1) * c := by nlinarith
    by_contra hh
    push Not at hh
    nlinarith
  · have hpre : pre α (m + 1) = m + α m := by rw [hs', h₁]
    obtain ⟨k, hk⟩ : ∃ k, α m = k + 1 := ⟨α m - 1, by have := hα m; omega⟩
    rw [h₂] at hE
    have hd : (2 : ℤ) ^ (m + 1) ∣ 3 ^ (m + 1) * (c - r) :=
      ⟨c + 2 ^ k * s, by rw [hpre, hk] at hE; rw [show m + (k + 1) = (m + 1) + k by ring] at hE
                         rw [pow_add] at hE; linear_combination hE⟩
    have hlt := pow_lt_of_dvd (H := H) (u := c - r) (by linarith) (by linarith) (dvd_of_three_pow hd)
    exact two_mul_three_pow_lt (n := m + 1) (P := pre α (m + 1)) (by omega) (by omega)
  · have hpre : pre α (m + 1) = m + 1 + α m := by rw [hs', h₁]
    obtain ⟨k, hk⟩ : ∃ k, α m = k + 1 := ⟨α m - 1, by have := hα m; omega⟩
    rw [h₂] at hE
    have hd : (2 : ℤ) ^ m ∣ 3 ^ (m + 1) * (c - r) :=
      ⟨c + 2 ^ (k + 2) * s, by rw [hpre, hk] at hE; rw [show m + 1 + (k + 1) = m + (k + 2) by ring] at hE
                               rw [pow_add] at hE; rw [pow_succ] at hE ⊢; linear_combination hE⟩
    have hlt := pow_lt_of_dvd (H := H) (u := c - r) (by linarith) (by linarith) (dvd_of_three_pow hd)
    exact two_mul_three_pow_lt (n := m + 1) (P := pre α (m + 1)) (by omega) (by omega)

/-- Over one segment between consecutive reversals, the source value strictly decreases. -/
theorem segment (H m : ℕ) (B b c : ℤ) (hB : B = 2 ^ H) (hb : 0 < b) (hbc : b * c = B - 1)
    (α : ℕ → ℕ) (hα : ∀ i, 1 ≤ α i) (hl : H < α m) (z T : ℕ → ℤ)
    (hz : ∀ i < m + 1, 2 ^ α i * z (i + 1) = 3 * z i - c)
    (hT : ∀ i < m + 1, 2 ^ α i * T (i + 1) = 3 * T i + (B + 1))
    (r s Y₀ Y₁ : ℤ) (hr : z 0 = r) (hs : z (m + 1) = -s) (hr0 : 0 < r) (hr1 : 3 * r < c)
    (hs1 : 3 * s < c) (hY : 1 ≤ Y₀)
    (hT₀ : T 0 = 2 * B * Y₀ + b * r) (hT₁ : T (m + 1) = 2 * B * Y₁ + b * s) :
    Y₁ < Y₀ := by
  have hc0 : 0 < c := by linarith
  have hcB : c ≤ B - 1 := by nlinarith
  have hB1 : (2 : ℤ) ≤ B := by linarith
  have hc : c < 2 ^ H := by rw [← hB]; linarith
  obtain ⟨hμ, hE⟩ := chain H m c hc α hα hl z hz r s hr hs hr0 hr1 hs1
  have hu := unroll α (B + 1) T (m + 1) hT
  rw [hT₀, hT₁] at hu
  set P : ℤ := 2 ^ pre α (m + 1) with hPdef
  set N : ℤ := numer α (m + 1) with hNdef
  set Q : ℤ := 3 ^ (m + 1) with hQdef
  have hP : 0 < P := by positivity
  have hQ : 0 < Q := by positivity
  have hG : c * B * P * Y₁ = c * B * Q * Y₀ + B * Q * r + P * s := by
    have h2 : 2 * (c * B * P * Y₁) = 2 * (c * B * Q * Y₀ + B * Q * r + P * s) := by
      linear_combination c * hu + (B + 1) * hE - (P * s - Q * r) * hbc
    linarith
  by_contra hcon
  push Not at hcon
  have cB : 0 < c * B := by positivity
  have t1 : 2 * (c * B * Q * Y₀) < c * B * P * Y₀ := by
    have : 0 < c * B * Y₀ := by positivity
    nlinarith
  have t2 : 6 * (B * Q * r) < P * B * c := by
    have h1 : 0 < B * r := by positivity
    have h2 : (2 * Q) * (B * r) < P * (B * r) := mul_lt_mul_of_pos_right hμ h1
    have h3 : P * B * (3 * r) < P * B * c := mul_lt_mul_of_pos_left hr1 (by positivity)
    nlinarith
  have t3 : 3 * (P * s) < P * c := by nlinarith
  have t4 : c * B * P * Y₀ ≤ c * B * P * Y₁ := by
    have : 0 < c * B * P := by positivity
    exact mul_le_mul_of_nonneg_left hcon this.le
  have t5 : P * c * (B + 2) ≤ 3 * (c * B * P * Y₀) := by
    have h1 : B + 2 ≤ 3 * B * Y₀ := by nlinarith
    have h2 : 0 < P * c := by positivity
    have h3 := mul_le_mul_of_nonneg_left h1 h2.le
    linarith
  nlinarith

/-! The descent along height-sign reversals -/

theorem descent (H t : ℕ) (hH : 0 < H) (B b c : ℤ) (hB : B = 2 ^ H) (hb : 0 < b)
    (hbc : b * c = B - 1) (sg : ℕ → ℤ) (hsg : ∀ i, sg i = 1 ∨ sg i = -1)
    (hsgt : ∀ i, sg (i + t) = -sg i) (α : ℕ → ℕ) (hα : ∀ i, 1 ≤ α i)
    (hαH : ∀ i, sg (i + 1) = -sg i → H < α i) (W T Y : ℕ → ℤ)
    (hW : ∀ i, 2 ^ α i * W (i + 1) = sg (i + 1) * sg i * (3 * W i - c))
    (hT : ∀ i, 2 ^ α i * T (i + 1) = 3 * T i + (B + 1))
    (hTY : ∀ i, T i = 2 * B * Y i + b * W i) (hY : ∀ i, 1 ≤ Y i) :
    ∃ i, sg (i + 1) = -sg i ∧ 0 < W (i + 1) ∧ c ≤ 3 * W (i + 1) := by
  by_contra hcon
  have hneg : ∀ i, sg (i + 1) = -sg i → 0 < W (i + 1) → 3 * W (i + 1) < c := by
    intro i hi hp
    by_contra h
    exact hcon ⟨i, hi, hp, by linarith⟩
  have hB1 : (2 : ℤ) ≤ B := by
    rw [hB]
    calc (2 : ℤ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ H := pow_le_pow_right₀ (by norm_num) hH
  have hc0 : 0 < c := by
    by_contra h
    have : b * c ≤ 0 := by nlinarith
    linarith
  have hsq : ∀ i, sg i * sg i = 1 := by
    intro i; rcases hsg i with h | h <;> rw [h] <;> norm_num
  have hsame : ∀ i, sg (i + 1) = sg i → sg (i + 1) * sg i = 1 := by
    intro i h; rw [h]; exact hsq i
  have hrevp : ∀ i, sg (i + 1) = -sg i → sg (i + 1) * sg i = -1 := by
    intro i h; rw [h]; have := hsq i; linarith
  have hnrev : ∀ i, ¬ sg (i + 1) = -sg i → sg (i + 1) = sg i := by
    intro i h
    rcases hsg i with h₁ | h₁ <;> rcases hsg (i + 1) with h₂ | h₂ <;> simp_all
  have exists_rev : ∀ k, ∃ j, k ≤ j ∧ sg (j + 1) = -sg j := by
    intro k
    by_contra h
    push Not at h
    have h₁ : ∀ d, sg (k + d) = sg k := by
      intro d
      induction d with
      | zero => rfl
      | succ d ih => rw [← add_assoc, hnrev (k + d) (h (k + d) (by omega)), ih]
    have := h₁ t
    rw [hsgt k] at this
    rcases hsg k with h₂ | h₂ <;> rw [h₂] at this <;> norm_num at this
  have neg_prop : ∀ p d, (∀ i < d, sg (p + i + 1) = sg (p + i)) → W p ≤ 0 → W (p + d) ≤ 0 := by
    intro p d
    induction d with
    | zero => intro _ h; simpa using h
    | succ d ih =>
      intro hd h0
      have h₁ := ih (fun i hi => hd i (by omega)) h0
      have h₂ := hW (p + d)
      rw [hsame (p + d) (hd d (by omega))] at h₂
      have h₃ : 0 < (2 : ℤ) ^ α (p + d) := by positivity
      show W (p + d + 1) ≤ 0
      nlinarith
  have rev_pos : ∀ m, sg (m + 1) = -sg m → W m ≤ 0 → 0 < W (m + 1) := by
    intro m hm h0
    have h₂ := hW m
    rw [hrevp m hm] at h₂
    have h₃ : 0 < (2 : ℤ) ^ α m := by positivity
    nlinarith
  have hcB : c < 2 ^ H := by
    have : c ≤ b * c := by nlinarith
    rw [← hB]; linarith
  have hdesc : ∀ j, sg (j + 1) = -sg j → 0 < W (j + 1) → 3 * W (j + 1) < c →
      ∃ j', sg (j' + 1) = -sg j' ∧ 0 < W (j' + 1) ∧ 3 * W (j' + 1) < c ∧
        Y (j' + 1) < Y (j + 1) := by
    intro j hj hp hs
    have hex : ∃ m, j < m ∧ sg (m + 1) = -sg m := by
      obtain ⟨m, hm, h⟩ := exists_rev (j + 1)
      exact ⟨m, by omega, h⟩
    classical
    obtain ⟨m, ⟨hjm, hrm⟩, hmin⟩ : ∃ m, (j < m ∧ sg (m + 1) = -sg m) ∧
        ∀ i, j < i → i < m → sg (i + 1) = sg i := by
      refine ⟨Nat.find hex, Nat.find_spec hex, fun i hi hi2 => hnrev i fun h => ?_⟩
      exact Nat.find_min hex hi2 ⟨hi, h⟩
    have hm2 : j + 2 ≤ m := by
      by_contra h
      obtain rfl : m = j + 1 := by omega
      have h₂ := hW (j + 1)
      rw [hrevp (j + 1) hrm] at h₂
      have h₃ : (2 : ℤ) ^ H < 2 ^ α (j + 1) :=
        pow_lt_pow_right₀ (by norm_num) (hαH _ hrm)
      have h₄ : 0 < (2 : ℤ) ^ α (j + 1) := by positivity
      rcases le_or_gt (W (j + 1 + 1)) 0 with h₅ | h₅
      · nlinarith
      · nlinarith
    obtain ⟨d, rfl⟩ : ∃ d, m = j + 2 + d := ⟨m - (j + 2), by omega⟩
    have hW2 : W (j + 2) ≤ 0 := by
      have h₂ := hW (j + 1)
      rw [hsame (j + 1) (hmin (j + 1) (by omega) (by omega))] at h₂
      have h₄ : 0 < (2 : ℤ) ^ α (j + 1) := by positivity
      show W (j + 1 + 1) ≤ 0
      nlinarith
    have hWm : W (j + 2 + d) ≤ 0 :=
      neg_prop (j + 2) d (fun i hi => hmin (j + 2 + i) (by omega) (by omega)) hW2
    have hWm1 := rev_pos (j + 2 + d) hrm hWm
    have hWm2 := hneg (j + 2 + d) hrm hWm1
    refine ⟨j + 2 + d, hrm, hWm1, hWm2, ?_⟩
    refine segment H (d + 1) B b c hB hb hbc (fun i => α (j + 1 + i)) (fun i => hα _)
      (by have := hαH _ hrm; rwa [show j + 2 + d = j + 1 + (d + 1) by ring] at this)
      (fun i => if i ≤ d + 1 then W (j + 1 + i) else -W (j + 1 + i))
      (fun i => T (j + 1 + i)) ?_ ?_ (W (j + 1)) (W (j + 2 + d + 1)) (Y (j + 1))
      (Y (j + 2 + d + 1)) (by simp) ?_ hp hs hWm2 (hY _) ?_ ?_
    · intro i hi
      by_cases h : i < d + 1
      · have h₁ : i ≤ d + 1 := by omega
        have h₂ := hW (j + 1 + i)
        rw [hsame (j + 1 + i) (hmin (j + 1 + i) (by omega) (by omega))] at h₂
        simp only [h₁, ite_true, show i + 1 ≤ d + 1 by omega]
        rw [show j + 1 + (i + 1) = j + 1 + i + 1 by ring]
        linarith
      · obtain rfl : i = d + 1 := by omega
        have h₂ := hW (j + 2 + d)
        rw [hrevp _ hrm] at h₂
        simp only [le_refl, ite_true, show ¬ (d + 1 + 1 ≤ d + 1) by omega, ite_false]
        rw [show j + 1 + (d + 1) = j + 2 + d by ring, show j + 1 + (d + 1 + 1) = j + 2 + d + 1 by ring]
        linarith
    · intro i hi
      exact hT (j + 1 + i)
    · simp only [show ¬ (d + 1 + 1 ≤ d + 1) by omega, ite_false]
      rw [show j + 1 + (d + 1 + 1) = j + 2 + d + 1 by ring]
    · exact hTY (j + 1)
    · show T (j + 1 + (d + 1 + 1)) = _
      rw [show j + 1 + (d + 1 + 1) = j + 2 + d + 1 by ring]
      exact hTY _
  have hseed : ∃ j, sg (j + 1) = -sg j ∧ 0 < W (j + 1) ∧ 3 * W (j + 1) < c := by
    obtain ⟨j₀, -, hj₀⟩ := exists_rev 0
    rcases lt_or_ge 0 (W (j₀ + 1)) with h | h
    · exact ⟨j₀, hj₀, h, hneg j₀ hj₀ h⟩
    · classical
      have hex : ∃ m, j₀ + 1 ≤ m ∧ sg (m + 1) = -sg m := exists_rev (j₀ + 1)
      obtain ⟨m, ⟨hjm, hrm⟩, hmin⟩ : ∃ m, (j₀ + 1 ≤ m ∧ sg (m + 1) = -sg m) ∧
          ∀ i, j₀ + 1 ≤ i → i < m → sg (i + 1) = sg i := by
        refine ⟨Nat.find hex, Nat.find_spec hex, fun i hi hi2 => hnrev i fun h => ?_⟩
        exact Nat.find_min hex hi2 ⟨hi, h⟩
      obtain ⟨d, rfl⟩ : ∃ d, m = j₀ + 1 + d := ⟨m - (j₀ + 1), by omega⟩
      have hWm : W (j₀ + 1 + d) ≤ 0 :=
        neg_prop (j₀ + 1) d (fun i hi => hmin (j₀ + 1 + i) (by omega) (by omega)) h
      have hWm1 := rev_pos _ hrm hWm
      exact ⟨_, hrm, hWm1, hneg _ hrm hWm1⟩
  have key : ∀ n : ℕ, ∀ j, sg (j + 1) = -sg j → 0 < W (j + 1) → 3 * W (j + 1) < c →
      (Y (j + 1)).toNat = n → False := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      intro j hj hp hs hn
      obtain ⟨j', h₁, h₂, h₃, h₄⟩ := hdesc j hj hp hs
      have := hY (j' + 1)
      have := hY (j + 1)
      exact ih (Y (j' + 1)).toNat (by omega) j' h₁ h₂ h₃ rfl
  obtain ⟨j, h₁, h₂, h₃⟩ := hseed
  exact key _ j h₁ h₂ h₃ rfl

open Collatz.L1069 (cx halfExp letter seg halfSum cycM)

theorem letter_pos {w : List ℕ} {a t : ℕ} (hw : Collatz.L1069.Hyp w a t) (k : ℕ) :
    0 < letter w k := by
  have hne : 0 < w.length := List.length_pos_of_ne_nil hw.ne_nil
  have hk : k % w.length < w.length := Nat.mod_lt _ hne
  unfold letter
  rw [List.getD_eq_getElem _ _ hk]
  exact hw.hpos _ (List.getElem_mem hk)

theorem sum_seg_eq (w : List ℕ) (i n : ℕ) :
    (seg w i n).sum = ∑ j ∈ Finset.range n, letter w (i + j) := by
  induction n with
  | zero => simp [seg]
  | succ n ih => rw [Collatz.L1069.seg_succ', List.sum_append, ih, Finset.sum_range_succ]; simp

/-! The integer model of the cycle -/

/-- The integer data of the cycle: the source values `X_i = x_i`, the letters
`e_i`, the heights `h_i` with `|h_i| = H`, and the identities they satisfy. -/
structure Model (t a H : ℕ) where
  X : ℕ → ℤ
  e : ℕ → ℕ
  h : ℕ → ℤ
  pos : ∀ i, 0 < X i
  step : ∀ i, 2 ^ e i * X (i + 1) = 3 * X i + 1
  per : ∀ i, X (i + t + t) = X i
  e_pos : ∀ i, 1 ≤ e i
  h_abs : ∀ i, h i = H ∨ h i = -(H : ℤ)
  h_add : ∀ i, h (i + t) = -h i
  h_succ : ∀ i, h (i + 1) = h i + e (i + t) - e i
  e_sum : ∀ i, ∑ j ∈ Finset.range t, (e (i + j) : ℤ) = h i + a

namespace Model

variable {t a H : ℕ} (M : Model t a H)

/-- The sign `s_i` of the height. -/
def sg (i : ℕ) : ℤ :=
  if 0 < M.h i then 1 else -1

/-- `m_i = min(h_i, 0)`. -/
def mm (i : ℕ) : ℤ :=
  if 0 < M.h i then 0 else -(H : ℤ)

/-- The normalized exponent `α_i = e_i + m_(i+1) - m_i`. -/
def alpha (i : ℕ) : ℕ :=
  (M.e i + M.mm (i + 1) - M.mm i).toNat

/-- The normalized difference `U_i`, as an integer. -/
def V (i : ℕ) : ℤ :=
  if 0 < M.h i then M.X i - 2 ^ H * M.X (i + t) else 2 ^ H * M.X i - M.X (i + t)

/-- The normalized sum `S_i`, as an integer. -/
def T (i : ℕ) : ℤ :=
  if 0 < M.h i then M.X i + 2 ^ H * M.X (i + t) else 2 ^ H * M.X i + M.X (i + t)

/-- The source value `Y_i` retained at a reversal. -/
def Y (i : ℕ) : ℤ :=
  if 0 < M.h i then M.X (i + t) else M.X i

theorem case4 (hH : 0 < H) (i : ℕ) :
    (M.h i = H ∧ M.h (i + 1) = H ∧ M.e (i + t) = M.e i) ∨
      (M.h i = H ∧ M.h (i + 1) = -(H : ℤ) ∧ M.e i = M.e (i + t) + 2 * H) ∨
      (M.h i = -(H : ℤ) ∧ M.h (i + 1) = H ∧ M.e (i + t) = M.e i + 2 * H) ∨
      (M.h i = -(H : ℤ) ∧ M.h (i + 1) = -(H : ℤ) ∧ M.e (i + t) = M.e i) := by
  have h₁ := M.h_abs i
  have h₂ := M.h_abs (i + 1)
  have h₃ := M.h_succ i
  omega

theorem sg_cases (i : ℕ) : M.sg i = 1 ∨ M.sg i = -1 := by
  unfold sg; split_ifs <;> simp

theorem sg_add (hH : 0 < H) (i : ℕ) : M.sg (i + t) = -M.sg i := by
  have h₁ := M.h_abs i
  have h₂ := M.h_add i
  unfold sg
  by_cases p : 0 < M.h i
  · have : ¬ 0 < M.h (i + t) := by omega
    simp [p, this]
  · have : 0 < M.h (i + t) := by omega
    simp [p, this]

theorem alpha_spec (hH : 0 < H) (i : ℕ) :
    1 ≤ M.alpha i ∧ ((M.alpha i : ℕ) : ℤ) = M.e i + M.mm (i + 1) - M.mm i ∧
      (M.sg (i + 1) = -M.sg i → H < M.alpha i) := by
  have h₀ := M.e_pos i
  have h₁ := M.e_pos (i + t)
  rcases M.case4 hH i with ⟨c1, c2, c3⟩ | ⟨c1, c2, c3⟩ | ⟨c1, c2, c3⟩ | ⟨c1, c2, c3⟩
  · have p : 0 < M.h i := by omega
    have q : 0 < M.h (i + 1) := by omega
    simp only [alpha, mm, sg, p, q, ite_true]
    omega
  · have p : 0 < M.h i := by omega
    have q : ¬ 0 < M.h (i + 1) := by omega
    simp only [alpha, mm, sg, p, q, ite_true, ite_false]
    omega
  · have p : ¬ 0 < M.h i := by omega
    have q : 0 < M.h (i + 1) := by omega
    simp only [alpha, mm, sg, p, q, ite_true, ite_false]
    omega
  · have p : ¬ 0 < M.h i := by omega
    have q : ¬ 0 < M.h (i + 1) := by omega
    simp only [alpha, mm, sg, p, q, ite_false]
    omega

theorem rec_V (hH : 0 < H) (i : ℕ) :
    2 ^ M.alpha i * M.V (i + 1) = 3 * M.V i - M.sg i * (2 ^ H - 1) := by
  obtain ⟨-, hαc, -⟩ := M.alpha_spec hH i
  have P1 := M.step i
  have P2 := M.step (i + t)
  have e1 : i + 1 + t = i + t + 1 := by omega
  rcases M.case4 hH i with ⟨c1, c2, c3⟩ | ⟨c1, c2, c3⟩ | ⟨c1, c2, c3⟩ | ⟨c1, c2, c3⟩
  · have p : 0 < M.h i := by omega
    have q : 0 < M.h (i + 1) := by omega
    simp only [mm, p, q, ite_true] at hαc
    simp only [V, sg, p, q, ite_true, e1]
    have hp : (2 : ℤ) ^ M.alpha i = 2 ^ M.e i := by congr 1; omega
    have hq : (2 : ℤ) ^ M.alpha i = 2 ^ M.e (i + t) := by congr 1; omega
    linear_combination P1 - 2 ^ H * P2 + M.X (i + 1) * hp - 2 ^ H * M.X (i + t + 1) * hq
  · have p : 0 < M.h i := by omega
    have q : ¬ 0 < M.h (i + 1) := by omega
    simp only [mm, p, q, ite_true, ite_false] at hαc
    simp only [V, sg, p, q, ite_true, ite_false, e1]
    have r1 : (2 : ℤ) ^ M.alpha i * 2 ^ H = 2 ^ M.e i := by rw [← pow_add]; congr 1; omega
    have r2 : (2 : ℤ) ^ M.alpha i = 2 ^ M.e (i + t) * 2 ^ H := by
      rw [← pow_add]; congr 1; omega
    linear_combination P1 - 2 ^ H * P2 + M.X (i + 1) * r1 - M.X (i + t + 1) * r2
  · have p : ¬ 0 < M.h i := by omega
    have q : 0 < M.h (i + 1) := by omega
    simp only [mm, p, q, ite_true, ite_false] at hαc
    simp only [V, sg, p, q, ite_true, ite_false, e1]
    have r1 : (2 : ℤ) ^ M.alpha i = 2 ^ M.e i * 2 ^ H := by
      rw [← pow_add]; congr 1; omega
    have r2 : (2 : ℤ) ^ M.alpha i * 2 ^ H = 2 ^ M.e (i + t) := by
      rw [← pow_add]; congr 1; omega
    linear_combination 2 ^ H * P1 - P2 + M.X (i + 1) * r1 - M.X (i + t + 1) * r2
  · have p : ¬ 0 < M.h i := by omega
    have q : ¬ 0 < M.h (i + 1) := by omega
    simp only [mm, p, q, ite_false] at hαc
    simp only [V, sg, p, q, ite_false, e1]
    have hp : (2 : ℤ) ^ M.alpha i = 2 ^ M.e i := by congr 1; omega
    have hq : (2 : ℤ) ^ M.alpha i = 2 ^ M.e (i + t) := by congr 1; omega
    linear_combination 2 ^ H * P1 - P2 + 2 ^ H * M.X (i + 1) * hp - M.X (i + t + 1) * hq

theorem rec_T (hH : 0 < H) (i : ℕ) :
    2 ^ M.alpha i * M.T (i + 1) = 3 * M.T i + (2 ^ H + 1) := by
  obtain ⟨-, hαc, -⟩ := M.alpha_spec hH i
  have P1 := M.step i
  have P2 := M.step (i + t)
  have e1 : i + 1 + t = i + t + 1 := by omega
  rcases M.case4 hH i with ⟨c1, c2, c3⟩ | ⟨c1, c2, c3⟩ | ⟨c1, c2, c3⟩ | ⟨c1, c2, c3⟩
  · have p : 0 < M.h i := by omega
    have q : 0 < M.h (i + 1) := by omega
    simp only [mm, p, q, ite_true] at hαc
    simp only [T, p, q, ite_true, e1]
    have hp : (2 : ℤ) ^ M.alpha i = 2 ^ M.e i := by congr 1; omega
    have hq : (2 : ℤ) ^ M.alpha i = 2 ^ M.e (i + t) := by congr 1; omega
    linear_combination P1 + 2 ^ H * P2 + M.X (i + 1) * hp + 2 ^ H * M.X (i + t + 1) * hq
  · have p : 0 < M.h i := by omega
    have q : ¬ 0 < M.h (i + 1) := by omega
    simp only [mm, p, q, ite_true, ite_false] at hαc
    simp only [T, p, q, ite_true, ite_false, e1]
    have r1 : (2 : ℤ) ^ M.alpha i * 2 ^ H = 2 ^ M.e i := by rw [← pow_add]; congr 1; omega
    have r2 : (2 : ℤ) ^ M.alpha i = 2 ^ M.e (i + t) * 2 ^ H := by
      rw [← pow_add]; congr 1; omega
    linear_combination P1 + 2 ^ H * P2 + M.X (i + 1) * r1 + M.X (i + t + 1) * r2
  · have p : ¬ 0 < M.h i := by omega
    have q : 0 < M.h (i + 1) := by omega
    simp only [mm, p, q, ite_true, ite_false] at hαc
    simp only [T, p, q, ite_true, ite_false, e1]
    have r1 : (2 : ℤ) ^ M.alpha i = 2 ^ M.e i * 2 ^ H := by
      rw [← pow_add]; congr 1; omega
    have r2 : (2 : ℤ) ^ M.alpha i * 2 ^ H = 2 ^ M.e (i + t) := by
      rw [← pow_add]; congr 1; omega
    linear_combination 2 ^ H * P1 + P2 + M.X (i + 1) * r1 + M.X (i + t + 1) * r2
  · have p : ¬ 0 < M.h i := by omega
    have q : ¬ 0 < M.h (i + 1) := by omega
    simp only [mm, p, q, ite_false] at hαc
    simp only [T, p, q, ite_false, e1]
    have hp : (2 : ℤ) ^ M.alpha i = 2 ^ M.e i := by congr 1; omega
    have hq : (2 : ℤ) ^ M.alpha i = 2 ^ M.e (i + t) := by congr 1; omega
    linear_combination 2 ^ H * P1 + P2 + 2 ^ H * M.X (i + 1) * hp + M.X (i + t + 1) * hq

theorem V_add (hH : 0 < H) (i : ℕ) : M.V (i + t) = -M.V i := by
  have h₁ := M.h_abs i
  have h₂ := M.h_add i
  have h₃ := M.per i
  by_cases p : 0 < M.h i
  · have q : ¬ 0 < M.h (i + t) := by omega
    simp only [V, p, q, ite_true, ite_false, h₃]
    ring
  · have q : 0 < M.h (i + t) := by omega
    simp only [V, p, q, ite_true, ite_false, h₃]
    ring

theorem sum_alpha (hH : 0 < H) (i : ℕ) :
    ∑ j ∈ Finset.range t, ((M.alpha (i + j) : ℕ) : ℤ) = a := by
  have h₁ : ∀ n, ∑ j ∈ Finset.range n, ((M.alpha (i + j) : ℕ) : ℤ) =
      ∑ j ∈ Finset.range n, (M.e (i + j) : ℤ) + M.mm (i + n) - M.mm i := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Finset.sum_range_succ, Finset.sum_range_succ, ih,
        (M.alpha_spec hH (i + n)).2.1, ← add_assoc i n 1]
      omega
  rw [h₁ t, M.e_sum i]
  have h₂ := M.h_abs i
  have h₃ := M.h_add i
  by_cases p : 0 < M.h i
  · have q : ¬ 0 < M.h (i + t) := by omega
    simp only [mm, p, q, ite_true, ite_false]
    omega
  · have q : 0 < M.h (i + t) := by omega
    simp only [mm, p, q, ite_true, ite_false]
    omega

theorem dvd_main (hH : 0 < H) (i : ℕ) :
    ∃ N : ℤ, ((2 : ℤ) ^ a + 3 ^ t) * M.V i = (2 ^ H - 1) * N := by
  have h₁ : ∀ n, ∃ N : ℤ, 2 ^ (∑ j ∈ Finset.range n, M.alpha (i + j)) * M.V (i + n) =
      3 ^ n * M.V i - (2 ^ H - 1) * N := by
    intro n
    induction n with
    | zero => exact ⟨0, by simp⟩
    | succ n ih =>
      obtain ⟨N, hN⟩ := ih
      refine ⟨3 * N + 2 ^ (∑ j ∈ Finset.range n, M.alpha (i + j)) * M.sg (i + n), ?_⟩
      have h₂ := M.rec_V hH (i + n)
      rw [Finset.sum_range_succ, pow_add, ← add_assoc i n 1, pow_succ]
      linear_combination 2 ^ (∑ j ∈ Finset.range n, M.alpha (i + j)) * h₂ + 3 * hN
  obtain ⟨N, hN⟩ := h₁ t
  have h₂ : ∑ j ∈ Finset.range t, M.alpha (i + j) = a := by
    have := M.sum_alpha hH i
    exact_mod_cast this
  rw [h₂, M.V_add hH i] at hN
  exact ⟨N, by linear_combination -hN⟩

theorem TY (i : ℕ) (b : ℤ) (Wz : ℕ → ℤ) (hV : ∀ i, M.V i = b * Wz i) :
    M.T i = 2 * 2 ^ H * M.Y i + b * (M.sg i * Wz i) := by
  have h := hV i
  by_cases p : 0 < M.h i
  · simp only [T, Y, sg, V, p, ite_true] at h ⊢
    linear_combination h
  · simp only [T, Y, sg, V, p, ite_false] at h ⊢
    linear_combination -h

theorem main (hH : 0 < H) (k : ℕ) (b c : ℤ) (hb : b = 3 ^ k) (hbc : b * c = 2 ^ H - 1)
    (hcop : IsCoprime (3 : ℤ) (2 ^ a + 3 ^ t)) :
    ∃ Wz : ℕ → ℤ, (∀ i, M.V i = b * Wz i) ∧
      ∃ i, M.sg (i + 1) = -M.sg i ∧ 0 < M.sg (i + 1) * Wz (i + 1) ∧
        c ≤ 3 * (M.sg (i + 1) * Wz (i + 1)) := by
  have hb0 : 0 < b := by rw [hb]; positivity
  have hdvd : ∀ i, ∃ w : ℤ, M.V i = b * w := by
    intro i
    obtain ⟨N, hN⟩ := M.dvd_main hH i
    have h₁ : IsCoprime b (2 ^ a + 3 ^ t) := by rw [hb]; exact hcop.pow_left
    have h₂ : b ∣ M.V i * (2 ^ a + 3 ^ t) := by
      rw [mul_comm, hN]; exact Dvd.dvd.mul_right ⟨c, hbc.symm⟩ N
    exact h₁.dvd_of_dvd_mul_right h₂
  choose Wz hWz using hdvd
  refine ⟨Wz, hWz, ?_⟩
  have hsq : ∀ i, M.sg i * M.sg i = 1 := by
    intro i; rcases M.sg_cases i with h | h <;> rw [h] <;> norm_num
  refine descent H t hH (2 ^ H) b c rfl hb0 hbc M.sg M.sg_cases (M.sg_add hH) M.alpha
    (fun i => (M.alpha_spec hH i).1) (fun i => (M.alpha_spec hH i).2.2)
    (fun i => M.sg i * Wz i) M.T M.Y ?_ (fun i => M.rec_T hH i) (fun i => M.TY i b Wz hWz)
    (fun i => ?_)
  · intro i
    have h₁ := M.rec_V hH i
    rw [hWz, hWz] at h₁
    have h₂ : 2 ^ M.alpha i * Wz (i + 1) = 3 * Wz i - M.sg i * c := by
      have : b * (2 ^ M.alpha i * Wz (i + 1)) = b * (3 * Wz i - M.sg i * c) := by
        linear_combination h₁ + M.sg i * hbc
      exact mul_left_cancel₀ hb0.ne' this
    linear_combination M.sg (i + 1) * h₂ - (3 * M.sg (i + 1) * Wz i) * hsq i
  · have := M.pos i
    have := M.pos (i + t)
    unfold Y
    split_ifs <;> omega

end Model

theorem hU_eq (w : List ℕ) (a t H : ℕ) (X : ℕ → ℤ) (hXc : ∀ i, cx w a t i = X i) (j : ℕ)
    (hj : halfExp w a t j = H ∨ halfExp w a t j = -(H : ℤ)) (hH : 0 < H) :
    hU w a t j = ((if 0 < halfExp w a t j then X j - 2 ^ H * X (j + t)
      else 2 ^ H * X j - X (j + t) : ℤ) : ℚ) := by
  unfold hU
  rw [hXc, hXc]
  by_cases p : 0 < halfExp w a t j
  · have h₁ : halfExp w a t j = H := by omega
    simp only [p, ↓reduceIte]
    rw [min_eq_right p.le, h₁]
    push_cast
    simp
  · have h₁ : halfExp w a t j = -(H : ℤ) := by omega
    simp only [p, ↓reduceIte]
    rw [min_eq_left (by omega), h₁, neg_neg]
    push_cast
    have e1 : (2 : ℚ) ^ ((H : ℤ)) = 2 ^ H := zpow_natCast 2 H
    have e2 : (2 : ℚ) ^ (-(H : ℤ)) = ((2 : ℚ) ^ H)⁻¹ := by rw [zpow_neg, zpow_natCast]
    rw [e1, e2]
    have : (2 : ℚ) ^ H ≠ 0 := by positivity
    field_simp

theorem hW_eq (w : List ℕ) (a t H : ℕ) (X : ℕ → ℤ) (hXc : ∀ i, cx w a t i = X i) (j : ℕ)
    (hj : halfExp w a t j = H ∨ halfExp w a t j = -(H : ℤ)) (hH : 0 < H) (k : ℕ)
    (b : ℤ) (hbk : b = 3 ^ k) (hbq : hb H = (b : ℚ)) (V : ℤ) (Wz : ℤ) (hV : V = b * Wz)
    (hVd : V = if 0 < halfExp w a t j then X j - 2 ^ H * X (j + t)
      else 2 ^ H * X j - X (j + t)) :
    hW w a t H j = (((if 0 < halfExp w a t j then 1 else -1 : ℤ) * Wz : ℤ) : ℚ) := by
  unfold hW
  rw [hU_eq w a t H X hXc j hj hH, ← hVd, hbq, hV]
  have hb0 : (b : ℚ) ≠ 0 := by rw [hbk]; positivity
  by_cases p : 0 < halfExp w a t j
  · rw [Int.sign_eq_one_of_pos p]
    simp only [p, ↓reduceIte]
    push_cast
    field_simp
  · have : halfExp w a t j < 0 := by omega
    rw [Int.sign_eq_neg_one_of_neg this]
    simp only [p, ↓reduceIte]
    push_cast
    field_simp

theorem claim : statement := by
  intro t a w ht hlen hpos hsum _ hint H hH hhH
  have hw : Collatz.L1069.Hyp w a t := ⟨ht, hlen, hpos, hsum⟩
  choose X hXpos hXc using hint
  let M : Model t a H :=
    { X := X
      e := fun i => letter w i
      h := fun i => halfExp w a t i
      pos := hXpos
      step := fun i => by
        have h := hw.cx_step' i
        rw [hXc, hXc] at h
        exact_mod_cast h
      per := fun i => by
        have h := hw.cx_period i
        rw [show i + 2 * t = i + t + t by ring, hXc, hXc] at h
        exact_mod_cast h
      e_pos := fun i => letter_pos hw i
      h_abs := fun i => by
        have h := hhH i
        rcases abs_choice (halfExp w a t i) with h₁ | h₁ <;> simp only [h₁] at h <;> omega
      h_add := fun i => hw.halfExp_add i
      h_succ := fun i => Collatz.L1069.Hyp.halfExp_succ (w := w) (a := a) (t := t) i
      e_sum := fun i => by
        have h : (halfSum w t i : ℤ) = ∑ j ∈ Finset.range t, (letter w (i + j) : ℤ) := by
          unfold halfSum
          rw [sum_seg_eq]
          push_cast
          rfl
        show _ = halfExp w a t i + a
        unfold halfExp
        rw [← h]
        ring }
  obtain ⟨c, hcd⟩ : 3 ^ padicValNat 3 (2 ^ H - 1) ∣ 2 ^ H - 1 := pow_padicValNat_dvd
  have hbc : (3 : ℤ) ^ padicValNat 3 (2 ^ H - 1) * c = 2 ^ H - 1 := by
    have h₁ : 1 ≤ 2 ^ H := Nat.one_le_two_pow
    have h₂ := congrArg (Nat.cast : ℕ → ℤ) hcd
    push_cast [Nat.cast_sub h₁] at h₂
    linarith
  have hcop : IsCoprime (3 : ℤ) (2 ^ a + 3 ^ t) :=
    (Collatz.L1069.isCoprime_cycM_three a ht).symm
  obtain ⟨Wz, hVW, i, hi1, hi2, hi3⟩ := M.main hH (padicValNat 3 (2 ^ H - 1))
    ((3 : ℤ) ^ padicValNat 3 (2 ^ H - 1)) (c : ℤ) rfl hbc hcop
  have hbq : hb H = (((3 : ℤ) ^ padicValNat 3 (2 ^ H - 1) : ℤ) : ℚ) := by
    unfold hb; push_cast; rfl
  have hcq : hc H = (c : ℚ) := by
    have h₁ : ((3 : ℚ) ^ padicValNat 3 (2 ^ H - 1)) * c = 2 ^ H - 1 := by exact_mod_cast hbc
    have h₂ : hb H ≠ 0 := by unfold hb; positivity
    unfold hc
    rw [div_eq_iff h₂]
    unfold hb
    linarith
  have hWi : ∀ j, hW w a t H j = ((M.sg j * Wz j : ℤ) : ℚ) := fun j =>
    hW_eq w a t H X hXc j (M.h_abs j) hH (padicValNat 3 (2 ^ H - 1)) _ rfl hbq (M.V j) (Wz j)
      (hVW j) rfl
  refine ⟨i, ?_, ?_, ?_⟩
  · have h₁ := M.h_abs i
    have h₂ := M.h_abs (i + 1)
    simp only [Model.sg] at hi1
    split_ifs at hi1 <;> show M.h (i + 1) = -M.h i <;> omega
  · rw [hWi]; exact_mod_cast hi2
  · rw [hWi, hcq]; exact_mod_cast hi3

end Collatz.L1084
