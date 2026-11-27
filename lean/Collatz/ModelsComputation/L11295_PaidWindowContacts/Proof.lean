/-
Collatz/ModelsComputation/L11295_PaidWindowContacts/Proof.lean -- proof of
claim L11295.

Wiki claim: wiki/theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Coefficient calculus for the row polynomial `A`, the prefix `E`, the
  product `A E` and the low truncation (`coeff_rowPoly`, `coeff_bitPoly`,
  `coeff_AE`, `coeff_AE_window`, `contactP_coeff`): the coefficient of
  `X^(R+i)` in `A E` is the `i`-th window sum, so the zero relations give
  `X^(R+k) ∣ A E - P` (`contact_dvd`) and the degree bounds.
* The path: the expanded state `q^j y_j = p^j y_0 + c ∑ p^(j-1-t) q^t e_t`
  (`state_formula`) and the digit-free bound
  `q^j y_j ≤ p^j (y_0 + 1) - q^j` (`state_upper`).
* The endpoint identity and the lower bound `B ≤ q^R W` both come from one
  weighted expansion of `q^R y_r` (`eSum_identity`) whose convolution part
  is reindexed to the coefficients of `P` (`Q_reindex`); the weights `λ_r`
  give the identity (`core_identity`), the weights `|λ_r|` give the lower
  bound by the triangle inequality on each convolution coefficient
  (`core_cost_lower`). The upper bound `q^R W ≤ (1 + 1/y_0) B` uses
  `state_upper` termwise (`q_pow_y_le`, `core_cost_upper`).
* `q^k ∣ Φ`: the window relations `q Φ_(i+1) = p Φ_i` for the shifted
  integer sums, then `gcd(p, q) = 1` (`core_qk`).
* The chart: the original pair satisfies `a_o N + b_o = h q^R Φ`
  (`chart_identity`); for a cleared row the pair is integral
  (`alphaOf_rowPoly`, `etaOf_contactP`, `core_integral`) and divides
  exactly by its gcd into a primitive pair, the cost comparison scaling
  by the same positive factor (`normalizes_of`). `window_claim` composes
  these.
* The balanced contact at shift `s` is the window contact on the shifted
  path with `R = d + 1`, `k = d - 1`, row `λ_r = A_(d+1-r)`
  (`bal_path`, `bal_row`, `bal_contactP`, `bal_stateSum`, `bal_wSum`,
  `bal_window`, `bal_windows`, `bal_core`); the shifted chart identity is
  `bal_chart_identity`, and `balanced_claim` handles the cleared rows
  `D A`, `D P`. `correspondence_claim` is the equivalence of an admissible
  `P` with the window relations.
-/
import Collatz.ModelsComputation.L11295_PaidWindowContacts.Statement

namespace Collatz.L11295

open Polynomial

/-! Coefficient lemmas -/

theorem coeff_bitPoly (n : ℕ) (e : ℕ → ℤ) (t : ℕ) :
    (bitPoly n e).coeff t = if t < n then ((e t : ℤ) : ℚ) else 0 := by
  unfold bitPoly
  rw [finsetSum_coeff]
  simp only [coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp

theorem coeff_rowPoly (R : ℕ) (lam : ℕ → ℚ) (m : ℕ) :
    (rowPoly R lam).coeff m = if m ≤ R then lam (R - m) else 0 := by
  unfold rowPoly
  rw [finsetSum_coeff]
  simp only [coeff_C_mul_X_pow]
  split_ifs with h
  · rw [Finset.sum_eq_single (R - m)]
    · simp [Nat.sub_sub_self h]
    · intro r hr hne
      rw [Finset.mem_range] at hr
      rw [ite_eq_right_iff]; intro h''; omega
    · intro h'; exfalso; apply h'; rw [Finset.mem_range]; omega
  · apply Finset.sum_eq_zero
    intro r hr
    rw [Finset.mem_range] at hr
    rw [ite_eq_right_iff]; intro h''; omega

theorem coeff_lowTrunc (R : ℕ) (F : ℚ[X]) (n : ℕ) :
    (lowTrunc R F).coeff n = if n < R then F.coeff n else 0 := by
  unfold lowTrunc
  rw [finsetSum_coeff]
  simp only [coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp

theorem coeff_mul_range (A E : ℚ[X]) (n : ℕ) :
    (A * E).coeff n = ∑ m ∈ Finset.range (n + 1), A.coeff m * E.coeff (n - m) := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun i j => A.coeff i * E.coeff j)]


/-! The path: state formula and upper bound -/

theorem state_formula {p q n : ℕ} {y e : ℕ → ℤ} (hp : IsPath p q n y e) :
    ∀ j ≤ n, (q : ℚ) ^ j * y j = (p : ℚ) ^ j * y 0 +
      ((p : ℚ) - q) * ∑ t ∈ Finset.range j, (p : ℚ) ^ (j - 1 - t) * (q : ℚ) ^ t * e t := by
  intro j
  induction j with
  | zero => intro _; simp
  | succ j ih =>
    intro hj
    have h1 := ih (by omega)
    have h2' : (q : ℚ) * y (j + 1) = p * y j + ((p : ℚ) - q) * e j := by
      exact_mod_cast hp.2.2 j (by omega)
    rw [Finset.sum_range_succ]
    have h3 : (q : ℚ) ^ (j + 1) * y (j + 1) =
        p * ((q : ℚ) ^ j * y j) + ((p : ℚ) - q) * (q : ℚ) ^ j * e j := by
      rw [pow_succ]; linear_combination (q : ℚ) ^ j * h2'
    rw [h3, h1]
    have hs : ∑ t ∈ Finset.range j, (p : ℚ) ^ (j + 1 - 1 - t) * (q : ℚ) ^ t * e t =
        p * ∑ t ∈ Finset.range j, (p : ℚ) ^ (j - 1 - t) * (q : ℚ) ^ t * e t := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro t ht
      rw [Finset.mem_range] at ht
      have : j + 1 - 1 - t = (j - 1 - t) + 1 := by omega
      rw [this, pow_succ]; ring
    rw [hs]
    have h4 : j + 1 - 1 - j = 0 := by omega
    rw [h4]; ring

