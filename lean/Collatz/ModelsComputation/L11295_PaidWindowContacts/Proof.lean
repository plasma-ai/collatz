/-
Collatz/ModelsComputation/L11295_PaidWindowContacts/Proof.lean -- proof of
claim L11295.

Wiki claim: wiki/theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Windows as coefficients: the coefficient of `X^(R+t)` in `A E` is the
  `t`-th window sum (`coeff_row`, `coeff_trunc`, `product_window_coeff`,
  `window_dvd`).
* Cost bounds: iterating the recurrence with `beta = q/p` gives the
  endpoint identity; on the absolute row it gives the lower cost bound,
  and `beta^r (y_r + 1) <= y_0 + 1` the upper one (`norm_row`,
  `norm_contact`, `path_prefix`, `weighted_endpoint`, `weighted_upper`,
  `row_bounds`).
* Integral rows: the shifted sums satisfy `q Phi_(i+1) = p Phi_i`, so
  coprimality gives `q^k | Phi_0`; clearing coefficients gives an integer
  chart pair, and dividing by its positive gcd keeps both inequalities
  (`IntegralQ`, `integral_state`, `window_divisible`, `normalize_pair`,
  `chart_eq`).
* Balanced windows: reversing the coefficients of `A` on the shifted path
  gives the balanced bounds and the window correspondence (`reverseRow`,
  `reverse_poly`, `balanced_windows`, `correspondence`, `balanced_bounds`,
  `balanced`).
-/
import Collatz.ModelsComputation.L11295_PaidWindowContacts.Statement

open Collatz.L11295 Polynomial Finset
open scoped BigOperators

namespace Collatz.L11295

private lemma flip_sum {M : Type*} [AddCommMonoid M] (R : ℕ) (f : ℕ → ℕ → M) :
    ∑ r ∈ range (R + 1), f (R - r) r = ∑ i ∈ range (R + 1), f i (R - i) := by
  calc
    _ = ∑ i ∈ range (R + 1), f (R - (R - i)) (R - i) := by
      simpa using (sum_range_reflect (fun r => f (R - r) r) (R + 1)).symm
    _ = _ := by
      apply sum_congr rfl
      intro i hi
      rw [show R - (R - i) = i by have := mem_range.mp hi; omega]

private lemma coeff_bits (n i : ℕ) (e : ℕ → ℤ) :
    (bitPoly n e).coeff i = if i < n then (e i : ℚ) else 0 := by
  simp [bitPoly, finsetSum_coeff]

private lemma coeff_trunc (n i : ℕ) (F : ℚ[X]) :
    (lowTrunc n F).coeff i = if i < n then F.coeff i else 0 := by
  simp [lowTrunc, finsetSum_coeff]

private lemma coeff_row (R i : ℕ) (l : ℕ → ℚ) :
    (rowPoly R l).coeff i = if i ≤ R then l (R-i) else 0 := by
  unfold rowPoly
  rw [flip_sum R (fun i r => C (l r) * X ^ i)]
  simp [finsetSum_coeff]

private lemma degree_row (R : ℕ) (l : ℕ → ℚ) : (rowPoly R l).natDegree ≤ R := by
  exact natDegree_le_iff_coeff_eq_zero.mpr fun i hi => by simp [coeff_row, hi.not_ge]

private lemma degree_trunc (n : ℕ) (F : ℚ[X]) : (lowTrunc n F).natDegree ≤ n - 1 := by
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro i hi
  simp [coeff_trunc, show ¬ i < n by omega]

private lemma unique_trunc {F P : ℚ[X]} {R n : ℕ} (hR : R ≤ n) (hP : P.natDegree < R)
    (hc : X ^ n ∣ F - P) : P = lowTrunc R F := by
  ext i
  by_cases hi : i < R
  · have h := X_pow_dvd_iff.mp hc i (hi.trans_le hR)
    simpa [coeff_trunc, hi] using (sub_eq_zero.mp ((coeff_sub F P i).symm.trans h)).symm
  · simp [coeff_trunc, hi, coeff_eq_zero_of_natDegree_lt (lt_of_lt_of_le hP (le_of_not_gt hi))]

private lemma product_window_coeff {R n t : ℕ} (l : ℕ → ℚ) (e : ℕ → ℤ)
    (ht : R + t < n) :
    (rowPoly R l * bitPoly n e).coeff (R+t) =
      ∑ r ∈ range (R+1), l r * (e (r+t) : ℚ) := by
  simp only [rowPoly, sum_mul, finsetSum_coeff, mul_assoc, coeff_C_mul, coeff_X_pow_mul',
    coeff_bits]
  apply sum_congr rfl
  intro r hr
  have hr' := mem_range.mp hr
  simp [show R-r ≤ R+t by omega, show R+t-(R-r) = r+t by omega, show r+t < n by omega]

