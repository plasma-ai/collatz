/-
Collatz/ModelsComputation/L4470_UniformRectangularCertificate/Proof.lean -- proof
of claim L4470.

Wiki claim: wiki/theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Coefficients and values: `QF` has coefficients `∑_k r_k q^(kM) a_(m-k)`
  (`coeff_QF`); the certificate condition is the vanishing of the `n`
  coefficients at `X^(M+1), …, X^(M+n)` (`isCertificate_iff`), and
  `P(z) = ∑_k r_k t^k S_(M+1-k)` with `S_N` the partial sums of `F(z)`
  (`eval_polyP`, `eval_polyQ`); on a certificate the truncation below
  `M+n+1` has the same value (`eval_polyP_long`).
* Full denominator: every source term is `2^α / 3^β` (`term_eq`) with
  `β ≤ E` for `k ≤ d`, `j ≤ M - k` (`denom_le`), so `3^E P(z)` and
  `3^E Q(z)` are integers (`int_pair`).
* Height: `1 ≤ S_N ≤ 243/115` and `∑ t^k ≤ 243/115` give
  `|P(z)| ≤ R (243/115)^2 < 5R` and `|Q(z)| < 5R` (`height_bound`).
* Two-adic precision: `F(z)` converges in `ℚ_[2]`
  (`summable_termF2`); `B F(z) - A = 3^E ∑_k r_k t^k (F(z) - S_(M+n+1-k))`,
  each tail has valuation at least `3 m(m-1)/2 + 7m` (`norm_tail_le`), and
  the minimum over `k ≤ d` of the total exponent is `V`, reached at
  `k = n, n+1` (`prec_exp`, `prec_bound`).
* Saving: `S_n = ∑_i R_i` (`six_sumSNat`, `sumS_eq`), `B_n^(n+1) =
  (2n+1)^n 9^(S_n)` (`heightB_pow`), and the integer comparison
  `3^41 < 2^65` gives `5 B_n 3^E < 2^(V - 8n^2 - 2n)` (`nat_saving`,
  `key_bound`, `saving_bound`).
* Counting: row `i` of the local equations, scaled by
  `8^(-l_i) 9^(u_i)`, is the positive integer row
  `A_ik = 8^(e_ik - l_i) 9^(u_i - e_ik)` (`rowExp_lower`, `rowExp_upper`,
  `row_rel`) with entries at most `9^(R_i)` (`entA_le`); pigeonhole on
  `{0, …, T}^(2n+1)` with `T` the least integer with
  `∏ s_i < (T+1)^(n+1)` gives a nonzero kernel vector of norm
  `≤ T ≤ B_n` (`exists_short`).
* Removing zero evaluation: within `B_n`, `Q(z) = 0` forces `P(z) = 0`
  (`polyP_zero_of_polyQ_zero`); then Gauss's lemma divides
  `R(T) = ∑ r_k T^k` by the primitive `bT - a` (`linPoly_dvd`); the
  quotient is a nonzero certificate of smaller degree and no greater norm,
  since `P(z) = -a [X^M](Q_1 F) z^M` by telescoping (`sum_lin_mul`) and the
  top-down recurrence bounds the coefficients (`descent_step`); strong
  induction on the degree ends with `Q(z) ≠ 0` (`exists_nonzero_eval`).
* Gcd division: dividing by `g = gcd(A, B)` divides the height bound by
  `g`, lowers the precision by `v_2(g)`, and `v_2(g) ≤ log_2 g`
  (`gcd_saving`).
-/
import Collatz.ModelsComputation.L4470_UniformRectangularCertificate.Statement

namespace Collatz.L4470

open Polynomial

/-! ### Coefficients and values of `QF` -/

