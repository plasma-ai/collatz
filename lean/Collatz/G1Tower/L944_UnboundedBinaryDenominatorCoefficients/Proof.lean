/-
Collatz/G1Tower/L944_UnboundedBinaryDenominatorCoefficients/Proof.lean -- proof
of claim L944.

Wiki claim: wiki/theory/g1_tower/L944_unbounded_binary_denominator_coefficients
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The rational model (section 1): with `T = 2 z^2` (`tau`),
  `G_t = 1 + T + ... + T^(t-1)` (`Gt`, `Gz`), `U = ∏ G_(t_i)`, `V`, the
  rows `Q = (1 - T) U` (`Qm`) and `P = (1 + z) U + z V` (`Pm`). The
  series `F = (1 + z)/(1 - T) + z ∑ T^(t_i - 1)/(1 - T^(t_i))` (`Fser`,
  `Sser_rel`) satisfies `Q F = P` (`Qm_mul_Fser`), with coefficients
  `f_(2j) = 2^j`, `f_(2j+1) = 2^j (1 + e_j)` (`coeff_Fser`), and full
  contact follows from agreeing coefficients (`contact_of_series`).
* Primitivity and poles (section 2): distinct `G_a`, `G_b` are coprime by a
  Bezout identity in `ℤ[T]` (`Gt_coprime`); `P` is coprime to each
  `G_(t_i)(T)` (`isCoprime_Pm_Gz`) and, modulo `1 - T`, to the linear
  residue `c + e z`, whose quadratic resultant `e^2 - 2c^2` is nonzero by
  the irrationality of `sqrt 2` (`Pm_mod`, `isCoprime_lin_quad`,
  `sq_ne_two_mul_sq`); hence `P`, `Q` are coprime over `ℚ`
  (`isCoprime_Pm_Qm`) and, with `Q(0) = 1`, relatively prime in `ℤ[z]`
  (`isRelPrime_of`). Every root has `|T| = 1` (`root_norm`), and
  `Q = 1 + (r - 1) T + T^2 E` gives `Q_2 = 2(r - 1)` (`coeff_two_Qm`);
  `deg Q = 2 ∑ (t_i - 1) + 2 ≥ deg P + 1` (`natDegree_Qm`,
  `natDegree_Pm_le`).
* The complete lattice and its price (section 3): the determinant
  `P B - Q A` has contact `M` and degree below `M`, so it vanishes and every
  row is `E (P, Q)` (`line_of_contact`); Gauss's lemma for the primitive `Q`
  makes `E` integral (`int_line_of_contact`), giving the unique basis
  coordinates (`lattice_basis`) and the complete real span
  (`real_line_of_contact`, `mem_span_of_real`). Heights are bounded through
  weighted coefficient sums of nonnegative pieces (`wsum`, `height_le`), and
  integral removal of a rational common zero divides `E` by the primitive
  `D z - x` (`strip`, `Qm_ne_zero_rat`).
* Bounded comparison and width (section 4): `Q(q) > 7/8`, `1 < P/Q < 2`
  when every `t_i - 1 ≥ r` (`PQ_bounds`), `1 < H_M(q) < 2`
  (`Hwin_bounds`), and `N(Q) ≤ (3/2) 2^r` (`normN_Qm_le`, `width_bound`).
* Parameters (section 5): `r = max{j : (j!)^4 ≤ M}`, `W = r!`,
  `a = floor(M/(6 r W))`, `t_i = a W + 1 + i W` (`rr`, `WW`, `aa`, `tt`) are
  pairwise coprime (`tt_coprime`); once `r ≥ 10` (`Num`), the joint degree
  satisfies `|p - M/3| ≤ 3 M / W` (`pp_close`), the first intersection of
  two periods lies beyond the window (`aW_sq`, `eCnt_le_one`), the price
  `(r + 2) 2^S ≤ 2^M ≤ H_0` holds (`tsum_le`, `height_H0`), and
  `r ≤ 3 log M` (`rr_le_log`); `cap_bounds` gives `p ≤ L` and `p + L < M`
  for `Δ_n ≤ M/72`.
* The word (`word`) reads, at each position `x`, the binary prefix
  (`bitAt`) of the window starting at `2^(log_2 x)`; the windows are
  disjoint since `M ≤ 2^n` (`Mfam_le`, `word_window`), and the window
  coefficients equal the series coefficients (`cwin_eq`). `claim` collects
  these at every late `n`, where `r = rr M → ∞` (`tendsto_rr_Mfam`).
-/
import Collatz.G1Tower.L944_UnboundedBinaryDenominatorCoefficients.Statement

open Polynomial Filter Asymptotics

namespace Collatz.L944

noncomputable section

/-! The rational model: `T = 2 z^2`, `G_t(T) = 1 + T + ... + T^(t-1)` -/

/-- `T = 2 z^2`. -/
def tau : ℤ[X] := C 2 * X ^ 2

/-- `G_t(T) = 1 + T + ... + T^(t-1)`, a polynomial in `T`. -/
def Gt (t : ℕ) : ℤ[X] := ∑ k ∈ Finset.range t, X ^ k

/-- `U(T) = ∏_i G_(t_i)(T)`. -/
def Ut (r : ℕ) (t : ℕ → ℕ) : ℤ[X] := ∏ i ∈ Finset.range r, Gt (t i)

/-- `V(T) = ∑_i T^(t_i - 1) ∏_(j ≠ i) G_(t_j)(T)`. -/
def Vt (r : ℕ) (t : ℕ → ℕ) : ℤ[X] :=
  ∑ i ∈ Finset.range r, X ^ (t i - 1) * ∏ j ∈ (Finset.range r).erase i, Gt (t j)

/-- `Q(z) = (1 - T) U(T)`. -/
def Qm (r : ℕ) (t : ℕ → ℕ) : ℤ[X] := (1 - tau) * (Ut r t).comp tau

/-- `P(z) = (1 + z) U(T) + z V(T)`. -/
def Pm (r : ℕ) (t : ℕ → ℕ) : ℤ[X] := (1 + X) * (Ut r t).comp tau + X * (Vt r t).comp tau

/-- `G_t(2 z^2)`. -/
def Gz (t : ℕ) : ℤ[X] := (Gt t).comp tau

theorem Gz_eq (t : ℕ) : Gz t = ∑ k ∈ Finset.range t, tau ^ k := by
  simp [Gz, Gt, Polynomial.sum_comp]

theorem Ut_comp (r : ℕ) (t : ℕ → ℕ) : (Ut r t).comp tau = ∏ i ∈ Finset.range r, Gz (t i) := by
  simp [Ut, Gz, Polynomial.prod_comp]

theorem Vt_comp (r : ℕ) (t : ℕ → ℕ) : (Vt r t).comp tau =
    ∑ i ∈ Finset.range r, tau ^ (t i - 1) * ∏ j ∈ (Finset.range r).erase i, Gz (t j) := by
  simp [Vt, Gz, Polynomial.sum_comp, Polynomial.prod_comp]

theorem Gt_mul (t : ℕ) : Gt t * (X - 1) = X ^ t - 1 := by
  simp [Gt, geom_sum_mul]

/-- Distinct `G_a`, `G_b` with coprime periods are coprime in `ℤ[T]`. -/
theorem Gt_coprime {a b : ℕ} (hab : Nat.Coprime a b) (hb : 2 ≤ b) :
    IsCoprime (Gt a) (Gt b) := by
  obtain ⟨m, -, hm⟩ := Nat.exists_mul_mod_eq_one_of_coprime hab (by omega)
  have hdiv := Nat.div_add_mod (a * m) b
  rw [hm] at hdiv
  set v := a * m / b
  set A : ℤ[X] := ∑ k ∈ Finset.range m, (X ^ a) ^ k
  set B : ℤ[X] := ∑ k ∈ Finset.range v, (X ^ b) ^ k
  have h1 : A * Gt a * (X - 1) = X ^ (a * m) - 1 := by
    rw [mul_assoc, Gt_mul, pow_mul]
    simp only [A]
    rw [geom_sum_mul]
  have h2 : B * Gt b * (X - 1) = X ^ (b * v) - 1 := by
    rw [mul_assoc, Gt_mul, pow_mul]
    simp only [B]
    rw [geom_sum_mul]
  have h3 : (A * Gt a + (-(X * B)) * Gt b - 1) * (X - 1) = 0 := by
    have : (X : ℤ[X]) ^ (a * m) = X * X ^ (b * v) := by
      rw [← hdiv, pow_add, pow_one, mul_comm]
    linear_combination h1 - X * h2 + this
  have hX : (X - 1 : ℤ[X]) ≠ 0 := by
    simpa using X_sub_C_ne_zero (1 : ℤ)
  rcases mul_eq_zero.mp h3 with h | h
  · exact ⟨A, -(X * B), by linear_combination h⟩
  · exact absurd h hX

/-! Coprimality of the model -/

/-- Periods `2 ≤ t_0, ..., t_(r-1)`, pairwise coprime. -/
def Periods (r : ℕ) (t : ℕ → ℕ) : Prop :=
  (∀ i < r, 2 ≤ t i) ∧ ∀ i < r, ∀ j < r, i ≠ j → Nat.Coprime (t i) (t j)

theorem coprime_of_dvd_sub {R : Type*} [CommRing R] {a b c : R} (h : IsCoprime a c)
    (hd : c ∣ b - a) : IsCoprime b c := by
  obtain ⟨k, hk⟩ := hd
  have : b = a + c * k := by rw [← hk]; ring
  rw [this]
  exact h.add_mul_left_left k