theorem state_upper {p q n : ℕ} {y e : ℕ → ℤ} (hq : q ≤ p) (hp : IsPath p q n y e) :
    ∀ j ≤ n, (q : ℚ) ^ j * y j ≤ (p : ℚ) ^ j * y 0 + (p : ℚ) ^ j - (q : ℚ) ^ j := by
  intro j
  induction j with
  | zero => intro _; simp
  | succ j ih =>
    intro hj
    have h1 := ih (by omega)
    have h2' : (q : ℚ) * y (j + 1) = p * y j + ((p : ℚ) - q) * e j := by
      exact_mod_cast hp.2.2 j (by omega)
    have he : (e j : ℚ) ≤ 1 := by
      rcases hp.2.1 j (by omega) with h | h <;> simp [h]
    have hc : (0 : ℚ) ≤ (p : ℚ) - q := by
      have : (q : ℚ) ≤ p := by exact_mod_cast hq
      linarith
    have hqj : (0 : ℚ) ≤ (q : ℚ) ^ j := by positivity
    have hp0 : (0 : ℚ) ≤ p := by positivity
    have h3 : (q : ℚ) ^ (j + 1) * y (j + 1) =
        p * ((q : ℚ) ^ j * y j) + ((p : ℚ) - q) * (q : ℚ) ^ j * e j := by
      rw [pow_succ]; linear_combination (q : ℚ) ^ j * h2'
    rw [h3, pow_succ, pow_succ]
    nlinarith [mul_le_mul_of_nonneg_left h1 hp0,
      mul_le_mul_of_nonneg_left he (mul_nonneg hc hqj)]

theorem pow_mul_beta {p q : ℕ} (hp : 0 < p) {a b : ℕ} (h : a ≤ b) :
    (p : ℚ) ^ b * ((q : ℚ) / p) ^ a = (p : ℚ) ^ (b - a) * (q : ℚ) ^ a := by
  have hp' : (p : ℚ) ≠ 0 := by positivity
  obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le h
  rw [Nat.add_sub_cancel_left, pow_add, div_pow]
  field_simp


/-! The endpoint identity with arbitrary weights -/

theorem q_pow_y {p q n R r : ℕ} {y e : ℕ → ℤ} (hp0 : 0 < p) (hp : IsPath p q n y e)
    (hR : R ≤ n) (hr : r ≤ R) :
    (q : ℚ) ^ R * y r = (p : ℚ) ^ R * y 0 * ((q : ℚ) / p) ^ (R - r) +
      ((p : ℚ) - q) * (p : ℚ) ^ (R - 1) *
        ∑ t ∈ Finset.range r, (e t : ℚ) * ((q : ℚ) / p) ^ (R - r + t) := by
  have hs := state_formula hp r (by omega)
  have h1 : (q : ℚ) ^ R = (q : ℚ) ^ (R - r) * (q : ℚ) ^ r := by
    rw [← pow_add]; congr 1; omega
  have h2 := pow_mul_beta (q := q) hp0 (a := R - r) (b := R) (by omega)
  rw [Nat.sub_sub_self hr] at h2
  rw [h1, mul_assoc, hs, mul_add]
  have h3 : (p : ℚ) ^ R * y 0 * ((q : ℚ) / p) ^ (R - r) =
      (q : ℚ) ^ (R - r) * ((p : ℚ) ^ r * y 0) := by
    linear_combination (y 0 : ℚ) * h2
  have h4 : ∀ t ∈ Finset.range r, (q : ℚ) ^ (R - r) * ((p : ℚ) ^ (r - 1 - t) * (q : ℚ) ^ t * e t) =
      (p : ℚ) ^ (R - 1) * ((e t : ℚ) * ((q : ℚ) / p) ^ (R - r + t)) := by
    intro t ht
    rw [Finset.mem_range] at ht
    have h5 := pow_mul_beta (q := q) hp0 (a := R - r + t) (b := R - 1) (by omega)
    have h6 : R - 1 - (R - r + t) = r - 1 - t := by omega
    rw [h6, pow_add] at h5
    linear_combination (-(e t : ℚ)) * h5
  have hS : (q : ℚ) ^ (R - r) * ∑ t ∈ Finset.range r, (p : ℚ) ^ (r - 1 - t) * (q : ℚ) ^ t * e t =
      (p : ℚ) ^ (R - 1) *
        ∑ t ∈ Finset.range r, (e t : ℚ) * ((q : ℚ) / p) ^ (R - r + t) := by
    rw [Finset.mul_sum, Finset.mul_sum]
    exact Finset.sum_congr rfl h4
  linear_combination (-1) * h3 + ((p : ℚ) - q) * hS

theorem eSum_identity {p q n R : ℕ} {y e : ℕ → ℤ} (hp0 : 0 < p) (hp : IsPath p q n y e)
    (hR : R ≤ n) (w : ℕ → ℚ) :
    ∑ r ∈ Finset.range (R + 1), w r * ((q : ℚ) ^ R * y r) =
      (p : ℚ) ^ R * y 0 * ∑ r ∈ Finset.range (R + 1), w r * ((q : ℚ) / p) ^ (R - r) +
      ((p : ℚ) - q) * (p : ℚ) ^ (R - 1) *
        ∑ r ∈ Finset.range (R + 1), w r *
          ∑ t ∈ Finset.range r, (e t : ℚ) * ((q : ℚ) / p) ^ (R - r + t) := by
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro r hr
  rw [Finset.mem_range] at hr
  rw [q_pow_y hp0 hp hR (by omega)]
  ring

theorem Q_reindex (R : ℕ) (w ev : ℕ → ℚ) (β : ℚ) :
    ∑ r ∈ Finset.range (R + 1), w r * ∑ t ∈ Finset.range r, ev t * β ^ (R - r + t) =
      ∑ n ∈ Finset.range R, β ^ n *
        ∑ m ∈ Finset.range (n + 1), w (R - m) * ev (n - m) := by
  have h1 : ∑ r ∈ Finset.range (R + 1), w r * ∑ t ∈ Finset.range r, ev t * β ^ (R - r + t) =
      ∑ m ∈ Finset.range (R + 1), w (R - m) * ∑ t ∈ Finset.range (R - m), ev t * β ^ (m + t) := by
    rw [← Finset.sum_range_reflect
      (fun r => w r * ∑ t ∈ Finset.range r, ev t * β ^ (R - r + t)) (R + 1)]
    apply Finset.sum_congr rfl
    intro m hm
    rw [Finset.mem_range] at hm
    have h0 : R + 1 - 1 - m = R - m := by omega
    have h2 : R - (R - m) = m := by omega
    simp only [h0, h2]
  rw [h1, Finset.sum_range_succ]
  simp only [Nat.sub_self, Finset.range_zero, Finset.sum_empty, mul_zero, add_zero]
  have h3 := Finset.sum_range_diag_flip R (fun m t => w (R - m) * (ev t * β ^ (m + t)))
  calc _ = ∑ m ∈ Finset.range R, ∑ k ∈ Finset.range (R - m),
          (fun m t => w (R - m) * (ev t * β ^ (m + t))) m k := by
        apply Finset.sum_congr rfl
        intro m _
        rw [Finset.mul_sum]
    _ = ∑ n ∈ Finset.range R, ∑ k ∈ Finset.range (n + 1),
          (fun m t => w (R - m) * (ev t * β ^ (m + t))) k (n - k) := h3.symm
    _ = _ := by
        apply Finset.sum_congr rfl
        intro n _
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro m hm
        rw [Finset.mem_range] at hm
        have : m + (n - m) = n := by omega
        simp only [this]
        ring

