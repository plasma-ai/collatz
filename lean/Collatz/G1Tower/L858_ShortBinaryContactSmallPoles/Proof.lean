/-
Collatz/G1Tower/L858_ShortBinaryContactSmallPoles/Proof.lean -- proof of
claim L858.

Wiki claim: wiki/theory/g1_tower/L858_short_binary_contact_small_poles (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The sequence: `b` is positive and at least doubles (`b_pos`,
  `two_mul_b_le`, `pow_le_b`) and satisfies the convolution identity
  `b_(d+1) = ∑_l 2^(l+1) b_(d-2l)` (`b_conv`), the coefficient form of the
  reciprocal identity of the prose proof. Pairing the alternating sum gives
  `u = ∑_i (b_(2i+2) - b_(2i+1))` (`u_eq`), hence `u ≥ 2^(h-3) > 0`
  (`u_ge`, `u_pos`) and `∑_(k≤h-2) (-1)^k b_k = 1 + u` (`altsum_eq`).
* Identity (2): expanding `A Q` along the sparse factor `A` (`coeff_AQ`) and
  reindexing by `l = m - i` puts the coefficient at `2h - 1 - d` in the form
  `(-1)^d 2^(3m+1-d) (b_d - ∑_l 2^(l+1) b_(d-1-2l))` (`coeff_AQ_top`), so the
  numerator `R = A Q - T z^(2h-1)` has no coefficient above degree `h`
  (`coeff_R_high`).
* Normalization: `A(1/2) = 2^(-m-1)` and `Q(1/2) = 1/2` (`eval_A_half`,
  `eval_Q_half`) give `R(1/2) = 0` as the integer identity
  `∑_k 2^(h-k) R_k = 0` (`R_weighted`). The explicit integral quotient `Pw`,
  with coefficients `p_n = ∑_(k≤n) 2^(n-k) R_k`, satisfies
  `(1 - 2z) Pw = R` (`Pw_mul`) and has degree at most `h - 1` (`degree_Pw`).
* Coprimality: a common divisor divides `T z^(2h-1)` by (3); its constant term
  divides `Q(0) = 1`, so trailing and full degrees force it to be a unit
  constant (`Pw_relPrime`).
* Taylor coefficients: over `ℚ⟦z⟧`, identity (4) reads
  `P/Q = G A - T z^(2h-1) G Q⁻¹` with `G = 1/(1-2z)` (`series_eq`); the
  staircase `G A` has the closed form `fcl` (`f_eq`), and the first two
  coefficients of `G Q⁻¹` are `1` and `2 - u` (`psi_coeff`), giving
  `c_(2h-1) = T` and `c_(2h) = (2 + u) T` (`taylor_top`, `taylor_next`). The
  letters of the bit word (`bitWord_getD`) match the ratios
  (`taylor_ratio`).
* The pole: `x ↦ Q(-x)` is `1 - u x - ∑ 2^(j-1) b_(h-j) x^j`
  (`eval_neg_Q`), strictly decreasing on `[0, ∞)`, positive at `0` and
  negative at `1/u`; the intermediate value theorem gives the unique zero
  `r < 1/u ≤ 2^(3-h)`, and `r < 1/4` from `2^(3-h) ≤ 1/8` for `h ≥ 6` and
  from `Q(-1/4) < 0` at `h = 4` (`neg_root`).
* The product: over `ℂ`, `Q(0) = (-1)^h lc(Q) ∏ ζ` with `lc(Q) = -2^(h-1)`,
  so `∏ |ζ| = 2^(-(h-1))` (`roots_norm_prod`) and the real `h`-th root is
  `2^(-1+1/h)` (`geometric_mean`).
* `claim` assembles these clauses with `P = Pw m`.
-/
import Collatz.G1Tower.L858_ShortBinaryContactSmallPoles.Statement

namespace Collatz.L858

open Polynomial

/-! The sequence `b` and the integer `u` -/

theorem b_succ_succ_succ (j : ℕ) : b (j + 3) = 2 * b (j + 2) + 2 * b (j + 1) := rfl

theorem b_pos_and (j : ℕ) : 0 < b j ∧ 2 * b j ≤ b (j + 1) := by
  induction j using Nat.strong_induction_on with
  | _ j ih =>
    match j, ih with
    | 0, _ => exact ⟨by decide, by decide⟩
    | 1, _ => exact ⟨by decide, by decide⟩
    | j + 2, ih =>
      have h1 := ih (j + 1) (by omega)
      have h0 := ih j (by omega)
      rw [b_succ_succ_succ]
      constructor <;> nlinarith [h1.1, h0.1, h1.2]

theorem b_pos (j : ℕ) : 0 < b j := (b_pos_and j).1

theorem two_mul_b_le (j : ℕ) : 2 * b j ≤ b (j + 1) := (b_pos_and j).2

theorem pow_le_b (j : ℕ) : (2 : ℤ) ^ j ≤ b j := by
  induction j with
  | zero => decide
  | succ j ih => rw [pow_succ]; linarith [two_mul_b_le j]

theorem b_conv : ∀ d : ℕ,
    b (d + 1) = ∑ l ∈ Finset.range (d / 2 + 1), 2 ^ (l + 1) * b (d - 2 * l)
  | 0 => by decide
  | 1 => by decide
  | d + 2 => by
    rw [show (d + 2) / 2 + 1 = (d / 2 + 1) + 1 by omega, Finset.sum_range_succ']
    have hs : ∑ l ∈ Finset.range (d / 2 + 1), (2 : ℤ) ^ (l + 1 + 1) * b (d + 2 - 2 * (l + 1)) =
        2 * b (d + 1) := by
      rw [b_conv d, Finset.mul_sum]
      refine Finset.sum_congr rfl fun l _ => ?_
      rw [show d + 2 - 2 * (l + 1) = d - 2 * l by omega]
      ring
    rw [hs, show d + 2 + 1 = (d + 0) + 3 by omega, b_succ_succ_succ]
    simp only [Nat.sub_zero, Nat.mul_zero, zero_add, pow_one]
    ring

/-- The pair form of the alternating sum. -/
theorem altsum_Icc (n : ℕ) :
    ∑ j ∈ Finset.Icc 1 (2 * n), (-1 : ℤ) ^ j * b j =
      ∑ i ∈ Finset.range n, (b (2 * i + 2) - b (2 * i + 1)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show 2 * (n + 1) = (2 * n + 1) + 1 by ring, Finset.sum_Icc_succ_top (by omega),
      Finset.sum_Icc_succ_top (by omega), ih, Finset.sum_range_succ]
    rw [show 2 * n + 1 + 1 = 2 * (n + 1) by ring, pow_succ, pow_mul, pow_mul]
    simp
    ring_nf

theorem altsum_range (n : ℕ) :
    ∑ k ∈ Finset.range (2 * n + 1), (-1 : ℤ) ^ k * b k =
      1 + ∑ i ∈ Finset.range n, (b (2 * i + 2) - b (2 * i + 1)) := by
  induction n with
  | zero => simp [b]
  | succ n ih =>
    rw [show 2 * (n + 1) + 1 = (2 * n + 1) + 1 + 1 by ring, Finset.sum_range_succ,
      Finset.sum_range_succ, ih, Finset.sum_range_succ]
    rw [show 2 * n + 1 + 1 = 2 * (n + 1) by ring, pow_succ, pow_mul, pow_mul]
    simp
    ring_nf

theorem u_eq (m : ℕ) : u m = ∑ i ∈ Finset.range m, (b (2 * i + 2) - b (2 * i + 1)) := by
  rw [u, show h m - 2 = 2 * m by simp [h], altsum_Icc]

theorem u_nonneg (m : ℕ) : 0 ≤ u m := by
  rw [u_eq]
  refine Finset.sum_nonneg fun i _ => ?_
  have := two_mul_b_le (2 * i + 1)
  have := b_pos (2 * i + 1)
  linarith

theorem u_ge (m : ℕ) (hm : 1 ≤ m) : (2 : ℤ) ^ (2 * m - 1) ≤ u m := by
  obtain ⟨n, rfl⟩ : ∃ n, m = n + 1 := ⟨m - 1, by omega⟩
  rw [u_eq, Finset.sum_range_succ]
  have h1 : 0 ≤ ∑ i ∈ Finset.range n, (b (2 * i + 2) - b (2 * i + 1)) := by
    refine Finset.sum_nonneg fun i _ => ?_
    have := two_mul_b_le (2 * i + 1)
    have := b_pos (2 * i + 1)
    linarith
  have h2 := two_mul_b_le (2 * n + 1)
  have h3 := pow_le_b (2 * n + 1)
  rw [show 2 * (n + 1) - 1 = 2 * n + 1 by omega]
  linarith

theorem u_pos (m : ℕ) (hm : 1 ≤ m) : 0 < u m := by
  have := u_ge m hm
  have : (0 : ℤ) < 2 ^ (2 * m - 1) := by positivity
  linarith

/-- The alternating sum through `h - 2` is `1 + u`. -/
theorem altsum_eq (m : ℕ) :
    ∑ k ∈ Finset.range (2 * m + 1), (-1 : ℤ) ^ k * b k = 1 + u m := by
  rw [altsum_range, u_eq]

theorem neg_one_pow_congr {a c : ℕ} (hac : a % 2 = c % 2) : (-1 : ℤ) ^ a = (-1) ^ c := by
  rw [neg_one_pow_eq_pow_mod_two, hac, ← neg_one_pow_eq_pow_mod_two]

/-! Coefficients of `A` and `Q` -/

theorem coeff_Q (m n : ℕ) :
    (Q m).coeff n =
      if n = 0 then 1 else if n = 1 then u m else
        if n ≤ h m then (-1) ^ (n + 1) * 2 ^ (n - 1) * b (h m - n) else 0 := by
  simp only [Q, coeff_add, coeff_one, coeff_C_mul, coeff_X, finsetSum_coeff, coeff_X_pow,
    mul_ite, mul_one, mul_zero, Finset.sum_ite_eq, Finset.mem_Icc]
  rcases Nat.lt_or_ge n 2 with hn | hn
  · interval_cases n <;> simp
  · simp [show n ≠ 0 by omega, show 1 ≠ n by omega, show n ≠ 1 by omega, hn]

theorem coeff_Q_gt (m n : ℕ) (hn : h m < n) : (Q m).coeff n = 0 := by
  rw [coeff_Q]
  simp only [h] at hn ⊢
  simp [show n ≠ 0 by omega, show n ≠ 1 by omega, show ¬ n ≤ 2 * m + 2 by omega]

/-- The reversed low coefficients of `Q`. -/
theorem coeff_Q_rev (m k : ℕ) (hk : k ≤ 2 * m) :
    (Q m).coeff (2 * m + 2 - k) = -((-1) ^ k * 2 ^ (2 * m + 1 - k) * b k) := by
  rw [coeff_Q]
  simp only [h, show 2 * m + 2 - k ≠ 0 by omega, show 2 * m + 2 - k ≠ 1 by omega,
    show 2 * m + 2 - k ≤ 2 * m + 2 by omega, ite_false, ite_true]
  rw [show 2 * m + 2 - (2 * m + 2 - k) = k by omega, show 2 * m + 2 - k - 1 = 2 * m + 1 - k by omega,
    neg_one_pow_congr (show (2 * m + 2 - k + 1) % 2 = (k + 1) % 2 by omega), pow_succ]
  ring

theorem coeff_Q_zero (m : ℕ) : (Q m).coeff 0 = 1 := by
  rw [coeff_Q]; simp

theorem coeff_Q_one (m : ℕ) : (Q m).coeff 1 = u m := by
  rw [coeff_Q]; simp

theorem coeff_Q_top (m : ℕ) : (Q m).coeff (2 * m + 2) = -2 ^ (2 * m + 1) := by
  have := coeff_Q_rev m 0 (by omega)
  rw [Nat.sub_zero, Nat.sub_zero, pow_zero, one_mul, show b 0 = 1 from rfl, mul_one] at this
  exact this

theorem coeff_A (m n : ℕ) :
    (A m).coeff n =
      if n = 0 then 1 else if n = 2 * m + 1 then -2 ^ m else
        if n % 2 = 0 ∧ n ≤ 2 * m then -2 ^ (n / 2) else 0 := by
  simp only [A, coeff_sub, coeff_one, finsetSum_coeff, coeff_C_mul_X_pow]
  have hs : ∑ i ∈ Finset.Icc 1 m, (if n = 2 * i then (2 : ℤ) ^ i else 0) =
      if n % 2 = 0 ∧ 2 ≤ n ∧ n ≤ 2 * m then 2 ^ (n / 2) else 0 := by
    split_ifs with hc
    · rw [Finset.sum_eq_single_of_mem (n / 2) (by simp only [Finset.mem_Icc]; omega)]
      · exact if_pos (by omega)
      · intro i _ hi
        simp only [ite_eq_right_iff]
        intro e; omega
    · refine Finset.sum_eq_zero fun i hi => ?_
      simp only [Finset.mem_Icc] at hi
      simp only [ite_eq_right_iff]
      intro e; omega
  rw [hs]
  by_cases h0 : n = 0
  · subst h0; simp
  by_cases h1 : n = 2 * m + 1
  · subst h1; simp
  by_cases hc : n % 2 = 0 ∧ n ≤ 2 * m
  · simp [h0, h1, hc, show 2 ≤ n by omega]
  · have : ¬ (n % 2 = 0 ∧ 2 ≤ n ∧ n ≤ 2 * m) := by omega
    simp [h0, h1, hc, this]

/-- The coefficients of `A Q`, expanded along the sparse factor `A`. -/
theorem coeff_AQ (m k : ℕ) :
    (A m * Q m).coeff k =
      (Q m).coeff k -
        ∑ i ∈ Finset.Icc 1 m, 2 ^ i * (if 2 * i ≤ k then (Q m).coeff (k - 2 * i) else 0) -
        2 ^ m * (if 2 * m + 1 ≤ k then (Q m).coeff (k - (2 * m + 1)) else 0) := by
  have e : A m * Q m = Q m - ∑ i ∈ Finset.Icc 1 m, C ((2 : ℤ) ^ i) * (X ^ (2 * i) * Q m) -
      C ((2 : ℤ) ^ m) * (X ^ (2 * m + 1) * Q m) := by
    simp only [A, sub_mul, one_mul, Finset.sum_mul, mul_assoc]
  rw [e, coeff_sub, coeff_sub, finsetSum_coeff, coeff_C_mul, coeff_X_pow_mul']
  congr 2
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [coeff_C_mul, coeff_X_pow_mul']

/-- The top coefficients of `A Q`: for `d ≤ 2m`, the coefficient at
`2h - 1 - d` is `(-1)^d 2^(3m+1-d) (b_d - ∑_l 2^(l+1) b_(d-1-2l))`. -/
theorem coeff_AQ_top (m d : ℕ) (hd : d ≤ 2 * m) :
    (A m * Q m).coeff (4 * m + 3 - d) =
      (-1) ^ d * 2 ^ (3 * m + 1 - d) *
        (b d - ∑ l ∈ Finset.range ((d + 1) / 2), 2 ^ (l + 1) * b (d - 1 - 2 * l)) := by
  rw [coeff_AQ, coeff_Q_gt m _ (by simp only [h]; omega)]
  rw [if_pos (by omega), show 4 * m + 3 - d - (2 * m + 1) = 2 * m + 2 - d by omega,
    coeff_Q_rev m d hd]
  -- reindex the middle sum by `l = m - i`
  have hsum : ∑ i ∈ Finset.Icc 1 m, (2 : ℤ) ^ i *
      (if 2 * i ≤ 4 * m + 3 - d then (Q m).coeff (4 * m + 3 - d - 2 * i) else 0) =
      ∑ l ∈ Finset.range m, (if 2 * l + 1 ≤ d then
        (-1) ^ d * 2 ^ (3 * m + 1 - d) * (2 ^ (l + 1) * b (d - 1 - 2 * l)) else 0) := by
    refine Finset.sum_nbij' (fun i => m - i) (fun l => m - l) ?_ ?_ ?_ ?_ ?_
    · intro i hi; simp only [Finset.mem_Icc, Finset.mem_range] at hi ⊢; omega
    · intro l hl; simp only [Finset.mem_Icc, Finset.mem_range] at hl ⊢; omega
    · intro i hi; simp only [Finset.mem_Icc] at hi; omega
    · intro l hl; simp only [Finset.mem_range] at hl; omega
    · intro i hi
      simp only [Finset.mem_Icc] at hi
      rw [if_pos (by omega)]
      by_cases hc : 2 * (m - i) + 1 ≤ d
      · rw [if_pos hc, show 4 * m + 3 - d - 2 * i = 2 * m + 2 - (d - 1 - 2 * (m - i)) by omega,
          coeff_Q_rev m _ (by omega),
          neg_one_pow_congr (show (d - 1 - 2 * (m - i)) % 2 = (d + 1) % 2 by omega), pow_succ]
        have e1 : (2 : ℤ) ^ i * 2 ^ (2 * m + 1 - (d - 1 - 2 * (m - i))) =
            2 ^ (3 * m + 1 - d) * 2 ^ (m - i + 1) := by
          rw [← pow_add, ← pow_add]; congr 1; omega
        linear_combination (-(-1 : ℤ) ^ d * (-1) * b (d - 1 - 2 * (m - i))) * e1
      · rw [if_neg hc, coeff_Q_gt m _ (by simp only [h]; omega), mul_zero]
  rw [hsum, ← Finset.sum_filter]
  have hfil : (Finset.range m).filter (fun l => 2 * l + 1 ≤ d) = Finset.range ((d + 1) / 2) := by
    ext l; simp only [Finset.mem_filter, Finset.mem_range]; omega
  rw [hfil, ← Finset.mul_sum]
  have e2 : (2 : ℤ) ^ m * 2 ^ (2 * m + 1 - d) = 2 ^ (3 * m + 1 - d) := by
    rw [← pow_add]; congr 1; omega
  linear_combination (-1 : ℤ) ^ d * b d * e2

/-! The numerator `A Q - T z^(2h-1)` and the exact quotient -/

/-- The numerator `R = A Q - T z^(2h-1)`, with `2h - 1 = 4m + 3`. -/
noncomputable def R (m : ℕ) : ℤ[X] := A m * Q m - C (T m) * X ^ (4 * m + 3)

/-- Identity (2) of the prose proof: `R` has no coefficient above degree `h`. -/
theorem coeff_R_high (m k : ℕ) (hk : 2 * m + 3 ≤ k) : (R m).coeff k = 0 := by
  rw [R, coeff_sub, coeff_C_mul_X_pow]
  rcases lt_trichotomy k (4 * m + 3) with hlt | heq | hgt
  · obtain ⟨e, he⟩ : ∃ e, 4 * m + 3 - k = e + 1 := ⟨4 * m + 2 - k, by omega⟩
    have hkd : k = 4 * m + 3 - (e + 1) := by omega
    rw [if_neg (by omega), hkd, coeff_AQ_top m (e + 1) (by omega),
      show (e + 1 + 1) / 2 = e / 2 + 1 by omega]
    simp only [Nat.add_sub_cancel]
    rw [← b_conv e]
    ring
  · subst heq
    rw [if_pos rfl]
    have := coeff_AQ_top m 0 (by omega)
    rw [Nat.sub_zero] at this
    rw [this]
    simp [T, b]
  · rw [if_neg (by omega), coeff_AQ, coeff_Q_gt m _ (by simp only [h]; omega),
      coeff_Q_gt m _ (by simp only [h]; omega)]
    have : ∑ i ∈ Finset.Icc 1 m, (2 : ℤ) ^ i *
        (if 2 * i ≤ k then (Q m).coeff (k - 2 * i) else 0) = 0 := by
      refine Finset.sum_eq_zero fun i hi => ?_
      simp only [Finset.mem_Icc] at hi
      rw [if_pos (by omega), coeff_Q_gt m _ (by simp only [h]; omega), mul_zero]
    rw [this]
    simp

theorem natDegree_R_le (m : ℕ) : (R m).natDegree ≤ 2 * m + 2 :=
  natDegree_le_iff_coeff_eq_zero.mpr fun k hk => coeff_R_high m k (by omega)

theorem eval_map_A {S : Type*} [CommRing S] (m : ℕ) (x : S) :
    ((A m).map (Int.castRingHom S)).eval x =
      1 - ∑ i ∈ Finset.Icc 1 m, (2 : S) ^ i * x ^ (2 * i) - (2 : S) ^ m * x ^ (2 * m + 1) := by
  simp [A, Polynomial.map_sum, eval_finsetSum]

theorem eval_map_Q {S : Type*} [CommRing S] (m : ℕ) (x : S) :
    ((Q m).map (Int.castRingHom S)).eval x =
      1 + (u m : S) * x +
        ∑ j ∈ Finset.Icc 2 (h m), (((-1) ^ (j + 1) * 2 ^ (j - 1) * b (h m - j) : ℤ) : S) * x ^ j := by
  simp [Q, Polynomial.map_sum, eval_finsetSum]

theorem geom_half (n : ℕ) :
    ∑ i ∈ Finset.Icc 1 n, (2 : ℚ) ^ i * (1 / 2) ^ (2 * i) = 1 - (1 / 2) ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_Icc_succ_top (by omega), ih, pow_mul, ← mul_pow]
    norm_num
    ring

theorem eval_A_half (m : ℕ) : ((A m).map (Int.castRingHom ℚ)).eval (1 / 2) = (1 / 2) ^ (m + 1) := by
  rw [eval_map_A, geom_half]
  have : (2 : ℚ) ^ m * (1 / 2) ^ (2 * m + 1) = (1 / 2) ^ (m + 1) := by
    rw [show 2 * m + 1 = m + (m + 1) by ring, pow_add, ← mul_assoc, ← mul_pow]
    norm_num
  rw [this]
  ring

/-- The reflection `j ↦ h - j` of the alternating sum. -/
theorem altsum_refl (m : ℕ) :
    ∑ j ∈ Finset.Icc 2 (h m), (-1 : ℤ) ^ j * b (h m - j) =
      ∑ k ∈ Finset.range (2 * m + 1), (-1 : ℤ) ^ k * b k := by
  refine Finset.sum_nbij' (fun j => h m - j) (fun k => h m - k) ?_ ?_ ?_ ?_ ?_
  · intro j hj; simp only [h, Finset.mem_Icc, Finset.mem_range] at hj ⊢; omega
  · intro k hk; simp only [h, Finset.mem_Icc, Finset.mem_range] at hk ⊢; omega
  · intro j hj; simp only [h, Finset.mem_Icc] at hj ⊢; omega
  · intro k hk; simp only [h, Finset.mem_range] at hk ⊢; omega
  · intro j hj
    simp only [h, Finset.mem_Icc] at hj ⊢
    rw [neg_one_pow_congr (show j % 2 = (2 * m + 2 - j) % 2 by omega)]

theorem eval_Q_half (m : ℕ) : ((Q m).map (Int.castRingHom ℚ)).eval (1 / 2) = 1 / 2 := by
  rw [eval_map_Q]
  have hsum : ∑ j ∈ Finset.Icc 2 (h m),
      (((-1) ^ (j + 1) * 2 ^ (j - 1) * b (h m - j) : ℤ) : ℚ) * (1 / 2) ^ j =
        -(1 / 2) * ((1 + u m : ℤ) : ℚ) := by
    rw [← altsum_eq, ← altsum_refl, Int.cast_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j hj => ?_
    simp only [Finset.mem_Icc] at hj
    obtain ⟨t, rfl⟩ : ∃ t, j = t + 1 := ⟨j - 1, by omega⟩
    have h2 : (2 : ℚ) ^ t * (1 / 2) ^ t = 1 := by rw [← mul_pow]; norm_num
    push_cast
    rw [pow_succ (1 / 2 : ℚ) t]
    linear_combination ((-1 : ℚ) ^ t * (b (h m - (t + 1)) : ℚ) / 2) * h2
  rw [hsum]
  push_cast
  ring

/-- `R(1/2) = 0`, as the weighted coefficient sum `∑_k 2^(h-k) R_k = 0`. -/
theorem R_weighted (m : ℕ) :
    ∑ k ∈ Finset.range (2 * m + 3), 2 ^ (2 * m + 2 - k) * (R m).coeff k = 0 := by
  have hev : ((R m).map (Int.castRingHom ℚ)).eval (1 / 2) = 0 := by
    have : ((R m).map (Int.castRingHom ℚ)).eval (1 / 2) =
        ((A m).map (Int.castRingHom ℚ)).eval (1 / 2) * ((Q m).map (Int.castRingHom ℚ)).eval (1 / 2) -
          (T m : ℚ) * (1 / 2) ^ (4 * m + 3) := by
      simp [R]
    rw [this, eval_A_half, eval_Q_half, T]
    push_cast
    have key : (2 : ℚ) ^ (3 * m + 1) * (1 / 2) ^ (4 * m + 3) = (1 / 2) ^ (m + 2) := by
      rw [show 4 * m + 3 = (3 * m + 1) + (m + 2) by ring, pow_add (1 / 2 : ℚ), ← mul_assoc,
        ← mul_pow]
      norm_num
    rw [key]
    ring
  have hdeg : ((R m).map (Int.castRingHom ℚ)).natDegree < 2 * m + 3 :=
    lt_of_le_of_lt (natDegree_map_le) (by have := natDegree_R_le m; omega)
  rw [eval_eq_sum_range' hdeg] at hev
  have : ((∑ k ∈ Finset.range (2 * m + 3), 2 ^ (2 * m + 2 - k) * (R m).coeff k : ℤ) : ℚ) =
      2 ^ (2 * m + 2) * ∑ k ∈ Finset.range (2 * m + 3),
        ((R m).map (Int.castRingHom ℚ)).coeff k * (1 / 2) ^ k := by
    push_cast
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k hk => ?_
    simp only [Finset.mem_range] at hk
    rw [coeff_map, eq_intCast]
    have e : (2 : ℚ) ^ (2 * m + 2) = 2 ^ (2 * m + 2 - k) * 2 ^ k := by
      rw [← pow_add]; congr 1; omega
    have h2 : (2 : ℚ) ^ k * (1 / 2) ^ k = 1 := by rw [← mul_pow]; norm_num
    rw [e]
    linear_combination (-(2 : ℚ) ^ (2 * m + 2 - k) * ((R m).coeff k : ℚ)) * h2
  rw [hev, mul_zero] at this
  exact_mod_cast this

/-- The coefficients of the quotient `P = R / (1 - 2z)`: `p_n = ∑_{k≤n} 2^(n-k) R_k`. -/
noncomputable def pc (m n : ℕ) : ℤ := ∑ k ∈ Finset.range (n + 1), 2 ^ (n - k) * (R m).coeff k

theorem pc_succ (m n : ℕ) : pc m (n + 1) = 2 * pc m n + (R m).coeff (n + 1) := by
  rw [pc, Finset.sum_range_succ, Nat.sub_self, pow_zero, one_mul, pc, Finset.mul_sum]
  congr 1
  refine Finset.sum_congr rfl fun k hk => ?_
  simp only [Finset.mem_range] at hk
  rw [show n + 1 - k = (n - k) + 1 by omega, pow_succ]
  ring

/-- The exact quotient `P_h`, of degree at most `h - 1`. -/
noncomputable def Pw (m : ℕ) : ℤ[X] := ∑ n ∈ Finset.range (2 * m + 2), C (pc m n) * X ^ n

theorem coeff_Pw (m n : ℕ) : (Pw m).coeff n = if n < 2 * m + 2 then pc m n else 0 := by
  simp only [Pw, finsetSum_coeff, coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp

theorem Pw_mul (m : ℕ) : (1 - 2 * X) * Pw m = R m := by
  have e : (1 - 2 * X : ℤ[X]) * Pw m = Pw m - C 2 * (X * Pw m) := by
    simp only [map_ofNat]; ring
  rw [e]
  ext n
  rw [coeff_sub, coeff_C_mul]
  rcases n with _ | n
  · rw [coeff_X_mul_zero, coeff_Pw, if_pos (by omega)]
    simp [pc]
  · rw [coeff_X_mul, coeff_Pw, coeff_Pw]
    rcases lt_trichotomy (n + 1) (2 * m + 2) with hlt | heq | hgt
    · rw [if_pos hlt, if_pos (by omega), pc_succ]; ring
    · rw [if_neg (by omega), if_pos (by omega)]
      have hw := R_weighted m
      have hs := pc_succ m n
      rw [heq] at hs
      have h0 : pc m (2 * m + 2) = 0 := hw
      rw [heq]
      linarith
    · rw [if_neg (by omega), if_neg (by omega), coeff_R_high m _ (by omega)]
      ring

/-! Degrees, constant terms and coprimality -/

theorem T_ne_zero (m : ℕ) : T m ≠ 0 := by
  rw [T]; positivity

theorem degree_Pw (m : ℕ) : (Pw m).degree ≤ ((h m - 1 : ℕ) : WithBot ℕ) := by
  refine degree_le_of_natDegree_le (natDegree_le_iff_coeff_eq_zero.mpr fun k hk => ?_)
  rw [coeff_Pw, if_neg (by simp only [h] at hk; omega)]

theorem natDegree_Q (m : ℕ) : (Q m).natDegree = h m := by
  refine natDegree_eq_of_le_of_coeff_ne_zero
    (natDegree_le_iff_coeff_eq_zero.mpr fun k hk => coeff_Q_gt m k hk) ?_
  rw [h, coeff_Q_top]
  exact neg_ne_zero.mpr (pow_ne_zero _ two_ne_zero)

theorem degree_Q (m : ℕ) : (Q m).degree = (h m : WithBot ℕ) := by
  refine degree_eq_of_le_of_coeff_ne_zero
    (degree_le_of_natDegree_le (natDegree_Q m).le) ?_
  rw [h, coeff_Q_top]
  exact neg_ne_zero.mpr (pow_ne_zero _ two_ne_zero)

theorem coeff_Pw_zero (m : ℕ) : (Pw m).coeff 0 = 1 := by
  rw [coeff_Pw, if_pos (by omega)]
  simp only [pc, zero_add, Finset.sum_range_one, Nat.sub_zero, pow_zero, one_mul]
  rw [R, coeff_sub, mul_coeff_zero, coeff_Q_zero, coeff_C_mul_X_pow, if_neg (by omega), coeff_A]
  simp

theorem Pw_relPrime (m : ℕ) : IsRelPrime (Pw m) (Q m) := by
  intro d hdP hdQ
  have hkey : C (T m) * X ^ (4 * m + 3) = A m * Q m - (1 - 2 * X) * Pw m := by
    rw [Pw_mul, R]; ring
  have hdT : d ∣ C (T m) * X ^ (4 * m + 3) := by
    rw [hkey]
    exact dvd_sub (dvd_mul_of_dvd_right hdQ _) (dvd_mul_of_dvd_right hdP _)
  obtain ⟨q, hq⟩ := hdQ
  obtain ⟨e, he⟩ := hdT
  have h0 : d.coeff 0 * q.coeff 0 = 1 := by rw [← mul_coeff_zero, ← hq, coeff_Q_zero]
  have hd0 : d ≠ 0 := by rintro rfl; simp at h0
  have hCT : C (T m) * X ^ (4 * m + 3) ≠ 0 :=
    mul_ne_zero (C_ne_zero.mpr (T_ne_zero m)) (pow_ne_zero _ X_ne_zero)
  have he0 : e ≠ 0 := by rintro rfl; rw [mul_zero] at he; exact hCT he
  have htd : d.natTrailingDegree = 0 :=
    natTrailingDegree_eq_zero.mpr (Or.inr fun hc => by rw [hc, zero_mul] at h0; exact zero_ne_one h0)
  have htr : (d * e).natTrailingDegree = 4 * m + 3 := by
    rw [← he, natTrailingDegree_mul_X_pow (C_ne_zero.mpr (T_ne_zero m)), natTrailingDegree_C,
      zero_add]
  rw [natTrailingDegree_mul hd0 he0, htd, zero_add] at htr
  have hdeg : (d * e).natDegree = 4 * m + 3 := by
    rw [← he, natDegree_C_mul_X_pow _ _ (T_ne_zero m)]
  rw [natDegree_mul hd0 he0] at hdeg
  have := natTrailingDegree_le_natDegree e
  have hdd : d.natDegree = 0 := by omega
  rw [eq_C_of_natDegree_eq_zero hdd]
  exact isUnit_C.mpr ⟨⟨d.coeff 0, q.coeff 0, h0, by rw [mul_comm]; exact h0⟩, rfl⟩

/-! The Taylor expansion of `P/Q` -/

/-- Integer polynomials as rational power series. -/
noncomputable def ps : ℤ[X] →+* PowerSeries ℚ :=
  Polynomial.coeToPowerSeries.ringHom.comp (Polynomial.mapRingHom (Int.castRingHom ℚ))

theorem ps_apply (f : ℤ[X]) : ps f = ((f.map (Int.castRingHom ℚ) : ℚ[X]) : PowerSeries ℚ) := rfl

theorem coeff_ps (f : ℤ[X]) (n : ℕ) : PowerSeries.coeff n (ps f) = (f.coeff n : ℚ) := by
  rw [ps_apply, Polynomial.coeff_coe, coeff_map, eq_intCast]

theorem ps_X : ps X = PowerSeries.X := by
  rw [ps_apply, Polynomial.map_X, Polynomial.coe_X]

theorem ps_C (c : ℤ) : ps (C c) = PowerSeries.C (c : ℚ) := by
  rw [ps_apply, Polynomial.map_C, Polynomial.coe_C, eq_intCast]

theorem taylorCoeff_eq (P Q : ℤ[X]) (n : ℕ) :
    taylorCoeff P Q n = PowerSeries.coeff n (ps P * (ps Q)⁻¹) := rfl

/-- The geometric series `1/(1-2z)`. -/
noncomputable def G : PowerSeries ℚ := PowerSeries.mk fun n => 2 ^ n

theorem coeff_succ_one_sub_two_X_mul (F : PowerSeries ℚ) (n : ℕ) :
    PowerSeries.coeff (n + 1) ((1 - 2 * PowerSeries.X) * F) =
      PowerSeries.coeff (n + 1) F - 2 * PowerSeries.coeff n F := by
  rw [sub_mul, one_mul, map_sub, mul_assoc,
    show (2 : PowerSeries ℚ) = PowerSeries.C 2 from (map_ofNat _ 2).symm,
    PowerSeries.coeff_C_mul, PowerSeries.coeff_succ_X_mul]

theorem coeff_zero_one_sub_two_X_mul (F : PowerSeries ℚ) :
    PowerSeries.coeff 0 ((1 - 2 * PowerSeries.X) * F) = PowerSeries.coeff 0 F := by
  rw [PowerSeries.coeff_zero_eq_constantCoeff_apply, PowerSeries.coeff_zero_eq_constantCoeff_apply,
    map_mul]
  simp

theorem G_mul : G * (1 - 2 * PowerSeries.X) = 1 := by
  ext n
  rw [mul_comm]
  rcases n with _ | n
  · rw [coeff_zero_one_sub_two_X_mul]; simp [G]
  · rw [coeff_succ_one_sub_two_X_mul]; simp [G, pow_succ]; ring

theorem ps_key (m : ℕ) :
    (1 - 2 * PowerSeries.X) * ps (Pw m) =
      ps (A m) * ps (Q m) - PowerSeries.C (T m : ℚ) * PowerSeries.X ^ (4 * m + 3) := by
  have := congrArg ps (Pw_mul m)
  rw [R] at this
  simp only [map_mul, map_sub, map_one, map_ofNat, map_pow, ps_X, ps_C] at this
  exact this

theorem constantCoeff_ps_Q (m : ℕ) : PowerSeries.constantCoeff (ps (Q m)) ≠ 0 := by
  rw [← PowerSeries.coeff_zero_eq_constantCoeff_apply, coeff_ps, coeff_Q_zero]
  norm_num

/-- Identity (4) of the prose proof: `P/Q = A/(1-2z) - T z^(2h-1) / ((1-2z) Q)`. -/
theorem series_eq (m : ℕ) :
    ps (Pw m) * (ps (Q m))⁻¹ =
      G * ps (A m) - PowerSeries.C (T m : ℚ) * PowerSeries.X ^ (4 * m + 3) * (G * (ps (Q m))⁻¹) := by
  have hQ : ps (Q m) * (ps (Q m))⁻¹ = 1 := PowerSeries.mul_inv_cancel _ (constantCoeff_ps_Q m)
  linear_combination (G * (ps (Q m))⁻¹) * ps_key m - (ps (Pw m) * (ps (Q m))⁻¹) * G_mul +
    (G * ps (A m)) * hQ

theorem f_zero (m : ℕ) : PowerSeries.coeff 0 (G * ps (A m)) = 1 := by
  have : (1 - 2 * PowerSeries.X) * (G * ps (A m)) = ps (A m) := by
    rw [← mul_assoc, mul_comm (1 - 2 * PowerSeries.X) G, G_mul, one_mul]
  have h0 := congrArg (PowerSeries.coeff 0) this
  rw [coeff_zero_one_sub_two_X_mul, coeff_ps, coeff_A] at h0
  rw [h0]; simp

theorem f_succ (m n : ℕ) :
    PowerSeries.coeff (n + 1) (G * ps (A m)) =
      2 * PowerSeries.coeff n (G * ps (A m)) + ((A m).coeff (n + 1) : ℚ) := by
  have : (1 - 2 * PowerSeries.X) * (G * ps (A m)) = ps (A m) := by
    rw [← mul_assoc, mul_comm (1 - 2 * PowerSeries.X) G, G_mul, one_mul]
  have h1 := congrArg (PowerSeries.coeff (n + 1)) this
  rw [coeff_succ_one_sub_two_X_mul, coeff_ps] at h1
  linarith

/-- The binary staircase `F_0 = A/(1-2z)`: `2^(n - n/2)` through `2m`, then
`2^(n-m-1)`. -/
def fcl (m n : ℕ) : ℚ := if n ≤ 2 * m then 2 ^ (n - n / 2) else 2 ^ (n - m - 1)

theorem f_eq (m n : ℕ) : PowerSeries.coeff n (G * ps (A m)) = fcl m n := by
  induction n with
  | zero => rw [f_zero]; simp [fcl]
  | succ n ih =>
    rw [f_succ, ih, coeff_A]
    unfold fcl
    by_cases h1 : n + 1 ≤ 2 * m
    · rw [if_pos (by omega : n ≤ 2 * m), if_pos h1, if_neg (by omega), if_neg (by omega)]
      rcases Nat.even_or_odd n with ⟨t, ht⟩ | ⟨t, ht⟩
      · rw [if_neg (by omega), show n + 1 - (n + 1) / 2 = (n - n / 2) + 1 by omega, pow_succ]
        push_cast; ring
      · rw [if_pos (by omega), show n + 1 - (n + 1) / 2 = t + 1 by omega,
          show n - n / 2 = t + 1 by omega, show (n + 1) / 2 = t + 1 by omega]
        push_cast; ring
    · by_cases h2 : n + 1 = 2 * m + 1
      · rw [if_pos (by omega : n ≤ 2 * m), if_neg h1, if_neg (by omega), if_pos h2,
          show n - n / 2 = m by omega, show n + 1 - m - 1 = m by omega]
        push_cast; ring
      · rw [if_neg (by omega : ¬ n ≤ 2 * m), if_neg h1, if_neg (by omega), if_neg h2,
          if_neg (by omega), show n + 1 - m - 1 = (n - m - 1) + 1 by omega, pow_succ]
        push_cast; ring

theorem psi_coeff (m : ℕ) :
    PowerSeries.coeff 0 (G * (ps (Q m))⁻¹) = 1 ∧
      PowerSeries.coeff 1 (G * (ps (Q m))⁻¹) = 2 - (u m : ℚ) := by
  have hψ : (G * (ps (Q m))⁻¹) * ps (Q m) = G := by
    rw [mul_assoc, PowerSeries.inv_mul_cancel _ (constantCoeff_ps_Q m), mul_one]
  generalize G * (ps (Q m))⁻¹ = ψ at hψ ⊢
  have h0 := congrArg (PowerSeries.coeff 0) hψ
  have h1 := congrArg (PowerSeries.coeff 1) hψ
  simp only [PowerSeries.coeff_mul, Finset.Nat.sum_antidiagonal_succ, Finset.Nat.antidiagonal_zero,
    Finset.sum_singleton, coeff_ps, coeff_Q_zero, G, PowerSeries.coeff_mk] at h0 h1
  norm_num at h0 h1
  rw [h0, coeff_Q_one] at h1
  exact ⟨by rw [PowerSeries.coeff_zero_eq_constantCoeff_apply]; exact h0, by linarith⟩

theorem taylor_eq (m n : ℕ) :
    taylorCoeff (Pw m) (Q m) n =
      fcl m n - (T m : ℚ) *
        (if 4 * m + 3 ≤ n then PowerSeries.coeff (n - (4 * m + 3)) (G * (ps (Q m))⁻¹) else 0) := by
  rw [taylorCoeff_eq, series_eq, map_sub, f_eq, mul_assoc, PowerSeries.coeff_C_mul,
    PowerSeries.coeff_X_pow_mul']

theorem taylor_low (m n : ℕ) (hn : n ≤ 4 * m + 2) : taylorCoeff (Pw m) (Q m) n = fcl m n := by
  rw [taylor_eq, if_neg (by omega)]; ring

theorem taylor_top (m : ℕ) : taylorCoeff (Pw m) (Q m) (4 * m + 3) = 2 ^ (3 * m + 1) := by
  rw [taylor_eq, if_pos le_rfl, Nat.sub_self, (psi_coeff m).1, fcl, if_neg (by omega), T,
    show 4 * m + 3 - m - 1 = (3 * m + 1) + 1 by omega, pow_succ]
  push_cast; ring

theorem taylor_next (m : ℕ) :
    taylorCoeff (Pw m) (Q m) (4 * m + 4) = 2 ^ (3 * m + 1) * (2 + (u m : ℚ)) := by
  rw [taylor_eq, if_pos (by omega), show 4 * m + 4 - (4 * m + 3) = 1 by omega, (psi_coeff m).2,
    fcl, if_neg (by omega), T, show 4 * m + 4 - m - 1 = (3 * m + 1) + 2 by omega, pow_add]
  push_cast; ring

/-! The bit word and the adjacent ratios -/

theorem getD_rep (m i : ℕ) :
    ((List.replicate m [true, false]).flatten).getD i false = decide (i < 2 * m ∧ i % 2 = 0) := by
  induction m generalizing i with
  | zero => simp
  | succ m ih =>
    rw [List.replicate_succ, List.flatten_cons]
    rcases i with _ | _ | i
    · simp
    · simp
    · rw [show [true, false] ++ (List.replicate m [true, false]).flatten =
          true :: false :: (List.replicate m [true, false]).flatten from rfl,
        List.getD_cons_succ, List.getD_cons_succ, ih]
      simp only [decide_eq_decide]
      omega

theorem length_rep (m : ℕ) : ((List.replicate m [true, false]).flatten).length = 2 * m := by
  simp [List.length_flatten]
  ring

theorem bitWord_length (m : ℕ) : (bitWord m).length = 4 * m + 3 := by
  simp only [bitWord, List.length_append, length_rep, List.length_replicate, List.length_singleton,
    h]
  omega

theorem bitWord_getD (m i : ℕ) (hi : i < 4 * m + 3) :
    (bitWord m).getD i false = decide ((i < 2 * m ∧ i % 2 = 0) ∨ (2 * m + 1 ≤ i ∧ i ≤ 4 * m + 1)) := by
  have l1 := length_rep m
  have l2 : ((List.replicate m [true, false]).flatten ++ [false]).length = 2 * m + 1 := by
    simp [l1]
  have l3 : ((List.replicate m [true, false]).flatten ++ [false] ++
      List.replicate (h m - 1) true).length = 4 * m + 2 := by
    simp only [List.length_append, l1, List.length_replicate, List.length_singleton, h]
    omega
  unfold bitWord
  by_cases c4 : i = 4 * m + 2
  · rw [List.getD_append_right _ _ _ _ (by omega), l3, c4, Nat.sub_self, List.getD_cons_zero]
    exact (decide_eq_false (by omega)).symm
  rw [List.getD_append _ _ _ _ (by omega)]
  by_cases c3 : 2 * m + 1 ≤ i
  · rw [List.getD_append_right _ _ _ _ (by omega), l2,
      List.getD_replicate _ (show i - (2 * m + 1) < h m - 1 by simp only [h]; omega)]
    exact (decide_eq_true (by omega)).symm
  rw [List.getD_append _ _ _ _ (by omega)]
  by_cases c2 : i = 2 * m
  · rw [List.getD_append_right _ _ _ _ (by omega), l1, c2, Nat.sub_self, List.getD_cons_zero]
    exact (decide_eq_false (by omega)).symm
  rw [List.getD_append _ _ _ _ (by omega), getD_rep]
  simp only [decide_eq_decide]
  omega

theorem two_pow_succ_div (e : ℕ) : (2 : ℚ) ^ (e + 1) / 2 ^ e = 2 := by
  rw [pow_succ]; field_simp

theorem two_pow_div_self (e : ℕ) : (2 : ℚ) ^ e / 2 ^ e = 1 :=
  div_self (pow_ne_zero _ two_ne_zero)

/-- The adjacent ratios of the first `2h` Taylor coefficients. -/
theorem taylor_ratio (m i : ℕ) (hi : i < 4 * m + 3) :
    taylorCoeff (Pw m) (Q m) (i + 1) / taylorCoeff (Pw m) (Q m) i =
      2 ^ (decide ((i < 2 * m ∧ i % 2 = 0) ∨ (2 * m + 1 ≤ i ∧ i ≤ 4 * m + 1))).toNat := by
  by_cases c4 : i = 4 * m + 2
  · subst c4
    rw [taylor_top, taylor_low m _ le_rfl, fcl, if_neg (by omega),
      show 4 * m + 2 - m - 1 = 3 * m + 1 by omega, two_pow_div_self]
    rw [decide_eq_false (by omega)]
    rfl
  rw [taylor_low m _ (by omega), taylor_low m _ (by omega), fcl, fcl]
  by_cases c3 : 2 * m + 1 ≤ i
  · rw [if_neg (by omega), if_neg (by omega), show i + 1 - m - 1 = (i - m - 1) + 1 by omega,
      two_pow_succ_div, decide_eq_true (by omega)]
    rfl
  by_cases c2 : i = 2 * m
  · rw [if_neg (by omega), if_pos (by omega), show i + 1 - m - 1 = m by omega,
      show i - i / 2 = m by omega, two_pow_div_self, decide_eq_false (by omega)]
    rfl
  rw [if_pos (by omega), if_pos (by omega)]
  rcases Nat.even_or_odd i with ⟨t, ht⟩ | ⟨t, ht⟩
  · rw [show i + 1 - (i + 1) / 2 = t + 1 by omega, show i - i / 2 = t by omega,
      two_pow_succ_div, decide_eq_true (by omega)]
    rfl
  · rw [show i + 1 - (i + 1) / 2 = t + 1 by omega, show i - i / 2 = t + 1 by omega,
      two_pow_div_self, decide_eq_false (by omega)]
    rfl

/-! The negative real zero -/

theorem eval_neg_Q (m : ℕ) (x : ℝ) :
    ((Q m).map (Int.castRingHom ℝ)).eval (-x) =
      1 - (u m : ℝ) * x - ∑ j ∈ Finset.Icc 2 (h m), (2 : ℝ) ^ (j - 1) * (b (h m - j) : ℝ) * x ^ j := by
  rw [eval_map_Q]
  have hj : ∀ j ∈ Finset.Icc 2 (h m),
      (((-1) ^ (j + 1) * 2 ^ (j - 1) * b (h m - j) : ℤ) : ℝ) * (-x) ^ j =
        -((2 : ℝ) ^ (j - 1) * (b (h m - j) : ℝ) * x ^ j) := by
    intro j _
    push_cast
    rw [neg_pow x j]
    have hs : (-1 : ℝ) ^ (j + 1) * (-1) ^ j = -1 := by
      rw [← pow_add]; exact Odd.neg_one_pow ⟨j, by ring⟩
    linear_combination ((2 : ℝ) ^ (j - 1) * (b (h m - j) : ℝ) * x ^ j) * hs
  rw [Finset.sum_congr rfl hj, Finset.sum_neg_distrib]
  ring

theorem b_real_pos (j : ℕ) : (0 : ℝ) < b j := by exact_mod_cast b_pos j

theorem eval_neg_Q_anti (m : ℕ) (hm : 1 ≤ m) {x y : ℝ} (hx : 0 ≤ x) (hxy : x < y) :
    ((Q m).map (Int.castRingHom ℝ)).eval (-y) < ((Q m).map (Int.castRingHom ℝ)).eval (-x) := by
  rw [eval_neg_Q, eval_neg_Q]
  have hu : (0 : ℝ) < u m := by exact_mod_cast u_pos m hm
  have hs : ∑ j ∈ Finset.Icc 2 (h m), (2 : ℝ) ^ (j - 1) * (b (h m - j) : ℝ) * x ^ j ≤
      ∑ j ∈ Finset.Icc 2 (h m), (2 : ℝ) ^ (j - 1) * (b (h m - j) : ℝ) * y ^ j :=
    Finset.sum_le_sum fun j _ =>
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx hxy.le j)
        (mul_nonneg (by positivity) (b_real_pos _).le)
  have := mul_lt_mul_of_pos_left hxy hu
  linarith

theorem eval_neg_Q_lt (m : ℕ) {x : ℝ} (hx : 0 < x) :
    ((Q m).map (Int.castRingHom ℝ)).eval (-x) < 1 - (u m : ℝ) * x := by
  rw [eval_neg_Q]
  have : 0 < ∑ j ∈ Finset.Icc 2 (h m), (2 : ℝ) ^ (j - 1) * (b (h m - j) : ℝ) * x ^ j :=
    Finset.sum_pos (fun j _ => mul_pos (mul_pos (by positivity) (b_real_pos _)) (pow_pos hx j))
      ⟨2, by simp only [h, Finset.mem_Icc]; omega⟩
  linarith

theorem eval_zero_Q (m : ℕ) : ((Q m).map (Int.castRingHom ℝ)).eval 0 = 1 := by
  rw [← coeff_zero_eq_eval_zero, coeff_map, coeff_Q_zero]
  simp

theorem eval_neg_quarter_one : ((Q 1).map (Int.castRingHom ℝ)).eval (-(1 / 4)) < 0 := by
  rw [eval_neg_Q]
  have hu : u 1 = 2 := by rw [u_eq]; decide
  rw [hu, show h 1 = 4 from rfl, show Finset.Icc 2 4 = {2, 3, 4} from rfl]
  simp [b]
  norm_num

theorem neg_root (m : ℕ) (hm : 1 ≤ m) :
    ∃ r : ℝ, 0 < r ∧ r < min (1 / 4) ((2 : ℝ) ^ ((3 : ℤ) - h m)) ∧
      ∀ x : ℝ, x < 0 → (((Q m).map (Int.castRingHom ℝ)).eval x = 0 ↔ x = -r) := by
  set φ : ℝ → ℝ := fun x => ((Q m).map (Int.castRingHom ℝ)).eval (-x) with hφ
  have hu : (0 : ℝ) < u m := by exact_mod_cast u_pos m hm
  have hcont : Continuous φ := (Polynomial.continuous _).comp continuous_neg
  have h0 : φ 0 = 1 := by simp only [hφ, neg_zero]; exact eval_zero_Q m
  have h1 : φ (1 / u m) < 0 := by
    have := eval_neg_Q_lt m (x := 1 / (u m : ℝ)) (by positivity)
    rw [mul_one_div_cancel hu.ne', sub_self] at this
    exact this
  obtain ⟨r, ⟨hr0, hr1⟩, hr⟩ := intermediate_value_Icc' (by positivity : (0 : ℝ) ≤ 1 / u m)
    hcont.continuousOn ⟨h1.le, by rw [h0]; norm_num⟩
  have hrpos : 0 < r := by
    rcases hr0.lt_or_eq with h | h
    · exact h
    · rw [← h, h0] at hr; norm_num at hr
  have hrlt : r < 1 / u m := by
    rcases hr1.lt_or_eq with h | h
    · exact h
    · rw [h] at hr; linarith
  have hanti : ∀ x y : ℝ, 0 ≤ x → x < y → φ y < φ x := fun x y hx hxy =>
    eval_neg_Q_anti m hm hx hxy
  refine ⟨r, hrpos, ?_, ?_⟩
  · have hz : (2 : ℝ) ^ ((3 : ℤ) - h m) = 8 / 2 ^ (2 * m + 2) := by
      rw [zpow_sub₀ two_ne_zero, zpow_natCast, h]; norm_num
    have hug : (2 : ℝ) ^ (2 * m - 1) ≤ u m := by exact_mod_cast u_ge m hm
    have h8 : (2 : ℝ) ^ (2 * m + 2) = 8 * 2 ^ (2 * m - 1) := by
      rw [show 2 * m + 2 = (2 * m - 1) + 3 by omega, pow_add]; norm_num; ring
    have hb2 : 1 / (u m : ℝ) ≤ 8 / 2 ^ (2 * m + 2) := by
      rw [div_le_div_iff₀ hu (by positivity), h8]
      linarith
    refine lt_min ?_ (by rw [hz]; linarith)
    by_cases hm1 : m = 1
    · subst hm1
      by_contra hc
      push_neg at hc
      rcases hc.lt_or_eq with hc | hc
      · have := hanti _ _ (by norm_num) hc
        rw [hr] at this
        have h4 := eval_neg_quarter_one
        simp only [hφ] at this
        linarith
      · have h4 := eval_neg_quarter_one
        rw [← hc] at hr
        simp only [hφ] at hr
        linarith
    · have h64 : (64 : ℝ) ≤ 2 ^ (2 * m + 2) := by
        calc (64 : ℝ) = 2 ^ 6 := by norm_num
          _ ≤ 2 ^ (2 * m + 2) := pow_le_pow_right₀ (by norm_num) (by omega)
      have : (8 : ℝ) / 2 ^ (2 * m + 2) ≤ 1 / 8 := by
        rw [div_le_div_iff₀ (by positivity) (by norm_num)]; linarith
      linarith
  · intro x hx
    constructor
    · intro hx0
      have hy : φ (-x) = 0 := by simp only [hφ, neg_neg]; exact hx0
      rcases lt_trichotomy (-x) r with hlt | heq | hgt
      · have := hanti _ _ (by linarith) hlt
        rw [hr, hy] at this; exact absurd this (lt_irrefl _)
      · linarith
      · have := hanti _ _ hrpos.le hgt
        rw [hr, hy] at this; exact absurd this (lt_irrefl _)
    · rintro rfl
      exact hr

/-! The product of the pole radii -/

theorem roots_norm_prod (m : ℕ) :
    (((Q m).map (Int.castRingHom ℂ)).roots.map (fun ζ => ‖ζ‖)).prod = ((2 : ℝ) ^ (2 * m + 1))⁻¹ := by
  set p := (Q m).map (Int.castRingHom ℂ) with hp
  have hdeg : p.natDegree = 2 * m + 2 := by
    rw [hp, natDegree_map_eq_of_injective (f := Int.castRingHom ℂ) Int.cast_injective, natDegree_Q, h]
  have hlc : p.leadingCoeff = -2 ^ (2 * m + 1) := by
    rw [leadingCoeff, hdeg, hp, coeff_map, coeff_Q_top]; simp
  have hc0 : p.coeff 0 = 1 := by rw [hp, coeff_map, coeff_Q_zero]; simp
  have hv := (IsAlgClosed.splits p).coeff_zero_eq_leadingCoeff_mul_prod_roots
  rw [hc0, hdeg, hlc] at hv
  have hn := congrArg (fun z : ℂ => ‖z‖) hv
  have hpr : ‖p.roots.prod‖ = (p.roots.map (fun ζ => ‖ζ‖)).prod :=
    map_multiset_prod (normHom : ℂ →*₀ ℝ) p.roots
  simp only [norm_one, norm_mul, norm_pow, norm_neg, one_pow, one_mul, hpr] at hn
  rw [show ‖(2 : ℂ)‖ = 2 by simp] at hn
  field_simp
  linarith

theorem geometric_mean (m : ℕ) :
    (((Q m).map (Int.castRingHom ℂ)).roots.map (fun ζ => ‖ζ‖)).prod ^ ((1 : ℝ) / h m) =
      (2 : ℝ) ^ (-1 + (1 : ℝ) / h m) := by
  rw [roots_norm_prod, ← Real.rpow_natCast, ← Real.rpow_neg (by norm_num),
    ← Real.rpow_mul (by norm_num)]
  congr 1
  simp only [h]
  push_cast
  field_simp
  ring

/-! The claim -/

theorem claim : statement := by
  intro m hm
  refine ⟨Pw m, ?_, degree_Pw m, degree_Q m, ?_, ?_, Pw_relPrime m, ?_, ?_, ?_, ?_, ?_,
    neg_root m hm, geometric_mean m⟩
  · rw [Pw_mul, R, show 2 * h m - 1 = 4 * m + 3 by simp only [h]; omega]
  · rw [← coeff_zero_eq_eval_zero, coeff_Pw_zero]
  · rw [← coeff_zero_eq_eval_zero, coeff_Q_zero]
  · rw [taylor_low m 0 (by omega), fcl]; simp
  · rw [bitWord_length, h]; omega
  · intro i hi
    rw [bitWord_length] at hi
    rw [← List.getD_eq_getElem _ false, bitWord_getD m i hi, taylor_ratio m i hi]
  · rw [show 2 * h m - 1 = 4 * m + 3 by simp only [h]; omega,
      show 2 * h m = 4 * m + 4 by simp only [h]; ring, taylor_next, taylor_top]
    field_simp
  · have := u_pos m hm
    have : (0 : ℚ) < u m := by exact_mod_cast this
    linarith

end Collatz.L858