theorem Gz_succ (t : ℕ) : Gz (t + 1) = 1 + tau * ∑ k ∈ Finset.range t, tau ^ k := by
  rw [Gz_eq, Finset.sum_range_succ', Finset.mul_sum]
  simp only [pow_zero, pow_succ]
  rw [add_comm]
  congr 1
  refine Finset.sum_congr rfl fun k _ => by ring

theorem isCoprime_tau_Gz (t : ℕ) (ht : 1 ≤ t) : IsCoprime tau (Gz t) := by
  obtain ⟨s, rfl⟩ : ∃ s, t = s + 1 := ⟨t - 1, by omega⟩
  rw [Gz_succ]
  exact ⟨-(∑ k ∈ Finset.range s, tau ^ k), 1, by ring⟩

theorem isCoprime_X_Gz (t : ℕ) (ht : 1 ≤ t) : IsCoprime (X : ℤ[X]) (Gz t) := by
  have h := isCoprime_tau_Gz t ht
  have htau : tau = X * (C 2 * X) := by simp only [tau]; ring
  rw [htau] at h
  exact h.of_mul_left_left

theorem isCoprime_Gz {a b : ℕ} (hab : Nat.Coprime a b) (hb : 2 ≤ b) :
    IsCoprime (Gz a) (Gz b) :=
  (Gt_coprime hab hb).map (Polynomial.compRingHom tau)

/-- `P` is coprime to each factor `G_(t_i)(T)` of `Q`, already over `ℤ`. -/
theorem isCoprime_Pm_Gz {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) {i : ℕ} (hi : i < r) :
    IsCoprime (Pm r t) (Gz (t i)) := by
  have hmem : i ∈ Finset.range r := Finset.mem_range.mpr hi
  have hcop : IsCoprime (X * tau ^ (t i - 1) * ∏ j ∈ (Finset.range r).erase i, Gz (t j))
      (Gz (t i)) := by
    refine IsCoprime.mul_left (IsCoprime.mul_left ?_ ?_) ?_
    · exact isCoprime_X_Gz _ (by have := ht.1 i hi; omega)
    · exact (isCoprime_tau_Gz _ (by have := ht.1 i hi; omega)).pow_left
    · refine IsCoprime.prod_left fun j hj => ?_
      have hj' := Finset.mem_erase.mp hj
      have hjr := Finset.mem_range.mp hj'.2
      exact isCoprime_Gz (ht.2 j hjr i hi hj'.1) (ht.1 i hi)
  refine coprime_of_dvd_sub hcop ?_
  have hU : Gz (t i) ∣ (Ut r t).comp tau := by
    rw [Ut_comp]
    exact Finset.dvd_prod_of_mem _ hmem
  have hV : Gz (t i) ∣ (Vt r t).comp tau - tau ^ (t i - 1) *
      ∏ j ∈ (Finset.range r).erase i, Gz (t j) := by
    rw [Vt_comp, ← Finset.add_sum_erase _ _ hmem, add_sub_cancel_left]
    refine Finset.dvd_sum fun k hk => ?_
    have hk' := Finset.mem_erase.mp hk
    refine Dvd.dvd.mul_left (Finset.dvd_prod_of_mem _ ?_) _
    exact Finset.mem_erase.mpr ⟨fun h => hk'.1 h.symm, hmem⟩
  have : Pm r t - X * tau ^ (t i - 1) * ∏ j ∈ (Finset.range r).erase i, Gz (t j) =
      (1 + X) * (Ut r t).comp tau + X * ((Vt r t).comp tau - tau ^ (t i - 1) *
        ∏ j ∈ (Finset.range r).erase i, Gz (t j)) := by
    simp only [Pm]; ring
  rw [this]
  exact dvd_add (hU.mul_left _) (hV.mul_left _)

/-- No nonzero integer square is twice a square. -/
theorem sq_ne_two_mul_sq {a b : ℤ} (hb : b ≠ 0) : a ^ 2 ≠ 2 * b ^ 2 := by
  intro h
  have hb' : (0 : ℝ) < |(b : ℝ)| := abs_pos.mpr (by exact_mod_cast hb)
  have hsq : (|(a : ℝ)| / |(b : ℝ)|) ^ 2 = 2 := by
    rw [div_pow, sq_abs, sq_abs, div_eq_iff (by positivity)]
    exact_mod_cast h
  have hs : Real.sqrt 2 = |(a : ℝ)| / |(b : ℝ)| := by
    rw [← hsq, Real.sqrt_sq (by positivity)]
  refine (irrational_iff_ne_rational _).mp irrational_sqrt_two |a| |b|
    (by simpa using hb) ?_
  rw [hs]
  push_cast
  rfl

/-- The constant `c = ∏ t_i` and `e = c + ∑_i ∏_(j ≠ i) t_j`. -/
def cc (r : ℕ) (t : ℕ → ℕ) : ℤ := ∏ i ∈ Finset.range r, (t i : ℤ)

def ee (r : ℕ) (t : ℕ → ℕ) : ℤ :=
  cc r t + ∑ i ∈ Finset.range r, ∏ j ∈ (Finset.range r).erase i, (t j : ℤ)

theorem eval_one_Gt (t : ℕ) : (Gt t).eval 1 = t := by
  simp [Gt, eval_finsetSum]

theorem Pm_mod (r : ℕ) (t : ℕ → ℕ) :
    tau - 1 ∣ Pm r t - (C (cc r t) + X * C (ee r t)) := by
  have hU : X - C 1 ∣ Ut r t - C ((Ut r t).eval 1) := X_sub_C_dvd_sub_C_eval
  have hUV : X - C 1 ∣ (Ut r t + Vt r t) - C ((Ut r t + Vt r t).eval 1) :=
    X_sub_C_dvd_sub_C_eval
  have e1 : (Ut r t).eval 1 = cc r t := by
    simp [Ut, cc, eval_prod, eval_one_Gt]
  have e2 : (Ut r t + Vt r t).eval 1 = ee r t := by
    simp [Ut, Vt, ee, cc, eval_prod, eval_finsetSum, eval_one_Gt]
  rw [e1] at hU
  rw [e2] at hUV
  have hU' := map_dvd (Polynomial.compRingHom tau) hU
  have hUV' := map_dvd (Polynomial.compRingHom tau) hUV
  simp only [Polynomial.coe_compRingHom_apply, sub_comp, X_comp, C_comp, add_comp] at hU' hUV'
  have : Pm r t - (C (cc r t) + X * C (ee r t)) =
      ((Ut r t).comp tau - C (cc r t)) +
        X * ((Ut r t).comp tau + (Vt r t).comp tau - C (ee r t)) := by
    simp only [Pm]; ring
  rw [this]
  exact dvd_add hU' (hUV'.mul_left _)

theorem isCoprime_lin_quad {c e : ℚ} (hK : e ^ 2 - 2 * c ^ 2 ≠ 0) :
    IsCoprime (C c + X * C e) (1 - C 2 * X ^ 2 : ℚ[X]) := by
  refine ⟨C (1 / (e ^ 2 - 2 * c ^ 2)) * (-(C (2 * c) - C (2 * e) * X)),
    C (e ^ 2 / (e ^ 2 - 2 * c ^ 2)), ?_⟩
  have h1 : C (1 / (e ^ 2 - 2 * c ^ 2)) * C (e ^ 2 - 2 * c ^ 2) = (1 : ℚ[X]) := by
    rw [← C_mul, one_div_mul_cancel hK, C_1]
  have h2 : C (e ^ 2 / (e ^ 2 - 2 * c ^ 2)) = C (1 / (e ^ 2 - 2 * c ^ 2)) * C (e ^ 2) := by
    rw [← C_mul]; congr 1; ring
  rw [h2]
  simp only [C_mul, C_sub, C_pow, C_ofNat] at h1 ⊢
  linear_combination h1

theorem cc_ne_zero {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) : cc r t ≠ 0 := by
  rw [cc, Finset.prod_ne_zero_iff]
  intro i hi
  have := ht.1 i (Finset.mem_range.mp hi)
  exact_mod_cast (by omega : t i ≠ 0)

theorem map_tau : tau.map (Int.castRingHom ℚ) = C 2 * X ^ 2 := by
  simp only [tau, Polynomial.map_mul, Polynomial.map_pow, Polynomial.map_X, Polynomial.map_C]
  rfl

/-- `P` and `Q` are coprime over `ℚ`. -/
theorem isCoprime_Pm_Qm {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) :
    IsCoprime ((Pm r t).map (Int.castRingHom ℚ)) ((Qm r t).map (Int.castRingHom ℚ)) := by
  have hQ : (Qm r t).map (Int.castRingHom ℚ) = (1 - C 2 * X ^ 2) *
      ∏ i ∈ Finset.range r, (Gz (t i)).map (Int.castRingHom ℚ) := by
    rw [Qm, Polynomial.map_mul, Ut_comp, Polynomial.map_prod, Polynomial.map_sub,
      Polynomial.map_one, map_tau]
  rw [hQ]
  refine IsCoprime.mul_right ?_ (IsCoprime.prod_right fun i hi => ?_)
  · have hK : ((ee r t : ℚ)) ^ 2 - 2 * (cc r t : ℚ) ^ 2 ≠ 0 := by
      have := sq_ne_two_mul_sq (a := ee r t) (cc_ne_zero ht)
      intro h
      apply this
      exact_mod_cast (sub_eq_zero.mp h)
    refine coprime_of_dvd_sub (isCoprime_lin_quad hK) ?_
    have h := map_dvd (Polynomial.mapRingHom (Int.castRingHom ℚ)) (Pm_mod r t)
    simp only [Polynomial.coe_mapRingHom, Polynomial.map_sub, Polynomial.map_add,
      Polynomial.map_mul, Polynomial.map_X, Polynomial.map_C, map_tau,
      Polynomial.map_one] at h
    have h' := neg_dvd.mpr h
    rw [neg_sub] at h'
    simpa using h'
  · have := (isCoprime_Pm_Gz ht (Finset.mem_range.mp hi)).map
      (Polynomial.mapRingHom (Int.castRingHom ℚ))
    simpa only [Polynomial.coe_mapRingHom] using this

theorem eval_zero_Gt {t : ℕ} (ht : 1 ≤ t) : (Gt t).eval 0 = 1 := by
  obtain ⟨s, rfl⟩ : ∃ s, t = s + 1 := ⟨t - 1, by omega⟩
  simp [Gt, eval_finsetSum, Finset.sum_range_succ']

theorem eval_zero_Qm {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) : (Qm r t).eval 0 = 1 := by
  have h0 : tau.eval 0 = 0 := by simp [tau]
  rw [Qm, eval_mul, eval_comp, h0, Ut, eval_prod, Finset.prod_eq_one]
  · simp [h0]
  · intro i hi
    exact eval_zero_Gt (by have := ht.1 i (Finset.mem_range.mp hi); omega)

/-- Coprimality over `ℚ` and `Q(0) = 1` make the integer pair relatively prime. -/
theorem isRelPrime_of {P Q : ℤ[X]}
    (h : IsCoprime (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ)))
    (h0 : Q.eval 0 = 1) : IsRelPrime P Q := by
  intro d hP hQ
  have hu := h.isUnit_of_dvd' (map_dvd (Polynomial.mapRingHom _) hP)
    (map_dvd (Polynomial.mapRingHom _) hQ)
  have hdeg : d.natDegree = 0 := by
    have := natDegree_eq_zero_of_isUnit hu
    rwa [Polynomial.coe_mapRingHom,
      natDegree_map_eq_of_injective (RingHom.injective_int _)] at this
  rw [eq_C_of_natDegree_eq_zero hdeg] at hQ ⊢
  rw [Polynomial.C_dvd_iff_dvd_coeff] at hQ
  have := hQ 0
  rw [coeff_zero_eq_eval_zero Q, h0] at this
  exact Polynomial.isUnit_C.mpr (isUnit_of_dvd_one this)

/-! The series of `P/Q` and its binary coefficients -/

/-- `T = 2 z^2` as a power series. -/
def tauS : PowerSeries ℤ := PowerSeries.C 2 * PowerSeries.X ^ 2

/-- `T^(t-1) / (1 - T^t)`: the coefficient `2^j` at `z^(2j)` when `t ∣ j + 1`. -/
def Sser (t : ℕ) : PowerSeries ℤ :=
  PowerSeries.mk fun n => if n % 2 = 0 ∧ t ∣ n / 2 + 1 then 2 ^ (n / 2) else 0

theorem tauS_pow (k : ℕ) : tauS ^ k = PowerSeries.C (2 ^ k) * PowerSeries.X ^ (2 * k) := by
  rw [tauS, mul_pow, ← map_pow, pow_mul]

theorem Sser_rel {t : ℕ} (ht : 1 ≤ t) : (1 - tauS ^ t) * Sser t = tauS ^ (t - 1) := by
  ext n
  rw [sub_mul, one_mul, map_sub, tauS_pow, tauS_pow, mul_assoc, PowerSeries.coeff_C_mul,
    PowerSeries.coeff_X_pow_mul', PowerSeries.coeff_C_mul_X_pow, Sser, PowerSeries.coeff_mk]
  rcases Nat.even_or_odd' n with ⟨j, rfl | rfl⟩
  · have e1 : 2 * j % 2 = 0 := by omega
    have e2 : 2 * j / 2 = j := by omega
    simp only [e1, e2, true_and, PowerSeries.coeff_mk]
    by_cases hj : 2 * t ≤ 2 * j
    · have e3 : (2 * j - 2 * t) % 2 = 0 := by omega
      have e4 : (2 * j - 2 * t) / 2 = j - t := by omega
      rw [ite_eq_left hj, e3, e4]
      have hd : t ∣ j + 1 ↔ t ∣ j - t + 1 := by
        have : j + 1 = (j - t + 1) + t := by omega
        rw [this, Nat.dvd_add_self_right]
      have hne : ¬ 2 * j = 2 * (t - 1) := by omega
      rw [ite_eq_right hne]
      by_cases h : t ∣ j - t + 1
      · rw [ite_eq_left (hd.mpr h), ite_eq_left ⟨rfl, h⟩, ← pow_add]
        have : t + (j - t) = j := by omega
        rw [this, sub_self]
      · rw [ite_eq_right (fun h' => h (hd.mp h')), ite_eq_right (fun h' => h h'.2)]
        simp
    · rw [ite_eq_right hj, mul_zero, sub_zero]
      have hd : t ∣ j + 1 ↔ 2 * j = 2 * (t - 1) := by
        constructor
        · intro h
          have := Nat.le_of_dvd (by omega) h
          omega
        · intro h
          have : j + 1 = t := by omega
          rw [this]
      by_cases h : t ∣ j + 1
      · rw [ite_eq_left h, ite_eq_left (hd.mp h)]
        congr 1
        omega
      · rw [ite_eq_right h, ite_eq_right (fun h' => h (hd.mpr h'))]
  · have e1 : (2 * j + 1) % 2 = 1 := by omega
    have hne : ¬ 2 * j + 1 = 2 * (t - 1) := by omega
    rw [ite_eq_right hne, ite_eq_right (by omega)]
    by_cases hj : 2 * t ≤ 2 * j + 1
    · rw [ite_eq_left hj, PowerSeries.coeff_mk, ite_eq_right (by omega)]
      simp
    · rw [ite_eq_right hj]
      simp

/-- The series `F = (1 + z) / (1 - T) + z ∑_i T^(t_i - 1) / (1 - T^(t_i))`. -/
def Fser (r : ℕ) (t : ℕ → ℕ) : PowerSeries ℤ :=
  (1 + PowerSeries.X) * Sser 1 + PowerSeries.X * ∑ a ∈ Finset.range r, Sser (t a)

theorem coe_tau : ((tau : ℤ[X]) : PowerSeries ℤ) = tauS := by
  rw [tau, Polynomial.coe_mul, Polynomial.coe_C, Polynomial.coe_pow, Polynomial.coe_X, tauS]

theorem coe_prod {ι : Type*} (s : Finset ι) (f : ι → ℤ[X]) :
    ((∏ i ∈ s, f i : ℤ[X]) : PowerSeries ℤ) = ∏ i ∈ s, (f i : PowerSeries ℤ) :=
  map_prod (Polynomial.coeToPowerSeries.ringHom (R := ℤ)) f s

theorem coe_sum {ι : Type*} (s : Finset ι) (f : ι → ℤ[X]) :
    ((∑ i ∈ s, f i : ℤ[X]) : PowerSeries ℤ) = ∑ i ∈ s, (f i : PowerSeries ℤ) :=
  map_sum (Polynomial.coeToPowerSeries.ringHom (R := ℤ)) f s

theorem coe_Gz (t : ℕ) : ((Gz t : ℤ[X]) : PowerSeries ℤ) = ∑ k ∈ Finset.range t, tauS ^ k := by
  rw [Gz_eq, coe_sum]
  simp [coe_tau]

/-- `Q F = P` as power series. -/
theorem Qm_mul_Fser {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) :
    ((Qm r t : ℤ[X]) : PowerSeries ℤ) * Fser r t = (Pm r t : PowerSeries ℤ) := by
  set g : ℕ → PowerSeries ℤ := fun a => ∑ k ∈ Finset.range (t a), tauS ^ k
  have hQ : ((Qm r t : ℤ[X]) : PowerSeries ℤ) = (1 - tauS) * ∏ a ∈ Finset.range r, g a := by
    rw [Qm, Ut_comp, Polynomial.coe_mul, coe_prod]
    simp [coe_tau, coe_Gz, g]
  have hP : ((Pm r t : ℤ[X]) : PowerSeries ℤ) = (1 + PowerSeries.X) * ∏ a ∈ Finset.range r, g a +
      PowerSeries.X * ∑ a ∈ Finset.range r,
        tauS ^ (t a - 1) * ∏ j ∈ (Finset.range r).erase a, g j := by
    rw [Pm, Ut_comp, Vt_comp, Polynomial.coe_add, Polynomial.coe_mul, Polynomial.coe_mul,
      coe_prod, coe_sum]
    simp [coe_tau, coe_Gz, g, coe_prod]
  have h1 : (1 - tauS) * Sser 1 = 1 := by
    have := Sser_rel (t := 1) le_rfl
    simpa using this
  have key : ∀ a ∈ Finset.range r, (1 - tauS) * (∏ i ∈ Finset.range r, g i) * Sser (t a) =
      tauS ^ (t a - 1) * ∏ j ∈ (Finset.range r).erase a, g j := by
    intro a ha
    rw [← Finset.mul_prod_erase _ _ ha]
    have hg : (1 - tauS) * g a = 1 - tauS ^ (t a) := mul_neg_geom_sum _ _
    have := Sser_rel (t := t a) (by have := ht.1 a (Finset.mem_range.mp ha); omega)
    calc (1 - tauS) * (g a * ∏ j ∈ (Finset.range r).erase a, g j) * Sser (t a)
        = ((1 - tauS) * g a) * Sser (t a) * ∏ j ∈ (Finset.range r).erase a, g j := by ring
      _ = _ := by rw [hg, this]
  rw [hQ, hP, Fser]
  calc (1 - tauS) * (∏ a ∈ Finset.range r, g a) *
      ((1 + PowerSeries.X) * Sser 1 + PowerSeries.X * ∑ a ∈ Finset.range r, Sser (t a))
      = (1 + PowerSeries.X) * (∏ a ∈ Finset.range r, g a) * ((1 - tauS) * Sser 1) +
        PowerSeries.X * ((1 - tauS) * (∏ i ∈ Finset.range r, g i) *
          ∑ a ∈ Finset.range r, Sser (t a)) := by ring
    _ = _ := by rw [Finset.mul_sum, h1, Finset.sum_congr rfl key]; ring

/-- The coefficients `f_(2j) = 2^j` and `f_(2j+1) = 2^j (1 + e_j)`, where `e_j` counts
the periods dividing `j + 1`. -/
def fval (r : ℕ) (t : ℕ → ℕ) (n : ℕ) : ℕ :=
  if n % 2 = 0 then 2 ^ (n / 2)
  else 2 ^ (n / 2) * (1 + ((Finset.range r).filter fun a => t a ∣ n / 2 + 1).card)

theorem coeff_Sser (t n : ℕ) : PowerSeries.coeff n (Sser t) =
    if n % 2 = 0 ∧ t ∣ n / 2 + 1 then 2 ^ (n / 2) else 0 := by
  rw [Sser, PowerSeries.coeff_mk]