/-! Polynomial pieces -/

theorem hNorm_eq (β : ℚ) (F : ℚ[X]) (M : ℕ) (h : ∀ i, M ≤ i → F.coeff i = 0) :
    hNorm β F = ∑ i ∈ Finset.range M, |F.coeff i| * β ^ i := by
  unfold hNorm
  apply Finset.sum_subset
  · intro i hi
    rw [mem_support_iff] at hi
    rw [Finset.mem_range]
    by_contra hc
    exact hi (h i (by omega))
  · intro i _ hi
    rw [notMem_support_iff] at hi
    simp [hi]

theorem eval_lowTrunc (R : ℕ) (F : ℚ[X]) (β : ℚ) :
    (lowTrunc R F).eval β = ∑ i ∈ Finset.range R, F.coeff i * β ^ i := by
  unfold lowTrunc
  simp [eval_finsetSum]

theorem eval_rowPoly (R : ℕ) (lam : ℕ → ℚ) (β : ℚ) :
    (rowPoly R lam).eval β = ∑ r ∈ Finset.range (R + 1), lam r * β ^ (R - r) := by
  unfold rowPoly
  simp [eval_finsetSum]

theorem hNorm_rowPoly (R : ℕ) (lam : ℕ → ℚ) (β : ℚ) :
    hNorm β (rowPoly R lam) = ∑ r ∈ Finset.range (R + 1), |lam r| * β ^ (R - r) := by
  rw [hNorm_eq β _ (R + 1) (fun i hi => by rw [coeff_rowPoly]; simp only [show ¬ i ≤ R by omega, ↓reduceIte])]
  rw [← Finset.sum_range_reflect (fun r => |lam r| * β ^ (R - r)) (R + 1)]
  apply Finset.sum_congr rfl
  intro m hm
  rw [Finset.mem_range] at hm
  rw [coeff_rowPoly]; simp only [show m ≤ R by omega, ↓reduceIte]
  have h0 : R + 1 - 1 - m = R - m := by omega
  have h2 : R - (R - m) = m := by omega
  simp only [h0, h2]


/-! The product `A E` and the contact -/

theorem coeff_AE (R k : ℕ) (e : ℕ → ℤ) (lam : ℕ → ℚ) (n : ℕ) (hn : n < R + k) :
    (rowPoly R lam * bitPoly (R + k) e).coeff n =
      ∑ m ∈ Finset.range (n + 1), (if m ≤ R then lam (R - m) else 0) * (e (n - m) : ℚ) := by
  rw [coeff_mul_range]
  apply Finset.sum_congr rfl
  intro m hm
  rw [Finset.mem_range] at hm
  rw [coeff_rowPoly, coeff_bitPoly]
  simp only [show n - m < R + k by omega, ↓reduceIte]

theorem coeff_AE_low (R k : ℕ) (e : ℕ → ℤ) (lam : ℕ → ℚ) (n : ℕ) (hn : n < R) :
    (rowPoly R lam * bitPoly (R + k) e).coeff n =
      ∑ m ∈ Finset.range (n + 1), lam (R - m) * (e (n - m) : ℚ) := by
  rw [coeff_AE R k e lam n (by omega)]
  apply Finset.sum_congr rfl
  intro m hm
  rw [Finset.mem_range] at hm
  simp only [show m ≤ R by omega, ↓reduceIte]

theorem coeff_AE_window (R k : ℕ) (e : ℕ → ℤ) (lam : ℕ → ℚ) (i : ℕ) (hi : i < k) :
    (rowPoly R lam * bitPoly (R + k) e).coeff (R + i) =
      ∑ r ∈ Finset.range (R + 1), lam r * (e (r + i) : ℚ) := by
  rw [coeff_AE R k e lam (R + i) (by omega)]
  rw [← Finset.sum_subset (Finset.range_subset_range.mpr (by omega : R + 1 ≤ R + i + 1))
    (fun m hm hm' => by
      rw [Finset.mem_range] at hm hm'
      simp only [show ¬ m ≤ R by omega, ↓reduceIte, zero_mul])]
  rw [← Finset.sum_range_reflect (fun r => lam r * (e (r + i) : ℚ)) (R + 1)]
  apply Finset.sum_congr rfl
  intro m hm
  rw [Finset.mem_range] at hm
  have h0 : R + 1 - 1 - m = R - m := by omega
  have h2 : R - m + i = R + i - m := by omega
  simp only [h0, h2, show m ≤ R by omega, ↓reduceIte]

theorem contactP_coeff (R k : ℕ) (e : ℕ → ℤ) (lam : ℕ → ℚ) (n : ℕ) :
    (contactP R k e lam).coeff n =
      if n < R then ∑ m ∈ Finset.range (n + 1), lam (R - m) * (e (n - m) : ℚ) else 0 := by
  unfold contactP
  rw [coeff_lowTrunc]
  split_ifs with h
  · exact coeff_AE_low R k e lam n h
  · rfl

theorem contact_dvd (R k : ℕ) (e : ℕ → ℤ) (lam : ℕ → ℚ)
    (hz : ∀ i < k, ∑ r ∈ Finset.range (R + 1), lam r * (e (r + i) : ℚ) = 0) :
    X ^ (R + k) ∣ rowPoly R lam * bitPoly (R + k) e - contactP R k e lam := by
  rw [X_pow_dvd_iff]
  intro d hd
  rw [coeff_sub]
  unfold contactP
  rw [coeff_lowTrunc]
  by_cases h : d < R
  · simp only [h, ↓reduceIte, sub_self]
  · simp only [h, ↓reduceIte, sub_zero]
    obtain ⟨i, rfl⟩ := Nat.exists_eq_add_of_le (not_lt.mp h)
    rw [coeff_AE_window R k e lam i (by omega)]
    exact hz i (by omega)

theorem natDegree_rowPoly_le (R : ℕ) (lam : ℕ → ℚ) : (rowPoly R lam).natDegree ≤ R := by
  rw [natDegree_le_iff_coeff_eq_zero]
  intro N hN
  rw [coeff_rowPoly]
  simp only [show ¬ N ≤ R by omega, ↓reduceIte]

theorem natDegree_lowTrunc_le (R : ℕ) (F : ℚ[X]) : (lowTrunc R F).natDegree ≤ R - 1 := by
  rw [natDegree_le_iff_coeff_eq_zero]
  intro N hN
  rw [coeff_lowTrunc]
  simp only [show ¬ N < R by omega, ↓reduceIte]


/-! Endpoint identity and the norm comparison -/

