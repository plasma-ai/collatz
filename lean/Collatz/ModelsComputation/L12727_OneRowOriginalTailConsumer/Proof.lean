/-
Collatz/ModelsComputation/L12727_OneRowOriginalTailConsumer/Proof.lean -- proof
of claim L12727.

Wiki claim: wiki/theory/models_computation/burst_compression/L12727_one_row_original_tail_consumer
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Exact tail: the term of degree `M+i` of `Q_r F` is `q^(Λ+Mi) z^(M+i) m_i(r)`
  with `Λ = binom(M,2)+C_M` (`tailTerm_eq`), so the vanished equations remove
  the terms of degrees `M+1, …, M+n` (`tailTerm_vanish`).
* Later terms: `Φ(h+1)-Φ(h) = h + ε_(M+h) ≥ 1-n` for `h ≥ 1-n` (`phi_succ`,
  `phi_step_ge`), so `v2(m_(n+1+j)(r)) ≥ b(r) + 3(1-n)j` (`norm_mval_le`) and
  the term of degree `M+n+1+j` has norm at most `c ρ^(n+1) 2^(-b) 2^(-(21n+10)j)`
  (`norm_tailTerm_later`), against the exact norm of the first term
  (`norm_tailTerm_first`); the certificate makes the first strictly larger.
* The tail converges in `ℚ_[2]` (`hasSum_uTerm`); removing the first `M+1`
  terms leaves `Q_r(z) F_2(z) - P_r(z)` (`hasSum_tailValue`), and the ultrametric
  inequality gives its norm and nonvanishing (`firstTail_proof`).
* Consumer: the row `r = 9^D R(q)` kills `m_1, …, m_n` since `TR = 0` and
  `Φ ≥ 0` (`killing_of_inBody`); the price of claim L9981 gives an integral
  original pair `(a, b)` of norm-precision `V + 3n(n-1)/2` and height at most
  `5H 3^(E+2t) q^(n^2)`, with `bF - a` a unit multiple of the nonzero tail. A
  rational `F_2(z) = u/v` makes `va - ub` a nonzero integer of 2-adic size
  `≤ 2^(-V')` and absolute size `≤ (|u|+|v|)` times the height, so the surplus
  bound is at most `log2(|u|+|v|)` at every certified order, against its
  tending to infinity (`consumer_proof`).
-/
import Collatz.ModelsComputation.L12727_OneRowOriginalTailConsumer.Statement
import Collatz.ModelsComputation.L9981_CoefficientProfileConditionalPrice.Proof

namespace Collatz.L12727

open Polynomial
open Collatz.L4471 (qBase zPoint prefixCount coeffA seriesF prefixCount_succ qBase_ne_zero)
open Collatz.L9978 (polyQ polyP twoAdicF intRow basisCoeff coeff_QF uTerm hasSum_uTerm
  eval_polyP_sum norm_qBase norm_zPoint)

/-! ### The exponent `Φ` -/

theorem tri_add (M h : ℤ) : (M + h) * (M + h - 1) / 2 = M * (M - 1) / 2 + M * h + h * (h - 1) / 2 := by
  obtain ⟨x, hx⟩ : Even (M * (M - 1)) := by
    have := Int.even_mul_pred_self M
    exact this
  obtain ⟨y, hy⟩ : Even (h * (h - 1)) := Int.even_mul_pred_self h
  have e : (M + h) * (M + h - 1) = M * (M - 1) + h * (h - 1) + 2 * (M * h) := by ring
  rw [e, hx, hy]
  generalize M * h = w
  omega

theorem phi_succ (ε : ℕ → Bool) (n : ℕ) (h : ℤ) (hh : -((8 * n : ℕ) : ℤ) ≤ h) :
    phi ε n (h + 1) = phi ε n h + h + ((ε (((8 * n : ℕ) : ℤ) + h).toNat).toNat : ℤ) := by
  have hnn : ((((8 * n : ℕ) : ℤ) + (h + 1)).toNat) = (((8 * n : ℕ) : ℤ) + h).toNat + 1 := by
    omega
  obtain ⟨y, hy⟩ : Even (h * (h - 1)) := Int.even_mul_pred_self h
  have e : (h + 1) * (h + 1 - 1) = h * (h - 1) + 2 * h := by ring
  have h1 : (h + 1) * (h + 1 - 1) / 2 = h * (h - 1) / 2 + h := by
    rw [e, hy]; omega
  unfold phi
  rw [h1, hnn, prefixCount_succ]
  push_cast
  ring