theorem coeff_Fser (r : ℕ) (t : ℕ → ℕ) (n : ℕ) :
    PowerSeries.coeff n (Fser r t) = fval r t n := by
  rcases n with _ | m
  · rw [Fser, PowerSeries.coeff_zero_eq_constantCoeff_apply]
    simp only [map_add, map_mul, map_one, PowerSeries.constantCoeff_X, zero_mul, add_zero]
    rw [← PowerSeries.coeff_zero_eq_constantCoeff_apply, coeff_Sser]
    simp [fval]
  rw [Fser, map_add, add_mul, one_mul, map_add, PowerSeries.coeff_succ_X_mul,
    PowerSeries.coeff_succ_X_mul, map_sum]
  simp only [coeff_Sser, Nat.one_dvd, and_true]
  rcases Nat.even_or_odd' m with ⟨j, rfl | rfl⟩
  · have e1 : 2 * j % 2 = 0 := by omega
    have e2 : 2 * j / 2 = j := by omega
    have e3 : (2 * j + 1) % 2 = 1 := by omega
    have e4 : (2 * j + 1) / 2 = j := by omega
    simp only [e1, e2, e3, e4, fval, true_and, one_ne_zero, ite_false]
    rw [Finset.sum_ite, Finset.sum_const_zero, add_zero, Finset.sum_const, nsmul_eq_mul]
    push_cast
    ring
  · have e1 : (2 * j + 1) % 2 = 1 := by omega
    have e3 : (2 * j + 1 + 1) % 2 = 0 := by omega
    have e4 : (2 * j + 1 + 1) / 2 = j + 1 := by omega
    simp [e1, e3, e4, fval]

/-- Full contact from the series identity and agreeing coefficients. -/
theorem contact_of_series {Q P H : ℤ[X]} {F : PowerSeries ℤ} {M : ℕ}
    (hQF : (Q : PowerSeries ℤ) * F = P) (hH : ∀ i < M, H.coeff i = PowerSeries.coeff i F) :
    X ^ M ∣ Q * H - P := by
  rw [X_pow_dvd_iff]
  intro d hd
  rw [coeff_sub, coeff_mul, ← Polynomial.coeff_coe P, ← hQF, PowerSeries.coeff_mul, sub_eq_zero]
  refine Finset.sum_congr rfl fun x hx => ?_
  have := Finset.HasAntidiagonal.mem_antidiagonal.mp hx
  rw [hH x.2 (by omega), Polynomial.coeff_coe]

/-! Degrees and the early coefficients of `Q` -/

/-- `∑_i (t_i - 1)`, half the degree of `U(T)` in `z`. -/
def degSum (r : ℕ) (t : ℕ → ℕ) : ℕ := ∑ i ∈ Finset.range r, (t i - 1)

theorem X_sub_one_ne_zero : (X - 1 : ℤ[X]) ≠ 0 := by
  simpa using X_sub_C_ne_zero (1 : ℤ)

theorem natDegree_Gt {t : ℕ} (ht : 1 ≤ t) : (Gt t).natDegree = t - 1 := by
  have hne : (X ^ t - 1 : ℤ[X]) ≠ 0 := by
    simpa using X_pow_sub_C_ne_zero (R := ℤ) (n := t) (by omega) 1
  have h1 : Gt t ≠ 0 := by
    intro h
    apply hne
    rw [← Gt_mul, h, zero_mul]
  have := congrArg natDegree (Gt_mul t)
  rw [natDegree_mul h1 X_sub_one_ne_zero, show (X ^ t - 1 : ℤ[X]) = X ^ t - C 1 by simp,
    natDegree_X_pow_sub_C, show (X - 1 : ℤ[X]) = X - C 1 by simp, natDegree_X_sub_C] at this
  omega

theorem natDegree_tau : tau.natDegree = 2 := by
  rw [tau, natDegree_C_mul_X_pow 2 _ (by norm_num)]

theorem natDegree_Gz {t : ℕ} (ht : 1 ≤ t) : (Gz t).natDegree = 2 * (t - 1) := by
  rw [Gz, natDegree_comp, natDegree_Gt ht, natDegree_tau, mul_comm]

theorem Gz_ne_zero {t : ℕ} (ht : 1 ≤ t) : Gz t ≠ 0 := by
  intro h
  have := congrArg (eval 0) h
  rw [Gz, eval_comp, show tau.eval 0 = 0 by simp [tau], eval_zero_Gt ht] at this
  simp at this

