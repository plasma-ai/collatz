/-
Collatz/G1Tower/L3435_BorderedBitBankPairs/Proof.lean -- proof of claim
L3435.

Wiki claim: wiki/theory/g1_tower/L3435_bordered_bit_bank_pairs (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Strict convexity of `T` and `U` (second differences in {3,4,5}) in
  exchange form (`convex_exchange`), and the interchange argument: under
  a strict Monge weight the identity is the unique maximizing
  permutation (`monge_perm`).
* Generalized Hankel determinants `det(c_(r_i+q_k))` with strictly
  increasing offsets: the reverse matching uniquely minimizes the
  dyadic exponent and the ordered matching uniquely maximizes the
  ternary one, so the normalized determinant is an integer prime to 6
  (`genHankel`); in particular `D_(s,n)` is (`normHankel_int`) and
  `H_(s,n) ≠ 0`.
* Laplace expansion along the last row (`border_eq`) writes each border
  through the cofactors `K_j`; their exponents (`cofA_*`, `cofE_*`,
  `cofE_add_lt`) single out `K_n` dyadically and `K_0` ternarily, and
  `sigma_t = N / 3^(U_(t-1))` with `N` prime to 6, so `I_A` is odd and
  prime to 3 and `I_B = 3^(U_(s-1))` times an integer prime to 6
  (`normA_int`, `normB_int`).
* Duplicated moment rows kill the border and the top row gives
  `H_(s,n+1)` (`mom_lt`, `mom_top`); from these, Desnanot-Jacobi for the
  Hankel determinants (`desnanot`).
* The Padé pair `Q_(s,n)`, `P_(s,n)` and the error `Q F_L - P`
  vanishing below degree `s+2n` with leading coefficient `H_(s,n+1)`
  (`coeff_Epoly`); the cross polynomial `P Q' - P' Q` is a monomial,
  giving `det(X_(s,n), X_(s,n-1)) = H_(s,n)^2` (`cross_prev`) and, with
  Desnanot-Jacobi, `det(X_(s,n), X_(s+2,n-1)) = H_(s+1,n)^2`
  (`cross_skip`).
* In `ℚ_[2]`: `B f_b - A = ∑_l` (border on moment row `l`), whose first
  nonzero term `H_(s,n+1)` strictly dominates the ultrametric tail
  (`error_norm`); scaling by the normalization and the odd content gives
  `v2(b f_b - a)` and nonvanishing (`valuation_part`).
* The content bound: `C` divides both cross determinants, is prime to 6,
  hence divides `D_(s,n)^2` and `D_(s+1,n)^2`, so the square of their gcd
  (`content_part`); `v3(b) = U_(s-1)` (`three_part`).
* The window cutoff: `|b| ≥ 3^(U_(s-1))`, `log_2 3 > 19/12` from
  `3^12 > 2^19`, the bound `v2 ≤ 2m^2+4mn+9m+7n`, and the polynomial
  `R(m,n)` at `m ≥ 9n+5` and `m ≥ 10n+5` (`margin_lt`, `window_part`).
-/
import Collatz.G1Tower.L3435_BorderedBitBankPairs.Statement

namespace Collatz.L3435

open Finset

/-! ## The exponent sequences -/

theorem bitSum_zero (b : ℕ → ℕ) : bitSum b 0 = 0 := by
  simp [bitSum]

theorem bitSum_succ (b : ℕ → ℕ) (j : ℕ) : bitSum b (j + 1) = bitSum b j + b (j + 1) := by
  unfold bitSum
  rw [Finset.sum_Icc_succ_top (by omega)]

theorem bitSum_le {b : ℕ → ℕ} (hb : ∀ j, b j ≤ 1) (j : ℕ) : bitSum b j ≤ j := by
  induction j with
  | zero => simp [bitSum_zero]
  | succ j ih => rw [bitSum_succ]; have := hb (j + 1); omega

theorem expT_zero (b : ℕ → ℕ) : expT b 0 = 0 := by
  simp [expT, bitSum_zero]

theorem expU_zero (b : ℕ → ℕ) : expU b 0 = 0 := by
  simp [expU, bitSum_zero]

theorem expT_succ (b : ℕ → ℕ) (j : ℕ) : expT b (j + 1) = expT b j + 4 * j + 10 + b (j + 1) := by
  unfold expT; rw [bitSum_succ]; ring

theorem expU_succ (b : ℕ → ℕ) (j : ℕ) : expU b (j + 1) = expU b j + 4 * j + 9 + b (j + 1) := by
  unfold expU; rw [bitSum_succ]; ring

theorem expT_strictMono (b : ℕ → ℕ) : StrictMono (expT b) :=
  strictMono_nat_of_lt_succ fun j => by rw [expT_succ]; omega

theorem expU_strictMono (b : ℕ → ℕ) : StrictMono (expU b) :=
  strictMono_nat_of_lt_succ fun j => by rw [expU_succ]; omega

theorem expT_convex {b : ℕ → ℕ} (hb : ∀ j, b j ≤ 1) (j : ℕ) :
    (expT b (j + 1) : ℤ) - expT b j < (expT b (j + 2)) - expT b (j + 1) := by
  have h1 := expT_succ b j
  have h2 := expT_succ b (j + 1)
  have := hb (j + 1)
  have := hb (j + 2)
  push_cast [h1, h2]
  omega

theorem expU_convex {b : ℕ → ℕ} (hb : ∀ j, b j ≤ 1) (j : ℕ) :
    (expU b (j + 1) : ℤ) - expU b j < (expU b (j + 2)) - expU b (j + 1) := by
  have h1 := expU_succ b j
  have h2 := expU_succ b (j + 1)
  have := hb (j + 1)
  have := hb (j + 2)
  push_cast [h1, h2]
  omega

/-- Strict convexity in exchange form: moving two arguments apart by the
same amount increases the sum. -/
theorem convex_exchange (f : ℕ → ℤ) (hf : ∀ j, f (j + 1) - f j < f (j + 2) - f (j + 1))
    {x v : ℕ} (hxv : x < v) : ∀ d : ℕ, 0 < d → f (x + d) + f v < f x + f (v + d) := by
  have hg : StrictMono fun j => f (j + 1) - f j := strictMono_nat_of_lt_succ fun j => hf j
  intro d hd
  induction d with
  | zero => omega
  | succ d ih =>
    have h1 : f (x + d + 1) - f (x + d) < f (v + d + 1) - f (v + d) := hg (by omega)
    have e1 : x + (d + 1) = x + d + 1 := by omega
    have e2 : v + (d + 1) = v + d + 1 := by omega
    rw [e1, e2]
    rcases Nat.eq_zero_or_pos d with rfl | hd'
    · simp only [Nat.add_zero] at h1 ⊢
      linarith
    · have := ih hd'
      linarith

/-! ## Permutations under a strict Monge weight -/

theorem perm_exists_inversion {N : ℕ} (σ : Equiv.Perm (Fin N)) (hσ : σ ≠ 1) :
    ∃ i j : Fin N, i < j ∧ σ j < σ i := by
  by_contra h
  simp only [not_exists, not_and, not_lt] at h
  apply hσ
  have hmono : StrictMono σ := fun i j hij =>
    lt_of_le_of_ne (h i j hij) fun e => (ne_of_lt hij) (σ.injective e)
  have hle : ∀ i : Fin N, (i : ℕ) ≤ (σ i : ℕ) := fun i => Fin.le_iff_val_le_val.mp hmono.le_apply
  have hsum : ∑ i, ((σ i : Fin N) : ℕ) = ∑ i : Fin N, (i : ℕ) :=
    Equiv.sum_comp σ fun i => (i : ℕ)
  have heq := (Finset.sum_eq_sum_iff_of_le fun i _ => hle i).mp hsum.symm
  ext i
  simp only [Equiv.Perm.coe_one, id_eq]
  exact (heq i (Finset.mem_univ i)).symm

theorem monge_perm {N : ℕ} (w : Fin N → Fin N → ℤ)
    (hw : ∀ i j k l : Fin N, i < j → k < l → w i l + w j k < w i k + w j l) :
    ∀ σ : Equiv.Perm (Fin N), σ ≠ 1 → ∑ x, w x (σ x) < ∑ x, w x x := by
  set S : Equiv.Perm (Fin N) → ℤ := fun σ => ∑ x, w x (σ x) with hS
  have step : ∀ σ : Equiv.Perm (Fin N), σ ≠ 1 → ∃ σ', S σ < S σ' := by
    intro σ hσ
    obtain ⟨i, j, hij, hji⟩ := perm_exists_inversion σ hσ
    refine ⟨σ * Equiv.swap i j, ?_⟩
    have hne : i ≠ j := ne_of_lt hij
    have key : S (σ * Equiv.swap i j) - S σ =
        (w i (σ j) + w j (σ i)) - (w i (σ i) + w j (σ j)) := by
      simp only [hS]
      rw [← Finset.sum_sub_distrib, Fintype.sum_eq_add i j hne]
      · simp [Equiv.Perm.mul_apply, Equiv.swap_apply_left, Equiv.swap_apply_right]
        ring
      · rintro x ⟨hxi, hxj⟩
        simp [Equiv.Perm.mul_apply, Equiv.swap_apply_of_ne_of_ne hxi hxj]
    have := hw i j (σ j) (σ i) hij hji
    linarith
  have hS1 : S 1 = ∑ x, w x x := by simp [hS]
  have main : ∀ k : ℕ, ∀ σ : Equiv.Perm (Fin N),
      (Finset.univ.filter fun τ => S σ < S τ).card = k → σ ≠ 1 → S σ < S 1 := by
    intro k
    induction k using Nat.strong_induction_on with
    | _ k ih =>
      intro σ hk hσ
      obtain ⟨σ', hσ'⟩ := step σ hσ
      by_cases h1 : σ' = 1
      · rw [h1] at hσ'; exact hσ'
      · have hsub : (Finset.univ.filter fun τ => S σ' < S τ) ⊂
            (Finset.univ.filter fun τ => S σ < S τ) := by
          rw [Finset.ssubset_iff_of_subset]
          · exact ⟨σ', by simp [hσ'], by simp⟩
          · intro τ hτ
            simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hτ ⊢
            exact lt_trans hσ' hτ
        have hlt := Finset.card_lt_card hsub
        exact lt_trans hσ' (ih _ (hk ▸ hlt) σ' rfl h1)
  intro σ hσ
  rw [← hS1]
  exact main _ σ rfl hσ

/-! ## Normalized sums -/

theorem not_dvd_sum {ι : Type} [Fintype ι] [DecidableEq ι] (p : ℤ) (g : ι → ℤ) (i₀ : ι)
    (h₀ : ¬ p ∣ g i₀) (h : ∀ i, i ≠ i₀ → p ∣ g i) : ¬ p ∣ ∑ i, g i := by
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i₀)]
  intro hd
  apply h₀
  have : p ∣ ∑ i ∈ Finset.univ.erase i₀, g i :=
    Finset.dvd_sum fun i hi => h i (Finset.ne_of_mem_erase hi)
  exact (dvd_add_left this).mp hd

theorem odd_iff_not_two_dvd (z : ℤ) : Odd z ↔ ¬ (2 : ℤ) ∣ z := by
  rw [← Int.not_even_iff_odd, even_iff_two_dvd]