theorem prefixCount_add_le (ε : ℕ → Bool) (a g : ℕ) :
    prefixCount ε (a + g) ≤ prefixCount ε a + g := by
  induction g with
  | zero => simp
  | succ g ih =>
    rw [← add_assoc, prefixCount_succ]
    have : (ε (a + g)).toNat ≤ 1 := by cases ε (a + g) <;> simp
    omega

theorem prefixCount_mono (ε : ℕ → Bool) {a b : ℕ} (hab : a ≤ b) :
    prefixCount ε a ≤ prefixCount ε b := by
  unfold prefixCount
  exact Finset.sum_le_sum_of_subset (Finset.range_subset_range.mpr hab)

theorem phi_nonneg (ε : ℕ → Bool) (n : ℕ) (h : ℤ) (hh : -((8 * n : ℕ) : ℤ) ≤ h) :
    0 ≤ phi ε n h := by
  obtain ⟨y, hy⟩ : Even (h * (h - 1)) := Int.even_mul_pred_self h
  unfold phi
  rcases le_or_gt 0 h with h0 | h0
  · have hy0 : 0 ≤ y := by
      have : 0 ≤ h * (h - 1) := by
        rcases eq_or_lt_of_le h0 with h' | h'
        · rw [← h']; simp
        · exact mul_nonneg h0 (by omega)
      omega
    have hm := prefixCount_mono ε (a := 8 * n) (b := (((8 * n : ℕ) : ℤ) + h).toNat) (by omega)
    have : h * (h - 1) / 2 = y := by rw [hy]; omega
    rw [this]
    omega
  · obtain ⟨g, hg⟩ : ∃ g : ℕ, h = -(g : ℤ) := ⟨h.natAbs, by omega⟩
    have hle := prefixCount_add_le ε (8 * n - g) g
    have e1 : 8 * n - g + g = 8 * n := by omega
    rw [e1] at hle
    have hn : (((8 * n : ℕ) : ℤ) + h).toNat = 8 * n - g := by omega
    have hyg : y = (g : ℤ) * (g + 1) / 2 + 0 := by
      have : h * (h - 1) = (g : ℤ) * (g + 1) := by rw [hg]; ring
      rw [this] at hy
      omega
    have hg1 : 1 ≤ g := by omega
    have : h * (h - 1) / 2 = y := by rw [hy]; omega
    rw [this, hn]
    have h2 : 2 * (g : ℤ) ≤ 2 * y := by
      rw [hy] at this
      have : (g : ℤ) * (g + 1) = (g : ℤ) * g + g := by ring
      nlinarith [hy, (by exact_mod_cast hg1 : (1 : ℤ) ≤ g)]
    omega

theorem phi_step_ge (ε : ℕ → Bool) (n : ℕ) (h : ℤ) (hh : 1 - (n : ℤ) ≤ h) :
    phi ε n h + (1 - n) ≤ phi ε n (h + 1) := by
  rw [phi_succ ε n h (by omega)]
  have : (0 : ℤ) ≤ ((ε (((8 * n : ℕ) : ℤ) + h).toNat).toNat : ℤ) := by positivity
  omega

/-! ### The exact tail -/

theorem nat_tri (j : ℕ) : ((j * (j - 1) / 2 : ℕ) : ℤ) = (j : ℤ) * ((j : ℤ) - 1) / 2 := by
  rcases j with _ | j
  · simp
  · rw [Nat.add_sub_cancel, Int.natCast_div]
    push_cast
    ring_nf

/-- `Λ = binom(M,2) + C_M` for `M = 8n`. -/
def lam (ε : ℕ → Bool) (n : ℕ) : ℕ := 8 * n * (8 * n - 1) / 2 + prefixCount ε (8 * n)

theorem coeffA_eq (ε : ℕ → Bool) (n i k : ℕ) (hi : 1 ≤ i) (hk : k ≤ 2 * n) :
    qBase ^ (k * (8 * n)) * coeffA ε (8 * n + i - k) =
      qBase ^ (lam ε n + 8 * n * i) * qBase ^ phi ε n ((i : ℤ) - k) := by
  have hq := qBase_ne_zero
  have hj : ((8 * n + i - k : ℕ) : ℤ) = ((8 * n : ℕ) : ℤ) + ((i : ℤ) - k) := by
    push_cast [Nat.cast_sub (by omega : k ≤ 8 * n + i)]; ring
  have hexp : ((k * (8 * n) + ((8 * n + i - k) * (8 * n + i - k - 1) / 2 +
      prefixCount ε (8 * n + i - k)) : ℕ) : ℤ) =
      ((lam ε n + 8 * n * i : ℕ) : ℤ) + phi ε n ((i : ℤ) - k) := by
    have h1 : (((8 * n + i - k) * (8 * n + i - k - 1) / 2 : ℕ) : ℤ) =
        ((8 * n : ℕ) : ℤ) * (((8 * n : ℕ) : ℤ) - 1) / 2 + ((8 * n : ℕ) : ℤ) * ((i : ℤ) - k) +
          ((i : ℤ) - k) * (((i : ℤ) - k) - 1) / 2 := by
      rw [nat_tri, hj, tri_add]
    have h3 : ((8 * n * (8 * n - 1) / 2 : ℕ) : ℤ) =
        ((8 * n : ℕ) : ℤ) * (((8 * n : ℕ) : ℤ) - 1) / 2 := nat_tri (8 * n)
    have hnn : ((((8 * n : ℕ) : ℤ) + ((i : ℤ) - k)).toNat) = 8 * n + i - k := by omega
    unfold phi lam
    rw [hnn]
    simp only [Nat.cast_add, Nat.cast_mul]
    rw [h1, h3]
    push_cast
    ring
  rw [coeffA, ← pow_add]
  have hz : qBase ^ (lam ε n + 8 * n * i) * qBase ^ phi ε n ((i : ℤ) - k) =
      qBase ^ (((lam ε n + 8 * n * i : ℕ) : ℤ) + phi ε n ((i : ℤ) - k)) := by
    rw [zpow_add₀ hq, zpow_natCast]
  rw [hz, ← hexp, zpow_natCast]

theorem tailTerm_eq (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (i : ℕ) (hi : 1 ≤ i) :
    tailTerm ε n r (8 * n + i) =
      qBase ^ (lam ε n + 8 * n * i) * zPoint ^ (8 * n + i) * mval ε n r i := by
  unfold tailTerm mval
  rw [coeff_QF, Finset.sum_mul, Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  have hk : (k : ℕ) ≤ 2 * n := by omega
  have hk' : (k : ℕ) ≤ 8 * n + i := by omega
  rw [basisCoeff, ite_eq_left hk', intRow]
  have := coeffA_eq ε n i k hi hk
  rw [mul_assoc (r k : ℚ), this]
  ring

theorem tailTerm_vanish (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (hk : killing ε n r)
    (m : ℕ) (h1 : 8 * n < m) (h2 : m ≤ 8 * n + n) : tailTerm ε n r m = 0 := by
  obtain ⟨i, rfl⟩ : ∃ i, m = 8 * n + i := ⟨m - 8 * n, by omega⟩
  rw [tailTerm_eq ε n r i (by omega), hk i (by omega) (by omega), mul_zero]

/-! ### Norms of the terms -/

theorem norm_q_zpow (φ : ℤ) : ‖((qBase ^ φ : ℚ) : ℚ_[2])‖ = (2 : ℝ) ^ (-(3 * φ)) := by
  push_cast
  rw [norm_zpow, norm_qBase]
  have : (1 / 8 : ℝ) = (2 : ℝ) ^ (-3 : ℤ) := by norm_num
  rw [this, ← zpow_mul]
  ring_nf

theorem norm_q_pow (N : ℕ) : ‖((qBase ^ N : ℚ) : ℚ_[2])‖ = (2 : ℝ) ^ (-(3 * (N : ℤ))) := by
  have := norm_q_zpow (N : ℤ)
  rwa [zpow_natCast] at this

theorem norm_z_pow (N : ℕ) : ‖((zPoint ^ N : ℚ) : ℚ_[2])‖ = (2 : ℝ) ^ (-(7 * (N : ℤ))) := by
  push_cast
  rw [norm_pow, norm_zPoint]
  have : (1 / 128 : ℝ) = (2 : ℝ) ^ (-7 : ℤ) := by norm_num
  rw [this, ← zpow_natCast, ← zpow_mul]
  ring_nf

theorem norm_rat_eq (x : ℚ) (hx : x ≠ 0) :
    ‖((x : ℚ) : ℚ_[2])‖ = (2 : ℝ) ^ (-(padicValRat 2 x)) := by
  rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero hx]
  push_cast
  rfl

theorem norm_int_eq (x : ℤ) (hx : x ≠ 0) :
    ‖((x : ℚ) : ℚ_[2])‖ = (2 : ℝ) ^ (-(padicValInt 2 x : ℤ)) := by
  rw [norm_rat_eq _ (by exact_mod_cast hx), padicValRat.of_int]

/-- The exponent `3(Λ + Mi) + 7(M + i)` of the factor of the term of degree `M+i`. -/
def expo (ε : ℕ → Bool) (n i : ℕ) : ℕ := 3 * (lam ε n + 8 * n * i) + 7 * (8 * n + i)

theorem norm_tailTerm (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (i : ℕ) (hi : 1 ≤ i) :
    ‖((tailTerm ε n r (8 * n + i) : ℚ) : ℚ_[2])‖ =
      (2 : ℝ) ^ (-(expo ε n i : ℤ)) * ‖((mval ε n r i : ℚ) : ℚ_[2])‖ := by
  rw [tailTerm_eq ε n r i hi]
  push_cast
  rw [norm_mul, norm_mul]
  have h1 := norm_q_pow (lam ε n + 8 * n * i)
  have h2 := norm_z_pow (8 * n + i)
  push_cast at h1 h2
  rw [h1, h2, expo, ← zpow_add₀ (by norm_num)]
  push_cast
  ring_nf

theorem phi_ge (ε : ℕ → Bool) (n : ℕ) (k : ℕ) (hk : k ≤ 2 * n) (j : ℕ) :
    phi ε n ((n : ℤ) + 1 - k) + (1 - n) * j ≤ phi ε n ((n : ℤ) + 1 + j - k) := by
  induction j with
  | zero => simp
  | succ j ih =>
    have := phi_step_ge ε n ((n : ℤ) + 1 + j - k) (by omega)
    have e : (n : ℤ) + 1 + ((j + 1 : ℕ) : ℤ) - k = (n : ℤ) + 1 + j - k + 1 := by push_cast; ring
    rw [e]
    push_cast
    linarith

theorem bval_le (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (k : Fin (2 * n + 1))
    (hk : r k ≠ 0) :
    bval ε n r ≤ (padicValInt 2 (r k) : ℤ) + 3 * phi ε n ((n : ℤ) + 1 - (k : ℕ)) := by
  unfold bval
  refine csInf_le (Set.Finite.bddBelow (Set.Finite.image _ (Set.toFinite _))) ?_
  exact ⟨k, hk, rfl⟩

theorem norm_mval_le (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (j : ℕ) :
    ‖((mval ε n r (n + 1 + j) : ℚ) : ℚ_[2])‖ ≤
      (2 : ℝ) ^ (-(bval ε n r + 3 * ((1 - (n : ℤ)) * j))) := by
  unfold mval
  push_cast
  refine IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (by positivity) fun k _ => ?_
  by_cases hk : r k = 0
  · simp [hk]
    positivity
  · rw [norm_mul]
    have h1 : ‖((r k : ℤ) : ℚ_[2])‖ = (2 : ℝ) ^ (-(padicValInt 2 (r k) : ℤ)) := by
      have := norm_int_eq (r k) hk
      push_cast at this
      exact this
    have h2 : ‖((qBase : ℚ_[2])) ^ phi ε n ((n : ℤ) + 1 + j - (k : ℕ))‖ =
        (2 : ℝ) ^ (-(3 * phi ε n ((n : ℤ) + 1 + j - (k : ℕ)))) := by
      have := norm_q_zpow (phi ε n ((n : ℤ) + 1 + j - (k : ℕ)))
      push_cast at this
      exact this
    rw [h1, h2, ← zpow_add₀ (by norm_num)]
    apply zpow_le_zpow_right₀ (by norm_num)
    have hb := bval_le ε n r k hk
    have hp := phi_ge ε n k (by omega) j
    linarith

/-! ### The first-tail certificate -/

theorem hasSum_tailValue (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) :
    HasSum (fun j : ℕ => ((tailTerm ε n r (8 * n + 1 + j) : ℚ) : ℚ_[2])) (tailValue ε n r) := by
  have h := hasSum_uTerm ε (8 * n) (2 * n) r
  have h2 := (hasSum_nat_add_iff' (8 * n + 1)).mpr h
  have hP : (((polyP ε (8 * n) (2 * n) (intRow r)).eval zPoint : ℚ) : ℚ_[2]) =
      ∑ i ∈ Finset.range (8 * n + 1), uTerm ε (8 * n) (2 * n) r i := by
    rw [eval_polyP_sum]
    simp only [uTerm]
    push_cast
    rfl
  rw [← hP] at h2
  have e : (fun j : ℕ => ((tailTerm ε n r (8 * n + 1 + j) : ℚ) : ℚ_[2])) =
      fun j => uTerm ε (8 * n) (2 * n) r (j + (8 * n + 1)) := by
    funext j
    simp only [tailTerm, uTerm]
    rw [add_comm (8 * n + 1) j]
  rw [e]
  exact h2

theorem expo_add (ε : ℕ → Bool) (n j : ℕ) :
    (expo ε n (n + 1 + j) : ℤ) = expo ε n (n + 1) + (24 * n + 7) * j := by
  unfold expo
  push_cast
  ring

theorem norm_first (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (hc : certificate ε n r) :
    ‖((tailTerm ε n r (8 * n + n + 1) : ℚ) : ℚ_[2])‖ =
      (2 : ℝ) ^ (-(expo ε n (n + 1) : ℤ) - padicValRat 2 (mval ε n r (n + 1))) := by
  rw [show 8 * n + n + 1 = 8 * n + (n + 1) by ring, norm_tailTerm ε n r (n + 1) (by omega),
    norm_rat_eq _ hc.2.1, ← zpow_add₀ (by norm_num)]
  ring_nf

theorem norm_later (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (j : ℕ) (hj : 1 ≤ j) :
    ‖((tailTerm ε n r (8 * n + n + 1 + j) : ℚ) : ℚ_[2])‖ ≤
      (2 : ℝ) ^ (-(expo ε n (n + 1) : ℤ) - bval ε n r - (21 * (n : ℤ) + 10)) := by
  rw [show 8 * n + n + 1 + j = 8 * n + (n + 1 + j) by ring,
    norm_tailTerm ε n r (n + 1 + j) (by omega)]
  calc (2 : ℝ) ^ (-(expo ε n (n + 1 + j) : ℤ)) * ‖((mval ε n r (n + 1 + j) : ℚ) : ℚ_[2])‖
      ≤ (2 : ℝ) ^ (-(expo ε n (n + 1 + j) : ℤ)) *
        (2 : ℝ) ^ (-(bval ε n r + 3 * ((1 - (n : ℤ)) * j))) :=
        mul_le_mul_of_nonneg_left (norm_mval_le ε n r j) (by positivity)
    _ = (2 : ℝ) ^ (-(expo ε n (n + 1) : ℤ) - bval ε n r - (21 * (n : ℤ) + 10) * j) := by
        rw [← zpow_add₀ (by norm_num), expo_add]
        ring_nf
    _ ≤ _ := by
        apply zpow_le_zpow_right₀ (by norm_num)
        have : (1 : ℤ) ≤ j := by exact_mod_cast hj
        nlinarith

theorem firstTail_proof : firstTail := by
  intro ε n hn r hk hc
  obtain ⟨hr0, hm0, hineq⟩ := hc
  have hc : certificate ε n r := ⟨hr0, hm0, hineq⟩
  have hfirst := norm_first ε n r hc
  have hBd : (2 : ℝ) ^ (-(expo ε n (n + 1) : ℤ) - bval ε n r - (21 * (n : ℤ) + 10)) <
      ‖((tailTerm ε n r (8 * n + n + 1) : ℚ) : ℚ_[2])‖ := by
    rw [hfirst]
    apply zpow_lt_zpow_right₀ (by norm_num)
    omega
  have hlt : ∀ j : ℕ, 1 ≤ j →
      ‖((tailTerm ε n r (8 * n + n + 1 + j) : ℚ) : ℚ_[2])‖ <
        ‖((tailTerm ε n r (8 * n + n + 1) : ℚ) : ℚ_[2])‖ := fun j hj =>
    lt_of_le_of_lt (norm_later ε n r j hj) hBd
  have hpos : 0 < ‖((tailTerm ε n r (8 * n + n + 1) : ℚ) : ℚ_[2])‖ := by
    rw [hfirst]; positivity
  have hsum := hasSum_tailValue ε n r
  have hsplit := (hasSum_nat_add_iff' (n + 1)).mpr hsum
  have hzero : ∑ i ∈ Finset.range (n + 1), ((tailTerm ε n r (8 * n + 1 + i) : ℚ) : ℚ_[2]) =
      ((tailTerm ε n r (8 * n + n + 1) : ℚ) : ℚ_[2]) := by
    rw [Finset.sum_range_succ, Finset.sum_eq_zero, zero_add]
    · rw [show 8 * n + 1 + n = 8 * n + n + 1 by ring]
    · intro i hi
      have := Finset.mem_range.mp hi
      rw [tailTerm_vanish ε n r hk (8 * n + 1 + i) (by omega) (by omega)]
      simp
  rw [hzero] at hsplit
  set uf : ℚ_[2] := ((tailTerm ε n r (8 * n + n + 1) : ℚ) : ℚ_[2]) with huf
  have hrest : ‖tailValue ε n r - uf‖ ≤
      (2 : ℝ) ^ (-(expo ε n (n + 1) : ℤ) - bval ε n r - (21 * (n : ℤ) + 10)) := by
    rw [← hsplit.tsum_eq]
    refine IsUltrametricDist.norm_tsum_le_of_forall_le fun j => ?_
    have := norm_later ε n r (j + 1) (by omega)
    rw [show 8 * n + n + 1 + (j + 1) = 8 * n + 1 + (j + (n + 1)) by ring] at this
    exact this
  have hne : ‖uf‖ ≠ ‖tailValue ε n r - uf‖ := ne_of_gt (lt_of_le_of_lt hrest hBd)
  have heq := IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm hne
  rw [add_sub_cancel, max_eq_left (lt_of_le_of_lt hrest hBd).le] at heq
  refine ⟨fun m h1 h2 => tailTerm_vanish ε n r hk m h1 h2, fun m hm => ?_, hsum, ?_, heq⟩
  · obtain ⟨j, rfl⟩ : ∃ j, m = 8 * n + n + 1 + j := ⟨m - (8 * n + n + 1), by omega⟩
    exact hlt j (by omega)
  · intro h0
    rw [h0, norm_zero] at heq
    exact absurd heq.symm hpos.ne'

/-! ### The consumer -/

theorem zpow_phi (ε : ℕ → Bool) (n : ℕ) (h : ℤ) (hh : -((8 * n : ℕ) : ℤ) ≤ h) :
    qBase ^ phi ε n h = qBase ^ Collatz.L9981.phiExp ε (8 * n) h := by
  have := phi_nonneg ε n h hh
  rw [← zpow_natCast]
  congr 1
  unfold Collatz.L9981.phiExp phi at *
  exact (Int.toNat_of_nonneg this).symm

theorem killing_of_inBody (ε : ℕ → Bool) (n Δ : ℕ) (R : Fin (2 * n + 1) → ℤ[X])
    (r : Fin (2 * n + 1) → ℤ) (hb : Collatz.L9981.inBody ε n Δ R)
    (hr : ∀ k, (r k : ℚ) = 9 ^ Collatz.L9979.rowDeg R * (R k).eval₂ (Int.castRingHom ℚ) qBase) :
    killing ε n r := by
  intro i hi1 hin
  have h2 := congrArg (Polynomial.eval₂ (Int.castRingHom ℚ) qBase) (hb.2 i hi1 hin)
  simp only [eval₂_finsetSum, eval₂_mul, eval₂_X_pow, eval₂_zero] at h2
  unfold mval
  have : ∑ k : Fin (2 * n + 1), (r k : ℚ) * qBase ^ phi ε n ((i : ℤ) - (k : ℕ)) =
      9 ^ Collatz.L9979.rowDeg R * ∑ k : Fin (2 * n + 1),
        qBase ^ Collatz.L9981.phiExp ε (8 * n) ((i : ℤ) - (k : ℕ)) *
          (R k).eval₂ (Int.castRingHom ℚ) qBase := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [hr k, zpow_phi ε n _ (by omega)]
    ring
  rw [this, h2, mul_zero]

theorem consumer_proof : consumer := by
  intro ε S t R hS hcert hlim x hx
  set s : ℕ := x.num.natAbs + x.den with hs
  have hs1 : 1 ≤ s := by have := x.den_pos; omega
  have hspos : (0 : ℝ) < s := by exact_mod_cast hs1
  obtain ⟨N, hN⟩ := hlim (Real.logb 2 s + 1)
  obtain ⟨n, hnS, hnN⟩ := hS.exists_gt N
  obtain ⟨hn2, hbody, r, hr, hc⟩ := hcert n hnS
  have hk := killing_of_inBody ε n (t n) (R n) r hbody hr
  have hR0 : R n ≠ 0 := by
    intro h0
    apply hc.1
    funext k
    have := hr k
    rw [h0] at this
    simp at this
    exact_mod_cast this
  obtain ⟨r', hr', a, b, ha, hb, hheight, hprec, hsurp⟩ :=
    Collatz.L9981.row_price_proof ε n (t n) hn2 (R n) hbody hR0
  have hrr : r' = r := by
    funext k
    have h : (r' k : ℚ) = r k := (hr' k).trans (hr k).symm
    exact_mod_cast h
  subst hrr
  -- the tail is nonzero
  have htail := (firstTail_proof ε n hn2 r' hk hc).2.2.2.1
  set V' : ℕ := Collatz.L9978.precisionV n (8 * n) + 3 * (n * (n - 1)) / 2 with hV'
  set e : ℤ := (Collatz.L9978.exponentE (8 * n) (2 * n) : ℤ) - 2 * (Collatz.L9979.rowDeg (R n) : ℤ) +
    2 * (t n : ℤ) with he
  have hab : ((b : ℚ) : ℚ_[2]) * twoAdicF ε - ((a : ℚ) : ℚ_[2]) =
      (3 : ℚ_[2]) ^ e * tailValue ε n r' := by
    rw [ha, hb]
    unfold Collatz.L9981.pairAtA Collatz.L9981.pairAtB tailValue
    push_cast
    ring
  have hne : ((b : ℚ) : ℚ_[2]) * twoAdicF ε - ((a : ℚ) : ℚ_[2]) ≠ 0 := by
    rw [hab]
    exact mul_ne_zero (zpow_ne_zero _ (by norm_num)) htail
  rw [hx] at hprec hne
  set W : ℤ := x.den * a - x.num * b with hWdef
  have hxd : (x : ℚ_[2]) * (x.den : ℚ_[2]) = (x.num : ℚ_[2]) := by
    exact_mod_cast Rat.mul_den_eq_num x
  have hWp : (W : ℚ_[2]) = -((x.den : ℚ_[2]) * (((b : ℚ) : ℚ_[2]) * (x : ℚ_[2]) -
      ((a : ℚ) : ℚ_[2]))) := by
    rw [hWdef]
    push_cast
    linear_combination (b : ℚ_[2]) * hxd
  have hW0 : W ≠ 0 := by
    intro h0
    rw [h0, Int.cast_zero] at hWp
    rcases mul_eq_zero.mp (neg_eq_zero.mp hWp.symm) with h | h
    · have : (x.den : ℚ_[2]) ≠ 0 := by exact_mod_cast x.den_nz
      exact this h
    · exact hne h
  have hden : ‖(x.den : ℚ_[2])‖ ≤ 1 := by
    have := Padic.norm_int_le_one (p := 2) (x.den : ℤ)
    simpa using this
  have hnormW : ‖(W : ℚ_[2])‖ ≤ ((2 : ℕ) : ℝ) ^ (-(V' : ℕ) : ℤ) := by
    rw [hWp, norm_neg, norm_mul]
    calc ‖(x.den : ℚ_[2])‖ * _ ≤ 1 * ((2 : ℝ) ^ V')⁻¹ :=
          mul_le_mul hden hprec (norm_nonneg _) zero_le_one
      _ = _ := by simp [zpow_neg]
  have hdvd := (Padic.norm_int_le_pow_iff_dvd (p := 2) W V').mp hnormW
  have hle : ((2 : ℤ) ^ V' : ℤ) ≤ |W| :=
    Int.le_of_dvd (abs_pos.mpr hW0) ((dvd_abs _ _).mpr hdvd)
  have hleQ : (2 : ℚ) ^ V' ≤ |(W : ℚ)| := by
    have := (Int.cast_le (R := ℚ)).mpr hle
    push_cast at this
    exact this
  set Bd : ℚ := 5 * (Collatz.L9979.maxL1 (R n) : ℚ) *
    (3 : ℚ) ^ (Collatz.L9978.exponentE (8 * n) (2 * n) + 2 * t n) * qBase ^ (n ^ 2) with hBd
  have hH : |(W : ℚ)| ≤ (s : ℚ) * Bd := by
    have hWq : (W : ℚ) = (x.den : ℚ) * a - x.num * b := by rw [hWdef]; push_cast; ring
    rw [hWq]
    have hmax : max |(a : ℚ)| |(b : ℚ)| ≤ Bd := hheight
    refine (abs_sub _ _).trans ?_
    rw [abs_mul, abs_mul, Nat.abs_cast]
    have hcast : (s : ℚ) = (x.den : ℚ) + |(x.num : ℚ)| := by
      rw [hs]; push_cast; rw [Nat.cast_natAbs, Int.cast_abs]; ring
    rw [hcast, add_mul]
    exact add_le_add
      (mul_le_mul_of_nonneg_left ((le_max_left _ _).trans hmax) (Nat.cast_nonneg _))
      (mul_le_mul_of_nonneg_left ((le_max_right _ _).trans hmax) (abs_nonneg _))
  have hmain : (2 : ℝ) ^ V' ≤ (s : ℝ) * (Bd : ℝ) := by
    have := hleQ.trans hH
    exact_mod_cast this
  have hBdpos : 0 < (Bd : ℝ) := by
    by_contra h0
    have h0' : (Bd : ℝ) ≤ 0 := not_lt.mp h0
    have : (s : ℝ) * (Bd : ℝ) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hspos.le h0'
    have h2 : (0 : ℝ) < (2 : ℝ) ^ V' := by positivity
    linarith
  have hlog : (V' : ℝ) ≤ Real.logb 2 s + Real.logb 2 (Bd : ℝ) := by
    rw [← Real.logb_mul hspos.ne' hBdpos.ne']
    have := Real.logb_le_logb_of_le (b := 2) (by norm_num) (by positivity) hmain
    rwa [Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one] at this
  have hcr := hN n hnS (by omega)
  have hsb : Collatz.L9981.surplusBound n (t n) (Collatz.L9979.maxL1 (R n) : ℝ) =
      credit n (t n) - Real.logb 2 (Collatz.L9979.maxL1 (R n) : ℝ) := by
    unfold Collatz.L9981.surplusBound credit
    ring
  rw [← hsb] at hcr
  have := hsurp
  linarith

theorem claim : statement := ⟨firstTail_proof, consumer_proof⟩

end Collatz.L12727