theorem eval_contactP (R k : ℕ) (e : ℕ → ℤ) (lam : ℕ → ℚ) (β : ℚ) :
    (contactP R k e lam).eval β = ∑ n ∈ Finset.range R, β ^ n *
      ∑ m ∈ Finset.range (n + 1), lam (R - m) * (e (n - m) : ℚ) := by
  unfold contactP
  rw [eval_lowTrunc]
  apply Finset.sum_congr rfl
  intro n hn
  rw [Finset.mem_range] at hn
  rw [coeff_AE_low R k e lam n hn]
  ring

theorem core_identity {p q R k : ℕ} {y e : ℕ → ℤ} (hp0 : 0 < p) (hp : IsPath p q (R + k) y e)
    (lam : ℕ → ℚ) :
    (q : ℚ) ^ R * stateSum R y lam =
      alphaOf p q R (rowPoly R lam) * y 0 + etaOf p q R (contactP R k e lam) := by
  have h := eSum_identity (R := R) hp0 hp (by omega) lam
  rw [Q_reindex R lam (fun t => (e t : ℚ)) ((q : ℚ) / p)] at h
  have hw : (q : ℚ) ^ R * stateSum R y lam =
      ∑ r ∈ Finset.range (R + 1), lam r * ((q : ℚ) ^ R * y r) := by
    unfold stateSum
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro r _
    ring
  rw [hw, h]
  unfold alphaOf etaOf
  rw [eval_rowPoly, eval_contactP]
  ring

theorem hNorm_nonneg (β : ℚ) (hβ : 0 ≤ β) (F : ℚ[X]) : 0 ≤ hNorm β F := by
  unfold hNorm
  exact Finset.sum_nonneg (fun i _ => by positivity)

theorem core_cost_lower {p q R k : ℕ} {y e : ℕ → ℤ} (hq : q ≤ p) (hp0 : 0 < p) (hp : IsPath p q (R + k) y e)
    (lam : ℕ → ℚ) :
    priceB p q R (y 0) (rowPoly R lam) (contactP R k e lam) ≤ (q : ℚ) ^ R * wSum R y lam := by
  have h := eSum_identity (R := R) hp0 hp (by omega) (fun r => |lam r|)
  rw [Q_reindex R (fun r => |lam r|) (fun t => (e t : ℚ)) ((q : ℚ) / p)] at h
  have hw : (q : ℚ) ^ R * wSum R y lam =
      ∑ r ∈ Finset.range (R + 1), |lam r| * ((q : ℚ) ^ R * y r) := by
    unfold wSum
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro r _
    ring
  have hβ : (0 : ℚ) ≤ (q : ℚ) / p := by positivity
  have hc : (0 : ℚ) ≤ ((p : ℚ) - q) * (p : ℚ) ^ (R - 1) := by
    have : (q : ℚ) ≤ p := by exact_mod_cast hq
    have : (0 : ℚ) ≤ (p : ℚ) - q := by linarith
    positivity
  have hP : hNorm ((q : ℚ) / p) (contactP R k e lam) ≤
      ∑ n ∈ Finset.range R, ((q : ℚ) / p) ^ n *
        ∑ m ∈ Finset.range (n + 1), |lam (R - m)| * (e (n - m) : ℚ) := by
    rw [hNorm_eq _ _ R (fun i hi => by rw [contactP_coeff]; simp only [show ¬ i < R by omega, ↓reduceIte])]
    apply Finset.sum_le_sum
    intro n hn
    rw [Finset.mem_range] at hn
    rw [contactP_coeff]
    simp only [hn, ↓reduceIte]
    rw [mul_comm]
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    apply Finset.sum_le_sum
    intro m hm
    rw [Finset.mem_range] at hm
    rw [abs_mul]
    have : |(e (n - m) : ℚ)| = (e (n - m) : ℚ) := by
      rcases hp.2.1 (n - m) (by omega) with h0 | h0 <;> simp [h0]
    rw [this]
  rw [hw, h]
  unfold priceB
  rw [hNorm_rowPoly]
  have := mul_le_mul_of_nonneg_left hP hc
  nlinarith [this]


theorem q_pow_y_le {p q n R r : ℕ} {y e : ℕ → ℤ} (hq : q ≤ p) (hp0 : 0 < p)
    (hp : IsPath p q n y e) (hR : R ≤ n) (hr : r ≤ R) :
    (q : ℚ) ^ R * y r ≤ (p : ℚ) ^ R * ((q : ℚ) / p) ^ (R - r) * ((y 0 : ℚ) + 1) := by
  have hs := state_upper hq hp r (by omega)
  have h1 : (q : ℚ) ^ R = (q : ℚ) ^ (R - r) * (q : ℚ) ^ r := by
    rw [← pow_add]; congr 1; omega
  have h2 := pow_mul_beta (q := q) hp0 (a := R - r) (b := R) (by omega)
  rw [Nat.sub_sub_self hr] at h2
  have hqr : (0 : ℚ) ≤ (q : ℚ) ^ r := by positivity
  have hqR : (0 : ℚ) ≤ (q : ℚ) ^ (R - r) := by positivity
  have h3 : (q : ℚ) ^ r * y r ≤ (p : ℚ) ^ r * ((y 0 : ℚ) + 1) := by nlinarith
  have h4 := mul_le_mul_of_nonneg_left h3 hqR
  calc (q : ℚ) ^ R * y r = (q : ℚ) ^ (R - r) * ((q : ℚ) ^ r * y r) := by rw [h1]; ring
    _ ≤ (q : ℚ) ^ (R - r) * ((p : ℚ) ^ r * ((y 0 : ℚ) + 1)) := h4
    _ = (p : ℚ) ^ R * ((q : ℚ) / p) ^ (R - r) * ((y 0 : ℚ) + 1) := by rw [h2]; ring