theorem not_three_dvd_two_pow (k : ℕ) : ¬ (3 : ℤ) ∣ 2 ^ k := by
  intro h
  have := Int.prime_three.dvd_of_dvd_pow h
  omega

theorem odd_three_pow (k : ℕ) : Odd ((3 : ℤ) ^ k) := Odd.pow (by decide)

theorem norm_sum_eq {ι : Type} [Fintype ι] (z : ι → ℤ) (α β : ι → ℕ) (a e : ℕ)
    (ha : ∀ i, a ≤ α i) (he : ∀ i, β i ≤ e) :
    (3 : ℚ) ^ e * (∑ i, (2 : ℚ) ^ α i * z i / 3 ^ β i) / 2 ^ a =
      ((∑ i, z i * 2 ^ (α i - a) * 3 ^ (e - β i) : ℤ) : ℚ) := by
  push_cast
  rw [Finset.mul_sum, Finset.sum_div]
  refine Finset.sum_congr rfl fun i _ => ?_
  have h2 : (2 : ℚ) ^ α i = 2 ^ a * 2 ^ (α i - a) := by
    rw [← pow_add, Nat.add_sub_cancel' (ha i)]
  have h3 : (3 : ℚ) ^ e = 3 ^ β i * 3 ^ (e - β i) := by
    rw [← pow_add, Nat.add_sub_cancel' (he i)]
  rw [h2, h3]
  field_simp

theorem norm_sum_odd {ι : Type} [Fintype ι] [DecidableEq ι] (z : ι → ℤ) (α β : ι → ℕ)
    (a e : ℕ) (i₀ : ι) (h₀ : α i₀ = a) (hz : Odd (z i₀)) (h : ∀ i, i ≠ i₀ → a < α i) :
    Odd (∑ i, z i * 2 ^ (α i - a) * 3 ^ (e - β i)) := by
  rw [odd_iff_not_two_dvd]
  refine not_dvd_sum 2 _ i₀ ?_ fun i hi => ?_
  · rw [h₀, Nat.sub_self, pow_zero, mul_one, ← odd_iff_not_two_dvd]
    exact hz.mul (odd_three_pow _)
  · have : (2 : ℤ) ∣ 2 ^ (α i - a) := dvd_pow_self 2 (by have := h i hi; omega)
    exact Dvd.dvd.mul_right (Dvd.dvd.mul_left this _) _

theorem norm_sum_not_three {ι : Type} [Fintype ι] [DecidableEq ι] (z : ι → ℤ) (α β : ι → ℕ)
    (a e : ℕ) (i₀ : ι) (h₀ : β i₀ = e) (hz : ¬ (3 : ℤ) ∣ z i₀) (h : ∀ i, i ≠ i₀ → β i < e) :
    ¬ (3 : ℤ) ∣ ∑ i, z i * 2 ^ (α i - a) * 3 ^ (e - β i) := by
  refine not_dvd_sum 3 _ i₀ ?_ fun i hi => ?_
  · rw [h₀, Nat.sub_self, pow_zero, mul_one]
    intro hd
    rcases (Int.prime_three.dvd_or_dvd hd) with h1 | h1
    · exact hz h1
    · exact not_three_dvd_two_pow _ h1
  · have : (3 : ℤ) ∣ 3 ^ (e - β i) := dvd_pow_self 3 (by have := h i hi; omega)
    exact Dvd.dvd.mul_left this _

/-! ## Generalized Hankel determinants -/

theorem coef_prod (b : ℕ → ℕ) {N : ℕ} (g : Fin N → ℕ) :
    ∏ i, coef b (g i) = 2 ^ (∑ i, expT b (g i)) / 3 ^ (∑ i, expU b (g i)) := by
  simp only [coef]
  rw [Finset.prod_div_distrib, Finset.prod_pow_eq_pow_sum, Finset.prod_pow_eq_pow_sum]

/-- The determinant of `(c_(r_i + q_k))` for strictly increasing row and
column offsets: its dyadic valuation is that of the reverse matching and
its ternary valuation that of the ordered matching, each uniquely
attained. -/
theorem genHankel {b : ℕ → ℕ} (hb : ∀ j, b j ≤ 1) {N : ℕ} (r q : Fin N → ℕ)
    (hr : StrictMono r) (hq : StrictMono q) :
    ∃ d : ℤ, Odd d ∧ ¬ (3 : ℤ) ∣ d ∧
      (Matrix.of fun i k : Fin N => coef b (r i + q k)).det =
        2 ^ (∑ i, expT b (r i + q (Fin.rev i))) * d / 3 ^ (∑ i, expU b (r i + q i)) := by
  classical
  set aT := ∑ i, expT b (r i + q (Fin.rev i)) with haT
  set eU := ∑ i, expU b (r i + q i) with heU
  set t : Equiv.Perm (Fin N) → ℕ := fun σ => ∑ i, expT b (r i + q (σ i)) with ht
  set u : Equiv.Perm (Fin N) → ℕ := fun σ => ∑ i, expU b (r i + q (σ i)) with hu
  -- the ternary exponent is uniquely maximized by the identity
  have hU : ∀ σ : Equiv.Perm (Fin N), σ ≠ 1 → u σ < eU := by
    intro σ hσ
    have h := monge_perm (fun i k => (expU b (r i + q k) : ℤ)) ?_ σ hσ
    · simp only [hu, heU]
      exact_mod_cast h
    · intro i j k l hij hkl
      have hrij := hr hij
      have hqkl := hq hkl
      have := convex_exchange (fun j => (expU b j : ℤ)) (expU_convex hb)
        (x := r i + q k) (v := r j + q k) (by omega) (q l - q k) (by omega)
      have e1 : r i + q k + (q l - q k) = r i + q l := by omega
      have e2 : r j + q k + (q l - q k) = r j + q l := by omega
      simp only [e1, e2] at this
      linarith
  -- the dyadic exponent is uniquely minimized by the reversal
  have hT : ∀ σ : Equiv.Perm (Fin N), σ ≠ Fin.revPerm → aT < t σ := by
    intro σ hσ
    have hτ : σ.trans Fin.revPerm ≠ 1 := by
      intro h
      apply hσ
      ext i
      have := congrArg (fun τ : Equiv.Perm (Fin N) => τ i) h
      simp only [Equiv.trans_apply, Fin.revPerm_apply, Equiv.Perm.coe_one, id_eq] at this
      have h2 : Fin.rev (Fin.rev (σ i)) = Fin.rev i := congrArg Fin.rev this
      rw [Fin.rev_rev] at h2
      simp [h2]
    have h := monge_perm (fun i k => -(expT b (r i + q (Fin.rev k)) : ℤ)) ?_ _ hτ
    · simp only [Equiv.trans_apply, Fin.revPerm_apply, Fin.rev_rev, Finset.sum_neg_distrib,
        neg_lt_neg_iff] at h
      simp only [ht, haT]
      exact_mod_cast h
    · intro i j k l hij hkl
      have hrij := hr hij
      have hqkl : q (Fin.rev l) < q (Fin.rev k) := hq (Fin.rev_lt_rev.mpr hkl)
      have := convex_exchange (fun j => (expT b j : ℤ)) (expT_convex hb)
        (x := r i + q (Fin.rev l)) (v := r j + q (Fin.rev l)) (by omega)
        (q (Fin.rev k) - q (Fin.rev l)) (by omega)
      have e1 : r i + q (Fin.rev l) + (q (Fin.rev k) - q (Fin.rev l)) = r i + q (Fin.rev k) := by
        omega
      have e2 : r j + q (Fin.rev l) + (q (Fin.rev k) - q (Fin.rev l)) = r j + q (Fin.rev k) := by
        omega
      simp only [e1, e2] at this
      linarith
  have hT1 : t Fin.revPerm = aT := by simp [ht, haT]
  have hU1 : u 1 = eU := by simp [hu, heU]
  have hTle : ∀ σ, aT ≤ t σ := fun σ => by
    by_cases h : σ = Fin.revPerm
    · rw [h, hT1]
    · exact (hT σ h).le
  have hUle : ∀ σ, u σ ≤ eU := fun σ => by
    by_cases h : σ = 1
    · rw [h, hU1]
    · exact (hU σ h).le
  set z : Equiv.Perm (Fin N) → ℤ := fun σ => ((Equiv.Perm.sign σ : ℤˣ) : ℤ) with hz
  have hzodd : ∀ σ, Odd (z σ) := fun σ => by
    rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> simp [hz, h]
  refine ⟨∑ σ, z σ * 2 ^ (t σ - aT) * 3 ^ (eU - u σ), ?_, ?_, ?_⟩
  · exact norm_sum_odd z t u aT eU Fin.revPerm hT1 (hzodd _) hT
  · refine norm_sum_not_three z t u aT eU 1 hU1 ?_ hU
    simp [hz]
  · have hdet : (Matrix.of fun i k : Fin N => coef b (r i + q k)).det =
        ∑ σ, (2 : ℚ) ^ t σ * z σ / 3 ^ u σ := by
      rw [← Matrix.det_transpose, Matrix.det_apply']
      refine Finset.sum_congr rfl fun σ _ => ?_
      simp only [Matrix.transpose_apply, Matrix.of_apply]
      rw [coef_prod b (fun i => r i + q (σ i))]
      simp only [ht, hu, hz]
      ring
    have := norm_sum_eq z t u aT eU hTle hUle
    rw [← this, hdet]
    field_simp

/-- The value of `Fin.succAbove`. -/
theorem val_succAbove {n : ℕ} (j : Fin (n + 1)) (k : Fin n) :
    (j.succAbove k : ℕ) = if (k : ℕ) < j then (k : ℕ) else (k : ℕ) + 1 := by
  by_cases h : (k : ℕ) < j
  · rw [Fin.succAbove_of_castSucc_lt _ _ (by simp [Fin.lt_def, h])]
    simp [h]
  · rw [Fin.succAbove_of_le_castSucc _ _ (by simp [Fin.le_def]; omega)]
    simp [h]

variable {b : ℕ → ℕ}

/-! ## Hankel determinants -/

theorem sum_fin_eq_range {n : ℕ} (f : ℕ → ℕ) : ∑ i : Fin n, f i = ∑ i ∈ range n, f i :=
  Fin.sum_univ_eq_sum_range f n

theorem hankel_norm (hb : ∀ j, b j ≤ 1) (s n : ℕ) :
    ∃ d : ℤ, Odd d ∧ ¬ (3 : ℤ) ∣ d ∧
      hankel b s n = 2 ^ aExp b s n * d / 3 ^ eExp b s n := by
  obtain ⟨d, hd, hd3, h⟩ := genHankel hb (fun i : Fin n => s + i) (fun k : Fin n => (k : ℕ))
    (fun i j hij => by simpa using hij) (fun i j hij => by simpa using hij)
  refine ⟨d, hd, hd3, ?_⟩
  have ha : ∑ i : Fin n, expT b (s + i + (Fin.rev i : ℕ)) = aExp b s n := by
    have : ∀ i : Fin n, expT b (s + i + (Fin.rev i : ℕ)) = expT b (s + n - 1) := by
      intro i
      rw [Fin.val_rev]
      congr 1
      have := i.isLt
      omega
    simp only [this, Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul, aExp]
  have he : ∑ i : Fin n, expU b (s + i + i) = eExp b s n := by
    rw [sum_fin_eq_range (fun i => expU b (s + i + i)), eExp]
    refine Finset.sum_congr rfl fun i _ => ?_
    congr 1
    ring
  rw [ha, he] at h
  exact h

theorem normHankel_int (hb : ∀ j, b j ≤ 1) (s n : ℕ) :
    ∃ d : ℤ, Odd d ∧ ¬ (3 : ℤ) ∣ d ∧ normHankel b s n = d ∧
      hankel b s n = 2 ^ aExp b s n * d / 3 ^ eExp b s n := by
  obtain ⟨d, hd, hd3, h⟩ := hankel_norm hb s n
  refine ⟨d, hd, hd3, ?_, h⟩
  rw [normHankel, h]
  field_simp

theorem hankel_ne_zero (hb : ∀ j, b j ≤ 1) (s n : ℕ) : hankel b s n ≠ 0 := by
  obtain ⟨d, hd, -, h⟩ := hankel_norm hb s n
  rw [h]
  have : (d : ℚ) ≠ 0 := by
    have : d ≠ 0 := fun h0 => by simp [h0] at hd
    exact_mod_cast this
  positivity

/-! ## Cofactors of the bordered determinants -/

/-- The minor of a border deleting the last row and column `j`. -/
def minorDet (b : ℕ → ℕ) (s n : ℕ) (j : Fin (n + 1)) : ℚ :=
  (Matrix.of fun i k : Fin n => coef b (s + i + (j.succAbove k : ℕ))).det

/-- The signed cofactor `K_j` of column `j` of the last row. -/
def cof (b : ℕ → ℕ) (s n : ℕ) (j : Fin (n + 1)) : ℚ :=
  (-1) ^ (n + (j : ℕ)) * minorDet b s n j

theorem border_eq (s n : ℕ) (v : ℕ → ℚ) :
    border b s n v = ∑ j : Fin (n + 1), v j * cof b s n j := by
  unfold border
  rw [Matrix.det_succ_row _ (Fin.last n)]
  refine Finset.sum_congr rfl fun j _ => ?_
  have hsub : (Matrix.of fun i j : Fin (n + 1) =>
      if (i : ℕ) < n then coef b (s + i + j) else v j).submatrix
        (Fin.last n).succAbove j.succAbove =
      Matrix.of fun i k : Fin n => coef b (s + i + (j.succAbove k : ℕ)) := by
    ext i k
    simp [Matrix.submatrix_apply, Fin.succAbove_last, i.isLt]
  rw [hsub, cof, minorDet]
  simp only [Matrix.of_apply, Fin.val_last, lt_irrefl, ite_false]
  ring

theorem cof_last (s n : ℕ) : cof b s n (Fin.last n) = hankel b s n := by
  rw [cof, minorDet, hankel, Fin.val_last, ← two_mul, pow_mul]
  simp [Fin.succAbove_last]

theorem cof_zero (s n : ℕ) : cof b s n 0 = (-1) ^ n * hankel b (s + 1) n := by
  rw [cof, minorDet, hankel]
  simp only [Fin.val_zero, add_zero, Fin.succAbove_zero, Fin.val_succ]
  congr 2
  ext i k
  simp only [Matrix.of_apply]
  congr 1
  ring

/-- A last row duplicating moment row `l < n` kills the border. -/
theorem border_row_dup (s n l : ℕ) (hl : l < n) :
    border b s n (fun j => coef b (s + l + j)) = 0 := by
  unfold border
  apply Matrix.det_zero_of_row_eq (i := ⟨l, by omega⟩) (j := Fin.last n)
  · intro h
    have := congrArg Fin.val h
    simp at this
    omega
  · funext k
    simp [hl]

theorem border_row_top (s n : ℕ) :
    border b s n (fun j => coef b (s + n + j)) = hankel b s (n + 1) := by
  unfold border hankel
  congr 1
  ext i k
  simp only [Matrix.of_apply]
  split_ifs with h
  · rfl
  · have : (i : ℕ) = n := by have := i.isLt; omega
    rw [this]

/-- The moment functional `l ↦ ∑_j K_j c_(s+l+j)`. -/
theorem border_row_eq (s n l : ℕ) :
    border b s n (fun j => coef b (s + l + j)) =
      ∑ j : Fin (n + 1), coef b (s + l + j) * cof b s n j :=
  border_eq s n _

/-! ## Exponents of the cofactors -/

/-- Dyadic exponent of the reverse matching in the minor of column `j`. -/
def cofA (b : ℕ → ℕ) (s n : ℕ) (j : Fin (n + 1)) : ℕ :=
  ∑ i : Fin n, expT b (s + i + (j.succAbove (Fin.rev i) : ℕ))

/-- Ternary exponent of the ordered matching in the minor of column `j`. -/
def cofE (b : ℕ → ℕ) (s n : ℕ) (j : Fin (n + 1)) : ℕ :=
  ∑ i : Fin n, expU b (s + i + (j.succAbove i : ℕ))

theorem cof_norm (hb : ∀ j, b j ≤ 1) (s n : ℕ) (j : Fin (n + 1)) :
    ∃ d : ℤ, Odd d ∧ ¬ (3 : ℤ) ∣ d ∧
      cof b s n j = 2 ^ cofA b s n j * ((-1) ^ (n + (j : ℕ)) * d) / 3 ^ cofE b s n j := by
  obtain ⟨d, hd, hd3, h⟩ := genHankel hb (fun i : Fin n => s + i)
    (fun k : Fin n => (j.succAbove k : ℕ))
    (fun i j hij => by simpa using hij)
    (fun k l hkl => by simpa using (Fin.strictMono_succAbove j hkl))
  refine ⟨d, hd, hd3, ?_⟩
  rw [cof, minorDet, h, cofA, cofE]
  ring

theorem cofA_ge (s n : ℕ) (j : Fin (n + 1)) : aExp b s n ≤ cofA b s n j := by
  rw [aExp, cofA]
  have : ∀ i : Fin n, expT b (s + n - 1) ≤ expT b (s + i + (j.succAbove (Fin.rev i) : ℕ)) := by
    intro i
    apply (expT_strictMono b).monotone
    rw [val_succAbove, Fin.val_rev]
    have := i.isLt
    split_ifs <;> omega
  calc n * expT b (s + n - 1) = ∑ _i : Fin n, expT b (s + n - 1) := by simp
    _ ≤ _ := Finset.sum_le_sum fun i _ => this i

theorem cofA_last (s n : ℕ) : cofA b s n (Fin.last n) = aExp b s n := by
  rw [aExp, cofA]
  have : ∀ i : Fin n, expT b (s + i + ((Fin.last n).succAbove (Fin.rev i) : ℕ)) =
      expT b (s + n - 1) := by
    intro i
    rw [Fin.succAbove_last, Fin.val_castSucc, Fin.val_rev]
    congr 1
    have := i.isLt
    omega
  rw [Finset.sum_congr rfl fun i _ => this i]
  simp

theorem cofA_gt (s n : ℕ) (j : Fin (n + 1)) (hj : j ≠ Fin.last n) :
    aExp b s n < cofA b s n j := by
  have hjn : (j : ℕ) < n := by
    have := j.isLt
    have : (j : ℕ) ≠ n := fun h => hj (Fin.ext (by simp [h]))
    omega
  rw [aExp, cofA]
  have hle : ∀ i : Fin n, expT b (s + n - 1) ≤ expT b (s + i + (j.succAbove (Fin.rev i) : ℕ)) := by
    intro i
    apply (expT_strictMono b).monotone
    rw [val_succAbove, Fin.val_rev]
    have := i.isLt
    split_ifs <;> omega
  have i0 : Fin n := ⟨0, by omega⟩
  calc n * expT b (s + n - 1) = ∑ _i : Fin n, expT b (s + n - 1) := by simp
    _ < _ := by
      refine Finset.sum_lt_sum (fun i _ => hle i) ⟨⟨0, by omega⟩, Finset.mem_univ _, ?_⟩
      apply expT_strictMono b
      rw [val_succAbove, Fin.val_rev]
      simp only
      split_ifs <;> omega

theorem eExp_succ_eq (s n : ℕ) :
    eExp b (s + 1) n = ∑ i : Fin n, expU b (s + i + ((i : ℕ) + 1)) := by
  rw [sum_fin_eq_range (fun i => expU b (s + i + (i + 1))), eExp]
  refine Finset.sum_congr rfl fun i _ => ?_
  congr 1
  ring

theorem cofE_le (s n : ℕ) (j : Fin (n + 1)) : cofE b s n j ≤ eExp b (s + 1) n := by
  rw [eExp_succ_eq, cofE]
  refine Finset.sum_le_sum fun i _ => (expU_strictMono b).monotone ?_
  rw [val_succAbove]
  split_ifs <;> omega

theorem cofE_zero (s n : ℕ) : cofE b s n 0 = eExp b (s + 1) n := by
  rw [eExp_succ_eq, cofE]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [val_succAbove]
  simp

theorem cofE_lt (s n : ℕ) (j : Fin (n + 1)) (hj : j ≠ 0) :
    cofE b s n j < eExp b (s + 1) n := by
  have hj0 : 0 < (j : ℕ) := by
    rcases Nat.eq_zero_or_pos (j : ℕ) with h | h
    · exact absurd (Fin.ext h) hj
    · exact h
  have hn : 0 < n := by have := j.isLt; omega
  rw [eExp_succ_eq, cofE]
  refine Finset.sum_lt_sum (fun i _ => (expU_strictMono b).monotone ?_)
    ⟨⟨0, hn⟩, Finset.mem_univ _, (expU_strictMono b) ?_⟩
  · rw [val_succAbove]
    split_ifs <;> omega
  · rw [val_succAbove]
    simp only
    split_ifs; omega

/-- `∑_(i<n) [i<j] f i = ∑_(i<j) f i` for `j ≤ n`. -/
theorem sum_range_ite_lt (f : ℕ → ℤ) {j n : ℕ} (hjn : j ≤ n) :
    ∑ i ∈ range n, (if i < j then f i else 0) = ∑ i ∈ range j, f i := by
  induction n with
  | zero =>
    have : j = 0 := by omega
    simp [this]
  | succ n ih =>
    rcases Nat.lt_or_ge n j with h | h
    · have : j = n + 1 := by omega
      subst this
      refine Finset.sum_congr rfl fun i hi => ?_
      rw [Finset.mem_range] at hi
      simp [hi]
    · rw [Finset.sum_range_succ, ih h]
      simp [Nat.not_lt.mpr h]

/-- The ternary exponent of the `A` term at column `j > 0` drops below
that of column `0`. -/
theorem cofE_add_lt (s n : ℕ) (hb : ∀ j, b j ≤ 1) (hs : 1 ≤ s) (j : Fin (n + 1)) (hj : j ≠ 0) :
    cofE b s n j + expU b (s + j - 1) < eExp b (s + 1) n + expU b (s - 1) := by
  have hj0 : 0 < (j : ℕ) := by
    rcases Nat.eq_zero_or_pos (j : ℕ) with h | h
    · exact absurd (Fin.ext h) hj
    · exact h
  have hjn : (j : ℕ) ≤ n := by have := j.isLt; omega
  -- the drop of the ordered matching
  have h1 : (eExp b (s + 1) n : ℤ) - cofE b s n j =
      ∑ i ∈ range j, ((expU b (s + 2 * i + 1) : ℤ) - expU b (s + 2 * i)) := by
    rw [eExp_succ_eq, cofE]
    push_cast
    rw [← Finset.sum_sub_distrib, ← sum_range_ite_lt _ hjn]
    have : ∀ i : Fin n, ((expU b (s + i + ((i : ℕ) + 1)) : ℤ) -
        expU b (s + i + (j.succAbove i : ℕ))) =
        if (i : ℕ) < (j : ℕ) then
          ((expU b (s + 2 * (i : ℕ) + 1) : ℤ) - expU b (s + 2 * (i : ℕ))) else 0 := by
      intro i
      rw [val_succAbove]
      split_ifs with h
      · rw [show s + (i : ℕ) + ((i : ℕ) + 1) = s + 2 * i + 1 by ring,
          show s + (i : ℕ) + (i : ℕ) = s + 2 * i by ring]
      · simp
    rw [Finset.sum_congr rfl fun i _ => this i]
    exact Fin.sum_univ_eq_sum_range (fun k => if k < (j : ℕ) then
      ((expU b (s + 2 * k + 1) : ℤ) - expU b (s + 2 * k)) else 0) n
  -- the rise of the border entry
  have h2 : ∀ k : ℕ, (expU b (s + k - 1) : ℤ) - expU b (s - 1) =
      ∑ i ∈ range k, ((expU b (s + i) : ℤ) - expU b (s + i - 1)) := by
    intro k
    have := Finset.sum_range_sub (fun i => (expU b (s - 1 + i) : ℤ)) k
    have e1 : s - 1 + k = s + k - 1 := by omega
    rw [e1, Nat.add_zero] at this
    rw [← this]
    refine Finset.sum_congr rfl fun i _ => ?_
    have e2 : s - 1 + (i + 1) = s + i := by omega
    have e3 : s - 1 + i = s + i - 1 := by omega
    rw [e2, e3]
  -- termwise comparison by strict convexity
  have hΔ : StrictMono fun k => (expU b (k + 1) : ℤ) - expU b k :=
    strictMono_nat_of_lt_succ fun k => expU_convex hb k
  have h3 : ∑ i ∈ range j, ((expU b (s + i) : ℤ) - expU b (s + i - 1)) <
      ∑ i ∈ range j, ((expU b (s + 2 * i + 1) : ℤ) - expU b (s + 2 * i)) := by
    refine Finset.sum_lt_sum_of_nonempty ⟨0, by simp [hj0]⟩ fun i _ => ?_
    have := hΔ (show s + i - 1 < s + 2 * i by omega)
    have e : s + i - 1 + 1 = s + i := by omega
    simp only [e] at this
    exact this
  have : ((cofE b s n j + expU b (s + j - 1) : ℕ) : ℤ) <
      ((eExp b (s + 1) n + expU b (s - 1) : ℕ) : ℤ) := by
    push_cast
    linarith [h2 j]
  exact_mod_cast this

/-! ## Integrality of the normalized borders -/

theorem not_three_dvd_mul {x y : ℤ} (hx : ¬ (3 : ℤ) ∣ x) (hy : ¬ (3 : ℤ) ∣ y) :
    ¬ (3 : ℤ) ∣ x * y := fun h => (Int.prime_three.dvd_or_dvd h).elim hx hy

theorem not_three_dvd_neg_one_pow (k : ℕ) : ¬ (3 : ℤ) ∣ (-1) ^ k := by
  intro h
  have := Int.prime_three.dvd_of_dvd_pow h
  omega

theorem odd_neg_one_pow (k : ℕ) : Odd ((-1 : ℤ) ^ k) := Odd.pow ⟨-1, by norm_num⟩

/-- `sigma_t = N / 3^(U_(t-1))` with `N` odd and prime to 3. -/
theorem partialSum_norm (t : ℕ) (ht : 1 ≤ t) :
    ∃ N : ℤ, Odd N ∧ ¬ (3 : ℤ) ∣ N ∧ partialSum b t = N / 3 ^ expU b (t - 1) := by
  have hsum : partialSum b t =
      ∑ k : Fin t, (2 : ℚ) ^ expT b k * ((1 : ℤ) : ℚ) / 3 ^ expU b k := by
    rw [partialSum, ← Fin.sum_univ_eq_sum_range]
    simp [coef]
  have key := norm_sum_eq (fun _ : Fin t => (1 : ℤ)) (fun k => expT b k) (fun k => expU b k) 0
    (expU b (t - 1)) (fun _ => Nat.zero_le _)
    (fun k => (expU_strictMono b).monotone (Nat.le_sub_one_of_lt k.isLt))
  refine ⟨_, norm_sum_odd (fun _ : Fin t => (1 : ℤ)) (fun k : Fin t => expT b k)
    (fun k : Fin t => expU b k) 0 (expU b (t - 1)) ⟨0, ht⟩ (by simp [expT_zero]) odd_one ?_,
    norm_sum_not_three (fun _ : Fin t => (1 : ℤ)) (fun k : Fin t => expT b k)
    (fun k : Fin t => expU b k) 0 (expU b (t - 1)) ⟨t - 1, by omega⟩ rfl (by simp) ?_, ?_⟩
  · intro k hk
    have : 0 < (k : ℕ) := by
      rcases Nat.eq_zero_or_pos (k : ℕ) with h | h
      · exact absurd (Fin.ext h) hk
      · exact h
    have := expT_strictMono b this
    rwa [expT_zero] at this
  · intro k hk
    apply expU_strictMono b
    have : (k : ℕ) ≠ t - 1 := fun h => hk (Fin.ext h)
    have := k.isLt
    omega
  · rw [← key, hsum]
    field_simp
    simp

theorem normA_int (hb : ∀ j, b j ≤ 1) (s n : ℕ) (hs : 1 ≤ s) :
    ∃ z : ℤ, normA b s n = z ∧ Odd z ∧ ¬ (3 : ℤ) ∣ z := by
  choose N hNodd hN3 hN using fun j : Fin (n + 1) => partialSum_norm (b := b) (s + j) (by omega)
  choose d hdodd hd3 hd using fun j : Fin (n + 1) => cof_norm hb s n j
  set z : Fin (n + 1) → ℤ := fun j => N j * ((-1) ^ (n + (j : ℕ)) * d j) with hz
  set α : Fin (n + 1) → ℕ := fun j => cofA b s n j with hα
  set β : Fin (n + 1) → ℕ := fun j => cofE b s n j + expU b (s + j - 1) with hβ
  have hA : borderA b s n = ∑ j, (2 : ℚ) ^ α j * z j / 3 ^ β j := by
    rw [borderA, border_eq]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [hN j, hd j]
    simp only [hz, hα, hβ]
    push_cast
    field_simp
    ring
  have hβ0 : β 0 = eExp b (s + 1) n + expU b (s - 1) := by
    simp only [hβ, cofE_zero, Fin.val_zero, Nat.add_zero]
  have hβle : ∀ j, β j ≤ eExp b (s + 1) n + expU b (s - 1) := by
    intro j
    by_cases h : j = 0
    · rw [h, hβ0]
    · exact (cofE_add_lt s n hb hs j h).le
  have key := norm_sum_eq z α β (aExp b s n) _ (fun j => cofA_ge s n j) hβle
  refine ⟨_, ?_, norm_sum_odd z α β _ _ (Fin.last n) (cofA_last s n) ?_
    (fun j hj => cofA_gt s n j hj),
    norm_sum_not_three z α β _ _ 0 hβ0 ?_ (fun j hj => cofE_add_lt s n hb hs j hj)⟩
  · rw [← key, normA, hA]
  · exact (hNodd _).mul ((odd_neg_one_pow _).mul (hdodd _))
  · exact not_three_dvd_mul (hN3 _) (not_three_dvd_mul (not_three_dvd_neg_one_pow _) (hd3 _))

theorem normB_int (hb : ∀ j, b j ≤ 1) (s n : ℕ) :
    ∃ z : ℤ, normB b s n = 3 ^ expU b (s - 1) * z ∧ Odd z ∧ ¬ (3 : ℤ) ∣ z := by
  choose d hdodd hd3 hd using fun j : Fin (n + 1) => cof_norm hb s n j
  set z : Fin (n + 1) → ℤ := fun j => (-1) ^ (n + (j : ℕ)) * d j with hz
  set α : Fin (n + 1) → ℕ := fun j => cofA b s n j with hα
  set β : Fin (n + 1) → ℕ := fun j => cofE b s n j with hβ
  have hB : borderB b s n = ∑ j, (2 : ℚ) ^ α j * z j / 3 ^ β j := by
    rw [borderB, border_eq]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [hd j]
    simp only [hz, hα, hβ]
    push_cast
    ring
  have key := norm_sum_eq z α β (aExp b s n) _ (fun j => cofA_ge s n j)
    (fun j => cofE_le s n j)
  refine ⟨_, ?_, norm_sum_odd z α β _ _ (Fin.last n) (cofA_last s n) ?_
    (fun j hj => cofA_gt s n j hj),
    norm_sum_not_three z α β _ _ 0 (cofE_zero s n) ?_ (fun j hj => cofE_lt s n j hj)⟩
  · rw [← key, normB, hB, pow_add]
    ring
  · exact (odd_neg_one_pow _).mul (hdodd _)
  · exact not_three_dvd_mul (not_three_dvd_neg_one_pow _) (hd3 _)

/-! ## The moment functional and the Desnanot-Jacobi identity -/

/-- `∑_j K^(s,n)_j c_(s+l+j)`: the border evaluated on moment row `l`. -/
def mom (b : ℕ → ℕ) (s n l : ℕ) : ℚ :=
  ∑ j : Fin (n + 1), coef b (s + l + j) * cof b s n j

theorem mom_lt (s n l : ℕ) (hl : l < n) : mom b s n l = 0 := by
  rw [mom, ← border_row_eq]
  exact border_row_dup s n l hl

theorem mom_top (s n : ℕ) : mom b s n n = hankel b s (n + 1) := by
  rw [mom, ← border_row_eq]
  exact border_row_top s n

theorem desnanot (hb : ∀ j, b j ≤ 1) (s p : ℕ) :
    hankel b s (p + 1 + 1) * hankel b (s + 2) p =
      hankel b s (p + 1) * hankel b (s + 2) (p + 1) - hankel b (s + 1) (p + 1) ^ 2 := by
  set u := cof b s (p + 1) with hu
  set v := cof b (s + 1) (p + 1) with hv
  set y := cof b (s + 2) p with hy
  set z : Fin (p + 1 + 1) → ℚ := fun k => v 0 * u k - u 0 * v k with hz
  have hz0 : z 0 = 0 := by simp only [hz]; ring
  -- the moment rows `1, ..., p+1` against `z`
  have hMz : ∀ l : Fin (p + 1), ∑ k : Fin (p + 1), coef b (s + 2 + l + k) * z k.succ =
      if (l : ℕ) < p then 0 else v 0 * hankel b s (p + 1 + 1) := by
    intro l
    have hfull : ∑ k : Fin (p + 1 + 1), coef b (s + ((l : ℕ) + 1) + k) * z k =
        ∑ k : Fin (p + 1), coef b (s + 2 + l + k) * z k.succ := by
      rw [Fin.sum_univ_succ, hz0, mul_zero, zero_add]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [Fin.val_succ, show s + ((l : ℕ) + 1) + ((k : ℕ) + 1) = s + 2 + l + k by ring]
    rw [← hfull]
    have h1 : ∑ k : Fin (p + 1 + 1), coef b (s + ((l : ℕ) + 1) + k) * z k =
        v 0 * mom b s (p + 1) ((l : ℕ) + 1) - u 0 * mom b (s + 1) (p + 1) l := by
      rw [mom, mom, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [show s + 1 + (l : ℕ) + (k : ℕ) = s + ((l : ℕ) + 1) + k by ring]
      simp only [hz, hu, hv]
      ring
    rw [h1, mom_lt (s + 1) (p + 1) l (by omega), mul_zero, sub_zero]
    split_ifs with h
    · rw [mom_lt s (p + 1) ((l : ℕ) + 1) (by omega), mul_zero]
    · have : (l : ℕ) = p := by have := l.isLt; omega
      rw [this, mom_top]
  have hS1 : ∑ l : Fin (p + 1), y l * ∑ k : Fin (p + 1), coef b (s + 2 + l + k) * z k.succ =
      y (Fin.last p) * (v 0 * hankel b s (p + 1 + 1)) := by
    rw [Finset.sum_eq_single (Fin.last p)]
    · rw [hMz]
      simp
    · intro l _ hl
      have : (l : ℕ) < p := by
        have := l.isLt
        have : (l : ℕ) ≠ p := fun h => hl (Fin.ext (by simp [h]))
        omega
      rw [hMz]
      simp [this]
    · simp
  have hS2 : ∑ l : Fin (p + 1), y l * ∑ k : Fin (p + 1), coef b (s + 2 + l + k) * z k.succ =
      z (Fin.last (p + 1)) * hankel b (s + 2) (p + 1) := by
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm]
    have : ∀ k : Fin (p + 1), ∑ l : Fin (p + 1), y l * (coef b (s + 2 + l + k) * z k.succ) =
        z k.succ * mom b (s + 2) p k := by
      intro k
      rw [mom, Finset.mul_sum]
      refine Finset.sum_congr rfl fun l _ => ?_
      rw [show s + 2 + (l : ℕ) + k = s + 2 + k + l by ring]
      simp only [hy]
      ring
    rw [Finset.sum_congr rfl fun k _ => this k, Finset.sum_eq_single (Fin.last p)]
    · rw [Fin.val_last, mom_top]
      rfl
    · intro k _ hk
      have : (k : ℕ) < p := by
        have := k.isLt
        have : (k : ℕ) ≠ p := fun h => hk (Fin.ext (by simp [h]))
        omega
      rw [mom_lt (s + 2) p k this, mul_zero]
    · simp
  have hv0 : v 0 = (-1) ^ (p + 1) * hankel b (s + 2) (p + 1) := by
    rw [hv, cof_zero]
  have hu0 : u 0 = (-1) ^ (p + 1) * hankel b (s + 1) (p + 1) := by
    rw [hu, cof_zero]
  have hzl : z (Fin.last (p + 1)) =
      v 0 * hankel b s (p + 1) - u 0 * hankel b (s + 1) (p + 1) := by
    simp only [hz, hu, hv, cof_last]
  have hyl : y (Fin.last p) = hankel b (s + 2) p := by rw [hy, cof_last]
  have e := hS1.symm.trans hS2
  rw [hzl, hyl, hv0, hu0] at e
  have hne : (-1 : ℚ) ^ (p + 1) * hankel b (s + 2) (p + 1) ≠ 0 :=
    mul_ne_zero (pow_ne_zero _ (by norm_num)) (hankel_ne_zero hb _ _)
  have key : ((-1 : ℚ) ^ (p + 1) * hankel b (s + 2) (p + 1)) *
      (hankel b s (p + 1 + 1) * hankel b (s + 2) p -
        (hankel b s (p + 1) * hankel b (s + 2) (p + 1) - hankel b (s + 1) (p + 1) ^ 2)) = 0 := by
    linear_combination e
  exact sub_eq_zero.mp ((mul_eq_zero.mp key).resolve_left hne)

section Pade

open Polynomial

/-! ## The Padé pair and the cross identities -/

/-- The truncated series `∑_(k<L) c_k x^k`. -/
noncomputable def Fpoly (b : ℕ → ℕ) (L : ℕ) : ℚ[X] :=
  ∑ k ∈ range L, C (coef b k) * X ^ k

/-- `Q_(s,n)(x) = ∑_j K_j x^(n-j)`. -/
noncomputable def Qpoly (b : ℕ → ℕ) (s n : ℕ) : ℚ[X] :=
  ∑ j : Fin (n + 1), C (cof b s n j) * X ^ (n - (j : ℕ))

/-- `P_(s,n) = [Q_(s,n) F]_(degree < s+n)`, written termwise. -/
noncomputable def Ppoly (b : ℕ → ℕ) (s n : ℕ) : ℚ[X] :=
  ∑ j : Fin (n + 1), C (cof b s n j) * X ^ (n - (j : ℕ)) * Fpoly b (s + j)

/-- The approximation error `Q_(s,n) F_L - P_(s,n)`. -/
noncomputable def Epoly (b : ℕ → ℕ) (s n L : ℕ) : ℚ[X] :=
  Qpoly b s n * Fpoly b L - Ppoly b s n

theorem eval_Fpoly (L : ℕ) : (Fpoly b L).eval 1 = partialSum b L := by
  simp [Fpoly, partialSum, eval_finsetSum]

theorem eval_Ppoly (s n : ℕ) : (Ppoly b s n).eval 1 = borderA b s n := by
  rw [borderA, border_eq]
  simp only [Ppoly, eval_finsetSum, eval_mul, eval_C, eval_pow, eval_X, one_pow, mul_one,
    eval_Fpoly]
  refine Finset.sum_congr rfl fun j _ => ?_
  ring

theorem eval_Qpoly (s n : ℕ) : (Qpoly b s n).eval 1 = borderB b s n := by
  rw [borderB, border_eq]
  simp [Qpoly, eval_finsetSum]

theorem coeff_Fpoly (L t : ℕ) : (Fpoly b L).coeff t = if t < L then coef b t else 0 := by
  simp only [Fpoly, finsetSum_coeff, coeff_C_mul, coeff_X_pow]
  simp

theorem natDegree_Fpoly (L : ℕ) : (Fpoly b L).natDegree ≤ L - 1 := by
  refine natDegree_sum_le_of_forall_le _ _ fun k hk => ?_
  rw [Finset.mem_range] at hk
  exact (natDegree_C_mul_X_pow_le _ _).trans (by omega)

theorem natDegree_Qpoly (s n : ℕ) : (Qpoly b s n).natDegree ≤ n :=
  natDegree_sum_le_of_forall_le _ _ fun _ _ =>
    (natDegree_C_mul_X_pow_le _ _).trans (Nat.sub_le _ _)

theorem natDegree_Ppoly (s n : ℕ) (hs : 1 ≤ s) : (Ppoly b s n).natDegree ≤ s + n - 1 := by
  refine natDegree_sum_le_of_forall_le _ _ fun j _ => ?_
  refine (natDegree_mul_le_of_le (natDegree_C_mul_X_pow_le _ _) (natDegree_Fpoly _)).trans ?_
  have := j.isLt
  omega

theorem Qpoly_coeff_zero (s n : ℕ) : (Qpoly b s n).coeff 0 = hankel b s n := by
  simp only [Qpoly, finsetSum_coeff, coeff_C_mul, coeff_X_pow]
  rw [Finset.sum_eq_single (Fin.last n)]
  · simp [cof_last]
  · intro j _ hj
    have : (j : ℕ) < n := by
      have := j.isLt
      have : (j : ℕ) ≠ n := fun h => hj (Fin.ext (by simp [h]))
      omega
    have : (0 : ℕ) ≠ n - (j : ℕ) := by omega
    simp [this]
  · simp

theorem coeff_Epoly (s n L d : ℕ) (hd : d < L) :
    (Epoly b s n L).coeff d = if s + n ≤ d then mom b s n (d - s - n) else 0 := by
  have hE : Epoly b s n L =
      ∑ j : Fin (n + 1), X ^ (n - (j : ℕ)) * (C (cof b s n j) * (Fpoly b L - Fpoly b (s + j))) := by
    rw [Epoly, Qpoly, Ppoly, Finset.sum_mul, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    ring
  rw [hE, finsetSum_coeff]
  simp only [coeff_X_pow_mul', coeff_C_mul, coeff_sub, coeff_Fpoly]
  split_ifs with h
  · rw [mom]
    refine Finset.sum_congr rfl fun j _ => ?_
    have := j.isLt
    have e : d - (n - (j : ℕ)) = s + (d - s - n) + j := by omega
    rw [ite_eq_left (by omega), ite_eq_left (by omega), ite_eq_right (by omega), e]
    ring
  · refine Finset.sum_eq_zero fun j _ => ?_
    have := j.isLt
    split_ifs <;> first | omega | simp

theorem Epoly_coeff_lt (s n L d : ℕ) (hd : d < L) (hd' : d < s + 2 * n) :
    (Epoly b s n L).coeff d = 0 := by
  rw [coeff_Epoly s n L d hd]
  split_ifs with h
  · exact mom_lt s n _ (by omega)
  · rfl

theorem Epoly_coeff_top (s n L : ℕ) (hL : s + 2 * n < L) :
    (Epoly b s n L).coeff (s + 2 * n) = hankel b s (n + 1) := by
  rw [coeff_Epoly s n L _ hL, ite_eq_left (by omega),
    show s + 2 * n - s - n = n by omega, mom_top]

/-- The polynomial cross identity, evaluated at 1. -/
theorem cross (s n s' n' D L : ℕ) (hs : 1 ≤ s) (hs' : 1 ≤ s') (hL : D < L)
    (h1 : s + n - 1 + n' ≤ D) (h2 : s' + n' - 1 + n ≤ D)
    (h3 : D ≤ s + 2 * n) (h4 : D ≤ s' + 2 * n') :
    borderA b s n * borderB b s' n' - borderA b s' n' * borderB b s n =
      (Epoly b s' n' L).coeff D * hankel b s n - (Epoly b s n L).coeff D * hankel b s' n' := by
  set R := Ppoly b s n * Qpoly b s' n' - Ppoly b s' n' * Qpoly b s n with hRdef
  have hR : R = Epoly b s' n' L * Qpoly b s n - Epoly b s n L * Qpoly b s' n' := by
    simp only [hRdef, Epoly]
    ring
  have hE : X ^ D ∣ Epoly b s n L := X_pow_dvd_iff.mpr fun d hd =>
    Epoly_coeff_lt s n L d (by omega) (by omega)
  have hE' : X ^ D ∣ Epoly b s' n' L := X_pow_dvd_iff.mpr fun d hd =>
    Epoly_coeff_lt s' n' L d (by omega) (by omega)
  obtain ⟨G, hG⟩ := hE
  obtain ⟨G', hG'⟩ := hE'
  have hRX : R = X ^ D * (G' * Qpoly b s n - G * Qpoly b s' n') := by
    rw [hR, hG, hG']
    ring
  have hRdeg : R.natDegree ≤ D := by
    rw [hRdef]
    refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
    · exact (natDegree_mul_le_of_le (natDegree_Ppoly s n hs) (natDegree_Qpoly s' n')).trans h1
    · exact (natDegree_mul_le_of_le (natDegree_Ppoly s' n' hs') (natDegree_Qpoly s n)).trans h2
  have hRmono : R = C (R.coeff D) * X ^ D := by
    ext d
    rw [coeff_C_mul_X_pow]
    split_ifs with h
    · rw [h]
    · rcases lt_or_gt_of_ne h with h | h
      · rw [hRX, coeff_X_pow_mul', ite_eq_right (by omega)]
      · exact coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt hRdeg h)
  have hcoeffD : R.coeff D = G'.coeff 0 * (Qpoly b s n).coeff 0 -
      G.coeff 0 * (Qpoly b s' n').coeff 0 := by
    rw [hRX, coeff_X_pow_mul', ite_eq_left le_rfl, Nat.sub_self, coeff_sub, mul_coeff_zero,
      mul_coeff_zero]
  have hG0 : G.coeff 0 = (Epoly b s n L).coeff D := by
    rw [hG, coeff_X_pow_mul', ite_eq_left le_rfl, Nat.sub_self]
  have hG0' : G'.coeff 0 = (Epoly b s' n' L).coeff D := by
    rw [hG', coeff_X_pow_mul', ite_eq_left le_rfl, Nat.sub_self]
  have heval : R.eval 1 =
      borderA b s n * borderB b s' n' - borderA b s' n' * borderB b s n := by
    simp only [hRdef, eval_sub, eval_mul, eval_Ppoly, eval_Qpoly]
  rw [← heval, hRmono, eval_mul, eval_C, eval_pow, eval_X, one_pow, mul_one, hcoeffD, hG0, hG0',
    Qpoly_coeff_zero, Qpoly_coeff_zero]

/-- `det(X_(s,n), X_(s,n-1)) = H_(s,n)^2`. -/
theorem cross_prev (s p : ℕ) (hs : 1 ≤ s) :
    borderA b s (p + 1) * borderB b s p - borderA b s p * borderB b s (p + 1) =
      hankel b s (p + 1) ^ 2 := by
  rw [cross s (p + 1) s p (s + 2 * p) (s + 2 * p + 1) hs hs (by omega) (by omega) (by omega)
    (by omega) (by omega), Epoly_coeff_top s p _ (by omega),
    Epoly_coeff_lt s (p + 1) _ _ (by omega) (by omega)]
  ring

/-- `det(X_(s,n), X_(s+2,n-1)) = H_(s+1,n)^2`. -/
theorem cross_skip (hb : ∀ j, b j ≤ 1) (s p : ℕ) (hs : 1 ≤ s) :
    borderA b s (p + 1) * borderB b (s + 2) p - borderA b (s + 2) p * borderB b s (p + 1) =
      hankel b (s + 1) (p + 1) ^ 2 := by
  rw [cross s (p + 1) (s + 2) p (s + 2 * (p + 1)) (s + 2 * (p + 1) + 1) hs (by omega) (by omega)
    (by omega) (by omega) (by omega) (by omega), Epoly_coeff_top s (p + 1) _ (by omega),
    show s + 2 * (p + 1) = s + 2 + 2 * p by ring, Epoly_coeff_top (s + 2) p _ (by omega)]
  have := desnanot hb s p
  linear_combination -this

end Pade

/-! ## The dyadic error of the Padé pair -/

theorem norm_two_padic : ‖(2 : ℚ_[2])‖ = 2⁻¹ := by
  have := Padic.norm_p (p := 2)
  simpa using this

theorem norm_odd_padic {d : ℤ} (hd : Odd d) : ‖(d : ℚ_[2])‖ = 1 := by
  rw [Padic.norm_intCast_eq_one_iff]
  obtain ⟨k, rfl⟩ := hd
  exact ⟨1, -k, by push_cast; ring⟩

theorem norm_three_padic : ‖(3 : ℚ_[2])‖ = 1 := by
  have := norm_odd_padic (d := 3) ⟨1, by norm_num⟩
  simpa using this

theorem norm_of_form {x : ℚ} {a e : ℕ} {d : ℤ} (hd : Odd d) (hx : x = 2 ^ a * d / 3 ^ e) :
    ‖(x : ℚ_[2])‖ = ((2 : ℝ) ^ a)⁻¹ := by
  rw [hx]
  push_cast
  rw [norm_div, norm_mul, norm_pow, norm_pow, norm_two_padic, norm_three_padic,
    norm_odd_padic hd]
  simp [inv_pow]

theorem norm_coef (j : ℕ) : ‖(coef b j : ℚ_[2])‖ = ((2 : ℝ) ^ expT b j)⁻¹ :=
  norm_of_form (d := 1) (e := expU b j) odd_one (by simp [coef])

theorem le_expT (j : ℕ) : j ≤ expT b j := by
  unfold expT
  omega

theorem summable_coef : Summable fun j => (coef b j : ℚ_[2]) := by
  refine Summable.of_norm_bounded summable_geometric_two fun j => ?_
  rw [norm_coef, ← inv_pow, inv_eq_one_div]
  exact pow_le_pow_of_le_one (by norm_num) (by norm_num) (le_expT j)

theorem error_eq (s n : ℕ) :
    (borderB b s n : ℚ_[2]) * bank b - borderA b s n = ∑' l, (mom b s n l : ℚ_[2]) := by
  have hc := summable_coef (b := b)
  have hsh : ∀ t, Summable fun l => (coef b (l + t) : ℚ_[2]) :=
    fun t => (summable_nat_add_iff t).mpr hc
  have htail : ∀ t, bank b - (partialSum b t : ℚ_[2]) = ∑' l, (coef b (l + t) : ℚ_[2]) := by
    intro t
    rw [bank, ← hc.sum_add_tsum_nat_add t, partialSum]
    push_cast
    ring
  have hmom : ∀ l, (mom b s n l : ℚ_[2]) =
      ∑ j : Fin (n + 1), (coef b (l + (s + j)) : ℚ_[2]) * cof b s n j := by
    intro l
    rw [mom]
    push_cast
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [show s + l + (j : ℕ) = l + (s + j) by ring]
  rw [borderA, borderB, border_eq, border_eq, tsum_congr hmom,
    Summable.tsum_finsetSum fun j _ => (hsh _).mul_right _]
  push_cast
  rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [tsum_mul_right, ← htail]
  ring

theorem summable_mom (s n : ℕ) : Summable fun l => (mom b s n l : ℚ_[2]) := by
  have hc := summable_coef (b := b)
  have : ∀ l, (mom b s n l : ℚ_[2]) =
      ∑ j : Fin (n + 1), (coef b (l + (s + j)) : ℚ_[2]) * cof b s n j := by
    intro l
    rw [mom]
    push_cast
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [show s + l + (j : ℕ) = l + (s + j) by ring]
  simp_rw [this]
  exact summable_sum fun j _ => ((summable_nat_add_iff _).mpr hc).mul_right _

theorem mom_norm_gt (hb : ∀ j, b j ≤ 1) (s n L : ℕ) (hL : n < L) :
    ‖(mom b s n L : ℚ_[2])‖ ≤ ((2 : ℝ) ^ ((n + 1) * expT b (s + n) + 1))⁻¹ := by
  set r : Fin (n + 1) → ℕ := fun i => if (i : ℕ) < n then s + i else s + L with hr
  have hrm : StrictMono r := by
    intro i j hij
    have hij' : (i : ℕ) < j := hij
    have := j.isLt
    simp only [hr]
    split_ifs <;> omega
  obtain ⟨d, hd, -, h⟩ := genHankel hb r (fun k : Fin (n + 1) => (k : ℕ)) hrm
    (fun i j hij => by simpa using hij)
  have hmom : mom b s n L = (Matrix.of fun i k : Fin (n + 1) => coef b (r i + k)).det := by
    rw [mom, ← border_row_eq, border]
    congr 1
    ext i k
    simp only [Matrix.of_apply, hr]
    split_ifs <;> rfl
  rw [hmom, norm_of_form hd h]
  apply inv_anti₀ (by positivity)
  apply pow_le_pow_right₀ (by norm_num)
  have hle : ∀ i : Fin (n + 1), expT b (s + n) ≤ expT b (r i + (Fin.rev i : ℕ)) := by
    intro i
    apply (expT_strictMono b).monotone
    rw [Fin.val_rev]
    have := i.isLt
    simp only [hr]
    split_ifs <;> omega
  have hlt : (n + 1) * expT b (s + n) <
      ∑ i : Fin (n + 1), expT b (r i + (Fin.rev i : ℕ)) := by
    calc (n + 1) * expT b (s + n) = ∑ _i : Fin (n + 1), expT b (s + n) := by simp
      _ < _ := by
        refine Finset.sum_lt_sum (fun i _ => hle i) ⟨Fin.last n, Finset.mem_univ _, ?_⟩
        apply expT_strictMono b
        simp [hr]
        omega
  omega

theorem error_norm (hb : ∀ j, b j ≤ 1) (s n : ℕ) :
    ‖(borderB b s n : ℚ_[2]) * bank b - borderA b s n‖ =
      ((2 : ℝ) ^ ((n + 1) * expT b (s + n)))⁻¹ := by
  have hg := summable_mom (b := b) s n
  rw [error_eq, ← hg.sum_add_tsum_nat_add n]
  have h0 : ∑ l ∈ range n, (mom b s n l : ℚ_[2]) = 0 :=
    Finset.sum_eq_zero fun l hl => by rw [mom_lt s n l (Finset.mem_range.mp hl)]; simp
  rw [h0, zero_add, ((summable_nat_add_iff n).mpr hg).tsum_eq_zero_add, zero_add, mom_top]
  obtain ⟨d, hd, -, hH⟩ := hankel_norm hb s (n + 1)
  have hnorm0 : ‖(hankel b s (n + 1) : ℚ_[2])‖ = ((2 : ℝ) ^ ((n + 1) * expT b (s + n)))⁻¹ := by
    rw [norm_of_form hd hH, aExp, show s + (n + 1) - 1 = s + n by omega]
  have htail : ‖∑' l, (mom b s n (l + 1 + n) : ℚ_[2])‖ ≤
      ((2 : ℝ) ^ ((n + 1) * expT b (s + n) + 1))⁻¹ :=
    IsUltrametricDist.norm_tsum_le_of_forall_le fun l => mom_norm_gt hb s n _ (by omega)
  have hlt : ((2 : ℝ) ^ ((n + 1) * expT b (s + n) + 1))⁻¹ <
      ((2 : ℝ) ^ ((n + 1) * expT b (s + n)))⁻¹ := by
    apply inv_strictAnti₀ (by positivity)
    exact pow_lt_pow_right₀ (by norm_num) (by omega)
  rw [IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm (by rw [hnorm0]; linarith), hnorm0]
  exact max_eq_left (by linarith)

/-! ## The pair-content bound -/

theorem isCoprime_two_of_odd {z : ℤ} (hz : Odd z) : IsCoprime z 2 := by
  obtain ⟨k, rfl⟩ := hz
  exact ⟨1, -k, by ring⟩

theorem isCoprime_three_of_not_dvd {z : ℤ} (hz : ¬ (3 : ℤ) ∣ z) : IsCoprime z 3 :=
  ((Irreducible.coprime_iff_not_dvd Int.prime_three.irreducible).mpr hz).symm

theorem nat_gcd_sq (x y : ℕ) : Nat.gcd (x ^ 2) (y ^ 2) = Nat.gcd x y ^ 2 := by
  obtain ⟨u, v, huv, hx, hy⟩ := Nat.exists_coprime x y
  set g := Nat.gcd x y
  rw [hx, hy, mul_pow, mul_pow, mul_comm (u ^ 2), mul_comm (v ^ 2), Nat.gcd_mul_left,
    Nat.Coprime.gcd_eq_one (huv.pow 2 2), mul_one]

theorem dvd_gcd_sq {C d₁ d₂ : ℤ} (h1 : C ∣ d₁ ^ 2) (h2 : C ∣ d₂ ^ 2) :
    C ∣ (Int.gcd d₁ d₂ : ℤ) ^ 2 := by
  rw [← Int.natAbs_dvd_natAbs] at h1 h2 ⊢
  rw [Int.natAbs_pow] at h1 h2
  rw [Int.natAbs_pow, Int.natAbs_natCast, Int.gcd, ← nat_gcd_sq]
  exact Nat.dvd_gcd h1 h2

theorem content_from_cross {A B A' B' H : ℚ} {IA IB IA' IB' d C : ℤ} {α E α' E' a e : ℕ}
    (hA : A = 2 ^ α * IA / 3 ^ E) (hB : B = 2 ^ α * IB / 3 ^ E)
    (hA' : A' = 2 ^ α' * IA' / 3 ^ E') (hB' : B' = 2 ^ α' * IB' / 3 ^ E')
    (hH : H = 2 ^ a * d / 3 ^ e) (hx : A * B' - A' * B = H ^ 2)
    (hCA : C ∣ IA) (hCB : C ∣ IB) (hC2 : IsCoprime C 2) (hC3 : IsCoprime C 3) :
    C ∣ d ^ 2 := by
  have key : (IA * IB' - IA' * IB) * ((2 : ℤ) ^ (α + α') * 3 ^ (2 * e)) =
      d ^ 2 * ((2 : ℤ) ^ (2 * a) * 3 ^ (E + E')) := by
    have h1 : (((IA * IB' - IA' * IB) * ((2 : ℤ) ^ (α + α') * 3 ^ (2 * e)) : ℤ) : ℚ) =
        (A * B' - A' * B) * (3 ^ E * 3 ^ E' * 3 ^ (2 * e)) := by
      rw [hA, hB, hA', hB']
      push_cast
      field_simp
      ring
    have h2 : ((d ^ 2 * ((2 : ℤ) ^ (2 * a) * 3 ^ (E + E')) : ℤ) : ℚ) =
        H ^ 2 * (3 ^ E * 3 ^ E' * 3 ^ (2 * e)) := by
      rw [hH]
      push_cast
      field_simp
      ring
    have h3 : (((IA * IB' - IA' * IB) * ((2 : ℤ) ^ (α + α') * 3 ^ (2 * e)) : ℤ) : ℚ) =
        ((d ^ 2 * ((2 : ℤ) ^ (2 * a) * 3 ^ (E + E')) : ℤ) : ℚ) := by
      rw [h1, h2, hx]
    exact_mod_cast h3
  have hdvd : C ∣ d ^ 2 * ((2 : ℤ) ^ (2 * a) * 3 ^ (E + E')) := by
    rw [← key]
    exact Dvd.dvd.mul_right (dvd_sub (Dvd.dvd.mul_right hCA _) (Dvd.dvd.mul_left hCB _)) _
  exact (IsCoprime.mul_right hC2.pow_right hC3.pow_right).dvd_of_dvd_mul_right hdvd

theorem borderA_of_norm (s n : ℕ) :
    borderA b s n = 2 ^ aExp b s n * normA b s n / 3 ^ (eExp b (s + 1) n + expU b (s - 1)) := by
  rw [normA]
  field_simp

theorem borderB_of_norm (s n : ℕ) :
    borderB b s n = 2 ^ aExp b s n * normB b s n / 3 ^ (eExp b (s + 1) n + expU b (s - 1)) := by
  rw [normB]
  field_simp

/-- Both borders at `(s, n)` are `2^α I / 3^E` with integral `I`. -/
theorem border_forms (hb : ∀ j, b j ≤ 1) (s n : ℕ) (hs : 1 ≤ s) :
    ∃ IA IB : ℤ, borderA b s n =
        2 ^ aExp b s n * IA / 3 ^ (eExp b (s + 1) n + expU b (s - 1)) ∧
      borderB b s n = 2 ^ aExp b s n * IB / 3 ^ (eExp b (s + 1) n + expU b (s - 1)) := by
  obtain ⟨IA, hIA, -⟩ := normA_int hb s n hs
  obtain ⟨zB, hzB, -⟩ := normB_int hb s n
  refine ⟨IA, 3 ^ expU b (s - 1) * zB, ?_, ?_⟩
  · rw [borderA_of_norm, hIA]
  · rw [borderB_of_norm, hzB]
    push_cast
    ring

theorem content_part (hb : ∀ j, b j ≤ 1) (s p : ℕ) (hs : 1 ≤ s) {IA IB C : ℤ}
    (hIA : normA b s (p + 1) = IA) (hIB : normB b s (p + 1) = IB)
    (hodd : Odd IA) (h3 : ¬ (3 : ℤ) ∣ IA) (hCA : C ∣ IA) (hCB : C ∣ IB) :
    pairContent b s (p + 1) C := by
  have hC2 : IsCoprime C 2 := (isCoprime_two_of_odd hodd).of_isCoprime_of_dvd_left hCA
  have hC3 : IsCoprime C 3 := (isCoprime_three_of_not_dvd h3).of_isCoprime_of_dvd_left hCA
  obtain ⟨d₁, -, -, hd₁, hH₁⟩ := normHankel_int hb s (p + 1)
  obtain ⟨d₂, -, -, hd₂, hH₂⟩ := normHankel_int hb (s + 1) (p + 1)
  have hA : borderA b s (p + 1) =
      2 ^ aExp b s (p + 1) * IA / 3 ^ (eExp b (s + 1) (p + 1) + expU b (s - 1)) := by
    rw [borderA_of_norm, hIA]
  have hB : borderB b s (p + 1) =
      2 ^ aExp b s (p + 1) * IB / 3 ^ (eExp b (s + 1) (p + 1) + expU b (s - 1)) := by
    rw [borderB_of_norm, hIB]
  refine ⟨d₁, d₂, hd₁, hd₂, dvd_gcd_sq ?_ ?_⟩
  · obtain ⟨IA', IB', hA', hB'⟩ := border_forms hb s p hs
    exact content_from_cross hA hB hA' hB' hH₁ (cross_prev s p hs) hCA hCB hC2 hC3
  · obtain ⟨IA', IB', hA', hB'⟩ := border_forms hb (s + 2) p (by omega)
    exact content_from_cross hA hB hA' hB' hH₂ (cross_skip hb s p hs) hCA hCB hC2 hC3

/-! ## Exact valuations of the primitive pair -/

theorem norm_three_div_two_pow (E α : ℕ) : ‖(3 : ℚ_[2]) ^ E / 2 ^ α‖ = (2 : ℝ) ^ α := by
  rw [norm_div, norm_pow, norm_pow, norm_three_padic, norm_two_padic]
  simp

theorem valuation_part (hb : ∀ j, b j ≤ 1) (s n : ℕ) {IA IB C a b' : ℤ}
    (hIA : normA b s n = IA) (hIB : normB b s n = IB) (hCodd : Odd C)
    (ha : IA = C * a) (hb' : IB = C * b') :
    Padic.valuation ((b' : ℚ_[2]) * bank b - (a : ℚ_[2])) =
        (n + 1 : ℤ) * expT b (s + n) - n * expT b (s + n - 1) ∧
      (b' : ℚ_[2]) * bank b - (a : ℚ_[2]) ≠ 0 := by
  set E := eExp b (s + 1) n + expU b (s - 1) with hE
  set α := aExp b s n with hα
  set K := (n + 1) * expT b (s + n) with hK
  have hαK : α ≤ K := by
    simp only [hα, hK, aExp]
    have := (expT_strictMono b).monotone (show s + n - 1 ≤ s + n by omega)
    nlinarith
  have hIA' : (IA : ℚ_[2]) = (3 : ℚ_[2]) ^ E * (borderA b s n : ℚ_[2]) / 2 ^ α := by
    have := congrArg (fun q : ℚ => (q : ℚ_[2])) hIA
    simp only [normA] at this
    push_cast at this
    exact this.symm
  have hIB' : (IB : ℚ_[2]) = (3 : ℚ_[2]) ^ E * (borderB b s n : ℚ_[2]) / 2 ^ α := by
    have := congrArg (fun q : ℚ => (q : ℚ_[2])) hIB
    simp only [normB] at this
    push_cast at this
    exact this.symm
  have hrel : (C : ℚ_[2]) * ((b' : ℚ_[2]) * bank b - (a : ℚ_[2])) =
      (3 : ℚ_[2]) ^ E / 2 ^ α * ((borderB b s n : ℚ_[2]) * bank b - borderA b s n) := by
    calc (C : ℚ_[2]) * ((b' : ℚ_[2]) * bank b - (a : ℚ_[2])) =
        (IB : ℚ_[2]) * bank b - IA := by rw [ha, hb']; push_cast; ring
      _ = _ := by rw [hIA', hIB']; ring
  have hnorm : ‖(b' : ℚ_[2]) * bank b - (a : ℚ_[2])‖ = ((2 : ℝ) ^ (K - α))⁻¹ := by
    have := congrArg norm hrel
    rw [norm_mul, norm_mul, norm_odd_padic hCodd, one_mul, norm_three_div_two_pow,
      error_norm hb] at this
    rw [this, ← hK]
    have e : K = (K - α) + α := by omega
    rw [e, pow_add, Nat.add_sub_cancel]
    field_simp
  have hne : (b' : ℚ_[2]) * bank b - (a : ℚ_[2]) ≠ 0 := by
    intro h
    rw [h, norm_zero] at hnorm
    have : (0 : ℝ) < ((2 : ℝ) ^ (K - α))⁻¹ := by positivity
    linarith
  refine ⟨?_, hne⟩
  have hv := Padic.norm_eq_zpow_neg_valuation hne
  rw [hnorm] at hv
  have h2 : (2 : ℝ) ^ (-((K - α : ℕ) : ℤ)) =
      (2 : ℝ) ^ (-Padic.valuation ((b' : ℚ_[2]) * bank b - (a : ℚ_[2]))) := by
    rw [zpow_neg, zpow_natCast, hv]
    norm_num
  have h2' := zpow_right_injective₀ (a := (2 : ℝ)) (by norm_num) (by norm_num) h2
  have h3 : Padic.valuation ((b' : ℚ_[2]) * bank b - (a : ℚ_[2])) = ((K - α : ℕ) : ℤ) := by
    linarith
  rw [h3, Nat.cast_sub hαK, hK, hα, aExp]
  push_cast
  ring

theorem padicValInt_three_pow_mul {k : ℕ} {w : ℤ} (hw : ¬ (3 : ℤ) ∣ w) :
    padicValInt 3 (3 ^ k * w) = k := by
  have hw0 : w ≠ 0 := fun h => hw (h ▸ dvd_zero 3)
  rw [padicValInt.mul (pow_ne_zero _ (by norm_num)) hw0]
  have h1 : padicValInt 3 w = 0 := padicValInt.eq_zero_of_not_dvd (by exact_mod_cast hw)
  have h2 : padicValInt 3 ((3 : ℤ) ^ k) = k := by
    have : ((3 : ℤ) ^ k) = ((3 ^ k : ℕ) : ℤ) := by push_cast; rfl
    rw [this, padicValInt.of_nat, padicValNat.prime_pow]
  rw [h1, h2, Nat.add_zero]

theorem three_part {IB C b' zB : ℤ} {k : ℕ} (hIB : IB = 3 ^ k * zB) (hz3 : ¬ (3 : ℤ) ∣ zB)
    (hC3 : IsCoprime C 3) (hb' : IB = C * b') (hC0 : C ≠ 0) :
    ∃ w : ℤ, b' = 3 ^ k * w ∧ ¬ (3 : ℤ) ∣ w := by
  have hCz : C ∣ zB := hC3.pow_right.dvd_of_dvd_mul_left (hIB ▸ hb' ▸ dvd_mul_right C b')
  obtain ⟨w, hw⟩ := hCz
  refine ⟨w, ?_, fun h => hz3 (hw ▸ Dvd.dvd.mul_left h C)⟩
  have : C * b' = C * (3 ^ k * w) := by rw [← hb', hIB, hw]; ring
  exact mul_left_cancel₀ hC0 this

/-! ## The window cutoff -/

theorem logb_two_three : (19 / 12 : ℝ) < Real.logb 2 3 := by
  rw [Real.logb, lt_div_iff₀ (Real.log_pos (by norm_num))]
  have h : Real.log ((2 : ℝ) ^ 19) < Real.log ((3 : ℝ) ^ 12) :=
    Real.log_lt_log (by positivity) (by norm_num)
  rw [Real.log_pow, Real.log_pow] at h
  push_cast at h
  linarith

theorem valuation_le (hb : ∀ j, b j ≤ 1) (s n : ℕ) (hs : 1 ≤ s) :
    ((n + 1 : ℤ) * expT b (s + n) - n * expT b (s + n - 1) : ℤ) ≤
      2 * ((s : ℤ) + n) ^ 2 + 4 * ((s : ℤ) + n) * n + 9 * ((s : ℤ) + n) + 7 * n := by
  obtain ⟨t, ht⟩ : ∃ t, s + n = t + 1 := ⟨s + n - 1, by omega⟩
  have hst : ((s : ℤ) + n) = t + 1 := by exact_mod_cast ht
  rw [ht, expT_succ, Nat.add_sub_cancel, hst]
  have hB := bitSum_le hb t
  have hbt := hb (t + 1)
  unfold expT
  push_cast
  have h1 : ((n : ℤ) + 1) * (b (t + 1) : ℤ) ≤ (n : ℤ) + 1 := by
    have : (b (t + 1) : ℤ) ≤ 1 := by exact_mod_cast hbt
    nlinarith
  have h2 : (bitSum b t : ℤ) ≤ t := by exact_mod_cast hB
  nlinarith

theorem margin_lt (hb : ∀ j, b j ≤ 1) (s n : ℕ) (hs : 1 ≤ s) {a b' w : ℤ}
    (hv : Padic.valuation ((b' : ℚ_[2]) * bank b - (a : ℚ_[2])) =
      (n + 1 : ℤ) * expT b (s + n) - n * expT b (s + n - 1))
    (hbw : b' = 3 ^ expU b (s - 1) * w) (hw : w ≠ 0) (hk : 0 < expU b (s - 1)) :
    margin b a b' < (2 * ((s : ℝ) + n) ^ 2 + 4 * ((s : ℝ) + n) * n + 9 * ((s : ℝ) + n) +
      7 * n) - 19 / 12 * (2 * ((s : ℝ) - 1) ^ 2 + 7 * ((s : ℝ) - 1)) := by
  set k := expU b (s - 1) with hkdef
  have hK : (Padic.valuation ((b' : ℚ_[2]) * bank b - (a : ℚ_[2])) : ℝ) ≤
      2 * ((s : ℝ) + n) ^ 2 + 4 * ((s : ℝ) + n) * n + 9 * ((s : ℝ) + n) + 7 * n := by
    rw [hv]
    exact_mod_cast valuation_le hb s n hs
  have hbabs : (3 : ℝ) ^ k ≤ |(b' : ℝ)| := by
    rw [hbw]
    push_cast
    rw [abs_mul, abs_pow, abs_of_pos (by norm_num : (0 : ℝ) < 3)]
    have : (1 : ℝ) ≤ |(w : ℝ)| := by
      have := Int.one_le_abs hw
      exact_mod_cast this
    nlinarith [pow_pos (by norm_num : (0 : ℝ) < 3) k]
  have hlog : (k : ℝ) * Real.logb 2 3 ≤ Real.logb 2 (max |(a : ℝ)| |(b' : ℝ)|) := by
    rw [← Real.logb_pow]
    exact Real.logb_le_logb_of_le (by norm_num) (by positivity)
      (hbabs.trans (le_max_right _ _))
  have hkpos : (0 : ℝ) < k := by exact_mod_cast hk
  have hlog2 := logb_two_three
  have hk0 : (2 * ((s : ℝ) - 1) ^ 2 + 7 * ((s : ℝ) - 1)) ≤ k := by
    have : ((s - 1 : ℕ) : ℝ) = (s : ℝ) - 1 := by rw [Nat.cast_sub hs]; simp
    rw [hkdef, expU]
    push_cast
    rw [this]
    have : (0 : ℝ) ≤ (bitSum b (s - 1) : ℝ) := by positivity
    linarith
  unfold margin
  nlinarith

theorem window_part (hb : ∀ j, b j ≤ 1) (s n : ℕ) (hs : 1 ≤ s) {a b' w : ℤ}
    (hv : Padic.valuation ((b' : ℚ_[2]) * bank b - (a : ℚ_[2])) =
      (n + 1 : ℤ) * expT b (s + n) - n * expT b (s + n - 1))
    (hbw : b' = 3 ^ expU b (s - 1) * w) (hw : w ≠ 0) : windowCutoff b s n a b' := by
  constructor
  · intro hm
    have hk : 0 < expU b (s - 1) := by unfold expU; omega
    have h := margin_lt hb s n hs hv hbw hw hk
    obtain ⟨t, ht⟩ : ∃ t, s = 8 * n + 5 + t := ⟨s - (8 * n + 5), by omega⟩
    have hs' : (s : ℝ) = 8 * n + 5 + t := by exact_mod_cast ht
    rw [hs'] at h
    have key : (2 * ((8 * (n : ℝ) + 5 + t) + n) ^ 2 + 4 * ((8 * (n : ℝ) + 5 + t) + n) * n +
        9 * ((8 * (n : ℝ) + 5 + t) + n) + 7 * n) -
        19 / 12 * (2 * ((8 * (n : ℝ) + 5 + t) - 1) ^ 2 + 7 * ((8 * (n : ℝ) + 5 + t) - 1)) =
        -(56 * (n : ℝ) ^ 2 + 40 * n + t * (128 * n + 89 + 14 * t)) / 12 := by ring
    rw [key] at h
    have : (0 : ℝ) ≤ 56 * (n : ℝ) ^ 2 + 40 * n + t * (128 * n + 89 + 14 * t) := by positivity
    linarith
  · intro hm
    have hk : 0 < expU b (s - 1) := by unfold expU; omega
    have h := margin_lt hb s n hs hv hbw hw hk
    obtain ⟨t, ht⟩ : ∃ t, s = 9 * n + 5 + t := ⟨s - (9 * n + 5), by omega⟩
    have hs' : (s : ℝ) = 9 * n + 5 + t := by exact_mod_cast ht
    rw [hs'] at h
    have key : (2 * ((9 * (n : ℝ) + 5 + t) + n) ^ 2 + 4 * ((9 * (n : ℝ) + 5 + t) + n) * n +
        9 * ((9 * (n : ℝ) + 5 + t) + n) + 7 * n) -
        19 / 12 * (2 * ((9 * (n : ℝ) + 5 + t) - 1) ^ 2 + 7 * ((9 * (n : ℝ) + 5 + t) - 1)) =
        -(198 * (n : ℝ) ^ 2 + 129 * n + t * (156 * n + 89 + 14 * t)) / 12 := by ring
    rw [key] at h
    have : (0 : ℝ) ≤ t * (156 * n + 89 + 14 * t) := by positivity
    linarith

/-! ## The claim -/

theorem claim : statement := by
  intro b hb0 hb01 s n hs hn
  have hb : ∀ j, b j ≤ 1 := fun j => by rcases hb01 j with h | h <;> omega
  obtain ⟨IA, hIA, hIAodd, hIA3⟩ := normA_int hb s n hs
  obtain ⟨zB, hzB, hzBodd, hzB3⟩ := normB_int hb s n
  refine ⟨IA, 3 ^ expU b (s - 1) * zB, hIA, by rw [hzB]; push_cast; ring, hIAodd,
    (odd_three_pow _).mul hzBodd, hIA3, ?_⟩
  intro C a b' hC ha hb'
  have hCA : C ∣ IA := hC ▸ Int.gcd_dvd_left ..
  have hCB : C ∣ 3 ^ expU b (s - 1) * zB := hC ▸ Int.gcd_dvd_right ..
  have hCodd : Odd C := (odd_iff_not_two_dvd C).mpr fun h =>
    (odd_iff_not_two_dvd IA).mp hIAodd (h.trans hCA)
  have hC0 : C ≠ 0 := fun h => by simp [h] at hCodd
  have hC3 : IsCoprime C 3 := (isCoprime_three_of_not_dvd hIA3).of_isCoprime_of_dvd_left hCA
  have haI : IA = C * a := by rw [ha]; exact (Int.mul_ediv_cancel' hCA).symm
  have hbI : 3 ^ expU b (s - 1) * zB = C * b' := by rw [hb']; exact (Int.mul_ediv_cancel' hCB).symm
  have hIB : normB b s n = ((3 ^ expU b (s - 1) * zB : ℤ) : ℚ) := by rw [hzB]; push_cast; ring
  obtain ⟨hv, hne⟩ := valuation_part hb s n hIA hIB hCodd haI hbI
  obtain ⟨w, hbw, hw3⟩ := three_part rfl hzB3 hC3 hbI hC0
  have hw0 : w ≠ 0 := fun h => hw3 (h ▸ dvd_zero 3)
  refine ⟨?_, ⟨?_, hv, hne⟩, window_part hb s n hs hv hbw hw0⟩
  · obtain ⟨p, rfl⟩ : ∃ p, n = p + 1 := ⟨n - 1, by omega⟩
    exact content_part hb s p hs hIA hIB hIAodd hIA3 hCA hCB
  · rw [hbw]
    exact padicValInt_three_pow_mul hw3

end Collatz.L3435