private lemma window_dvd {R k : ℕ} {l : ℕ → ℚ} {e : ℕ → ℤ}
    (hw : ∀ t < k, ∑ r ∈ range (R+1), l r * (e (r+t) : ℚ) = 0) :
    X^(R+k) ∣ rowPoly R l * bitPoly (R+k) e - contactP R k e l := by
  apply X_pow_dvd_iff.mpr
  intro i hi
  rw [coeff_sub, contactP, coeff_trunc]
  by_cases h : i < R
  · simp [h]
  · rw [ite_eq_right h, sub_zero]
    obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le (le_of_not_gt h)
    rw [product_window_coeff l e hi, hw t (by omega)]

private lemma trunc_columns (R k : ℕ) (e : ℕ → ℤ) (l : ℕ → ℚ) :
    contactP R k e l = ∑ r ∈ range (R+1), C (l r) * X ^ (R-r) * bitPoly r e := by
  ext i
  simp only [contactP, coeff_trunc, rowPoly, sum_mul, finsetSum_coeff, mul_assoc, coeff_C_mul,
    coeff_X_pow_mul', coeff_bits]
  by_cases hi : i < R
  · rw [ite_eq_left hi]
    apply sum_congr rfl
    intro r hr
    have hr' := mem_range.mp hr
    by_cases h : R-r ≤ i
    · simp [h, show i-(R-r) < r by omega, show i-(R-r) < R+k by omega]
    · simp [h]
  · rw [ite_eq_right hi]
    symm
    apply sum_eq_zero
    intro r hr
    have hr' := mem_range.mp hr
    simp [show R-r ≤ i by omega, show ¬ i-(R-r) < r by omega]

private lemma row_eval (R : ℕ) (l : ℕ → ℚ) (b : ℚ) :
    (rowPoly R l).eval b = ∑ r ∈ range (R+1), l r * b^(R-r) := by
  simp [rowPoly, eval_finsetSum]

private lemma contact_eval (R k : ℕ) (e : ℕ → ℤ) (l : ℕ → ℚ) (b : ℚ) :
    (contactP R k e l).eval b =
      ∑ r ∈ range (R+1), l r * b^(R-r) * (bitPoly r e).eval b := by
  simp [trunc_columns, eval_finsetSum]

private lemma norm_range {F : ℚ[X]} {n : ℕ} (hn : F.natDegree < n) (b : ℚ) :
    hNorm b F = ∑ i ∈ range n, |F.coeff i| * b^i := by
  unfold hNorm
  apply sum_subset
  · intro i hi
    exact mem_range.mpr ((le_natDegree_of_ne_zero (mem_support_iff.mp hi)).trans_lt hn)
  · intro i _ hi
    have hz : F.coeff i = 0 := by simpa [mem_support_iff] using hi
    simp [hz]

private lemma norm_row (R : ℕ) (l : ℕ → ℚ) (b : ℚ) :
    hNorm b (rowPoly R l) = (rowPoly R (fun r => |l r|)).eval b := by
  rw [norm_range (Nat.lt_succ_of_le (degree_row R l)),
    eval_eq_sum_range' (Nat.lt_succ_of_le (degree_row R (fun r => |l r|)))]
  apply sum_congr rfl
  intro i hi
  simp [coeff_row, Nat.le_of_lt_succ (mem_range.mp hi)]

private lemma norm_nonneg (F : ℚ[X]) {b : ℚ} (hb : 0 ≤ b) : 0 ≤ hNorm b F := by
  exact sum_nonneg fun i _ => mul_nonneg (abs_nonneg _) (pow_nonneg hb i)

private lemma norm_contact {R k : ℕ} (hR : 1 ≤ R) (e : ℕ → ℤ) (l : ℕ → ℚ)
    (he : ∀ i < R+k, 0 ≤ e i) {b : ℚ} (hb : 0 ≤ b) :
    hNorm b (contactP R k e l) ≤ (contactP R k e (fun r => |l r|)).eval b := by
  have deg (l' : ℕ → ℚ) : (contactP R k e l').natDegree < R :=
    (degree_trunc R _).trans_lt (by omega)
  rw [norm_range (deg l), eval_eq_sum_range' (deg (fun r => |l r|))]
  apply sum_le_sum
  intro i hi
  apply mul_le_mul_of_nonneg_right _ (pow_nonneg hb i)
  simp only [contactP, coeff_trunc, ite_eq_left (mem_range.mp hi), rowPoly, sum_mul,
    finsetSum_coeff, mul_assoc, coeff_C_mul]
  refine (abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
  apply sum_congr rfl
  intro r _
  have hn : 0 ≤ ((X : ℚ[X])^(R-r) * bitPoly (R+k) e).coeff i := by
    rw [coeff_X_pow_mul', coeff_bits]
    split_ifs with _ h
    · exact_mod_cast he _ h
    all_goals exact le_rfl
  rw [abs_mul, abs_of_nonneg hn]

private lemma path_prefix {p q n : ℕ} {y e : ℕ → ℤ} (hp : (p : ℚ) ≠ 0)
    (hqp : (q : ℚ) ≤ p) (path : IsPath p q n y e) (r : ℕ) (hr : r ≤ n) :
    let b := (q : ℚ)/p
    b^r * (y r : ℚ) = y 0 + (1-b) * (bitPoly r e).eval b ∧
    b^r * ((y r : ℚ) + 1) ≤ y 0 + 1 := by
  let b : ℚ := q / (p : ℚ)
  change b^r * _ = _ + (1-b) * (bitPoly r e).eval b ∧ b^r * _ ≤ _
  have hp' : (0 : ℚ) < p := lt_of_le_of_ne (Nat.cast_nonneg _) hp.symm
  have hb : 0 ≤ b := div_nonneg (Nat.cast_nonneg _) hp'.le
  have hb' : b ≤ 1 := (div_le_one hp').mpr hqp
  induction r with
  | zero => simp [bitPoly]
  | succ r ih =>
    obtain ⟨ih1, ih2⟩ := ih (by omega)
    have hrn : r < n := by omega
    have hrec : (q : ℚ) * y (r+1) = p * (y r : ℚ) + ((p : ℚ)-q) * e r := by
      exact_mod_cast path.2.2 r hrn
    have step : b * (y (r+1) : ℚ) = y r + (1-b) * e r := by
      dsimp [b]
      field_simp [hp]
      linarith only [hrec]
    have bits : bitPoly (r+1) e = bitPoly r e + C (e r : ℚ) * X^r := by
      simp [bitPoly, sum_range_succ]
    constructor
    · rw [pow_succ, mul_assoc, step, bits, eval_add, eval_mul, eval_C, eval_pow, eval_X]
      linear_combination ih1
    · have he : (e r : ℚ) ≤ 1 := by rcases path.2.1 r hrn with h | h <;> simp [h]
      calc
        b^(r+1) * ((y (r+1) : ℚ)+1) = b^r * (b * y (r+1) + b) := by rw [pow_succ]; ring
        _ ≤ b^r * ((y r : ℚ)+1) := by
          apply mul_le_mul_of_nonneg_left _ (pow_nonneg hb _)
          rw [step]
          linarith only [mul_le_mul_of_nonneg_left he (sub_nonneg.mpr hb')]
        _ ≤ _ := ih2

private lemma weighted_endpoint {R k : ℕ} {y e : ℕ → ℤ} {b : ℚ} (l : ℕ → ℚ)
    (hf : ∀ r ≤ R, b^r * (y r : ℚ) = y 0 + (1-b) * (bitPoly r e).eval b) :
    b^R * stateSum R y l =
      (rowPoly R l).eval b * y 0 + (1-b) * (contactP R k e l).eval b := by
  simp only [stateSum, row_eval, contact_eval, mul_sum, sum_mul, ← sum_add_distrib]
  apply sum_congr rfl
  intro r hr
  have hr' := Nat.le_of_lt_succ (mem_range.mp hr)
  rw [show b^R = b^(R-r) * b^r by rw [← pow_add, Nat.sub_add_cancel hr']]
  linear_combination l r * b^(R-r) * hf r hr'

private lemma weighted_upper {R : ℕ} {y : ℕ → ℤ} {b : ℚ} (hb : 0 ≤ b) (l : ℕ → ℚ)
    (hf : ∀ r ≤ R, b^r * ((y r : ℚ) + 1) ≤ y 0 + 1) :
    b^R * wSum R y l ≤ ((y 0 : ℚ) + 1) * hNorm b (rowPoly R l) := by
  rw [norm_row, row_eval, wSum, mul_sum, mul_sum]
  apply sum_le_sum
  intro r hr
  have hr' := Nat.le_of_lt_succ (mem_range.mp hr)
  have h : b^r * (y r : ℚ) ≤ y 0 + 1 := by
    linarith only [hf r hr', pow_nonneg hb r]
  have hpw : b^R = b^(R-r) * b^r := by rw [← pow_add, Nat.sub_add_cancel hr']
  rw [hpw]
  calc
    _ = (|l r| * b^(R-r)) * (b^r * y r) := by ring
    _ ≤ (|l r| * b^(R-r)) * ((y 0 : ℚ) + 1) :=
      mul_le_mul_of_nonneg_left h (mul_nonneg (abs_nonneg _) (pow_nonneg hb _))
    _ = _ := mul_comm _ _

private structure Bounds (p q R : ℕ) (y0 phi W : ℚ) (A P : ℚ[X]) : Prop where
  endpoint : (q : ℚ)^R * phi = alphaOf p q R A * y0 + etaOf p q R P
  lower : priceB p q R y0 A P ≤ (q : ℚ)^R * W
  upper : (q : ℚ)^R * W ≤ (1 + 1/y0) * priceB p q R y0 A P

private lemma row_bounds {p q R k : ℕ} (hq : 2 ≤ q) (hqp : q < p) (hR : 1 ≤ R)
    {y e : ℕ → ℤ} (path : IsPath p q (R+k) y e) (l : ℕ → ℚ) :
    Bounds p q R (y 0) (stateSum R y l) (wSum R y l) (rowPoly R l) (contactP R k e l) := by
  let b : ℚ := q / (p : ℚ)
  have hp : (0 : ℚ) < p := by exact_mod_cast (show 0 < p by omega)
  have hb : 0 ≤ b := div_nonneg (Nat.cast_nonneg _) hp.le
  have hqp' : (q : ℚ) ≤ p := by exact_mod_cast hqp.le
  have hy : (0 : ℚ) < y 0 := by exact_mod_cast path.1 0 (Nat.zero_le _)
  have hf (r : ℕ) (hr : r ≤ R) := path_prefix hp.ne' hqp' path r (by omega)
  have scale : (p : ℚ)^R * b^R = (q : ℚ)^R := by
    rw [← mul_pow, show (p : ℚ) * b = q by dsimp [b]; field_simp]
  have scale' : (p : ℚ)^R * (1-b) = ((p : ℚ)-q)*p^(R-1) := by
    rw [show (p : ℚ)^R = (p : ℚ)^(R-1)*p by rw [← pow_succ, show R-1+1 = R by omega]]
    dsimp [b]
    field_simp
  have eqn (u : ℕ → ℚ) :
      (q : ℚ)^R * stateSum R y u = alphaOf p q R (rowPoly R u) * y 0 +
        etaOf p q R (contactP R k e u) := by
    have H := weighted_endpoint (k := k) (b := b) u (fun r hr => (hf r hr).1)
    change _ = (p : ℚ)^R * (rowPoly R u).eval b * y 0 +
      (((p : ℚ) - q) * p^(R-1)) * (contactP R k e u).eval b
    rw [← scale, ← scale', mul_assoc, H]
    ring
  have hc : 0 ≤ ((p : ℚ)-q)*(p : ℚ)^(R-1) := mul_nonneg (sub_nonneg.mpr hqp') (by positivity)
  refine ⟨eqn l, ?_, ?_⟩
  · have he (i : ℕ) (hi : i < R+k) : 0 ≤ e i := by
      rcases path.2.1 i hi with hz | ho <;> simp [*]
    have H := mul_le_mul_of_nonneg_left (norm_contact hR e l he hb) hc
    change priceB p q R _ _ _ ≤ (q : ℚ)^R * stateSum R y (fun r => |l r|)
    rw [eqn, priceB, alphaOf, etaOf, norm_row]
    change _ ≤ (p : ℚ)^R * (rowPoly R (fun r => |l r|)).eval b * y 0 +
      (((p : ℚ)-q)*p^(R-1)) * (contactP R k e (fun r => |l r|)).eval b
    dsimp [b] at H ⊢
    linarith only [H]
  · have H := weighted_upper hb l (fun r hr => (hf r hr).2)
    have main_le : (p : ℚ)^R * y 0 * hNorm b (rowPoly R l) ≤
        priceB p q R (y 0) (rowPoly R l) (contactP R k e l) :=
      le_add_of_nonneg_right (mul_nonneg hc (norm_nonneg _ hb))
    calc
      _ = (p : ℚ)^R * (b^R * wSum R y l) := by rw [← mul_assoc, scale]
      _ ≤ (p : ℚ)^R * (((y 0 : ℚ)+1) * hNorm b (rowPoly R l)) :=
        mul_le_mul_of_nonneg_left H (by positivity)
      _ = (1 + 1/(y 0 : ℚ)) * ((p : ℚ)^R * y 0 * hNorm b (rowPoly R l)) := by
        field_simp
      _ ≤ _ := mul_le_mul_of_nonneg_left main_le (by positivity)

private def IntegralQ (v : ℚ) : Prop := ∃ z : ℤ, v = z

private lemma integral_sum {ι : Type*} (s : Finset ι) (f : ι → ℚ)
    (hf : ∀ i ∈ s, IntegralQ (f i)) : IntegralQ (∑ i ∈ s, f i) := by
  refine ⟨∑ i ∈ s, ⌊f i⌋, ?_⟩
  push_cast
  apply sum_congr rfl
  intro i hi
  obtain ⟨z, hz⟩ := hf i hi
  simp [hz]

private lemma integral_alpha {p q R : ℕ} {A : ℚ[X]} (hp : (p : ℚ) ≠ 0)
    (hA : A.natDegree ≤ R) (hc : ∀ i ≤ R, IntegralQ (A.coeff i)) :
    IntegralQ (alphaOf p q R A) := by
  rw [alphaOf, eval_eq_sum_range' (Nat.lt_succ_of_le hA), mul_sum]
  apply integral_sum
  intro i hi
  have h := Nat.le_of_lt_succ (mem_range.mp hi)
  obtain ⟨m, hm⟩ := hc i h
  refine ⟨(p : ℤ)^(R-i) * m * (q : ℤ)^i, ?_⟩
  push_cast
  rw [hm, div_pow]
  calc
    _ = ((p : ℚ)^(R-i) * p^i) * ((m : ℚ) * ((q : ℚ)^i / p^i)) := by
      rw [← pow_add, Nat.sub_add_cancel h]
    _ = _ := by field_simp

private lemma integral_eta {p q R : ℕ} {A P : ℚ[X]} {y0 : ℤ} {phi W : ℚ}
    (bd : Bounds p q R y0 phi W A P) (hphi : IntegralQ phi)
    (halpha : IntegralQ (alphaOf p q R A)) : IntegralQ (etaOf p q R P) := by
  obtain ⟨m, hm⟩ := hphi
  obtain ⟨a, ha⟩ := halpha
  refine ⟨(q : ℤ)^R*m - a*y0, ?_⟩
  have hh := bd.endpoint
  rw [hm, ha] at hh
  push_cast
  linarith only [hh]

private lemma integral_state {R : ℕ} (y : ℕ → ℤ) {l : ℕ → ℚ}
    (hl : ∀ r ≤ R, IntegralQ (l r)) : IntegralQ (stateSum R y l) := by
  apply integral_sum
  intro r hr
  obtain ⟨z, hz⟩ := hl r (Nat.le_of_lt_succ (mem_range.mp hr))
  exact ⟨z*y r, by simp [hz]⟩

private lemma window_divisible {p q R k : ℕ} {y e : ℕ → ℤ} {l : ℕ → ℚ}
    (cop : Nat.Coprime p q) (path : IsPath p q (R+k) y e)
    (hw : ∀ t < k, ∑ r ∈ range (R+1), l r * (e (r+t) : ℚ) = 0)
    (hl : ∀ r ≤ R, IntegralQ (l r)) :
    ∃ m : ℤ, stateSum R y l = (q : ℚ)^k * m := by
  let z (r : ℕ) : ℤ := ⌊l r⌋
  have hz (r : ℕ) (hr : r ∈ range (R+1)) : (z r : ℚ) = l r := by
    obtain ⟨m, hm⟩ := hl r (Nat.le_of_lt_succ (mem_range.mp hr))
    simp [z, hm]
  let F (i : ℕ) : ℤ := ∑ r ∈ range (R+1), z r * y (r+i)
  have hzero (i : ℕ) (hi : i < k) : ∑ r ∈ range (R+1), z r * e (r+i) = 0 := by
    have H : ∑ r ∈ range (R+1), (z r : ℚ) * e (r+i) = 0 := by
      rw [← hw i hi]
      exact sum_congr rfl fun r hr => by rw [hz r hr]
    exact_mod_cast H
  have step (i : ℕ) (hi : i < k) : (q : ℤ) * F (i+1) = (p : ℤ) * F i := by
    calc
      _ = ∑ r ∈ range (R+1), z r * ((q : ℤ) * y ((r+i)+1)) := by
        simp only [F, mul_sum, Nat.add_assoc]
        exact sum_congr rfl fun r _ => by ring
      _ = ∑ r ∈ range (R+1), ((p : ℤ) * (z r * y (r+i)) + ((p : ℤ)-q) * (z r * e (r+i))) := by
        apply sum_congr rfl
        intro r hr
        have hr' := mem_range.mp hr
        rw [path.2.2 (r+i) (by omega)]
        ring
      _ = _ := by rw [sum_add_distrib, ← mul_sum, ← mul_sum, hzero i hi, mul_zero, add_zero]
  have iter (i : ℕ) (hi : i ≤ k) : (q : ℤ)^i * F i = (p : ℤ)^i * F 0 := by
    induction i with
    | zero => simp
    | succ i ih =>
      calc
        _ = (q : ℤ)^i * ((q : ℤ) * F (i+1)) := by rw [pow_succ, mul_assoc]
        _ = (p : ℤ) * ((q : ℤ)^i * F i) := by rw [step i (by omega)]; ring
        _ = _ := by rw [ih (by omega), pow_succ]; ring
  have hd : (q : ℤ)^k ∣ (p : ℤ)^k * F 0 := ⟨F k, (iter k le_rfl).symm⟩
  obtain ⟨m, hm⟩ := cop.symm.isCoprime.pow.dvd_of_dvd_mul_left hd
  have hF : stateSum R y l = (F 0 : ℚ) := by
    simp only [F, stateSum, Int.cast_sum, Int.cast_mul, Nat.add_zero]
    exact sum_congr rfl fun r hr => by rw [hz r hr]
  exact ⟨m, hF.trans (by exact_mod_cast hm)⟩

private lemma normalize_pair (a b : ℤ) {B W f : ℚ} (h₁ : B ≤ W) (h₂ : W ≤ f*B) :
    Normalizes a b B W f := by
  intro hg
  obtain ⟨a', b', hprim, ha, hb⟩ := Int.exists_gcd_one (Nat.pos_of_ne_zero hg)
  refine ⟨a', b', ha.trans (mul_comm _ _), hb.trans (mul_comm _ _), hprim, ?_, ?_⟩
  · exact div_le_div_of_nonneg_right h₁ (Nat.cast_nonneg _)
  · rw [← mul_div_assoc]
    exact div_le_div_of_nonneg_right h₂ (Nat.cast_nonneg _)

private lemma chart_eq {p q R : ℕ} {A P : ℚ[X]} {y0 phi W : ℚ}
    (bd : Bounds p q R y0 phi W A P) {a b : ℤ} {N h : ℕ}
    (hy : (h : ℚ)*y0 = a*N + b) :
    (a * alphaOf p q R A) * N + (b * alphaOf p q R A + h * etaOf p q R P) =
      h * (q : ℚ)^R * phi := by
  linear_combination -(alphaOf p q R A) * hy - (h : ℚ) * bd.endpoint

private theorem windows : windowContact := by
  intro p q hq hqp cop _ R k hR y e path l hw
  have bd := row_bounds hq hqp hR path l
  refine ⟨window_dvd hw, degree_row R l, degree_trunc R _, bd.endpoint, bd.lower, bd.upper,
    window_divisible cop path hw, ?_⟩
  intro a b N h _ _ hy
  refine ⟨chart_eq bd hy, ?_⟩
  intro D _ hD
  let u (r : ℕ) : ℚ := D * l r
  have bu := row_bounds hq hqp hR path u
  have hp : (p : ℚ) ≠ 0 := by exact_mod_cast (show p ≠ 0 by omega)
  have ha : IntegralQ (alphaOf p q R (rowPoly R u)) := by
    apply integral_alpha hp (degree_row R u)
    intro i hi
    rw [coeff_row, ite_eq_left hi]
    exact hD (R-i) (Nat.sub_le _ _)
  obtain ⟨v, hv⟩ := integral_eta bu (integral_state y hD) ha
  obtain ⟨z, hz⟩ := ha
  have h1 : ((a*z : ℤ) : ℚ) = a * alphaOf p q R (rowPoly R u) := by simp [hz]
  have h2 : ((b*z + (h : ℤ)*v : ℤ) : ℚ) =
      b * alphaOf p q R (rowPoly R u) + h * etaOf p q R (contactP R k e u) := by simp [hz, hv]
  exact ⟨_, _, h1, h2, by rw [h1, h2]; exact chart_eq bu hy,
    normalize_pair _ _ bu.lower bu.upper⟩

private noncomputable def reverseRow (R : ℕ) (A : ℚ[X]) (r : ℕ) : ℚ := A.coeff (R-r)

private lemma reverse_poly {R : ℕ} (A : ℚ[X]) (hA : A.natDegree ≤ R) :
    rowPoly R (reverseRow R A) = A := by
  ext i
  rw [coeff_row]
  by_cases h : i ≤ R
  · simp [h, reverseRow, show R-(R-i) = i by omega]
  · simp [h, coeff_eq_zero_of_natDegree_lt (p := A) (show A.natDegree < i by omega)]

private lemma balanced_sum {s d : ℕ} {A : ℚ[X]} (hA : A.natDegree ≤ d)
    (g : ℚ → ℚ) (hg : g 0 = 0) (f : ℕ → ℚ) :
    ∑ r ∈ range (d+1+1), g (reverseRow (d+1) A r) * f (s+r) =
      ∑ i ∈ range (d+1), g (A.coeff i) * f (s+d+1-i) := by
  unfold reverseRow
  rw [flip_sum (d+1) (fun i r => g (A.coeff i) * f (s+r)), sum_range_succ]
  have hz : A.coeff (d+1) = 0 := coeff_eq_zero_of_natDegree_lt (by omega)
  simp only [hz, hg, zero_mul, add_zero]
  apply sum_congr rfl
  intro i hi
  rw [show s+(d+1-i) = s+d+1-i by have := mem_range.mp hi; omega]

private lemma balanced_coeff {s d t : ℕ} (e : ℕ → ℤ) {A : ℚ[X]} (hA : A.natDegree ≤ d)
    (ht : d+1+t < 2*d) :
    (A * bitPoly (2*d) (fun j => e (s+j))).coeff (d+1+t) =
      ∑ i ∈ range (d+1), A.coeff i * (e (s+d+1-i+t) : ℚ) := by
  calc
    _ = (rowPoly (d+1) (reverseRow (d+1) A) * bitPoly (2*d) (fun j => e (s+j))).coeff
        (d+1+t) := by rw [reverse_poly A (by omega)]
    _ = ∑ r ∈ range (d+1+1), reverseRow (d+1) A r * (e (s+(r+t)) : ℚ) :=
      product_window_coeff _ _ ht
    _ = _ := by
      simpa only [Nat.add_assoc] using
        balanced_sum (s := s) hA (fun v => v) rfl (fun j => (e (j+t) : ℚ))

private lemma balanced_windows {s d : ℕ} {e : ℕ → ℤ} {A P : ℚ[X]}
    (hA : A.natDegree ≤ d) (hP : P.natDegree ≤ d)
    (hc : X^(2*d) ∣ A * bitPoly (2*d) (fun j => e (s+j)) - P) :
    ∀ t < d-1, ∑ i ∈ range (d+1), A.coeff i * (e (s+d+1-i+t) : ℚ) = 0 := by
  intro t ht
  have hn : d+1+t < 2*d := by omega
  have H := X_pow_dvd_iff.mp hc _ hn
  rw [coeff_sub, balanced_coeff e hA hn,
    coeff_eq_zero_of_natDegree_lt (p := P) (show P.natDegree < d+1+t by omega), sub_zero] at H
  exact H

private theorem correspondence : balancedCorrespondence := by
  intro s d e A hd hA
  constructor
  · rintro ⟨P, hP, hc⟩
    exact balanced_windows hA hP hc
  · intro hw
    let F := A * bitPoly (2*d) (fun j => e (s+j))
    refine ⟨lowTrunc (d+1) F, by simpa using degree_trunc (d+1) F, X_pow_dvd_iff.mpr ?_⟩
    intro i hi
    change (F - lowTrunc (d+1) F).coeff i = 0
    rw [coeff_sub, coeff_trunc]
    by_cases h : i < d+1
    · simp [h]
    · rw [ite_eq_right h, sub_zero]
      obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le (le_of_not_gt h)
      exact (balanced_coeff e hA hi).trans (hw t (by omega))

private lemma shift_path {p q s n : ℕ} {y e : ℕ → ℤ} (path : IsPath p q (s+n) y e) :
    IsPath p q n (fun j => y (s+j)) (fun j => e (s+j)) := by
  refine ⟨fun j hj => path.1 (s+j) (by omega), fun j hj => path.2.1 (s+j) (by omega), ?_⟩
  intro j hj
  simpa only [Nat.add_assoc] using path.2.2 (s+j) (by omega)

private lemma balanced_bounds {p q s d : ℕ} (hq : 2 ≤ q) (hqp : q < p) (hd : 1 ≤ d)
    {y e : ℕ → ℤ} (path : IsPath p q (s+2*d) y e) {A P : ℚ[X]} (hA : A.natDegree ≤ d)
    (hP : P = lowTrunc (d+1) (A * bitPoly (2*d) (fun j => e (s+j)))) :
    Bounds p q (d+1) (y s) (balPhi s d y A) (balW s d y A) A P := by
  let u := reverseRow (d+1) A
  let Y (j : ℕ) := y (s+j)
  let E (j : ℕ) := e (s+j)
  have hn : d+1+(d-1) = 2*d := by omega
  have path' : IsPath p q (d+1+(d-1)) Y E := by rw [hn]; exact shift_path path
  have bd := row_bounds (R := d+1) (k := d-1) hq hqp (by omega) path' u
  have hrow : rowPoly (d+1) u = A := reverse_poly A (by omega)
  have htr : contactP (d+1) (d-1) E u = P := by rw [contactP, hn, hrow]; exact hP.symm
  have hphi : stateSum (d+1) Y u = balPhi s d y A :=
    balanced_sum hA (fun v => v) rfl (fun j => (y j : ℚ))
  have hW : wSum (d+1) Y u = balW s d y A :=
    balanced_sum hA abs abs_zero (fun j => (y j : ℚ))
  rwa [htr, hrow, hphi, hW, show Y 0 = y s by simp [Y]] at bd

private lemma scale_trunc (u : ℚ) (n : ℕ) (F : ℚ[X]) :
    C u * lowTrunc n F = lowTrunc n (C u * F) := by
  ext i
  by_cases h : i < n <;> simp [coeff_trunc, h]

private lemma balanced_chart {p q s d : ℕ} {A P : ℚ[X]} {y : ℕ → ℤ}
    (bd : Bounds p q (d+1) (y s) (balPhi s d y A) (balW s d y A) A P)
    {a b : ℤ} {N h : ℕ} (hy : (h : ℚ) * y 0 = a*N + b) :
    balPairA p q s d a A * N + balPairB p q s d b h y A P =
      h * (q : ℚ)^(s+d+1) * balPhi s d y A := by
  rw [balPairA, balPairB, Nat.add_assoc s d 1, pow_add]
  linear_combination -((p : ℚ)^s * alphaOf p q (d+1) A) * hy -
    ((h : ℚ) * (q : ℚ)^s) * bd.endpoint

private theorem balanced : balancedContact := by
  intro p q hq hqp _ _ s d hd y e path A P hA hP hc
  have htr := unique_trunc (R := d+1) (by omega) (Nat.lt_succ_of_le hP) hc
  have bd := balanced_bounds hq hqp hd path hA htr
  refine ⟨balanced_windows hA hP hc, htr, bd.endpoint.symm, bd.lower, bd.upper, ?_⟩
  intro a b N h _ _ hy
  refine ⟨balanced_chart bd hy, ?_⟩
  intro D _ hD
  let A' := C (D : ℚ) * A
  let P' := C (D : ℚ) * P
  have hA' : A'.natDegree ≤ d := (natDegree_C_mul_le _ _).trans hA
  have htr' : P' = lowTrunc (d+1) (A' * bitPoly (2*d) (fun j => e (s+j))) := by
    dsimp [A', P']
    rw [htr, scale_trunc, mul_assoc]
  have bd' := balanced_bounds hq hqp hd path hA' htr'
  have hc' (i : ℕ) (hi : i ≤ d) : IntegralQ (A'.coeff i) := by
    simpa only [IntegralQ, A', coeff_C_mul] using hD i hi
  have halpha : IntegralQ (alphaOf p q (d+1) A') := by
    apply integral_alpha (by exact_mod_cast (show p ≠ 0 by omega)) (by omega)
    intro i _
    by_cases hi : i ≤ d
    · exact hc' i hi
    · exact ⟨0, by simp [coeff_eq_zero_of_natDegree_lt (p := A') (show A'.natDegree < i by omega)]⟩
  have hphi : IntegralQ (balPhi s d y A') := by
    apply integral_sum
    intro i hi
    obtain ⟨z, hz⟩ := hc' i (Nat.le_of_lt_succ (mem_range.mp hi))
    exact ⟨z*y (s+d+1-i), by simp [hz]⟩
  obtain ⟨v, hv⟩ := integral_eta bd' hphi halpha
  obtain ⟨z, hz⟩ := halpha
  let a' : ℤ := a*(p : ℤ)^s*z
  let b' : ℤ := z * ((p : ℤ)^s*b + h*((q : ℤ)^s*y s - (p : ℤ)^s*y 0)) + v*h*(q : ℤ)^s
  have h1 : (a' : ℚ) = balPairA p q s d a A' := by simp [a', balPairA, hz]
  have h2 : (b' : ℚ) = balPairB p q s d b h y A' P' := by simp [b', balPairB, hz, hv]
  exact ⟨a', b', h1, h2, by rw [h1, h2]; exact balanced_chart bd' hy,
    normalize_pair _ _ bd'.lower bd'.upper⟩

/-- Claim L11295. -/
theorem claim : statement := ⟨windows, balanced, correspondence⟩

end Collatz.L11295
