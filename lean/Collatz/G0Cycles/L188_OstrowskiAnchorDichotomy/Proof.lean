/-
Collatz/G0Cycles/L188_OstrowskiAnchorDichotomy/Proof.lean -- proof of
claim L188.

Wiki claim: wiki/theory/g0_cycles/L188_ostrowski_anchor_dichotomy (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Continued fraction of `theta`: `theta` is irrational (`theta_irrational`)
  and lies in `(3/2, 2)`, so the Gauss-map orbit stays above 1
  (`cfStream_gt_one`), `a_0 = a_1 = 1`, and the errors
  `eta_j = q_j theta - p_j` obey `eta_{j+1} x_{j+2} = -eta_j`
  (`eta_step`); hence `eta_j = (-1)^j beta_j` with `beta_j > 0`
  (`eta_even`, `eta_odd`), `beta` strictly decreasing, and the recurrence
  `beta_j = a_{j+2} beta_{j+1} + beta_{j+2}` (`beta_rec`).
* Ostrowski numeration: admissible vectors of cap `k` have value
  `< q_k` (`ostValue_lt`), greedy digits give existence (`exists_rep`),
  and the top digit is the quotient by `q_k`, giving uniqueness
  (`rep_unique`, `ostrowski_holds`).
* Parity stacks: `ps N w c r` sums `c_j w_j` over `j = r, r + 2, ...`;
  `E = ps beta 0 - ps beta 1` (`ostE_eq_ps`), zero digits shift a stack
  (`ps_low`), and the one-sided telescope bounds a stack by
  `beta_{r-1} - beta_{M+1}` (`ps_le_top`).
* W: the window `-1 < E < 1/2` (`window`, `ostE_bounds`); the margin is
  `-E` for `E ∈ (-1, 0]` and `1 - E` for `E ∈ (0, 1)` (`margin_nonpos`,
  `margin_pos`), so `delta < 1/2` forces `E = -delta`
  (`ostE_of_delta_lt_half`).
* A: the two-case even-anchor floor (`evenAnchor_E`) gives `E > 0`,
  hence `delta > 1/2` (`evenAnchor_delta`) and odd anchors below 1/2
  (`anchor_odd`).
* F and Ev: the anchor floor (`anchor_floor`) and the two-case even-site
  floor (`site_floor`, `siteFloor_le`) from anchor adjacency and the stack
  bound.
* Witnesses: the digit vectors `wv` (a digit 1, an adjacent digit, a
  capped stack `stk`) have values and margins given by the q- and
  eta-telescopes (`sum_wv`); `wF_facts`, `wB_facts` and `wS_facts` give
  the attaining witnesses `q_{M2+1} - q_{m+1}`, `q_{M2+1} - q_i`,
  `q_{M2+1} - a_{i-1} q_{i-2}` and the bare convergents.
* S: below `eps5` the anchor is at least `mLo` (floors decrease) and no
  even digit survives (`band_forward`); odd-band vectors have exactly
  additive margin (`oddBand_margin`); sharpness takes the witness of the
  attaining side of the minimum (`supportTheorem_holds`).
-/
import Mathlib
import Collatz.G0Cycles.L188_OstrowskiAnchorDichotomy.Statement

namespace Collatz.L188

/-! The continued fraction of `theta = log2 3` -/

theorem theta_irrational : Irrational theta := by
  rintro ⟨r, hr⟩
  have hpos : 0 < Real.logb 2 3 := Real.logb_pos (by norm_num) (by norm_num)
  have hr0 : (0 : ℝ) < r := by rw [hr]; exact hpos
  have hrq : (0 : ℚ) < r := by exact_mod_cast hr0
  have h23 : (2 : ℝ) ^ (r : ℝ) = 3 := by
    rw [hr]; exact Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)
  have hnum : 0 < r.num := Rat.num_pos.mpr hrq
  have hden : (r.den : ℝ) * r = r.num := by
    have := Rat.mul_den_eq_num r
    have h' : ((r * r.den : ℚ) : ℝ) = (r.num : ℝ) := by rw [this]; simp
    push_cast at h'
    linarith
  obtain ⟨n, hn⟩ : ∃ n : ℕ, r.num = n := ⟨r.num.toNat, by omega⟩
  have key : (2 : ℝ) ^ n = 3 ^ r.den := by
    have h1 : ((2 : ℝ) ^ (r : ℝ)) ^ r.den = 3 ^ r.den := by rw [h23]
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)] at h1
    rw [← h1, ← Real.rpow_natCast]
    congr 1
    rw [mul_comm, hden, hn]
    simp
  have key' : 2 ^ n = 3 ^ r.den := by exact_mod_cast key
  have hn0 : n ≠ 0 := by omega
  have he : Even (2 ^ n) := (Nat.even_pow.mpr ⟨even_two, hn0⟩)
  have ho : Odd (3 ^ r.den) := Odd.pow (by decide)
  rw [key'] at he
  exact (Nat.not_even_iff_odd.mpr ho) he

theorem three_halves_lt_theta : (3 / 2 : ℝ) < theta := by
  unfold theta
  rw [Real.lt_logb_iff_rpow_lt (by norm_num) (by norm_num)]
  by_contra hcon
  have hcon := not_lt.mp hcon
  have h1 : (3 : ℝ) ^ 2 ≤ ((2 : ℝ) ^ ((3 : ℝ) / 2)) ^ 2 := pow_le_pow_left₀ (by norm_num) hcon 2
  rw [← Real.rpow_natCast (2 ^ ((3 : ℝ) / 2)) 2, ← Real.rpow_mul (by norm_num)] at h1
  norm_num at h1

theorem theta_lt_two : theta < 2 := by
  unfold theta
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  norm_num

theorem cfStream_irrational : ∀ n, Irrational (cfStream n)
  | 0 => theta_irrational
  | n + 1 => by
    rw [cfStream, irrational_inv_iff, Int.fract]
    exact (cfStream_irrational n).sub_intCast _

theorem fract_pos (n : ℕ) : 0 < Int.fract (cfStream n) := by
  have hne : Int.fract (cfStream n) ≠ 0 := by
    rw [Int.fract]
    exact ((cfStream_irrational n).sub_intCast _).ne_zero
  exact lt_of_le_of_ne (Int.fract_nonneg _) (Ne.symm hne)

theorem cfStream_gt_one (n : ℕ) : 1 < cfStream (n + 1) := by
  rw [cfStream]
  exact (one_lt_inv₀ (fract_pos n)).mpr (Int.fract_lt_one _)

theorem cfStream_nonneg : ∀ n, 0 ≤ cfStream n
  | 0 => by
    have := three_halves_lt_theta
    simp only [cfStream]; linarith
  | n + 1 => by linarith [cfStream_gt_one n]

theorem fract_eq (n : ℕ) : Int.fract (cfStream n) = cfStream n - cfA n := by
  rw [Int.fract, cfA, ← Int.natCast_floor_eq_floor (cfStream_nonneg n)]
  simp

theorem cfStream_succ_mul (n : ℕ) : cfStream (n + 1) * (cfStream n - cfA n) = 1 := by
  rw [cfStream, ← fract_eq]
  exact inv_mul_cancel₀ (fract_pos n).ne'

theorem cfA_pos (n : ℕ) : 1 ≤ cfA (n + 1) := by
  unfold cfA
  rw [Nat.one_le_floor_iff]
  exact (cfStream_gt_one n).le

theorem cfA_zero : cfA 0 = 1 := by
  have h1 := three_halves_lt_theta
  have h2 := theta_lt_two
  unfold cfA
  rw [Nat.floor_eq_iff (cfStream_nonneg 0)]
  simp only [cfStream]
  constructor <;> norm_num <;> linarith

theorem cfA_one : cfA 1 = 1 := by
  have h1 := three_halves_lt_theta
  have h2 := theta_lt_two
  have e : cfStream 1 = (theta - 1)⁻¹ := by
    rw [cfStream, fract_eq, cfA_zero]; simp [cfStream]
  unfold cfA
  rw [Nat.floor_eq_iff (cfStream_nonneg 1), e]
  have hp : 0 < theta - 1 := by linarith
  constructor
  · rw [Nat.cast_one, le_inv_comm₀ (by norm_num) hp]; linarith
  · rw [inv_lt_comm₀ hp (by norm_num)]; norm_num; linarith

/-! Convergent errors -/

/-- `eta_j = q_j theta - p_j`. -/
noncomputable def eta (j : ℕ) : ℝ := (convDen j : ℝ) * theta - convNum j

theorem convDen_rec (j : ℕ) :
    (convDen (j + 2) : ℝ) = cfA (j + 2) * convDen (j + 1) + convDen j := by
  simp [convDen]

theorem convNum_rec (j : ℕ) :
    (convNum (j + 2) : ℝ) = cfA (j + 2) * convNum (j + 1) + convNum j := by
  simp [convNum]

theorem eta_rec (j : ℕ) : eta (j + 2) = cfA (j + 2) * eta (j + 1) + eta j := by
  unfold eta; rw [convDen_rec, convNum_rec]; ring

theorem eta_step : ∀ j, eta (j + 1) * cfStream (j + 2) = -eta j
  | 0 => by
    have h1 := cfStream_succ_mul 0
    have h2 := cfStream_succ_mul 1
    rw [cfA_zero] at h1
    rw [cfA_one] at h2
    have e0 : cfStream 0 = theta := rfl
    rw [e0] at h1
    simp only [eta, convDen, convNum, cfA_zero, cfA_one]
    push_cast
    linear_combination (cfStream 2) * h1 - (theta - 1) * h2
  | j + 1 => by
    have ih := eta_step j
    have h := cfStream_succ_mul (j + 2)
    rw [eta_rec]
    linear_combination (cfStream (j + 3)) * ih - eta (j + 1) * h

theorem eta_sign : ∀ j, 0 < (-1 : ℝ) ^ j * eta j
  | 0 => by
    have := three_halves_lt_theta
    simp [eta, convDen, convNum, cfA_zero]; linarith
  | j + 1 => by
    have ih := eta_sign j
    have h := eta_step j
    have hx : 0 < cfStream (j + 2) := by linarith [cfStream_gt_one (j + 1)]
    have e : (-1 : ℝ) ^ (j + 1) * eta (j + 1) * cfStream (j + 2) = (-1) ^ j * eta j := by
      rw [mul_assoc, h, pow_succ]; ring
    have : 0 < (-1 : ℝ) ^ (j + 1) * eta (j + 1) * cfStream (j + 2) := by rw [e]; exact ih
    exact (mul_pos_iff_of_pos_right hx).mp this

theorem ev {n : ℕ} (h : n % 2 = 0) : Even n := Nat.even_iff.mpr h

theorem od {n : ℕ} (h : n % 2 = 1) : Odd n := Nat.odd_iff.mpr h

theorem beta_eq_abs (j : ℕ) : beta j = |eta j| := rfl

theorem eta_even {j : ℕ} (hj : Even j) : eta j = beta j := by
  have h := eta_sign j
  rw [hj.neg_one_pow, one_mul] at h
  rw [beta_eq_abs, abs_of_pos h]

theorem eta_odd {j : ℕ} (hj : Odd j) : eta j = -beta j := by
  have h := eta_sign j
  rw [hj.neg_one_pow] at h
  rw [beta_eq_abs, abs_of_neg (by linarith)]; ring

theorem beta_pos (j : ℕ) : 0 < beta j := by
  have h := eta_sign j
  rcases Nat.even_or_odd j with hj | hj
  · rw [hj.neg_one_pow, one_mul] at h; rw [← eta_even hj]; exact h
  · rw [hj.neg_one_pow] at h; rw [beta_eq_abs, abs_of_neg (by linarith)]; linarith

theorem beta_succ_mul (j : ℕ) : beta (j + 1) * cfStream (j + 2) = beta j := by
  have hx : 0 < cfStream (j + 2) := by linarith [cfStream_gt_one (j + 1)]
  rw [beta_eq_abs, beta_eq_abs, ← abs_of_pos hx, ← abs_mul, eta_step, abs_neg]

theorem beta_succ_lt (j : ℕ) : beta (j + 1) < beta j := by
  have h := beta_succ_mul j
  have hx := cfStream_gt_one (j + 1)
  have hb := beta_pos (j + 1)
  nlinarith

theorem beta_rec (j : ℕ) : beta j = cfA (j + 2) * beta (j + 1) + beta (j + 2) := by
  have h := eta_rec j
  rcases Nat.mod_two_eq_zero_or_one j with hj | hj
  · rw [eta_even (j := j) (ev hj), eta_odd (j := j + 1) (od (by omega)),
      eta_even (j := j + 2) (ev (by omega))] at h
    linarith
  · rw [eta_odd (j := j) (od hj), eta_even (j := j + 1) (ev (by omega)),
      eta_odd (j := j + 2) (od (by omega))] at h
    linarith

theorem beta_anti {j k : ℕ} (h : j ≤ k) : beta k ≤ beta j :=
  (antitone_nat_of_succ_le (fun n => (beta_succ_lt n).le)) h

theorem beta_strict {j k : ℕ} (h : j < k) : beta k < beta j :=
  (strictAnti_nat_of_succ_lt (fun n => beta_succ_lt n)) h

theorem beta_zero : beta 0 = theta - 1 := by
  rw [← eta_even (ev rfl)]; simp [eta, convDen, convNum, cfA_zero]

theorem beta_one : beta 1 = 2 - theta := by
  have h := eta_odd odd_one
  simp [eta, convDen, convNum, cfA_zero, cfA_one] at h
  linarith

theorem beta_lt_one (j : ℕ) : beta j < 1 := by
  have := beta_anti (Nat.zero_le j)
  rw [beta_zero] at this
  linarith [theta_lt_two]

theorem beta_one_lt_half : beta 1 < 1 / 2 := by
  rw [beta_one]; linarith [three_halves_lt_theta]

theorem convDen_pos : ∀ j, 1 ≤ convDen j
  | 0 => le_refl 1
  | 1 => by simp [convDen, cfA_one]
  | j + 2 => by
    have := convDen_pos j
    simp only [convDen]; omega

theorem convDen_succ_le : ∀ j, convDen j ≤ convDen (j + 1)
  | 0 => by simp [convDen, cfA_one]
  | j + 1 => by
    have h1 := cfA_pos (j + 1)
    show convDen (j + 1) ≤ cfA (j + 2) * convDen (j + 1) + convDen j
    nlinarith

theorem convDen_mono {j k : ℕ} (h : j ≤ k) : convDen j ≤ convDen k :=
  (monotone_nat_of_le_succ convDen_succ_le) h

/-! Ostrowski numeration -/

/-- The truncation of a digit vector below `k`. -/
def trunc (k : ℕ) (c : ℕ → ℕ) (j : ℕ) : ℕ := if j < k then c j else 0

theorem admissible_trunc {k k' : ℕ} {c : ℕ → ℕ} (h : Admissible k c) :
    Admissible k' (trunc k' c) := by
  obtain ⟨_, h2, h3, h4⟩ := h
  refine ⟨fun j hj => by simp [trunc]; omega, ?_, fun j => ?_, fun j hj => ?_⟩
  · unfold trunc; split_ifs <;> omega
  · unfold trunc; split_ifs
    · exact h3 j
    · exact Nat.zero_le _
  · have ha : 1 ≤ cfA (j + 2) := cfA_pos (j + 1)
    unfold trunc at hj ⊢
    split_ifs at hj ⊢ <;> first | exact h4 j hj | rfl | omega

theorem admissible_mono {k k' : ℕ} {c : ℕ → ℕ} (h : Admissible k c) (hk : k ≤ k') :
    Admissible k' c :=
  ⟨fun j hj => h.1 j (by omega), h.2⟩

theorem admissible_zero (k : ℕ) : Admissible k (fun _ => 0) :=
  ⟨fun _ _ => rfl, Nat.zero_le _, fun _ => Nat.zero_le _, fun _ _ => rfl⟩

theorem ostValue_succ (k : ℕ) (c : ℕ → ℕ) :
    ostValue (k + 1) c = ostValue k c + c k * convDen k :=
  Finset.sum_range_succ _ _

theorem ostValue_congr {k : ℕ} {c c' : ℕ → ℕ} (h : ∀ j < k, c j = c' j) :
    ostValue k c = ostValue k c' :=
  Finset.sum_congr rfl (fun j hj => by rw [h j (Finset.mem_range.mp hj)])

theorem ostValue_trunc (k : ℕ) (c : ℕ → ℕ) : ostValue k (trunc k c) = ostValue k c :=
  ostValue_congr (fun j hj => by simp [trunc, hj])

theorem ostValue_lt : ∀ k c, Admissible k c → ostValue k c < convDen k
  | 0, c, _ => by simp [ostValue, convDen]
  | 1, c, h => by
    have : c 0 = 0 := by have := h.2.1; rw [cfA_one] at this; omega
    simp [ostValue, this, convDen, cfA_one]
  | k + 2, c, h => by
    rw [ostValue_succ]
    have hb : c (k + 1) ≤ cfA (k + 2) := h.2.2.1 (k + 1)
    show _ < cfA (k + 2) * convDen (k + 1) + convDen k
    by_cases he : c (k + 1) = cfA (k + 2)
    · have hck : c k = 0 := h.2.2.2 k he
      rw [ostValue_succ, hck, ← ostValue_trunc k]
      have := ostValue_lt k (trunc k c) (admissible_trunc h)
      rw [he]
      nlinarith
    · have hlt : c (k + 1) + 1 ≤ cfA (k + 2) := by omega
      have := ostValue_lt (k + 1) (trunc (k + 1) c) (admissible_trunc h)
      rw [ostValue_trunc] at this
      nlinarith [Nat.mul_le_mul_right (convDen (k + 1)) hlt]

theorem exists_rep : ∀ k b, b < convDen k → ∃ c, Admissible k c ∧ ostValue k c = b
  | 0, b, hb => ⟨fun _ => 0, admissible_zero 0, by simp [convDen] at hb; simp [ostValue, hb]⟩
  | 1, b, hb => ⟨fun _ => 0, admissible_zero 1, by
      simp [convDen, cfA_one] at hb; simp [ostValue, hb]⟩
  | k + 2, b, hb => by
    have hq1 : 0 < convDen (k + 1) := convDen_pos (k + 1)
    have hqk : convDen k ≤ convDen (k + 1) := convDen_succ_le k
    have hb' : b < cfA (k + 2) * convDen (k + 1) + convDen k := hb
    have hdm := Nat.mod_add_div b (convDen (k + 1))
    have hd : b / convDen (k + 1) ≤ cfA (k + 2) := by
      have : b < (cfA (k + 2) + 1) * convDen (k + 1) := by nlinarith
      have := (Nat.div_lt_iff_lt_mul hq1).mpr this
      omega
    obtain ⟨c', hc', hv', hz⟩ : ∃ c', Admissible (k + 1) c' ∧
        ostValue (k + 1) c' = b % convDen (k + 1) ∧
        (b / convDen (k + 1) = cfA (k + 2) → c' k = 0) := by
      by_cases hda : b / convDen (k + 1) = cfA (k + 2)
      · have hr : b % convDen (k + 1) < convDen k := by
          rw [hda] at hdm; nlinarith
        obtain ⟨c', hc', hv'⟩ := exists_rep k _ hr
        refine ⟨c', admissible_mono hc' (by omega), ?_, fun _ => hc'.1 k le_rfl⟩
        rw [ostValue_succ, hc'.1 k le_rfl, hv']; simp
      · obtain ⟨c', hc', hv'⟩ := exists_rep (k + 1) _ (Nat.mod_lt b hq1)
        exact ⟨c', hc', hv', fun h => absurd h hda⟩
    refine ⟨Function.update c' (k + 1) (b / convDen (k + 1)), ⟨?_, ?_, ?_, ?_⟩, ?_⟩
    · intro j hj
      rw [Function.update_of_ne (by omega)]
      exact hc'.1 j (by omega)
    · rw [Function.update_of_ne (by omega)]; exact hc'.2.1
    · intro j
      by_cases hj : j = k + 1
      · subst hj; rw [Function.update_self]; exact hd
      · rw [Function.update_of_ne hj]; exact hc'.2.2.1 j
    · intro j hj
      have ha : 1 ≤ cfA (j + 2) := cfA_pos (j + 1)
      by_cases hj1 : j + 1 = k + 1
      · have hjk : j = k := by omega
        subst hjk
        rw [Function.update_self] at hj
        rw [Function.update_of_ne (by omega)]
        exact hz hj
      · rw [Function.update_of_ne hj1] at hj
        by_cases hj2 : j = k + 1
        · subst hj2
          rw [hc'.1 (k + 2) (by omega)] at hj
          omega
        · rw [Function.update_of_ne hj2]
          exact hc'.2.2.2 j hj
    · rw [ostValue_succ, Function.update_self,
        ostValue_congr (c' := c') (fun j hj => Function.update_of_ne (by omega) _ _), hv']
      rw [mul_comm]; exact hdm

theorem rep_unique : ∀ k c c', Admissible k c → Admissible k c' →
    ostValue k c = ostValue k c' → c = c'
  | 0, c, c', h, h', _ => funext fun j => by rw [h.1 j (Nat.zero_le j), h'.1 j (Nat.zero_le j)]
  | k + 1, c, c', h, h', hv => by
    have l1 := ostValue_lt k (trunc k c) (admissible_trunc h)
    have l2 := ostValue_lt k (trunc k c') (admissible_trunc h')
    rw [ostValue_trunc] at l1 l2
    rw [ostValue_succ, ostValue_succ] at hv
    have hq := convDen_pos k
    have hk : c k = c' k := by
      have e1 : (ostValue k c + c k * convDen k) / convDen k = c k := by
        rw [Nat.add_mul_div_right _ _ hq, Nat.div_eq_of_lt l1, zero_add]
      have e2 : (ostValue k c' + c' k * convDen k) / convDen k = c' k := by
        rw [Nat.add_mul_div_right _ _ hq, Nat.div_eq_of_lt l2, zero_add]
      rw [← e1, ← e2, hv]
    have hv' : ostValue k c = ostValue k c' := by rw [hk] at hv; omega
    have ht := rep_unique k (trunc k c) (trunc k c') (admissible_trunc h) (admissible_trunc h')
      (by rw [ostValue_trunc, ostValue_trunc, hv'])
    funext j
    rcases lt_trichotomy j k with hj | rfl | hj
    · have := congrFun ht j
      simpa [trunc, hj] using this
    · exact hk
    · rw [h.1 j (by omega), h'.1 j (by omega)]

theorem ostrowski_holds : ostrowski := by
  intro Mc b hb
  obtain ⟨c, hc, hv⟩ := exists_rep Mc b hb
  exact ⟨c, ⟨hc, hv⟩, fun c' hc' => rep_unique _ _ _ hc'.1 hc (hc'.2.trans hv.symm)⟩

theorem ostValue_pos {k : ℕ} {c : ℕ → ℕ} (h : Admissible k c) (hc : c ≠ 0) :
    1 ≤ ostValue k c := by
  obtain ⟨j, hj⟩ := Function.ne_iff.mp hc
  have hjk : j < k := by
    by_contra hcon
    exact hj (h.1 j (by omega))
  have h1 : c j * convDen j ≤ ostValue k c :=
    Finset.single_le_sum (f := fun j => c j * convDen j) (fun _ _ => Nat.zero_le _)
      (Finset.mem_range.mpr hjk)
  have h2 := convDen_pos j
  have h3 : 1 ≤ c j := Nat.one_le_iff_ne_zero.mpr hj
  nlinarith

theorem Admissible.digit_zero {N : ℕ} {c : ℕ → ℕ} (h : Admissible N c) : c 0 = 0 := by
  have := h.2.1; rw [cfA_one] at this; omega

theorem Admissible.digit_le {N : ℕ} {c : ℕ → ℕ} (h : Admissible N c) (j : ℕ) :
    (c j : ℝ) ≤ cfA (j + 1) := by
  exact_mod_cast h.2.2.1 j

/-! Parity stacks -/

/-- `ps N w c r = Σ c_j w_j` over the indices `j = r, r + 2, ... < N`. -/
noncomputable def ps (N : ℕ) (w : ℕ → ℝ) (c : ℕ → ℕ) (r : ℕ) : ℝ :=
  if _h : N ≤ r then 0 else (c r : ℝ) * w r + ps N w c (r + 2)
termination_by N - r

theorem ps_of_le {N r : ℕ} (w : ℕ → ℝ) (c : ℕ → ℕ) (h : N ≤ r) : ps N w c r = 0 := by
  rw [ps]; simp [h]

theorem ps_of_lt {N r : ℕ} (w : ℕ → ℝ) (c : ℕ → ℕ) (h : r < N) :
    ps N w c r = (c r : ℝ) * w r + ps N w c (r + 2) := by
  rw [ps]; simp [show ¬N ≤ r by omega]

theorem ps_split (N : ℕ) (w : ℕ → ℝ) (c : ℕ → ℕ) (r : ℕ) :
    ∑ j ∈ Finset.Ico r N, (c j : ℝ) * w j = ps N w c r + ps N w c (r + 1) := by
  by_cases h : N ≤ r
  · rw [Finset.Ico_eq_empty_of_le h, ps_of_le w c h, ps_of_le w c (by omega)]; simp
  · rw [Finset.sum_eq_sum_Ico_succ_bot (by omega), ps_split N w c (r + 1),
      ps_of_lt w c (by omega : r < N)]
    ring
termination_by N - r

theorem sum_eq_ps (N : ℕ) (w : ℕ → ℝ) (c : ℕ → ℕ) :
    ∑ j ∈ Finset.range N, (c j : ℝ) * w j = ps N w c 0 + ps N w c 1 := by
  rw [Finset.range_eq_Ico]; exact ps_split N w c 0

theorem ps_nonneg {N : ℕ} {w : ℕ → ℝ} (c : ℕ → ℕ) (hw : ∀ j, 0 ≤ w j) (r : ℕ) :
    0 ≤ ps N w c r := by
  by_cases h : N ≤ r
  · rw [ps_of_le w c h]
  · rw [ps_of_lt w c (by omega)]
    have := ps_nonneg (N := N) c hw (r + 2)
    have := hw r
    positivity
termination_by N - r

theorem ps_head {N r : ℕ} {w : ℕ → ℝ} (c : ℕ → ℕ) (hw : ∀ j, 0 ≤ w j) (h : r < N) :
    (c r : ℝ) * w r ≤ ps N w c r := by
  rw [ps_of_lt w c h]
  linarith [ps_nonneg (N := N) c hw (r + 2)]

theorem ps_skip {N r : ℕ} (w : ℕ → ℝ) {c : ℕ → ℕ} (h0 : c r = 0) :
    ps N w c r = ps N w c (r + 2) := by
  by_cases h : N ≤ r
  · rw [ps_of_le w c h, ps_of_le w c (by omega)]
  · rw [ps_of_lt w c (by omega), h0]; simp

theorem ps_shift {N : ℕ} (w : ℕ → ℝ) {c : ℕ → ℕ} :
    ∀ (k r : ℕ), (∀ i < k, c (r + 2 * i) = 0) → ps N w c r = ps N w c (r + 2 * k)
  | 0, r, _ => by simp
  | k + 1, r, h => by
    have h0 : c r = 0 := by simpa using h 0 (by omega)
    rw [ps_skip w h0, ps_shift w k (r + 2) (fun i hi => by
      have := h (i + 1) (by omega); rw [show r + 2 + 2 * i = r + 2 * (i + 1) by ring]; exact this)]
    congr 1; ring

theorem ps_vanish {N r : ℕ} (w : ℕ → ℝ) {c : ℕ → ℕ} (h : ∀ i, c (r + 2 * i) = 0) :
    ps N w c r = 0 := by
  rw [ps_shift w N r (fun i _ => h i), ps_of_le w c (by omega)]

theorem eta_eq_sign (j : ℕ) : eta j = (-1) ^ j * beta j := by
  rcases Nat.mod_two_eq_zero_or_one j with hj | hj
  · rw [eta_even (ev hj), (ev hj).neg_one_pow, one_mul]
  · rw [eta_odd (od hj), (od hj).neg_one_pow]; ring

theorem ps_eta (N : ℕ) (c : ℕ → ℕ) (r : ℕ) : ps N eta c r = (-1) ^ r * ps N beta c r := by
  by_cases h : N ≤ r
  · rw [ps_of_le eta c h, ps_of_le beta c h, mul_zero]
  · rw [ps_of_lt eta c (by omega), ps_of_lt beta c (by omega), ps_eta N c (r + 2), eta_eq_sign,
      pow_add]
    ring
termination_by N - r

theorem ps_beta_le {N : ℕ} {c : ℕ → ℕ} (hc : ∀ j, (c j : ℝ) ≤ cfA (j + 1)) :
    ∀ (k r : ℕ), 1 ≤ r → N ≤ r + 2 * k →
      ps N beta c r ≤ beta (r - 1) - beta (r + 2 * k - 1)
  | 0, r, _, h => by rw [ps_of_le beta c (by omega)]; simp
  | k + 1, r, hr, h => by
    by_cases hN : N ≤ r
    · rw [ps_of_le beta c hN]
      linarith [beta_anti (show r - 1 ≤ r + 2 * (k + 1) - 1 by omega)]
    · rw [ps_of_lt beta c (by omega)]
      have ih := ps_beta_le (N := N) hc k (r + 2) (by omega) (by omega)
      have hrec := beta_rec (r - 1)
      rw [show r - 1 + 1 = r by omega, show r - 1 + 2 = r + 1 by omega] at hrec
      rw [show r + 2 - 1 = r + 1 by omega, show r + 2 + 2 * k - 1 = r + 2 * (k + 1) - 1 by omega]
        at ih
      have hd : (c r : ℝ) * beta r ≤ cfA (r + 1) * beta r :=
        mul_le_mul_of_nonneg_right (hc r) (beta_pos r).le
      linarith

theorem ps_le_top {N r M : ℕ} {c : ℕ → ℕ} (hc : ∀ j, (c j : ℝ) ≤ cfA (j + 1)) (hr : 1 ≤ r)
    (hpar : r % 2 = M % 2) (hrM : r ≤ M + 2) (hN : N ≤ M + 2) :
    ps N beta c r ≤ beta (r - 1) - beta (M + 1) := by
  have := ps_beta_le (N := N) hc ((M + 2 - r) / 2) r hr (by omega)
  rwa [show r + 2 * ((M + 2 - r) / 2) - 1 = M + 1 by omega] at this

/-! The margin E and the window lemma W -/

theorem ostE_eq_sum (N : ℕ) (c : ℕ → ℕ) :
    ostE N c = ∑ j ∈ Finset.range N, (c j : ℝ) * eta j := by
  unfold ostE ostValue ostNum eta
  push_cast
  rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl (fun j _ => by ring)

theorem ostE_eq_ps (N : ℕ) (c : ℕ → ℕ) : ostE N c = ps N beta c 0 - ps N beta c 1 := by
  rw [ostE_eq_sum, sum_eq_ps, ps_eta, ps_eta]; ring

theorem margin_nonpos (N : ℕ) (c : ℕ → ℕ) (h1 : -1 < ostE N c) (h2 : ostE N c ≤ 0) :
    ⌈(ostValue N c : ℝ) * theta⌉ = (ostNum N c : ℤ) ∧
      delta (ostValue N c) = -ostE N c := by
  have hx : (ostValue N c : ℝ) * theta = ostNum N c + ostE N c := by unfold ostE; ring
  have hc : ⌈(ostValue N c : ℝ) * theta⌉ = (ostNum N c : ℤ) := by
    rw [Int.ceil_eq_iff, hx]; push_cast; constructor <;> linarith
  refine ⟨hc, ?_⟩
  unfold delta; rw [hc, hx]; push_cast; ring

theorem margin_pos (N : ℕ) (c : ℕ → ℕ) (h1 : 0 < ostE N c) (h2 : ostE N c < 1) :
    ⌈(ostValue N c : ℝ) * theta⌉ = (ostNum N c : ℤ) + 1 ∧
      delta (ostValue N c) = 1 - ostE N c := by
  have hx : (ostValue N c : ℝ) * theta = ostNum N c + ostE N c := by unfold ostE; ring
  have hc : ⌈(ostValue N c : ℝ) * theta⌉ = (ostNum N c : ℤ) + 1 := by
    rw [Int.ceil_eq_iff, hx]; push_cast; constructor <;> linarith
  refine ⟨hc, ?_⟩
  unfold delta; rw [hc, hx]; push_cast; ring

theorem tops {N : ℕ} (hN : 2 ≤ N) :
    oddTop N % 2 = 1 ∧ evenTop N % 2 = 0 ∧ oddTop N < N ∧ evenTop N < N ∧
      N ≤ oddTop N + 2 ∧ N ≤ evenTop N + 2 := by
  unfold oddTop evenTop
  simp only [Nat.odd_iff, Nat.even_iff]
  split_ifs <;> omega

theorem window {N : ℕ} {c : ℕ → ℕ} (hN : 2 ≤ N) (h : Admissible N c) :
    ps N beta c 0 ≤ beta 1 - beta (evenTop N + 1) ∧
      ps N beta c 1 ≤ beta 0 - beta (oddTop N + 1) := by
  obtain ⟨t1, t2, t3, t4, t5, t6⟩ := tops hN
  constructor
  · rw [ps_skip beta h.digit_zero]
    exact ps_le_top h.digit_le (by omega) (by omega) (by omega) t6
  · exact ps_le_top h.digit_le (by omega) (by omega) (by omega) t5

theorem ostE_bounds {N : ℕ} {c : ℕ → ℕ} (hN : 2 ≤ N) (h : Admissible N c) :
    -1 < ostE N c ∧ ostE N c < 1 / 2 := by
  obtain ⟨w0, w1⟩ := window hN h
  have := ps_nonneg (N := N) c (fun j => (beta_pos j).le) 0
  have := ps_nonneg (N := N) c (fun j => (beta_pos j).le) 1
  have := beta_pos (evenTop N + 1)
  have := beta_pos (oddTop N + 1)
  have := beta_lt_one 0
  have := beta_one_lt_half
  rw [ostE_eq_ps]
  constructor <;> linarith

theorem ostE_of_delta_lt_half {N : ℕ} {c : ℕ → ℕ} (hN : 2 ≤ N) (h : Admissible N c)
    (hd : delta (ostValue N c) < 1 / 2) :
    ostE N c ≤ 0 ∧ delta (ostValue N c) = -ostE N c := by
  obtain ⟨e1, e2⟩ := ostE_bounds hN h
  have hle : ostE N c ≤ 0 := by
    by_contra hcon
    have := (margin_pos N c (by linarith) (by linarith)).2
    linarith
  exact ⟨hle, (margin_nonpos N c e1 hle).2⟩

/-! Anchors and the even-anchor exclusion A -/

theorem Admissible.lt_of_ne {N : ℕ} {c : ℕ → ℕ} (h : Admissible N c) {j : ℕ} (hj : c j ≠ 0) :
    j < N := by
  by_contra hcon
  exact hj (h.1 j (by omega))

theorem ps_low {N r s : ℕ} (w : ℕ → ℝ) {c : ℕ → ℕ} (hrs : r ≤ s) (hpar : r % 2 = s % 2)
    (hz : ∀ i, r + 2 * i < s → c (r + 2 * i) = 0) : ps N w c r = ps N w c s := by
  rw [ps_shift w ((s - r) / 2) r (fun i hi => hz i (by omega))]
  congr 1; omega

theorem anchor_next_le {N : ℕ} {c : ℕ → ℕ} (h : Admissible N c) {m : ℕ} (hm : c m ≠ 0) :
    (c (m + 1) : ℝ) ≤ cfA (m + 2) - 1 := by
  have h1 : c (m + 1) ≤ cfA (m + 2) := h.2.2.1 (m + 1)
  have h2 : c (m + 1) ≠ cfA (m + 2) := fun he => hm (h.2.2.2 m he)
  have h3 : c (m + 1) + 1 ≤ cfA (m + 2) := by omega
  have : ((c (m + 1) + 1 : ℕ) : ℝ) ≤ cfA (m + 2) := by exact_mod_cast h3
  push_cast at this; linarith

theorem one_le_digit {c : ℕ → ℕ} {j : ℕ} (hj : c j ≠ 0) : (1 : ℝ) ≤ c j := by
  exact_mod_cast Nat.one_le_iff_ne_zero.mpr hj

theorem beta_le_head {N : ℕ} {c : ℕ → ℕ} {j : ℕ} (hj : c j ≠ 0) (hjN : j < N) :
    beta j ≤ ps N beta c j := by
  have h1 := ps_head (N := N) c (fun j => (beta_pos j).le) hjN
  have h2 := one_le_digit hj
  have h3 := beta_pos j
  nlinarith

theorem evenAnchor_E {N : ℕ} {c : ℕ → ℕ} (hN : 2 ≤ N) (h : Admissible N c) {m : ℕ}
    (hm : IsAnchor c m) (he : m % 2 = 0) :
    (m + 1 ≤ oddTop N → beta (m + 1) + beta (oddTop N + 1) ≤ ostE N c) ∧
      (m = evenTop N → oddTop N < evenTop N → beta (evenTop N) ≤ ostE N c) := by
  obtain ⟨t1, t2, t3, t4, t5, t6⟩ := tops hN
  have hmN := h.lt_of_ne hm.1
  have hB : beta m ≤ ps N beta c 0 := by
    rw [ps_low beta (s := m) (by omega) (by omega) (fun i hi => hm.2 _ (by omega))]
    exact beta_le_head hm.1 hmN
  have hA : ps N beta c 1 = ps N beta c (m + 1) :=
    ps_low beta (by omega) (by omega) (fun i hi => hm.2 _ (by omega))
  rw [ostE_eq_ps, hA]
  constructor
  · intro hm1
    rw [ps_of_lt (r := m + 1) beta c (by omega)]
    have h1 := anchor_next_le h hm.1
    have h2 : (c (m + 1) : ℝ) * beta (m + 1) ≤ (cfA (m + 2) - 1) * beta (m + 1) :=
      mul_le_mul_of_nonneg_right h1 (beta_pos _).le
    have h3 := ps_le_top (N := N) (r := m + 3) (M := oddTop N) h.digit_le (by omega) (by omega)
      (by omega) t5
    rw [show m + 3 - 1 = m + 2 by omega] at h3
    have h4 := beta_rec m
    linarith
  · intro hmM hlt
    rw [ps_of_le (r := m + 1) beta c (by omega)]
    rw [← hmM]; linarith

theorem evenAnchor_delta {N : ℕ} {c : ℕ → ℕ} (hN : 2 ≤ N) (h : Admissible N c) {m : ℕ}
    (hm : IsAnchor c m) (he : m % 2 = 0) : 1 / 2 < delta (ostValue N c) := by
  obtain ⟨t1, t2, t3, t4, t5, t6⟩ := tops hN
  have hmN := h.lt_of_ne hm.1
  obtain ⟨e1, e2⟩ := evenAnchor_E hN h hm he
  have hpos : 0 < ostE N c := by
    rcases (show m + 1 ≤ oddTop N ∨ (m = evenTop N ∧ oddTop N < evenTop N) by omega) with
      hc | ⟨hc1, hc2⟩
    · have := e1 hc; linarith [beta_pos (m + 1), beta_pos (oddTop N + 1)]
    · have := e2 hc1 hc2; linarith [beta_pos (evenTop N)]
  have hlt := (ostE_bounds hN h).2
  rw [(margin_pos N c hpos (by linarith)).2]
  linarith

theorem anchor_odd {N : ℕ} {c : ℕ → ℕ} (hN : 2 ≤ N) (h : Admissible N c)
    (hd : delta (ostValue N c) < 1 / 2) {m : ℕ} (hm : IsAnchor c m) : m % 2 = 1 := by
  rcases Nat.mod_two_eq_zero_or_one m with he | ho
  · have := evenAnchor_delta hN h hm he; linarith
  · exact ho

/-! Anchor floors F -/

theorem delta_eq_ps {N : ℕ} {c : ℕ → ℕ} (hN : 2 ≤ N) (h : Admissible N c)
    (hd : delta (ostValue N c) < 1 / 2) :
    delta (ostValue N c) = ps N beta c 1 - ps N beta c 0 := by
  rw [(ostE_of_delta_lt_half hN h hd).2, ostE_eq_ps]; ring

theorem anchor_floor {N : ℕ} {c : ℕ → ℕ} (hN : 2 ≤ N) (h : Admissible N c)
    (hd : delta (ostValue N c) < 1 / 2) {m : ℕ} (hm : IsAnchor c m) :
    anchorFloor N m ≤ delta (ostValue N c) := by
  obtain ⟨t1, t2, t3, t4, t5, t6⟩ := tops hN
  have ho := anchor_odd hN h hd hm
  have hmN := h.lt_of_ne hm.1
  have hA : beta m ≤ ps N beta c 1 := by
    rw [ps_low beta (s := m) (by omega) (by omega) (fun i hi => hm.2 _ (by omega))]
    exact beta_le_head hm.1 hmN
  have hB : ps N beta c 0 = ps N beta c (m + 1) :=
    ps_low beta (by omega) (by omega) (fun i hi => hm.2 _ (by omega))
  rw [delta_eq_ps hN h hd, hB]
  unfold anchorFloor
  split_ifs with hM
  · rw [ps_of_le (r := m + 1) beta c (by omega)]; linarith
  · rw [ps_of_lt (r := m + 1) beta c (by omega)]
    have h1 := anchor_next_le h hm.1
    have h2 : (c (m + 1) : ℝ) * beta (m + 1) ≤ (cfA (m + 2) - 1) * beta (m + 1) :=
      mul_le_mul_of_nonneg_right h1 (beta_pos _).le
    have h3 := ps_le_top (N := N) (r := m + 3) (M := evenTop N) h.digit_le (by omega) (by omega)
      (by omega) t6
    rw [show m + 3 - 1 = m + 2 by omega] at h3
    have h4 := beta_rec m
    linarith

/-! Even-site floors Ev -/

theorem site_floor {N : ℕ} {c : ℕ → ℕ} (hN : 2 ≤ N) (h : Admissible N c)
    (hd : delta (ostValue N c) < 1 / 2) {m : ℕ} (hm : IsAnchor c m) {i : ℕ}
    (hi : IsLowestEven c i) :
    (c i ≤ cfA (i + 1) - 1 → 2 ≤ cfA (i + 1) ∧ floorCA N i ≤ delta (ostValue N c)) ∧
      (c i = cfA (i + 1) → m + 3 ≤ i ∧ floorCB N i ≤ delta (ostValue N c)) := by
  obtain ⟨t1, t2, t3, t4, t5, t6⟩ := tops hN
  have ho := anchor_odd hN h hd hm
  have hmN := h.lt_of_ne hm.1
  have hiN := h.lt_of_ne hi.2.1
  have hie : i % 2 = 0 := Nat.even_iff.mp hi.1
  have hmi : m < i := by
    by_contra hcon
    rcases (show i < m ∨ i = m by omega) with hc | hc
    · exact hi.2.1 (hm.2 i hc)
    · omega
  have hA : beta m ≤ ps N beta c 1 := by
    rw [ps_low beta (s := m) (by omega) (by omega) (fun i hi => hm.2 _ (by omega))]
    exact beta_le_head hm.1 hmN
  have hB : ps N beta c 0 = ps N beta c i :=
    ps_low beta (by omega) (by omega) (fun t ht => hi.2.2 _ ht (ev (by omega)))
  rw [delta_eq_ps hN h hd, hB]
  constructor
  · intro hca
    have ha2 : 2 ≤ cfA (i + 1) := by have := hi.2.1; omega
    refine ⟨ha2, ?_⟩
    rw [ps_of_lt (r := i) beta c hiN]
    have h1 : (c i : ℝ) ≤ cfA (i + 1) - 1 := by
      have h3 : c i + 1 ≤ cfA (i + 1) := by omega
      have : ((c i + 1 : ℕ) : ℝ) ≤ cfA (i + 1) := by exact_mod_cast h3
      push_cast at this; linarith
    have h2 : (c i : ℝ) * beta i ≤ (cfA (i + 1) - 1) * beta i :=
      mul_le_mul_of_nonneg_right h1 (beta_pos _).le
    have h3 := ps_le_top (N := N) (r := i + 2) (M := evenTop N) h.digit_le (by omega) (by omega)
      (by omega) t6
    rw [show i + 2 - 1 = i + 1 by omega] at h3
    have h4 := beta_rec (i - 1)
    rw [show i - 1 + 1 = i by omega, show i - 1 + 2 = i + 1 by omega] at h4
    have h5 := beta_anti (show m ≤ i - 1 by omega)
    unfold floorCA
    linarith
  · intro hcb
    have hz : c (i - 1) = 0 := h.2.2.2 (i - 1) (by
      rw [show i - 1 + 1 = i by omega, show i - 1 + 2 = i + 1 by omega]; exact hcb)
    have hm3 : m + 3 ≤ i := by
      rcases (show m = i - 1 ∨ m + 3 ≤ i by omega) with hc | hc
      · rw [hc] at hm; exact absurd hz hm.1
      · exact hc
    refine ⟨hm3, ?_⟩
    have h3 := ps_le_top (N := N) (r := i) (M := evenTop N) h.digit_le (by omega) (by omega)
      (by omega) t6
    have h4 := beta_rec (i - 3)
    rw [show i - 3 + 1 = i - 2 by omega, show i - 3 + 2 = i - 1 by omega] at h4
    have h5 := beta_anti (show m ≤ i - 3 by omega)
    unfold floorCB
    linarith

/-! Convergent-difference witnesses -/

/-- The capped stack `c_j = a_{j+1}` at `j = r, r + 2, ..., r + 2k - 2`. -/
noncomputable def stk (r k j : ℕ) : ℕ :=
  if r ≤ j ∧ j < r + 2 * k ∧ (j - r) % 2 = 0 then cfA (j + 1) else 0

/-- The witness digit vector: `1` at `s`, `u` at `t`, and the capped stack
from `r` with `k` sites. -/
noncomputable def wv (s t u r k j : ℕ) : ℕ :=
  (if j = s then 1 else 0) + (if j = t then u else 0) + stk r k j

theorem stk_succ (r k j : ℕ) :
    stk r (k + 1) j = stk r k j + (if j = r + 2 * k then cfA (j + 1) else 0) := by
  unfold stk; split_ifs <;> first | contradiction | omega

theorem sum_stk {N : ℕ} {w : ℕ → ℝ}
    (hw : ∀ j, 1 ≤ j → w (j + 1) = cfA (j + 1) * w j + w (j - 1)) :
    ∀ k r, 1 ≤ r → r + 2 * k ≤ N + 1 →
      ∑ j ∈ Finset.range N, (stk r k j : ℝ) * w j = w (r + 2 * k - 1) - w (r - 1)
  | 0, r, _, _ => by
    have : ∀ j, stk r 0 j = 0 := fun j => by unfold stk; split_ifs <;> first | contradiction | omega
    simp [this]
  | k + 1, r, hr, hk => by
    have ih := sum_stk (N := N) hw k r hr (by omega)
    have e : ∀ j, (stk r (k + 1) j : ℝ) * w j =
        (stk r k j : ℝ) * w j + (if j = r + 2 * k then (cfA (j + 1) : ℝ) * w j else 0) := by
      intro j; rw [stk_succ]; push_cast; split_ifs <;> ring
    rw [Finset.sum_congr rfl (fun j _ => e j), Finset.sum_add_distrib, ih,
      Finset.sum_ite_eq' (Finset.range N) (r + 2 * k) (fun j => (cfA (j + 1) : ℝ) * w j),
      ite_eq_left (Finset.mem_range.mpr (by omega))]
    have := hw (r + 2 * k) (by omega)
    rw [show r + 2 * (k + 1) - 1 = r + 2 * k + 1 by omega, this]
    ring

theorem sum_wv {N s t u r k : ℕ} {w : ℕ → ℝ}
    (hw : ∀ j, 1 ≤ j → w (j + 1) = cfA (j + 1) * w j + w (j - 1)) (hs : s < N) (ht : t < N)
    (hr : 1 ≤ r) (hk : r + 2 * k ≤ N + 1) :
    ∑ j ∈ Finset.range N, (wv s t u r k j : ℝ) * w j =
      w s + u * w t + (w (r + 2 * k - 1) - w (r - 1)) := by
  have e : ∀ j, (wv s t u r k j : ℝ) * w j = (if j = s then w j else 0) +
      (if j = t then (u : ℝ) * w j else 0) + (stk r k j : ℝ) * w j := by
    intro j; unfold wv; push_cast; split_ifs <;> ring
  rw [Finset.sum_congr rfl (fun j _ => e j), Finset.sum_add_distrib, Finset.sum_add_distrib,
    Finset.sum_ite_eq' (Finset.range N) s (fun j => w j),
    Finset.sum_ite_eq' (Finset.range N) t (fun j => (u : ℝ) * w j),
    ite_eq_left (Finset.mem_range.mpr hs), ite_eq_left (Finset.mem_range.mpr ht), sum_stk hw k r hr hk]

theorem hw_den : ∀ j, 1 ≤ j →
    (convDen (j + 1) : ℝ) = cfA (j + 1) * convDen j + convDen (j - 1)
  | j + 1, _ => by rw [show j + 1 + 1 = j + 2 by omega, convDen_rec]; simp

theorem hw_eta : ∀ j, 1 ≤ j → eta (j + 1) = cfA (j + 1) * eta j + eta (j - 1)
  | j + 1, _ => by rw [show j + 1 + 1 = j + 2 by omega, eta_rec]; simp

theorem ostValue_cast (N : ℕ) (c : ℕ → ℕ) :
    (ostValue N c : ℝ) = ∑ j ∈ Finset.range N, (c j : ℝ) * convDen j := by
  unfold ostValue; push_cast; rfl

/-- The anchor-floor / case-CA witness: `1` at the odd anchor `s`,
`u = a_{t+1} - 1` at `t = s + 1`, then the capped even sites up to `M2`. -/
theorem wF_facts {N s t u r k : ℕ} (hN : 2 ≤ N) (ht : t = s + 1) (hr : r = s + 3)
    (hs : s % 2 = 1) (hu : u + 1 = cfA (t + 1)) (htop : r + 2 * k = evenTop N + 2) :
    Admissible N (wv s t u r k) ∧ IsAnchor (wv s t u r k) s ∧ wv s t u r k t = u ∧
      (∀ j < t, j % 2 = 0 → wv s t u r k j = 0) ∧
      ostValue N (wv s t u r k) = convDen (evenTop N + 1) - convDen t ∧
      ostE N (wv s t u r k) = -(beta t + beta (evenTop N + 1)) := by
  obtain ⟨t1, t2, t3, t4, t5, t6⟩ := tops hN
  subst ht hr
  have hu2 : u + 1 = cfA (s + 2) := hu
  have hval : wv s (s + 1) u (s + 3) k (s + 1) = u := by unfold wv stk; split_ifs <;> first | contradiction | omega
  refine ⟨⟨fun j hj => ?_, ?_, fun j => ?_, fun j hj => ?_⟩, ⟨?_, fun j hj => ?_⟩, hval,
    fun j hj hj2 => ?_, ?_, ?_⟩
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · by_cases hj1 : j = s + 1
    · subst hj1; rw [hval]; show u ≤ cfA (s + 1 + 1); omega
    · have := cfA_pos j
      unfold wv stk; split_ifs <;> first | contradiction | omega
  · by_cases hjs : j = s
    · subst hjs; rw [hval] at hj; omega
    · have ha : 1 ≤ cfA (j + 2) := cfA_pos (j + 1)
      unfold wv stk at hj ⊢; split_ifs at hj ⊢ <;> first | contradiction | omega
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · have hv := ostValue_cast N (wv s (s + 1) u (s + 3) k)
    rw [sum_wv hw_den (by omega) (by omega) (by omega) (by omega)] at hv
    rw [show s + 3 + 2 * k - 1 = evenTop N + 1 by omega, show s + 3 - 1 = s + 2 by omega,
      convDen_rec s] at hv
    have hu' : (u : ℝ) + 1 = cfA (s + 2) := by exact_mod_cast hu
    have hle : convDen (s + 1) ≤ convDen (evenTop N + 1) := convDen_mono (by omega)
    have : ((convDen (evenTop N + 1) - convDen (s + 1) : ℕ) : ℝ) =
        convDen (evenTop N + 1) - convDen (s + 1) := Nat.cast_sub hle
    have h2 : (ostValue N (wv s (s + 1) u (s + 3) k) : ℝ) =
        ((convDen (evenTop N + 1) - convDen (s + 1) : ℕ) : ℝ) := by
      rw [this, hv, ← hu']; ring
    exact_mod_cast h2
  · rw [ostE_eq_sum, sum_wv hw_eta (by omega) (by omega) (by omega) (by omega),
      show s + 3 + 2 * k - 1 = evenTop N + 1 by omega, show s + 3 - 1 = s + 2 by omega, eta_rec s,
      eta_even (j := s + 1) (ev (by omega)), eta_odd (j := evenTop N + 1) (od (by omega))]
    have hu' : (u : ℝ) + 1 = cfA (s + 2) := by exact_mod_cast hu
    rw [← hu']; ring

/-- The case-CB witness: `1` at the odd anchor `s`, then the capped even
sites from `r = s + 3` up to `M2`. -/
theorem wB_facts {N s r k : ℕ} (hN : 2 ≤ N) (hr : r = s + 3) (hs : s % 2 = 1) (hk : 1 ≤ k)
    (htop : r + 2 * k = evenTop N + 2) :
    Admissible N (wv s s 0 r k) ∧ IsAnchor (wv s s 0 r k) s ∧ wv s s 0 r k r = cfA (r + 1) ∧
      (∀ j < r, j % 2 = 0 → wv s s 0 r k j = 0) ∧
      ostValue N (wv s s 0 r k) = convDen (evenTop N + 1) - cfA (r - 1) * convDen (r - 2) ∧
      ostE N (wv s s 0 r k) = -(cfA (r - 1) * beta (r - 2) + beta (evenTop N + 1)) := by
  obtain ⟨t1, t2, t3, t4, t5, t6⟩ := tops hN
  subst hr
  refine ⟨⟨fun j hj => ?_, ?_, fun j => ?_, fun j hj => ?_⟩, ⟨?_, fun j hj => ?_⟩, ?_,
    fun j hj hj2 => ?_, ?_, ?_⟩
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · have := cfA_pos j
    unfold wv stk; split_ifs <;> first | contradiction | omega
  · have ha : 1 ≤ cfA (j + 2) := cfA_pos (j + 1)
    unfold wv stk at hj ⊢; split_ifs at hj ⊢ <;> first | contradiction | omega
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · have hv := ostValue_cast N (wv s s 0 (s + 3) k)
    rw [sum_wv hw_den (by omega) (by omega) (by omega) (by omega)] at hv
    rw [show s + 3 + 2 * k - 1 = evenTop N + 1 by omega, show s + 3 - 1 = s + 2 by omega,
      convDen_rec s] at hv
    rw [show s + 3 - 1 = s + 2 by omega, show s + 3 - 2 = s + 1 by omega]
    have hle : cfA (s + 2) * convDen (s + 1) ≤ convDen (evenTop N + 1) := by
      have h1 : convDen (s + 2) ≤ convDen (evenTop N + 1) := convDen_mono (by omega)
      have h2 : convDen (s + 2) = cfA (s + 2) * convDen (s + 1) + convDen s := rfl
      omega
    have : ((convDen (evenTop N + 1) - cfA (s + 2) * convDen (s + 1) : ℕ) : ℝ) =
        convDen (evenTop N + 1) - cfA (s + 2) * convDen (s + 1) := by
      rw [Nat.cast_sub hle]; push_cast; ring
    have h2 : (ostValue N (wv s s 0 (s + 3) k) : ℝ) =
        ((convDen (evenTop N + 1) - cfA (s + 2) * convDen (s + 1) : ℕ) : ℝ) := by
      rw [this, hv]; ring
    exact_mod_cast h2
  · rw [ostE_eq_sum, sum_wv hw_eta (by omega) (by omega) (by omega) (by omega),
      show s + 3 + 2 * k - 1 = evenTop N + 1 by omega, show s + 3 - 1 = s + 2 by omega,
      show s + 3 - 2 = s + 1 by omega, eta_odd (j := s) (od hs),
      eta_odd (j := s + 2) (od (by omega)), eta_odd (j := evenTop N + 1) (od (by omega)),
      beta_rec s]
    push_cast; ring

/-- The bare convergent witness: a single digit `1` at `s`. -/
theorem wS_facts {N s : ℕ} (hs1 : 1 ≤ s) (hsN : s < N) :
    Admissible N (wv s s 0 1 0) ∧ IsAnchor (wv s s 0 1 0) s ∧
      ostValue N (wv s s 0 1 0) = convDen s ∧ ostE N (wv s s 0 1 0) = eta s := by
  refine ⟨⟨fun j hj => ?_, ?_, fun j => ?_, fun j hj => ?_⟩, ⟨?_, fun j hj => ?_⟩, ?_, ?_⟩
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · have := cfA_pos j
    unfold wv stk; split_ifs <;> first | contradiction | omega
  · have ha : 1 ≤ cfA (j + 2) := cfA_pos (j + 1)
    unfold wv stk at hj ⊢; split_ifs at hj ⊢ <;> first | contradiction | omega
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · unfold wv stk; split_ifs <;> first | contradiction | omega
  · have hv := ostValue_cast N (wv s s 0 1 0)
    rw [sum_wv hw_den hsN hsN (le_refl 1) (by omega)] at hv
    have h2 : (ostValue N (wv s s 0 1 0) : ℝ) = (convDen s : ℝ) := by rw [hv]; simp
    exact_mod_cast h2
  · rw [ostE_eq_sum, sum_wv hw_eta hsN hsN (le_refl 1) (by omega)]; simp

theorem pair_lt_half {m M : ℕ} (hm : 1 ≤ m) (hM : m + 1 ≤ M) :
    beta (m + 1) + beta (M + 1) < 1 / 2 := by
  have h1 := beta_anti (show m + 2 ≤ M + 1 by omega)
  have h2 := beta_rec m
  have h3 : (1 : ℝ) ≤ cfA (m + 2) := by exact_mod_cast cfA_pos (m + 1)
  have h4 := beta_anti hm
  have h5 := beta_one_lt_half
  have h6 := beta_pos (m + 1)
  nlinarith

theorem IsRep.bounds {N b : ℕ} {c : ℕ → ℕ} (h : IsRep N c b) {m : ℕ} (hm : c m ≠ 0) :
    1 ≤ b ∧ b < convDen N := by
  obtain ⟨hadm, rfl⟩ := h
  exact ⟨ostValue_pos hadm (fun h0 => hm (by rw [h0]; rfl)), ostValue_lt N c hadm⟩

/-! The statement parts -/

theorem dichotomy_holds : dichotomy := by
  intro Mc hMc b c hc _ _
  obtain ⟨hadm, rfl⟩ := hc
  exact ⟨fun hd m hm => od (anchor_odd hMc hadm hd hm),
    fun m hm he => evenAnchor_delta hMc hadm hm (Nat.even_iff.mp he)⟩

theorem evenAnchorFloor_holds : evenAnchorFloor := by
  intro Mc hMc
  obtain ⟨t1, t2, t3, t4, t5, t6⟩ := tops hMc
  refine ⟨fun b c hc _ _ m hm he => ?_, fun hlt => ?_⟩
  · obtain ⟨hadm, rfl⟩ := hc
    exact evenAnchor_E hMc hadm hm (Nat.even_iff.mp he)
  · obtain ⟨a1, a2, a3, a4⟩ := wS_facts (N := Mc) (s := evenTop Mc) (by omega) t4
    exact ⟨_, ⟨a1, a3⟩, a2, by rw [a4, eta_even (ev t2)]⟩

theorem anchorFloors_holds : anchorFloors := by
  intro Mc hMc
  obtain ⟨t1, t2, t3, t4, t5, t6⟩ := tops hMc
  refine ⟨fun b c hc _ _ hd m hm => ?_, fun m hm hm2 => ?_, fun hlt => ?_⟩
  · obtain ⟨hadm, rfl⟩ := hc
    exact anchor_floor hMc hadm hd hm
  · have hmo := Nat.odd_iff.mp hm
    obtain ⟨a1, a2, _, _, a5, a6⟩ := wF_facts (N := Mc) (s := m) (t := m + 1)
      (u := cfA (m + 1 + 1) - 1) (r := m + 3) (k := (evenTop Mc - m - 1) / 2) hMc rfl rfl hmo
      (by have := cfA_pos (m + 1); omega) (by omega)
    have hF : anchorFloor Mc m = beta (m + 1) + beta (evenTop Mc + 1) := by
      unfold anchorFloor; rw [ite_eq_right (by omega)]
    have hb := (ostE_bounds hMc a1).1
    have hd := (margin_nonpos Mc _ hb (by
      rw [a6]; linarith [beta_pos (m + 1), beta_pos (evenTop Mc + 1)])).2
    refine ⟨_, ⟨a1, a5⟩, a2, ?_, ?_⟩
    · rw [← a5, hd, a6, hF]; ring
    · rw [hF]; exact pair_lt_half (by omega) hm2
  · obtain ⟨a1, a2, a3, a4⟩ := wS_facts (N := Mc) (s := oddTop Mc) (by omega) t3
    have hF : anchorFloor Mc (oddTop Mc) = beta (oddTop Mc) := by
      unfold anchorFloor; rw [ite_eq_left hlt]
    have he : ostE Mc (wv (oddTop Mc) (oddTop Mc) 0 1 0) = -beta (oddTop Mc) := by
      rw [a4, eta_odd (od t1)]
    have hb := (ostE_bounds hMc a1).1
    have hd := (margin_nonpos Mc _ hb (by rw [he]; linarith [beta_pos (oddTop Mc)])).2
    refine ⟨_, ⟨a1, a3⟩, a2, ?_, ?_⟩
    · rw [← a3, hd, he, hF]; ring
    · rw [hF]
      have := beta_anti (show 1 ≤ oddTop Mc by omega)
      linarith [beta_one_lt_half]

theorem siteFloor_le {N : ℕ} {c : ℕ → ℕ} (hN : 2 ≤ N) (h : Admissible N c)
    (hd : delta (ostValue N c) < 1 / 2) {m : ℕ} (hm : IsAnchor c m) {mLo : ℕ} (hmL : mLo ≤ m)
    {i : ℕ} (hi : IsLowestEven c i) :
    siteFloor mLo N i ≤ ((delta (ostValue N c) : ℝ) : WithTop ℝ) := by
  obtain ⟨hA, hB⟩ := site_floor hN h hd hm hi
  unfold siteFloor
  have hci : c i ≤ cfA (i + 1) := h.2.2.1 i
  rcases (show c i ≤ cfA (i + 1) - 1 ∨ c i = cfA (i + 1) by omega) with hc | hc
  · obtain ⟨ha, hf⟩ := hA hc
    rw [ite_eq_left ha]
    exact inf_le_left.trans (WithTop.coe_le_coe.mpr hf)
  · obtain ⟨hm3, hf⟩ := hB hc
    rw [ite_eq_left (show mLo + 3 ≤ i by omega)]
    exact inf_le_right.trans (WithTop.coe_le_coe.mpr hf)

theorem evenSiteFloors_holds : evenSiteFloors := by
  intro Mc hMc mLo
  obtain ⟨t1, t2, t3, t4, t5, t6⟩ := tops hMc
  refine ⟨fun b c hc _ _ hd m hm _ hmL i hi => ?_, fun i hie hi1 hi2 ha => ?_,
    fun i hie hi1 hi2 => ?_⟩
  · obtain ⟨hadm, rfl⟩ := hc
    obtain ⟨hA, hB⟩ := site_floor hMc hadm hd hm hi
    exact ⟨hA, fun h => ⟨by have := (hB h).1; omega, (hB h).2⟩,
      siteFloor_le hMc hadm hd hm hmL hi⟩
  · have hie' := Nat.even_iff.mp hie
    obtain ⟨a1, a2, a3, a4, a5, a6⟩ := wF_facts (N := Mc) (s := i - 1) (t := i)
      (u := cfA (i + 1) - 1) (r := i + 2) (k := (evenTop Mc - i) / 2) hMc (by omega) (by omega)
      (by omega) (by omega) (by omega)
    have hb := (ostE_bounds hMc a1).1
    have hd := (margin_nonpos Mc _ hb (by
      rw [a6]; linarith [beta_pos i, beta_pos (evenTop Mc + 1)])).2
    refine ⟨_, ⟨a1, a5⟩, a2, ⟨hie, by rw [a3]; omega, fun j hj hje => a4 j hj
      (Nat.even_iff.mp hje)⟩, a3, ?_, ?_⟩
    · rw [← a5, hd, a6]; unfold floorCA; ring
    · have := pair_lt_half (m := i - 1) (M := evenTop Mc) (by omega) (by omega)
      rw [show i - 1 + 1 = i by omega] at this
      unfold floorCA; exact this
  · have hie' := Nat.even_iff.mp hie
    obtain ⟨a1, a2, a3, a4, a5, a6⟩ := wB_facts (N := Mc) (s := i - 3) (r := i)
      (k := (evenTop Mc - i) / 2 + 1) hMc (by omega) (by omega) (by omega) (by omega)
    have hb := (ostE_bounds hMc a1).1
    have hrec := beta_rec (i - 3)
    rw [show i - 3 + 1 = i - 2 by omega, show i - 3 + 2 = i - 1 by omega] at hrec
    have hlt := beta_strict (show i - 1 < evenTop Mc + 1 by omega)
    have hpos := beta_pos (evenTop Mc + 1)
    have hd := (margin_nonpos Mc _ hb (by
      rw [a6]; nlinarith [beta_pos (i - 2), (by exact_mod_cast cfA_pos (i - 2) :
        (1 : ℝ) ≤ cfA (i - 2 + 1))])).2
    refine ⟨_, ⟨a1, a5⟩, a2, ⟨hie, by rw [a3]; have := cfA_pos i; omega,
      fun j hj hje => a4 j hj (Nat.even_iff.mp hje)⟩, a3, ?_, ?_⟩
    · rw [← a5, hd, a6]; unfold floorCB; ring
    · have := beta_anti (show 1 ≤ i - 3 by omega)
      unfold floorCB
      linarith [beta_one_lt_half]

/-! The support theorem S -/

theorem oddBand_margin {N : ℕ} {c : ℕ → ℕ} (hN : 2 ≤ N) (h : Admissible N c)
    (hev : ∀ j, j % 2 = 0 → c j = 0) :
    delta (ostValue N c) = ∑ j ∈ Finset.range N, (c j : ℝ) * beta j ∧
      ⌈(ostValue N c : ℝ) * theta⌉ = (ostNum N c : ℤ) := by
  have h0 : ps N beta c 0 = 0 := ps_vanish beta (fun i => hev _ (by omega))
  have hE : ostE N c = -ps N beta c 1 := by rw [ostE_eq_ps, h0]; ring
  have hb := (ostE_bounds hN h).1
  have hnn := ps_nonneg (N := N) c (fun j => (beta_pos j).le) 1
  obtain ⟨hc, hd⟩ := margin_nonpos N c hb (by rw [hE]; linarith)
  refine ⟨?_, hc⟩
  rw [hd, hE, sum_eq_ps, h0]; ring

theorem band_forward {Mc mLo : ℕ} (hMc : 2 ≤ Mc) (hmLo : mLo % 2 = 1) (h3 : 3 ≤ mLo)
    (hmM : mLo ≤ oddTop Mc) {c : ℕ → ℕ} (hadm : Admissible Mc c)
    (hlt : ((delta (ostValue Mc c) : ℝ) : WithTop ℝ) < eps5 mLo Mc) :
    InOddBand mLo Mc c ∧ ∀ j, j % 2 = 0 → c j = 0 := by
  obtain ⟨t1, t2, t3, t4, t5, t6⟩ := tops hMc
  have hFa : anchorFloor Mc (mLo - 2) = beta (mLo - 1) + beta (evenTop Mc + 1) := by
    unfold anchorFloor; rw [ite_eq_right (by omega), show mLo - 2 + 1 = mLo - 1 by omega]
  have hFhalf : anchorFloor Mc (mLo - 2) < 1 / 2 := by
    have := pair_lt_half (m := mLo - 2) (M := evenTop Mc) (by omega) (by omega)
    rw [show mLo - 2 + 1 = mLo - 1 by omega] at this
    rw [hFa]; exact this
  unfold eps5 at hlt
  rw [lt_inf_iff] at hlt
  obtain ⟨hlA, hlE⟩ := hlt
  have hdA : delta (ostValue Mc c) < anchorFloor Mc (mLo - 2) := WithTop.coe_lt_coe.mp hlA
  have hd : delta (ostValue Mc c) < 1 / 2 := by linarith
  by_cases hc0 : c = 0
  · subst hc0
    exact ⟨fun j hj => absurd rfl hj, fun _ _ => rfl⟩
  have hex : ∃ j, c j ≠ 0 := Function.ne_iff.mp hc0
  have hm : IsAnchor c (Nat.find hex) :=
    ⟨Nat.find_spec hex, fun j hj => by
      by_contra hne; exact Nat.find_min hex hj hne⟩
  have hmo := anchor_odd hMc hadm hd hm
  have hmL : mLo ≤ Nat.find hex := by
    by_contra hcon
    have hF := anchor_floor hMc hadm hd hm
    have : anchorFloor Mc (mLo - 2) ≤ anchorFloor Mc (Nat.find hex) := by
      rw [hFa]; unfold anchorFloor; rw [ite_eq_right (by omega)]
      have := beta_anti (show Nat.find hex + 1 ≤ mLo - 1 by omega); linarith
    linarith
  have hev : ∀ j, j % 2 = 0 → c j = 0 := by
    by_contra hcon
    have hex2 : ∃ j, j % 2 = 0 ∧ c j ≠ 0 := by
      by_contra hn
      exact hcon (fun j hj => by by_contra hne; exact hn ⟨j, hj, hne⟩)
    have hi : IsLowestEven c (Nat.find hex2) :=
      ⟨ev (Nat.find_spec hex2).1, (Nat.find_spec hex2).2, fun j hj hje => by
        by_contra hne; exact Nat.find_min hex2 hj ⟨Nat.even_iff.mp hje, hne⟩⟩
    have hsf := siteFloor_le hMc hadm hd hm hmL hi
    have hiN := hadm.lt_of_ne hi.2.1
    have hie := (Nat.find_spec hex2).1
    have him : Nat.find hex ≤ Nat.find hex2 := Nat.find_min' hex hi.2.1
    have hmem : Nat.find hex2 ∈ (Finset.Ioc mLo (evenTop Mc)).filter Even := by
      rw [Finset.mem_filter, Finset.mem_Ioc]
      refine ⟨⟨?_, ?_⟩, hi.1⟩
      · rcases (show Nat.find hex < Nat.find hex2 ∨ Nat.find hex = Nat.find hex2 by omega) with
          hc | hc
        · omega
        · omega
      · omega
    have hinf : gammaEven mLo Mc ≤ siteFloor mLo Mc (Nat.find hex2) := Finset.inf_le hmem
    exact absurd (lt_of_le_of_lt (hinf.trans hsf) hlE) (lt_irrefl _)
  refine ⟨fun j hj => ⟨od ?_, ?_, ?_⟩, hev⟩
  · rcases Nat.mod_two_eq_zero_or_one j with h0 | h1
    · exact absurd (hev j h0) hj
    · exact h1
  · exact le_trans hmL (Nat.find_min' hex hj)
  · have := hadm.lt_of_ne hj
    have : j % 2 = 1 := by
      rcases Nat.mod_two_eq_zero_or_one j with h0 | h1
      · exact absurd (hev j h0) hj
      · exact h1
    omega

theorem supportTheorem_holds : supportTheorem := by
  intro Mc hMc mLo hmLo h3 hmM
  obtain ⟨t1, t2, t3, t4, t5, t6⟩ := tops hMc
  have hmo := Nat.odd_iff.mp hmLo
  have bandEven : ∀ c : ℕ → ℕ, InOddBand mLo Mc c → ∀ j, j % 2 = 0 → c j = 0 := by
    intro c hb j hj
    by_contra hne
    have := Nat.odd_iff.mp (hb j hne).1
    omega
  refine ⟨fun b c hc _ _ hlt => ?_, fun c hadm hb => oddBand_margin hMc hadm (bandEven c hb),
    fun eps heps b => ⟨fun ⟨hb1, hbq, hd⟩ => ?_, fun ⟨c, hadm, hb, hc0, hv, hs⟩ => ?_⟩, ?_⟩
  · obtain ⟨hadm, rfl⟩ := hc
    obtain ⟨hb, hev⟩ := band_forward hMc hmo h3 hmM hadm hlt
    exact ⟨hb, oddBand_margin hMc hadm hev⟩
  · obtain ⟨c, hadm, rfl⟩ := exists_rep Mc b hbq
    have hlt : ((delta (ostValue Mc c) : ℝ) : WithTop ℝ) < eps5 mLo Mc :=
      lt_of_lt_of_le (WithTop.coe_lt_coe.mpr hd) heps
    obtain ⟨hb, hev⟩ := band_forward hMc hmo h3 hmM hadm hlt
    refine ⟨c, hadm, hb, fun h0 => ?_, rfl, ?_⟩
    · subst h0; simp [ostValue] at hb1
    · rw [← (oddBand_margin hMc hadm hev).1]; exact hd
  · subst hv
    refine ⟨ostValue_pos hadm hc0, ostValue_lt Mc c hadm, ?_⟩
    rw [(oddBand_margin hMc hadm (bandEven c hb)).1]; exact hs
  · have AF := anchorFloors_holds Mc hMc
    have ES := evenSiteFloors_holds Mc hMc mLo
    rcases le_or_gt ((anchorFloor Mc (mLo - 2) : ℝ) : WithTop ℝ) (gammaEven mLo Mc) with
      hle | hlt
    · have he5 : eps5 mLo Mc = ((anchorFloor Mc (mLo - 2) : ℝ) : WithTop ℝ) :=
        inf_eq_left.mpr hle
      obtain ⟨c, hc, hm, hd, _⟩ := AF.2.1 (mLo - 2) (od (by omega)) (by omega)
      obtain ⟨hb1, hbq⟩ := hc.bounds hm.1
      refine ⟨_, c, hc, hb1, hbq, by rw [hd, he5], fun hb => ?_⟩
      have := (hb _ hm.1).2.1
      omega
    · have he5 : eps5 mLo Mc = gammaEven mLo Mc := inf_eq_right.mpr hlt.le
      have hne : ((Finset.Ioc mLo (evenTop Mc)).filter Even).Nonempty := by
        by_contra hcon
        rw [Finset.not_nonempty_iff_eq_empty] at hcon
        unfold gammaEven at hlt
        rw [hcon, Finset.inf_empty] at hlt
        exact absurd hlt (not_lt.mpr le_top)
      obtain ⟨i, hi, hieq⟩ := Finset.exists_mem_eq_inf _ hne (siteFloor mLo Mc)
      rw [Finset.mem_filter, Finset.mem_Ioc] at hi
      obtain ⟨⟨hi1, hi2⟩, hie⟩ := hi
      have caW : 2 ≤ cfA (i + 1) → ∃ (b : ℕ) (c : ℕ → ℕ), IsRep Mc c b ∧ 1 ≤ b ∧
          b < convDen Mc ∧ delta b = floorCA Mc i ∧ ¬InOddBand mLo Mc c := by
        intro ha
        obtain ⟨c, hc, _, hl, _, hd, _⟩ := ES.2.1 i hie hi1 hi2 ha
        obtain ⟨hb1, hbq⟩ := hc.bounds hl.2.1
        exact ⟨_, c, hc, hb1, hbq, hd, fun hb => by
          have := Nat.odd_iff.mp (hb i hl.2.1).1
          have := Nat.even_iff.mp hie
          omega⟩
      have cbW : mLo + 3 ≤ i → ∃ (b : ℕ) (c : ℕ → ℕ), IsRep Mc c b ∧ 1 ≤ b ∧
          b < convDen Mc ∧ delta b = floorCB Mc i ∧ ¬InOddBand mLo Mc c := by
        intro hl3
        obtain ⟨c, hc, _, hl, _, hd, _⟩ := ES.2.2 i hie hl3 hi2
        obtain ⟨hb1, hbq⟩ := hc.bounds hl.2.1
        exact ⟨_, c, hc, hb1, hbq, hd, fun hb => by
          have := Nat.odd_iff.mp (hb i hl.2.1).1
          have := Nat.even_iff.mp hie
          omega⟩
      unfold gammaEven at he5
      rw [he5, hieq]
      unfold siteFloor
      by_cases hCA : 2 ≤ cfA (i + 1)
      · by_cases hCB : mLo + 3 ≤ i
        · rw [ite_eq_left hCA, ite_eq_left hCB]
          rcases le_total (floorCA Mc i) (floorCB Mc i) with h | h
          · obtain ⟨b, c, hc, hb1, hbq, hd, hnb⟩ := caW hCA
            refine ⟨b, c, hc, hb1, hbq, ?_, hnb⟩
            rw [inf_eq_left.mpr (WithTop.coe_le_coe.mpr h), hd]
          · obtain ⟨b, c, hc, hb1, hbq, hd, hnb⟩ := cbW hCB
            refine ⟨b, c, hc, hb1, hbq, ?_, hnb⟩
            rw [inf_eq_right.mpr (WithTop.coe_le_coe.mpr h), hd]
        · rw [ite_eq_left hCA, ite_eq_right hCB, inf_top_eq]
          obtain ⟨b, c, hc, hb1, hbq, hd, hnb⟩ := caW hCA
          exact ⟨b, c, hc, hb1, hbq, by rw [hd], hnb⟩
      · by_cases hCB : mLo + 3 ≤ i
        · rw [ite_eq_right hCA, ite_eq_left hCB, top_inf_eq]
          obtain ⟨b, c, hc, hb1, hbq, hd, hnb⟩ := cbW hCB
          exact ⟨b, c, hc, hb1, hbq, by rw [hd], hnb⟩
        · exfalso
          unfold gammaEven at hlt
          rw [hieq] at hlt
          unfold siteFloor at hlt
          rw [ite_eq_right hCA, ite_eq_right hCB, inf_top_eq] at hlt
          exact absurd hlt (not_lt.mpr le_top)

theorem claim : statement :=
  ⟨ostrowski_holds, dichotomy_holds, evenAnchorFloor_holds, anchorFloors_holds,
    evenSiteFloors_holds, supportTheorem_holds⟩

end Collatz.L188
