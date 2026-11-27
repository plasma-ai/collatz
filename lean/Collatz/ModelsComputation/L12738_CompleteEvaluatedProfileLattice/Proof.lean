/-
Collatz/ModelsComputation/L12738_CompleteEvaluatedProfileLattice/Proof.lean --
proof of claim L12738.

Wiki claim: wiki/theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Integral lifts: the residue-modulo-8 recursion produces, for every
  integer `Z` and width `w`, a polynomial `P` of degree at most `w` with
  `h^w P(q) = Z` and `‖P‖_1 <= |Z|/h^w + (h+7)w/2` (`lift_exists`); lifted
  rows `X^o_k P_k` realize `rowVec` and give the lift bound (`lift_row`,
  `lift_bound`).
* The lattice specializes exactly: clearing the denominators of an
  evaluated row gives `Z` (`lattice_eq`), and `A Z = 0` is the evaluated
  equation set up to the nonzero row factor `8^(-m_i) h^(g_i + t)`
  (`matA_eq`, `mem_kerSet_iff`).
* Rank `n+1`: the exponent matrix `Phi(i-k)` on the columns `2, 4, …, 2n`
  is strictly Monge (`phi_monge`), so the identity permutation is the
  unique minimizer of the exponent sum (`monge_perm_min`), the two-adic
  determinant has a unique dominant term (`det_zpow_ne_zero`), `A` has
  rank `n` (`Amat_rank`), and the integer kernel has rank `N - n`
  (`finrank_span_int_ker`, clearing denominators of a rational basis).
* Integrality: every summand of `Omega` is `Z` times a power of `b`
  times an integer, the `b`-exponent being nonnegative by the polynomial
  estimate `exponent_le` (`int_pow_term`, `omega_int`).
* Height: `|R_k(q)| <= q^o_k F h^(-t)`, `o_k + 8nk >= n^2` and two
  geometric sums give `5 F b^E q^(n^2)` (`abs_rowVec_le`, `abs_Qval_le`,
  `abs_Pval_le`, `omega_height`).
* Two-adic precision: `Q(z) F_2(z)` is the Cauchy sum of `uTerm`
  (`hasSum_uTerm`), `P(z)` is its partial sum (`Pval_eq_sum`), the `n`
  evaluated equations kill the terms `M+1, …, M+n` (`coeff_identity`,
  `sum_wTerm_zero`), and every later term has norm at most `2^(-W0)`
  (`prec_le`, `norm_uTerm_le`, `omega_prec`).
* Independence of `t`: `omega` only depends on `h^t R(q)` (`omega_eq_smul`,
  `omega_indep`).
-/
import Collatz.ModelsComputation.L12738_CompleteEvaluatedProfileLattice.Statement

namespace Collatz.L12738

open Polynomial

/-! ### Basic facts -/

theorem b_cases {b : ℕ} (hb : b = 3 ∨ b = 5) : (b : ℚ) ≠ 0 ∧ 3 ≤ b ∧ b % 2 = 1 := by
  rcases hb with rfl | rfl <;> norm_num

theorem hsq_mod {b : ℕ} (hb : b = 3 ∨ b = 5) (m : ℕ) : (8 : ℤ) ∣ ((b : ℤ) ^ 2) ^ m - 1 := by
  have h8 : (b : ℤ) ^ 2 ≡ 1 [ZMOD 8] := by
    rcases hb with rfl | rfl <;> decide
  have := h8.pow m
  rw [one_pow] at this
  exact (Int.modEq_iff_dvd.mp this.symm)

theorem qBase_pos {b : ℕ} (hb : b = 3 ∨ b = 5) : 0 < qBase b := by
  have := b_cases hb
  unfold qBase
  have : (0 : ℚ) < b := by exact_mod_cast (by omega : 0 < b)
  positivity

theorem qBase_lt_one {b : ℕ} (hb : b = 3 ∨ b = 5) : qBase b < 1 := by
  rcases hb with rfl | rfl <;> norm_num [qBase]

theorem zPoint_pos {b : ℕ} (hb : b = 3 ∨ b = 5) : 0 < zPoint b := by
  rcases hb with rfl | rfl <;> norm_num [zPoint]

theorem zPoint_le {b : ℕ} (hb : b = 3 ∨ b = 5) : zPoint b ≤ 128 / 243 := by
  rcases hb with rfl | rfl <;> norm_num [zPoint]

theorem prefixCount_succ (ε : ℕ → Bool) (j : ℕ) :
    prefixCount ε (j + 1) = prefixCount ε j + (ε j).toNat := by
  simp [prefixCount, Finset.sum_range_succ]

theorem prefixCount_mono (ε : ℕ → Bool) {x y : ℕ} (h : x ≤ y) :
    prefixCount ε x ≤ prefixCount ε y := by
  induction h with
  | refl => exact le_rfl
  | step _ ih => rw [prefixCount_succ]; omega

theorem prefixCount_le_add (ε : ℕ → Bool) (x a : ℕ) :
    prefixCount ε (x + a) ≤ prefixCount ε x + a := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [← add_assoc, prefixCount_succ]
    have : (ε (x + a)).toNat ≤ 1 := by cases ε (x + a) <;> simp
    omega

theorem prefixCount_le (ε : ℕ → Bool) (j : ℕ) : prefixCount ε j ≤ j := by
  have h0 : prefixCount ε 0 = 0 := by simp [prefixCount]
  have := prefixCount_le_add ε 0 j
  rw [Nat.zero_add] at this
  omega

/-! ### The `ℓ¹` norm of a polynomial -/

theorem l1norm_eq_sum_range (p : ℤ[X]) (N : ℕ) (hN : p.natDegree < N) :
    l1norm p = ∑ j ∈ Finset.range N, (p.coeff j).natAbs := by
  unfold l1norm
  apply Finset.sum_subset
  · intro j hj
    exact Finset.mem_range.mpr (lt_of_le_of_lt (Polynomial.le_natDegree_of_mem_supp j hj) hN)
  · intro j _ hj
    rw [Polynomial.notMem_support_iff.mp hj]
    rfl

theorem l1norm_C (c : ℤ) : l1norm (C c) = c.natAbs := by
  rw [l1norm_eq_sum_range (C c) 1 (by simp)]
  simp