theorem core_cost_upper {p q R k : ℕ} {y e : ℕ → ℤ} (hq : q ≤ p) (hp0 : 0 < p)
    (hp : IsPath p q (R + k) y e) (lam : ℕ → ℚ) :
    (q : ℚ) ^ R * wSum R y lam ≤
      (1 + 1 / (y 0 : ℚ)) * priceB p q R (y 0) (rowPoly R lam) (contactP R k e lam) := by
  have hy0 : (0 : ℚ) < y 0 := by exact_mod_cast hp.1 0 (by omega)
  have hβ : (0 : ℚ) ≤ (q : ℚ) / p := by positivity
  have hc : (0 : ℚ) ≤ ((p : ℚ) - q) * (p : ℚ) ^ (R - 1) := by
    have : (q : ℚ) ≤ p := by exact_mod_cast hq
    have : (0 : ℚ) ≤ (p : ℚ) - q := by linarith
    positivity
  have hw : (q : ℚ) ^ R * wSum R y lam =
      ∑ r ∈ Finset.range (R + 1), |lam r| * ((q : ℚ) ^ R * y r) := by
    unfold wSum
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro r _
    ring
  have h1 : ∑ r ∈ Finset.range (R + 1), |lam r| * ((q : ℚ) ^ R * y r) ≤
      ∑ r ∈ Finset.range (R + 1),
        (p : ℚ) ^ R * ((y 0 : ℚ) + 1) * (|lam r| * ((q : ℚ) / p) ^ (R - r)) := by
    apply Finset.sum_le_sum
    intro r hr
    rw [Finset.mem_range] at hr
    have := mul_le_mul_of_nonneg_left (q_pow_y_le hq hp0 hp (by omega : R ≤ R + k)
      (by omega : r ≤ R)) (abs_nonneg (lam r))
    nlinarith [this]
  rw [← Finset.mul_sum, ← hNorm_rowPoly] at h1
  have hP := hNorm_nonneg ((q : ℚ) / p) hβ (contactP R k e lam)
  unfold priceB
  have hA := hNorm_nonneg ((q : ℚ) / p) hβ (rowPoly R lam)
  have hpR : (0 : ℚ) ≤ (p : ℚ) ^ R := by positivity
  have h2 : (1 + 1 / (y 0 : ℚ)) * ((p : ℚ) ^ R * y 0 * hNorm ((q : ℚ) / p) (rowPoly R lam)) =
      (p : ℚ) ^ R * ((y 0 : ℚ) + 1) * hNorm ((q : ℚ) / p) (rowPoly R lam) := by
    field_simp
  have h3 : (0 : ℚ) ≤ (1 + 1 / (y 0 : ℚ)) *
      (((p : ℚ) - q) * (p : ℚ) ^ (R - 1) * hNorm ((q : ℚ) / p) (contactP R k e lam)) := by
    have : (0 : ℚ) ≤ 1 + 1 / (y 0 : ℚ) := by positivity
    exact mul_nonneg this (mul_nonneg hc hP)
  rw [hw]
  nlinarith [h1, h2, h3]


/-! Divisibility by `q^k` -/