theorem coeff_mono_mul (ε : ℕ → Bool) (c : ℚ) (e m : ℕ) :
    PowerSeries.coeff m (((C c * X ^ e : ℚ[X]) : PowerSeries ℚ) * seriesF ε) =
      c * (if e ≤ m then coeffA ε (m - e) else 0) := by
  rw [Polynomial.coe_mul, Polynomial.coe_C, Polynomial.coe_pow, Polynomial.coe_X, mul_assoc,
    PowerSeries.coeff_C_mul, PowerSeries.coeff_X_pow_mul']
  split_ifs <;> simp [seriesF, PowerSeries.coeff_mk]

theorem coeff_sum_mul (ε : ℕ → Bool) {ι : Type} (s : Finset ι) (f : ι → ℚ[X]) (m : ℕ) :
    PowerSeries.coeff m (((∑ i ∈ s, f i : ℚ[X]) : PowerSeries ℚ) * seriesF ε) =
      ∑ i ∈ s, PowerSeries.coeff m ((f i : PowerSeries ℚ) * seriesF ε) := by
  rw [show ((∑ i ∈ s, f i : ℚ[X]) : PowerSeries ℚ) = ∑ i ∈ s, (f i : PowerSeries ℚ) from
    map_sum Polynomial.coeToPowerSeries.ringHom f s, Finset.sum_mul, map_sum]

/-- `q^(kM)` times the `k`-th shifted coefficient `a_(m-k)`: the
contribution of `r_k` to the coefficient of `X^m` in `QF`. -/
noncomputable def basisCoeff (ε : ℕ → Bool) (n k m : ℕ) : ℚ :=
  qBase ^ (k * (8 * n)) * (if k ≤ m then coeffA ε (m - k) else 0)

theorem coeff_QF (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (m : ℕ) :
    PowerSeries.coeff m ((polyQ n r : PowerSeries ℚ) * seriesF ε) =
      ∑ k : Fin (2 * n + 1), (r k : ℚ) * basisCoeff ε n k m := by
  rw [polyQ, coeff_sum_mul]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [coeff_mono_mul, basisCoeff]; ring

/-- The certificate condition is the vanishing of the `n` coefficients of
`QF` at `X^(M+1), …, X^(M+n)`. -/
theorem isCertificate_iff (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    IsCertificate ε n r ↔
      ∀ i < n, PowerSeries.coeff (8 * n + 1 + i) ((polyQ n r : PowerSeries ℚ) * seriesF ε) = 0 := by
  set G := (polyQ n r : PowerSeries ℚ) * seriesF ε with hG
  have hd : ∀ m, PowerSeries.coeff m (G - (polyP ε n r : PowerSeries ℚ)) =
      if m < 8 * n + 1 then 0 else PowerSeries.coeff m G := by
    intro m
    rw [map_sub, Polynomial.coeff_coe, polyP, PowerSeries.coeff_trunc, ← hG]
    split_ifs <;> simp
  rw [IsCertificate]
  constructor
  · intro hr i hi
    have hlt : ((8 * n + 1 + i : ℕ) : ℕ∞) < ((8 * n + n + 1 : ℕ) : ℕ∞) := by
      exact_mod_cast (show 8 * n + 1 + i < 8 * n + n + 1 by omega)
    have := PowerSeries.coeff_of_lt_order (8 * n + 1 + i) (lt_of_lt_of_le hlt hr)
    rwa [hd, ite_eq_right (by omega)] at this
  · intro hA
    apply PowerSeries.nat_le_order
    intro m hm
    rw [hd]
    split_ifs with h1
    · rfl
    · have := hA (m - (8 * n + 1)) (by omega)
      simpa [show 8 * n + 1 + (m - (8 * n + 1)) = m by omega] using this

/-- The value at `x` of a truncation. -/
theorem eval_trunc (f : PowerSeries ℚ) (L : ℕ) (x : ℚ) :
    (PowerSeries.trunc (L + 1) f).eval x =
      ∑ m ∈ Finset.range (L + 1), PowerSeries.coeff m f * x ^ m := by
  rw [Polynomial.eval_eq_sum_range' (PowerSeries.natDegree_trunc_lt _ _)]
  refine Finset.sum_congr rfl fun m hm => ?_
  rw [PowerSeries.coeff_trunc, ite_eq_left (Finset.mem_range.mp hm)]

/-- The partial sums `∑_{j<N} a_j z^j` of `F(z)`. -/
noncomputable def partS (ε : ℕ → Bool) (N : ℕ) : ℚ :=
  ∑ j ∈ Finset.range N, coeffA ε j * zPoint ^ j

/-- `T_k = ∑_{m<L} [k ≤ m] a_(m-k) z^m`, the value at `z` of the
truncation of `X^k F` below degree `L`. -/
noncomputable def truncVal (ε : ℕ → Bool) (L k : ℕ) : ℚ :=
  ∑ m ∈ Finset.range L, (if k ≤ m then coeffA ε (m - k) else 0) * zPoint ^ m

theorem truncVal_succ (ε : ℕ → Bool) (L k : ℕ) :
    truncVal ε (L + 1) (k + 1) = zPoint * truncVal ε L k := by
  rw [truncVal, Finset.sum_range_succ', ite_eq_right (by omega), zero_mul, add_zero, truncVal,
    Finset.mul_sum]
  refine Finset.sum_congr rfl fun m _ => ?_
  by_cases hkm : k ≤ m
  · rw [ite_eq_left (by omega), ite_eq_left hkm, show m + 1 - (k + 1) = m - k by omega]; ring
  · rw [ite_eq_right (by omega), ite_eq_right hkm]; ring

theorem truncVal_eq (ε : ℕ → Bool) (k : ℕ) :
    ∀ L, k ≤ L → truncVal ε L k = zPoint ^ k * partS ε (L - k) := by
  induction k with
  | zero =>
    intro L _
    rw [truncVal, partS, pow_zero, one_mul, Nat.sub_zero]
    exact Finset.sum_congr rfl fun m _ => by rw [ite_eq_left (Nat.zero_le m), Nat.sub_zero]
  | succ k ih =>
    intro L hL
    obtain ⟨L, rfl⟩ : ∃ L', L = L' + 1 := ⟨L - 1, by omega⟩
    rw [truncVal_succ, ih L (by omega), show L + 1 - (k + 1) = L - k by omega]; ring

/-- `∑_{m<L} [X^m](QF) z^m = ∑_k r_k q^(kM) z^k S_(L-k)`. -/
theorem sum_coeff_QF (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (L : ℕ)
    (hL : 2 * n ≤ L) :
    ∑ m ∈ Finset.range L, PowerSeries.coeff m ((polyQ n r : PowerSeries ℚ) * seriesF ε) *
        zPoint ^ m =
      ∑ k : Fin (2 * n + 1), (r k : ℚ) *
        (qBase ^ ((k : ℕ) * (8 * n)) * zPoint ^ (k : ℕ) * partS ε (L - k)) := by
  simp_rw [coeff_QF, basisCoeff, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun k _ => ?_
  have hk : (k : ℕ) ≤ L := by omega
  rw [mul_assoc, ← truncVal_eq ε k L hk, truncVal, Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun m _ => ?_
  ring

theorem eval_polyP (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    (polyP ε n r).eval zPoint =
      ∑ k : Fin (2 * n + 1), (r k : ℚ) *
        (qBase ^ ((k : ℕ) * (8 * n)) * zPoint ^ (k : ℕ) * partS ε (8 * n + 1 - k)) := by
  rw [polyP, eval_trunc, sum_coeff_QF ε n r _ (by omega)]

theorem eval_polyQ (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    (polyQ n r).eval zPoint =
      ∑ k : Fin (2 * n + 1), (r k : ℚ) * (qBase ^ ((k : ℕ) * (8 * n)) * zPoint ^ (k : ℕ)) := by
  rw [polyQ, Polynomial.eval_finsetSum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X]; ring

/-- On a certificate, the truncation below `M+n+1` has the same value as
`P(z)`. -/
theorem eval_polyP_long (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ)
    (hr : IsCertificate ε n r) :
    (polyP ε n r).eval zPoint =
      ∑ k : Fin (2 * n + 1), (r k : ℚ) *
        (qBase ^ ((k : ℕ) * (8 * n)) * zPoint ^ (k : ℕ) * partS ε (8 * n + n + 1 - k)) := by
  have h0 : ∑ i ∈ Finset.range n, PowerSeries.coeff (8 * n + 1 + i)
      ((polyQ n r : PowerSeries ℚ) * seriesF ε) * zPoint ^ (8 * n + 1 + i) = 0 :=
    Finset.sum_eq_zero fun i hi => by
      rw [(isCertificate_iff ε n r).mp hr i (Finset.mem_range.mp hi), zero_mul]
  rw [← sum_coeff_QF ε n r _ (by omega), polyP, eval_trunc,
    show 8 * n + n + 1 = (8 * n + 1) + n by omega, Finset.sum_range_add _ (8 * n + 1) n, h0,
    add_zero]

/-! ### Exact prime-power form of the terms -/

theorem two_mul_tri (j : ℕ) : 2 * (j * (j - 1) / 2) = j * (j - 1) :=
  Nat.two_mul_div_two_of_even (Nat.even_mul_pred_self j)

theorem tri_add (j : ℕ) : j * (j - 1) + 7 * j = j * j + 6 * j := by
  rcases j with _ | j
  · rfl
  · rw [Nat.add_sub_cancel]; ring

theorem prefixCount_mono_add (ε : ℕ → Bool) (a b : ℕ) :
    prefixCount ε a ≤ prefixCount ε (a + b) ∧ prefixCount ε (a + b) ≤ prefixCount ε a + b := by
  rw [prefixCount, prefixCount, Finset.sum_range_add]
  have h : ∑ x ∈ Finset.range b, (ε (a + x)).toNat ≤ b := by
    calc ∑ x ∈ Finset.range b, (ε (a + x)).toNat ≤ ∑ _x ∈ Finset.range b, 1 :=
          Finset.sum_le_sum fun x _ => Bool.toNat_le _
      _ = b := by simp
  omega

theorem prefixCount_le (ε : ℕ → Bool) (j : ℕ) : prefixCount ε j ≤ j := by
  have := (prefixCount_mono_add ε 0 j).2
  rw [zero_add] at this
  simpa [prefixCount] using this

theorem qBase_pow (x : ℕ) : qBase ^ x = (2 : ℚ) ^ (3 * x) / 3 ^ (2 * x) := by
  rw [qBase, div_pow, pow_mul, pow_mul]; norm_num

theorem zPoint_pow (x : ℕ) : zPoint ^ x = (2 : ℚ) ^ (7 * x) / 3 ^ (5 * x) := by
  rw [zPoint, div_pow, pow_mul, pow_mul]; norm_num

/-- The exponent `j(j-1)/2 + C_j` of `q` in `a_j`. -/
def expA (ε : ℕ → Bool) (j : ℕ) : ℕ := j * (j - 1) / 2 + prefixCount ε j

/-- The coefficient `r_k`'s source term `q^(kM) z^k a_j z^j` as `2^α / 3^β`. -/
theorem term_eq (ε : ℕ → Bool) (n k j : ℕ) :
    qBase ^ (k * (8 * n)) * zPoint ^ k * (coeffA ε j * zPoint ^ j) =
      (2 : ℚ) ^ (3 * (k * (8 * n)) + 7 * k + (3 * expA ε j + 7 * j)) /
        3 ^ (2 * (k * (8 * n)) + 5 * k + (2 * expA ε j + 5 * j)) := by
  rw [coeffA, ← expA, qBase_pow, qBase_pow, zPoint_pow, zPoint_pow, pow_add, pow_add, pow_add,
    pow_add, pow_add, pow_add]
  field_simp

theorem termQ_eq (n k : ℕ) :
    qBase ^ (k * (8 * n)) * zPoint ^ k =
      (2 : ℚ) ^ (3 * (k * (8 * n)) + 7 * k) / 3 ^ (2 * (k * (8 * n)) + 5 * k) := by
  rw [qBase_pow, zPoint_pow, pow_add, pow_add]
  field_simp

/-! ### The full denominator -/

/-- A rational number that is an integer. -/
def IsIntQ (x : ℚ) : Prop := ∃ m : ℤ, (m : ℚ) = x

theorem IsIntQ.add {x y : ℚ} (hx : IsIntQ x) (hy : IsIntQ y) : IsIntQ (x + y) := by
  obtain ⟨a, rfl⟩ := hx; obtain ⟨b, rfl⟩ := hy; exact ⟨a + b, by push_cast; ring⟩

theorem IsIntQ.int_mul (m : ℤ) {x : ℚ} (hx : IsIntQ x) : IsIntQ (m * x) := by
  obtain ⟨a, rfl⟩ := hx; exact ⟨m * a, by push_cast; ring⟩

theorem IsIntQ.sum {ι : Type} (s : Finset ι) (f : ι → ℚ) (h : ∀ i ∈ s, IsIntQ (f i)) :
    IsIntQ (∑ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | insert a s ha ih =>
    rw [Finset.sum_insert ha]
    exact (h a (Finset.mem_insert_self a s)).add (ih fun i hi => h i (Finset.mem_insert_of_mem hi))

theorem isIntQ_frac (E a b : ℕ) (hb : b ≤ E) : IsIntQ ((3 : ℚ) ^ E * ((2 : ℚ) ^ a / 3 ^ b)) := by
  refine ⟨2 ^ a * 3 ^ (E - b), ?_⟩
  push_cast
  rw [show E = (E - b) + b by omega, pow_add]
  field_simp
  rw [show E - b + b - b = E - b by omega]

/-- The source exponent bound `kM·2 + 5k + β_j ≤ E` for `k ≤ d`, `j ≤ M - k`. -/
theorem denom_le (ε : ℕ → Bool) (n k j : ℕ) (hk : k ≤ 2 * n) (hj : j + k ≤ 8 * n) :
    2 * (k * (8 * n)) + 5 * k + (2 * expA ε j + 5 * j) ≤ expE n := by
  have hC := prefixCount_le ε j
  have h2 : 2 * expA ε j + 5 * j ≤ j * j + 6 * j := by
    rw [expA, mul_add, two_mul_tri]; have := tri_add j; omega
  have hq : 2 * (k * (8 * n)) + 5 * k + (j * j + 6 * j) ≤ 68 * n ^ 2 + 46 * n := by
    have h1 : (0 : ℤ) ≤ (2 * n - k) * (k + 2 * n - 1) := by
      rcases Nat.eq_zero_or_pos n with rfl | hn
      · simp [show k = 0 by omega]
      · exact mul_nonneg (by omega) (by omega)
    have h2 : (0 : ℤ) ≤ (8 * n - j - k) * (2 * j + (8 * n - j - k) + 6) :=
      mul_nonneg (by omega) (by omega)
    zify
    nlinarith [h1, h2]
  rw [expE]; omega

theorem int_pair (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    IsIntQ ((3 : ℚ) ^ expE n * (polyP ε n r).eval zPoint) ∧
      IsIntQ ((3 : ℚ) ^ expE n * (polyQ n r).eval zPoint) := by
  constructor
  · rw [eval_polyP, Finset.mul_sum]
    refine IsIntQ.sum _ _ fun k _ => ?_
    rw [partS, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum]
    refine IsIntQ.sum _ _ fun j hj => ?_
    have hj := Finset.mem_range.mp hj
    rw [show (3 : ℚ) ^ expE n * ((r k : ℚ) * (qBase ^ ((k : ℕ) * (8 * n)) * zPoint ^ (k : ℕ) *
        (coeffA ε j * zPoint ^ j))) = (r k : ℚ) * ((3 : ℚ) ^ expE n *
        (qBase ^ ((k : ℕ) * (8 * n)) * zPoint ^ (k : ℕ) * (coeffA ε j * zPoint ^ j))) by ring,
      term_eq]
    exact IsIntQ.int_mul _ (isIntQ_frac _ _ _ (denom_le ε n k j (by omega) (by omega)))
  · rw [eval_polyQ, Finset.mul_sum]
    refine IsIntQ.sum _ _ fun k _ => ?_
    rw [show (3 : ℚ) ^ expE n * ((r k : ℚ) * (qBase ^ ((k : ℕ) * (8 * n)) * zPoint ^ (k : ℕ))) =
        (r k : ℚ) * ((3 : ℚ) ^ expE n * (qBase ^ ((k : ℕ) * (8 * n)) * zPoint ^ (k : ℕ))) by ring,
      termQ_eq]
    refine IsIntQ.int_mul _ (isIntQ_frac _ _ _ ?_)
    have := denom_le ε n k 0 (by omega) (by omega)
    omega

/-! ### The height -/

theorem qBase_pos : 0 < qBase := by norm_num [qBase]

theorem qBase_le_one : qBase ≤ 1 := by norm_num [qBase]

theorem zPoint_pos : 0 < zPoint := by norm_num [zPoint]

theorem zPoint_lt_one : zPoint < 1 := by norm_num [zPoint]

theorem coeffA_pos (ε : ℕ → Bool) (j : ℕ) : 0 < coeffA ε j := pow_pos qBase_pos _

theorem coeffA_le_one (ε : ℕ → Bool) (j : ℕ) : coeffA ε j ≤ 1 :=
  pow_le_one₀ qBase_pos.le qBase_le_one

theorem geom_le (N : ℕ) : ∑ j ∈ Finset.range N, zPoint ^ j ≤ 243 / 115 := by
  have := geom_sum_Ico_le_of_lt_one (m := 0) (n := N) zPoint_pos.le zPoint_lt_one
  rw [← Finset.range_eq_Ico, pow_zero] at this
  calc _ ≤ 1 / (1 - zPoint) := this
    _ = 243 / 115 := by norm_num [zPoint]

theorem partS_nonneg (ε : ℕ → Bool) (N : ℕ) : 0 ≤ partS ε N :=
  Finset.sum_nonneg fun j _ => (mul_pos (coeffA_pos ε j) (pow_pos zPoint_pos j)).le

theorem partS_le (ε : ℕ → Bool) (N : ℕ) : partS ε N ≤ 243 / 115 :=
  le_trans (Finset.sum_le_sum fun j _ =>
    mul_le_of_le_one_left (pow_pos zPoint_pos j).le (coeffA_le_one ε j)) (geom_le N)

theorem abs_r_le {m : ℕ} (r : Fin m → ℤ) (k : Fin m) : |(r k : ℚ)| ≤ supNorm r := by
  have h : (r k).natAbs ≤ supNorm r :=
    Finset.le_sup (f := fun k => (r k).natAbs) (Finset.mem_univ k)
  calc |(r k : ℚ)| = ((r k).natAbs : ℚ) := by rw [Nat.cast_natAbs, Int.cast_abs]
    _ ≤ supNorm r := by exact_mod_cast h

/-- `|∑ r_k w_k| ≤ ||r|| c (243/115)` for weights `0 ≤ w_k ≤ c z^k`. -/
theorem abs_weighted_le (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (w : Fin (2 * n + 1) → ℚ) (c : ℚ)
    (hw0 : ∀ k, 0 ≤ w k) (hw : ∀ k, w k ≤ c * zPoint ^ (k : ℕ)) (hc : 0 ≤ c) :
    |∑ k, (r k : ℚ) * w k| ≤ supNorm r * (c * (243 / 115)) := by
  have hgeom : ∑ k : Fin (2 * n + 1), zPoint ^ (k : ℕ) ≤ 243 / 115 := by
    rw [Fin.sum_univ_eq_sum_range (fun k => zPoint ^ k)]; exact geom_le _
  calc |∑ k, (r k : ℚ) * w k| ≤ ∑ k, |(r k : ℚ) * w k| := Finset.abs_sum_le_sum_abs _ _
    _ = ∑ k, |(r k : ℚ)| * w k := by simp only [abs_mul, abs_of_nonneg (hw0 _)]
    _ ≤ ∑ k : Fin (2 * n + 1), (supNorm r : ℚ) * (c * zPoint ^ (k : ℕ)) :=
        Finset.sum_le_sum fun k _ => mul_le_mul (abs_r_le r k) (hw k) (hw0 k) (Nat.cast_nonneg _)
    _ = supNorm r * (c * ∑ k : Fin (2 * n + 1), zPoint ^ (k : ℕ)) := by
        rw [← Finset.mul_sum, ← Finset.mul_sum]
    _ ≤ supNorm r * (c * (243 / 115)) := by gcongr

theorem abs_polyP_le (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    |(polyP ε n r).eval zPoint| ≤ supNorm r * ((243 / 115) * (243 / 115)) := by
  rw [eval_polyP]
  refine abs_weighted_le n r _ _ (fun k => ?_) (fun k => ?_) (by norm_num)
  · exact mul_nonneg (mul_nonneg (pow_pos qBase_pos _).le (pow_pos zPoint_pos _).le)
      (partS_nonneg ε _)
  · have h1 : qBase ^ ((k : ℕ) * (8 * n)) ≤ 1 := pow_le_one₀ qBase_pos.le qBase_le_one
    have h2 := partS_le ε (8 * n + 1 - k)
    have h3 := partS_nonneg ε (8 * n + 1 - k)
    have h4 : 0 < zPoint ^ (k : ℕ) := pow_pos zPoint_pos _
    have h5 : 0 < qBase ^ ((k : ℕ) * (8 * n)) := pow_pos qBase_pos _
    calc qBase ^ ((k : ℕ) * (8 * n)) * zPoint ^ (k : ℕ) * partS ε (8 * n + 1 - k)
        ≤ 1 * zPoint ^ (k : ℕ) * (243 / 115) := by gcongr
      _ = 243 / 115 * zPoint ^ (k : ℕ) := by ring

theorem abs_polyQ_le (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    |(polyQ n r).eval zPoint| ≤ supNorm r * (1 * (243 / 115)) := by
  rw [eval_polyQ]
  refine abs_weighted_le n r _ _ (fun k => ?_) (fun k => ?_) (by norm_num)
  · exact mul_nonneg (pow_pos qBase_pos _).le (pow_pos zPoint_pos _).le
  · have h1 : qBase ^ ((k : ℕ) * (8 * n)) ≤ 1 := pow_le_one₀ qBase_pos.le qBase_le_one
    have h4 : 0 < zPoint ^ (k : ℕ) := pow_pos zPoint_pos _
    calc qBase ^ ((k : ℕ) * (8 * n)) * zPoint ^ (k : ℕ) ≤ 1 * zPoint ^ (k : ℕ) := by gcongr

theorem height_bound (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    |(3 : ℚ) ^ expE n * (polyP ε n r).eval zPoint| ≤ 5 * supNorm r * 3 ^ expE n ∧
      |(3 : ℚ) ^ expE n * (polyQ n r).eval zPoint| ≤ 5 * supNorm r * 3 ^ expE n := by
  have h3 : (0 : ℚ) < 3 ^ expE n := by positivity
  have hR : (0 : ℚ) ≤ supNorm r := Nat.cast_nonneg _
  rw [abs_mul, abs_of_pos h3, abs_mul, abs_of_pos h3]
  have hP := abs_polyP_le ε n r
  have hQ := abs_polyQ_le n r
  constructor <;> nlinarith

/-! ### The two-adic precision -/

theorem termA_eq (ε : ℕ → Bool) (j : ℕ) :
    coeffA ε j * zPoint ^ j = (2 : ℚ) ^ (3 * expA ε j + 7 * j) / 3 ^ (2 * expA ε j + 5 * j) := by
  have := term_eq ε 0 0 j
  simpa using this

theorem norm_frac (a b : ℕ) :
    ‖(((2 : ℚ) ^ a / 3 ^ b : ℚ) : ℚ_[2])‖ = (2 : ℝ) ^ (-(a : ℤ)) := by
  have h2 : ‖((2 : ℕ) : ℚ_[2])‖ = (2 : ℝ)⁻¹ := by
    rw [Padic.norm_p]; norm_num
  have h3 : ‖((3 : ℕ) : ℚ_[2])‖ = 1 := Padic.norm_natCast_eq_one_iff.mpr (by norm_num)
  push_cast at h2 h3 ⊢
  rw [norm_div, norm_pow, norm_pow, h2, h3, one_pow, div_one, zpow_neg, zpow_natCast, inv_pow]

theorem norm_termF2 (ε : ℕ → Bool) (j : ℕ) :
    ‖termF2 ε j‖ = (2 : ℝ) ^ (-((3 * expA ε j + 7 * j : ℕ) : ℤ)) := by
  rw [termF2, termA_eq, norm_frac]

theorem summable_termF2 (ε : ℕ → Bool) : Summable (termF2 ε) := by
  apply NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero
  rw [Nat.cofinite_eq_atTop, tendsto_zero_iff_norm_tendsto_zero]
  refine squeeze_zero (fun j => norm_nonneg _) (fun j => ?_)
    (tendsto_pow_atTop_nhds_zero_of_lt_one (r := (1 / 2 : ℝ)) (by norm_num) (by norm_num))
  rw [norm_termF2, zpow_neg, zpow_natCast, one_div, inv_pow]
  exact inv_anti₀ (by positivity) (pow_le_pow_right₀ (by norm_num) (by omega))

/-- The tail `∑_{j ≥ m} a_j z^j` has valuation at least `3 m(m-1)/2 + 7m`. -/
theorem norm_tail_le (ε : ℕ → Bool) (m : ℕ) :
    ‖∑' j, termF2 ε (j + m)‖ ≤ (2 : ℝ) ^ (-((3 * (m * (m - 1) / 2) + 7 * m : ℕ) : ℤ)) := by
  refine IsUltrametricDist.norm_tsum_le_of_forall_le_of_nonneg (by positivity) fun j => ?_
  have h1 : m * (m - 1) / 2 ≤ (j + m) * (j + m - 1) / 2 :=
    Nat.div_le_div_right (Nat.mul_le_mul (by omega) (by omega))
  have hle : 3 * (m * (m - 1) / 2) + 7 * m ≤ 3 * expA ε (j + m) + 7 * (j + m) := by
    rw [expA]; omega
  rw [norm_termF2]
  exact zpow_le_zpow_right₀ (by norm_num) (neg_le_neg (by exact_mod_cast hle))

/-- The precision exponent: every term of remainder degree `≥ M+n+1` has
valuation at least `V`. -/
theorem prec_exp (n k : ℕ) (hk : k ≤ 2 * n) :
    precV n ≤ 3 * (k * (8 * n)) + 7 * k +
      (3 * ((8 * n + n + 1 - k) * (8 * n + n + 1 - k - 1) / 2) + 7 * (8 * n + n + 1 - k)) := by
  obtain ⟨m, hm⟩ : ∃ m, 8 * n + n + 1 - k = m + 1 := ⟨9 * n - k, by omega⟩
  rw [hm, Nat.add_sub_cancel]
  have ht := two_mul_tri (m + 1)
  rw [Nat.add_sub_cancel] at ht
  have hkn : (0 : ℤ) ≤ ((k : ℤ) - n) * ((k : ℤ) - n - 1) := by
    rcases le_or_gt k n with h | h
    · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    · exact mul_nonneg (by omega) (by omega)
  have hm' : (m : ℤ) = 9 * n - k := by omega
  rw [precV]
  zify at ht ⊢
  nlinarith [hkn, ht]

theorem prec_bound (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (hr : IsCertificate ε n r) :
    ‖(((3 : ℚ) ^ expE n * (polyQ n r).eval zPoint : ℚ) : ℚ_[2]) * valueF2 ε -
        (((3 : ℚ) ^ expE n * (polyP ε n r).eval zPoint : ℚ) : ℚ_[2])‖ ≤
      (2 : ℝ) ^ (-(precV n : ℤ)) := by
  have hsplit : ∀ k : Fin (2 * n + 1), valueF2 ε =
      ((partS ε (8 * n + n + 1 - k) : ℚ) : ℚ_[2]) + ∑' j, termF2 ε (j + (8 * n + n + 1 - k)) := by
    intro k
    rw [valueF2, ← (summable_termF2 ε).sum_add_tsum_nat_add (8 * n + n + 1 - k), partS]
    push_cast
    rfl
  have hid : (((3 : ℚ) ^ expE n * (polyQ n r).eval zPoint : ℚ) : ℚ_[2]) * valueF2 ε -
      (((3 : ℚ) ^ expE n * (polyP ε n r).eval zPoint : ℚ) : ℚ_[2]) =
      (3 : ℚ_[2]) ^ expE n * ∑ k : Fin (2 * n + 1),
        (((r k : ℚ) * (qBase ^ ((k : ℕ) * (8 * n)) * zPoint ^ (k : ℕ)) : ℚ) : ℚ_[2]) *
          ∑' j, termF2 ε (j + (8 * n + n + 1 - k)) := by
    rw [eval_polyQ, eval_polyP_long ε n r hr]
    push_cast
    rw [mul_assoc, Finset.sum_mul, ← mul_sub, ← Finset.sum_sub_distrib]
    congr 1
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [hsplit k]
    ring
  rw [hid, norm_mul, norm_pow]
  have h3 : ‖((3 : ℕ) : ℚ_[2])‖ = 1 := Padic.norm_natCast_eq_one_iff.mpr (by norm_num)
  push_cast at h3
  rw [h3, one_pow, one_mul]
  refine IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (by positivity) fun k _ => ?_
  rw [norm_mul, Rat.cast_mul, norm_mul, termQ_eq, norm_frac]
  have hr1 : ‖((r k : ℚ) : ℚ_[2])‖ ≤ 1 := by
    rw [Rat.cast_intCast]; exact Padic.norm_int_le_one _
  have ht := norm_tail_le ε (8 * n + n + 1 - k)
  have he := prec_exp n k (by omega)
  calc ‖((r k : ℚ) : ℚ_[2])‖ * (2 : ℝ) ^ (-((3 * ((k : ℕ) * (8 * n)) + 7 * k : ℕ) : ℤ)) *
        ‖∑' j, termF2 ε (j + (8 * n + n + 1 - k))‖
      ≤ 1 * (2 : ℝ) ^ (-((3 * ((k : ℕ) * (8 * n)) + 7 * k : ℕ) : ℤ)) *
        (2 : ℝ) ^ (-((3 * ((8 * n + n + 1 - k) * (8 * n + n + 1 - k - 1) / 2) + 7 * (8 * n + n + 1 - k) : ℕ) : ℤ)) := by
        gcongr
    _ = (2 : ℝ) ^ (-((3 * ((k : ℕ) * (8 * n)) + 7 * k +
          (3 * ((8 * n + n + 1 - k) * (8 * n + n + 1 - k - 1) / 2) + 7 * (8 * n + n + 1 - k)) : ℕ) : ℤ)) := by
        rw [one_mul, ← zpow_add₀ (by norm_num)]; push_cast; ring_nf
    _ ≤ (2 : ℝ) ^ (-(precV n : ℤ)) :=
        zpow_le_zpow_right₀ (by norm_num) (neg_le_neg (by exact_mod_cast he))

/-! ### Row exponent budgets and the saving -/

/-- The lower row budget `i'(i'+1)/2` for the row `i' = i + 1`. -/
def lowB (i : ℕ) : ℕ := (i + 1) * (i + 2) / 2

/-- The upper row budget `d(d+1)/2 - d i'` for `d = 2n`, `i' = i + 1`. -/
def upB (n i : ℕ) : ℕ := n * (2 * n + 1) - 2 * n * (i + 1)

/-- `R_i = u_i - l_i`, the row's exponent range. -/
def rowR (n i : ℕ) : ℕ := lowB i + upB n i

/-- `S_n = ∑_{i=1}^n R_i` as a natural number. -/
def sumSNat (n : ℕ) : ℕ := ∑ i ∈ Finset.range n, rowR n i

theorem two_mul_lowB (i : ℕ) : 2 * lowB i = (i + 1) * (i + 2) := by
  have h := two_mul_tri (i + 2)
  rw [show i + 2 - 1 = i + 1 by omega] at h
  rw [lowB, mul_comm (i + 1)]; exact h

theorem sum_rowR (n m : ℕ) (hm : m ≤ n) :
    (∑ i ∈ Finset.range m, (rowR n i : ℤ)) * 6 =
      (m : ℤ) * (m + 1) * (m + 2) + 6 * m * (n * (2 * n + 1)) - 6 * n * (m * (m + 1)) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, add_mul, ih (by omega)]
    have h1 := two_mul_lowB m
    have h2 : 2 * n * (m + 1) ≤ n * (2 * n + 1) := by nlinarith
    have h3 : (rowR n m : ℤ) = (lowB m : ℤ) + (n * (2 * n + 1) - 2 * n * (m + 1)) := by
      rw [rowR, upB]; push_cast [Nat.cast_sub h2]; ring
    rw [h3]
    have h1' : (2 : ℤ) * lowB m = (m + 1) * (m + 2) := by exact_mod_cast h1
    push_cast
    nlinarith [h1']

theorem six_sumSNat (n : ℕ) : 6 * sumSNat n = 7 * n ^ 3 + 3 * n ^ 2 + 2 * n := by
  have h := sum_rowR n n le_rfl
  rw [sumSNat]
  have : ((6 * ∑ i ∈ Finset.range n, rowR n i : ℕ) : ℤ) = ((7 * n ^ 3 + 3 * n ^ 2 + 2 * n : ℕ) : ℤ) := by
    push_cast; rw [mul_comm]; rw [h]; ring
  exact_mod_cast this

theorem sumS_eq (n : ℕ) : sumS n = sumSNat n := by
  have h : ((6 * sumSNat n : ℕ) : ℝ) = ((7 * n ^ 3 + 3 * n ^ 2 + 2 * n : ℕ) : ℝ) := by
    rw [six_sumSNat]
  push_cast at h
  rw [sumS]; linarith

theorem heightB_base (n : ℕ) :
    (2 * (n : ℝ) + 1) ^ n * (3 : ℝ) ^ (2 * sumS n) = (((2 * n + 1) ^ n * 9 ^ sumSNat n : ℕ) : ℝ) := by
  rw [sumS_eq, show (2 : ℝ) * (sumSNat n : ℝ) = ((2 * sumSNat n : ℕ) : ℝ) by push_cast; ring,
    Real.rpow_natCast, pow_mul]
  push_cast; norm_num

theorem heightB_pow (n : ℕ) :
    heightB n ^ (n + 1) = (((2 * n + 1) ^ n * 9 ^ sumSNat n : ℕ) : ℝ) := by
  rw [heightB, heightB_base, show (1 : ℝ) / ((n : ℝ) + 1) = (((n + 1 : ℕ) : ℝ))⁻¹ by
    push_cast; rw [one_div]]
  exact Real.rpow_inv_natCast_pow (Nat.cast_nonneg _) (by omega)

theorem heightB_nonneg (n : ℕ) : 0 ≤ heightB n := by
  rw [heightB]; positivity

theorem heightB_pos (n : ℕ) : 0 < heightB n := by
  rcases (heightB_nonneg n).lt_or_eq with h | h
  · exact h
  · have := heightB_pow n
    rw [← h, zero_pow (by omega)] at this
    have hp : 0 < (2 * n + 1) ^ n * 9 ^ sumSNat n := by positivity
    have : (0 : ℝ) < (((2 * n + 1) ^ n * 9 ^ sumSNat n : ℕ) : ℝ) := by exact_mod_cast hp
    linarith

theorem two_n_add_one_le (n : ℕ) : 2 * n + 1 ≤ 4 ^ n := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    have : 1 ≤ 4 ^ n := Nat.one_le_pow _ _ (by norm_num)
    rw [pow_succ]; omega

/-- The integer form of the saving: `5^(n+1) (2n+1)^n 3^(E(n+1) + 2S_n) <
2^((V - 8n^2 - 2n)(n+1))`, through `3^41 < 2^65`. -/
theorem nat_saving (n : ℕ) :
    5 ^ (n + 1) * (2 * n + 1) ^ n * 3 ^ (expE n * (n + 1) + 2 * sumSNat n) <
      2 ^ ((112 * n ^ 2 + 73 * n + 7) * (n + 1)) := by
  have hS := six_sumSNat n
  set e3 := expE n * (n + 1) + 2 * sumSNat n with he3
  apply lt_of_pow_lt_pow_left₀ 123 (Nat.zero_le _)
  have h41 : (3 : ℕ) ^ 41 ≤ 2 ^ 65 := by norm_num
  have h5 : (5 : ℕ) ^ (n + 1) ≤ 2 ^ (3 * (n + 1)) := by
    rw [pow_mul]; exact Nat.pow_le_pow_left (by norm_num) _
  have hn : (2 * n + 1) ^ n ≤ 2 ^ (2 * n * n) := by
    rw [pow_mul, pow_mul]
    exact Nat.pow_le_pow_left (by simpa [← pow_mul] using two_n_add_one_le n) _
  calc (5 ^ (n + 1) * (2 * n + 1) ^ n * 3 ^ e3) ^ 123
      = (5 ^ (n + 1)) ^ 123 * ((2 * n + 1) ^ n) ^ 123 * (3 ^ 41) ^ (3 * e3) := by
        rw [mul_pow, mul_pow, ← pow_mul (3 : ℕ) e3 123, ← pow_mul (3 : ℕ) 41,
          show 41 * (3 * e3) = e3 * 123 by ring]
    _ ≤ (2 ^ (3 * (n + 1))) ^ 123 * (2 ^ (2 * n * n)) ^ 123 * (2 ^ 65) ^ (3 * e3) := by
        gcongr
    _ = 2 ^ (369 * (n + 1) + 246 * (n * n) + 195 * e3) := by
        rw [← pow_mul, ← pow_mul, ← pow_mul, ← pow_add, ← pow_add]; congr 1; ring
    _ < 2 ^ ((112 * n ^ 2 + 73 * n + 7) * (n + 1) * 123) := by
        apply Nat.pow_lt_pow_right (by norm_num)
        rw [he3, expE]
        nlinarith [hS, Nat.zero_le (n ^ 3), Nat.zero_le (n ^ 2), Nat.zero_le n]
    _ = (2 ^ ((112 * n ^ 2 + 73 * n + 7) * (n + 1))) ^ 123 := by rw [← pow_mul]

/-- The real form of the saving: `5 B_n 3^E < 2^(V - 8n^2 - 2n)`. -/
theorem key_bound (n : ℕ) :
    5 * heightB n * 3 ^ expE n < (2 : ℝ) ^ (112 * n ^ 2 + 73 * n + 7) := by
  have hB := heightB_pow n
  have hBpos := heightB_pos n
  apply lt_of_pow_lt_pow_left₀ (n + 1) (by positivity)
  rw [mul_pow, mul_pow, hB, ← pow_mul]
  have h := nat_saving n
  have e : (5 : ℕ) ^ (n + 1) * (2 * n + 1) ^ n * 3 ^ (expE n * (n + 1) + 2 * sumSNat n) =
      5 ^ (n + 1) * ((2 * n + 1) ^ n * 9 ^ sumSNat n) * 3 ^ (expE n * (n + 1)) := by
    rw [pow_add (3 : ℕ), pow_mul 3 2, show (3 : ℕ) ^ 2 = 9 by norm_num]; ring
  rw [e] at h
  calc (5 : ℝ) ^ (n + 1) * (((2 * n + 1) ^ n * 9 ^ sumSNat n : ℕ) : ℝ) * 3 ^ (expE n * (n + 1))
      = ((5 ^ (n + 1) * ((2 * n + 1) ^ n * 9 ^ sumSNat n) * 3 ^ (expE n * (n + 1)) : ℕ) : ℝ) := by
        push_cast; ring
    _ < ((2 ^ ((112 * n ^ 2 + 73 * n + 7) * (n + 1)) : ℕ) : ℝ) := by exact_mod_cast h
    _ = ((2 : ℝ) ^ (112 * n ^ 2 + 73 * n + 7)) ^ (n + 1) := by push_cast; rw [← pow_mul]

theorem saving_bound : savingBound := by
  intro n _
  have hBpos := heightB_pos n
  have hlog : Real.logb 2 (5 * heightB n * 3 ^ expE n) < ((112 * n ^ 2 + 73 * n + 7 : ℕ) : ℝ) := by
    rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by positivity), Real.rpow_natCast]
    exact key_bound n
  rw [precV]
  push_cast at hlog ⊢
  linarith

/-! ### The integer local equations -/

/-- The exponent of `q` in `q^(kM) a_(M+1+i-k)`, the `k`-th entry of the
local equation at `X^(M+1+i)`. -/
def rowExp (ε : ℕ → Bool) (n i k : ℕ) : ℕ := k * (8 * n) + expA ε (8 * n + 1 + i - k)

theorem tri_int (j : ℕ) : ((j * (j - 1) / 2 : ℕ) : ℤ) * 2 = (j : ℤ) * ((j : ℤ) - 1) := by
  rcases j with _ | j
  · simp
  · have h := two_mul_tri (j + 1)
    rw [Nat.add_sub_cancel] at h ⊢
    have h' := congrArg (Nat.cast : ℕ → ℤ) h
    push_cast at h' ⊢
    linarith

theorem rowExp_zero (ε : ℕ → Bool) (n i : ℕ) : rowExp ε n i 0 = expA ε (8 * n + 1 + i) := by
  simp [rowExp]

/-- The lower bound `e_ik ≥ -i'(i'+1)/2` of the prose, in exponent form. -/
theorem rowExp_lower (ε : ℕ → Bool) (n i k : ℕ) (hk : k ≤ 2 * n) :
    rowExp ε n i 0 ≤ rowExp ε n i k + lowB i := by
  rw [rowExp_zero, rowExp]
  obtain ⟨j, hj⟩ : ∃ j, 8 * n + 1 + i - k = j := ⟨_, rfl⟩
  have hJ : 8 * n + 1 + i = j + k := by omega
  rw [hj, hJ]
  have hC := (prefixCount_mono_add ε j k).2
  have h1 := tri_int (j + k)
  have h2 := tri_int j
  have h3 := two_mul_lowB i
  have hkk : (0 : ℤ) ≤ ((k : ℤ) - i - 1) * ((k : ℤ) - i - 2) := by
    rcases le_or_gt k (i + 1) with h | h
    · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    · exact mul_nonneg (by omega) (by omega)
  have hj' : (j : ℤ) = 8 * n + 1 + i - k := by omega
  rw [expA, expA]
  zify at hC h3 ⊢
  push_cast at h1 h2 ⊢
  nlinarith

/-- The upper bound `e_ik ≤ d(d+1)/2 - d i'` of the prose, in exponent form. -/
theorem rowExp_upper (ε : ℕ → Bool) (n i k : ℕ) (hi : i < n) (hk : k ≤ 2 * n) :
    rowExp ε n i k ≤ rowExp ε n i 0 + upB n i := by
  rw [rowExp_zero, rowExp]
  obtain ⟨j, hj⟩ : ∃ j, 8 * n + 1 + i - k = j := ⟨_, rfl⟩
  have hJ : 8 * n + 1 + i = j + k := by omega
  rw [hj, hJ]
  have hC := (prefixCount_mono_add ε j k).1
  have h1 := tri_int (j + k)
  have h2 := tri_int j
  have hu : 2 * n * (i + 1) ≤ n * (2 * n + 1) := by nlinarith
  have hkk : (0 : ℤ) ≤ (2 * (n : ℤ) - k) * (k + 2 * n - 2 * i - 1) :=
    mul_nonneg (by omega) (by omega)
  have hj' : (j : ℤ) = 8 * n + 1 + i - k := by omega
  rw [expA, expA, upB]
  zify [hu] at hC ⊢
  push_cast at h1 h2 ⊢
  nlinarith

theorem lowB_le (ε : ℕ → Bool) (n i : ℕ) (hn : 1 ≤ n) : lowB i ≤ rowExp ε n i 0 := by
  rw [rowExp_zero, expA, lowB]
  have : (i + 1) * (i + 2) / 2 ≤ (8 * n + 1 + i) * (8 * n + 1 + i - 1) / 2 :=
    Nat.div_le_div_right (Nat.mul_le_mul (by omega) (by omega))
  omega

/-- The positive integer matrix `A_ik = 8^(e_ik - l_i) 9^(u_i - e_ik)`. -/
def entA (ε : ℕ → Bool) (n i k : ℕ) : ℕ :=
  8 ^ (rowExp ε n i k + lowB i - rowExp ε n i 0) * 9 ^ (rowExp ε n i 0 + upB n i - rowExp ε n i k)

theorem entA_pos (ε : ℕ → Bool) (n i k : ℕ) : 0 < entA ε n i k := by
  rw [entA]; positivity

theorem entA_le (ε : ℕ → Bool) (n i k : ℕ) (hi : i < n) (hk : k ≤ 2 * n) :
    entA ε n i k ≤ 9 ^ rowR n i := by
  have h1 := rowExp_lower ε n i k hk
  have h2 := rowExp_upper ε n i k hi hk
  rw [entA, rowR, show lowB i + upB n i = (rowExp ε n i k + lowB i - rowExp ε n i 0) +
    (rowExp ε n i 0 + upB n i - rowExp ε n i k) by omega, pow_add]
  exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) _)

theorem basisCoeff_row (ε : ℕ → Bool) (n i k : ℕ) (hk : k ≤ 2 * n) :
    basisCoeff ε n k (8 * n + 1 + i) = qBase ^ rowExp ε n i k := by
  rw [basisCoeff, ite_eq_left (by omega), coeffA, rowExp, expA, ← pow_add]

theorem pow_rel (x0 xk lo up : ℕ) (h1 : x0 ≤ xk + lo) (h2 : xk ≤ x0 + up) (h3 : lo ≤ x0) :
    (((8 ^ (xk + lo - x0) * 9 ^ (x0 + up - xk) : ℕ) : ℚ)) * 8 ^ (x0 - lo) =
      9 ^ (x0 + up) * qBase ^ xk := by
  obtain ⟨a, ha⟩ : ∃ a, xk + lo - x0 = a := ⟨_, rfl⟩
  obtain ⟨b, hb⟩ : ∃ b, x0 + up - xk = b := ⟨_, rfl⟩
  obtain ⟨c, hc⟩ : ∃ c, x0 - lo = c := ⟨_, rfl⟩
  have e1 : xk = a + c := by omega
  have e2 : x0 + up = b + xk := by omega
  rw [ha, hb, hc, e2, e1, qBase, div_pow]
  push_cast
  rw [pow_add, pow_add, pow_add]
  field_simp

theorem entA_rel (ε : ℕ → Bool) (n i k : ℕ) (hn : 1 ≤ n) (hi : i < n) (hk : k ≤ 2 * n) :
    (entA ε n i k : ℚ) * 8 ^ (rowExp ε n i 0 - lowB i) =
      9 ^ (rowExp ε n i 0 + upB n i) * qBase ^ rowExp ε n i k :=
  pow_rel _ _ _ _ (rowExp_lower ε n i k hk) (rowExp_upper ε n i k hi hk) (lowB_le ε n i hn)

/-- Row `i` of `A r`, scaled, is the coefficient of `X^(M+1+i)` in `QF`. -/
theorem row_rel (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (i : ℕ) (hn : 1 ≤ n)
    (hi : i < n) :
    (∑ k : Fin (2 * n + 1), (entA ε n i k : ℚ) * r k) * 8 ^ (rowExp ε n i 0 - lowB i) =
      9 ^ (rowExp ε n i 0 + upB n i) *
        PowerSeries.coeff (8 * n + 1 + i) ((polyQ n r : PowerSeries ℚ) * seriesF ε) := by
  rw [coeff_QF, Finset.sum_mul, Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [basisCoeff_row ε n i k (by omega), mul_right_comm,
    entA_rel ε n i k hn hi (by omega)]
  ring

/-! ### Counting supplies one short vector -/

theorem exists_short (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) :
    ∃ r : Fin (2 * n + 1) → ℤ, IsCertificate ε n r ∧ r ≠ 0 ∧ (supNorm r : ℝ) ≤ heightB n := by
  classical
  set s : Fin n → ℕ := fun i => ∑ k : Fin (2 * n + 1), entA ε n i k with hs
  have s_pos : ∀ i, 0 < s i := fun i =>
    Finset.sum_pos (fun k _ => entA_pos ε n i k) Finset.univ_nonempty
  have s_le : ∀ i, s i ≤ (2 * n + 1) * 9 ^ rowR n i := by
    intro i
    calc s i ≤ ∑ _k : Fin (2 * n + 1), 9 ^ rowR n i :=
          Finset.sum_le_sum fun k _ => entA_le ε n i k i.isLt (by omega)
      _ = (2 * n + 1) * 9 ^ rowR n i := by simp
  set prodS := ∏ i, s i with hprodS
  have hex : ∃ T : ℕ, prodS < (T + 1) ^ (n + 1) :=
    ⟨prodS, lt_of_lt_of_le (Nat.lt_succ_self _) (Nat.le_self_pow (by omega) _)⟩
  set T := Nat.find hex with hTdef
  have hT : prodS < (T + 1) ^ (n + 1) := Nat.find_spec hex
  let φ : (Fin (2 * n + 1) → Fin (T + 1)) → ((i : Fin n) → Fin (T * s i + 1)) :=
    fun v i => ⟨∑ k : Fin (2 * n + 1), entA ε n i k * (v k : ℕ), by
      apply Nat.lt_succ_of_le
      calc ∑ k : Fin (2 * n + 1), entA ε n i k * (v k : ℕ)
          ≤ ∑ k : Fin (2 * n + 1), entA ε n i k * T :=
            Finset.sum_le_sum fun k _ => Nat.mul_le_mul_left _ (Nat.lt_succ_iff.mp (v k).isLt)
        _ = T * s i := by rw [← Finset.sum_mul, mul_comm]⟩
  have hcard : Fintype.card ((i : Fin n) → Fin (T * s i + 1)) <
      Fintype.card (Fin (2 * n + 1) → Fin (T + 1)) := by
    simp only [Fintype.card_pi, Fintype.card_fin, Finset.prod_const, Finset.card_univ]
    calc ∏ i, (T * s i + 1) ≤ ∏ i, ((T + 1) * s i) :=
          Finset.prod_le_prod fun i _ => by
            have := s_pos i; nlinarith
      _ = (T + 1) ^ n * prodS := by
          rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ, Fintype.card_fin]
      _ < (T + 1) ^ n * (T + 1) ^ (n + 1) := Nat.mul_lt_mul_of_pos_left hT (by positivity)
      _ = (T + 1) ^ (2 * n + 1) := by rw [← pow_add]; congr 1; ring
  obtain ⟨v, w, hvw, heq⟩ := Fintype.exists_ne_map_eq_of_card_lt φ hcard
  set r : Fin (2 * n + 1) → ℤ := fun k => ((v k : ℕ) : ℤ) - ((w k : ℕ) : ℤ) with hr
  have hrow : ∀ i : Fin n, ∑ k : Fin (2 * n + 1), (entA ε n i k : ℚ) * r k = 0 := by
    intro i
    have h1 := congrArg Fin.val (congrFun heq i)
    have h2 : ((∑ k : Fin (2 * n + 1), entA ε n i k * (v k : ℕ) : ℕ) : ℚ) =
        ((∑ k : Fin (2 * n + 1), entA ε n i k * (w k : ℕ) : ℕ) : ℚ) := by
      exact_mod_cast h1
    push_cast at h2
    simp only [hr, Int.cast_sub, Int.cast_natCast, mul_sub, Finset.sum_sub_distrib]
    linarith
  refine ⟨r, ?_, ?_, ?_⟩
  · rw [isCertificate_iff]
    intro i hi
    have h := row_rel ε n r i hn hi
    rw [hrow ⟨i, hi⟩, zero_mul] at h
    have h9 : (9 : ℚ) ^ (rowExp ε n i 0 + upB n i) ≠ 0 := by positivity
    exact (mul_eq_zero.mp h.symm).resolve_left h9
  · intro h0
    obtain ⟨k, hk⟩ := Function.ne_iff.mp hvw
    have := congrFun h0 k
    simp only [hr, Pi.zero_apply] at this
    exact hk (Fin.ext (by omega))
  · have hsup : supNorm r ≤ T := by
      refine Finset.sup_le fun k _ => ?_
      have h1 := (v k).isLt
      have h2 := (w k).isLt
      simp only [hr]
      omega
    have hTB : (T : ℝ) ≤ heightB n := by
      rcases Nat.eq_zero_or_pos T with h0 | hTpos
      · rw [h0, Nat.cast_zero]; exact heightB_nonneg n
      · have hmin : ¬ prodS < (T - 1 + 1) ^ (n + 1) := Nat.find_min hex (by omega)
        rw [Nat.sub_add_cancel hTpos, not_lt] at hmin
        have hprodS_le : prodS ≤ (2 * n + 1) ^ n * 9 ^ sumSNat n := by
          calc prodS ≤ ∏ i : Fin n, ((2 * n + 1) * 9 ^ rowR n i) :=
                Finset.prod_le_prod fun i _ => s_le i
            _ = (2 * n + 1) ^ n * 9 ^ (∑ i : Fin n, rowR n i) := by
                rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ, Fintype.card_fin,
                  Finset.prod_pow_eq_pow_sum]
            _ = (2 * n + 1) ^ n * 9 ^ sumSNat n := by
                rw [sumSNat, Fin.sum_univ_eq_sum_range (fun i => rowR n i)]
        have hpow : (T : ℝ) ^ (n + 1) ≤ heightB n ^ (n + 1) := by
          rw [heightB_pow]; exact_mod_cast le_trans hmin hprodS_le
        exact (pow_le_pow_iff_left₀ (Nat.cast_nonneg _) (heightB_nonneg n) (by omega)).mp hpow
    exact le_trans (by exact_mod_cast hsup) hTB

/-! ### Removing zero evaluation -/

/-- `Q(z) = 0` forces `P(z) = 0` within the height bound: otherwise the
nonzero integer `A` has `v_2(A) ≥ V > log_2 |A|`. -/
theorem polyP_zero_of_polyQ_zero (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ)
    (hr : IsCertificate ε n r) (hR : (supNorm r : ℝ) ≤ heightB n)
    (hQ : (polyQ n r).eval zPoint = 0) : (polyP ε n r).eval zPoint = 0 := by
  obtain ⟨A, hA⟩ := (int_pair ε n r).1
  have hprec := prec_bound ε n r hr
  rw [hQ, mul_zero, ← hA, Rat.cast_zero, zero_mul, zero_sub, norm_neg, Rat.cast_intCast] at hprec
  have hdvd : ((2 : ℕ) : ℤ) ^ precV n ∣ A := by
    rw [← Padic.norm_int_le_pow_iff_dvd]; exact_mod_cast hprec
  have hheight := (height_bound ε n r).1
  rw [← hA] at hheight
  have h3 : (0 : ℝ) < 3 ^ expE n := by positivity
  have hAreal : |(A : ℝ)| < 2 ^ precV n := by
    have h1 : |(A : ℝ)| ≤ 5 * supNorm r * 3 ^ expE n := by exact_mod_cast hheight
    have h2 : 5 * (supNorm r : ℝ) * 3 ^ expE n ≤ 5 * heightB n * 3 ^ expE n := by gcongr
    have h4 : (2 : ℝ) ^ (112 * n ^ 2 + 73 * n + 7) ≤ 2 ^ precV n :=
      pow_le_pow_right₀ (by norm_num) (by rw [precV]; nlinarith)
    linarith [key_bound n]
  have hA0 : A = 0 := by
    by_contra hne
    have := Int.le_of_dvd (abs_pos.mpr hne) ((dvd_abs _ _).mpr hdvd)
    have : ((2 : ℕ) : ℝ) ^ precV n ≤ |(A : ℝ)| := by exact_mod_cast this
    push_cast at this
    linarith
  rw [hA0, Int.cast_zero] at hA
  have h3' : (3 : ℚ) ^ expE n ≠ 0 := by positivity
  exact (mul_eq_zero.mp hA.symm).resolve_left h3'

/-- The integer polynomial `R(T) = ∑ r_k T^k`. -/
noncomputable def polyR {m : ℕ} (r : Fin m → ℤ) : ℤ[X] := ∑ k : Fin m, C (r k) * X ^ (k : ℕ)

theorem polyR_coeff {m : ℕ} (r : Fin m → ℤ) (j : ℕ) :
    (polyR r).coeff j = if h : j < m then r ⟨j, h⟩ else 0 := by
  rw [polyR, Polynomial.finsetSum_coeff]
  simp only [Polynomial.coeff_C_mul_X_pow]
  split_ifs with h
  · rw [Finset.sum_eq_single ⟨j, h⟩]
    · simp
    · intro k _ hk
      rw [ite_eq_right]
      intro hj; exact hk (Fin.ext hj.symm)
    · simp
  · refine Finset.sum_eq_zero fun k _ => ?_
    rw [ite_eq_right]
    intro hj; exact absurd (hj ▸ k.isLt) h

theorem abs_polyR_coeff_le {m : ℕ} (r : Fin m → ℤ) (j : ℕ) : |(polyR r).coeff j| ≤ supNorm r := by
  rw [polyR_coeff]
  split_ifs with h
  · have := abs_r_le r ⟨j, h⟩
    exact_mod_cast this
  · simp

theorem polyR_eq_zero {m : ℕ} (r : Fin m → ℤ) (h : polyR r = 0) : r = 0 := by
  funext k
  have := congrArg (fun p => Polynomial.coeff p k) h
  rw [polyR_coeff, Polynomial.coeff_zero] at this
  simpa using this

theorem natDegree_polyR_lt {m : ℕ} (r : Fin m → ℤ) (hm : 1 ≤ m) : (polyR r).natDegree < m := by
  rw [Nat.lt_iff_le_pred hm, Polynomial.natDegree_le_iff_coeff_eq_zero]
  intro j hj
  rw [polyR_coeff]
  split_ifs
  · omega
  · rfl

theorem polyQ_coeff (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (j : ℕ) :
    (polyQ n r).coeff j = ((polyR r).coeff j : ℚ) * qBase ^ (j * (8 * n)) := by
  rw [polyQ, Polynomial.finsetSum_coeff, polyR_coeff]
  simp only [Polynomial.coeff_C_mul_X_pow]
  split_ifs with h
  · rw [Finset.sum_eq_single ⟨j, h⟩]
    · simp
    · intro k _ hk
      rw [ite_eq_right]
      intro hj; exact hk (Fin.ext hj.symm)
    · simp
  · rw [Int.cast_zero, zero_mul]
    refine Finset.sum_eq_zero fun k _ => ?_
    rw [ite_eq_right]
    intro hj; exact absurd (hj ▸ k.isLt) h

theorem eval_polyQ_root (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    ((polyR r).map (Int.castRingHom ℚ)).eval (qBase ^ (8 * n) * zPoint) = (polyQ n r).eval zPoint := by
  rw [eval_polyQ, polyR, Polynomial.map_sum, Polynomial.eval_finsetSum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Polynomial.map_mul, Polynomial.map_pow, Polynomial.map_C, Polynomial.map_X, Polynomial.eval_mul,
    Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X, mul_pow, ← pow_mul,
    mul_comm (8 * n)]
  simp

/-- `a = 2^(3M+7)` and `b = 3^(2M+5)`, with `t = q^M z = a/b`. -/
theorem t_eq (n : ℕ) :
    qBase ^ (8 * n) * zPoint = ((2 ^ (24 * n + 7) : ℤ) : ℚ) / ((3 ^ (16 * n + 5) : ℤ) : ℚ) := by
  rw [qBase_pow, zPoint]
  push_cast
  rw [show 3 * (8 * n) = 24 * n by ring, show 2 * (8 * n) = 16 * n by ring, pow_add, pow_add]
  field_simp
  ring

theorem a_lt_b (n : ℕ) : (2 : ℤ) ^ (24 * n + 7) < 3 ^ (16 * n + 5) := by
  rw [pow_add, pow_add, pow_mul, pow_mul]
  have h1 : ((2 : ℤ) ^ 24) ^ n ≤ (3 ^ 16) ^ n := pow_le_pow_left₀ (by norm_num) (by norm_num) _
  have h2 : (0 : ℤ) < (2 ^ 24) ^ n := by positivity
  nlinarith

/-- The primitive linear factor `bT - a`. -/
noncomputable def linPoly (n : ℕ) : ℤ[X] := C (3 ^ (16 * n + 5)) * X - C (2 ^ (24 * n + 7))

theorem linPoly_isPrimitive (n : ℕ) : (linPoly n).IsPrimitive := by
  intro c hc
  rw [Polynomial.C_dvd_iff_dvd_coeff] at hc
  have h1 := hc 1
  have h0 := hc 0
  simp only [linPoly, Polynomial.coeff_sub, Polynomial.coeff_C_mul, Polynomial.coeff_X_one,
    Polynomial.coeff_X_zero, Polynomial.coeff_C, mul_one, mul_zero] at h1 h0
  norm_num at h1 h0
  have hcop : IsCoprime ((3 : ℤ) ^ (16 * n + 5)) (2 ^ (24 * n + 7)) :=
    IsCoprime.pow (Int.isCoprime_iff_gcd_eq_one.mpr (by norm_num))
  exact hcop.isUnit_of_dvd' h1 h0

theorem linPoly_natDegree (n : ℕ) : (linPoly n).natDegree = 1 := by
  rw [linPoly, Polynomial.natDegree_sub_C, Polynomial.natDegree_C_mul_X _ (by positivity)]

theorem linPoly_coeff_succ (n : ℕ) (S : ℤ[X]) (k : ℕ) :
    (linPoly n * S).coeff (k + 1) = 3 ^ (16 * n + 5) * S.coeff k - 2 ^ (24 * n + 7) * S.coeff (k + 1) := by
  rw [linPoly, sub_mul, mul_assoc, Polynomial.coeff_sub, Polynomial.coeff_C_mul, Polynomial.coeff_C_mul,
    Polynomial.coeff_X_mul]

theorem linPoly_coeff_zero (n : ℕ) (S : ℤ[X]) :
    (linPoly n * S).coeff 0 = - 2 ^ (24 * n + 7) * S.coeff 0 := by
  rw [linPoly, sub_mul, mul_assoc, Polynomial.coeff_sub, Polynomial.coeff_C_mul, Polynomial.coeff_C_mul,
    Polynomial.coeff_X_mul_zero]
  ring

/-- Gauss's lemma: a zero of `R` at `t = a/b` gives `R = (bT - a) S` in `ℤ[T]`. -/
theorem linPoly_dvd (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (hQ : (polyQ n r).eval zPoint = 0) :
    linPoly n ∣ polyR r := by
  rw [Polynomial.IsPrimitive.Int.dvd_iff_map_cast_dvd_map_cast _ _ (linPoly_isPrimitive n)]
  have hroot : (X - C (qBase ^ (8 * n) * zPoint)) ∣ (polyR r).map (Int.castRingHom ℚ) := by
    rw [Polynomial.dvd_iff_isRoot, Polynomial.IsRoot, eval_polyQ_root, hQ]
  have hb : ((3 ^ (16 * n + 5) : ℤ) : ℚ) ≠ 0 := by positivity
  have hmap : (linPoly n).map (Int.castRingHom ℚ) =
      C ((3 ^ (16 * n + 5) : ℤ) : ℚ) * (X - C (qBase ^ (8 * n) * zPoint)) := by
    rw [linPoly, t_eq, Polynomial.map_sub, Polynomial.map_mul, Polynomial.map_C, Polynomial.map_C,
      Polynomial.map_X, mul_sub, ← Polynomial.C_mul, mul_div_cancel₀ _ hb]
    simp
  rw [hmap, (Polynomial.isUnit_C.mpr (IsUnit.mk0 _ hb)).mul_left_dvd]
  exact hroot

theorem polyLin_coeff_succ (c a : ℚ) (p : ℚ[X]) (k : ℕ) :
    ((C c * X - C a) * p).coeff (k + 1) = c * p.coeff k - a * p.coeff (k + 1) := by
  rw [sub_mul, mul_assoc, Polynomial.coeff_sub, Polynomial.coeff_C_mul, Polynomial.coeff_C_mul,
    Polynomial.coeff_X_mul]

theorem polyLin_coeff_zero (c a : ℚ) (p : ℚ[X]) :
    ((C c * X - C a) * p).coeff 0 = -a * p.coeff 0 := by
  rw [sub_mul, mul_assoc, Polynomial.coeff_sub, Polynomial.coeff_C_mul, Polynomial.coeff_C_mul,
    Polynomial.coeff_X_mul_zero]
  ring

theorem coeff_lin_mul_succ (c a : ℚ) (H : PowerSeries ℚ) (k : ℕ) :
    PowerSeries.coeff (k + 1) (((C c * X - C a : ℚ[X]) : PowerSeries ℚ) * H) =
      c * PowerSeries.coeff k H - a * PowerSeries.coeff (k + 1) H := by
  rw [Polynomial.coe_sub, Polynomial.coe_mul, Polynomial.coe_C, Polynomial.coe_X, Polynomial.coe_C,
    sub_mul, mul_assoc, map_sub, PowerSeries.coeff_C_mul, PowerSeries.coeff_C_mul,
    PowerSeries.coeff_succ_X_mul]

theorem coeff_lin_mul_zero (c a : ℚ) (H : PowerSeries ℚ) :
    PowerSeries.coeff 0 (((C c * X - C a : ℚ[X]) : PowerSeries ℚ) * H) =
      -a * PowerSeries.coeff 0 H := by
  rw [Polynomial.coe_sub, Polynomial.coe_mul, Polynomial.coe_C, Polynomial.coe_X, Polynomial.coe_C,
    sub_mul, mul_assoc, map_sub, PowerSeries.coeff_C_mul, PowerSeries.coeff_C_mul,
    PowerSeries.coeff_zero_X_mul]
  ring

/-- Telescoping: when `c z = a`, the value at `z` of the truncation of
`(cX - a) H` below degree `N+1` is `-a [X^N]H z^N`. -/
theorem sum_lin_mul (c a : ℚ) (hca : c * zPoint = a) (H : PowerSeries ℚ) (N : ℕ) :
    ∑ m ∈ Finset.range (N + 1),
        PowerSeries.coeff m (((C c * X - C a : ℚ[X]) : PowerSeries ℚ) * H) * zPoint ^ m =
      -a * PowerSeries.coeff N H * zPoint ^ N := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ, ih, coeff_lin_mul_succ, ← hca]; ring

theorem supNorm_pos {m : ℕ} (r : Fin m → ℤ) (hr : r ≠ 0) : 0 < supNorm r := by
  obtain ⟨k, hk⟩ := Function.ne_iff.mp hr
  have h1 : 0 < (r k).natAbs := Int.natAbs_pos.mpr hk
  exact lt_of_lt_of_le h1 (Finset.le_sup (f := fun k => (r k).natAbs) (Finset.mem_univ k))

/-- One repair step: if `Q(z) = 0`, dividing by `bT - a` gives a nonzero
certificate of smaller degree and no greater norm. -/
theorem descent_step (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) (r : Fin (2 * n + 1) → ℤ)
    (hr : IsCertificate ε n r) (hr0 : r ≠ 0) (hR : (supNorm r : ℝ) ≤ heightB n)
    (hQ : (polyQ n r).eval zPoint = 0) :
    ∃ s : Fin (2 * n + 1) → ℤ, IsCertificate ε n s ∧ s ≠ 0 ∧ supNorm s ≤ supNorm r ∧
      (polyR s).natDegree < (polyR r).natDegree := by
  have hP := polyP_zero_of_polyQ_zero ε n r hr hR hQ
  obtain ⟨S, hS⟩ := linPoly_dvd n r hQ
  have hR0 : polyR r ≠ 0 := fun h => hr0 (polyR_eq_zero r h)
  have hS0 : S ≠ 0 := by
    rintro rfl
    rw [mul_zero] at hS
    exact hR0 hS
  have hlin0 : linPoly n ≠ 0 := by
    intro h
    have := linPoly_natDegree n
    rw [h, Polynomial.natDegree_zero] at this
    exact absurd this (by norm_num)
  have hdeg : (polyR r).natDegree = 1 + S.natDegree := by
    rw [hS, Polynomial.natDegree_mul hlin0 hS0, linPoly_natDegree]
  have hdegR := natDegree_polyR_lt r (by omega)
  set s : Fin (2 * n + 1) → ℤ := fun k => S.coeff k with hs
  have hsS : polyR s = S := by
    ext j
    rw [polyR_coeff]
    split_ifs with h
    · rfl
    · exact (Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)).symm
  have hrec : ∀ k, (polyR r).coeff (k + 1) =
      3 ^ (16 * n + 5) * S.coeff k - 2 ^ (24 * n + 7) * S.coeff (k + 1) := fun k => by
    rw [hS, linPoly_coeff_succ]
  have hrec0 : (polyR r).coeff 0 = -2 ^ (24 * n + 7) * S.coeff 0 := by
    rw [hS, linPoly_coeff_zero]
  have hab := a_lt_b n
  have hb : (0 : ℤ) < 3 ^ (16 * n + 5) := by positivity
  have hR' : (0 : ℤ) ≤ supNorm r := Nat.cast_nonneg _
  have hbound : ∀ j k, S.natDegree + 1 ≤ k + j → |S.coeff k| ≤ supNorm r := by
    intro j
    induction j with
    | zero =>
      intro k hk
      rw [Polynomial.coeff_eq_zero_of_natDegree_lt (by omega), abs_zero]
      exact hR'
    | succ j ih =>
      intro k hk
      by_cases hkN : S.natDegree < k
      · rw [Polynomial.coeff_eq_zero_of_natDegree_lt hkN, abs_zero]; exact hR'
      · have h1 := ih (k + 1) (by omega)
        have h2 := abs_polyR_coeff_le r (k + 1)
        have h3 := hrec k
        have hkey : (3 : ℤ) ^ (16 * n + 5) * |S.coeff k| ≤ 3 ^ (16 * n + 5) * supNorm r := by
          calc (3 : ℤ) ^ (16 * n + 5) * |S.coeff k| = |3 ^ (16 * n + 5) * S.coeff k| := by
                rw [abs_mul, abs_of_pos hb]
            _ = |(polyR r).coeff (k + 1) + 2 ^ (24 * n + 7) * S.coeff (k + 1)| := by
                rw [h3]; ring_nf
            _ ≤ |(polyR r).coeff (k + 1)| + |2 ^ (24 * n + 7) * S.coeff (k + 1)| := abs_add_le _ _
            _ ≤ supNorm r + 2 ^ (24 * n + 7) * supNorm r := by
                rw [abs_mul, abs_of_pos (show (0 : ℤ) < 2 ^ (24 * n + 7) by positivity)]
                gcongr
            _ = (1 + 2 ^ (24 * n + 7)) * supNorm r := by ring
            _ ≤ 3 ^ (16 * n + 5) * supNorm r := mul_le_mul_of_nonneg_right (by omega) hR'
        exact le_of_mul_le_mul_left hkey hb
  refine ⟨s, ?_, ?_, ?_, ?_⟩
  · -- the repaired vector solves the same local equations
    set c : ℚ := ((3 ^ (16 * n + 5) : ℤ) : ℚ) * qBase ^ (8 * n) with hc
    set a : ℚ := ((2 ^ (24 * n + 7) : ℤ) : ℚ) with ha
    have hpoly : polyQ n r = (C c * X - C a) * polyQ n s := by
      ext j
      rcases j with _ | k
      · rw [polyLin_coeff_zero, polyQ_coeff, polyQ_coeff, hsS, hrec0, ha]
        push_cast; ring
      · rw [polyLin_coeff_succ, polyQ_coeff, polyQ_coeff, polyQ_coeff, hsS, hrec k, hc, ha]
        push_cast; ring
    have hca : c * zPoint = a := by
      have h := t_eq n
      have hb' : ((3 ^ (16 * n + 5) : ℤ) : ℚ) ≠ 0 := by positivity
      rw [hc, mul_assoc, h, mul_div_cancel₀ _ hb']
    have ha0 : a ≠ 0 := by rw [ha]; positivity
    set H := (polyQ n s : PowerSeries ℚ) * seriesF ε with hH
    have hQF : (polyQ n r : PowerSeries ℚ) * seriesF ε =
        ((C c * X - C a : ℚ[X]) : PowerSeries ℚ) * H := by
      rw [hpoly, Polynomial.coe_mul, mul_assoc]
    have hM : PowerSeries.coeff (8 * n) H = 0 := by
      have h := sum_lin_mul c a hca H (8 * n)
      rw [← hQF, ← eval_trunc, ← polyP, hP] at h
      have hz : zPoint ^ (8 * n) ≠ 0 := pow_ne_zero _ zPoint_pos.ne'
      have := h.symm
      rw [mul_assoc, mul_eq_zero, mul_eq_zero, neg_eq_zero] at this
      tauto
    have hcoeffs : ∀ i ≤ n, PowerSeries.coeff (8 * n + i) H = 0 := by
      intro i
      induction i with
      | zero => intro _; exact hM
      | succ i ih =>
        intro hi
        have h1 := (isCertificate_iff ε n r).mp hr i (by omega)
        rw [hQF, show 8 * n + 1 + i = (8 * n + i) + 1 by omega, coeff_lin_mul_succ,
          ih (by omega), mul_zero, zero_sub, neg_eq_zero] at h1
        rw [show 8 * n + (i + 1) = 8 * n + i + 1 by omega]
        exact (mul_eq_zero.mp h1).resolve_left ha0
    rw [isCertificate_iff]
    intro i hi
    rw [← hH, show 8 * n + 1 + i = 8 * n + (i + 1) by omega]
    exact hcoeffs (i + 1) hi
  · intro h0
    apply hS0
    rw [← hsS, h0]
    simp [polyR]
  · refine Finset.sup_le fun k _ => ?_
    have h := hbound (2 * n + 1) k (by omega)
    have h' : ((S.coeff k).natAbs : ℤ) ≤ supNorm r := by rw [Int.natCast_natAbs]; exact h
    exact_mod_cast h'
  · rw [hsS]; omega

/-- Repeating the repair terminates with `Q(z) ≠ 0`. -/
theorem exists_nonzero_eval (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) (D : ℕ) :
    ∀ r : Fin (2 * n + 1) → ℤ, (polyR r).natDegree = D → IsCertificate ε n r → r ≠ 0 →
      (supNorm r : ℝ) ≤ heightB n →
      ∃ r' : Fin (2 * n + 1) → ℤ, IsCertificate ε n r' ∧ 0 < supNorm r' ∧
        (supNorm r' : ℝ) ≤ heightB n ∧ (polyQ n r').eval zPoint ≠ 0 := by
  induction D using Nat.strong_induction_on with
  | _ D ih =>
    intro r hD hr hr0 hR
    by_cases hQ : (polyQ n r).eval zPoint = 0
    · obtain ⟨s, hs, hs0, hsR, hsD⟩ := descent_step ε n hn r hr hr0 hR hQ
      exact ih _ (hD ▸ hsD) s rfl hs hs0 (le_trans (by exact_mod_cast hsR) hR)
    · exact ⟨r, hr, supNorm_pos r hr0, hR, hQ⟩

theorem short_nonzero (ε : ℕ → Bool) : shortNonzero ε := by
  intro n hn
  obtain ⟨r, hr, hr0, hR⟩ := exists_short ε n hn
  exact exists_nonzero_eval ε n hn _ r rfl hr hr0 hR

/-! ### The certified pair and gcd division -/

theorem certified_pair (ε : ℕ → Bool) : certifiedPair ε := by
  intro n _ r hr
  obtain ⟨A, hA⟩ := (int_pair ε n r).1
  obtain ⟨B, hB⟩ := (int_pair ε n r).2
  refine ⟨A, B, hA, hB, ?_, ?_⟩
  · have h := height_bound ε n r
    rw [← hA, ← hB] at h
    have hA' : |A| ≤ 5 * (supNorm r : ℤ) * 3 ^ expE n := by exact_mod_cast h.1
    have hB' : |B| ≤ 5 * (supNorm r : ℤ) * 3 ^ expE n := by exact_mod_cast h.2
    exact max_le hA' hB'
  · have h := prec_bound ε n r hr
    rw [← hA, ← hB] at h
    simpa only [Rat.cast_intCast] using h

theorem gcd_saving (ε : ℕ → Bool) : gcdSaving ε := by
  intro n _ r hr hR A B hA hB hAB g hg
  have hg0 : 0 < g := by rw [hg]; exact Int.gcd_pos_iff.mpr hAB
  have hgA : (g : ℤ) ∣ A := by rw [hg]; exact Int.gcd_dvd_left A B
  have hgB : (g : ℤ) ∣ B := by rw [hg]; exact Int.gcd_dvd_right A B
  have hgR : (0 : ℝ) < g := by exact_mod_cast hg0
  have hgR' : ((g : ℤ) : ℝ) ≠ 0 := by exact_mod_cast hg0.ne'
  have hBpos := heightB_pos n
  set H := 5 * heightB n * 3 ^ expE n with hHdef
  have hHpos : 0 < H := by positivity
  refine ⟨hg0, hgA, hgB, ?_, ?_, ?_⟩
  · -- the divided height
    have h := height_bound ε n r
    rw [← hA, ← hB] at h
    have hA' : |(A : ℝ)| ≤ H := by
      have : |A| ≤ 5 * (supNorm r : ℤ) * 3 ^ expE n := by exact_mod_cast h.1
      have : |(A : ℝ)| ≤ 5 * (supNorm r : ℝ) * 3 ^ expE n := by exact_mod_cast this
      have : 5 * (supNorm r : ℝ) * 3 ^ expE n ≤ H := by rw [hHdef]; gcongr
      linarith
    have hB' : |(B : ℝ)| ≤ H := by
      have : |B| ≤ 5 * (supNorm r : ℤ) * 3 ^ expE n := by exact_mod_cast h.2
      have : |(B : ℝ)| ≤ 5 * (supNorm r : ℝ) * 3 ^ expE n := by exact_mod_cast this
      have : 5 * (supNorm r : ℝ) * 3 ^ expE n ≤ H := by rw [hHdef]; gcongr
      linarith
    rw [Int.cast_max, Int.cast_abs, Int.cast_abs, Int.cast_div hgA hgR', Int.cast_div hgB hgR',
      abs_div, abs_div, Int.cast_natCast, abs_of_pos hgR]
    exact max_le (div_le_div_of_nonneg_right hA' hgR.le) (div_le_div_of_nonneg_right hB' hgR.le)
  · -- the divided precision
    have hprec := prec_bound ε n r hr
    rw [← hA, ← hB, Rat.cast_intCast, Rat.cast_intCast] at hprec
    have hgp : ((g : ℕ) : ℚ_[2]) ≠ 0 := by exact_mod_cast hg0.ne'
    have hsplit : (B : ℚ_[2]) * valueF2 ε - (A : ℚ_[2]) =
        ((g : ℕ) : ℚ_[2]) * (((B / g : ℤ) : ℚ_[2]) * valueF2 ε - ((A / g : ℤ) : ℚ_[2])) := by
      have e1 : (A : ℚ_[2]) = ((g : ℕ) : ℚ_[2]) * ((A / g : ℤ) : ℚ_[2]) := by
        rw [show ((g : ℕ) : ℚ_[2]) = (((g : ℤ)) : ℚ_[2]) by push_cast; rfl, ← Int.cast_mul,
          Int.mul_ediv_cancel' hgA]
      have e2 : (B : ℚ_[2]) = ((g : ℕ) : ℚ_[2]) * ((B / g : ℤ) : ℚ_[2]) := by
        rw [show ((g : ℕ) : ℚ_[2]) = (((g : ℤ)) : ℚ_[2]) by push_cast; rfl, ← Int.cast_mul,
          Int.mul_ediv_cancel' hgB]
      rw [mul_sub, ← mul_assoc, ← e1, ← e2]
    have hnorm : ‖((g : ℕ) : ℚ_[2])‖ = (2 : ℝ) ^ (-(padicValNat 2 g : ℤ)) := by
      rw [Padic.norm_eq_zpow_neg_valuation hgp, Padic.valuation_natCast]; norm_num
    rw [hsplit, norm_mul, hnorm] at hprec
    have h2pos : (0 : ℝ) < 2 ^ (-(padicValNat 2 g : ℤ)) := by positivity
    rw [show -((precV n : ℤ) - padicValNat 2 g) = -(precV n : ℤ) - (-(padicValNat 2 g : ℤ)) by ring,
      zpow_sub₀ (by norm_num), le_div_iff₀ h2pos, mul_comm]
    exact hprec
  · -- the saving does not decrease
    have hv : (padicValNat 2 g : ℝ) ≤ Real.logb 2 g := by
      rw [Real.le_logb_iff_rpow_le (by norm_num) hgR, Real.rpow_natCast]
      exact_mod_cast Nat.le_of_dvd hg0 pow_padicValNat_dvd
    rw [Real.logb_div hHpos.ne' hgR.ne']
    linarith

theorem claim : statement := fun ε =>
  ⟨summable_termF2 ε, certified_pair ε, short_nonzero ε, saving_bound, gcd_saving ε⟩

end Collatz.L4470