theorem l1norm_C_add_X_mul (c : ℤ) (P : ℤ[X]) :
    l1norm (C c + X * P) = c.natAbs + l1norm P := by
  have h1 : (X * P).natDegree ≤ P.natDegree + 1 := by
    calc (X * P).natDegree ≤ natDegree (X : ℤ[X]) + P.natDegree := natDegree_mul_le
      _ ≤ 1 + P.natDegree := by simp
      _ = _ := by ring
  have hd : (C c + X * P).natDegree < P.natDegree + 2 := by
    have := natDegree_add_le (C c) (X * P)
    rw [natDegree_C] at this
    omega
  rw [l1norm_eq_sum_range _ (P.natDegree + 2) hd, l1norm_eq_sum_range P (P.natDegree + 1) (by omega),
    Finset.sum_range_succ' _ (P.natDegree + 1)]
  have hs : ∀ j, (C c + X * P).coeff (j + 1) = P.coeff j := fun j => by
    rw [coeff_add, coeff_C_succ, coeff_X_mul, zero_add]
  have h0 : (C c + X * P).coeff 0 = c := by simp
  simp only [hs, h0]
  ring

theorem l1norm_X_pow_mul (o : ℕ) (P : ℤ[X]) : l1norm (X ^ o * P) = l1norm P := by
  have hd : (X ^ o * P).natDegree < o + (P.natDegree + 1) := by
    calc (X ^ o * P).natDegree ≤ natDegree ((X : ℤ[X]) ^ o) + P.natDegree := natDegree_mul_le
      _ ≤ o + P.natDegree := by simp
      _ < _ := by omega
  rw [l1norm_eq_sum_range _ _ hd, l1norm_eq_sum_range P (P.natDegree + 1) (by omega),
    Finset.sum_range_add]
  have h0 : ∑ x ∈ Finset.range o, ((X ^ o * P).coeff x).natAbs = 0 := by
    refine Finset.sum_eq_zero fun x hx => ?_
    rw [coeff_X_pow_mul', ite_eq_right_iff.mpr fun h => by have := Finset.mem_range.mp hx; omega]
    rfl
  rw [h0, zero_add]
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [coeff_X_pow_mul', ite_eq_left_iff.mpr fun h => by omega, Nat.add_sub_cancel_left]

/-! ### Integral lifts by residues modulo 8 -/

theorem two_mul_natAbs_le {b : ℕ} (hb : b = 3 ∨ b = 5) (m : ℕ)
    (hc : 2 * (m : ℚ) ≤ (b : ℚ) ^ 2 + 8) : 2 * (m : ℚ) ≤ (b : ℚ) ^ 2 + 7 := by
  rcases hb with rfl | rfl
  · norm_num at hc ⊢
    have h1 : 2 * m ≤ 17 := by exact_mod_cast hc
    have h2 : 2 * m ≤ 16 := by omega
    exact_mod_cast h2
  · norm_num at hc ⊢
    have h1 : 2 * m ≤ 33 := by exact_mod_cast hc
    have h2 : 2 * m ≤ 32 := by omega
    exact_mod_cast h2

theorem two_mul_natAbs_le' {b : ℕ} (hb : b = 3 ∨ b = 5) (m : ℕ)
    (hc : (m : ℚ) ≤ (b : ℚ) ^ 2 / 2) : (m : ℚ) ≤ ((b : ℚ) ^ 2 - 1) / 2 := by
  rcases hb with rfl | rfl
  · norm_num at hc ⊢
    have h1 : 2 * m ≤ 9 := by
      have : (2 * m : ℚ) ≤ 9 := by linarith
      exact_mod_cast this
    have h2 : 2 * m ≤ 8 := by omega
    have : (2 * m : ℚ) ≤ 8 := by exact_mod_cast h2
    linarith
  · norm_num at hc ⊢
    have h1 : 2 * m ≤ 25 := by
      have : (2 * m : ℚ) ≤ 25 := by linarith
      exact_mod_cast this
    have h2 : 2 * m ≤ 24 := by omega
    have : (2 * m : ℚ) ≤ 24 := by exact_mod_cast h2
    linarith

theorem lift_exists {b : ℕ} (hb : b = 3 ∨ b = 5) (w : ℕ) : ∀ Z : ℤ, ∃ P : ℤ[X],
    P.natDegree ≤ w ∧ (Z : ℚ) = ((b : ℚ) ^ 2) ^ w * Polynomial.aeval (qBase b) P ∧
    (l1norm P : ℚ) ≤ |(Z : ℚ)| / ((b : ℚ) ^ 2) ^ w + w * ((b : ℚ) ^ 2 + 7) / 2 ∧
    (|(Z : ℚ)| / ((b : ℚ) ^ 2) ^ w ≤ (b : ℚ) ^ 2 / 2 →
      (l1norm P : ℚ) ≤ ((b : ℚ) ^ 2 - 1) / 2 + w * ((b : ℚ) ^ 2 + 7) / 2) := by
  have hbq : (0 : ℚ) < (b : ℚ) ^ 2 := by
    have := b_cases hb
    have : (0 : ℚ) < b := by exact_mod_cast (by omega : 0 < b)
    positivity
  have hqh : qBase b * (b : ℚ) ^ 2 = 8 := by unfold qBase; exact div_mul_cancel₀ _ hbq.ne'
  induction w with
  | zero =>
    intro Z
    refine ⟨C Z, by simp, by simp, ?_, ?_⟩
    · rw [l1norm_C]; simp
    · intro h
      rw [l1norm_C]
      simp only [pow_zero, div_one, Nat.cast_zero, zero_mul, zero_div, add_zero] at h ⊢
      have : (Z.natAbs : ℚ) = |(Z : ℚ)| := by simp
      rw [this] at ⊢
      exact (two_mul_natAbs_le' hb Z.natAbs (by rw [this]; exact h)).trans_eq' (by rw [this])
  | succ w ih =>
    intro Z
    set h : ℚ := (b : ℚ) ^ 2 with hh
    set H : ℚ := h ^ (w + 1) with hH
    have hHpos : 0 < H := pow_pos hbq _
    set y : ℚ := (Z : ℚ) / H with hy
    set k : ℤ := ⌊(y - Z + 4) / 8⌋ with hk
    set c : ℤ := Z + 8 * k with hc
    have hk1 : (k : ℚ) ≤ (y - Z + 4) / 8 := Int.floor_le _
    have hk2 : (y - Z + 4) / 8 < k + 1 := Int.lt_floor_add_one _
    have hc1 : (c : ℚ) ≤ y + 4 := by rw [hc]; push_cast; linarith
    have hc2 : y - 4 < (c : ℚ) := by rw [hc]; push_cast; linarith
    -- the residual
    obtain ⟨u, hu⟩ : ∃ u : ℤ, Z - c * ((b : ℤ) ^ 2) ^ (w + 1) = 8 * u := by
      obtain ⟨v, hv⟩ := hsq_mod hb (w + 1)
      refine ⟨-Z * v - k * (((b : ℤ) ^ 2) ^ (w + 1)), ?_⟩
      have : ((b : ℤ) ^ 2) ^ (w + 1) = 8 * v + 1 := by linarith
      rw [hc, this]; ring
    have huq : (Z : ℚ) - c * H = 8 * u := by
      have := congrArg (fun x : ℤ => (x : ℚ)) hu
      push_cast at this
      rw [hH, hh]
      linarith
    have hcH : |(Z : ℚ) - c * H| ≤ 4 * H := by
      have : (Z : ℚ) - c * H = H * (y - c) := by rw [hy]; field_simp
      rw [this, abs_mul, abs_of_pos hHpos]
      have : |y - c| ≤ 4 := abs_le.mpr ⟨by linarith, by linarith⟩
      nlinarith
    have hu8 : |(u : ℚ)| ≤ H / 2 := by
      have : |(8 : ℚ) * u| ≤ 4 * H := by rw [← huq]; exact hcH
      rw [abs_mul] at this
      norm_num at this
      linarith
    have hu8' : |(u : ℚ)| / h ^ w ≤ h / 2 := by
      have hw : 0 < h ^ w := pow_pos hbq _
      rw [div_le_iff₀ hw]
      have : H = h * h ^ w := by rw [hH, pow_succ]; ring
      rw [this] at hu8
      linarith
    obtain ⟨P', hdeg, hev, hn1, hn2⟩ := ih u
    refine ⟨C c + X * P', ?_, ?_, ?_, ?_⟩
    · have h1 : (X * P').natDegree ≤ P'.natDegree + 1 := by
        calc (X * P').natDegree ≤ natDegree (X : ℤ[X]) + P'.natDegree := natDegree_mul_le
          _ ≤ 1 + P'.natDegree := by simp
          _ = _ := by ring
      have := natDegree_add_le (C c) (X * P')
      rw [natDegree_C] at this
      omega
    · rw [map_add, map_mul, aeval_C, aeval_X, algebraMap_int_eq, eq_intCast]
      have h8u : (8 : ℚ) * u = (8 : ℚ) * (h ^ w * Polynomial.aeval (qBase b) P') := by rw [hev]
      calc (Z : ℚ) = c * H + 8 * u := by linarith
        _ = _ := by
          rw [h8u, ← hqh, hH, pow_succ]
          ring
    · rw [l1norm_C_add_X_mul]
      push_cast
      have h1 := hn2 hu8'
      have hy' : |y| = |(Z : ℚ)| / H := by rw [hy, abs_div, abs_of_pos hHpos]
      have h2 : |(c : ℚ)| ≤ |y| + 4 := by
        exact abs_le.mpr ⟨by linarith [neg_abs_le y], by linarith [le_abs_self y]⟩
      have hc' : (c.natAbs : ℚ) = |(c : ℚ)| := by simp
      rw [hc']
      linarith
    · intro hle
      rw [l1norm_C_add_X_mul]
      push_cast
      have h1 := hn2 hu8'
      have hy' : |y| = |(Z : ℚ)| / H := by rw [hy, abs_div, abs_of_pos hHpos]
      have h2 : |(c : ℚ)| ≤ h / 2 + 4 := by
        have : |(c : ℚ)| ≤ |y| + 4 :=
          abs_le.mpr ⟨by linarith [neg_abs_le y], by linarith [le_abs_self y]⟩
        linarith
      have hc' : (c.natAbs : ℚ) = |(c : ℚ)| := by simp
      have h3 : 2 * (c.natAbs : ℚ) ≤ h + 7 := two_mul_natAbs_le hb c.natAbs (by rw [hc']; linarith)
      linarith

/-! ### The matrix `A` and the evaluated equations -/

theorem hq_ne {b : ℕ} (hb : b = 3 ∨ b = 5) : (b : ℚ) ^ 2 ≠ 0 := by
  have := b_cases hb
  exact pow_ne_zero _ this.1

theorem matA_eq {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n i k : ℕ) :
    matA ε n b i k = (8 : ℚ) ^ (-minExp ε n i) * ((b : ℚ) ^ 2) ^ (maxExp ε n i) *
      ((8 : ℚ) ^ profO n k / ((b : ℚ) ^ 2) ^ profS n k *
        qBase b ^ Phi ε n ((i : ℤ) - k)) := by
  have h8 : (8 : ℚ) ≠ 0 := by norm_num
  have hh := hq_ne hb
  unfold matA qBase
  rw [div_zpow, zpow_sub₀ h8, zpow_add₀ h8, zpow_sub₀ hh, zpow_sub₀ hh, zpow_neg]
  simp only [zpow_natCast]
  field_simp

theorem hc_ne {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n i t : ℕ) :
    (8 : ℚ) ^ (-minExp ε n i) * ((b : ℚ) ^ 2) ^ (maxExp ε n i) * ((b : ℚ) ^ 2) ^ t ≠ 0 :=
  mul_ne_zero (mul_ne_zero (zpow_ne_zero _ (by norm_num)) (zpow_ne_zero _ (hq_ne hb)))
    (pow_ne_zero _ (hq_ne hb))

theorem mem_kerSet_iff {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n t : ℕ)
    (Z : Fin (2 * n + 1) → ℤ) : Z ∈ kerSet ε n b ↔ evalEqs ε n b (rowVec n b t Z) := by
  have hh := hq_ne hb
  have hc : ∀ i : Fin n, ∑ k : Fin (2 * n + 1), matA ε n b ((i : ℕ) + 1) k * (Z k : ℚ) =
      (8 : ℚ) ^ (-minExp ε n ((i : ℕ) + 1)) * ((b : ℚ) ^ 2) ^ (maxExp ε n ((i : ℕ) + 1)) *
        ((b : ℚ) ^ 2) ^ t * ∑ k : Fin (2 * n + 1),
          qBase b ^ Phi ε n (((i : ℕ) : ℤ) + 1 - ((k : ℕ) : ℤ)) * rowVec n b t Z k := by
    intro i
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [matA_eq hb]
    unfold rowVec
    push_cast
    have h8 : (8 : ℚ) ≠ 0 := by norm_num
    have hs : ((b : ℚ) ^ 2) ^ (profS n k + t) = ((b : ℚ) ^ 2) ^ profS n k * ((b : ℚ) ^ 2) ^ t :=
      pow_add _ _ _
    rw [hs]
    field_simp
  constructor
  · intro hZ i
    have := hc i
    rw [hZ i] at this
    have h0 := (mul_eq_zero.mp this.symm).resolve_left (hc_ne hb ε n _ t)
    simpa using h0
  · intro hE i
    rw [hc i, hE i, mul_zero]

/-! ### The profile numerals -/

theorem three_sq_le (n k : ℕ) (hk : k ≤ 2 * n) : 3 * k ^ 2 ≤ 4 * n ^ 2 + 4 * n * k := by
  nlinarith [Nat.mul_le_mul_left k hk]

theorem profS_spec (n k : ℕ) (hk : k ≤ 2 * n) :
    4 * (profS n k : ℤ) ≤ 4 * n ^ 2 + 4 * n * k - 3 * k ^ 2 ∧
      4 * n ^ 2 + 4 * n * k - 3 * k ^ 2 < 4 * (profS n k : ℤ) + 4 := by
  have h3 := three_sq_le n k hk
  have h := Nat.div_add_mod (4 * n ^ 2 + 4 * n * k - 3 * k ^ 2) 4
  have h' := Nat.mod_lt (4 * n ^ 2 + 4 * n * k - 3 * k ^ 2) (by norm_num : 4 > 0)
  unfold profS
  generalize (4 * n ^ 2 + 4 * n * k - 3 * k ^ 2) / 4 = s at *
  generalize (4 * n ^ 2 + 4 * n * k - 3 * k ^ 2) % 4 = r at *
  zify [h3] at h
  omega

theorem profO_spec (n k : ℕ) (hk : k ≤ 2 * n) :
    4 * n ^ 2 - k ^ 2 ≤ 4 * (profO n k : ℤ) ∧ 4 * (profO n k : ℤ) ≤ 4 * n ^ 2 - k ^ 2 + 3 := by
  have h1 : k ^ 2 ≤ 4 * n ^ 2 := by nlinarith
  have h := Nat.div_add_mod (k ^ 2) 4
  have h' := Nat.mod_lt (k ^ 2) (by norm_num : 4 > 0)
  have h2 : k ^ 2 / 4 ≤ n ^ 2 := by omega
  unfold profO
  generalize k ^ 2 / 4 = u at *
  generalize k ^ 2 % 4 = r at *
  zify [h2] at *
  omega

theorem profO_le_profS (n k : ℕ) (hk : k ≤ 2 * n) : profO n k ≤ profS n k := by
  rcases Nat.even_or_odd' k with ⟨j, rfl | rfl⟩
  · have e1 : (2 * j) ^ 2 / 4 = j ^ 2 := by
      rw [show (2 * j) ^ 2 = 4 * j ^ 2 by ring]; omega
    have hj : j ≤ n := by omega
    have hj2 : j ^ 2 ≤ n ^ 2 := Nat.pow_le_pow_left hj 2
    unfold profO profS
    rw [e1]
    apply (Nat.le_div_iff_mul_le (by norm_num)).mpr
    have h3 := three_sq_le n (2 * j) hk
    zify [hj2, h3]
    nlinarith
  · have e1 : (2 * j + 1) ^ 2 / 4 = j ^ 2 + j := by
      rw [show (2 * j + 1) ^ 2 = 4 * (j ^ 2 + j) + 1 by ring]; omega
    have hj : j + 1 ≤ n := by omega
    have hj2 : j ^ 2 + j ≤ n ^ 2 := by nlinarith
    unfold profO profS
    rw [e1]
    apply (Nat.le_div_iff_mul_le (by norm_num)).mpr
    have h3 := three_sq_le n (2 * j + 1) hk
    zify [hj2, h3]
    nlinarith

theorem profO_add_profW (n k : ℕ) (hk : k ≤ 2 * n) : profO n k + profW n k = profS n k := by
  unfold profW
  have := profO_le_profS n k hk
  omega

/-! ### The lattice specializes exactly -/

theorem lift_row {b : ℕ} (hb : b = 3 ∨ b = 5) (n t : ℕ) (Z : Fin (2 * n + 1) → ℤ) :
    ∃ R : Fin (2 * n + 1) → ℤ[X], inWindow n t R ∧ evalRow b n R = rowVec n b t Z ∧
      ∀ k, (l1norm (R k) : ℚ) ≤ |(Z k : ℚ)| / ((b : ℚ) ^ 2) ^ (profW n k + t) +
        ((profW n k + t : ℕ) : ℚ) * ((b : ℚ) ^ 2 + 7) / 2 := by
  have hh := hq_ne hb
  choose P hP using fun k : Fin (2 * n + 1) => lift_exists hb (profW n k + t) (Z k)
  refine ⟨fun k => X ^ profO n k * P k, ?_, ?_, ?_⟩
  · intro k
    have hk : (k : ℕ) ≤ 2 * n := by omega
    refine ⟨fun j hj => ?_, ?_⟩
    · rw [coeff_X_pow_mul', ite_eq_right_iff.mpr fun h => by omega]
    · show (X ^ profO n k * P k).natDegree ≤ _
      have h1 := natDegree_mul_le (p := (X : ℤ[X]) ^ profO n k) (q := P k)
      have h2 := (hP k).1
      have h3 := profO_add_profW n k hk
      have h4 : natDegree ((X : ℤ[X]) ^ profO n k) ≤ profO n k := by simp
      omega
  · funext k
    have hk : (k : ℕ) ≤ 2 * n := by omega
    have h3 := profO_add_profW n k hk
    have hev := (hP k).2.1
    unfold evalRow rowVec
    rw [map_mul, map_pow, aeval_X]
    have hs : ((b : ℚ) ^ 2) ^ (profS n k + t) =
        ((b : ℚ) ^ 2) ^ profO n k * ((b : ℚ) ^ 2) ^ (profW n k + t) := by
      rw [← pow_add]; congr 1; omega
    rw [hs]
    have hq : qBase b ^ profO n k = 8 ^ profO n k / ((b : ℚ) ^ 2) ^ profO n k := by
      unfold qBase; rw [div_pow, ← pow_mul]
    rw [hq]
    have hpow : ((b : ℚ) ^ 2) ^ (profW n k + t) ≠ 0 := pow_ne_zero _ hh
    have hpow2 : ((b : ℚ) ^ 2) ^ profO n k ≠ 0 := pow_ne_zero _ hh
    field_simp
    rw [hev]
    ring
  · intro k
    rw [l1norm_X_pow_mul]
    exact (hP k).2.2.1

theorem lattice_eq {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n t : ℕ) :
    {r : Fin (2 * n + 1) → ℚ | ∃ R : Fin (2 * n + 1) → ℤ[X],
        inWindow n t R ∧ evalRow b n R = r ∧ evalEqs ε n b r} =
      {r | ∃ Z ∈ kerSet ε n b, r = rowVec n b t Z} := by
  have hh := hq_ne hb
  ext r
  constructor
  · rintro ⟨R, hwin, rfl, heq⟩
    let Z : Fin (2 * n + 1) → ℤ := fun k =>
      ∑ j ∈ Finset.range (profS n k + t + 1),
        (R k).coeff j * 8 ^ (j - profO n k) * ((b : ℤ) ^ 2) ^ (profS n k + t - j)
    have hrow : evalRow b n R = rowVec n b t Z := by
      funext k
      obtain ⟨hlow, hdeg⟩ := hwin k
      unfold evalRow rowVec
      rw [Polynomial.aeval_eq_sum_range' (n := profS n k + t + 1) (by omega)]
      simp only [Z]
      push_cast
      rw [Finset.mul_sum, Finset.sum_div]
      refine Finset.sum_congr rfl fun j hj => ?_
      have hj' := Finset.mem_range.mp hj
      by_cases hjo : j < profO n k
      · rw [hlow j hjo]; simp
      · have hjo := not_lt.mp hjo
        have hq : qBase b ^ j = 8 ^ j / ((b : ℚ) ^ 2) ^ j := by
          unfold qBase; rw [div_pow, ← pow_mul]
        have e8 : (8 : ℚ) ^ j = 8 ^ profO n k * 8 ^ (j - profO n k) := by
          rw [← pow_add]; congr 1; omega
        have eh : ((b : ℚ) ^ 2) ^ (profS n k + t) =
            ((b : ℚ) ^ 2) ^ j * ((b : ℚ) ^ 2) ^ (profS n k + t - j) := by
          rw [← pow_add]; congr 1; omega
        rw [zsmul_eq_mul, hq, e8, eh]
        have h1 : ((b : ℚ) ^ 2) ^ j ≠ 0 := pow_ne_zero _ hh
        have h2 : ((b : ℚ) ^ 2) ^ (profS n k + t - j) ≠ 0 := pow_ne_zero _ hh
        field_simp
    refine ⟨Z, ?_, hrow⟩
    rw [mem_kerSet_iff hb ε n t, ← hrow]
    exact heq
  · rintro ⟨Z, hZ, rfl⟩
    obtain ⟨R, hwin, hev, -⟩ := lift_row hb n t Z
    exact ⟨R, hwin, hev, (mem_kerSet_iff hb ε n t Z).mp hZ⟩

/-! ### The rank of an integer kernel -/

theorem clear_denoms {N : ℕ} (v : Fin N → ℚ) :
    ∃ D : ℕ, 0 < D ∧ ∀ k, ∃ z : ℤ, (D : ℚ) * v k = z := by
  refine ⟨∏ k, (v k).den, Finset.prod_pos fun k _ => (v k).den_pos, fun k => ?_⟩
  obtain ⟨c, hc⟩ := Finset.dvd_prod_of_mem (fun k => (v k).den) (Finset.mem_univ k)
  refine ⟨c * (v k).num, ?_⟩
  rw [hc]
  push_cast
  have := Rat.mul_den_eq_num (v k)
  calc ((v k).den : ℚ) * c * v k = c * (v k * (v k).den) := by ring
    _ = _ := by rw [this]

/-- The map `ℤ^N → ℚ^N`. -/
def castL (N : ℕ) : (Fin N → ℤ) →ₗ[ℤ] (Fin N → ℚ) := (Algebra.linearMap ℤ ℚ).compLeft (Fin N)

theorem castL_apply {N : ℕ} (Z : Fin N → ℤ) (k : Fin N) : castL N Z k = (Z k : ℚ) := rfl

theorem castL_injective (N : ℕ) : Function.Injective (castL N) := by
  intro Z Z' h
  funext k
  have := congrFun h k
  rw [castL_apply, castL_apply] at this
  exact_mod_cast this

theorem finrank_span_int_ker {N n : ℕ} (A : Matrix (Fin n) (Fin N) ℚ) (hr : A.rank = n) :
    Module.finrank ℤ (Submodule.span ℤ {Z : Fin N → ℤ | ∀ i, ∑ k, A i k * (Z k : ℚ) = 0}) =
      N - n := by
  set V : Submodule ℚ (Fin N → ℚ) := LinearMap.ker A.mulVecLin with hV
  let φ : (Fin N → ℤ) →ₗ[ℤ] (Fin n → ℚ) := (A.mulVecLin.restrictScalars ℤ).comp (castL N)
  have hφ : ∀ Z, φ Z = fun i => ∑ k, A i k * (Z k : ℚ) := by
    intro Z; funext i
    simp [φ, Matrix.mulVec, dotProduct, castL_apply]
  have hmemV : ∀ v : Fin N → ℚ, v ∈ V ↔ ∀ i, ∑ k, A i k * v k = 0 := by
    intro v
    rw [hV, LinearMap.mem_ker, Matrix.mulVecLin_apply]
    constructor
    · intro h i; exact congrFun h i
    · intro h; funext i; exact h i
  have hspan : Submodule.span ℤ {Z : Fin N → ℤ | ∀ i, ∑ k, A i k * (Z k : ℚ) = 0} =
      LinearMap.ker φ := by
    have : {Z : Fin N → ℤ | ∀ i, ∑ k, A i k * (Z k : ℚ) = 0} = (LinearMap.ker φ : Set _) := by
      ext Z
      show _ ↔ φ Z = 0
      rw [hφ]
      constructor
      · intro h; funext i; exact h i
      · intro h i; exact congrFun h i
    rw [this, Submodule.span_eq]
  rw [hspan]
  set L : Submodule ℤ (Fin N → ℤ) := LinearMap.ker φ with hL
  have hLV : ∀ Z : L, castL N Z.1 ∈ V := by
    intro Z
    have h0 : φ Z.1 = 0 := Z.2
    rw [hφ] at h0
    rw [hmemV]
    intro i
    simpa [castL_apply] using congrFun h0 i
  have hdimV : Module.finrank ℚ V = N - n := by
    have h1 := LinearMap.finrank_range_add_finrank_ker A.mulVecLin
    rw [Module.finrank_fin_fun] at h1
    have h2 := hr
    unfold Matrix.rank at h2
    have h3 : Module.finrank ℚ V = Module.finrank ℚ (LinearMap.ker A.mulVecLin) := rfl
    omega
  have hinj : Function.Injective ((castL N).comp L.subtype) := by
    intro x y h
    exact Subtype.ext (castL_injective N h)
  apply le_antisymm
  · -- `≤`
    let b := Module.finBasis ℤ L
    have hli : LinearIndependent ℤ (fun i => (castL N).comp L.subtype (b i)) :=
      b.linearIndependent.map' _ (LinearMap.ker_eq_bot.mpr hinj)
    have hli' : LinearIndependent ℚ (fun i => (castL N).comp L.subtype (b i)) :=
      (LinearIndependent.iff_fractionRing ℤ ℚ).mp hli
    have hli'' : LinearIndependent ℚ (fun i => (⟨(castL N).comp L.subtype (b i), hLV (b i)⟩ : V)) :=
      LinearIndependent.of_comp V.subtype hli'
    have := hli''.fintype_card_le_finrank
    rw [Fintype.card_fin, hdimV] at this
    exact this
  · -- `≥`
    let bV := Module.finBasis ℚ V
    have hD : ∀ j, ∃ D : ℕ, 0 < D ∧ ∀ k, ∃ z : ℤ, (D : ℚ) * (bV j : Fin N → ℚ) k = z :=
      fun j => clear_denoms _
    choose D hDpos hDz using hD
    choose z hz using fun j k => hDz j k
    have hzL : ∀ j, (fun k => z j k) ∈ L := by
      intro j
      rw [hL, LinearMap.mem_ker, hφ]
      have hv := (hmemV _).mp (bV j).2
      funext i
      simp only [Pi.zero_apply]
      have : ∀ k, (z j k : ℚ) = (D j : ℚ) * (bV j : Fin N → ℚ) k := fun k => (hz j k).symm
      simp_rw [this]
      have h0 := hv i
      calc ∑ k, A i k * ((D j : ℚ) * (bV j : Fin N → ℚ) k)
          = (D j : ℚ) * ∑ k, A i k * (bV j : Fin N → ℚ) k := by
            rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun k _ => by ring
        _ = 0 := by rw [h0, mul_zero]
    let g : Fin (Module.finrank ℚ V) → L := fun j => ⟨fun k => z j k, hzL j⟩
    have hcast : ∀ j, (castL N).comp L.subtype (g j) = (D j : ℚ) • (bV j : Fin N → ℚ) := by
      intro j
      funext k
      simp [g, castL_apply, hz j k]
    have hli : LinearIndependent ℚ (fun j => (castL N).comp L.subtype (g j)) := by
      simp_rw [hcast]
      have h1 : LinearIndependent ℚ (fun j => (bV j : Fin N → ℚ)) :=
        bV.linearIndependent.map' V.subtype (Submodule.ker_subtype V)
      exact h1.units_smul (fun j => Units.mk0 (D j : ℚ) (by exact_mod_cast (hDpos j).ne'))
    have hli' : LinearIndependent ℤ g := by
      have := (LinearIndependent.iff_fractionRing ℤ ℚ).mpr hli
      exact LinearIndependent.of_comp _ this
    have := hli'.fintype_card_le_finrank
    rw [Fintype.card_fin, hdimV] at this
    exact this

/-! ### Two-adic norms of `q` and `z` -/

theorem padicValRat_qBase {b : ℕ} (hb : b = 3 ∨ b = 5) : padicValRat 2 (qBase b) = 3 := by
  have h8 : padicValRat 2 (8 : ℚ) = 3 := by
    have : (8 : ℚ) = ((2 ^ 3 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.prime_pow]; rfl
  rcases hb with rfl | rfl
  · have h9 : padicValRat 2 (9 : ℚ) = 0 := by
      have : (9 : ℚ) = ((9 : ℕ) : ℚ) := by norm_num
      rw [this, padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by decide)]; rfl
    rw [show qBase 3 = 8 / 9 by norm_num [qBase], padicValRat.div (by norm_num) (by norm_num), h8, h9]
    rfl
  · have h25 : padicValRat 2 (25 : ℚ) = 0 := by
      have : (25 : ℚ) = ((25 : ℕ) : ℚ) := by norm_num
      rw [this, padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by decide)]; rfl
    rw [show qBase 5 = 8 / 25 by norm_num [qBase], padicValRat.div (by norm_num) (by norm_num), h8,
      h25]
    rfl

theorem padicValRat_zPoint {b : ℕ} (hb : b = 3 ∨ b = 5) : padicValRat 2 (zPoint b) = 7 := by
  have h128 : padicValRat 2 (128 : ℚ) = 7 := by
    have : (128 : ℚ) = ((2 ^ 7 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.prime_pow]; rfl
  rcases hb with rfl | rfl
  · have h243 : padicValRat 2 (243 : ℚ) = 0 := by
      have : (243 : ℚ) = ((243 : ℕ) : ℚ) := by norm_num
      rw [this, padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by decide)]; rfl
    rw [show zPoint 3 = 128 / 243 by norm_num [zPoint], padicValRat.div (by norm_num) (by norm_num),
      h128, h243]
    rfl
  · have h3125 : padicValRat 2 (3125 : ℚ) = 0 := by
      have : (3125 : ℚ) = ((3125 : ℕ) : ℚ) := by norm_num
      rw [this, padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by decide)]; rfl
    rw [show zPoint 5 = 128 / 3125 by norm_num [zPoint], padicValRat.div (by norm_num) (by norm_num),
      h128, h3125]
    rfl

theorem norm_qBase {b : ℕ} (hb : b = 3 ∨ b = 5) : ‖(qBase b : ℚ_[2])‖ = 1 / 8 := by
  rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero (qBase_pos hb).ne', padicValRat_qBase hb]
  norm_num

theorem norm_zPoint {b : ℕ} (hb : b = 3 ∨ b = 5) : ‖(zPoint b : ℚ_[2])‖ = 1 / 128 := by
  rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero (zPoint_pos hb).ne', padicValRat_zPoint hb]
  norm_num

/-! ### A strictly Monge determinant -/

theorem sum_swap {n : ℕ} (f : Fin n → Fin n → ℤ) (μ : Equiv.Perm (Fin n)) {i i' : Fin n}
    (hne : i ≠ i') :
    ∑ x, f x ((μ * Equiv.swap i i') x) + (f i (μ i) + f i' (μ i')) =
      ∑ x, f x (μ x) + (f i (μ i') + f i' (μ i)) := by
  classical
  have h1 : ∀ g : Fin n → ℤ, ∑ x, g x = g i + g i' + ∑ x ∈ (Finset.univ.erase i).erase i', g x := by
    intro g
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i),
      ← Finset.add_sum_erase _ _ (show i' ∈ Finset.univ.erase i from by simp [Ne.symm hne])]
    ring
  rw [h1 (fun x => f x ((μ * Equiv.swap i i') x)), h1 (fun x => f x (μ x))]
  have h2 : ∑ x ∈ (Finset.univ.erase i).erase i', f x ((μ * Equiv.swap i i') x) =
      ∑ x ∈ (Finset.univ.erase i).erase i', f x (μ x) := by
    refine Finset.sum_congr rfl fun x hx => ?_
    simp only [Finset.mem_erase, Finset.mem_univ, and_true] at hx
    rw [Equiv.Perm.mul_apply, Equiv.swap_apply_of_ne_of_ne hx.2 hx.1]
  rw [h2]
  simp only [Equiv.Perm.mul_apply, Equiv.swap_apply_left, Equiv.swap_apply_right]
  ring

theorem monge_perm_min {n : ℕ} (e : Fin n → Fin n → ℤ)
    (hm : ∀ i i' j j', i < i' → j < j' → e i j + e i' j' < e i j' + e i' j) :
    ∀ σ : Equiv.Perm (Fin n), σ ≠ 1 → ∑ i, e i i < ∑ i, e i (σ i) := by
  have hmin : ∀ μ : Equiv.Perm (Fin n), (∀ σ : Equiv.Perm (Fin n), ∑ i, e i (μ i) ≤ ∑ i, e i (σ i)) →
      μ = 1 := by
    intro μ hμ
    have hmono : StrictMono μ := by
      intro i i' hii'
      by_contra hcon
      have hle : μ i' ≤ μ i := not_lt.mp hcon
      have hlt : μ i' < μ i := lt_of_le_of_ne hle fun h => hii'.ne (μ.injective h).symm
      have h1 := hm i i' (μ i') (μ i) hii' hlt
      have h2 := sum_swap e μ hii'.ne
      have h3 := hμ (μ * Equiv.swap i i')
      linarith
    have h := Subsingleton.elim (hmono.orderIsoOfSurjective μ μ.surjective)
      (OrderIso.refl (Fin n))
    refine Equiv.ext fun x => ?_
    have := congrArg (fun f : Fin n ≃o Fin n => f x) h
    simpa using this
  intro σ hσ
  obtain ⟨μ, hμ⟩ := Finite.exists_min (fun σ : Equiv.Perm (Fin n) => ∑ i, e i (σ i))
  have hμ1 : μ = 1 := hmin μ hμ
  subst hμ1
  have h1 : ∑ i, e i ((1 : Equiv.Perm (Fin n)) i) ≤ ∑ i, e i (σ i) := hμ σ
  refine lt_of_le_of_ne (by simpa using h1) fun heq => hσ ?_
  apply hmin σ
  intro τ
  have := hμ τ
  simp only [Equiv.Perm.one_apply] at this heq
  rw [← heq]
  exact this

theorem prod_zpow_sum {K : Type*} [Field K] (q : K) (hq : q ≠ 0) {ι : Type*} (s : Finset ι)
    (f : ι → ℤ) : ∏ i ∈ s, q ^ f i = q ^ (∑ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => rw [Finset.prod_insert ha, Finset.sum_insert ha, ih, zpow_add₀ hq]

theorem det_zpow_ne_zero {n : ℕ} (e : Fin n → Fin n → ℤ)
    (hm : ∀ i i' j j', i < i' → j < j' → e i j + e i' j' < e i j' + e i' j)
    (x : ℚ_[2]) (hx0 : x ≠ 0) (hx : ‖x‖ = 1 / 8) :
    (Matrix.of fun i j => x ^ e i j).det ≠ 0 := by
  classical
  set S : Equiv.Perm (Fin n) → ℤ := fun σ => ∑ i, e (σ i) i with hS
  have hSlt : ∀ σ : Equiv.Perm (Fin n), σ ≠ 1 → S 1 < S σ := fun σ h =>
    monge_perm_min (fun i j => e j i) (fun i i' j j' hi hj => by
      have := hm j j' i i' hj hi
      linarith) σ h
  rw [Matrix.det_apply]
  have hterm : ∀ σ : Equiv.Perm (Fin n),
      (Equiv.Perm.sign σ) • ∏ i, (Matrix.of fun i j => x ^ e i j) (σ i) i =
        (Equiv.Perm.sign σ) • x ^ S σ := by
    intro σ
    simp only [Matrix.of_apply, hS]
    rw [prod_zpow_sum x hx0]
  simp_rw [hterm]
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ (1 : Equiv.Perm (Fin n)))]
  intro h0
  have hsplit : ∀ σ ∈ Finset.univ.erase (1 : Equiv.Perm (Fin n)),
      (Equiv.Perm.sign σ) • x ^ S σ = x ^ S 1 * ((Equiv.Perm.sign σ) • x ^ (S σ - S 1)) := by
    intro σ _
    rw [mul_smul_comm, ← zpow_add₀ hx0]
    congr 2
    ring
  rw [Finset.sum_congr rfl hsplit, ← Finset.mul_sum] at h0
  simp only [map_one, one_smul] at h0
  have hT : x ^ S 1 ≠ 0 := zpow_ne_zero _ hx0
  have h1 : 1 + ∑ σ ∈ Finset.univ.erase (1 : Equiv.Perm (Fin n)),
      (Equiv.Perm.sign σ) • x ^ (S σ - S 1) = 0 := by
    have : x ^ S 1 * (1 + ∑ σ ∈ Finset.univ.erase (1 : Equiv.Perm (Fin n)),
        (Equiv.Perm.sign σ) • x ^ (S σ - S 1)) = 0 := by linear_combination h0
    exact (mul_eq_zero.mp this).resolve_left hT
  have hR : ‖∑ σ ∈ Finset.univ.erase (1 : Equiv.Perm (Fin n)),
      (Equiv.Perm.sign σ) • x ^ (S σ - S 1)‖ ≤ 1 / 8 := by
    refine IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (by norm_num) fun σ hσ => ?_
    have hne : σ ≠ 1 := (Finset.mem_erase.mp hσ).1
    have hpos : 1 ≤ S σ - S 1 := by have := hSlt σ hne; omega
    obtain ⟨k, hk⟩ := Int.eq_ofNat_of_zero_le (by omega : 0 ≤ S σ - S 1)
    have hk0 : k ≠ 0 := by omega
    have hnorm : ‖x ^ (S σ - S 1)‖ ≤ 1 / 8 := by
      rw [hk, zpow_natCast, norm_pow, hx]
      exact pow_le_of_le_one (by norm_num) (by norm_num) hk0
    rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h
    · rw [h, one_smul]; exact hnorm
    · rw [h, Units.neg_smul, one_smul, norm_neg]; exact hnorm
  have h2 : ∑ σ ∈ Finset.univ.erase (1 : Equiv.Perm (Fin n)),
      (Equiv.Perm.sign σ) • x ^ (S σ - S 1) = -1 := by linear_combination h1
  rw [h2, norm_neg, norm_one] at hR
  norm_num at hR

/-! ### The exponent matrix is strictly Monge -/

/-- The exponent matrix `Phi(i - k)` on the columns `k = 2, 4, …, 2n`, rows `i = 1, …, n`. -/
def eMat (ε : ℕ → Bool) (n : ℕ) (i j : Fin n) : ℤ :=
  Phi ε n (((i : ℕ) : ℤ) + 1 - ((2 * ((j : ℕ) + 1) : ℕ) : ℤ))

theorem G_double (x : ℤ) : 2 * (x * (x - 1) / 2) = x * (x - 1) :=
  Int.two_mul_ediv_two_of_even (Int.even_mul_pred_self x)

theorem phi_monge (ε : ℕ → Bool) (n : ℕ) (i i' j j' : Fin n) (hi : i < i') (hj : j < j') :
    eMat ε n i j + eMat ε n i' j' < eMat ε n i j' + eMat ε n i' j := by
  have hi' : (i : ℕ) < i' := hi
  have hj' : (j : ℕ) < j' := hj
  have hi2 := i'.isLt
  have hj2 := j'.isLt
  unfold eMat Phi
  obtain ⟨p, hp⟩ : ∃ p : ℕ, p = 8 * n + (i : ℕ) + 1 - 2 * ((j' : ℕ) + 1) := ⟨_, rfl⟩
  obtain ⟨a, ha⟩ : ∃ a : ℕ, a = (i' : ℕ) - i := ⟨_, rfl⟩
  obtain ⟨c, hc⟩ : ∃ c : ℕ, c = 2 * ((j' : ℕ) - j) := ⟨_, rfl⟩
  have e1 : ((((8 * n : ℕ) : ℤ) + (((i : ℕ) : ℤ) + 1 - ((2 * ((j : ℕ) + 1) : ℕ) : ℤ)))).toNat =
      p + c := by omega
  have e2 : ((((8 * n : ℕ) : ℤ) + (((i' : ℕ) : ℤ) + 1 - ((2 * ((j' : ℕ) + 1) : ℕ) : ℤ)))).toNat =
      p + a := by omega
  have e3 : ((((8 * n : ℕ) : ℤ) + (((i : ℕ) : ℤ) + 1 - ((2 * ((j' : ℕ) + 1) : ℕ) : ℤ)))).toNat =
      p := by omega
  have e4 : ((((8 * n : ℕ) : ℤ) + (((i' : ℕ) : ℤ) + 1 - ((2 * ((j : ℕ) + 1) : ℕ) : ℤ)))).toNat =
      p + a + c := by omega
  rw [e1, e2, e3, e4]
  have hC1 := prefixCount_le_add ε p a
  have hC2 := prefixCount_mono ε (show p + c ≤ p + a + c by omega)
  have g1 := G_double (((i : ℕ) : ℤ) + 1 - ((2 * ((j : ℕ) + 1) : ℕ) : ℤ))
  have g2 := G_double (((i' : ℕ) : ℤ) + 1 - ((2 * ((j' : ℕ) + 1) : ℕ) : ℤ))
  have g3 := G_double (((i : ℕ) : ℤ) + 1 - ((2 * ((j' : ℕ) + 1) : ℕ) : ℤ))
  have g4 := G_double (((i' : ℕ) : ℤ) + 1 - ((2 * ((j : ℕ) + 1) : ℕ) : ℤ))
  generalize (((i : ℕ) : ℤ) + 1 - ((2 * ((j : ℕ) + 1) : ℕ) : ℤ)) *
    (((i : ℕ) : ℤ) + 1 - ((2 * ((j : ℕ) + 1) : ℕ) : ℤ) - 1) / 2 = G1 at *
  generalize (((i' : ℕ) : ℤ) + 1 - ((2 * ((j' : ℕ) + 1) : ℕ) : ℤ)) *
    (((i' : ℕ) : ℤ) + 1 - ((2 * ((j' : ℕ) + 1) : ℕ) : ℤ) - 1) / 2 = G2 at *
  generalize (((i : ℕ) : ℤ) + 1 - ((2 * ((j' : ℕ) + 1) : ℕ) : ℤ)) *
    (((i : ℕ) : ℤ) + 1 - ((2 * ((j' : ℕ) + 1) : ℕ) : ℤ) - 1) / 2 = G3 at *
  generalize (((i' : ℕ) : ℤ) + 1 - ((2 * ((j : ℕ) + 1) : ℕ) : ℤ)) *
    (((i' : ℕ) : ℤ) + 1 - ((2 * ((j : ℕ) + 1) : ℕ) : ℤ) - 1) / 2 = G4 at *
  have ha' : (a : ℤ) = (i' : ℕ) - (i : ℕ) := by omega
  have hc' : (c : ℤ) = 2 * ((j' : ℕ) - (j : ℕ)) := by omega
  have hG : 2 * (G1 + G2 - G3 - G4) = 2 * (-((a : ℤ) * c)) := by
    rw [ha', hc']
    push_cast at g1 g2 g3 g4
    linear_combination g1 + g2 - g3 - g4
  have hG' : G1 + G2 - G3 - G4 = -((a : ℤ) * c) := by linarith
  have ha1 : (1 : ℤ) ≤ a := by omega
  have hc2 : (2 : ℤ) ≤ c := by omega
  have hac : (a : ℤ) * 2 ≤ a * c := by nlinarith
  have hC1' : (prefixCount ε (p + a) : ℤ) ≤ prefixCount ε p + a := by exact_mod_cast hC1
  have hC2' : (prefixCount ε (p + c) : ℤ) ≤ prefixCount ε (p + a + c) := by exact_mod_cast hC2
  linarith

/-! ### The matrix `A` has rank `n` -/

/-- The matrix `A` as a rational matrix, rows `i = 1, …, n`, columns `k = 0, …, 2n`. -/
def Amat (ε : ℕ → Bool) (n b : ℕ) : Matrix (Fin n) (Fin (2 * n + 1)) ℚ :=
  Matrix.of fun i k => matA ε n b ((i : ℕ) + 1) k

theorem kerSet_eq (ε : ℕ → Bool) (n b : ℕ) :
    kerSet ε n b = {Z : Fin (2 * n + 1) → ℤ | ∀ i, ∑ k, Amat ε n b i k * (Z k : ℚ) = 0} := rfl

theorem det_Qmat_ne_zero {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n : ℕ) :
    (Matrix.of fun i j : Fin n => qBase b ^ eMat ε n i j).det ≠ 0 := by
  intro h0
  have h1 := det_zpow_ne_zero (eMat ε n) (fun i i' j j' => phi_monge ε n i i' j j')
    (qBase b : ℚ_[2]) (by exact_mod_cast (qBase_pos hb).ne') (norm_qBase hb)
  apply h1
  have := congrArg (Rat.castHom ℚ_[2]) h0
  rw [map_zero, RingHom.map_det] at this
  convert this using 2
  ext i j
  simp

theorem Amat_rank {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n : ℕ) :
    (Amat ε n b).rank = n := by
  have hh := hq_ne hb
  let col : Fin n → Fin (2 * n + 1) := fun j => ⟨2 * ((j : ℕ) + 1), by have := j.isLt; omega⟩
  let S : Matrix (Fin n) (Fin n) ℚ := Matrix.of fun (i j : Fin n) => Amat ε n b i (col j)
  have hS : S = Matrix.of fun (i j : Fin n) => ((8 : ℚ) ^ (-minExp ε n ((i : ℕ) + 1)) *
      ((b : ℚ) ^ 2) ^ (maxExp ε n ((i : ℕ) + 1))) *
      ((8 : ℚ) ^ profO n (2 * ((j : ℕ) + 1)) / ((b : ℚ) ^ 2) ^ profS n (2 * ((j : ℕ) + 1)) *
        qBase b ^ eMat ε n i j) := by
    ext i j
    simp only [S, Amat, Matrix.of_apply, col, eMat]
    rw [matA_eq hb]
    push_cast
    rfl
  have hdet : S.det ≠ 0 := by
    rw [hS]
    set Qm : Matrix (Fin n) (Fin n) ℚ := Matrix.of fun i j => qBase b ^ eMat ε n i j with hQm
    have h2 : (Matrix.of fun (i j : Fin n) => ((8 : ℚ) ^ (-minExp ε n ((i : ℕ) + 1)) *
        ((b : ℚ) ^ 2) ^ (maxExp ε n ((i : ℕ) + 1))) *
        ((8 : ℚ) ^ profO n (2 * ((j : ℕ) + 1)) / ((b : ℚ) ^ 2) ^ profS n (2 * ((j : ℕ) + 1)) *
          qBase b ^ eMat ε n i j)) =
        Matrix.of fun (i j : Fin n) => ((8 : ℚ) ^ (-minExp ε n ((i : ℕ) + 1)) *
          ((b : ℚ) ^ 2) ^ (maxExp ε n ((i : ℕ) + 1))) *
          (Matrix.of fun (i j : Fin n) => ((8 : ℚ) ^ profO n (2 * ((j : ℕ) + 1)) /
            ((b : ℚ) ^ 2) ^ profS n (2 * ((j : ℕ) + 1))) * Qm i j) i j := by
      ext i j; simp [Qm]
    rw [h2, Matrix.det_mul_column, Matrix.det_mul_row]
    refine mul_ne_zero (Finset.prod_ne_zero_iff.mpr fun i _ => ?_)
      (mul_ne_zero (Finset.prod_ne_zero_iff.mpr fun j _ => ?_) (det_Qmat_ne_zero hb ε n))
    · exact mul_ne_zero (zpow_ne_zero _ (by norm_num)) (zpow_ne_zero _ hh)
    · exact div_ne_zero (pow_ne_zero _ (by norm_num)) (pow_ne_zero _ hh)
  rw [← Matrix.rank_transpose]
  have hinj : Function.Injective (Amat ε n b).transpose.mulVecLin := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro γ hγ
    apply Matrix.eq_zero_of_vecMul_eq_zero hdet
    funext j
    have h1 := congrFun hγ (col j)
    simp only [Matrix.mulVecLin_apply, Matrix.mulVec, dotProduct, Matrix.transpose_apply,
      Pi.zero_apply] at h1
    simp only [Matrix.vecMul, dotProduct, S, Matrix.of_apply, Pi.zero_apply]
    rw [← h1]
    exact Finset.sum_congr rfl fun i _ => mul_comm _ _
  unfold Matrix.rank
  rw [LinearMap.finrank_range_of_inj hinj, Module.finrank_fin_fun]

theorem finrank_kerSet {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n : ℕ) :
    Module.finrank ℤ (Submodule.span ℤ (kerSet ε n b)) = n + 1 := by
  rw [kerSet_eq, finrank_span_int_ker (Amat ε n b) (Amat_rank hb ε n)]
  omega

/-! ### Integrality of the original pair -/

/-- One summand of `Omega` is an integer when `2s + 2e + 5m <= E`. -/
theorem int_pow_term {b : ℕ} (hb : b = 3 ∨ b = 5) (o s t e m E : ℕ) (Z : ℤ)
    (h : 2 * s + 2 * e + 5 * m ≤ E) :
    ∃ x : ℤ, (b : ℚ) ^ (E + 2 * t) * ((8 : ℚ) ^ o * Z / ((b : ℚ) ^ 2) ^ (s + t)) *
      (qBase b ^ e * zPoint b ^ m) = x := by
  obtain ⟨u, rfl⟩ := Nat.exists_eq_add_of_le h
  have hB : (b : ℚ) ≠ 0 := (b_cases hb).1
  refine ⟨Z * 8 ^ (o + e) * 128 ^ m * (b : ℤ) ^ u, ?_⟩
  unfold qBase zPoint
  push_cast
  rw [div_pow, div_pow, ← pow_mul, ← pow_mul, ← pow_mul]
  have h1 : (b : ℚ) ^ (2 * s + 2 * e + 5 * m + u + 2 * t) =
      (b : ℚ) ^ (2 * (s + t)) * (b : ℚ) ^ (2 * e) * (b : ℚ) ^ (5 * m) * (b : ℚ) ^ u := by
    rw [← pow_add, ← pow_add, ← pow_add]; congr 1; ring
  rw [h1]
  have h2 : (b : ℚ) ^ (2 * (s + t)) ≠ 0 := pow_ne_zero _ hB
  have h3 : (b : ℚ) ^ (2 * e) ≠ 0 := pow_ne_zero _ hB
  have h4 : (b : ℚ) ^ (5 * m) ≠ 0 := pow_ne_zero _ hB
  field_simp
  ring

theorem exponent_le (ε : ℕ → Bool) (n k a : ℕ) (hk : k ≤ 2 * n) (ha : a + k ≤ 8 * n) :
    2 * profS n k + 2 * (8 * n * k + (a * (a - 1) / 2 + prefixCount ε a)) + 5 * (k + a) ≤
      capE n := by
  have hC := prefixCount_le ε a
  have hev : 2 * (a * (a - 1) / 2) = a * (a - 1) :=
    Nat.two_mul_div_two_of_even (Nat.even_mul_pred_self a)
  have h2 := profS_spec n k hk
  have hz : a * (a - 1) + a = a * a := by
    rcases a with _ | a
    · simp
    · simp [Nat.mul_succ]
  unfold capE
  generalize a * (a - 1) / 2 = B at *
  generalize a * (a - 1) = W at *
  generalize prefixCount ε a = Cc at *
  rcases (by omega : k + 2 ≤ 2 * n ∨ k + 1 = 2 * n ∨ k = 2 * n) with hk1 | hk1 | hk1
  · zify at *
    have hd : (0 : ℤ) ≤ ((8 : ℤ) * n - k - a) * (8 * n - k + a + 6) :=
      mul_nonneg (by linarith) (by linarith)
    have hd2 : (0 : ℤ) ≤ ((2 : ℤ) * n - k - 2) * (2 * n - k) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith
  · obtain ⟨m, rfl, rfl⟩ : ∃ m, n = m + 1 ∧ k = 2 * m + 1 := ⟨n - 1, by omega, by omega⟩
    have hs : profS (m + 1) (2 * m + 1) ≤ 2 * m + 1 := by
      have := h2.1
      zify at *
      nlinarith
    zify at *
    have hd : (0 : ℤ) ≤ (8 * ((m : ℤ) + 1) - (2 * m + 1) - a) *
        (8 * ((m : ℤ) + 1) - (2 * m + 1) + a + 6) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith
  · subst hk1
    zify at *
    have hd : (0 : ℤ) ≤ ((8 : ℤ) * n - 2 * n - a) * (8 * n - 2 * n + a + 6) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith

/-- The integers inside `ℚ`, as a subring. -/
def intRange : Subring ℚ := (Int.castRingHom ℚ).range

theorem mem_intRange {x : ℚ} : x ∈ intRange ↔ ∃ t : ℤ, (t : ℚ) = x := by
  simp [intRange]

theorem int_mem (t : ℤ) : (t : ℚ) ∈ intRange := mem_intRange.mpr ⟨t, rfl⟩

theorem omega_snd_mem {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n t : ℕ)
    (Z : Fin (2 * n + 1) → ℤ) : (omega ε n b t (rowVec n b t Z)).2 ∈ intRange := by
  unfold omega Qval
  dsimp only
  rw [Finset.mul_sum]
  refine intRange.sum_mem fun k _ => ?_
  have hk : (k : ℕ) ≤ 2 * n := by omega
  have h := exponent_le ε n k 0 hk (by omega)
  have h0 : prefixCount ε 0 = 0 := by simp [prefixCount]
  rw [h0] at h
  obtain ⟨x, hx⟩ := int_pow_term hb (profO n k) (profS n k) t (8 * n * k) k (capE n) (Z k)
    (by simpa using h)
  refine mem_intRange.mpr ⟨x, ?_⟩
  rw [← hx]
  unfold rowVec
  rw [mul_pow, ← pow_mul]
  ring

theorem omega_fst_mem {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n t : ℕ)
    (Z : Fin (2 * n + 1) → ℤ) : (omega ε n b t (rowVec n b t Z)).1 ∈ intRange := by
  unfold omega Pval
  dsimp only
  rw [Finset.mul_sum]
  refine intRange.sum_mem fun k _ => ?_
  rw [Finset.mul_sum, Finset.mul_sum]
  refine intRange.sum_mem fun a ha => ?_
  have hk : (k : ℕ) ≤ 2 * n := by omega
  have ha' : a + (k : ℕ) ≤ 8 * n := by have := Finset.mem_range.mp ha; omega
  have h := exponent_le ε n k a hk ha'
  obtain ⟨x, hx⟩ := int_pow_term hb (profO n k) (profS n k) t
    (8 * n * k + (a * (a - 1) / 2 + prefixCount ε a)) (k + a) (capE n) (Z k) h
  refine mem_intRange.mpr ⟨x, ?_⟩
  rw [← hx]
  unfold rowVec
  rw [mul_pow, ← pow_mul]
  ring

theorem omega_int {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n t : ℕ)
    (Z : Fin (2 * n + 1) → ℤ) :
    ∃ x y : ℤ, omega ε n b t (rowVec n b t Z) = ((x : ℚ), (y : ℚ)) := by
  obtain ⟨x, hx⟩ := mem_intRange.mp (omega_fst_mem hb ε n t Z)
  obtain ⟨y, hy⟩ := mem_intRange.mp (omega_snd_mem hb ε n t Z)
  exact ⟨x, y, Prod.ext hx.symm hy.symm⟩

/-! ### Independence of `t` -/

theorem Qval_smul (n b : ℕ) (c : ℚ) (r : Fin (2 * n + 1) → ℚ) :
    Qval n b (fun k => c * r k) = c * Qval n b r := by
  unfold Qval
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun k _ => by ring

theorem Pval_smul (ε : ℕ → Bool) (n b : ℕ) (c : ℚ) (r : Fin (2 * n + 1) → ℚ) :
    Pval ε n b (fun k => c * r k) = c * Pval ε n b r := by
  unfold Pval
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun k _ => by ring

theorem omega_eq_smul {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n t : ℕ)
    (Z : Fin (2 * n + 1) → ℤ) :
    omega ε n b t (rowVec n b t Z) =
      ((b : ℚ) ^ capE n * Pval ε n b (rowVec n b 0 Z),
       (b : ℚ) ^ capE n * Qval n b (rowVec n b 0 Z)) := by
  have hh := hq_ne hb
  have hr : rowVec n b t Z = fun k => (((b : ℚ) ^ 2) ^ t)⁻¹ * rowVec n b 0 Z k := by
    funext k
    unfold rowVec
    rw [pow_add]
    simp only [add_zero]
    field_simp
  have hb2 : (b : ℚ) ^ (capE n + 2 * t) = (b : ℚ) ^ capE n * ((b : ℚ) ^ 2) ^ t := by
    rw [pow_add, pow_mul]
  unfold omega
  rw [hr, Pval_smul, Qval_smul, hb2]
  have h2 : ((b : ℚ) ^ 2) ^ t ≠ 0 := pow_ne_zero _ hh
  refine Prod.ext ?_ ?_
  · dsimp only
    field_simp
  · dsimp only
    field_simp

theorem omega_indep {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n t t' : ℕ)
    (Z : Fin (2 * n + 1) → ℤ) :
    omega ε n b t (rowVec n b t Z) = omega ε n b t' (rowVec n b t' Z) := by
  rw [omega_eq_smul hb, omega_eq_smul hb]

/-! ### Height of the original pair -/

theorem sum_geom_le {z : ℚ} (hz0 : 0 ≤ z) (hz : z ≤ 128 / 243) (N : ℕ) :
    ∑ i ∈ Finset.range N, z ^ i ≤ 243 / 115 := by
  have h := geom_sum_mul_neg z N
  have hzN : 0 ≤ z ^ N := pow_nonneg hz0 N
  nlinarith

theorem qpow_le {b : ℕ} (hb : b = 3 ∨ b = 5) (n k : ℕ) (hk : k ≤ 2 * n) :
    qBase b ^ (profO n k) * qBase b ^ (8 * n * k) ≤ qBase b ^ (n ^ 2) := by
  rw [← pow_add]
  refine pow_le_pow_of_le_one (qBase_pos hb).le (qBase_lt_one hb).le ?_
  have h := (profO_spec n k hk).1
  have h2 : k ^ 2 ≤ 2 * n * k := by nlinarith
  zify
  nlinarith

theorem abs_Qval_le {b : ℕ} (hb : b = 3 ∨ b = 5) (n : ℕ) (r : Fin (2 * n + 1) → ℚ) (c : ℚ)
    (hc : 0 ≤ c) (hr : ∀ k : Fin (2 * n + 1), |r k| ≤ qBase b ^ profO n k * c) :
    |Qval n b r| ≤ qBase b ^ (n ^ 2) * c * (243 / 115) := by
  have hq0 := (qBase_pos hb).le
  have hz0 := (zPoint_pos hb).le
  unfold Qval
  calc |∑ k : Fin (2 * n + 1), r k * (qBase b ^ (8 * n) * zPoint b) ^ (k : ℕ)|
      ≤ ∑ k : Fin (2 * n + 1), |r k * (qBase b ^ (8 * n) * zPoint b) ^ (k : ℕ)| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ k : Fin (2 * n + 1), qBase b ^ (n ^ 2) * c * zPoint b ^ (k : ℕ) := by
        refine Finset.sum_le_sum fun k _ => ?_
        have hk : (k : ℕ) ≤ 2 * n := by omega
        rw [abs_mul, abs_of_nonneg (pow_nonneg (mul_nonneg (pow_nonneg hq0 _) hz0) _), mul_pow,
          ← pow_mul]
        have h1 := qpow_le hb n k hk
        calc |r k| * (qBase b ^ (8 * n * (k : ℕ)) * zPoint b ^ (k : ℕ))
            ≤ (qBase b ^ profO n k * c) * (qBase b ^ (8 * n * (k : ℕ)) * zPoint b ^ (k : ℕ)) :=
              mul_le_mul_of_nonneg_right (hr k) (by positivity)
          _ = (qBase b ^ profO n k * qBase b ^ (8 * n * (k : ℕ))) * c * zPoint b ^ (k : ℕ) := by ring
          _ ≤ qBase b ^ (n ^ 2) * c * zPoint b ^ (k : ℕ) := by gcongr
    _ = qBase b ^ (n ^ 2) * c * ∑ k ∈ Finset.range (2 * n + 1), zPoint b ^ k := by
        rw [Finset.mul_sum, Fin.sum_univ_eq_sum_range (fun k => qBase b ^ (n ^ 2) * c * zPoint b ^ k)]
    _ ≤ qBase b ^ (n ^ 2) * c * (243 / 115) :=
        mul_le_mul_of_nonneg_left (sum_geom_le hz0 (zPoint_le hb) _) (by positivity)

theorem abs_Pval_le {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n : ℕ)
    (r : Fin (2 * n + 1) → ℚ) (c : ℚ)
    (hc : 0 ≤ c) (hr : ∀ k : Fin (2 * n + 1), |r k| ≤ qBase b ^ profO n k * c) :
    |Pval ε n b r| ≤ qBase b ^ (n ^ 2) * c * (243 / 115) ^ 2 := by
  have hq0 := (qBase_pos hb).le
  have hq1 := (qBase_lt_one hb).le
  have hz0 := (zPoint_pos hb).le
  have hinner : ∀ k : Fin (2 * n + 1), |∑ a ∈ Finset.range (8 * n - (k : ℕ) + 1),
      qBase b ^ (a * (a - 1) / 2 + prefixCount ε a) * zPoint b ^ a| ≤ 243 / 115 := by
    intro k
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    refine le_trans (Finset.sum_le_sum fun a _ => ?_) (sum_geom_le hz0 (zPoint_le hb) (8 * n - (k : ℕ) + 1))
    rw [abs_of_nonneg (by positivity)]
    exact mul_le_of_le_one_left (pow_nonneg hz0 _) (pow_le_one₀ hq0 hq1)
  unfold Pval
  calc |∑ k : Fin (2 * n + 1), r k * (qBase b ^ (8 * n) * zPoint b) ^ (k : ℕ) *
        ∑ a ∈ Finset.range (8 * n - (k : ℕ) + 1),
          qBase b ^ (a * (a - 1) / 2 + prefixCount ε a) * zPoint b ^ a|
      ≤ ∑ k : Fin (2 * n + 1), |r k * (qBase b ^ (8 * n) * zPoint b) ^ (k : ℕ) *
        ∑ a ∈ Finset.range (8 * n - (k : ℕ) + 1),
          qBase b ^ (a * (a - 1) / 2 + prefixCount ε a) * zPoint b ^ a| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ k : Fin (2 * n + 1), qBase b ^ (n ^ 2) * c * zPoint b ^ (k : ℕ) * (243 / 115) := by
        refine Finset.sum_le_sum fun k _ => ?_
        have hk : (k : ℕ) ≤ 2 * n := by omega
        rw [abs_mul, abs_mul, abs_of_nonneg (pow_nonneg (mul_nonneg (pow_nonneg hq0 _) hz0) _),
          mul_pow, ← pow_mul]
        have h1 := qpow_le hb n k hk
        have h2 : |r k| * (qBase b ^ (8 * n * (k : ℕ)) * zPoint b ^ (k : ℕ)) ≤
            qBase b ^ (n ^ 2) * c * zPoint b ^ (k : ℕ) := by
          calc |r k| * (qBase b ^ (8 * n * (k : ℕ)) * zPoint b ^ (k : ℕ))
              ≤ (qBase b ^ profO n k * c) * (qBase b ^ (8 * n * (k : ℕ)) * zPoint b ^ (k : ℕ)) :=
                mul_le_mul_of_nonneg_right (hr k) (by positivity)
            _ = (qBase b ^ profO n k * qBase b ^ (8 * n * (k : ℕ))) * c * zPoint b ^ (k : ℕ) := by
                ring
            _ ≤ qBase b ^ (n ^ 2) * c * zPoint b ^ (k : ℕ) := by gcongr
        exact mul_le_mul h2 (hinner k) (abs_nonneg _) (by positivity)
    _ = qBase b ^ (n ^ 2) * c * (243 / 115) * ∑ k ∈ Finset.range (2 * n + 1), zPoint b ^ k := by
        rw [Fin.sum_univ_eq_sum_range
          (fun k => qBase b ^ (n ^ 2) * c * zPoint b ^ k * (243 / 115)) (2 * n + 1), Finset.mul_sum]
        exact Finset.sum_congr rfl fun k _ => by ring
    _ ≤ qBase b ^ (n ^ 2) * c * (243 / 115) * (243 / 115) :=
        mul_le_mul_of_nonneg_left (sum_geom_le hz0 (zPoint_le hb) _) (by positivity)
    _ = qBase b ^ (n ^ 2) * c * (243 / 115) ^ 2 := by ring

theorem profHeight_nonneg (n b : ℕ) (Z : Fin (2 * n + 1) → ℤ) : 0 ≤ profHeight n b Z := by
  unfold profHeight
  refine le_trans ?_ (Finset.le_sup' _ (Finset.mem_univ (0 : Fin (2 * n + 1))))
  positivity

theorem abs_rowVec_le {b : ℕ} (hb : b = 3 ∨ b = 5) (n t : ℕ) (Z : Fin (2 * n + 1) → ℤ)
    (k : Fin (2 * n + 1)) :
    |rowVec n b t Z k| ≤ qBase b ^ profO n k * (profHeight n b Z / ((b : ℚ) ^ 2) ^ t) := by
  have hh := hq_ne hb
  have hk : (k : ℕ) ≤ 2 * n := by omega
  have h3 := profO_add_profW n k hk
  have hF : |(Z k : ℚ)| / ((b : ℚ) ^ 2) ^ profW n k ≤ profHeight n b Z :=
    Finset.le_sup' (fun k : Fin (2 * n + 1) => |(Z k : ℚ)| / ((b : ℚ) ^ 2) ^ profW n k)
      (Finset.mem_univ k)
  have hq : 0 ≤ qBase b ^ profO n k := pow_nonneg (qBase_pos hb).le _
  have hht : 0 < ((b : ℚ) ^ 2) ^ t := pow_pos (by positivity) _
  have heq : |rowVec n b t Z k| = qBase b ^ profO n k *
      (|(Z k : ℚ)| / ((b : ℚ) ^ 2) ^ profW n k / ((b : ℚ) ^ 2) ^ t) := by
    unfold rowVec
    have hs : ((b : ℚ) ^ 2) ^ (profS n k + t) =
        ((b : ℚ) ^ 2) ^ profO n k * ((b : ℚ) ^ 2) ^ profW n k * ((b : ℚ) ^ 2) ^ t := by
      rw [← pow_add, ← pow_add]; congr 1; omega
    have hq' : qBase b ^ profO n k = 8 ^ profO n k / ((b : ℚ) ^ 2) ^ profO n k := by
      unfold qBase; rw [div_pow, ← pow_mul]
    rw [hs, hq', abs_div, abs_mul, abs_of_pos (by positivity : (0 : ℚ) < ((b : ℚ) ^ 2) ^ profO n k *
      ((b : ℚ) ^ 2) ^ profW n k * ((b : ℚ) ^ 2) ^ t), abs_of_nonneg (by positivity : (0 : ℚ) ≤ 8 ^ profO n k)]
    have h1 : ((b : ℚ) ^ 2) ^ profO n k ≠ 0 := pow_ne_zero _ hh
    have h2 : ((b : ℚ) ^ 2) ^ profW n k ≠ 0 := pow_ne_zero _ hh
    have h4 : ((b : ℚ) ^ 2) ^ t ≠ 0 := pow_ne_zero _ hh
    field_simp
  rw [heq]
  exact mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right hF hht.le) hq

theorem omega_height {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n t : ℕ)
    (Z : Fin (2 * n + 1) → ℤ) :
    max |(omega ε n b t (rowVec n b t Z)).1| |(omega ε n b t (rowVec n b t Z)).2| ≤
      5 * profHeight n b Z * (b : ℚ) ^ capE n * qBase b ^ (n ^ 2) := by
  have hh := hq_ne hb
  have hF := profHeight_nonneg n b Z
  have hht : 0 < ((b : ℚ) ^ 2) ^ t := pow_pos (by positivity) _
  have hc : 0 ≤ profHeight n b Z / ((b : ℚ) ^ 2) ^ t := by positivity
  have hb2 : (b : ℚ) ^ (capE n + 2 * t) = (b : ℚ) ^ capE n * ((b : ℚ) ^ 2) ^ t := by
    rw [pow_add, pow_mul]
  have hbpos : 0 ≤ (b : ℚ) ^ capE n := by positivity
  have hq : 0 ≤ qBase b ^ (n ^ 2) := pow_nonneg (qBase_pos hb).le _
  have hP := abs_Pval_le hb ε n (rowVec n b t Z) _ hc (abs_rowVec_le hb n t Z)
  have hQ := abs_Qval_le hb n (rowVec n b t Z) _ hc (abs_rowVec_le hb n t Z)
  have key : (b : ℚ) ^ (capE n + 2 * t) * (qBase b ^ (n ^ 2) *
      (profHeight n b Z / ((b : ℚ) ^ 2) ^ t) * (243 / 115) ^ 2) =
      (b : ℚ) ^ capE n * qBase b ^ (n ^ 2) * profHeight n b Z * (243 / 115) ^ 2 := by
    rw [hb2]; field_simp
  have key1 : (b : ℚ) ^ (capE n + 2 * t) * (qBase b ^ (n ^ 2) *
      (profHeight n b Z / ((b : ℚ) ^ 2) ^ t) * (243 / 115)) =
      (b : ℚ) ^ capE n * qBase b ^ (n ^ 2) * profHeight n b Z * (243 / 115) := by
    rw [hb2]; field_simp
  have hB0 : 0 ≤ (b : ℚ) ^ (capE n + 2 * t) := by positivity
  have hX : 0 ≤ (b : ℚ) ^ capE n * qBase b ^ (n ^ 2) * profHeight n b Z := by positivity
  unfold omega
  dsimp only
  refine max_le ?_ ?_
  · rw [abs_mul, abs_of_nonneg hB0]
    calc (b : ℚ) ^ (capE n + 2 * t) * |Pval ε n b (rowVec n b t Z)|
        ≤ (b : ℚ) ^ (capE n + 2 * t) * (qBase b ^ (n ^ 2) *
          (profHeight n b Z / ((b : ℚ) ^ 2) ^ t) * (243 / 115) ^ 2) :=
          mul_le_mul_of_nonneg_left hP hB0
      _ = (b : ℚ) ^ capE n * qBase b ^ (n ^ 2) * profHeight n b Z * (243 / 115) ^ 2 := key
      _ ≤ _ := by nlinarith
  · rw [abs_mul, abs_of_nonneg hB0]
    calc (b : ℚ) ^ (capE n + 2 * t) * |Qval n b (rowVec n b t Z)|
        ≤ (b : ℚ) ^ (capE n + 2 * t) * (qBase b ^ (n ^ 2) *
          (profHeight n b Z / ((b : ℚ) ^ 2) ^ t) * (243 / 115)) :=
          mul_le_mul_of_nonneg_left hQ hB0
      _ = (b : ℚ) ^ capE n * qBase b ^ (n ^ 2) * profHeight n b Z * (243 / 115) := key1
      _ ≤ _ := by nlinarith

/-! ### Two-adic precision -/

theorem prec_le (n k m : ℕ) (hn : 1 ≤ n) (hk : k ≤ 2 * n) (hm : 8 * n + n + 1 ≤ m) :
    capW0 n ≤ 3 * profO n k + 3 * (8 * n * k) + 3 * ((m - k) * (m - k - 1) / 2) + 7 * m := by
  obtain ⟨e, he⟩ : ∃ e, m = 9 * n + 1 + e := ⟨m - (9 * n + 1), by omega⟩
  obtain ⟨j, hj⟩ : ∃ j, j = m - k := ⟨_, rfl⟩
  rw [← hj]
  have hj1 : 1 ≤ j := by omega
  have hjk : j + k = m := by omega
  have hev : 2 * (j * (j - 1) / 2) = j * (j - 1) :=
    Nat.two_mul_div_two_of_even (Nat.even_mul_pred_self j)
  have hT : 2 * (3 * n * (n - 1) / 2) = 3 * n * (n - 1) := by
    have : 3 * n * (n - 1) = 2 * (3 * (n * (n - 1) / 2)) := by
      have h2 := Nat.two_mul_div_two_of_even (Nat.even_mul_pred_self n)
      rw [mul_assoc]; omega
    omega
  have ho := (profO_spec n k hk).1
  unfold capW0 capV
  generalize j * (j - 1) / 2 = J at *
  generalize 3 * n * (n - 1) / 2 = T at *
  generalize profO n k = o at *
  have hJj : ((j * (j - 1) : ℕ) : ℤ) = (j : ℤ) * ((j : ℤ) - 1) := by
    push_cast [Nat.cast_sub hj1]; ring
  have hTn : ((3 * n * (n - 1) : ℕ) : ℤ) = 3 * (n : ℤ) * ((n : ℤ) - 1) := by
    push_cast [Nat.cast_sub hn]; ring
  have hev' : (2 : ℤ) * J = (j : ℤ) * ((j : ℤ) - 1) := by rw [← hJj]; exact_mod_cast hev
  have hT' : (2 : ℤ) * T = 3 * (n : ℤ) * ((n : ℤ) - 1) := by rw [← hTn]; exact_mod_cast hT
  have hjz : (j : ℤ) = 9 * n + 1 - k + e := by omega
  have hmz : (m : ℤ) = 9 * n + 1 + e := by omega
  zify
  rw [hmz]
  have hd : (0 : ℤ) ≤ 2 * n - k := by omega
  have he0 : (0 : ℤ) ≤ e := by omega
  have hjpos : (0 : ℤ) ≤ (j : ℤ) + (9 * n + 1 - k) - 1 := by omega
  have hprod : (0 : ℤ) ≤ (e : ℤ) * ((j : ℤ) + (9 * n + 1 - k) - 1) := mul_nonneg he0 hjpos
  have hjj : (j : ℤ) * ((j : ℤ) - 1) = (9 * (n : ℤ) + 1 - k) * (9 * n - k) +
      (e : ℤ) * ((j : ℤ) + (9 * n + 1 - k) - 1) := by rw [hjz]; ring
  nlinarith [sq_nonneg ((2 : ℤ) * n - k)]

theorem norm_eight : ‖((8 : ℚ) : ℚ_[2])‖ = 1 / 8 := by
  rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero (by norm_num)]
  have h8 : padicValRat 2 (8 : ℚ) = 3 := by
    have : (8 : ℚ) = ((2 ^ 3 : ℕ) : ℚ) := by norm_num
    rw [this, padicValRat.of_nat, padicValNat.prime_pow]; rfl
  rw [h8]
  norm_num

theorem norm_bq {b : ℕ} (hb : b = 3 ∨ b = 5) : ‖((b : ℚ) : ℚ_[2])‖ = 1 := by
  rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero (b_cases hb).1]
  rcases hb with rfl | rfl
  · have : padicValRat 2 ((3 : ℕ) : ℚ) = 0 := by
      rw [padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by decide)]; rfl
    rw [this]; norm_num
  · have : padicValRat 2 ((5 : ℕ) : ℚ) = 0 := by
      rw [padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by decide)]; rfl
    rw [this]; norm_num

theorem norm_eight' : ‖(8 : ℚ_[2])‖ = 1 / 8 := by
  have := norm_eight
  push_cast at this
  exact this

theorem norm_bq' {b : ℕ} (hb : b = 3 ∨ b = 5) : ‖(b : ℚ_[2])‖ = 1 := by
  have := norm_bq hb
  push_cast at this
  exact this

theorem norm_qz {b : ℕ} (hb : b = 3 ∨ b = 5) (e m : ℕ) :
    ‖((qBase b ^ e * zPoint b ^ m : ℚ) : ℚ_[2])‖ = (1 / 8 : ℝ) ^ e * (1 / 128 : ℝ) ^ m := by
  push_cast
  rw [norm_mul, norm_pow, norm_pow, norm_qBase hb, norm_zPoint hb]

theorem norm_rowVec_le {b : ℕ} (hb : b = 3 ∨ b = 5) (n t : ℕ) (Z : Fin (2 * n + 1) → ℤ)
    (k : Fin (2 * n + 1)) :
    ‖((rowVec n b t Z k : ℚ) : ℚ_[2])‖ ≤ (1 / 8 : ℝ) ^ profO n k := by
  unfold rowVec
  push_cast
  rw [norm_div, norm_mul, norm_pow, norm_eight', norm_pow, norm_pow, norm_bq' hb]
  simp only [one_pow, div_one]
  have : ‖((Z k : ℤ) : ℚ_[2])‖ ≤ 1 := Padic.norm_int_le_one _
  calc (1 / 8 : ℝ) ^ profO n k * ‖((Z k : ℤ) : ℚ_[2])‖ ≤ (1 / 8 : ℝ) ^ profO n k * 1 :=
        mul_le_mul_of_nonneg_left this (by positivity)
    _ = _ := mul_one _

/-- `a_j = q^(binom(j,2) + C_j)`. -/
noncomputable def acoef (ε : ℕ → Bool) (b j : ℕ) : ℚ :=
  qBase b ^ (j * (j - 1) / 2 + prefixCount ε j)

/-- The contribution of `r_k` to the coefficient of `X^m` of `Q F`, times `z^m`. -/
noncomputable def wTerm (ε : ℕ → Bool) (n b : ℕ) (r : Fin (2 * n + 1) → ℚ)
    (k : Fin (2 * n + 1)) (m : ℕ) : ℚ :=
  r k * qBase b ^ (8 * n * (k : ℕ)) * ((if (k : ℕ) ≤ m then acoef ε b (m - k) else 0) *
    zPoint b ^ m)

/-- The `m`-th term of `Q(z) F_2(z)` as a Cauchy product. -/
noncomputable def uTerm (ε : ℕ → Bool) (n b : ℕ) (r : Fin (2 * n + 1) → ℚ) (m : ℕ) : ℚ_[2] :=
  ((∑ k : Fin (2 * n + 1), wTerm ε n b r k m : ℚ) : ℚ_[2])

/-- The `j`-th term of `F_2(z)`. -/
noncomputable def fTerm (ε : ℕ → Bool) (b j : ℕ) : ℚ_[2] :=
  ((qBase b ^ (j * (j - 1) / 2 + prefixCount ε j) * zPoint b ^ j : ℚ) : ℚ_[2])

theorem hasSum_F {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) :
    HasSum (fTerm ε b) (twoAdicF ε b) := by
  have hbound : ∀ j, ‖fTerm ε b j‖ ≤ ((1 / 2 : ℝ) ^ 7) ^ j := fun j => by
    unfold fTerm
    rw [norm_qz hb]
    have h1 : (1 / 8 : ℝ) ^ (j * (j - 1) / 2 + prefixCount ε j) ≤ 1 :=
      pow_le_one₀ (by norm_num) (by norm_num)
    calc (1 / 8 : ℝ) ^ (j * (j - 1) / 2 + prefixCount ε j) * (1 / 128 : ℝ) ^ j
        ≤ 1 * (1 / 128 : ℝ) ^ j := mul_le_mul_of_nonneg_right h1 (by positivity)
      _ = ((1 / 2 : ℝ) ^ 7) ^ j := by norm_num
  have hs : Summable (fTerm ε b) := by
    apply NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero
    rw [tendsto_zero_iff_norm_tendsto_zero, Nat.cofinite_eq_atTop]
    exact squeeze_zero (fun j => norm_nonneg _) hbound
      (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num))
  exact hs.hasSum

theorem hasSum_wTerm {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n : ℕ)
    (r : Fin (2 * n + 1) → ℚ) (k : Fin (2 * n + 1)) :
    HasSum (fun m => ((wTerm ε n b r k m : ℚ) : ℚ_[2]))
      (((r k * (qBase b ^ (8 * n) * zPoint b) ^ (k : ℕ) : ℚ) : ℚ_[2]) * twoAdicF ε b) := by
  set c : ℚ_[2] := ((r k * (qBase b ^ (8 * n) * zPoint b) ^ (k : ℕ) : ℚ) : ℚ_[2]) with hc
  have h1 : HasSum (fun j => c * fTerm ε b j) (c * twoAdicF ε b) := (hasSum_F hb ε).mul_left c
  have h2 : HasSum (fun j => ((wTerm ε n b r k (j + k) : ℚ) : ℚ_[2])) (c * twoAdicF ε b) := by
    convert h1 using 1
    funext j
    simp only [wTerm, fTerm, hc, ite_eq_left (Nat.le_add_left (k : ℕ) j), Nat.add_sub_cancel,
      acoef]
    push_cast
    ring
  have hzero : ∑ i ∈ Finset.range (k : ℕ), ((wTerm ε n b r k i : ℚ) : ℚ_[2]) = 0 := by
    refine Finset.sum_eq_zero fun i hi => ?_
    have : ¬ (k : ℕ) ≤ i := by have := Finset.mem_range.mp hi; omega
    simp [wTerm, ite_eq_right this]
  exact (hasSum_nat_add_iff' (k : ℕ)).mp (by rw [hzero, sub_zero]; exact h2)

theorem hasSum_uTerm {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n : ℕ)
    (r : Fin (2 * n + 1) → ℚ) :
    HasSum (uTerm ε n b r) ((Qval n b r : ℚ) * twoAdicF ε b) := by
  have h := hasSum_sum (s := Finset.univ) fun k _ => hasSum_wTerm hb ε n r k
  have e1 : uTerm ε n b r = fun m => ∑ k : Fin (2 * n + 1), ((wTerm ε n b r k m : ℚ) : ℚ_[2]) :=
    funext fun m => by simp [uTerm]
  rw [e1]
  convert h using 1
  rw [← Finset.sum_mul]
  unfold Qval
  push_cast
  rfl

theorem Pval_eq_sum {b : ℕ} (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℚ) :
    Pval ε n b r = ∑ m ∈ Finset.range (8 * n + 1), ∑ k : Fin (2 * n + 1), wTerm ε n b r k m := by
  rw [Finset.sum_comm]
  unfold Pval
  refine Finset.sum_congr rfl fun k _ => ?_
  have hk : (k : ℕ) ≤ 8 * n := by omega
  have e1 : 8 * n + 1 = (k : ℕ) + (8 * n - (k : ℕ) + 1) := by omega
  rw [e1, Finset.sum_range_add (fun x => wTerm ε n b r k x) (k : ℕ)]
  have h0 : ∑ x ∈ Finset.range (k : ℕ), wTerm ε n b r k x = 0 := by
    refine Finset.sum_eq_zero fun i hi => ?_
    have : ¬ (k : ℕ) ≤ i := by have := Finset.mem_range.mp hi; omega
    simp [wTerm, ite_eq_right this]
  rw [h0, zero_add, Finset.mul_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  simp only [wTerm, ite_eq_left (Nat.le_add_right (k : ℕ) a), Nat.add_sub_cancel_left, acoef]
  rw [mul_pow, ← pow_mul, pow_add]
  ring

/-- `x(x-1)/2`, the integer binomial coefficient `binom(x,2)`. -/
def Gf (x : ℤ) : ℤ := x * (x - 1) / 2

theorem Gf_double (x : ℤ) : 2 * Gf x = x * (x - 1) := G_double x

theorem natG (j : ℕ) : ((j * (j - 1) / 2 : ℕ) : ℤ) = Gf (j : ℤ) := by
  rcases j with _ | j
  · simp [Gf]
  · rw [Int.natCast_div]
    unfold Gf
    push_cast
    simp

theorem Gf_add (M v : ℤ) : Gf (M + v) = Gf M + M * v + Gf v := by
  have h1 := Gf_double (M + v)
  have h2 := Gf_double M
  have h3 := Gf_double v
  linarith [h1, h2, h3]

theorem coeff_identity {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n i k : ℕ) (hn : 1 ≤ n)
    (hk : k ≤ 2 * n) :
    qBase b ^ (8 * n * k) * acoef ε b (8 * n + i - k) =
      qBase b ^ (Gf ((8 * n : ℕ) : ℤ) + ((8 * n * i : ℕ) : ℤ) + (prefixCount ε (8 * n) : ℤ)) *
        qBase b ^ Phi ε n ((i : ℤ) - k) := by
  have hq : qBase b ≠ 0 := (qBase_pos hb).ne'
  unfold acoef
  rw [← zpow_add₀ hq, ← zpow_natCast, ← zpow_natCast, ← zpow_add₀ hq]
  congr 1
  have e1 : (((8 * n : ℕ) : ℤ) + ((i : ℤ) - k)).toNat = 8 * n + i - k := by omega
  have hPhi : Phi ε n ((i : ℤ) - k) = Gf ((i : ℤ) - k) +
      (prefixCount ε (8 * n + i - k) : ℤ) - (prefixCount ε (8 * n) : ℤ) := by
    unfold Phi Gf
    rw [e1]
  have hjz : ((8 * n + i - k : ℕ) : ℤ) = (8 * n : ℤ) + i - k := by omega
  rw [hPhi]
  simp only [Nat.cast_add, Nat.cast_mul, natG]
  rw [hjz]
  have h := Gf_add ((8 * n : ℕ) : ℤ) ((i : ℤ) - k)
  have e2 : ((8 * n : ℕ) : ℤ) + ((i : ℤ) - k) = (8 * n : ℤ) + i - k := by push_cast; ring
  rw [e2] at h
  push_cast at h ⊢
  linarith

theorem sum_wTerm_zero {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n t : ℕ) (hn : 1 ≤ n)
    (Z : Fin (2 * n + 1) → ℤ) (hZ : Z ∈ kerSet ε n b) (i : Fin n) :
    ∑ k : Fin (2 * n + 1), wTerm ε n b (rowVec n b t Z) k (8 * n + ((i : ℕ) + 1)) = 0 := by
  have heq := (mem_kerSet_iff hb ε n t Z).mp hZ i
  have hq : qBase b ≠ 0 := (qBase_pos hb).ne'
  have hterm : ∀ k : Fin (2 * n + 1), wTerm ε n b (rowVec n b t Z) k (8 * n + ((i : ℕ) + 1)) =
      (qBase b ^ (Gf ((8 * n : ℕ) : ℤ) + ((8 * n * ((i : ℕ) + 1) : ℕ) : ℤ) +
        (prefixCount ε (8 * n) : ℤ)) * zPoint b ^ (8 * n + ((i : ℕ) + 1))) *
        (qBase b ^ Phi ε n (((i : ℕ) : ℤ) + 1 - ((k : ℕ) : ℤ)) * rowVec n b t Z k) := by
    intro k
    have hk : (k : ℕ) ≤ 2 * n := by omega
    unfold wTerm
    rw [ite_eq_left (by omega : (k : ℕ) ≤ 8 * n + ((i : ℕ) + 1))]
    have h := coeff_identity hb ε n ((i : ℕ) + 1) k hn hk
    have e : (((i : ℕ) + 1 : ℕ) : ℤ) - (k : ℕ) = ((i : ℕ) : ℤ) + 1 - ((k : ℕ) : ℤ) := by push_cast; ring
    rw [e] at h
    calc rowVec n b t Z k * qBase b ^ (8 * n * (k : ℕ)) *
          (acoef ε b (8 * n + ((i : ℕ) + 1) - k) * zPoint b ^ (8 * n + ((i : ℕ) + 1)))
        = rowVec n b t Z k * (qBase b ^ (8 * n * (k : ℕ)) *
          acoef ε b (8 * n + ((i : ℕ) + 1) - k)) * zPoint b ^ (8 * n + ((i : ℕ) + 1)) := by ring
      _ = _ := by rw [h]; ring
  simp_rw [hterm]
  rw [← Finset.mul_sum, heq, mul_zero]

theorem norm_uTerm_le {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n t : ℕ) (hn : 1 ≤ n)
    (Z : Fin (2 * n + 1) → ℤ) (m : ℕ) (hm : 8 * n + n + 1 ≤ m) :
    ‖uTerm ε n b (rowVec n b t Z) m‖ ≤ (1 / 2 : ℝ) ^ capW0 n := by
  unfold uTerm
  rw [Rat.cast_sum]
  refine IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (by positivity) fun k _ => ?_
  have hk : (k : ℕ) ≤ 2 * n := by omega
  unfold wTerm
  rw [ite_eq_left (by omega : (k : ℕ) ≤ m)]
  have hz : acoef ε b (m - k) * zPoint b ^ m =
      qBase b ^ ((m - k) * (m - k - 1) / 2 + prefixCount ε (m - k)) * zPoint b ^ m := rfl
  rw [mul_assoc, hz, Rat.cast_mul, Rat.cast_mul, norm_mul, norm_mul, norm_qz hb]
  have h1 := norm_rowVec_le hb n t Z k
  have h2 : ‖((qBase b ^ (8 * n * (k : ℕ)) : ℚ) : ℚ_[2])‖ = (1 / 8 : ℝ) ^ (8 * n * (k : ℕ)) := by
    push_cast; rw [norm_pow, norm_qBase hb]
  rw [h2]
  have hprec := prec_le n k m hn hk hm
  have h3 : (1 / 8 : ℝ) ^ profO n k * (1 / 8 : ℝ) ^ (8 * n * (k : ℕ)) *
      ((1 / 8 : ℝ) ^ ((m - k) * (m - k - 1) / 2 + prefixCount ε (m - k)) * (1 / 128 : ℝ) ^ m) ≤
      (1 / 2 : ℝ) ^ (3 * profO n k + 3 * (8 * n * (k : ℕ)) + 3 * ((m - k) * (m - k - 1) / 2) + 7 * m) := by
    have e8 : (1 / 8 : ℝ) = (1 / 2) ^ 3 := by norm_num
    have e128 : (1 / 128 : ℝ) = (1 / 2) ^ 7 := by norm_num
    rw [e8, e128, ← pow_mul, ← pow_mul, ← pow_mul, ← pow_mul, ← pow_add, ← pow_add, ← pow_add]
    refine pow_le_pow_of_le_one (by norm_num) (by norm_num) ?_
    omega
  calc _ ≤ (1 / 8 : ℝ) ^ profO n k * (1 / 8 : ℝ) ^ (8 * n * (k : ℕ)) *
        ((1 / 8 : ℝ) ^ ((m - k) * (m - k - 1) / 2 + prefixCount ε (m - k)) * (1 / 128 : ℝ) ^ m) := by
          rw [← mul_assoc]
          refine mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right h1 ?_) ?_ <;> positivity
    _ ≤ _ := h3
    _ ≤ _ := pow_le_pow_of_le_one (by norm_num) (by norm_num) hprec

theorem omega_prec {b : ℕ} (hb : b = 3 ∨ b = 5) (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) (t : ℕ)
    (Z : Fin (2 * n + 1) → ℤ) (hZ : Z ∈ kerSet ε n b) :
    ‖(((omega ε n b t (rowVec n b t Z)).2 : ℚ) : ℚ_[2]) * twoAdicF ε b -
        (((omega ε n b t (rowVec n b t Z)).1 : ℚ) : ℚ_[2])‖ ≤ ((2 : ℝ) ^ capW0 n)⁻¹ := by
  set r := rowVec n b t Z with hr
  set L := 8 * n + n + 1 with hL
  have hsum := hasSum_uTerm hb ε n r
  have hsplit := hsum.summable.sum_add_tsum_nat_add L
  rw [hsum.tsum_eq] at hsplit
  have hP : ((Pval ε n b r : ℚ) : ℚ_[2]) = ∑ i ∈ Finset.range L, uTerm ε n b r i := by
    rw [Pval_eq_sum, Rat.cast_sum]
    have hsub : Finset.range (8 * n + 1) ⊆ Finset.range L :=
      Finset.range_subset_range.mpr (by omega)
    rw [← Finset.sum_subset hsub]
    · rfl
    · intro m hm hm'
      have h1 := Finset.mem_range.mp hm
      have h2 : ¬ m < 8 * n + 1 := fun h => hm' (Finset.mem_range.mpr h)
      have hi : m - (8 * n + 1) < n := by omega
      have := sum_wTerm_zero hb ε n t hn Z hZ ⟨m - (8 * n + 1), hi⟩
      simp only [uTerm]
      rw [show 8 * n + (m - (8 * n + 1) + 1) = m by omega] at this
      rw [this]
      simp
  have hdiff : ((Qval n b r : ℚ) : ℚ_[2]) * twoAdicF ε b - ((Pval ε n b r : ℚ) : ℚ_[2]) =
      ∑' i, uTerm ε n b r (i + L) := by
    rw [hP, ← hsplit]; ring
  have htail : ‖∑' i, uTerm ε n b r (i + L)‖ ≤ (1 / 2 : ℝ) ^ capW0 n :=
    IsUltrametricDist.norm_tsum_le_of_forall_le fun i =>
      norm_uTerm_le hb ε n t hn Z _ (by omega)
  have hAB : (((omega ε n b t r).2 : ℚ) : ℚ_[2]) * twoAdicF ε b -
      (((omega ε n b t r).1 : ℚ) : ℚ_[2]) =
      ((b : ℚ_[2]) ^ (capE n + 2 * t)) * (((Qval n b r : ℚ) : ℚ_[2]) * twoAdicF ε b -
        ((Pval ε n b r : ℚ) : ℚ_[2])) := by
    unfold omega
    push_cast
    ring
  rw [hAB, hdiff, norm_mul, norm_pow, norm_bq' hb, one_pow, one_mul, one_div, inv_pow] at *
  exact htail

/-! ### The claim -/

theorem lift_bound {b : ℕ} (hb : b = 3 ∨ b = 5) (n t : ℕ) (Z : Fin (2 * n + 1) → ℤ)
    (k : Fin (2 * n + 1)) :
    |(Z k : ℚ)| / ((b : ℚ) ^ 2) ^ (profW n k + t) +
        ((profW n k + t : ℕ) : ℚ) * ((b : ℚ) ^ 2 + 7) / 2 ≤
      (((b : ℚ) ^ 2) ^ t)⁻¹ * profHeight n b Z +
        ((b : ℚ) ^ 2 + 7) *
          ((Finset.univ.sup fun k : Fin (2 * n + 1) => profW n k + t : ℕ) : ℚ) / 2 := by
  have hh := hq_ne hb
  have hF : |(Z k : ℚ)| / ((b : ℚ) ^ 2) ^ profW n k ≤ profHeight n b Z :=
    Finset.le_sup' (fun k : Fin (2 * n + 1) => |(Z k : ℚ)| / ((b : ℚ) ^ 2) ^ profW n k)
      (Finset.mem_univ k)
  have hs : ((profW n k + t : ℕ) : ℚ) ≤
      ((Finset.univ.sup fun k : Fin (2 * n + 1) => profW n k + t : ℕ) : ℚ) := by
    exact_mod_cast Finset.le_sup (f := fun k : Fin (2 * n + 1) => profW n k + t) (Finset.mem_univ k)
  have h7 : (0 : ℚ) ≤ (b : ℚ) ^ 2 + 7 := by positivity
  have e : |(Z k : ℚ)| / ((b : ℚ) ^ 2) ^ (profW n k + t) =
      (((b : ℚ) ^ 2) ^ t)⁻¹ * (|(Z k : ℚ)| / ((b : ℚ) ^ 2) ^ profW n k) := by
    rw [pow_add]
    have h1 : ((b : ℚ) ^ 2) ^ profW n k ≠ 0 := pow_ne_zero _ hh
    have h2 : ((b : ℚ) ^ 2) ^ t ≠ 0 := pow_ne_zero _ hh
    field_simp
  rw [e]
  have hinv : 0 ≤ (((b : ℚ) ^ 2) ^ t)⁻¹ := by positivity
  have := mul_le_mul_of_nonneg_left hF hinv
  have := mul_le_mul_of_nonneg_right hs h7
  nlinarith

theorem claim : statement := by
  intro n hn b hb ε t
  have hn1 : 1 ≤ n := by omega
  refine ⟨lattice_eq hb ε n t, finrank_kerSet hb ε n, ?_⟩
  intro Z hZ
  obtain ⟨R, hwin, hev, hbound⟩ := lift_row hb n t Z
  refine ⟨⟨R, hwin, hev, ?_, fun k => (hbound k).trans (lift_bound hb n t Z k)⟩,
    omega_int hb ε n t Z, omega_prec hb ε n hn1 t Z hZ, omega_height hb ε n t Z,
    fun t' => omega_indep hb ε n t t' Z⟩
  rw [hev]
  exact (mem_kerSet_iff hb ε n t Z).mp hZ

end Collatz.L12738