theorem natDegree_Uz {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) :
    ((Ut r t).comp tau).natDegree = 2 * degSum r t := by
  rw [Ut_comp, natDegree_prod _ _ fun i hi => Gz_ne_zero (by
    have := ht.1 i (Finset.mem_range.mp hi); omega), degSum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i hi => natDegree_Gz (by
    have := ht.1 i (Finset.mem_range.mp hi); omega)

theorem one_sub_tau_ne : (1 - tau) ≠ 0 := by
  intro h
  have := congrArg (eval 0) h
  simp [tau] at this

theorem natDegree_one_sub_tau : (1 - tau).natDegree = 2 := by
  rw [sub_eq_neg_add, natDegree_add_eq_left_of_natDegree_lt] <;>
    simp [natDegree_tau]

theorem natDegree_Qm {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) :
    (Qm r t).natDegree = 2 * degSum r t + 2 := by
  have hU : (Ut r t).comp tau ≠ 0 := by
    rw [Ut_comp, Finset.prod_ne_zero_iff]
    exact fun i hi => Gz_ne_zero (by have := ht.1 i (Finset.mem_range.mp hi); omega)
  rw [Qm, natDegree_mul one_sub_tau_ne hU, natDegree_one_sub_tau, natDegree_Uz ht]
  ring

theorem natDegree_Vz_le {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) :
    ((Vt r t).comp tau).natDegree ≤ 2 * degSum r t := by
  rw [Vt_comp]
  refine natDegree_sum_le_of_forall_le _ _ fun i hi => ?_
  have hir := Finset.mem_range.mp hi
  refine (natDegree_mul_le).trans ?_
  have h1 : (tau ^ (t i - 1)).natDegree ≤ 2 * (t i - 1) := by
    refine natDegree_pow_le.trans ?_
    rw [natDegree_tau, mul_comm]
  have h2 : (∏ j ∈ (Finset.range r).erase i, Gz (t j)).natDegree ≤
      ∑ j ∈ (Finset.range r).erase i, 2 * (t j - 1) := by
    refine (natDegree_prod_le _ _).trans (Finset.sum_le_sum fun j hj => ?_)
    rw [natDegree_Gz (by have := ht.1 j (Finset.mem_range.mp (Finset.mem_of_mem_erase hj)); omega)]
  have h3 : 2 * (t i - 1) + ∑ j ∈ (Finset.range r).erase i, 2 * (t j - 1) = 2 * degSum r t := by
    rw [Finset.add_sum_erase _ (fun j => 2 * (t j - 1)) hi, degSum, Finset.mul_sum]
  omega

theorem natDegree_Pm_le {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) :
    (Pm r t).natDegree ≤ 2 * degSum r t + 1 := by
  rw [Pm]
  refine natDegree_add_le_of_degree_le ?_ ?_
  · refine natDegree_mul_le.trans ?_
    rw [natDegree_Uz ht]
    have : (1 + X : ℤ[X]).natDegree ≤ 1 := by
      refine natDegree_add_le_of_degree_le ?_ ?_ <;> simp
    omega
  · refine natDegree_mul_le.trans ?_
    have := natDegree_Vz_le ht
    simp only [natDegree_X]
    omega

theorem Gz_two (s : ℕ) : Gz (s + 2) = 1 + tau + tau ^ 2 * ∑ k ∈ Finset.range s, tau ^ k := by
  rw [Gz_succ, Finset.sum_range_succ']
  simp only [pow_zero, pow_succ, Finset.mul_sum]
  ring_nf
  rw [Finset.mul_sum]
  congr 1
  refine Finset.sum_congr rfl fun k _ => by ring

theorem prod_Gz_expand (r : ℕ) (t : ℕ → ℕ) (ht : ∀ i < r, 2 ≤ t i) :
    ∃ E : ℤ[X], ∏ i ∈ Finset.range r, Gz (t i) = 1 + C (r : ℤ) * tau + tau ^ 2 * E := by
  induction r with
  | zero => exact ⟨0, by simp⟩
  | succ r ih =>
    obtain ⟨E, hE⟩ := ih fun i hi => ht i (by omega)
    obtain ⟨s, hs⟩ : ∃ s, t r = s + 2 := ⟨t r - 2, by have := ht r (by omega); omega⟩
    refine ⟨E + (∑ k ∈ Finset.range s, tau ^ k) + C (r : ℤ) * (1 + tau * ∑ k ∈ Finset.range s,
      tau ^ k) + E * (1 + tau + tau ^ 2 * ∑ k ∈ Finset.range s, tau ^ k) -
      E, ?_⟩
    rw [Finset.prod_range_succ, hE, hs, Gz_two]
    push_cast
    simp only [C_add, C_1]
    ring

theorem Qm_expand {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) :
    ∃ E : ℤ[X], Qm r t = 1 + C ((r : ℤ) - 1) * tau + tau ^ 2 * E := by
  obtain ⟨E, hE⟩ := prod_Gz_expand r t ht.1
  refine ⟨E - C (r : ℤ) - tau * E, ?_⟩
  rw [Qm, Ut_comp, hE]
  simp only [C_sub, C_1]
  ring

theorem coeff_two_Qm {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) :
    (Qm r t).coeff 2 = 2 * ((r : ℤ) - 1) := by
  obtain ⟨E, hE⟩ := Qm_expand ht
  have h4 : tau ^ 2 = C 4 * X ^ 4 := by
    rw [tau, mul_pow, ← C_pow, ← pow_mul]; norm_num
  have h2 : C ((r : ℤ) - 1) * tau = C (((r : ℤ) - 1) * 2) * X ^ 2 := by
    rw [tau, C_mul]; ring
  rw [hE, h4, h2, coeff_add, coeff_add, coeff_one, coeff_C_mul_X_pow, mul_assoc, coeff_C_mul,
    coeff_X_pow_mul']
  simp
  ring

theorem coeff_zero_Qm {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) : (Qm r t).coeff 0 = 1 := by
  rw [coeff_zero_eq_eval_zero, eval_zero_Qm ht]

/-! Evaluations: stable poles and the bounded comparison -/

/-- `G_t(y) = 1 + y + ... + y^(t-1)` in a commutative ring. -/
def gA {A : Type*} [CommRing A] (y : A) (t : ℕ) : A := ∑ k ∈ Finset.range t, y ^ k

section
variable {A : Type*} [CommRing A] [Algebra ℤ A]

theorem aeval_tau (x : A) : aeval x tau = 2 * x ^ 2 := by
  rw [tau, map_mul, aeval_C, map_pow, aeval_X, map_ofNat]

theorem aeval_Gz (x : A) (t : ℕ) : aeval x (Gz t) = gA (2 * x ^ 2) t := by
  simp [Gz_eq, gA, aeval_tau]

theorem aeval_Uz (x : A) (r : ℕ) (t : ℕ → ℕ) :
    aeval x ((Ut r t).comp tau) = ∏ i ∈ Finset.range r, gA (2 * x ^ 2) (t i) := by
  simp [Ut_comp, aeval_Gz]

theorem aeval_Vz (x : A) (r : ℕ) (t : ℕ → ℕ) :
    aeval x ((Vt r t).comp tau) = ∑ i ∈ Finset.range r, (2 * x ^ 2) ^ (t i - 1) *
      ∏ j ∈ (Finset.range r).erase i, gA (2 * x ^ 2) (t j) := by
  simp [Vt_comp, aeval_Gz, aeval_tau]

theorem aeval_Qm (x : A) (r : ℕ) (t : ℕ → ℕ) :
    aeval x (Qm r t) = (1 - 2 * x ^ 2) * ∏ i ∈ Finset.range r, gA (2 * x ^ 2) (t i) := by
  rw [Qm, map_mul, aeval_Uz, map_sub, map_one, aeval_tau]

theorem aeval_Pm (x : A) (r : ℕ) (t : ℕ → ℕ) :
    aeval x (Pm r t) = (1 + x) * ∏ i ∈ Finset.range r, gA (2 * x ^ 2) (t i) +
      x * ∑ i ∈ Finset.range r, (2 * x ^ 2) ^ (t i - 1) *
        ∏ j ∈ (Finset.range r).erase i, gA (2 * x ^ 2) (t j) := by
  rw [Pm, map_add, map_mul, map_mul, aeval_Uz, aeval_Vz, map_add, map_one, aeval_X]

end

/-- Every complex root of `Q` has modulus `1/sqrt 2`. -/
theorem root_norm {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) {z : ℂ} (hz : aeval z (Qm r t) = 0) :
    ‖z⁻¹‖ = Real.sqrt 2 := by
  rw [aeval_Qm] at hz
  have hy : ‖(2 * z ^ 2 : ℂ)‖ = 1 := by
    rcases mul_eq_zero.mp hz with h | h
    · rw [← sub_eq_zero.mp h, norm_one]
    · obtain ⟨i, hi, hg⟩ := Finset.prod_eq_zero_iff.mp h
      have h1 := mul_neg_geom_sum (2 * z ^ 2) (t i)
      rw [← gA, hg, mul_zero] at h1
      have h2 : (2 * z ^ 2) ^ (t i) = 1 := by linear_combination h1
      have h3 := congrArg norm h2
      rw [norm_pow, norm_one] at h3
      exact (pow_eq_one_iff_of_nonneg (norm_nonneg _)
        (by have := ht.1 i (Finset.mem_range.mp hi); omega)).mp h3
  have hn : ‖z‖ ^ 2 = 1 / 2 := by
    rw [norm_mul, norm_pow] at hy
    simp at hy
    linarith
  have hz0 : ‖z‖ ≠ 0 := by intro h; rw [h] at hn; norm_num at hn
  have hsq : ‖z⁻¹‖ ^ 2 = 2 := by
    rw [norm_inv, inv_pow, hn]; norm_num
  rw [← hsq, Real.sqrt_sq (norm_nonneg _)]

theorem one_le_gA {y : ℝ} (hy : 0 ≤ y) {t : ℕ} (ht : 1 ≤ t) : 1 ≤ gA y t := by
  obtain ⟨s, rfl⟩ : ∃ s, t = s + 1 := ⟨t - 1, by omega⟩
  rw [gA, Finset.sum_range_succ']
  simp only [pow_zero]
  have : 0 ≤ ∑ k ∈ Finset.range s, y ^ (k + 1) := Finset.sum_nonneg fun k _ => by positivity
  linarith

theorem gA_nonneg {y : ℝ} (hy : 0 ≤ y) (t : ℕ) : 0 ≤ gA y t :=
  Finset.sum_nonneg fun k _ => by positivity

theorem one_le_prod_gA {y : ℝ} (hy : 0 ≤ y) {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) :
    1 ≤ ∏ i ∈ Finset.range r, gA y (t i) :=
  Finset.one_le_prod₀ fun i hi =>
    one_le_gA hy (by have := ht.1 i (Finset.mem_range.mp hi); omega)

theorem prod_erase_le {y : ℝ} (hy : 0 ≤ y) {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) {i : ℕ}
    (hi : i ∈ Finset.range r) :
    ∏ j ∈ (Finset.range r).erase i, gA y (t j) ≤ ∏ j ∈ Finset.range r, gA y (t j) := by
  rw [← Finset.mul_prod_erase _ _ hi]
  have h1 := one_le_gA hy (t := t i) (by have := ht.1 i (Finset.mem_range.mp hi); omega)
  have h2 : 0 ≤ ∏ j ∈ (Finset.range r).erase i, gA y (t j) :=
    Finset.prod_nonneg fun j _ => gA_nonneg hy _
  nlinarith

/-- `Q(q) > 7/8` on `0 < q < 1/4`. -/
theorem Qm_eval_gt {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) {q : ℝ} (hq0 : 0 < q) (hq : q < 1 / 4) :
    7 / 8 < aeval q (Qm r t) := by
  rw [aeval_Qm]
  have hU := one_le_prod_gA (y := 2 * q ^ 2) (by positivity) ht
  have : 2 * q ^ 2 < 1 / 8 := by nlinarith
  nlinarith

/-- The bounded comparison `1 < P(q)/Q(q) < 2` on `0 < q < 1/4`, when every
`t_i - 1 ≥ r`. -/
theorem PQ_bounds {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) (hr : ∀ i < r, r + 1 ≤ t i)
    {q : ℝ} (hq0 : 0 < q) (hq : q < 1 / 4) :
    1 < aeval q (Pm r t) / aeval q (Qm r t) ∧ aeval q (Pm r t) / aeval q (Qm r t) < 2 := by
  have hQ := Qm_eval_gt ht hq0 hq
  rw [lt_div_iff₀ (by linarith), div_lt_iff₀ (by linarith), one_mul]
  set y : ℝ := 2 * q ^ 2 with hydef
  have hy0 : 0 ≤ y := by positivity
  have hy : y < 1 / 8 := by nlinarith
  set U := ∏ i ∈ Finset.range r, gA y (t i)
  have hU : 1 ≤ U := one_le_prod_gA hy0 ht
  set V := ∑ i ∈ Finset.range r, y ^ (t i - 1) * ∏ j ∈ (Finset.range r).erase i, gA y (t j)
  have hV0 : 0 ≤ V := Finset.sum_nonneg fun i _ =>
    mul_nonneg (by positivity) (Finset.prod_nonneg fun j _ => gA_nonneg hy0 _)
  have hVle : V ≤ r * (1 / 8) ^ r * U := by
    have : V ≤ ∑ i ∈ Finset.range r, (1 / 8 : ℝ) ^ r * U := by
      refine Finset.sum_le_sum fun i hi => ?_
      have hir := Finset.mem_range.mp hi
      have h1 : y ^ (t i - 1) ≤ (1 / 8 : ℝ) ^ r := by
        calc y ^ (t i - 1) ≤ y ^ r := pow_le_pow_of_le_one hy0 (by linarith)
              (by have := hr i hir; omega)
          _ ≤ (1 / 8) ^ r := pow_le_pow_left₀ hy0 hy.le _
      exact mul_le_mul h1 (prod_erase_le hy0 ht hi)
        (Finset.prod_nonneg fun j _ => gA_nonneg hy0 _) (by positivity)
    simpa [mul_assoc] using this
  have hr8 : (r : ℝ) * (1 / 8) ^ r ≤ 1 := by
    have h8 : (r : ℝ) ≤ 8 ^ r := by
      have : r < 8 ^ r := Nat.lt_pow_self (by norm_num)
      exact_mod_cast this.le
    rw [one_div_pow, mul_one_div, div_le_one (by positivity)]
    exact h8
  rw [aeval_Pm, aeval_Qm]
  constructor
  · nlinarith
  · nlinarith

/-! Weighted coefficient sums: the width norm `N(Q)` and the heights -/

/-- `∑_j |f_j| x^j`. -/
def wsum (x : ℝ) (f : ℤ[X]) : ℝ :=
  ∑ j ∈ Finset.range (f.natDegree + 1), |(f.coeff j : ℝ)| * x ^ j

theorem wsum_eq {x : ℝ} {f : ℤ[X]} {K : ℕ} (hK : f.natDegree + 1 ≤ K) :
    wsum x f = ∑ j ∈ Finset.range K, |(f.coeff j : ℝ)| * x ^ j := by
  refine Finset.sum_subset (Finset.range_subset_range.mpr hK) fun j _ hj => ?_
  rw [coeff_eq_zero_of_natDegree_lt (by simp at hj; omega)]
  simp

theorem wsum_add_le {x : ℝ} (hx : 0 ≤ x) (f g : ℤ[X]) :
    wsum x (f + g) ≤ wsum x f + wsum x g := by
  set K := max f.natDegree g.natDegree + 1
  rw [wsum_eq (K := K) (by have := natDegree_add_le f g; omega), wsum_eq (K := K) (by omega),
    wsum_eq (K := K) (by omega), ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun j _ => ?_
  rw [coeff_add, Int.cast_add, ← add_mul]
  exact mul_le_mul_of_nonneg_right (abs_add_le _ _) (by positivity)

theorem wsum_neg (x : ℝ) (f : ℤ[X]) : wsum x (-f) = wsum x f := by
  simp [wsum, natDegree_neg]

theorem wsum_sub_le {x : ℝ} (hx : 0 ≤ x) (f g : ℤ[X]) :
    wsum x (f - g) ≤ wsum x f + wsum x g := by
  rw [sub_eq_add_neg, ← wsum_neg x g]
  exact wsum_add_le hx _ _

/-- Nonnegative coefficients. -/
def NN (f : ℤ[X]) : Prop := ∀ j, 0 ≤ f.coeff j

theorem wsum_of_NN {f : ℤ[X]} (hf : NN f) (x : ℝ) : wsum x f = aeval x f := by
  rw [aeval_eq_sum_range, wsum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [zsmul_eq_mul, abs_of_nonneg (by exact_mod_cast hf j)]

theorem coeff_le_wsum {x : ℝ} (hx : 0 ≤ x) (f : ℤ[X]) (k : ℕ) :
    |(f.coeff k : ℝ)| * x ^ k ≤ wsum x f := by
  by_cases hk : k ≤ f.natDegree
  · exact Finset.single_le_sum (f := fun j => |(f.coeff j : ℝ)| * x ^ j)
      (fun j _ => by positivity) (Finset.mem_range.mpr (by omega))
  · rw [coeff_eq_zero_of_natDegree_lt (by omega)]
    simp only [Int.cast_zero, abs_zero, zero_mul]
    exact Finset.sum_nonneg fun j _ => by positivity

theorem NN_mul {f g : ℤ[X]} (hf : NN f) (hg : NN g) : NN (f * g) := fun j => by
  rw [coeff_mul]
  exact Finset.sum_nonneg fun x _ => mul_nonneg (hf _) (hg _)

theorem NN_add {f g : ℤ[X]} (hf : NN f) (hg : NN g) : NN (f + g) := fun j => by
  rw [coeff_add]; exact add_nonneg (hf j) (hg j)

theorem NN_one : NN (1 : ℤ[X]) := fun j => by
  rw [coeff_one]; split_ifs <;> norm_num

theorem NN_X : NN (X : ℤ[X]) := fun j => by
  rw [coeff_X]; split_ifs <;> norm_num

theorem NN_tau : NN tau := fun j => by
  rw [tau, coeff_C_mul, coeff_X_pow]; split_ifs <;> norm_num

theorem NN_pow {f : ℤ[X]} (hf : NN f) (k : ℕ) : NN (f ^ k) := by
  induction k with
  | zero => simpa using NN_one
  | succ k ih => rw [pow_succ]; exact NN_mul ih hf

theorem NN_prod {s : Finset ℕ} {f : ℕ → ℤ[X]} (hf : ∀ i ∈ s, NN (f i)) : NN (∏ i ∈ s, f i) :=
  Finset.prod_induction _ NN (fun _ _ => NN_mul) NN_one hf

theorem NN_sum {s : Finset ℕ} {f : ℕ → ℤ[X]} (hf : ∀ i ∈ s, NN (f i)) : NN (∑ i ∈ s, f i) :=
  fun j => by
    rw [finsetSum_coeff]
    exact Finset.sum_nonneg fun i hi => hf i hi j

theorem NN_Gz (t : ℕ) : NN (Gz t) := by
  rw [Gz_eq]; exact NN_sum fun k _ => NN_pow NN_tau k

theorem NN_Uz (r : ℕ) (t : ℕ → ℕ) : NN ((Ut r t).comp tau) := by
  rw [Ut_comp]; exact NN_prod fun i _ => NN_Gz _

theorem NN_Vz (r : ℕ) (t : ℕ → ℕ) : NN ((Vt r t).comp tau) := by
  rw [Vt_comp]
  exact NN_sum fun i _ => NN_mul (NN_pow NN_tau _) (NN_prod fun j _ => NN_Gz _)

theorem NN_Pm (r : ℕ) (t : ℕ → ℕ) : NN (Pm r t) :=
  NN_add (NN_mul (NN_add NN_one NN_X) (NN_Uz r t)) (NN_mul NN_X (NN_Vz r t))

theorem Qm_eq_sub (r : ℕ) (t : ℕ → ℕ) :
    Qm r t = (Ut r t).comp tau - tau * (Ut r t).comp tau := by
  rw [Qm]; ring

/-- `wsum x Q ≤ (1 + 2x^2) U(x)`. -/
theorem wsum_Qm_le {x : ℝ} (hx : 0 ≤ x) (r : ℕ) (t : ℕ → ℕ) :
    wsum x (Qm r t) ≤ (1 + 2 * x ^ 2) * ∏ i ∈ Finset.range r, gA (2 * x ^ 2) (t i) := by
  rw [Qm_eq_sub]
  refine (wsum_sub_le hx _ _).trans (le_of_eq ?_)
  rw [wsum_of_NN (NN_Uz r t), wsum_of_NN (NN_mul NN_tau (NN_Uz r t)), map_mul, aeval_tau,
    aeval_Uz]
  ring

theorem gA_half_le (t : ℕ) : gA (1 / 2 : ℝ) t ≤ 2 := by
  have h := mul_neg_geom_sum (1 / 2 : ℝ) t
  rw [← gA] at h
  have : 0 ≤ (1 / 2 : ℝ) ^ t := by positivity
  linarith

theorem gA_two_le (t : ℕ) : gA (2 : ℝ) t ≤ 2 ^ t := by
  have h := geom_sum_mul (2 : ℝ) t
  rw [← gA] at h
  linarith

theorem normN_eq (Q : ℤ[X]) : normN Q = wsum (1 / 2) Q := by
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [one_div_pow, div_eq_mul_one_div]

/-- The width norm `N(Q) ≤ (3/2) 2^r`. -/
theorem normN_Qm_le {r : ℕ} {t : ℕ → ℕ} : normN (Qm r t) ≤ 3 / 2 * 2 ^ r := by
  rw [normN_eq]
  refine (wsum_Qm_le (by norm_num) r t).trans ?_
  have hp : ∏ i ∈ Finset.range r, gA (2 * (1 / 2 : ℝ) ^ 2) (t i) ≤ 2 ^ r := by
    have : (2 * (1 / 2 : ℝ) ^ 2) = 1 / 2 := by norm_num
    rw [this]
    calc ∏ i ∈ Finset.range r, gA (1 / 2 : ℝ) (t i) ≤ ∏ i ∈ Finset.range r, (2 : ℝ) :=
          Finset.prod_le_prod₀ (fun i _ => gA_nonneg (by norm_num) _) fun i _ => gA_half_le _
      _ = 2 ^ r := by simp
  have : (1 + 2 * (1 / 2 : ℝ) ^ 2) = 3 / 2 := by norm_num
  rw [this]
  linarith

theorem normN_pos (Q : ℤ[X]) (h0 : Q.coeff 0 = 1) : 0 < normN Q := by
  have := coeff_le_wsum (x := 1 / 2) (by norm_num) Q 0
  rw [h0, ← normN_eq] at this
  simp at this
  linarith

/-- The weighted width bound `Q(q) / N(Q) > 7 / (12 * 2^r)`. -/
theorem width_bound {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) {q : ℝ} (hq0 : 0 < q)
    (hq : q < 1 / 4) : 7 / (12 * 2 ^ r) < aeval q (Qm r t) / normN (Qm r t) := by
  have hQ := Qm_eval_gt ht hq0 hq
  have hN := normN_Qm_le (r := r) (t := t)
  have hN0 := normN_pos (Qm r t) (coeff_zero_Qm ht)
  rw [lt_div_iff₀ hN0]
  have h2 : (0 : ℝ) < 2 ^ r := by positivity
  calc 7 / (12 * 2 ^ r) * normN (Qm r t) ≤ 7 / (12 * 2 ^ r) * (3 / 2 * 2 ^ r) :=
        mul_le_mul_of_nonneg_left hN (by positivity)
    _ = 7 / 8 := by field_simp; ring
    _ < _ := hQ

/-- `S = ∑_i t_i`. -/
def tsum (r : ℕ) (t : ℕ → ℕ) : ℕ := ∑ i ∈ Finset.range r, t i

theorem prod_gA_two_le (t : ℕ → ℕ) (s : Finset ℕ) :
    ∏ i ∈ s, gA (2 : ℝ) (t i) ≤ ∏ i ∈ s, (2 : ℝ) ^ (t i) :=
  Finset.prod_le_prod₀ (fun i _ => gA_nonneg (by norm_num) _) fun i _ => gA_two_le _

/-- Every coefficient of `P` and `Q` is at most `(r + 2) 2^S` in absolute value. -/
theorem height_le {r : ℕ} {t : ℕ → ℕ} (hr : 1 ≤ r) (k : ℕ) :
    |((Pm r t).coeff k : ℝ)| ≤ (r + 2) * 2 ^ tsum r t ∧
      |((Qm r t).coeff k : ℝ)| ≤ (r + 2) * 2 ^ tsum r t := by
  have hS : ∏ i ∈ Finset.range r, (2 : ℝ) ^ (t i) = 2 ^ tsum r t := by
    rw [Finset.prod_pow_eq_pow_sum, tsum]
  have hU := prod_gA_two_le t (Finset.range r)
  rw [hS] at hU
  have h22 : (2 * (1 : ℝ) ^ 2) = 2 := by norm_num
  constructor
  · have h := coeff_le_wsum (x := 1) (by norm_num) (Pm r t) k
    rw [one_pow, mul_one, wsum_of_NN (NN_Pm r t), aeval_Pm, h22] at h
    refine h.trans ?_
    have hV : ∑ i ∈ Finset.range r, (2 : ℝ) ^ (t i - 1) *
        ∏ j ∈ (Finset.range r).erase i, gA 2 (t j) ≤ r * 2 ^ tsum r t := by
      have : ∀ i ∈ Finset.range r, (2 : ℝ) ^ (t i - 1) *
          ∏ j ∈ (Finset.range r).erase i, gA 2 (t j) ≤ 2 ^ tsum r t := by
        intro i hi
        rw [← hS, ← Finset.mul_prod_erase _ _ hi]
        refine mul_le_mul (pow_le_pow_right₀ (by norm_num) (Nat.sub_le _ _))
          (prod_gA_two_le t _) (Finset.prod_nonneg fun j _ => gA_nonneg (by norm_num) _)
          (by positivity)
      refine (Finset.sum_le_sum this).trans (le_of_eq ?_)
      simp
    nlinarith
  · have h := coeff_le_wsum (x := 1) (by norm_num) (Qm r t) k
    rw [one_pow, mul_one] at h
    refine h.trans ((wsum_Qm_le (by norm_num) r t).trans ?_)
    rw [one_pow, mul_one]
    have : (1 : ℝ) ≤ r := by exact_mod_cast hr
    have h0 : (0 : ℝ) ≤ 2 ^ tsum r t := by positivity
    nlinarith

/-! The complete contact lattice -/

/-- Over a field, every contact row of low degree is a polynomial multiple of a
coprime full-contact row. -/
theorem line_of_contact {F : Type*} [Field F] {P Q H A B : F[X]} {M L p : ℕ}
    (hcop : IsCoprime P Q) (hQ0 : Q ≠ 0) (hPdeg : P.natDegree ≤ p) (hQdeg : Q.natDegree = p)
    (hc : X ^ M ∣ Q * H - P) (hA : A.natDegree ≤ L) (hB : B.natDegree ≤ L)
    (hAB : X ^ M ∣ B * H - A) (hpL : p + L < M) :
    ∃ E : F[X], A = E * P ∧ B = E * Q ∧ E.natDegree ≤ L - p := by
  have hD : X ^ M ∣ P * B - Q * A := by
    have : P * B - Q * A = Q * (B * H - A) - B * (Q * H - P) := by ring
    rw [this]
    exact dvd_sub (hAB.mul_left _) (hc.mul_left _)
  have hD0 : P * B - Q * A = 0 := by
    refine eq_zero_of_dvd_of_natDegree_lt hD ?_
    rw [natDegree_X_pow]
    refine (natDegree_sub_le _ _).trans_lt ?_
    have h1 := natDegree_mul_le (p := P) (q := B)
    have h2 := natDegree_mul_le (p := Q) (q := A)
    omega
  obtain ⟨u, v, huv⟩ := hcop
  have hB' : B = (u * A + v * B) * Q := by
    linear_combination u * hD0 - B * huv
  set E := u * A + v * B
  have hA' : A = E * P := by
    have h : Q * (A - E * P) = 0 := by
      have : Q * (A - E * P) = -(P * B - Q * A) + P * (B - E * Q) := by ring
      rw [this, hD0, ← hB', sub_self]
      ring
    rcases mul_eq_zero.mp h with h | h
    · exact absurd h hQ0
    · exact sub_eq_zero.mp h
  refine ⟨E, hA', hB', ?_⟩
  by_cases hE : E = 0
  · rw [hE, natDegree_zero]; exact Nat.zero_le _
  · have := natDegree_mul hE hQ0
    rw [← hB', hQdeg] at this
    omega

theorem isPrimitive_of_coeff_zero {Q : ℤ[X]} (h0 : Q.coeff 0 = 1) : Q.IsPrimitive := by
  intro c hc
  rw [C_dvd_iff_dvd_coeff] at hc
  have := hc 0
  rw [h0] at this
  exact isUnit_of_dvd_one this

theorem map_injective_int (K : Type*) [Field K] [CharZero K] :
    Function.Injective (Polynomial.map (Int.castRingHom K)) :=
  Polynomial.map_injective _ (RingHom.injective_int _)

/-- The integer contact lattice is the line `E (P, Q)` with integral `E`. -/
theorem int_line_of_contact {P Q H A B : ℤ[X]} {M L p : ℕ}
    (hcop : IsCoprime (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ)))
    (h0 : Q.coeff 0 = 1) (hPdeg : P.natDegree ≤ p) (hQdeg : Q.natDegree = p)
    (hc : X ^ M ∣ Q * H - P) (hA : A.natDegree ≤ L) (hB : B.natDegree ≤ L)
    (hAB : X ^ M ∣ B * H - A) (hpL : p + L < M) :
    ∃ E : ℤ[X], A = E * P ∧ B = E * Q ∧ E.natDegree ≤ L - p := by
  set φ := Int.castRingHom ℚ
  have hinj := RingHom.injective_int φ
  have hQ0 : Q ≠ 0 := by intro h; rw [h] at h0; simp at h0
  have hm := fun f : ℤ[X] => natDegree_map_eq_of_injective hinj f
  obtain ⟨E', hA', hB', -⟩ := line_of_contact (F := ℚ) (H := H.map φ) (M := M) (L := L) (p := p)
    hcop (by rwa [Ne, Polynomial.map_eq_zero_iff hinj]) (by rw [hm]; exact hPdeg)
    (by rw [hm]; exact hQdeg)
    (by simpa using map_dvd (Polynomial.mapRingHom φ) hc) (by rw [hm]; exact hA)
    (by rw [hm]; exact hB) (by simpa using map_dvd (Polynomial.mapRingHom φ) hAB) hpL
  have hdvd : Q ∣ B := by
    rw [(isPrimitive_of_coeff_zero h0).dvd_iff_fraction_map_dvd_fraction_map ℚ,
      show algebraMap ℤ ℚ = φ from RingHom.ext_int _ _]
    exact ⟨E', by rw [hB', mul_comm]⟩
  obtain ⟨E, hE⟩ := hdvd
  have hEE : E.map φ = E' := by
    have h1 : Q.map φ * E.map φ = Q.map φ * E' := by
      rw [← Polynomial.map_mul, ← hE, hB', mul_comm]
    exact mul_left_cancel₀ (by rwa [Ne, Polynomial.map_eq_zero_iff hinj]) h1
  refine ⟨E, ?_, by rw [hE, mul_comm], ?_⟩
  · apply map_injective_int ℚ
    rw [Polynomial.map_mul, hEE]
    exact hA'
  · by_cases hE0 : E = 0
    · rw [hE0, natDegree_zero]; exact Nat.zero_le _
    · have := natDegree_mul hQ0 hE0
      rw [← hE, hQdeg] at this
      omega

/-- The real contact space is the line `E (P, Q)` with real `E`. -/
theorem real_line_of_contact {P Q H : ℤ[X]} {A B : ℝ[X]} {M L p : ℕ}
    (hcop : IsCoprime (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ)))
    (h0 : Q.coeff 0 = 1) (hPdeg : P.natDegree ≤ p) (hQdeg : Q.natDegree = p)
    (hc : X ^ M ∣ Q * H - P) (hA : A.natDegree ≤ L) (hB : B.natDegree ≤ L)
    (hAB : X ^ M ∣ B * H.map (Int.castRingHom ℝ) - A) (hpL : p + L < M) :
    ∃ E : ℝ[X], A = E * P.map (Int.castRingHom ℝ) ∧ B = E * Q.map (Int.castRingHom ℝ) ∧
      E.natDegree ≤ L - p := by
  set φ := Int.castRingHom ℝ
  have hinj := RingHom.injective_int φ
  have hQ0 : Q ≠ 0 := by intro h; rw [h] at h0; simp at h0
  have hm := fun f : ℤ[X] => natDegree_map_eq_of_injective hinj f
  have hcomp : (Rat.castHom ℝ).comp (Int.castRingHom ℚ) = φ := RingHom.ext_int _ _
  have hcop' : IsCoprime (P.map φ) (Q.map φ) := by
    have := hcop.map (Polynomial.mapRingHom (Rat.castHom ℝ))
    simpa [Polynomial.map_map, hcomp] using this
  exact line_of_contact (F := ℝ) (H := H.map φ) hcop'
    (by rwa [Ne, Polynomial.map_eq_zero_iff hinj]) (by rw [hm]; exact hPdeg)
    (by rw [hm]; exact hQdeg) (by simpa using map_dvd (Polynomial.mapRingHom φ) hc) hA hB hAB hpL

/-! The parameters at contact `M`: `r = max{j : (j!)^4 ≤ M}`, `W = r!`,
`a = floor(M/(6 r W))`, `t_i = a W + 1 + i W` -/

/-- `r = max{j ≤ M : (j!)^4 ≤ M}`. -/
def rr (M : ℕ) : ℕ := Nat.findGreatest (fun j => (Nat.factorial j) ^ 4 ≤ M) M

/-- `W = r!`. -/
def WW (M : ℕ) : ℕ := Nat.factorial (rr M)

/-- `a = floor(M / (6 r W))`. -/
def aa (M : ℕ) : ℕ := M / (6 * rr M * WW M)

/-- `t_i = a W + 1 + i W`. -/
def tt (M : ℕ) (i : ℕ) : ℕ := aa M * WW M + 1 + i * WW M

theorem rr_spec {M : ℕ} (h : 1 ≤ rr M) : (WW M) ^ 4 ≤ M :=
  Nat.findGreatest_of_ne_zero (P := fun j => (Nat.factorial j) ^ 4 ≤ M) rfl (by omega)

theorem le_rr {M R : ℕ} (h : (Nat.factorial R) ^ 4 ≤ M) : R ≤ rr M := by
  refine Nat.le_findGreatest ?_ h
  calc R ≤ Nat.factorial R := Nat.self_le_factorial R
    _ ≤ (Nat.factorial R) ^ 4 := Nat.le_self_pow (by norm_num) _
    _ ≤ M := h

theorem le_WW (M : ℕ) : rr M ≤ WW M := Nat.self_le_factorial _

theorem WW_pos (M : ℕ) : 0 < WW M := Nat.factorial_pos _

/-- Pairwise coprimality: a prime dividing `t_i` and `t_j` would divide
`(j - i) W`, and every `j - i < r` divides `W = r!`. -/
theorem tt_coprime (M : ℕ) {i j : ℕ} (hij : i < j) (hj : j < rr M) :
    Nat.Coprime (tt M i) (tt M j) := by
  have hW : Nat.Coprime (tt M i) (WW M) := by
    have : tt M i = 1 + (aa M + i) * WW M := by simp only [tt]; ring
    rw [this, Nat.coprime_add_mul_right_left]
    exact Nat.coprime_one_left _
  have hd : (j - i) ∣ WW M := Nat.dvd_factorial (by omega) (by omega)
  have h1 : Nat.Coprime (tt M i) ((j - i) * WW M) :=
    Nat.Coprime.mul_right (hW.coprime_dvd_right hd) hW
  have : tt M j = tt M i + (j - i) * WW M := by
    simp only [tt]
    have : j = i + (j - i) := by omega
    conv_lhs => rw [this]
    ring
  rw [this, Nat.coprime_self_add_right]
  exact h1

theorem one_le_aa {M : ℕ} (hr : 3 ≤ rr M) : 1 ≤ aa M := by
  have hW4 := rr_spec (M := M) (by omega)
  have hrW := le_WW M
  have h6 : Nat.factorial 3 ≤ WW M := Nat.factorial_le hr
  have h6' : 6 ≤ WW M := by simpa [Nat.factorial] using h6
  rw [aa, Nat.one_le_div_iff (by have := WW_pos M; positivity)]
  calc 6 * rr M * WW M ≤ WW M * WW M * WW M * WW M := by
        have : 6 * rr M ≤ WW M * WW M * WW M := by nlinarith
        nlinarith
    _ = WW M ^ 4 := by ring
    _ ≤ M := hW4

theorem periods_tt {M : ℕ} (hr : 3 ≤ rr M) : Periods (rr M) (tt M) := by
  have ha := one_le_aa hr
  have hW := WW_pos M
  refine ⟨fun i _ => ?_, fun i hi j hj hij => ?_⟩
  · simp only [tt]; nlinarith
  · rcases lt_or_gt_of_ne hij with h | h
    · exact tt_coprime M h hj
    · exact (tt_coprime M h hi).symm

theorem tt_ge {M : ℕ} (hr : 3 ≤ rr M) (i : ℕ) : rr M + 1 ≤ tt M i := by
  have ha := one_le_aa hr
  have hrW := le_WW M
  simp only [tt]; nlinarith

theorem degSum_tt (M : ℕ) : degSum (rr M) (tt M) =
    rr M * aa M * WW M + WW M * ∑ i ∈ Finset.range (rr M), i := by
  rw [degSum, Finset.mul_sum]
  have : ∀ i ∈ Finset.range (rr M), tt M i - 1 = aa M * WW M + WW M * i := by
    intro i _
    rw [show tt M i = (aa M * WW M + WW M * i) + 1 by simp only [tt]; ring, Nat.add_sub_cancel]
  rw [Finset.sum_congr rfl this, Finset.sum_add_distrib, Finset.sum_const, Finset.card_range,
    smul_eq_mul]
  ring

theorem sum_range_le_sq (r : ℕ) : ∑ i ∈ Finset.range r, i ≤ r * r := by
  calc ∑ i ∈ Finset.range r, i ≤ ∑ i ∈ Finset.range r, r :=
        Finset.sum_le_sum fun i hi => (Finset.mem_range.mp hi).le
    _ = r * r := by simp

theorem tsum_tt (M : ℕ) : tsum (rr M) (tt M) = degSum (rr M) (tt M) + rr M := by
  rw [tsum, degSum]
  have : ∀ i ∈ Finset.range (rr M), tt M i = (tt M i - 1) + 1 := by
    intro i _; have : 1 ≤ tt M i := by simp only [tt]; omega
    omega
  rw [Finset.sum_congr rfl this, Finset.sum_add_distrib]
  simp

/-! Numerics of the parameters once `r ≥ 10` -/

/-- The joint degree `p = 2 ∑ (t_i - 1) + 2`. -/
def pp (M : ℕ) : ℕ := 2 * degSum (rr M) (tt M) + 2

/-- The numerical facts about the parameters at contact `M` once `r ≥ 10`. -/
structure Num (M : ℕ) : Prop where
  hr : 10 ≤ rr M
  hW4 : WW M ^ 4 ≤ M
  hrW : rr M ≤ WW M
  hW : 3628800 ≤ WW M
  ha1 : aa M * (6 * rr M * WW M) ≤ M
  ha2 : M < aa M * (6 * rr M * WW M) + 6 * rr M * WW M
  hp : pp M = 2 * (rr M * aa M * WW M + WW M * ∑ i ∈ Finset.range (rr M), i) + 2
  hs : ∑ i ∈ Finset.range (rr M), i ≤ rr M * rr M

theorem num_of {M : ℕ} (hr : 10 ≤ rr M) : Num M where
  hr := hr
  hW4 := rr_spec (by omega)
  hrW := le_WW M
  hW := by
    have := Nat.factorial_le hr
    simpa [Nat.factorial, WW] using this
  ha1 := Nat.div_mul_le_self M _
  ha2 := Nat.lt_div_mul_add (by have := WW_pos M; positivity)
  hp := by rw [pp, degSum_tt]
  hs := sum_range_le_sq _

/-- `|p - M/3| ≤ 3 M / W`. -/
theorem pp_close {M : ℕ} (h : Num M) : |(pp M : ℝ) - M / 3| ≤ 3 * M / WW M := by
  have hW0 : (0 : ℝ) < WW M := by exact_mod_cast WW_pos M
  have hW4 : (WW M : ℝ) ^ 4 ≤ M := by exact_mod_cast h.hW4
  have hrW : (rr M : ℝ) ≤ WW M := by exact_mod_cast h.hrW
  have hW2 : (2 : ℝ) ≤ WW M := by have := h.hW; exact_mod_cast (by omega : 2 ≤ WW M)
  have ha1 : (aa M : ℝ) * (6 * rr M * WW M) ≤ M := by exact_mod_cast h.ha1
  have ha2 : (M : ℝ) < aa M * (6 * rr M * WW M) + 6 * rr M * WW M := by exact_mod_cast h.ha2
  have hp : (pp M : ℝ) = 2 * (rr M * aa M * WW M + WW M * (∑ i ∈ Finset.range (rr M), i : ℕ)) + 2 := by
    rw [h.hp]; push_cast; ring
  have hs : ((∑ i ∈ Finset.range (rr M), i : ℕ) : ℝ) ≤ rr M * rr M := by exact_mod_cast h.hs
  have hs0 : (0 : ℝ) ≤ ((∑ i ∈ Finset.range (rr M), i : ℕ) : ℝ) := Nat.cast_nonneg _
  have hr0 : (0 : ℝ) ≤ rr M := Nat.cast_nonneg _
  have ha0 : (0 : ℝ) ≤ aa M := Nat.cast_nonneg _
  rw [abs_sub_le_iff, le_div_iff₀ hW0, le_div_iff₀ hW0]
  set s := ((∑ i ∈ Finset.range (rr M), i : ℕ) : ℝ)
  set W := (WW M : ℝ)
  set r := (rr M : ℝ)
  have hr2 : r * r ≤ W * W := by nlinarith
  have hW3 : W * W * W * W ≤ M := by nlinarith
  constructor
  · rw [hp]
    have h1 : 2 * W * s + 2 ≤ 3 * W * W * W := by nlinarith
    nlinarith
  · rw [hp]
    have h1 : (M : ℝ) / 3 - (2 * (r * aa M * W + W * s) + 2) ≤ 2 * r * W := by nlinarith
    have h2 : ((M : ℝ) / 3 - (2 * (r * aa M * W + W * s) + 2)) * W ≤ 2 * r * W * W :=
      mul_le_mul_of_nonneg_right h1 hW0.le
    have h3 : W * W * W ≤ W * W * W * W := by
      have : (0 : ℝ) ≤ W * W * W := by positivity
      nlinarith
    have h4 : r * W * W ≤ W * W * W := by
      have : (0 : ℝ) ≤ W * W := by positivity
      nlinarith
    nlinarith

/-- The first two periods have product above `M/2`: `M < 2 (a W)^2`. -/
theorem aW_sq {M : ℕ} (h : Num M) : M < 2 * (aa M * WW M) ^ 2 := by
  have hr := h.hr
  have hW := h.hW
  have hrW := h.hrW
  have hW4 := h.hW4
  have ha2 := h.ha2
  set W := WW M
  set r := rr M
  set x := aa M * W
  have h12 : 12 * r * W ≤ M := by
    have : 12 * r ≤ W * W * W := by nlinarith
    calc 12 * r * W ≤ W * W * W * W := by nlinarith
      _ = W ^ 4 := by ring
      _ ≤ M := hW4
  have h72 : 72 * r * r ≤ M := by
    have e1 : r * r ≤ W * W := Nat.mul_le_mul hrW hrW
    have e2 : 72 ≤ W * W := by nlinarith
    calc 72 * r * r = 72 * (r * r) := by ring
      _ ≤ W * W * (W * W) := Nat.mul_le_mul e2 e1
      _ = W ^ 4 := by ring
      _ ≤ M := hW4
  have hx : M < 12 * r * x := by
    have : M < 6 * r * x + 6 * r * W := by
      calc M < aa M * (6 * r * W) + 6 * r * W := ha2
        _ = 6 * r * x + 6 * r * W := by simp only [x]; ring
    have e1 : 12 * r * x = 2 * (6 * r * x) := by ring
    have e2 : 12 * r * W = 2 * (6 * r * W) := by ring
    omega
  by_contra hc
  push Not at hc
  have h1 : M * M < (12 * r * x) * (12 * r * x) := Nat.mul_self_lt_mul_self hx
  have h2 : (12 * r * x) * (12 * r * x) = 72 * r * r * (2 * x ^ 2) := by ring
  have h3 : 72 * r * r * (2 * x ^ 2) ≤ 72 * r * r * M := Nat.mul_le_mul_left _ hc
  have h4 : 72 * r * r * M ≤ M * M := Nat.mul_le_mul_right _ h72
  omega

theorem pp_le {M : ℕ} (h : Num M) : (pp M : ℝ) ≤ M / 3 + M / 72 := by
  have hc := pp_close h
  have hW0 : (216 : ℝ) ≤ WW M := by have := h.hW; exact_mod_cast (by omega : 216 ≤ WW M)
  have hM : (0 : ℝ) ≤ M := Nat.cast_nonneg _
  have : 3 * (M : ℝ) / WW M ≤ M / 72 := by
    rw [div_le_div_iff₀ (by linarith) (by norm_num)]
    nlinarith
  have := (abs_sub_le_iff.mp hc).1
  linarith

theorem four_r_le {M : ℕ} (h : Num M) : 4 * rr M ≤ M := by
  have := h.hW4
  have := h.hrW
  have := h.hW
  have e : 4 ≤ WW M * WW M * WW M := by nlinarith
  calc 4 * rr M ≤ WW M * WW M * WW M * WW M := Nat.mul_le_mul e h.hrW
    _ = WW M ^ 4 := by ring
    _ ≤ M := h.hW4

/-- `S + r + 1 ≤ M`. -/
theorem tsum_le {M : ℕ} (h : Num M) : tsum (rr M) (tt M) + rr M + 1 ≤ M := by
  have hp := pp_le h
  have h4 := four_r_le h
  rw [tsum_tt]
  have : (pp M : ℝ) + 4 * rr M ≤ 2 * M := by
    have : (4 * rr M : ℝ) ≤ M := by exact_mod_cast h4
    have hM : (0 : ℝ) ≤ M := Nat.cast_nonneg _
    linarith
  have : pp M + 4 * rr M ≤ 2 * M := by exact_mod_cast this
  rw [pp] at this
  omega

/-! The binary prefix and the infinite word -/

/-- `e_j`: the number of periods `t_i`, `i < r`, dividing `j + 1`. -/
def eCnt (M j : ℕ) : ℕ := ((Finset.range (rr M)).filter fun a => tt M a ∣ j + 1).card

/-- The transition letters of the model at contact `M`: at `2j` the coefficient
doubles iff some period divides `j + 1`, at `2j + 1` iff none does. -/
def bitAt (M i : ℕ) : Bool :=
  if i % 2 = 0 then decide (0 < eCnt M (i / 2)) else decide (eCnt M (i / 2) = 0)

/-- Before the first intersection of two periods at most one divides `j + 1`. -/
theorem eCnt_le_one {M : ℕ} (h : Num M) {j : ℕ} (hj : 2 * (j + 1) ≤ M) : eCnt M j ≤ 1 := by
  rw [eCnt, Finset.card_le_one]
  intro a ha b hb
  rw [Finset.mem_filter, Finset.mem_range] at ha hb
  by_contra hab
  have hP := periods_tt (M := M) (by have := h.hr; omega)
  have hd := Nat.Coprime.mul_dvd_of_dvd_of_dvd (hP.2 a ha.1 b hb.1 hab) ha.2 hb.2
  have hle := Nat.le_of_dvd (by omega) hd
  have hsq := aW_sq h
  have h1 : aa M * WW M < tt M a := by simp only [tt]; omega
  have h2 : aa M * WW M < tt M b := by simp only [tt]; omega
  have h3 : (aa M * WW M) * (aa M * WW M) < tt M a * tt M b := Nat.mul_lt_mul'' h1 h2
  nlinarith

theorem fval_eq (M n : ℕ) : fval (rr M) (tt M) n =
    if n % 2 = 0 then 2 ^ (n / 2) else 2 ^ (n / 2) * (1 + eCnt M (n / 2)) := rfl

/-- The window coefficients agree with the series coefficients up to `M`. -/
theorem cwin_eq {M : ℕ} (h : Num M) {w : ℕ → Bool} {k : ℕ}
    (hw : ∀ i, i + 2 ≤ M → w (k + i) = bitAt M i) :
    ∀ i < M, cwin w k i = fval (rr M) (tt M) i := by
  intro i
  induction i with
  | zero => intro _; simp [cwin, fval]
  | succ i ih =>
    intro hi
    rw [cwin, ih (by omega), hw i (by omega), fval_eq, fval_eq, bitAt]
    rcases Nat.even_or_odd' i with ⟨j, rfl | rfl⟩
    · have e1 : 2 * j % 2 = 0 := by omega
      have e2 : 2 * j / 2 = j := by omega
      have e3 : (2 * j + 1) % 2 = 1 := by omega
      have e4 : (2 * j + 1) / 2 = j := by omega
      have he := eCnt_le_one h (j := j) (by omega)
      simp only [e1, e2, e3, e4, ite_true, one_ne_zero, ite_false]
      interval_cases hc : eCnt M j <;> simp
    · have e1 : (2 * j + 1) % 2 = 1 := by omega
      have e2 : (2 * j + 1) / 2 = j := by omega
      have e3 : (2 * j + 1 + 1) % 2 = 0 := by omega
      have e4 : (2 * j + 1 + 1) / 2 = j + 1 := by omega
      have he := eCnt_le_one h (j := j) (by omega)
      simp only [e1, e2, e3, e4, ite_true, one_ne_zero, ite_false]
      interval_cases hc : eCnt M j <;> simp [pow_succ]

theorem coeff_Hwin (w : ℕ → Bool) (k M i : ℕ) :
    (Hwin w k M).coeff i = if i < M then (cwin w k i : ℤ) else 0 := by
  rw [Hwin, finsetSum_coeff]
  simp only [coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp

/-- The model has full contact `M` with every window realizing the prefix. -/
theorem contact_model {M : ℕ} (h : Num M) {w : ℕ → Bool} {k : ℕ}
    (hw : ∀ i, i + 2 ≤ M → w (k + i) = bitAt M i) :
    X ^ M ∣ Qm (rr M) (tt M) * Hwin w k M - Pm (rr M) (tt M) := by
  refine contact_of_series (Qm_mul_Fser (periods_tt (by have := h.hr; omega))) fun i hi => ?_
  rw [coeff_Hwin, ite_eq_left hi, cwin_eq h hw i hi, coeff_Fser]

/-! The windows starting at `k = 2^n` -/

/-- The infinite word: position `x` reads the prefix of the window starting at
`2^(log_2 x)`. -/
def word (x : ℕ) : Bool := bitAt (Mfam (Nat.log 2 x)) (x - 2 ^ Nat.log 2 x)

theorem Mfam_le {n : ℕ} (hn : 10 ≤ n) : Mfam n ≤ 2 ^ n := by
  rw [Mfam, Nat.ceil_le, div_le_iff₀ (by positivity)]
  push_cast
  have : (16 : ℚ) ≤ n + 6 := by exact_mod_cast (by omega : 16 ≤ n + 6)
  have : (0 : ℚ) ≤ 2 ^ n := by positivity
  nlinarith

theorem sq_le_two_pow (n : ℕ) : n * (n + 6) ≤ 16 * 2 ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have := Nat.lt_two_pow_self (n := n)
    rw [pow_succ]
    nlinarith

theorem le_Mfam (n : ℕ) : n ≤ Mfam n := by
  have h : (n : ℚ) ≤ 16 * 2 ^ n / (n + 6) := by
    rw [le_div_iff₀ (by positivity)]
    exact_mod_cast sq_le_two_pow n
  show n ≤ ⌈(16 * 2 ^ n : ℚ) / (n + 6)⌉₊
  exact Nat.cast_le.mp (h.trans (Nat.le_ceil _))

theorem word_window {n : ℕ} (hn : 10 ≤ n) (i : ℕ) (hi : i + 2 ≤ Mfam n) :
    word (2 ^ n + i) = bitAt (Mfam n) i := by
  have hlt : i < 2 ^ n := by have := Mfam_le hn; omega
  have hlog : Nat.log 2 (2 ^ n + i) = n :=
    Nat.log_eq_of_pow_le_of_lt_pow (by omega) (by rw [pow_succ]; omega)
  rw [word, hlog, Nat.add_sub_cancel_left]

theorem tendsto_Mfam : Tendsto Mfam atTop atTop :=
  tendsto_atTop_mono le_Mfam tendsto_id

theorem tendsto_rr_Mfam : Tendsto (fun n => rr (Mfam n)) atTop atTop := by
  rw [tendsto_atTop]
  intro R
  filter_upwards [tendsto_Mfam.eventually_ge_atTop ((Nat.factorial R) ^ 4)] with n hn
  exact le_rr hn

theorem eventually_num : ∀ᶠ n in atTop, 10 ≤ n ∧ Num (Mfam n) := by
  filter_upwards [tendsto_rr_Mfam.eventually_ge_atTop 10, eventually_ge_atTop 10] with n h1 h2
  exact ⟨h2, num_of h1⟩

/-! The basis, the complete span and integral removal -/

/-- The multiplier `∑_j b_j z^j`. -/
def multB {m : ℕ} (b : Fin m → ℤ) : ℤ[X] := ∑ j : Fin m, C (b j) * X ^ (j : ℕ)

theorem sum_basisRow {m : ℕ} (b : Fin m → ℤ) (P Q : ℤ[X]) :
    ∑ j, b j • basisRow P Q j = (multB b * P, multB b * Q) := by
  refine Prod.ext ?_ ?_
  · simp only [Prod.fst_sum, Prod.smul_fst, basisRow, multB, Finset.sum_mul]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [zsmul_eq_mul, ← C_eq_intCast, Int.cast_id]; ring
  · simp only [Prod.snd_sum, Prod.smul_snd, basisRow, multB, Finset.sum_mul]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [zsmul_eq_mul, ← C_eq_intCast, Int.cast_id]; ring

theorem coeff_multB {m : ℕ} (b : Fin m → ℤ) (k : Fin m) : (multB b).coeff k = b k := by
  rw [multB, finsetSum_coeff]
  simp only [coeff_C_mul_X_pow]
  rw [Finset.sum_eq_single k]
  · simp
  · intro j _ hj
    rw [ite_eq_right]
    intro h
    exact hj (Fin.ext h.symm)
  · simp

theorem multB_coeff {m : ℕ} {E : ℤ[X]} (hE : E.natDegree < m) :
    multB (fun j : Fin m => E.coeff j) = E := by
  rw [multB, Fin.sum_univ_eq_sum_range (fun j => C (E.coeff j) * X ^ j)]
  conv_rhs => rw [as_sum_range' E m hE]
  exact Finset.sum_congr rfl fun j _ => C_mul_X_pow_eq_monomial

theorem lattice_basis {P Q H : ℤ[X]} {M L p : ℕ}
    (hcop : IsCoprime (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ)))
    (h0 : Q.coeff 0 = 1) (hPdeg : P.natDegree ≤ p) (hQdeg : Q.natDegree = p)
    (hc : X ^ M ∣ Q * H - P) (hpL : p + L < M) {R : ℤ[X] × ℤ[X]}
    (hA : R.1.natDegree ≤ L) (hB : R.2.natDegree ≤ L) (hAB : X ^ M ∣ R.2 * H - R.1) :
    ∃! b : Fin (L - p + 1) → ℤ, R = ∑ j, b j • basisRow P Q j := by
  have hQ0 : Q ≠ 0 := by intro h; rw [h] at h0; simp at h0
  obtain ⟨E, hE1, hE2, hEdeg⟩ := int_line_of_contact hcop h0 hPdeg hQdeg hc hA hB hAB hpL
  refine ⟨fun j => E.coeff j, ?_, fun b hb => ?_⟩
  · beta_reduce
    rw [sum_basisRow, multB_coeff (by omega), ← hE1, ← hE2]
  · beta_reduce at hb
    rw [sum_basisRow] at hb
    have h2 : multB b * Q = E * Q := by rw [← hE2, hb]
    have h3 := mul_right_cancel₀ hQ0 h2
    funext j
    rw [← h3, coeff_multB]

theorem castRow_basisRow (P Q : ℤ[X]) (j : ℕ) :
    castRow (basisRow P Q j) =
      (X ^ j * P.map (Int.castRingHom ℝ), X ^ j * Q.map (Int.castRingHom ℝ)) := by
  simp [castRow, basisRow, Polynomial.map_mul]

/-- Every real contact row is a combination of the shifts `z^j (P, Q)`. -/
theorem mem_span_of_real {P Q H : ℤ[X]} {M L p : ℕ}
    (hcop : IsCoprime (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ)))
    (h0 : Q.coeff 0 = 1) (hPdeg : P.natDegree ≤ p) (hQdeg : Q.natDegree = p)
    (hc : X ^ M ∣ Q * H - P) (hpL : p + L < M) {V : Submodule ℝ (ℝ[X] × ℝ[X])}
    (hV : ∀ j ≤ L - p, castRow (basisRow P Q j) ∈ V) {R : ℝ[X] × ℝ[X]}
    (hA : R.1.natDegree ≤ L) (hB : R.2.natDegree ≤ L)
    (hAB : X ^ M ∣ R.2 * H.map (Int.castRingHom ℝ) - R.1) : R ∈ V := by
  obtain ⟨E, hE1, hE2, hEdeg⟩ := real_line_of_contact hcop h0 hPdeg hQdeg hc hA hB hAB hpL
  have hsum : R = ∑ j ∈ Finset.range (L - p + 1), E.coeff j • castRow (basisRow P Q j) := by
    have hEs := as_sum_range' E (L - p + 1) (by omega)
    simp only [← C_mul_X_pow_eq_monomial] at hEs
    refine Prod.ext ?_ ?_
    · rw [Prod.fst_sum, hE1]
      conv_lhs => rw [hEs]
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [Prod.smul_fst, castRow_basisRow, smul_eq_C_mul]; ring
    · rw [Prod.snd_sum, hE2]
      conv_lhs => rw [hEs]
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [Prod.smul_snd, castRow_basisRow, smul_eq_C_mul]; ring
  rw [hsum]
  exact Submodule.sum_mem _ fun j hj =>
    Submodule.smul_mem _ _ (hV j (by have := Finset.mem_range.mp hj; omega))

theorem isPrimitive_lin {x D : ℤ} (h : IsCoprime x D) : (C D * X - C x).IsPrimitive := by
  intro c hc
  rw [C_dvd_iff_dvd_coeff] at hc
  have h1 := hc 1
  have h0 := hc 0
  simp only [coeff_sub, coeff_C_mul_X, coeff_C, ite_true, one_ne_zero, ite_false] at h1 h0
  simp at h0 h1
  exact h.isUnit_of_dvd' (by simpa using h0) (by simpa using h1)

/-- Integral removal of a rational common zero keeps the row on the line. -/
theorem strip {P Q H : ℤ[X]} {M L p : ℕ}
    (hcop : IsCoprime (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ)))
    (h0 : Q.coeff 0 = 1) (hPdeg : P.natDegree ≤ p) (hQdeg : Q.natDegree = p)
    (hc : X ^ M ∣ Q * H - P) (hpL : p + L < M) (hpl : p ≤ L)
    (hQq : ∀ x D : ℤ, 0 < D → aeval ((x : ℚ) / D) Q ≠ 0) {R : ℤ[X] × ℤ[X]}
    (hA : R.1.natDegree ≤ L) (hB : R.2.natDegree ≤ L) (hAB : X ^ M ∣ R.2 * H - R.1)
    {x D : ℤ} (hD : 0 < D) (hxD : IsCoprime x D) (h2 : aeval ((x : ℚ) / D) R.2 = 0) :
    ∃ R' : ℤ[X] × ℤ[X], (R'.1.natDegree ≤ L ∧ R'.2.natDegree ≤ L ∧ X ^ M ∣ R'.2 * H - R'.1) ∧
      (C D * X - C x) * R'.1 = X * R.1 ∧ (C D * X - C x) * R'.2 = X * R.2 ∧
      ∃ B : ℤ[X], R' = (B * P, B * Q) := by
  obtain ⟨E, hE1, hE2, hEdeg⟩ := int_line_of_contact hcop h0 hPdeg hQdeg hc hA hB hAB hpL
  set φ := Int.castRingHom ℚ
  have hDq : (D : ℚ) ≠ 0 := by exact_mod_cast hD.ne'
  have hEq : aeval ((x : ℚ) / D) E = 0 := by
    rw [hE2, map_mul] at h2
    exact (mul_eq_zero.mp h2).resolve_right (hQq x D hD)
  have hroot : X - C ((x : ℚ) / D) ∣ E.map φ := by
    rw [dvd_iff_isRoot, IsRoot, eval_map]
    rw [aeval_def, show algebraMap ℤ ℚ = φ from RingHom.ext_int _ _] at hEq
    exact hEq
  have hdvdq : (C D * X - C x).map φ ∣ E.map φ := by
    obtain ⟨K, hK⟩ := hroot
    refine ⟨C (1 / (D : ℚ)) * K, ?_⟩
    rw [hK, Polynomial.map_sub, Polynomial.map_mul, map_C, map_C, map_X]
    have e1 : φ D = (D : ℚ) := rfl
    have e2 : φ x = (x : ℚ) := rfl
    rw [e1, e2]
    have h1 : C ((1 : ℚ) / D) * C (D : ℚ) = 1 := by rw [← C_mul, one_div_mul_cancel hDq, C_1]
    have h3 : C ((1 : ℚ) / D) * C (x : ℚ) = C ((x : ℚ) / D) := by
      rw [← C_mul, one_div_mul_eq_div]
    linear_combination (-X * K) * h1 + K * h3
  have hdvd : C D * X - C x ∣ E := by
    rw [(isPrimitive_lin hxD).dvd_iff_fraction_map_dvd_fraction_map ℚ,
      show algebraMap ℤ ℚ = φ from RingHom.ext_int _ _]
    exact hdvdq
  obtain ⟨E1, hE1'⟩ := hdvd
  have hlin : (C D * X - C x).natDegree = 1 := by
    rw [natDegree_sub_C, natDegree_C_mul_X _ hD.ne']
  have hdeg : (X * E1).natDegree ≤ E.natDegree := by
    by_cases hz : E1 = 0
    · rw [hz, mul_zero, natDegree_zero]; exact Nat.zero_le _
    · have hlin0 : C D * X - C x ≠ 0 := by
        intro h; rw [h, natDegree_zero] at hlin; omega
      rw [hE1', natDegree_mul hlin0 hz, hlin]
      refine natDegree_mul_le.trans ?_
      rw [natDegree_X]
  refine ⟨(X * E1 * P, X * E1 * Q), ⟨?_, ?_, ?_⟩, ?_, ?_, X * E1, rfl⟩
  · exact natDegree_mul_le.trans (by omega)
  · refine natDegree_mul_le.trans ?_
    rw [hQdeg]; omega
  · have : X * E1 * Q * H - X * E1 * P = X * E1 * (Q * H - P) := by ring
    simp only
    rw [this]
    exact hc.mul_left _
  · simp only; rw [hE1, hE1']; ring
  · simp only; rw [hE2, hE1']; ring

/-! The window series, the prescribed point, the price and the scale of `r` -/

theorem cwin_bounds (w : ℕ → Bool) (k i : ℕ) : 1 ≤ cwin w k i ∧ cwin w k i ≤ 2 ^ i := by
  induction i with
  | zero => simp [cwin]
  | succ i ih =>
    rw [cwin, pow_succ]
    split_ifs <;> constructor <;> nlinarith [ih.1, ih.2]

theorem aeval_Hwin (w : ℕ → Bool) (k M : ℕ) (q : ℝ) :
    aeval q (Hwin w k M) = ∑ i ∈ Finset.range M, (cwin w k i : ℝ) * q ^ i := by
  simp [Hwin]

/-- `1 < H_M(q) < 2` on `0 < q < 1/4` for a binary prefix of length at least two. -/
theorem Hwin_bounds (w : ℕ → Bool) (k : ℕ) {M : ℕ} (hM : 2 ≤ M) {q : ℝ} (hq0 : 0 < q)
    (hq : q < 1 / 4) : 1 < aeval q (Hwin w k M) ∧ aeval q (Hwin w k M) < 2 := by
  rw [aeval_Hwin]
  constructor
  · have h2 : ∑ i ∈ Finset.range 2, (cwin w k i : ℝ) * q ^ i ≤
        ∑ i ∈ Finset.range M, (cwin w k i : ℝ) * q ^ i :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_subset_range.mpr hM)
        fun i _ _ => by positivity
    have h1 : (1 : ℝ) ≤ cwin w k 1 := by exact_mod_cast (cwin_bounds w k 1).1
    have : ∑ i ∈ Finset.range 2, (cwin w k i : ℝ) * q ^ i = 1 + cwin w k 1 * q := by
      simp [Finset.sum_range_succ, cwin]
    nlinarith
  · have hle : ∑ i ∈ Finset.range M, (cwin w k i : ℝ) * q ^ i ≤
        ∑ i ∈ Finset.range M, (2 * q) ^ i := by
      refine Finset.sum_le_sum fun i _ => ?_
      rw [mul_pow]
      have : (cwin w k i : ℝ) ≤ 2 ^ i := by exact_mod_cast (cwin_bounds w k i).2
      exact mul_le_mul_of_nonneg_right this (by positivity)
    have hg := mul_neg_geom_sum (2 * q) M
    have : 0 ≤ (2 * q) ^ M := by positivity
    have hs : 0 ≤ ∑ i ∈ Finset.range M, (2 * q) ^ i := Finset.sum_nonneg fun i _ => by positivity
    nlinarith

theorem qfam_bounds (n : ℕ) : 0 < qfam n ∧ qfam n < 1 / 4 := by
  have hD : Dfam n ≠ 0 := by simp [Dfam]
  set l := Nat.log 2 (Dfam n)
  have hl : 2 ≤ l := Nat.le_log_of_pow_le (by norm_num) (by
    simp only [Dfam]
    calc 2 ^ 2 ≤ 3 ^ 6 := by norm_num
      _ ≤ 3 ^ (n + 6) := Nat.pow_le_pow_right (by norm_num) (by omega))
  have hle : 2 ^ l ≤ Dfam n := Nat.pow_log_le_self 2 hD
  have hne : 2 ^ l ≠ Dfam n := by
    intro h
    have h1 : 2 ∣ 2 ^ l := dvd_pow_self 2 (by omega)
    rw [h, Dfam] at h1
    have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_two h1)
    omega
  have hlt : (2 : ℝ) ^ l < Dfam n := by exact_mod_cast lt_of_le_of_ne hle hne
  have hD0 : (0 : ℝ) < Dfam n := by exact_mod_cast Nat.pos_of_ne_zero hD
  refine ⟨by rw [qfam]; positivity, ?_⟩
  rw [qfam, div_lt_iff₀ hD0]
  have : (2 : ℝ) ^ l = 2 ^ (l - 2) * 4 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, ← pow_add]
    congr 1; omega
  linarith

theorem sixteen_pow_le (k : ℕ) (hk : 1 ≤ k) : 16 ^ (k + 1) ≤ 729 ^ k := by
  induction k with
  | zero => omega
  | succ k ih =>
    rcases Nat.eq_zero_or_pos k with h | h
    · subst h; norm_num
    · have := ih h
      rw [pow_succ, pow_succ 729]
      omega

theorem two_pow_le_H0 {n M : ℕ} (hM : 4 ≤ M) : 2 ^ M ≤ (3 ^ (n + 6)) ^ (M / 4) := by
  calc 2 ^ M ≤ 2 ^ (4 * (M / 4 + 1)) := Nat.pow_le_pow_right (by norm_num) (by omega)
    _ = 16 ^ (M / 4 + 1) := by rw [pow_mul]; norm_num
    _ ≤ 729 ^ (M / 4) := sixteen_pow_le _ (by omega)
    _ = (3 ^ 6) ^ (M / 4) := by norm_num
    _ ≤ (3 ^ (n + 6)) ^ (M / 4) :=
      Nat.pow_le_pow_left (Nat.pow_le_pow_right (by norm_num) (by omega)) _

/-- Every coefficient of the model is at most `H_0`. -/
theorem height_H0 {n : ℕ} (h : Num (Mfam n)) (k : ℕ) :
    |(Pm (rr (Mfam n)) (tt (Mfam n))).coeff k| ≤ (H0fam n : ℤ) ∧
      |(Qm (rr (Mfam n)) (tt (Mfam n))).coeff k| ≤ (H0fam n : ℤ) := by
  set M := Mfam n
  have hr := h.hr
  have hh := height_le (r := rr M) (t := tt M) (by omega) k
  have hS := tsum_le h
  have hM4 : 4 ≤ M := by have := four_r_le h; omega
  have hb : (rr M + 2) * 2 ^ tsum (rr M) (tt M) ≤ H0fam n := by
    calc (rr M + 2) * 2 ^ tsum (rr M) (tt M) ≤ 2 ^ (rr M + 1) * 2 ^ tsum (rr M) (tt M) :=
          Nat.mul_le_mul_right _ (Nat.lt_two_pow_self (n := rr M + 1))
      _ = 2 ^ (tsum (rr M) (tt M) + rr M + 1) := by rw [← pow_add]; ring_nf
      _ ≤ 2 ^ M := Nat.pow_le_pow_right (by norm_num) hS
      _ ≤ H0fam n := two_pow_le_H0 hM4
  have hb' : ((rr M : ℝ) + 2) * 2 ^ tsum (rr M) (tt M) ≤ (H0fam n : ℝ) := by exact_mod_cast hb
  constructor
  · have := hh.1.trans hb'
    exact_mod_cast this
  · have := hh.2.trans hb'
    exact_mod_cast this

theorem two_pow_le_factorial (n : ℕ) : 2 ^ n ≤ Nat.factorial (n + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.factorial_succ, pow_succ]
    nlinarith

/-- `r ≤ 3 log M`. -/
theorem rr_le_log {M : ℕ} (h : Num M) : (rr M : ℝ) ≤ 3 * Real.log M := by
  have hr := h.hr
  obtain ⟨s, hs⟩ : ∃ s, rr M = s + 1 := ⟨rr M - 1, by omega⟩
  have h1 : 2 ^ s ≤ M := by
    calc 2 ^ s ≤ Nat.factorial (s + 1) := two_pow_le_factorial s
      _ = WW M := by rw [WW, hs]
      _ ≤ WW M ^ 4 := Nat.le_self_pow (by norm_num) _
      _ ≤ M := h.hW4
  have hM : (0 : ℝ) < M := by
    have : 0 < M := lt_of_lt_of_le (Nat.two_pow_pos s) h1
    exact_mod_cast this
  have h2 : (s : ℝ) * Real.log 2 ≤ Real.log M := by
    rw [← Real.log_pow]
    exact Real.log_le_log (by positivity) (by exact_mod_cast h1)
  have hl2 := Real.log_two_gt_d9
  have hM3 : (3 : ℝ) ≤ M := by
    have : 2 ^ 9 ≤ 2 ^ s := Nat.pow_le_pow_right (by norm_num) (by omega)
    exact_mod_cast (by omega : 3 ≤ M)
  have hlog1 : 1 ≤ Real.log M := by
    rw [Real.le_log_iff_exp_le hM]
    have := Real.exp_one_lt_d9
    linarith
  have hs0 : (0 : ℝ) ≤ s := Nat.cast_nonneg _
  rw [hs]
  push_cast
  nlinarith

/-- `Q` has no rational zero. -/
theorem Qm_ne_zero_rat {r : ℕ} {t : ℕ → ℕ} (ht : Periods r t) (x D : ℤ) (hD : 0 < D) :
    aeval ((x : ℚ) / D) (Qm r t) ≠ 0 := by
  intro h0
  have h1 := congrArg (algebraMap ℚ ℝ) h0
  rw [← aeval_algebraMap_apply, map_zero, aeval_Qm] at h1
  set y : ℝ := algebraMap ℚ ℝ ((x : ℚ) / D)
  have hU := one_le_prod_gA (y := 2 * y ^ 2) (by positivity) ht
  have h2 : 1 - 2 * y ^ 2 = 0 := by
    rcases mul_eq_zero.mp h1 with h | h
    · exact h
    · linarith
  have hy : y = (x : ℝ) / D := by simp [y]
  have hD' : (D : ℝ) ≠ 0 := by exact_mod_cast hD.ne'
  rw [hy, div_pow] at h2
  field_simp at h2
  have h3 : (D : ℝ) ^ 2 = 2 * (x : ℝ) ^ 2 := by linarith
  have h4 : D ^ 2 = 2 * x ^ 2 := by exact_mod_cast h3
  by_cases hx : x = 0
  · rw [hx] at h4; simp at h4; omega
  · exact sq_ne_two_mul_sq hx h4

/-! Assembly at every sufficiently late window -/

theorem jointDeg_eq {M : ℕ} (h : Num M) :
    jointDeg (Pm (rr M) (tt M), Qm (rr M) (tt M)) = pp M := by
  have hP := periods_tt (M := M) (by have := h.hr; omega)
  have h1 := natDegree_Pm_le hP
  have h2 := natDegree_Qm hP
  rw [jointDeg, h2, pp]
  simp only
  omega

theorem window_hw {n : ℕ} (hn : 10 ≤ n) :
    ∀ i, i + 2 ≤ Mfam n → word (2 ^ n + i) = bitAt (Mfam n) i :=
  fun i hi => word_window hn i hi

theorem cap_bounds {n : ℕ} {Δ : ℕ → ℕ} (h : Num (Mfam n)) (hΔ : (Δ n : ℝ) ≤ Mfam n / 72) :
    pp (Mfam n) ≤ capL Δ n ∧ pp (Mfam n) + capL Δ n < Mfam n := by
  have hp := pp_le h
  have h4 := four_r_le h
  have h1 : 72 * pp (Mfam n) ≤ 25 * Mfam n := by
    have : (72 : ℝ) * pp (Mfam n) ≤ 25 * Mfam n := by linarith
    exact_mod_cast this
  have h2 : 72 * Δ n ≤ Mfam n := by
    have : (72 : ℝ) * Δ n ≤ Mfam n := by linarith
    exact_mod_cast this
  have hr := h.hr
  rw [capL]
  constructor <;> omega

theorem cap_part {M k L : ℕ} {T : ℤ} (h : Num M)
    (hw : ∀ i, i + 2 ≤ M → word (k + i) = bitAt M i) (hpl : pp M ≤ L) (hpL : pp M + L < M)
    (hT : ∀ i, |(Pm (rr M) (tt M)).coeff i| ≤ T ∧ |(Qm (rr M) (tt M)).coeff i| ≤ T) :
    (∀ j ≤ L - pp M,
      basisRow (Pm (rr M) (tt M)) (Qm (rr M) (tt M)) j ∈ lattice word k M L) ∧
    (∀ R ∈ lattice word k M L, ∃! b : Fin (L - pp M + 1) → ℤ,
      R = ∑ j, b j • basisRow (Pm (rr M) (tt M)) (Qm (rr M) (tt M)) j) ∧
    (∀ j, HeightLE (basisRow (Pm (rr M) (tt M)) (Qm (rr M) (tt M)) j) T) ∧
    (∀ V : Submodule ℝ (ℝ[X] × ℝ[X]), spanS word k M L T ≤ V →
      (∀ R ∈ V, R ∈ realContact word k M L) → ∀ R ∈ realContact word k M L, R ∈ V) ∧
    (∀ R ∈ lattice word k M L, ∀ x D : ℤ, 0 < D → IsCoprime x D →
      aeval ((x : ℚ) / D) R.1 = 0 → aeval ((x : ℚ) / D) R.2 = 0 →
      ∃ R' ∈ lattice word k M L,
        (C D * X - C x) * R'.1 = X * R.1 ∧ (C D * X - C x) * R'.2 = X * R.2 ∧
        ∃ B : ℤ[X], R' = (B * Pm (rr M) (tt M), B * Qm (rr M) (tt M))) := by
  have hP := periods_tt (M := M) (by have := h.hr; omega)
  have hcop := isCoprime_Pm_Qm hP
  have h0 := coeff_zero_Qm hP
  have hPdeg : (Pm (rr M) (tt M)).natDegree ≤ pp M := by
    have := natDegree_Pm_le hP; rw [pp]; omega
  have hQdeg : (Qm (rr M) (tt M)).natDegree = pp M := by rw [natDegree_Qm hP, pp]
  have hc := contact_model h hw
  have hbasis : ∀ j ≤ L - pp M,
      basisRow (Pm (rr M) (tt M)) (Qm (rr M) (tt M)) j ∈ lattice word k M L := by
    intro j hj
    refine ⟨natDegree_mul_le.trans ?_, natDegree_mul_le.trans ?_, ?_⟩
    · have := natDegree_X_pow_le (R := ℤ) j; omega
    · have := natDegree_X_pow_le (R := ℤ) j; omega
    · have : X ^ j * Qm (rr M) (tt M) * Hwin word k M - X ^ j * Pm (rr M) (tt M) =
          X ^ j * (Qm (rr M) (tt M) * Hwin word k M - Pm (rr M) (tt M)) := by ring
      simp only [Contact, basisRow]
      rw [this]
      exact hc.mul_left _
  have hheight : ∀ j, HeightLE (basisRow (Pm (rr M) (tt M)) (Qm (rr M) (tt M)) j) T := by
    intro j i
    simp only [basisRow, coeff_X_pow_mul']
    split_ifs
    · exact hT _
    · have := (abs_nonneg _).trans (hT 0).1
      simpa using this
  refine ⟨hbasis, fun R hR => ?_, hheight, fun V hS hVK R hR => ?_,
    fun R hR x D hD hxD _ h2 => ?_⟩
  · exact lattice_basis hcop h0 hPdeg hQdeg hc hpL hR.1 hR.2.1 hR.2.2
  · refine mem_span_of_real hcop h0 hPdeg hQdeg hc hpL (fun j hj => hS ?_) hR.1 hR.2.1 hR.2.2
    exact Submodule.subset_span ⟨_, ⟨hbasis j hj, hheight j⟩, rfl⟩
  · obtain ⟨R', hR', e1, e2, B, hB⟩ := strip hcop h0 hPdeg hQdeg hc hpL hpl
      (Qm_ne_zero_rat hP) hR.1 hR.2.1 hR.2.2 hD hxD h2
    exact ⟨R', hR', e1, e2, B, hB⟩

theorem claim : statement := by
  refine ⟨qfam_bounds, word, fun n => Pm (rr (Mfam n)) (tt (Mfam n)),
    fun n => Qm (rr (Mfam n)) (tt (Mfam n)), fun n => rr (Mfam n), ?_, ?_, ?_, ?_, ?_,
    tendsto_rr_Mfam, ?_, ?_⟩
  -- the coprime model with full contact
  · filter_upwards [eventually_num] with n ⟨hn, h⟩
    have hP := periods_tt (M := Mfam n) (by have := h.hr; omega)
    exact ⟨isCoprime_Pm_Qm hP, isRelPrime_of (isCoprime_Pm_Qm hP) (eval_zero_Qm hP),
      eval_zero_Qm hP, contact_model h (window_hw hn)⟩
  -- the joint degree is `M/3 + o(M)`
  · rw [isLittleO_iff]
    intro c hc
    filter_upwards [eventually_num, tendsto_rr_Mfam.eventually_ge_atTop ⌈3 / c⌉₊]
      with n ⟨_, h⟩ hrc
    rw [jointDeg_eq h, Real.norm_eq_abs, Real.norm_eq_abs,
      abs_of_nonneg (Nat.cast_nonneg (α := ℝ) (Mfam n))]
    refine (pp_close h).trans ?_
    have hW : 3 / c ≤ (WW (Mfam n) : ℝ) := by
      have h1 := Nat.le_ceil (3 / c)
      have h2 : (rr (Mfam n) : ℝ) ≤ WW (Mfam n) := by exact_mod_cast le_WW _
      have h3 : ((⌈3 / c⌉₊ : ℕ) : ℝ) ≤ rr (Mfam n) := by exact_mod_cast hrc
      linarith
    have hW0 : (0 : ℝ) < WW (Mfam n) := by exact_mod_cast WW_pos _
    rw [div_le_iff₀ hW0]
    have hM : (0 : ℝ) ≤ Mfam n := Nat.cast_nonneg _
    rw [div_le_iff₀ hc] at hW
    nlinarith
  -- the complete lattice, its price, the complete span, and removal
  · intro Δ hΔ
    rw [isLittleO_iff] at hΔ
    filter_upwards [eventually_num, hΔ (show (0 : ℝ) < 1 / 72 by norm_num)]
      with n ⟨hn, h⟩ hd
    rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg (Nat.cast_nonneg _),
      abs_of_nonneg (Nat.cast_nonneg _)] at hd
    obtain ⟨hpl, hpL⟩ := cap_bounds (Δ := Δ) h (by linarith)
    rw [jointDeg_eq h]
    exact ⟨hpl, cap_part h (window_hw hn) hpl hpL (height_H0 h)⟩
  -- the unbounded second coefficient
  · rw [tendsto_atTop]
    intro b
    filter_upwards [eventually_num, tendsto_rr_Mfam.eventually_ge_atTop (b.toNat + 3)]
      with n ⟨_, h⟩ hb
    rw [coeff_two_Qm (periods_tt (by have := h.hr; omega))]
    have : (b.toNat : ℤ) + 3 ≤ rr (Mfam n) := by exact_mod_cast hb
    have := Int.self_le_toNat b
    omega
  -- the envelope violation at `j = 2`
  · intro A _
    filter_upwards [eventually_num, tendsto_rr_Mfam.eventually_ge_atTop (⌈A ^ 2⌉₊ + 3)]
      with n ⟨_, h⟩ hb
    have hP := periods_tt (M := Mfam n) (by have := h.hr; omega)
    rw [coeff_two_Qm hP, coeff_zero_Qm hP]
    push_cast
    have h1 : (⌈A ^ 2⌉₊ : ℝ) + 3 ≤ rr (Mfam n) := by exact_mod_cast hb
    have h2 := Nat.le_ceil (A ^ 2)
    rw [abs_one, one_mul, abs_of_nonneg (by linarith)]
    linarith
  -- `r = O(log M)`
  · refine IsBigO.of_bound 3 ?_
    filter_upwards [eventually_num] with n ⟨_, h⟩
    have := rr_le_log h
    have hl : 0 ≤ Real.log (Mfam n) := by
      have : (1 : ℝ) ≤ Mfam n := by
        have := four_r_le h
        have := h.hr
        exact_mod_cast (by omega : 1 ≤ Mfam n)
      exact Real.log_nonneg this
    rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg (Nat.cast_nonneg _), abs_of_nonneg hl]
    exact this
  -- stable poles, bounded comparison and weighted width
  · filter_upwards [eventually_num] with n ⟨hn, h⟩
    have hP := periods_tt (M := Mfam n) (by have := h.hr; omega)
    refine ⟨fun z hz => root_norm hP hz, fun q hq0 hq => ?_⟩
    obtain ⟨b1, b2⟩ := PQ_bounds hP (fun i _ => tt_ge (M := Mfam n) (by have := h.hr; omega) i) hq0 hq
    have hM : 2 ≤ Mfam n := by have := four_r_le h; have := h.hr; omega
    obtain ⟨c1, c2⟩ := Hwin_bounds word (2 ^ n) hM hq0 hq
    refine ⟨b1, b2, ?_, width_bound hP hq0 hq⟩
    rw [abs_sub_lt_iff]
    constructor <;> linarith

end

end Collatz.L944