theorem core_qk {p q R k : ℕ} {y e : ℕ → ℤ} (hcop : Nat.Coprime p q)
    (hp : IsPath p q (R + k) y e) (lam : ℕ → ℚ)
    (hz : ∀ i < k, ∑ r ∈ Finset.range (R + 1), lam r * (e (r + i) : ℚ) = 0)
    (hint : ∀ r ≤ R, ∃ m : ℤ, lam r = m) :
    ∃ m : ℤ, stateSum R y lam = (q : ℚ) ^ k * m := by
  choose! ℓ hℓ using hint
  have hlam : ∀ r ∈ Finset.range (R + 1), lam r = (ℓ r : ℚ) := fun r hr => by
    rw [Finset.mem_range] at hr
    exact hℓ r (by omega)
  have hz' : ∀ i < k, ∑ r ∈ Finset.range (R + 1), ℓ r * e (r + i) = 0 := by
    intro i hi
    have h0 := hz i hi
    have h1 : ((∑ r ∈ Finset.range (R + 1), ℓ r * e (r + i) : ℤ) : ℚ) = 0 := by
      push_cast
      rw [← h0]
      apply Finset.sum_congr rfl
      intro r hr
      rw [hlam r hr]
    exact_mod_cast h1
  have hrec : ∀ i < k, (q : ℤ) * (∑ r ∈ Finset.range (R + 1), ℓ r * y (r + (i + 1))) =
      p * ∑ r ∈ Finset.range (R + 1), ℓ r * y (r + i) := by
    intro i hi
    have h1 : (q : ℤ) * (∑ r ∈ Finset.range (R + 1), ℓ r * y (r + (i + 1))) =
        p * (∑ r ∈ Finset.range (R + 1), ℓ r * y (r + i)) +
          ((p : ℤ) - q) * ∑ r ∈ Finset.range (R + 1), ℓ r * e (r + i) := by
      rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro r hr
      rw [Finset.mem_range] at hr
      have h2 := hp.2.2 (r + i) (by omega)
      rw [show r + (i + 1) = r + i + 1 by ring]
      linear_combination (ℓ r) * h2
    rw [h1, hz' i hi]
    ring
  have hpow : ∀ i ≤ k, (q : ℤ) ^ i * (∑ r ∈ Finset.range (R + 1), ℓ r * y (r + i)) =
      (p : ℤ) ^ i * ∑ r ∈ Finset.range (R + 1), ℓ r * y (r + 0) := by
    intro i
    induction i with
    | zero => intro _; simp
    | succ i ih =>
      intro hi
      have h1 := ih (by omega)
      have h2 := hrec i (by omega)
      calc (q : ℤ) ^ (i + 1) * (∑ r ∈ Finset.range (R + 1), ℓ r * y (r + (i + 1)))
          = (q : ℤ) ^ i * ((q : ℤ) * (∑ r ∈ Finset.range (R + 1), ℓ r * y (r + (i + 1)))) := by
            ring
        _ = (p : ℤ) * ((q : ℤ) ^ i * (∑ r ∈ Finset.range (R + 1), ℓ r * y (r + i))) := by
            rw [h2]; ring
        _ = _ := by rw [h1]; ring
  have hdvd : (q : ℤ) ^ k ∣ (p : ℤ) ^ k * ∑ r ∈ Finset.range (R + 1), ℓ r * y (r + 0) :=
    ⟨_, (hpow k le_rfl).symm⟩
  have hcop' : IsCoprime ((q : ℤ) ^ k) ((p : ℤ) ^ k) :=
    (Nat.isCoprime_iff_coprime.mpr hcop.symm).pow
  obtain ⟨m, hm⟩ := hcop'.dvd_of_dvd_mul_left hdvd
  refine ⟨m, ?_⟩
  have h3 : stateSum R y lam = ((∑ r ∈ Finset.range (R + 1), ℓ r * y (r + 0) : ℤ) : ℚ) := by
    unfold stateSum
    push_cast
    apply Finset.sum_congr rfl
    intro r hr
    rw [hlam r hr]
    simp
  rw [h3, hm]
  push_cast
  ring

/-! Integrality of the original pair -/

theorem alphaOf_rowPoly {p q : ℕ} (hp0 : 0 < p) (R : ℕ) (lam : ℕ → ℚ) :
    alphaOf p q R (rowPoly R lam) =
      ∑ r ∈ Finset.range (R + 1), lam r * ((p : ℚ) ^ r * (q : ℚ) ^ (R - r)) := by
  unfold alphaOf
  rw [eval_rowPoly, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro r hr
  rw [Finset.mem_range] at hr
  have h := pow_mul_beta (q := q) hp0 (a := R - r) (b := R) (by omega)
  rw [Nat.sub_sub_self (by omega)] at h
  linear_combination (lam r) * h

theorem etaOf_contactP {p q : ℕ} (hp0 : 0 < p) (R k : ℕ) (e : ℕ → ℤ) (lam : ℕ → ℚ) :
    etaOf p q R (contactP R k e lam) = ((p : ℚ) - q) *
      ∑ n ∈ Finset.range R, (∑ m ∈ Finset.range (n + 1), lam (R - m) * (e (n - m) : ℚ)) *
        ((p : ℚ) ^ (R - 1 - n) * (q : ℚ) ^ n) := by
  unfold etaOf
  rw [eval_contactP, mul_assoc, Finset.mul_sum]
  congr 1
  apply Finset.sum_congr rfl
  intro n hn
  rw [Finset.mem_range] at hn
  have h := pow_mul_beta (q := q) hp0 (a := n) (b := R - 1) (by omega)
  linear_combination (∑ m ∈ Finset.range (n + 1), lam (R - m) * (e (n - m) : ℚ)) * h

theorem core_integral {p q : ℕ} (hp0 : 0 < p) (R k : ℕ) (e : ℕ → ℤ) (lam : ℕ → ℚ)
    (hint : ∀ r ≤ R, ∃ m : ℤ, lam r = m) :
    (∃ z : ℤ, alphaOf p q R (rowPoly R lam) = z) ∧
      ∃ z : ℤ, etaOf p q R (contactP R k e lam) = z := by
  choose! ℓ hℓ using hint
  have hlam : ∀ r ∈ Finset.range (R + 1), lam r = (ℓ r : ℚ) := fun r hr => by
    rw [Finset.mem_range] at hr
    exact hℓ r (by omega)
  constructor
  · refine ⟨∑ r ∈ Finset.range (R + 1), ℓ r * ((p : ℤ) ^ r * (q : ℤ) ^ (R - r)), ?_⟩
    rw [alphaOf_rowPoly hp0]
    push_cast
    apply Finset.sum_congr rfl
    intro r hr
    rw [hlam r hr]
  · refine ⟨((p : ℤ) - q) * ∑ n ∈ Finset.range R,
      (∑ m ∈ Finset.range (n + 1), ℓ (R - m) * e (n - m)) *
        ((p : ℤ) ^ (R - 1 - n) * (q : ℤ) ^ n), ?_⟩
    rw [etaOf_contactP hp0]
    push_cast
    congr 1
    apply Finset.sum_congr rfl
    intro n hn
    rw [Finset.mem_range] at hn
    congr 1
    apply Finset.sum_congr rfl
    intro m hm
    rw [Finset.mem_range] at hm
    rw [hlam (R - m) (by rw [Finset.mem_range]; omega)]

/-! Normalization by the affine gcd -/

theorem normalizes_of (a' b' : ℤ) (Bc Wc f : ℚ) (h1 : Bc ≤ Wc) (h2 : Wc ≤ f * Bc) :
    Normalizes a' b' Bc Wc f := by
  intro hg
  have hgpos : (0 : ℚ) < (Int.gcd a' b' : ℚ) := by exact_mod_cast Nat.pos_of_ne_zero hg
  refine ⟨a' / (Int.gcd a' b' : ℤ), b' / (Int.gcd a' b' : ℤ), ?_, ?_, ?_,
    div_le_div_of_nonneg_right h1 hgpos.le, ?_⟩
  · exact (Int.mul_ediv_cancel' (Int.gcd_dvd_left a' b')).symm
  · exact (Int.mul_ediv_cancel' (Int.gcd_dvd_right a' b')).symm
  · exact Int.gcd_div_gcd_div_gcd (Nat.pos_of_ne_zero hg)
  · rw [← mul_div_assoc]
    exact div_le_div_of_nonneg_right h2 hgpos.le


/-! The window contact -/

theorem chart_identity {p q R k : ℕ} {y e : ℕ → ℤ} (hp0 : 0 < p)
    (hp : IsPath p q (R + k) y e) (lam : ℕ → ℚ) (a b : ℤ) (N h : ℕ)
    (hchart : (h : ℚ) * y 0 = a * N + b) :
    (a * alphaOf p q R (rowPoly R lam)) * N +
        (b * alphaOf p q R (rowPoly R lam) + h * etaOf p q R (contactP R k e lam)) =
      h * (q : ℚ) ^ R * stateSum R y lam := by
  have hid := core_identity hp0 hp lam
  linear_combination (-(alphaOf p q R (rowPoly R lam))) * hchart + (-(h : ℚ)) * hid

theorem window_claim : windowContact := by
  intro p q hq2 hqp hcop _ R k hR y e hp lam hz
  have hp0 : 0 < p := by omega
  have hq : q ≤ p := hqp.le
  refine ⟨contact_dvd R k e lam hz, natDegree_rowPoly_le R lam, natDegree_lowTrunc_le _ _,
    core_identity hp0 hp lam, core_cost_lower hq hp0 hp lam, core_cost_upper hq hp0 hp lam,
    fun hint => core_qk hcop hp lam hz hint, ?_⟩
  intro a b N h hN hh hchart
  refine ⟨chart_identity hp0 hp lam a b N h hchart, ?_⟩
  intro D hD hint
  have hz' : ∀ i < k, ∑ r ∈ Finset.range (R + 1), (fun r => (D : ℚ) * lam r) r * (e (r + i) : ℚ) = 0 := by
    intro i hi
    have h0 := hz i hi
    simp only
    rw [← mul_zero (D : ℚ), ← h0, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro r _
    ring
  obtain ⟨⟨z1, hz1⟩, ⟨z2, hz2⟩⟩ := core_integral (q := q) hp0 R k e (fun r => (D : ℚ) * lam r) hint
  refine ⟨a * z1, b * z1 + h * z2, ?_, ?_, ?_, ?_⟩
  · push_cast; rw [hz1]
  · push_cast; rw [hz1, hz2]
  · have := chart_identity hp0 hp (fun r => (D : ℚ) * lam r) a b N h hchart
    rw [← this]
    push_cast
    rw [hz1, hz2]
  · exact normalizes_of _ _ _ _ _ (core_cost_lower hq hp0 hp _)
      (core_cost_upper hq hp0 hp _)


/-! The balanced contact: reduction to the window contact on the shifted path -/

theorem reflect_shift (d : ℕ) (u v : ℕ → ℚ) (hu : u (d + 1) = 0) :
    ∑ r ∈ Finset.range (d + 1 + 1), u (d + 1 - r) * v r =
      ∑ i ∈ Finset.range (d + 1), u i * v (d + 1 - i) := by
  calc ∑ r ∈ Finset.range (d + 1 + 1), u (d + 1 - r) * v r
      = ∑ j ∈ Finset.range (d + 1 + 1), u j * v (d + 1 - j) := by
        rw [← Finset.sum_range_reflect (fun r => u (d + 1 - r) * v r) (d + 1 + 1)]
        apply Finset.sum_congr rfl
        intro j hj
        rw [Finset.mem_range] at hj
        have h0 : d + 1 + 1 - 1 - j = d + 1 - j := by omega
        have h2 : d + 1 - (d + 1 - j) = j := by omega
        simp only [h0, h2]
    _ = ∑ i ∈ Finset.range (d + 1), u i * v (d + 1 - i) + u (d + 1) * v (d + 1 - (d + 1)) :=
        Finset.sum_range_succ (fun j => u j * v (d + 1 - j)) (d + 1)
    _ = _ := by rw [hu]; simp

theorem bal_row {d : ℕ} (A : ℚ[X]) (hA : A.natDegree ≤ d) :
    rowPoly (d + 1) (fun r => A.coeff (d + 1 - r)) = A := by
  ext m
  rw [coeff_rowPoly]
  by_cases hm : m ≤ d + 1
  · simp only [hm, ↓reduceIte, Nat.sub_sub_self hm]
  · simp only [hm, ↓reduceIte]
    exact (coeff_eq_zero_of_natDegree_lt (by omega)).symm

theorem bal_path {p q s d : ℕ} {y e : ℕ → ℤ} (hd : 1 ≤ d) (hp : IsPath p q (s + 2 * d) y e) :
    IsPath p q (d + 1 + (d - 1)) (fun j => y (s + j)) (fun j => e (s + j)) := by
  obtain ⟨h1, h2, h3⟩ := hp
  refine ⟨fun j hj => h1 (s + j) (by omega), fun j hj => h2 (s + j) (by omega), fun j hj => ?_⟩
  exact h3 (s + j) (by omega)

theorem bal_contactP {d : ℕ} (hd : 1 ≤ d) (s : ℕ) (e : ℕ → ℤ) (A P : ℚ[X])
    (hA : A.natDegree ≤ d) (hP : P.natDegree ≤ d)
    (hdvd : X ^ (2 * d) ∣ A * bitPoly (2 * d) (fun j => e (s + j)) - P) :
    contactP (d + 1) (d - 1) (fun j => e (s + j)) (fun r => A.coeff (d + 1 - r)) = P := by
  have h2d : d + 1 + (d - 1) = 2 * d := by omega
  unfold contactP
  rw [bal_row A hA, h2d]
  rw [X_pow_dvd_iff] at hdvd
  ext n
  rw [coeff_lowTrunc]
  by_cases hn : n < d + 1
  · simp only [hn, ↓reduceIte]
    have := hdvd n (by omega)
    rw [coeff_sub] at this
    linarith
  · simp only [hn, ↓reduceIte]
    exact (coeff_eq_zero_of_natDegree_lt (by omega)).symm

theorem bal_stateSum {d : ℕ} (s : ℕ) (y : ℕ → ℤ) (A : ℚ[X]) (hA : A.natDegree ≤ d) :
    stateSum (d + 1) (fun j => y (s + j)) (fun r => A.coeff (d + 1 - r)) = balPhi s d y A := by
  unfold stateSum balPhi
  rw [reflect_shift d A.coeff (fun r => ((y (s + r) : ℤ) : ℚ))
    (coeff_eq_zero_of_natDegree_lt (by omega))]
  apply Finset.sum_congr rfl
  intro i hi
  rw [Finset.mem_range] at hi
  have : s + (d + 1 - i) = s + d + 1 - i := by omega
  rw [this]

theorem bal_wSum {d : ℕ} (s : ℕ) (y : ℕ → ℤ) (A : ℚ[X]) (hA : A.natDegree ≤ d) :
    wSum (d + 1) (fun j => y (s + j)) (fun r => A.coeff (d + 1 - r)) = balW s d y A := by
  unfold wSum balW
  rw [reflect_shift d (fun i => |A.coeff i|) (fun r => ((y (s + r) : ℤ) : ℚ))
    (by simp [coeff_eq_zero_of_natDegree_lt (show A.natDegree < d + 1 by omega)])]
  apply Finset.sum_congr rfl
  intro i hi
  rw [Finset.mem_range] at hi
  have : s + (d + 1 - i) = s + d + 1 - i := by omega
  rw [this]

theorem bal_window {d : ℕ} (s : ℕ) (e : ℕ → ℤ) (A : ℚ[X]) (hA : A.natDegree ≤ d) (t : ℕ) :
    ∑ r ∈ Finset.range (d + 1 + 1), (fun r => A.coeff (d + 1 - r)) r *
        ((fun j => e (s + j)) (r + t) : ℚ) =
      ∑ i ∈ Finset.range (d + 1), A.coeff i * (e (s + d + 1 - i + t) : ℚ) := by
  rw [reflect_shift d A.coeff (fun r => ((e (s + (r + t)) : ℤ) : ℚ))
    (coeff_eq_zero_of_natDegree_lt (by omega))]
  apply Finset.sum_congr rfl
  intro i hi
  rw [Finset.mem_range] at hi
  have : s + (d + 1 - i + t) = s + d + 1 - i + t := by omega
  rw [this]


theorem bal_windows {d : ℕ} (hd : 1 ≤ d) (s : ℕ) (e : ℕ → ℤ) (A P : ℚ[X])
    (hA : A.natDegree ≤ d) (hP : P.natDegree ≤ d)
    (hdvd : X ^ (2 * d) ∣ A * bitPoly (2 * d) (fun j => e (s + j)) - P) :
    ∀ t < d - 1, ∑ i ∈ Finset.range (d + 1), A.coeff i * (e (s + d + 1 - i + t) : ℚ) = 0 := by
  intro t ht
  have h2d : d + 1 + (d - 1) = 2 * d := by omega
  have h0 : (A * bitPoly (2 * d) (fun j => e (s + j))).coeff (d + 1 + t) = 0 := by
    have := (X_pow_dvd_iff.mp hdvd) (d + 1 + t) (by omega)
    rw [coeff_sub, coeff_eq_zero_of_natDegree_lt (by omega : P.natDegree < d + 1 + t)] at this
    linarith
  have h1 := coeff_AE_window (d + 1) (d - 1) (fun j => e (s + j))
    (fun r => A.coeff (d + 1 - r)) t ht
  rw [bal_row A hA, h2d, h0] at h1
  rw [← bal_window s e A hA t]
  exact h1.symm

theorem bal_core {p q s d : ℕ} {y e : ℕ → ℤ} (hq : q ≤ p) (hp0 : 0 < p) (hd : 1 ≤ d)
    (hp : IsPath p q (s + 2 * d) y e) (A P : ℚ[X]) (hA : A.natDegree ≤ d)
    (hP : P.natDegree ≤ d)
    (hdvd : X ^ (2 * d) ∣ A * bitPoly (2 * d) (fun j => e (s + j)) - P) :
    (∀ t < d - 1, ∑ i ∈ Finset.range (d + 1),
        A.coeff i * (e (s + d + 1 - i + t) : ℚ) = 0) ∧
      P = lowTrunc (d + 1) (A * bitPoly (2 * d) (fun j => e (s + j))) ∧
      alphaOf p q (d + 1) A * y s + etaOf p q (d + 1) P =
        (q : ℚ) ^ (d + 1) * balPhi s d y A ∧
      priceB p q (d + 1) (y s) A P ≤ (q : ℚ) ^ (d + 1) * balW s d y A ∧
      (q : ℚ) ^ (d + 1) * balW s d y A ≤
        (1 + 1 / (y s : ℚ)) * priceB p q (d + 1) (y s) A P := by
  have hpath := bal_path hd hp
  have hrow := bal_row A hA
  have hPc := bal_contactP hd s e A P hA hP hdvd
  have h2d : d + 1 + (d - 1) = 2 * d := by omega
  have hst := bal_stateSum s y A hA
  have hw := bal_wSum s y A hA
  refine ⟨bal_windows hd s e A P hA hP hdvd, ?_, ?_, ?_, ?_⟩
  · rw [← hPc]
    unfold contactP
    rw [hrow, h2d]
  · have h := core_identity (R := d + 1) (k := d - 1) hp0 hpath (fun r => A.coeff (d + 1 - r))
    rw [hrow, hPc, hst] at h
    simpa only [Nat.add_zero] using h.symm
  · have h := core_cost_lower (R := d + 1) (k := d - 1) hq hp0 hpath (fun r => A.coeff (d + 1 - r))
    rw [hrow, hPc, hw] at h
    simpa only [Nat.add_zero] using h
  · have h := core_cost_upper (R := d + 1) (k := d - 1) hq hp0 hpath (fun r => A.coeff (d + 1 - r))
    rw [hrow, hPc, hw] at h
    simpa only [Nat.add_zero] using h

theorem bal_chart_identity {p q s d : ℕ} {y : ℕ → ℤ} (a b : ℤ) (N h : ℕ) (A P : ℚ[X])
    (hchart : (h : ℚ) * y 0 = a * N + b)
    (hid : alphaOf p q (d + 1) A * y s + etaOf p q (d + 1) P =
      (q : ℚ) ^ (d + 1) * balPhi s d y A) :
    balPairA p q s d a A * N + balPairB p q s d b h y A P =
      h * (q : ℚ) ^ (s + d + 1) * balPhi s d y A := by
  unfold balPairA balPairB
  rw [show s + d + 1 = s + (d + 1) by ring, pow_add]
  linear_combination (-(alphaOf p q (d + 1) A * (p : ℚ) ^ s)) * hchart +
    ((h : ℚ) * (q : ℚ) ^ s) * hid

theorem balanced_claim : balancedContact := by
  intro p q hq2 hqp hcop _ s d hd y e hp A P hA hP hdvd
  have hp0 : 0 < p := by omega
  have hq : q ≤ p := hqp.le
  obtain ⟨hwin, hPlow, hid, hlo, hup⟩ := bal_core hq hp0 hd hp A P hA hP hdvd
  refine ⟨hwin, hPlow, hid, hlo, hup, ?_⟩
  intro a b N h hN hh hchart
  refine ⟨bal_chart_identity a b N h A P hchart hid, ?_⟩
  intro D hD hint
  have hA' : (C (D : ℚ) * A).natDegree ≤ d := (natDegree_C_mul_le _ _).trans hA
  have hP' : (C (D : ℚ) * P).natDegree ≤ d := (natDegree_C_mul_le _ _).trans hP
  have hdvd' : X ^ (2 * d) ∣ C (D : ℚ) * A * bitPoly (2 * d) (fun j => e (s + j)) -
      C (D : ℚ) * P := by
    have : C (D : ℚ) * A * bitPoly (2 * d) (fun j => e (s + j)) - C (D : ℚ) * P =
        C (D : ℚ) * (A * bitPoly (2 * d) (fun j => e (s + j)) - P) := by ring
    rw [this]
    exact Dvd.dvd.mul_left hdvd _
  obtain ⟨_, _, hid', hlo', hup'⟩ := bal_core hq hp0 hd hp _ _ hA' hP' hdvd'
  have hrow' := bal_row (C (D : ℚ) * A) hA'
  have hPc' := bal_contactP hd s e _ _ hA' hP' hdvd'
  have hint' : ∀ r ≤ d + 1, ∃ m : ℤ, (C (D : ℚ) * A).coeff (d + 1 - r) = m := by
    intro r hr
    rw [coeff_C_mul]
    by_cases h0 : r = 0
    · refine ⟨0, ?_⟩
      rw [coeff_eq_zero_of_natDegree_lt (by omega : A.natDegree < d + 1 - r)]
      simp
    · exact hint (d + 1 - r) (by omega)
  obtain ⟨⟨z1, hz1⟩, ⟨z2, hz2⟩⟩ := core_integral (q := q) hp0 (d + 1) (d - 1)
    (fun j => e (s + j)) (fun r => (C (D : ℚ) * A).coeff (d + 1 - r)) hint'
  rw [hrow'] at hz1
  rw [hPc'] at hz2
  refine ⟨a * (p : ℤ) ^ s * z1, z1 * ((p : ℤ) ^ s * b + h * ((q : ℤ) ^ s * y s - (p : ℤ) ^ s * y 0)) +
    z2 * h * (q : ℤ) ^ s, ?_, ?_, ?_, ?_⟩
  · unfold balPairA
    push_cast
    rw [hz1]
  · unfold balPairB
    push_cast
    rw [hz1, hz2]
  · have := bal_chart_identity a b N h (C (D : ℚ) * A) (C (D : ℚ) * P) hchart hid'
    rw [← this]
    unfold balPairA balPairB
    push_cast
    rw [hz1, hz2]
  · exact normalizes_of _ _ _ _ _ hlo' hup'

theorem correspondence_claim : balancedCorrespondence := by
  intro s d e A hd hA
  have h2d : d + 1 + (d - 1) = 2 * d := by omega
  constructor
  · rintro ⟨P, hP, hdvd⟩
    exact bal_windows hd s e A P hA hP hdvd
  · intro hw
    refine ⟨lowTrunc (d + 1) (A * bitPoly (2 * d) (fun j => e (s + j))),
      (natDegree_lowTrunc_le _ _).trans (by omega), ?_⟩
    rw [X_pow_dvd_iff]
    intro n hn
    rw [coeff_sub, coeff_lowTrunc]
    by_cases h : n < d + 1
    · simp [h]
    · simp only [h, ↓reduceIte, sub_zero]
      obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le (not_lt.mp h)
      have h1 := coeff_AE_window (d + 1) (d - 1) (fun j => e (s + j))
        (fun r => A.coeff (d + 1 - r)) t (by omega)
      rw [bal_row A hA, h2d] at h1
      rw [h1, bal_window s e A hA t]
      exact hw t (by omega)

theorem claim : statement :=
  ⟨window_claim, balanced_claim, correspondence_claim⟩

end Collatz.L11295
