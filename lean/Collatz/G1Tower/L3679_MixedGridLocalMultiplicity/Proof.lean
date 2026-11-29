/-
Collatz/G1Tower/L3679_MixedGridLocalMultiplicity/Proof.lean -- proof of
claim L3679.

Wiki claim: wiki/theory/g1_tower/L3679_mixed_grid_local_multiplicity (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Weighted Gauss clauses on a coefficient sequence (`Bd`, `St`, `At`: the
  weighted bound, the strict bound above the last degree, and attainment at
  the last degree `b`), their product rule (`mul_clauses`), the clauses of a
  linear factor and of a product of linear factors at a Taylor center
  (`taylor_prod_clauses`), and an abstract triangular-matrix isometry
  (`iso_of_matrix`).
* The quadratic transform `T_u`, `u = 1 + b`, `v(b) = t0`, at a center
  `beta` (`Tu_iso`): the Taylor matrix of `Tmul` is
  `C(i,j) beta^(i-j) Delta^(i-j) (u^(k(k+1)/2))` (`Mx_eq`), and the forward
  differences are bounded through the integer-valued polynomials
  `C(k(k+1)/2, r)` of degree `2r` (`fwd_zero`, `Dd_bound`).
* The root-of-unity transform `T_omega` as a discrete Fourier combination of
  substitutions (`fcoef`, `Tmul_fourier`), which gives the per-degree
  inequalities in both directions between the centers `mu omega^s` and
  `omega^s` (`omega_transfer`, via `wt_transfer`).
* The two geometric root strings at the centers `mu omega^s`: factor norms
  from `x^L - y^L = prod (x - zeta y)` (`unitpow_diff`, `factor_in`), the
  counting bound `ceil(h/L)` per string (`card_in`), and the resulting
  weighted norm and last degree `(S, b)` of `H` (`H_wtidx`).
* Interpolation at the nodes `q^(r + L j)`, `j <= b`: the Lagrange identity
  with the remainder modulo the nodal polynomial (`delta_eq_mod`,
  `div_bd`, `interp_lower`), the nodes' differences by lifting the exponent
  (`lte`, `node_norm`), and the factorial denominators (`prod_dist`).
* `L > 2h` by interpolation at `q^0, ..., q^(2h)` with unit differences
  (`small_case`); the algebraic closure with the spectral norm supplies the
  roots of unity and the centers (`core_E`, `final_of_embed`, `claim`).
-/
import Collatz.G1Tower.L3679_MixedGridLocalMultiplicity.Statement

namespace Collatz.L3679

open Polynomial

section Basic

variable {E : Type} [NormedField E] [IsUltrametricDist E]

theorem norm_sum_lt_of_forall_lt {ι : Type*} (s : Finset ι) (f : ι → E) (C : ℝ) (hC : 0 < C)
    (h : ∀ i ∈ s, ‖f i‖ < C) : ‖∑ i ∈ s, f i‖ < C := by
  rcases s.eq_empty_or_nonempty with rfl | hs
  · simpa using hC
  · obtain ⟨i, hi, hle⟩ := IsUltrametricDist.exists_norm_finsetSum_le_of_nonempty hs f
    exact lt_of_le_of_lt hle (h i hi)

theorem norm_sum_eq_of_dominant {ι : Type*} (s : Finset ι) (f : ι → E) (a : ι) (ha : a ∈ s)
    (h : ∀ i ∈ s, i ≠ a → ‖f i‖ < ‖f a‖) : ‖∑ i ∈ s, f i‖ = ‖f a‖ := by
  classical
  rw [← Finset.add_sum_erase s f ha]
  rcases (s.erase a).eq_empty_or_nonempty with he | hne
  · rw [he]; simp
  · obtain ⟨i, hi, hle⟩ := IsUltrametricDist.exists_norm_finsetSum_le_of_nonempty hne f
    have hlt : ‖∑ j ∈ s.erase a, f j‖ < ‖f a‖ :=
      lt_of_le_of_lt hle (h i (Finset.mem_of_mem_erase hi) (Finset.ne_of_mem_erase hi))
    rw [add_comm, IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm hlt.ne]
    exact max_eq_right hlt.le

theorem norm_eq_one_of_sub_one_lt {x : E} (h : ‖x - 1‖ < 1) : ‖x‖ = 1 := by
  have h1 : ‖(1 : E) + (x - 1)‖ = max ‖(1 : E)‖ ‖x - 1‖ :=
    IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm (by simp; exact h.ne')
  rw [add_sub_cancel] at h1
  rw [h1, norm_one]
  exact max_eq_left h.le

end Basic

/-- The three clauses of a weighted norm on a coefficient sequence. -/
def Bd {E : Type} [NormedField E] (ρ S : ℝ) (c : ℕ → E) : Prop := ∀ i, ‖c i‖ * ρ ^ i ≤ S

def St {E : Type} [NormedField E] (ρ S : ℝ) (b : ℕ) (c : ℕ → E) : Prop :=
  ∀ i, b < i → ‖c i‖ * ρ ^ i < S

def At {E : Type} [NormedField E] (ρ S : ℝ) (b : ℕ) (c : ℕ → E) : Prop :=
  ‖c b‖ * ρ ^ b = S

section Iso

variable {E : Type} [NormedField E] [IsUltrametricDist E]

theorem iso_of_matrix {ρ S : ℝ} {b N : ℕ} {c c' : ℕ → E} {M : ℕ → ℕ → E}
    (hρ : 0 < ρ) (hS : 0 < S)
    (hcN : ∀ i, N ≤ i → c i = 0)
    (hM0 : ∀ j i, i < j → M j i = 0)
    (hMd : ∀ j, ‖M j j - 1‖ < 1)
    (hMo : ∀ j i, j ≤ i → ‖M j i‖ ≤ ρ ^ (i - j))
    (hc' : ∀ j, c' j = ∑ i ∈ Finset.range N, M j i * c i)
    (hBd : Bd ρ S c) (hSt : St ρ S b c) (hAt : At ρ S b c) :
    Bd ρ S c' ∧ St ρ S b c' ∧ At ρ S b c' := by
  have key : ∀ j i, j ≤ i → ‖M j i * c i‖ * ρ ^ j ≤ ‖c i‖ * ρ ^ i := by
    intro j i hji
    rw [norm_mul]
    have h1 : ρ ^ i = ρ ^ (i - j) * ρ ^ j := by rw [← pow_add, Nat.sub_add_cancel hji]
    rw [h1]
    have := hMo j i hji
    have hp : 0 ≤ ρ ^ j := (pow_pos hρ j).le
    calc ‖M j i‖ * ‖c i‖ * ρ ^ j ≤ ρ ^ (i - j) * ‖c i‖ * ρ ^ j := by gcongr
      _ = ‖c i‖ * (ρ ^ (i - j) * ρ ^ j) := by ring
  have hS0 : 0 ≤ S := hS.le
  have hrj : ∀ j, 0 < ρ ^ j := fun j => pow_pos hρ j
  refine ⟨?_, ?_, ?_⟩
  · intro j
    have : ‖c' j‖ ≤ S / ρ ^ j := by
      rw [hc' j]
      apply IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (div_nonneg hS0 (hrj j).le)
      intro i _
      by_cases hij : j ≤ i
      · rw [le_div_iff₀ (hrj j)]
        exact (key j i hij).trans (hBd i)
      · rw [hM0 j i (not_le.mp hij), zero_mul, norm_zero]
        exact div_nonneg hS0 (hrj j).le
    exact (le_div_iff₀ (hrj j)).mp this
  · intro j hj
    have : ‖c' j‖ < S / ρ ^ j := by
      rw [hc' j]
      apply norm_sum_lt_of_forall_lt _ _ _ (div_pos hS (hrj j))
      intro i _
      by_cases hij : j ≤ i
      · rw [lt_div_iff₀ (hrj j)]
        exact (key j i hij).trans_lt (hSt i (lt_of_lt_of_le hj hij))
      · rw [hM0 j i (not_le.mp hij), zero_mul, norm_zero]
        exact div_pos hS (hrj j)
    exact (lt_div_iff₀ (hrj j)).mp this
  · have hbN : b < N := by
      by_contra hcon
      have h0 := hcN b (not_lt.mp hcon)
      have : S = 0 := by rw [← hAt]; simp [h0]
      exact hS.ne' this
    have hcb : 0 < ‖c b‖ := by
      have : 0 < ‖c b‖ * ρ ^ b := by rw [hAt]; exact hS
      exact pos_of_mul_pos_left this (hrj b).le
    have hMb : ‖M b b‖ = 1 := norm_eq_one_of_sub_one_lt (hMd b)
    have hfb : ‖M b b * c b‖ = ‖c b‖ := by rw [norm_mul, hMb, one_mul]
    have hdom : ‖∑ i ∈ Finset.range N, M b i * c i‖ = ‖M b b * c b‖ := by
      apply norm_sum_eq_of_dominant _ _ b (Finset.mem_range.mpr hbN)
      intro i hi hib
      rw [hfb]
      by_cases hlt : i < b
      · rw [hM0 b i hlt, zero_mul, norm_zero]; exact hcb
      · have hbi : b < i := lt_of_le_of_ne (not_lt.mp hlt) (Ne.symm hib)
        have h1 := (key b i hbi.le).trans_lt (hSt i hbi)
        have h2 : ‖c b‖ * ρ ^ b = S := hAt
        rw [← h2] at h1
        exact lt_of_mul_lt_mul_right h1 (hrj b).le
    show ‖c' b‖ * ρ ^ b = S
    rw [hc' b, hdom, hfb]
    exact hAt

theorem mul_clauses {ρ S T : ℝ} {b c : ℕ} {F G : E[X]} (hρ : 0 < ρ) (hS : 0 < S) (hT : 0 < T)
    (hF : Bd ρ S F.coeff) (hFt : St ρ S b F.coeff) (hFa : At ρ S b F.coeff)
    (hG : Bd ρ T G.coeff) (hGt : St ρ T c G.coeff) (hGa : At ρ T c G.coeff) :
    Bd ρ (S * T) (F * G).coeff ∧ St ρ (S * T) (b + c) (F * G).coeff ∧
      At ρ (S * T) (b + c) (F * G).coeff := by
  have hrj : ∀ j, 0 < ρ ^ j := fun j => pow_pos hρ j
  have term : ∀ n (x : ℕ × ℕ), x ∈ Finset.HasAntidiagonal.antidiagonal n →
      ‖F.coeff x.1 * G.coeff x.2‖ * ρ ^ n = (‖F.coeff x.1‖ * ρ ^ x.1) * (‖G.coeff x.2‖ * ρ ^ x.2) := by
    intro n x hx
    rw [← Finset.HasAntidiagonal.mem_antidiagonal.mp hx, pow_add, norm_mul]; ring
  refine ⟨?_, ?_, ?_⟩
  · intro n
    have : ‖(F * G).coeff n‖ ≤ S * T / ρ ^ n := by
      rw [coeff_mul]
      apply IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (div_nonneg (mul_pos hS hT).le (hrj n).le)
      intro x hx
      rw [le_div_iff₀ (hrj n), term n x hx]
      exact mul_le_mul (hF _) (hG _) (by positivity) hS.le
    exact (le_div_iff₀ (hrj n)).mp this
  · intro n hn
    have : ‖(F * G).coeff n‖ < S * T / ρ ^ n := by
      rw [coeff_mul]
      apply norm_sum_lt_of_forall_lt _ _ _ (div_pos (mul_pos hS hT) (hrj n))
      intro x hx
      rw [lt_div_iff₀ (hrj n), term n x hx]
      have hx' := Finset.HasAntidiagonal.mem_antidiagonal.mp hx
      by_cases h1 : b < x.1
      · calc (‖F.coeff x.1‖ * ρ ^ x.1) * (‖G.coeff x.2‖ * ρ ^ x.2)
            ≤ (‖F.coeff x.1‖ * ρ ^ x.1) * T :=
              mul_le_mul_of_nonneg_left (hG _) (by positivity)
          _ < S * T := mul_lt_mul_of_pos_right (hFt _ h1) hT
      · have h2 : c < x.2 := by omega
        calc (‖F.coeff x.1‖ * ρ ^ x.1) * (‖G.coeff x.2‖ * ρ ^ x.2)
            ≤ S * (‖G.coeff x.2‖ * ρ ^ x.2) :=
              mul_le_mul_of_nonneg_right (hF _) (by positivity)
          _ < S * T := mul_lt_mul_of_pos_left (hGt _ h2) hS
    exact (lt_div_iff₀ (hrj n)).mp this
  · have hmem : (b, c) ∈ Finset.HasAntidiagonal.antidiagonal (b + c) := Finset.HasAntidiagonal.mem_antidiagonal.mpr rfl
    have hfb : ‖F.coeff b * G.coeff c‖ * ρ ^ (b + c) = S * T := by
      rw [term (b + c) (b, c) hmem]; exact by simp only; rw [hFa, hGa]
    have hpos : 0 < ‖F.coeff b * G.coeff c‖ := by
      have : 0 < ‖F.coeff b * G.coeff c‖ * ρ ^ (b + c) := by rw [hfb]; exact mul_pos hS hT
      exact pos_of_mul_pos_left this (hrj _).le
    have hdom : ‖∑ x ∈ Finset.HasAntidiagonal.antidiagonal (b + c), F.coeff x.1 * G.coeff x.2‖
        = ‖F.coeff b * G.coeff c‖ := by
      apply norm_sum_eq_of_dominant _ (fun x : ℕ × ℕ => F.coeff x.1 * G.coeff x.2) (b, c) hmem
      intro x hx hne
      have hx' := Finset.HasAntidiagonal.mem_antidiagonal.mp hx
      have hlt : ‖F.coeff x.1 * G.coeff x.2‖ * ρ ^ (b + c) < S * T := by
        rw [term (b + c) x hx]
        by_cases h1 : b < x.1
        · calc (‖F.coeff x.1‖ * ρ ^ x.1) * (‖G.coeff x.2‖ * ρ ^ x.2)
              ≤ (‖F.coeff x.1‖ * ρ ^ x.1) * T :=
                mul_le_mul_of_nonneg_left (hG _) (by positivity)
            _ < S * T := mul_lt_mul_of_pos_right (hFt _ h1) hT
        · have h2 : c < x.2 := by
            by_contra h3
            apply hne
            have : x.1 = b := by omega
            have : x.2 = c := by omega
            exact Prod.ext (by assumption) (by assumption)
          calc (‖F.coeff x.1‖ * ρ ^ x.1) * (‖G.coeff x.2‖ * ρ ^ x.2)
              ≤ S * (‖G.coeff x.2‖ * ρ ^ x.2) :=
                mul_le_mul_of_nonneg_right (hF _) (by positivity)
            _ < S * T := mul_lt_mul_of_pos_left (hGt _ h2) hS
      rw [← hfb] at hlt
      exact lt_of_mul_lt_mul_right hlt (hrj _).le
    show ‖(F * G).coeff (b + c)‖ * ρ ^ (b + c) = S * T
    rw [coeff_mul, hdom]; exact hfb

end Iso

section Factors

variable {E : Type} [NormedField E] [IsUltrametricDist E]

omit [IsUltrametricDist E] in
theorem one_clauses {ρ : ℝ} :
    Bd ρ 1 (1 : E[X]).coeff ∧ St ρ 1 0 (1 : E[X]).coeff ∧ At ρ 1 0 (1 : E[X]).coeff := by
  refine ⟨?_, ?_, ?_⟩
  · intro i
    rcases Nat.eq_zero_or_pos i with rfl | hi
    · simp
    · simp [coeff_one, hi.ne']
  · intro i hi
    simp [coeff_one, hi.ne']
  · simp [At]

theorem linear_clauses {ρ : ℝ} (hρ : 0 < ρ) (δ : E) :
    Bd ρ (max ‖δ‖ ρ) (X + C δ : E[X]).coeff ∧
    St ρ (max ‖δ‖ ρ) (if ‖δ‖ ≤ ρ then 1 else 0) (X + C δ : E[X]).coeff ∧
    At ρ (max ‖δ‖ ρ) (if ‖δ‖ ≤ ρ then 1 else 0) (X + C δ : E[X]).coeff := by
  have hc : ∀ i, (X + C δ : E[X]).coeff i =
      if i = 0 then δ else if i = 1 then 1 else 0 := by
    intro i
    rcases i with _ | _ | i <;> simp [coeff_X, coeff_C]
  have hmax : 0 < max ‖δ‖ ρ := lt_max_of_lt_right hρ
  refine ⟨?_, ?_, ?_⟩
  · intro i
    rw [hc]
    rcases i with _ | _ | i
    · simp
    · simp
    · simp [hmax.le]
  · intro i hi
    rw [hc]
    by_cases h : ‖δ‖ ≤ ρ
    · have hb : (if ‖δ‖ ≤ ρ then 1 else 0) = 1 := by simp [h]
      rw [hb] at hi
      have : i ≠ 0 := by omega
      have : i ≠ 1 := by omega
      simp [*]
    · have hb : (if ‖δ‖ ≤ ρ then 1 else 0) = 0 := by simp [h]
      rw [hb] at hi
      replace h := not_le.mp h
      rcases i with _ | _ | i
      · omega
      · simp [max_eq_left h.le, h]
      · simp [hmax]
  · rw [At, hc]
    by_cases h : ‖δ‖ ≤ ρ
    · simp [h, max_eq_right h]
    · simp [h, max_eq_left (not_le.mp h).le]

theorem taylor_X_sub_C (α r : E) : taylor α (X - C r : E[X]) = X + C (α - r) := by
  rw [map_sub, taylor_X, taylor_C, C_sub]; ring

theorem taylor_prod_clauses {ρ : ℝ} (hρ : 0 < ρ) {ι : Type*} (s : Finset ι) (r : ι → E)
    (α : E) :
    Bd ρ (∏ a ∈ s, max ‖α - r a‖ ρ) (taylor α (∏ a ∈ s, (X - C (r a)))).coeff ∧
    St ρ (∏ a ∈ s, max ‖α - r a‖ ρ) (∑ a ∈ s, if ‖α - r a‖ ≤ ρ then 1 else 0)
      (taylor α (∏ a ∈ s, (X - C (r a)))).coeff ∧
    At ρ (∏ a ∈ s, max ‖α - r a‖ ρ) (∑ a ∈ s, if ‖α - r a‖ ≤ ρ then 1 else 0)
      (taylor α (∏ a ∈ s, (X - C (r a)))).coeff := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    simpa using one_clauses (E := E) (ρ := ρ)
  | insert a s ha ih =>
    rw [Finset.prod_insert ha, Finset.prod_insert ha, Finset.sum_insert ha, taylor_mul,
      taylor_X_sub_C]
    have hS : 0 < ∏ a ∈ s, max ‖α - r a‖ ρ :=
      Finset.prod_pos (fun a _ => lt_max_of_lt_right hρ)
    have hT : 0 < max ‖α - r a‖ ρ := lt_max_of_lt_right hρ
    obtain ⟨l1, l2, l3⟩ := linear_clauses hρ (α - r a)
    obtain ⟨i1, i2, i3⟩ := ih
    exact mul_clauses hρ hT hS l1 l2 l3 i1 i2 i3

end Factors

/-- The triangular number `k (k + 1) / 2`. -/
def tri (k : ℕ) : ℕ := k * (k + 1) / 2

theorem tri_cast (k : ℕ) : ((tri k : ℕ) : ℚ) = (1 / 2) * (k : ℚ) * ((k : ℚ) + 1) := by
  have h2 : 2 ∣ k * (k + 1) := even_iff_two_dvd.mp (Nat.even_mul_succ_self k)
  unfold tri
  rw [Nat.cast_div h2 (by norm_num)]
  push_cast
  ring

theorem fwd_zero (r e j : ℕ) (he : 2 * r < e) :
    ∑ y ∈ Finset.range (e + 1),
      ((-1 : ℤ) ^ (e - y) * (e.choose y : ℤ)) * ((tri (j + y)).choose r : ℤ) = 0 := by
  set Q : ℚ[X] := C (1 / (r.factorial : ℚ)) *
    (descPochhammer ℚ r).comp (C (1 / 2) * X * (X + 1)) with hQ
  have hdeg : Q.natDegree < e := by
    refine lt_of_le_of_lt ?_ he
    refine (natDegree_C_mul_le _ _).trans ?_
    refine (natDegree_comp_le).trans ?_
    rw [descPochhammer_natDegree]
    have : (C (1 / 2 : ℚ) * X * (X + 1)).natDegree ≤ 2 := by
      refine (natDegree_mul_le).trans ?_
      have h1 : (C (1 / 2 : ℚ) * X).natDegree ≤ 1 := by
        refine (natDegree_mul_le).trans ?_
        simp
      have h2 : (X + 1 : ℚ[X]).natDegree ≤ 1 := by
        refine (natDegree_add_le _ _).trans ?_
        simp
      omega
    calc r * (C (1 / 2 : ℚ) * X * (X + 1)).natDegree ≤ r * 2 := Nat.mul_le_mul_left r this
      _ = 2 * r := by ring
  have hz := congrFun (Polynomial.fwdDiff_iter_eq_zero_of_degree_lt hdeg) (j : ℚ)
  rw [fwdDiff_iter_eq_sum_shift] at hz
  have hev : ∀ k : ℕ, Q.eval (k : ℚ) = ((tri k).choose r : ℚ) := by
    intro k
    have h1 : eval (k : ℚ) (C (1 / 2 : ℚ) * X * (X + 1)) = ((tri k : ℕ) : ℚ) := by
      rw [tri_cast]; simp
    rw [hQ, eval_mul, eval_C, eval_comp, h1, descPochhammer_eval_eq_descFactorial,
      Nat.descFactorial_eq_factorial_mul_choose]
    have : (r.factorial : ℚ) ≠ 0 := by positivity
    push_cast
    field_simp
  have h3 : ((∑ y ∈ Finset.range (e + 1),
      ((-1 : ℤ) ^ (e - y) * (e.choose y : ℤ)) * ((tri (j + y)).choose r : ℤ) : ℤ) : ℚ) = 0 := by
    rw [Pi.zero_apply] at hz
    push_cast
    rw [← hz]
    refine Finset.sum_congr rfl (fun y _ => ?_)
    rw [zsmul_eq_mul, nsmul_eq_mul, mul_one, ← Nat.cast_add, hev]
    push_cast; ring
  exact_mod_cast h3

section TuIso

variable {E : Type} [NormedField E] [IsUltrametricDist E]

theorem tri_mono {a b : ℕ} (h : a ≤ b) : tri a ≤ tri b :=
  Nat.div_le_div_right (Nat.mul_le_mul h (by omega))

/-- The `e`-th forward difference `Δ^e (u^(k(k+1)/2))` at `j`. -/
noncomputable def Dd (u : E) (e j : ℕ) : E :=
  ∑ y ∈ Finset.range (e + 1),
    (((-1 : ℤ) ^ (e - y) * (e.choose y : ℤ) : ℤ) : E) * u ^ tri (j + y)

theorem pow_expand (b : E) {N R : ℕ} (h : N ≤ R) :
    (b + 1) ^ N = ∑ r ∈ Finset.range (R + 1), b ^ r * (N.choose r : E) := by
  rw [add_pow]
  simp only [one_pow, mul_one]
  apply Finset.sum_subset
  · intro r hr; simp at hr ⊢; omega
  · intro r hr hr'
    simp at hr hr'
    rw [Nat.choose_eq_zero_of_lt (by omega)]; simp

theorem Dd_bound {ρ : ℝ} (hρ : 0 < ρ) (hρ1 : ρ ≤ 1) {u : E} (hu : ‖u - 1‖ ≤ ρ ^ 2) (e j : ℕ) :
    ‖Dd u e j‖ ≤ ρ ^ e := by
  set b : E := u - 1 with hb
  have hub : u = b + 1 := by rw [hb]; ring
  set R := tri (j + e) with hR
  have h1 : Dd u e j = ∑ r ∈ Finset.range (R + 1), b ^ r *
      (((∑ y ∈ Finset.range (e + 1),
        ((-1 : ℤ) ^ (e - y) * (e.choose y : ℤ)) * ((tri (j + y)).choose r : ℤ) : ℤ)) : E) := by
    unfold Dd
    have : ∀ y ∈ Finset.range (e + 1),
        (((-1 : ℤ) ^ (e - y) * (e.choose y : ℤ) : ℤ) : E) * u ^ tri (j + y) =
        ∑ r ∈ Finset.range (R + 1), b ^ r *
          ((((-1 : ℤ) ^ (e - y) * (e.choose y : ℤ)) * ((tri (j + y)).choose r : ℤ) : ℤ) : E) := by
      intro y hy
      have hy' : y ≤ e := by simpa [Nat.lt_succ_iff] using hy
      rw [hub, pow_expand b (tri_mono (Nat.add_le_add_left hy' j)), Finset.mul_sum]
      refine Finset.sum_congr rfl (fun r _ => ?_)
      push_cast; ring
    rw [Finset.sum_congr rfl this, Finset.sum_comm]
    refine Finset.sum_congr rfl (fun r _ => ?_)
    push_cast
    rw [Finset.mul_sum]
  rw [h1]
  apply IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (pow_pos hρ e).le
  intro r _
  by_cases hr : 2 * r < e
  · rw [fwd_zero r e j hr]; simp [(pow_pos hρ e).le]
  · rw [norm_mul, norm_pow]
    have hz : ‖(((∑ y ∈ Finset.range (e + 1),
        ((-1 : ℤ) ^ (e - y) * (e.choose y : ℤ)) * ((tri (j + y)).choose r : ℤ) : ℤ)) : E)‖ ≤ 1 :=
      IsUltrametricDist.norm_intCast_le_one E _
    have hbr : ‖b‖ ^ r ≤ ρ ^ e := by
      calc ‖b‖ ^ r ≤ (ρ ^ 2) ^ r := pow_le_pow_left₀ (norm_nonneg _) hu r
        _ = ρ ^ (2 * r) := by rw [← pow_mul]
        _ ≤ ρ ^ e := pow_le_pow_of_le_one hρ.le hρ1 (by omega)
    calc ‖b‖ ^ r * _ ≤ ‖b‖ ^ r * 1 := by gcongr
      _ ≤ ρ ^ e := by simpa using hbr

end TuIso

section Tmul

variable {E : Type} [Field E]

/-- Coefficientwise multiplication by a sequence. -/
noncomputable def Tmul (d : ℕ → E) (F : E[X]) : E[X] :=
  ∑ i ∈ Finset.range (F.natDegree + 1), monomial i (d i * F.coeff i)

theorem coeff_Tmul (d : ℕ → E) (F : E[X]) (n : ℕ) : (Tmul d F).coeff n = d n * F.coeff n := by
  unfold Tmul
  rw [finsetSum_coeff]
  simp only [coeff_monomial]
  rw [Finset.sum_ite_eq']
  by_cases h : n ∈ Finset.range (F.natDegree + 1)
  · simp [h]
  · have : F.coeff n = 0 := by
      apply coeff_eq_zero_of_natDegree_lt
      simpa using h
    simp [h, this]

/-- `Tmul d` as a linear map. -/
noncomputable def TmulL (d : ℕ → E) : E[X] →ₗ[E] E[X] where
  toFun := Tmul d
  map_add' F G := by ext n; simp [coeff_Tmul, mul_add]
  map_smul' c F := by ext n; simp [coeff_Tmul]; ring

theorem TmulL_apply (d : ℕ → E) (F : E[X]) : TmulL d F = Tmul d F := rfl

theorem Tmul_Tmul (d e : ℕ → E) (F : E[X]) : Tmul d (Tmul e F) = Tmul (fun i => d i * e i) F := by
  ext n; simp [coeff_Tmul, mul_assoc]

theorem Tmul_one (F : E[X]) : Tmul (fun _ => 1) F = F := by
  ext n; simp [coeff_Tmul]

theorem Tq_eq_Tmul (q : E) (f : E[X]) : Tq q f = Tmul (fun i => q ^ tri i) f := by
  ext n
  rw [coeff_Tmul]
  unfold Tq
  rw [finsetSum_coeff]
  simp only [coeff_monomial]
  rw [Finset.sum_ite_eq']
  by_cases h : n ∈ f.support
  · simp [h, tri, mul_comm]
  · have : f.coeff n = 0 := by simpa using h
    simp [h, this]

/-- The matrix of `Tmul d` in the Taylor basis at `β`. -/
noncomputable def Mx (d : ℕ → E) (β : E) (j i : ℕ) : E :=
  (taylor β (Tmul d ((X - C β) ^ i))).coeff j

theorem Mx_sum (d : ℕ → E) (β : E) (F : E[X]) (j : ℕ) :
    (taylor β (Tmul d F)).coeff j =
      ∑ i ∈ Finset.range (F.natDegree + 1), Mx d β j i * (taylor β F).coeff i := by
  have hF : F = ∑ i ∈ Finset.range (F.natDegree + 1),
      (taylor β F).coeff i • (X - C β) ^ i := by
    have h1 := sum_taylor_eq F β
    rw [Polynomial.sum_over_range _ (by simp), natDegree_taylor] at h1
    exact h1.symm.trans (by simp [smul_eq_C_mul])
  have e1 : Tmul d F = ∑ i ∈ Finset.range (F.natDegree + 1),
      (taylor β F).coeff i • Tmul d ((X - C β) ^ i) := by
    conv_lhs => rw [hF]
    exact map_sum (TmulL d) _ _ |>.trans (by simp [map_smul, TmulL_apply])
  rw [e1]
  simp only [map_sum, map_smul, finsetSum_coeff, coeff_smul, smul_eq_mul, Mx]
  exact Finset.sum_congr rfl (fun i _ => mul_comm _ _)

end Tmul

section Tu

variable {E : Type} [NormedField E] [IsUltrametricDist E]

theorem Mx_formula (d : ℕ → E) (β : E) (j i : ℕ) :
    Mx d β j i = ∑ k ∈ Finset.range (i + 1),
      d k * (β ^ (k - j) * (k.choose j : E)) * ((-β) ^ (i - k) * (i.choose k : E)) := by
  unfold Mx Tmul
  have hdeg : ((X - C β : E[X]) ^ i).natDegree = i := by
    rw [natDegree_pow, natDegree_X_sub_C, mul_one]
  rw [hdeg, map_sum, finsetSum_coeff]
  refine Finset.sum_congr rfl (fun k _ => ?_)
  rw [taylor_monomial, coeff_C_mul, coeff_X_add_C_pow]
  have : ((X - C β : E[X]) ^ i).coeff k = (-β) ^ (i - k) * (i.choose k : E) := by
    rw [sub_eq_add_neg, ← C_neg, coeff_X_add_C_pow]
  rw [this]
  ring

theorem Mx_eq_zero (d : ℕ → E) (β : E) {j i : ℕ} (h : i < j) : Mx d β j i = 0 := by
  rw [Mx_formula]
  apply Finset.sum_eq_zero
  intro k hk
  have : k < j := lt_of_lt_of_le (Finset.mem_range.mp hk) h
  rw [Nat.choose_eq_zero_of_lt this]
  simp

theorem Mx_eq (u β : E) {j i : ℕ} (h : j ≤ i) :
    Mx (fun k => u ^ tri k) β j i = (i.choose j : E) * β ^ (i - j) * Dd u (i - j) j := by
  rw [Mx_formula]
  have hsub : ∑ k ∈ Finset.range (i + 1),
      u ^ tri k * (β ^ (k - j) * (k.choose j : E)) * ((-β) ^ (i - k) * (i.choose k : E)) =
      ∑ k ∈ Finset.Ico j (i + 1),
      u ^ tri k * (β ^ (k - j) * (k.choose j : E)) * ((-β) ^ (i - k) * (i.choose k : E)) := by
    symm
    apply Finset.sum_subset
    · intro k hk
      simp only [Finset.mem_Ico] at hk
      simp only [Finset.mem_range]; omega
    · intro k hk hk'
      have : k < j := by
        simp only [Finset.mem_Ico, Finset.mem_range] at hk hk'
        omega
      rw [Nat.choose_eq_zero_of_lt this]
      simp
  rw [hsub, Finset.sum_Ico_eq_sum_range]
  have hlen : i + 1 - j = (i - j) + 1 := by omega
  rw [hlen]
  unfold Dd
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun y hy => ?_)
  have hy' : y ≤ i - j := by simpa [Nat.lt_succ_iff] using hy
  have hcm : (i.choose (j + y) : E) * ((j + y).choose j : E) =
      (i.choose j : E) * ((i - j).choose y : E) := by
    have := Nat.choose_mul (n := i) (k := j + y) (s := j) (by omega)
    have h2 : (i.choose (j + y) * (j + y).choose j : ℕ) =
        i.choose j * (i - j).choose (j + y - j) := this
    rw [Nat.add_sub_cancel_left] at h2
    rw [← Nat.cast_mul, ← Nat.cast_mul, h2]
  have hpow : (-β) ^ (i - (j + y)) * β ^ y = (-1) ^ (i - j - y) * β ^ (i - j) := by
    have : i - (j + y) = i - j - y := by omega
    rw [this, neg_pow]
    have h3 : β ^ (i - j) = β ^ (i - j - y) * β ^ y := by
      rw [← pow_add]; congr 1; omega
    rw [h3]; ring
  rw [Nat.add_sub_cancel_left]
  push_cast
  calc u ^ tri (j + y) * (β ^ y * ((j + y).choose j : E)) *
        ((-β) ^ (i - (j + y)) * (i.choose (j + y) : E))
      = u ^ tri (j + y) * ((-β) ^ (i - (j + y)) * β ^ y) *
        ((i.choose (j + y) : E) * ((j + y).choose j : E)) := by ring
    _ = _ := by rw [hpow, hcm]; ring

theorem norm_pow_sub_one_le {u : E} (hu : ‖u‖ ≤ 1) (N : ℕ) : ‖u ^ N - 1‖ ≤ ‖u - 1‖ := by
  rw [← geom_sum_mul, norm_mul]
  have : ‖∑ i ∈ Finset.range N, u ^ i‖ ≤ 1 := by
    apply IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg zero_le_one
    intro i _
    rw [norm_pow]; exact pow_le_one₀ (norm_nonneg _) hu
  calc ‖∑ i ∈ Finset.range N, u ^ i‖ * ‖u - 1‖ ≤ 1 * ‖u - 1‖ := by gcongr
    _ = ‖u - 1‖ := one_mul _

theorem Tu_iso {ρ S : ℝ} {b : ℕ} (hρ : 0 < ρ) (hρ1 : ρ < 1) (hS : 0 < S) {u β : E}
    (hu : ‖u - 1‖ ≤ ρ ^ 2) (hβ : ‖β‖ ≤ 1) (F : E[X])
    (hBd : Bd ρ S (taylor β F).coeff) (hSt : St ρ S b (taylor β F).coeff)
    (hAt : At ρ S b (taylor β F).coeff) :
    Bd ρ S (taylor β (Tmul (fun k => u ^ tri k) F)).coeff ∧
    St ρ S b (taylor β (Tmul (fun k => u ^ tri k) F)).coeff ∧
    At ρ S b (taylor β (Tmul (fun k => u ^ tri k) F)).coeff := by
  have hρ2 : ρ ^ 2 < 1 := by nlinarith
  have hu1 : ‖u - 1‖ < 1 := lt_of_le_of_lt hu hρ2
  have hu0 : ‖u‖ ≤ 1 := by rw [norm_eq_one_of_sub_one_lt hu1]
  refine iso_of_matrix (N := F.natDegree + 1) (M := Mx (fun k => u ^ tri k) β) hρ hS ?_ ?_ ?_ ?_
    (fun j => Mx_sum _ β F j) hBd hSt hAt
  · intro i hi
    apply coeff_eq_zero_of_natDegree_lt
    rw [natDegree_taylor]; omega
  · intro j i hij
    exact Mx_eq_zero _ β hij
  · intro j
    rw [Mx_eq u β le_rfl]
    have : Dd u 0 j = u ^ tri j := by simp [Dd]
    simp only [Nat.choose_self, Nat.cast_one, Nat.sub_self, pow_zero, mul_one, one_mul]
    rw [this]
    exact lt_of_le_of_lt ((norm_pow_sub_one_le hu0 _).trans hu) hρ2
  · intro j i hij
    rw [Mx_eq u β hij, norm_mul, norm_mul]
    have h1 : ‖(i.choose j : E)‖ ≤ 1 := IsUltrametricDist.norm_natCast_le_one E _
    have h2 : ‖β ^ (i - j)‖ ≤ 1 := by rw [norm_pow]; exact pow_le_one₀ (norm_nonneg _) hβ
    have h3 := Dd_bound hρ hρ1.le hu (i - j) j
    calc ‖(i.choose j : E)‖ * ‖β ^ (i - j)‖ * ‖Dd u (i - j) j‖ ≤ 1 * 1 * ρ ^ (i - j) := by
          gcongr
      _ = ρ ^ (i - j) := by ring

end Tu

section Fourier

variable {E : Type} [Field E]

theorem sum_pow_zero {L : ℕ} {ω : E} (hω : IsPrimitiveRoot ω L) {m : ℕ} (hm : ¬ L ∣ m) :
    ∑ s ∈ Finset.range L, (ω ^ m) ^ s = 0 := by
  have hne : ω ^ m ≠ 1 := fun h => hm ((hω.pow_eq_one_iff_dvd m).mp h)
  rw [geom_sum_eq hne]
  have : (ω ^ m) ^ L = 1 := by rw [← pow_mul, mul_comm, pow_mul, hω.pow_eq_one, one_pow]
  rw [this]; simp

/-- The Fourier coefficients of a quasi-periodic sequence. -/
noncomputable def fcoef (L : ℕ) (ω ν0 κ : E) (d : ℕ → E) (s : ℕ) : E :=
  (1 / (L : E)) * ∑ r ∈ Finset.range L, d r * κ⁻¹ * (ν0 * ω ^ s) ^ (L - r)

theorem fourier_base {L : ℕ} (hL : 0 < L) (hLE : (L : E) ≠ 0) {ω ν0 κ : E}
    (hω : IsPrimitiveRoot ω L) (hκ : κ ≠ 0) (hν : ν0 ^ L = κ) (d : ℕ → E) {r' : ℕ}
    (hr' : r' < L) :
    d r' = ∑ s ∈ Finset.range L, fcoef L ω ν0 κ d s * (ν0 * ω ^ s) ^ r' := by
  unfold fcoef
  have h1 : ∀ s ∈ Finset.range L, (1 / (L : E)) * (∑ r ∈ Finset.range L,
      d r * κ⁻¹ * (ν0 * ω ^ s) ^ (L - r)) * (ν0 * ω ^ s) ^ r' =
      (1 / (L : E)) * ∑ r ∈ Finset.range L, d r * κ⁻¹ * (ν0 * ω ^ s) ^ (L - r + r') := by
    intro s _
    rw [mul_assoc, Finset.sum_mul]
    congr 1
    refine Finset.sum_congr rfl (fun r _ => ?_)
    rw [pow_add]; ring
  rw [Finset.sum_congr rfl h1, ← Finset.mul_sum, Finset.sum_comm]
  have h2 : ∀ r ∈ Finset.range L, r ≠ r' →
      ∑ s ∈ Finset.range L, d r * κ⁻¹ * (ν0 * ω ^ s) ^ (L - r + r') = 0 := by
    intro r hr hne
    have hr2 : r < L := Finset.mem_range.mp hr
    have hnd : ¬ L ∣ (L - r + r') := by
      rintro ⟨c, hc⟩
      have : c < 2 := by
        by_contra hcon
        have h2c : 2 ≤ c := not_lt.mp hcon
        have := Nat.mul_le_mul_left L h2c
        omega
      interval_cases c <;> omega
    rw [← Finset.mul_sum]
    have : ∑ s ∈ Finset.range L, (ν0 * ω ^ s) ^ (L - r + r') =
        ν0 ^ (L - r + r') * ∑ s ∈ Finset.range L, (ω ^ (L - r + r')) ^ s := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun s _ => ?_)
      rw [mul_pow, ← pow_mul, ← pow_mul, mul_comm s]
    rw [this, sum_pow_zero hω hnd]; simp
  rw [Finset.sum_eq_single r' h2 (fun h => absurd (Finset.mem_range.mpr hr') h)]
  have h3 : ∀ s ∈ Finset.range L, (ν0 * ω ^ s) ^ (L - r' + r') = κ := by
    intro s _
    rw [Nat.sub_add_cancel hr'.le, mul_pow, ← hν, ← pow_mul, mul_comm s, pow_mul, hω.pow_eq_one,
      one_pow, mul_one]
  rw [← Finset.mul_sum, Finset.sum_congr rfl h3, Finset.sum_const, Finset.card_range,
    nsmul_eq_mul]
  field_simp

end Fourier

section Fourier2

variable {E : Type} [Field E]

theorem fourier_expand {L : ℕ} (hL : 0 < L) (hLE : (L : E) ≠ 0) {ω ν0 κ : E}
    (hω : IsPrimitiveRoot ω L) (hκ : κ ≠ 0) (hν : ν0 ^ L = κ) (d : ℕ → E)
    (hd : ∀ n, d (n + L) = κ * d n) (n : ℕ) :
    d n = ∑ s ∈ Finset.range L, fcoef L ω ν0 κ d s * (ν0 * ω ^ s) ^ n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases hn : n < L
    · exact fourier_base hL hLE hω hκ hν d hn
    · obtain ⟨m, rfl⟩ : ∃ m, n = m + L := ⟨n - L, by omega⟩
      rw [hd m, ih m (by omega), Finset.mul_sum]
      refine Finset.sum_congr rfl (fun s _ => ?_)
      have : (ν0 * ω ^ s) ^ L = κ := by
        rw [mul_pow, hν, ← pow_mul, mul_comm s, pow_mul, hω.pow_eq_one, one_pow, mul_one]
      rw [pow_add, this]; ring

theorem Tmul_fourier {L : ℕ} (hL : 0 < L) (hLE : (L : E) ≠ 0) {ω ν0 κ : E}
    (hω : IsPrimitiveRoot ω L) (hκ : κ ≠ 0) (hν : ν0 ^ L = κ) (d : ℕ → E)
    (hd : ∀ n, d (n + L) = κ * d n) (F : E[X]) :
    Tmul d F = ∑ s ∈ Finset.range L,
      C (fcoef L ω ν0 κ d s) * F.comp (C (ν0 * ω ^ s) * X) := by
  ext n
  rw [coeff_Tmul, finsetSum_coeff]
  simp only [coeff_C_mul, comp_C_mul_X_coeff]
  conv_lhs => rw [fourier_expand hL hLE hω hκ hν d hd n]
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl (fun s _ => ?_)
  ring

theorem taylor_comp_C_mul_X (β ν : E) (F : E[X]) (j : ℕ) :
    (taylor β (F.comp (C ν * X))).coeff j = ν ^ j * (taylor (ν * β) F).coeff j := by
  rw [taylor_apply, comp_assoc]
  have : (C ν * X : E[X]).comp (X + C β) = (X + C (ν * β)).comp (C ν * X) := by
    simp [mul_add]
  rw [this, ← comp_assoc, ← taylor_apply, comp_C_mul_X_coeff, mul_comm]

theorem taylor_Tmul_fourier {L : ℕ} (hL : 0 < L) (hLE : (L : E) ≠ 0) {ω ν0 κ : E}
    (hω : IsPrimitiveRoot ω L) (hκ : κ ≠ 0) (hν : ν0 ^ L = κ) (d : ℕ → E)
    (hd : ∀ n, d (n + L) = κ * d n) (F : E[X]) (β : E) (j : ℕ) :
    (taylor β (Tmul d F)).coeff j = ∑ s ∈ Finset.range L,
      fcoef L ω ν0 κ d s * ((ν0 * ω ^ s) ^ j * (taylor ((ν0 * ω ^ s) * β) F).coeff j) := by
  rw [Tmul_fourier hL hLE hω hκ hν d hd F, map_sum, finsetSum_coeff]
  refine Finset.sum_congr rfl (fun s _ => ?_)
  rw [← smul_eq_C_mul, map_smul, coeff_smul, taylor_comp_C_mul_X, smul_eq_mul]

end Fourier2

section FourierNorm

variable {E : Type} [NormedField E] [IsUltrametricDist E]

theorem norm_fcoef_le {L : ℕ} {ω ν0 κ : E} (hLE : ‖(L : E)‖ = 1) (hω : ‖ω‖ = 1)
    (hν0 : ‖ν0‖ = 1) (hκ : ‖κ‖ = 1) (d : ℕ → E) (hd : ∀ n, ‖d n‖ ≤ 1) (s : ℕ) :
    ‖fcoef L ω ν0 κ d s‖ ≤ 1 := by
  unfold fcoef
  rw [norm_mul, norm_div, norm_one, hLE, div_one, one_mul]
  apply IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg zero_le_one
  intro r _
  rw [norm_mul, norm_mul, norm_inv, hκ, norm_pow, norm_mul, norm_pow, hω, hν0]
  simpa using hd r

theorem taylor_Tmul_fourier_bound {L : ℕ} (hL : 0 < L) (hLE : ‖(L : E)‖ = 1) {ω ν0 κ : E}
    (hω : IsPrimitiveRoot ω L) (hωn : ‖ω‖ = 1) (hν0 : ‖ν0‖ = 1) (hκ : ‖κ‖ = 1) (hν : ν0 ^ L = κ)
    (d : ℕ → E) (hd : ∀ n, d (n + L) = κ * d n) (hdn : ∀ n, ‖d n‖ ≤ 1) (F : E[X]) (β : E)
    (j : ℕ) {M : ℝ} (hM : 0 ≤ M)
    (h : ∀ s < L, ‖(taylor ((ν0 * ω ^ s) * β) F).coeff j‖ ≤ M) :
    ‖(taylor β (Tmul d F)).coeff j‖ ≤ M := by
  have hLne : (L : E) ≠ 0 := by
    intro h0; rw [h0, norm_zero] at hLE; exact zero_ne_one hLE
  have hκne : κ ≠ 0 := by
    intro h0; rw [h0, norm_zero] at hκ; exact zero_ne_one hκ
  rw [taylor_Tmul_fourier hL hLne hω hκne hν d hd F β j]
  apply IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg hM
  intro s hs
  rw [norm_mul, norm_mul, norm_pow, norm_mul, norm_pow, hωn, hν0]
  have h1 := norm_fcoef_le hLE hωn hν0 hκ d hdn s
  have h2 := h s (Finset.mem_range.mp hs)
  simp only [one_mul, one_pow]
  calc ‖fcoef L ω ν0 κ d s‖ * ‖(taylor (ν0 * ω ^ s * β) F).coeff j‖ ≤ 1 * M := by gcongr
    _ = M := one_mul M

end FourierNorm

theorem exists_max_idx {L : ℕ} (hL : 0 < L) (f : ℕ → ℝ) :
    ∃ s0, s0 < L ∧ ∀ s, s < L → f s ≤ f s0 := by
  obtain ⟨s0, hs0, h⟩ := Finset.exists_max_image (Finset.range L) f
    ⟨0, Finset.mem_range.mpr hL⟩
  exact ⟨s0, Finset.mem_range.mp hs0, fun s hs => h s (Finset.mem_range.mpr hs)⟩

theorem wt_transfer {L : ℕ} (hL : 0 < L) {ρ S : ℝ} (hρ : 0 < ρ) {b : ℕ}
    {n1 n2 : ℕ → ℕ → ℝ}
    (hfw : ∀ j M, 0 ≤ M → (∀ s, s < L → n1 s j ≤ M) → ∀ s, s < L → n2 s j ≤ M)
    (hbw : ∀ j M, 0 ≤ M → (∀ s, s < L → n2 s j ≤ M) → ∀ s, s < L → n1 s j ≤ M)
    (hn1 : ∀ s j, 0 ≤ n1 s j) (hn2 : ∀ s j, 0 ≤ n2 s j)
    (hB : ∀ s, s < L → ∀ j, n1 s j * ρ ^ j ≤ S)
    (hSt : ∀ s, s < L → ∀ j, b < j → n1 s j * ρ ^ j < S)
    (hA : ∃ s, s < L ∧ n1 s b * ρ ^ b = S) :
    (∀ s, s < L → ∀ j, n2 s j * ρ ^ j ≤ S) ∧
    (∀ s, s < L → ∀ j, b < j → n2 s j * ρ ^ j < S) ∧
    ∃ s, s < L ∧ n2 s b * ρ ^ b = S := by
  have hrj : ∀ j, 0 < ρ ^ j := fun j => pow_pos hρ j
  have hS0 : 0 ≤ S := by
    obtain ⟨s, hs, h⟩ := hA
    rw [← h]; exact mul_nonneg (hn1 s b) (hrj b).le
  have hBd2 : ∀ s, s < L → ∀ j, n2 s j * ρ ^ j ≤ S := by
    intro s hs j
    have := hfw j (S / ρ ^ j) (div_nonneg hS0 (hrj j).le)
      (fun s' hs' => (le_div_iff₀ (hrj j)).mpr (hB s' hs' j)) s hs
    exact (le_div_iff₀ (hrj j)).mp this
  refine ⟨hBd2, ?_, ?_⟩
  · intro s hs j hj
    obtain ⟨s0, hs0, hmax⟩ := exists_max_idx hL (fun s => n1 s j)
    have := hfw j (n1 s0 j) (hn1 s0 j) hmax s hs
    calc n2 s j * ρ ^ j ≤ n1 s0 j * ρ ^ j := by gcongr
      _ < S := hSt s0 hs0 j hj
  · obtain ⟨s1, hs1, hmax⟩ := exists_max_idx hL (fun s => n2 s b)
    refine ⟨s1, hs1, le_antisymm (hBd2 s1 hs1 b) ?_⟩
    obtain ⟨s0, hs0, h0⟩ := hA
    have := hbw b (n2 s1 b) (hn2 s1 b) hmax s0 hs0
    calc S = n1 s0 b * ρ ^ b := h0.symm
      _ ≤ n2 s1 b * ρ ^ b := by gcongr

/-- The three clauses at every center `cs s`, `s < L`. -/
def WtIdx {E : Type} [NormedField E] (ρ S : ℝ) (b L : ℕ) (cs : ℕ → E) (F : E[X]) : Prop :=
  (∀ s, s < L → Bd ρ S (taylor (cs s) F).coeff) ∧
  (∀ s, s < L → St ρ S b (taylor (cs s) F).coeff) ∧
  ∃ s, s < L ∧ At ρ S b (taylor (cs s) F).coeff

theorem tri_add (n L : ℕ) : tri (n + L) = tri n + n * L + tri L := by
  have h1 : 2 ∣ n * (n + 1) := even_iff_two_dvd.mp (Nat.even_mul_succ_self n)
  have h2 : 2 ∣ L * (L + 1) := even_iff_two_dvd.mp (Nat.even_mul_succ_self L)
  obtain ⟨a, ha⟩ := h1
  obtain ⟨c, hc⟩ := h2
  unfold tri
  have : (n + L) * (n + L + 1) = 2 * (a + n * L + c) := by nlinarith
  rw [this, ha, hc]
  omega

section Omega

variable {E : Type} [NormedField E] [IsUltrametricDist E]

theorem pow_mod_of_prim {L : ℕ} {ω : E} (hω : IsPrimitiveRoot ω L) (n : ℕ) :
    ω ^ n = ω ^ (n % L) := by
  conv_lhs => rw [← Nat.mod_add_div n L, pow_add, pow_mul, hω.pow_eq_one, one_pow, mul_one]

theorem omega_tri {L : ℕ} (hL : 0 < L) {ω : E} (hω : IsPrimitiveRoot ω L) :
    ω ^ tri L = (-1 : E) ^ (L + 1) := by
  rcases Nat.even_or_odd L with ⟨k, hk⟩ | ⟨k, hk⟩
  · -- L = k + k even
    have htri : tri L = k * (L + 1) := by
      unfold tri; rw [hk]
      have : (k + k) * (k + k + 1) = 2 * (k * (k + k + 1)) := by ring
      rw [this]; omega
    have hk0 : 0 < k := by omega
    have hsq : (ω ^ k) * (ω ^ k) = 1 := by
      rw [← pow_add, ← hk]; exact hω.pow_eq_one
    have hne : ω ^ k ≠ 1 := by
      intro h
      have := (hω.pow_eq_one_iff_dvd k).mp h
      have := Nat.le_of_dvd hk0 this
      omega
    have hneg : ω ^ k = -1 := by
      rcases mul_self_eq_one_iff.mp hsq with h | h
      · exact absurd h hne
      · exact h
    rw [htri, pow_mul, hneg]
  · -- L odd
    have htri : tri L = L * (k + 1) := by
      unfold tri; rw [hk]
      have : (2 * k + 1) * (2 * k + 1 + 1) = 2 * ((2 * k + 1) * (k + 1)) := by ring
      rw [this]; omega
    rw [htri, pow_mul, hω.pow_eq_one, one_pow]
    have : Even (L + 1) := by rw [hk]; exact ⟨k + 1, by ring⟩
    rw [this.neg_one_pow]

theorem omega_shift {L : ℕ} (hL : 0 < L) {ω : E} (hω : IsPrimitiveRoot ω L) (n : ℕ) :
    ω ^ tri (n + L) = (-1 : E) ^ (L + 1) * ω ^ tri n := by
  rw [tri_add, pow_add, pow_add, mul_comm n L, pow_mul, hω.pow_eq_one, one_pow, mul_one,
    omega_tri hL hω, mul_comm]

end Omega

section OmegaTransfer

variable {E : Type} [NormedField E] [IsUltrametricDist E] {L : ℕ} {ω μ : E}

theorem norm_eps (L : ℕ) : ‖(-1 : E) ^ (L + 1)‖ = 1 := by simp

theorem norm_of_pow_eq {x : E} {L : ℕ} (hL : 0 < L) (h : ‖x ^ L‖ = 1) : ‖x‖ = 1 := by
  rw [norm_pow] at h
  exact (pow_eq_one_iff_of_nonneg (norm_nonneg _) hL.ne').mp h

theorem eps_mul_self (L : ℕ) : (-1 : E) ^ (L + 1) * (-1 : E) ^ (L + 1) = 1 := by
  rw [← pow_add, ← two_mul, pow_mul]; simp

theorem omega_transfer (hL : 0 < L) (hLE : ‖(L : E)‖ = 1) (hω : IsPrimitiveRoot ω L)
    (hμ : μ ^ L = (-1 : E) ^ (L + 1)) {ρ S : ℝ} {b : ℕ} (hρ : 0 < ρ) (F : E[X])
    (h : WtIdx ρ S b L (fun s => μ * ω ^ s) F) :
    WtIdx ρ S b L (fun s => ω ^ s) (Tmul (fun n => ω ^ tri n) F) := by
  have hωn : ‖ω‖ = 1 := norm_of_pow_eq hL (by rw [hω.pow_eq_one]; simp)
  have hμn : ‖μ‖ = 1 := norm_of_pow_eq hL (by rw [hμ]; simp)
  have hμi : ‖μ⁻¹‖ = 1 := by rw [norm_inv, hμn]; simp
  have hepsne : (-1 : E) ^ (L + 1) ≠ 0 := by simp
  have heps : ((-1 : E) ^ (L + 1))⁻¹ = (-1 : E) ^ (L + 1) :=
    inv_eq_of_mul_eq_one_right (eps_mul_self L)
  have hLne : (L : E) ≠ 0 := by
    intro h0; rw [h0, norm_zero] at hLE; exact zero_ne_one hLE
  -- the forward and inverse multiplier sequences
  have hd : ∀ n, ω ^ tri (n + L) = (-1 : E) ^ (L + 1) * ω ^ tri n := omega_shift hL hω
  have hdn : ∀ n, ‖ω ^ tri n‖ ≤ 1 := fun n => by rw [norm_pow, hωn]; simp
  have he : ∀ n, (ω ^ tri (n + L))⁻¹ = (-1 : E) ^ (L + 1) * (ω ^ tri n)⁻¹ := by
    intro n
    rw [hd n, mul_inv, heps]
  have hen : ∀ n, ‖(ω ^ tri n)⁻¹‖ ≤ 1 := fun n => by rw [norm_inv, norm_pow, hωn]; simp
  have hμiL : μ⁻¹ ^ L = (-1 : E) ^ (L + 1) := by rw [inv_pow, hμ, heps]
  have hcancel : ∀ G : E[X], Tmul (fun n => (ω ^ tri n)⁻¹) (Tmul (fun n => ω ^ tri n) G) = G := by
    intro G
    rw [Tmul_Tmul]
    have : (fun i => (ω ^ tri i)⁻¹ * ω ^ tri i) = fun _ => (1 : E) := by
      funext i
      exact inv_mul_cancel₀ (pow_ne_zero _ (by intro h0; rw [h0, norm_zero] at hωn; exact zero_ne_one hωn))
    rw [this, Tmul_one]
  obtain ⟨h1, h2, h3⟩ := h
  have key := wt_transfer (L := L) hL hρ (S := S) (b := b)
    (n1 := fun s j => ‖(taylor (μ * ω ^ s) F).coeff j‖)
    (n2 := fun s j => ‖(taylor (ω ^ s) (Tmul (fun n => ω ^ tri n) F)).coeff j‖)
    ?_ ?_ (fun _ _ => norm_nonneg _) (fun _ _ => norm_nonneg _)
    (fun s hs j => h1 s hs j) (fun s hs j hj => h2 s hs j hj)
    (by obtain ⟨s, hs, hs'⟩ := h3; exact ⟨s, hs, hs'⟩)
  · exact ⟨fun s hs => key.1 s hs, fun s hs => key.2.1 s hs, key.2.2⟩
  · -- forward
    intro j M hM hh r hr
    apply taylor_Tmul_fourier_bound hL hLE hω hωn hμn (by simp) hμ _ hd hdn F (ω ^ r) j hM
    intro s hs
    have : (μ * ω ^ s) * ω ^ r = μ * ω ^ ((s + r) % L) := by
      rw [mul_assoc, ← pow_add, pow_mod_of_prim hω (s + r)]
    rw [this]
    exact hh _ (Nat.mod_lt _ hL)
  · -- backward
    intro j M hM hh s hs
    have := taylor_Tmul_fourier_bound (ω := ω) (ν0 := μ⁻¹) (κ := (-1 : E) ^ (L + 1)) hL hLE hω hωn hμi
      (by simp) hμiL (fun n => (ω ^ tri n)⁻¹) he hen (Tmul (fun n => ω ^ tri n) F) (μ * ω ^ s) j hM
      (by
        intro s' hs'
        have h4 : (μ⁻¹ * ω ^ s') * (μ * ω ^ s) = ω ^ ((s' + s) % L) := by
          rw [← pow_mod_of_prim hω, pow_add]
          have : μ ≠ 0 := by intro h0; rw [h0, norm_zero] at hμn; exact zero_ne_one hμn
          field_simp
        rw [h4]
        exact hh _ (Nat.mod_lt _ hL))
    rwa [hcancel] at this

end OmegaTransfer

section QOrder

variable {E : Type} [NormedField E] [IsUltrametricDist E]

theorem norm_sub_le_max' (a b : E) : ‖a - b‖ ≤ max ‖a‖ ‖b‖ := by
  rw [sub_eq_add_neg]
  refine (IsUltrametricDist.norm_add_le_max _ _).trans ?_
  rw [norm_neg]

theorem norm_pow_sub_pow_le {x y : E} (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) (n : ℕ) :
    ‖x ^ n - y ^ n‖ ≤ ‖x - y‖ := by
  rw [← geom_sum₂_mul, norm_mul]
  have : ‖∑ i ∈ Finset.range n, x ^ i * y ^ (n - 1 - i)‖ ≤ 1 := by
    apply IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg zero_le_one
    intro i _
    rw [norm_mul, norm_pow, norm_pow]
    calc ‖x‖ ^ i * ‖y‖ ^ (n - 1 - i) ≤ 1 * 1 := by
          gcongr <;> first | exact pow_le_one₀ (norm_nonneg _) hx | exact pow_le_one₀ (norm_nonneg _) hy
      _ = 1 := one_mul 1
  calc ‖∑ i ∈ Finset.range n, x ^ i * y ^ (n - 1 - i)‖ * ‖x - y‖ ≤ 1 * ‖x - y‖ := by gcongr
    _ = ‖x - y‖ := one_mul _

theorem qpow_small_iff {q : E} {L : ℕ} (hLpos : 0 < L) (hq : ‖q‖ = 1) (hLq : ‖q ^ L - 1‖ < 1)
    (hmin : ∀ n, 0 < n → ‖q ^ n - 1‖ < 1 → L ≤ n) (n : ℕ) :
    ‖q ^ n - 1‖ < 1 ↔ L ∣ n := by
  have hqn : ∀ n, ‖q ^ n‖ = 1 := fun n => by rw [norm_pow, hq]; simp
  have hadd : ∀ a b, ‖q ^ a - 1‖ < 1 → ‖q ^ b - 1‖ < 1 → ‖q ^ (a + b) - 1‖ < 1 := by
    intro a b ha hb
    have : q ^ (a + b) - 1 = q ^ a * (q ^ b - 1) + (q ^ a - 1) := by ring
    rw [this]
    refine lt_of_le_of_lt (IsUltrametricDist.norm_add_le_max _ _) (max_lt ?_ ha)
    rw [norm_mul, hqn, one_mul]; exact hb
  have hcancel : ∀ a b, ‖q ^ (a + b) - 1‖ < 1 → ‖q ^ a - 1‖ < 1 → ‖q ^ b - 1‖ < 1 := by
    intro a b hab ha
    have : q ^ a * (q ^ b - 1) = (q ^ (a + b) - 1) - (q ^ a - 1) := by ring
    have h2 : ‖q ^ a * (q ^ b - 1)‖ < 1 := by
      rw [this]
      exact lt_of_le_of_lt (norm_sub_le_max' _ _) (max_lt hab ha)
    rwa [norm_mul, hqn, one_mul] at h2
  have hmul : ∀ c : ℕ, ‖q ^ (L * c) - 1‖ < 1 := by
    intro c
    induction c with
    | zero => simp
    | succ c ih =>
      rw [Nat.mul_succ]; exact hadd _ _ ih hLq
  constructor
  · intro hn
    have h1 : ‖q ^ (n % L) - 1‖ < 1 := by
      apply hcancel (L * (n / L)) (n % L)
      · rw [Nat.div_add_mod]; exact hn
      · exact hmul _
    by_contra hndvd
    have hpos : 0 < n % L := Nat.pos_of_ne_zero (fun h0 => hndvd (Nat.dvd_of_mod_eq_zero h0))
    have := hmin _ hpos h1
    have := Nat.mod_lt n hLpos
    omega
  · rintro ⟨c, rfl⟩
    exact hmul c

theorem norm_pow_sub_pow_sub_one {q ω : E} (hq : ‖q‖ = 1) (hω : ‖ω‖ = 1) (n : ℕ) :
    ‖q ^ n - ω ^ n‖ ≤ ‖q - ω‖ :=
  norm_pow_sub_pow_le hq.le hω.le n

theorem unitpow_diff {L : ℕ} (hL : 0 < L) {ω : E} (hω : IsPrimitiveRoot ω L)
    (hone : ∀ r, 0 < r → r < L → ‖1 - ω ^ r‖ = 1) {x y : E} (hy : ‖y‖ = 1)
    (hxy : ‖x - y‖ < 1) : ‖x ^ L - y ^ L‖ = ‖x - y‖ := by
  classical
  haveI : NeZero L := ⟨hL.ne'⟩
  rw [IsPrimitiveRoot.pow_sub_pow_eq_prod_sub_mul (x := x) (y := y) hL hω]
  have h1 : (1 : E) ∈ nthRootsFinset L (1 : E) := by
    rw [mem_nthRootsFinset hL 1]; simp
  rw [← Finset.mul_prod_erase _ _ h1, norm_mul, norm_prod]
  have : ∏ i ∈ (nthRootsFinset L (1 : E)).erase 1, ‖x - i * y‖ = 1 := by
    apply Finset.prod_eq_one
    intro ζ hζ
    have hζ1 : ζ ≠ 1 := Finset.ne_of_mem_erase hζ
    have hζL : ζ ^ L = 1 := (mem_nthRootsFinset hL 1).mp (Finset.mem_of_mem_erase hζ)
    obtain ⟨r, hr, rfl⟩ := hω.eq_pow_of_pow_eq_one hζL
    have hr0 : 0 < r := by
      rcases Nat.eq_zero_or_pos r with h0 | h0
      · subst h0; simp at hζ1
      · exact h0
    have h2 : x - ω ^ r * y = (x - y) + (1 - ω ^ r) * y := by ring
    rw [h2, IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm]
    · rw [norm_mul, hone r hr0 hr, hy, one_mul]
      exact max_eq_right (by simpa using hxy.le)
    · rw [norm_mul, hone r hr0 hr, hy, one_mul]
      exact hxy.ne
  rw [this, mul_one, one_mul]

end QOrder

/-- The data and hypotheses of the local multiplicity argument over an ultrametric field. -/
structure Cfg (E : Type) [NormedField E] where
  q : E
  z : Fin 2 → E
  L : ℕ
  ω : E
  μ : E
  ρ : ℝ
  hL : 0 < L
  hLE : ‖(L : E)‖ = 1
  hq : ‖q‖ = 1
  hz : ∀ σ, ‖z σ‖ = 1
  hLq : ‖q ^ L - 1‖ < 1
  hmin : ∀ n, 0 < n → ‖q ^ n - 1‖ < 1 → L ≤ n
  hω : IsPrimitiveRoot ω L
  hωq : ‖q - ω‖ < 1
  hμ : μ ^ L = (-1 : E) ^ (L + 1)
  hρ : 0 < ρ
  hρ1 : ρ < 1
  hτ : ‖q ^ L - 1‖ = ρ ^ 2

namespace Cfg

variable {E : Type} [NormedField E] [IsUltrametricDist E] (c : Cfg E)

theorem hωn : ‖c.ω‖ = 1 := norm_of_pow_eq c.hL (by rw [c.hω.pow_eq_one]; simp)

theorem hμn : ‖c.μ‖ = 1 := norm_of_pow_eq c.hL (by rw [c.hμ]; simp)

theorem hqn (n : ℕ) : ‖c.q ^ n‖ = 1 := by rw [norm_pow, c.hq]; simp

theorem hone {r : ℕ} (hr0 : 0 < r) (hr : r < c.L) : ‖1 - c.ω ^ r‖ = 1 := by
  have h1 : ¬ ‖c.q ^ r - 1‖ < 1 := by
    rw [qpow_small_iff c.hL c.hq c.hLq c.hmin]
    intro hd; exact absurd (Nat.le_of_dvd hr0 hd) (by omega)
  have h2 : ‖c.q ^ r - 1‖ ≤ 1 := by
    refine (norm_sub_le_max' _ _).trans ?_
    rw [c.hqn, norm_one]; simp
  have h3 : ‖c.q ^ r - 1‖ = 1 := le_antisymm h2 (not_lt.mp h1)
  have h4 : ‖c.q ^ r - c.ω ^ r‖ < 1 :=
    lt_of_le_of_lt (norm_pow_sub_pow_sub_one c.hq c.hωn r) c.hωq
  have h5 : 1 - c.ω ^ r = (1 - c.q ^ r) + (c.q ^ r - c.ω ^ r) := by ring
  rw [h5, IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm]
  · rw [norm_sub_rev, h3]
    exact max_eq_left h4.le
  · rw [norm_sub_rev, h3]; exact h4.ne'

/-- The two truncated source norms `θ_σ = max(ρ, ‖z_σ^L - ε‖)`. -/
noncomputable def theta (σ : Fin 2) : ℝ :=
  max c.ρ ‖c.z σ ^ c.L - (-1 : E) ^ (c.L + 1)‖

theorem theta_le_one (σ : Fin 2) : c.theta σ ≤ 1 := by
  unfold theta
  refine max_le c.hρ1.le ?_
  refine (norm_sub_le_max' _ _).trans ?_
  rw [norm_pow, c.hz, norm_eps]; simp

theorem theta_pos (σ : Fin 2) : 0 < c.theta σ := lt_max_of_lt_left c.hρ

theorem max_sub_eq {a δ : E} {ρ : ℝ} (h : ‖δ‖ ≤ ρ) : max ‖a - δ‖ ρ = max ‖a‖ ρ := by
  apply le_antisymm
  · refine max_le ?_ (le_max_right _ _)
    refine (norm_sub_le_max' _ _).trans ?_
    exact max_le_max le_rfl h
  · refine max_le ?_ (le_max_right _ _)
    have := IsUltrametricDist.norm_add_le_max (a - δ) δ
    rw [sub_add_cancel] at this
    exact this.trans (max_le_max le_rfl h)

end Cfg

namespace Cfg

variable {E : Type} [NormedField E] [IsUltrametricDist E] (c : Cfg E)

theorem norm_alpha (s : ℕ) : ‖c.μ * c.ω ^ s‖ = 1 := by
  rw [norm_mul, norm_pow, c.hμn, c.hωn]; simp

theorem norm_root (σ : Fin 2) (k : ℕ) : ‖c.q ^ k / c.z σ‖ = 1 := by
  rw [norm_div, c.hqn, c.hz]; simp

theorem factor_in {s : ℕ} {σ : Fin 2} {k : ℕ}
    (h : ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ < 1) :
    max ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ c.ρ = c.theta σ := by
  have hy := c.norm_root σ k
  have h1 := unitpow_diff c.hL c.hω (fun r h0 h1 => c.hone h0 h1) hy h
  have hα : (c.μ * c.ω ^ s) ^ c.L = (-1 : E) ^ (c.L + 1) := by
    rw [mul_pow, c.hμ, ← pow_mul, mul_comm s, pow_mul, c.hω.pow_eq_one, one_pow, mul_one]
  have hyL : (c.q ^ k / c.z σ) ^ c.L = (c.q ^ c.L) ^ k / c.z σ ^ c.L := by
    rw [div_pow, ← pow_mul, ← pow_mul, mul_comm]
  have hZ : ‖c.z σ ^ c.L‖ = 1 := by rw [norm_pow, c.hz]; simp
  have hZne : c.z σ ^ c.L ≠ 0 := by
    intro h0; rw [h0, norm_zero] at hZ; exact zero_ne_one hZ
  set Z := c.z σ ^ c.L with hZdef
  set P := (c.q ^ c.L) ^ k with hP
  set eps : E := (-1 : E) ^ (c.L + 1) with heps
  have h2 : ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ = ‖eps * Z - P‖ := by
    rw [← h1, hα, hyL]
    have : eps - P / Z = (eps * Z - P) / Z := by field_simp
    rw [this, norm_div, hZ, div_one]
  have hδ : ‖P - 1‖ ≤ c.ρ := by
    have h3 : ‖(c.q ^ c.L) ^ k - 1‖ ≤ ‖c.q ^ c.L - 1‖ :=
      norm_pow_sub_one_le (by rw [norm_pow, c.hq]; simp) k
    rw [hP]
    refine h3.trans ?_
    rw [c.hτ]
    nlinarith [c.hρ, c.hρ1]
  have h4 : eps * Z - P = (eps * Z - 1) - (P - 1) := by ring
  have h5 : ‖eps * Z - 1‖ = ‖Z - eps‖ := by
    have : eps * Z - 1 = eps * (Z - eps) := by
      have := eps_mul_self (E := E) c.L
      rw [← heps] at this
      linear_combination this
    rw [this, norm_mul, norm_eps, one_mul]
  rw [h2, h4, max_sub_eq hδ, h5, theta, max_comm]

theorem factor_out {s : ℕ} {σ : Fin 2} {k : ℕ}
    (h : ¬ ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ < 1) :
    max ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ c.ρ = 1 := by
  have h1 : ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ ≤ 1 := by
    refine (norm_sub_le_max' _ _).trans ?_
    rw [c.norm_alpha, c.norm_root]; simp
  rw [le_antisymm h1 (not_lt.mp h)]
  exact max_eq_left c.hρ1.le

end Cfg

namespace Cfg

variable {E : Type} [NormedField E] [IsUltrametricDist E] (c : Cfg E)

theorem congr_of_in {s : ℕ} {σ : Fin 2} {k k' : ℕ}
    (hk : ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ < 1)
    (hk' : ‖c.μ * c.ω ^ s - c.q ^ k' / c.z σ‖ < 1) (hle : k' ≤ k) : c.L ∣ k - k' := by
  have h1 : ‖c.q ^ k / c.z σ - c.q ^ k' / c.z σ‖ < 1 := by
    have : c.q ^ k / c.z σ - c.q ^ k' / c.z σ =
        (c.μ * c.ω ^ s - c.q ^ k' / c.z σ) - (c.μ * c.ω ^ s - c.q ^ k / c.z σ) := by ring
    rw [this]
    exact lt_of_le_of_lt (norm_sub_le_max' _ _) (max_lt hk' hk)
  have h2 : ‖c.q ^ k' * (c.q ^ (k - k') - 1)‖ < 1 := by
    have : c.q ^ k' * (c.q ^ (k - k') - 1) = c.q ^ k - c.q ^ k' := by
      rw [mul_sub, ← pow_add, Nat.add_sub_cancel' hle]; ring
    rw [this]
    have h3 : c.q ^ k - c.q ^ k' = (c.q ^ k / c.z σ - c.q ^ k' / c.z σ) * c.z σ := by
      have : c.z σ ≠ 0 := by
        intro h0; have := c.hz σ; rw [h0, norm_zero] at this; exact zero_ne_one this
      field_simp
    rw [h3, norm_mul, c.hz, mul_one]
    exact h1
  rw [norm_mul, c.hqn, one_mul] at h2
  exact (qpow_small_iff c.hL c.hq c.hLq c.hmin _).mp h2

theorem card_in (s : ℕ) (σ : Fin 2) (h m : ℕ) (hh : 1 ≤ h) :
    ((Finset.Ioc m (m + h)).filter
      (fun k => ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ < 1)).card ≤ (h + c.L - 1) / c.L := by
  classical
  have hL := c.hL
  have key := Finset.card_le_card_of_injOn (s := (Finset.Ioc m (m + h)).filter
      (fun k => ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ < 1))
    (t := Finset.range ((h + c.L - 1) / c.L)) (fun k => (k - (m + 1)) / c.L) ?_ ?_
  · simpa using key
  · intro k hk
    simp only [Finset.coe_filter, Finset.mem_Ioc, Set.mem_setOf_eq] at hk
    simp only [Finset.coe_range, Set.mem_Iio]
    have h1 : (k - (m + 1)) / c.L ≤ (h - 1) / c.L :=
      Nat.div_le_div_right (by omega)
    have h2 : (h + c.L - 1) / c.L = (h - 1) / c.L + 1 := by
      rw [show h + c.L - 1 = (h - 1) + c.L by omega, Nat.add_div_right _ hL]
    omega
  · intro k hk k' hk' hkk
    simp only [Finset.coe_filter, Finset.mem_Ioc, Set.mem_setOf_eq] at hk hk'
    by_contra hne
    have aux : ∀ a b : ℕ, (m < a ∧ a ≤ m + h ∧ ‖c.μ * c.ω ^ s - c.q ^ a / c.z σ‖ < 1) →
        (m < b ∧ b ≤ m + h ∧ ‖c.μ * c.ω ^ s - c.q ^ b / c.z σ‖ < 1) → b < a →
        (a - (m + 1)) / c.L ≠ (b - (m + 1)) / c.L := by
      intro a b ha hb hab
      obtain ⟨d, hd⟩ := c.congr_of_in ha.2.2 hb.2.2 hab.le
      have hd0 : 0 < d := by
        rcases Nat.eq_zero_or_pos d with h0 | h0
        · subst h0; omega
        · exact h0
      have : a - (m + 1) = (b - (m + 1)) + c.L * d := by omega
      rw [this, Nat.add_mul_div_left _ _ hL]
      omega
    rcases lt_trichotomy k k' with hlt | heq | hgt
    · exact aux k' k ⟨hk'.1.1, hk'.1.2, hk'.2⟩ ⟨hk.1.1, hk.1.2, hk.2⟩ hlt hkk.symm
    · exact hne heq
    · exact aux k k' ⟨hk.1.1, hk.1.2, hk.2⟩ ⟨hk'.1.1, hk'.1.2, hk'.2⟩ hgt hkk

end Cfg

namespace Cfg

variable {E : Type} [NormedField E] [IsUltrametricDist E] (c : Cfg E)

/-- The index set of the `2h` roots. -/
def rootsIdx (h m : ℕ) : Finset (Fin 2 × ℕ) := Finset.univ ×ˢ Finset.Ioc m (m + h)

/-- The root `q^k / z_σ`. -/
noncomputable def rootVal (x : Fin 2 × ℕ) : E := c.q ^ x.2 / c.z x.1

theorem Hpoly_eq (h m : ℕ) :
    Hpoly c.q c.z h m = ∏ x ∈ rootsIdx h m, (X - C (c.rootVal x)) := by
  unfold Hpoly rootsIdx rootVal
  rw [Finset.prod_product]

theorem prod_ge (s h m : ℕ) (hh : 1 ≤ h) :
    (c.theta 0 * c.theta 1) ^ ((h + c.L - 1) / c.L) ≤
      ∏ x ∈ rootsIdx h m, max ‖c.μ * c.ω ^ s - c.rootVal x‖ c.ρ := by
  classical
  unfold rootsIdx rootVal
  rw [Finset.prod_product, Fin.prod_univ_two]
  have hσ : ∀ σ : Fin 2, c.theta σ ^ ((h + c.L - 1) / c.L) ≤
      ∏ k ∈ Finset.Ioc m (m + h), max ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ c.ρ := by
    intro σ
    rw [← Finset.prod_filter_mul_prod_filter_not (Finset.Ioc m (m + h))
      (fun k => ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ < 1)]
    have h1 : ∏ k ∈ (Finset.Ioc m (m + h)).filter
        (fun k => ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ < 1),
        max ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ c.ρ = c.theta σ ^
        ((Finset.Ioc m (m + h)).filter
          (fun k => ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ < 1)).card := by
      rw [← Finset.prod_const]
      refine Finset.prod_congr rfl (fun k hk => ?_)
      exact c.factor_in (Finset.mem_filter.mp hk).2
    have h2 : ∏ k ∈ (Finset.Ioc m (m + h)).filter
        (fun k => ¬ ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ < 1),
        max ‖c.μ * c.ω ^ s - c.q ^ k / c.z σ‖ c.ρ = 1 := by
      apply Finset.prod_eq_one
      intro k hk
      exact c.factor_out (Finset.mem_filter.mp hk).2
    rw [h1, h2, mul_one]
    exact pow_le_pow_of_le_one (c.theta_pos σ).le (c.theta_le_one σ) (c.card_in s σ h m hh)
  rw [mul_pow]
  exact mul_le_mul (hσ 0) (hσ 1) (pow_nonneg (c.theta_pos 1).le _)
    (Finset.prod_nonneg (fun k _ => le_trans c.hρ.le (le_max_right _ _)))

theorem prod_le (s h m : ℕ) :
    ∏ x ∈ rootsIdx h m, max ‖c.μ * c.ω ^ s - c.rootVal x‖ c.ρ ≤
      c.ρ ^ ∑ x ∈ rootsIdx h m, (if ‖c.μ * c.ω ^ s - c.rootVal x‖ ≤ c.ρ then 1 else 0) := by
  rw [← Finset.prod_pow_eq_pow_sum]
  refine Finset.prod_le_prod₀ (fun x _ => le_trans c.hρ.le (le_max_right _ _)) (fun x _ => ?_)
  · by_cases hx : ‖c.μ * c.ω ^ s - c.rootVal x‖ ≤ c.ρ
    · rw [if_pos hx, max_eq_right hx]; simp
    · rw [if_neg hx]
      have : ‖c.μ * c.ω ^ s - c.rootVal x‖ ≤ 1 := by
        refine (norm_sub_le_max' _ _).trans ?_
        rw [c.norm_alpha, rootVal, c.norm_root]; simp
      simpa using ⟨this, c.hρ1.le⟩

theorem count_le (s h m : ℕ) :
    ∑ x ∈ rootsIdx h m, (if ‖c.μ * c.ω ^ s - c.rootVal x‖ ≤ c.ρ then 1 else 0) ≤ 2 * h := by
  calc ∑ x ∈ rootsIdx h m, (if ‖c.μ * c.ω ^ s - c.rootVal x‖ ≤ c.ρ then 1 else 0)
      ≤ ∑ x ∈ rootsIdx h m, 1 := Finset.sum_le_sum (fun x _ => by split_ifs <;> simp)
    _ = 2 * h := by
      simp [rootsIdx, Finset.card_product]

end Cfg

theorem wt_family {E : Type} [NormedField E] {L : ℕ} (hL : 0 < L) {ρ : ℝ} (cs : ℕ → E)
    (F : E[X]) (Sf : ℕ → ℝ) (bf : ℕ → ℕ)
    (h : ∀ s, s < L → Bd ρ (Sf s) (taylor (cs s) F).coeff ∧
      St ρ (Sf s) (bf s) (taylor (cs s) F).coeff ∧ At ρ (Sf s) (bf s) (taylor (cs s) F).coeff) :
    ∃ s0, s0 < L ∧ WtIdx ρ (Sf s0) (bf s0) L cs F := by
  classical
  obtain ⟨s1, hs1, hmax1⟩ := exists_max_idx hL Sf
  obtain ⟨s2, hs2, hmax2⟩ := exists_max_idx hL
    (fun s => if Sf s = Sf s1 then (bf s : ℝ) else -1)
  have hcond : Sf s2 = Sf s1 := by
    by_contra hne
    have h1 := hmax2 s1 hs1
    simp only [if_true] at h1
    rw [if_neg hne] at h1
    have : (0 : ℝ) ≤ (bf s1 : ℝ) := Nat.cast_nonneg _
    linarith
  refine ⟨s2, hs2, ?_, ?_, ?_⟩
  · intro s hs j
    exact ((h s hs).1 j).trans ((hmax1 s hs).trans hcond.ge)
  · intro s hs j hj
    by_cases hS : Sf s = Sf s1
    · have h1 := hmax2 s hs
      simp only [hS, if_true] at h1
      rw [if_pos hcond] at h1
      have h2 : bf s ≤ bf s2 := by exact_mod_cast h1
      have := (h s hs).2.1 j (lt_of_le_of_lt h2 hj)
      rwa [hS, ← hcond] at this
    · have h3 : Sf s < Sf s1 := lt_of_le_of_ne (hmax1 s hs) hS
      exact lt_of_le_of_lt ((h s hs).1 j) (hcond ▸ h3)
  · exact ⟨s2, hs2, (h s2 hs2).2.2⟩

namespace Cfg

variable {E : Type} [NormedField E] [IsUltrametricDist E] (c : Cfg E)

theorem H_wtidx (h m : ℕ) (hh : 1 ≤ h) :
    ∃ (S : ℝ) (b : ℕ), 0 < S ∧
      WtIdx c.ρ S b c.L (fun s => c.μ * c.ω ^ s) (Hpoly c.q c.z h m) ∧
      (c.theta 0 * c.theta 1) ^ ((h + c.L - 1) / c.L) ≤ S ∧ S ≤ c.ρ ^ b ∧ b ≤ 2 * h := by
  have hfam : ∀ s, s < c.L →
      Bd c.ρ (∏ x ∈ rootsIdx h m, max ‖c.μ * c.ω ^ s - c.rootVal x‖ c.ρ)
        (taylor (c.μ * c.ω ^ s) (Hpoly c.q c.z h m)).coeff ∧
      St c.ρ (∏ x ∈ rootsIdx h m, max ‖c.μ * c.ω ^ s - c.rootVal x‖ c.ρ)
        (∑ x ∈ rootsIdx h m, if ‖c.μ * c.ω ^ s - c.rootVal x‖ ≤ c.ρ then 1 else 0)
        (taylor (c.μ * c.ω ^ s) (Hpoly c.q c.z h m)).coeff ∧
      At c.ρ (∏ x ∈ rootsIdx h m, max ‖c.μ * c.ω ^ s - c.rootVal x‖ c.ρ)
        (∑ x ∈ rootsIdx h m, if ‖c.μ * c.ω ^ s - c.rootVal x‖ ≤ c.ρ then 1 else 0)
        (taylor (c.μ * c.ω ^ s) (Hpoly c.q c.z h m)).coeff := by
    intro s _
    rw [c.Hpoly_eq]
    exact taylor_prod_clauses c.hρ (rootsIdx h m) c.rootVal (c.μ * c.ω ^ s)
  obtain ⟨s0, hs0, hw⟩ := wt_family c.hL (fun s => c.μ * c.ω ^ s) (Hpoly c.q c.z h m)
    (fun s => ∏ x ∈ rootsIdx h m, max ‖c.μ * c.ω ^ s - c.rootVal x‖ c.ρ)
    (fun s => ∑ x ∈ rootsIdx h m, if ‖c.μ * c.ω ^ s - c.rootVal x‖ ≤ c.ρ then 1 else 0) hfam
  have hlow := c.prod_ge s0 h m hh
  have hpos : 0 < (c.theta 0 * c.theta 1) ^ ((h + c.L - 1) / c.L) :=
    pow_pos (mul_pos (c.theta_pos 0) (c.theta_pos 1)) _
  exact ⟨_, _, lt_of_lt_of_le hpos hlow, hw, hlow, c.prod_le s0 h m, c.count_le s0 h m⟩

end Cfg

section Interp

variable {E : Type} [Field E]

theorem nodal_monic' (n : ℕ) (t : ℕ → E) :
    (∏ j ∈ Finset.range (n + 1), (X - C (t j)) : E[X]).Monic :=
  monic_prod_of_monic _ _ (fun j _ => monic_X_sub_C (t j))

theorem nodal_natDegree (n : ℕ) (t : ℕ → E) :
    (∏ j ∈ Finset.range (n + 1), (X - C (t j)) : E[X]).natDegree = n + 1 := by
  rw [natDegree_prod_of_monic _ _ (fun j _ => monic_X_sub_C (t j))]
  simp

theorem delta_eq_mod (n : ℕ) (t : ℕ → E) (hinj : Set.InjOn t (Finset.range (n + 1))) (G : E[X]) :
    ∑ j ∈ Finset.range (n + 1), G.eval (t j) /
        ∏ i ∈ (Finset.range (n + 1)).erase j, (t j - t i) =
      (G %ₘ ∏ j ∈ Finset.range (n + 1), (X - C (t j))).coeff n := by
  set N : E[X] := ∏ j ∈ Finset.range (n + 1), (X - C (t j)) with hN
  have hNm : N.Monic := nodal_monic' n t
  have hdeg : (G %ₘ N).degree < ((Finset.range (n + 1)).card : WithBot ℕ) := by
    refine lt_of_lt_of_eq (degree_modByMonic_lt G hNm) ?_
    rw [degree_eq_natDegree hNm.ne_zero, hN, nodal_natDegree]
    simp
  have key := Lagrange.coeff_eq_sum (v := t) (s := Finset.range (n + 1)) hinj hdeg
  rw [Finset.card_range, Nat.add_sub_cancel] at key
  rw [key]
  refine Finset.sum_congr rfl (fun j hj => ?_)
  congr 1
  have h1 := modByMonic_add_div G N
  have h2 : N.eval (t j) = 0 := by
    rw [hN, eval_prod]
    exact Finset.prod_eq_zero hj (by simp)
  have h3 := congrArg (eval (t j)) h1
  rw [eval_add, eval_mul, h2, zero_mul, add_zero] at h3
  exact h3.symm

end Interp

section DivBd

variable {E : Type} [NormedField E] [IsUltrametricDist E]

theorem div_bd {τ T : ℝ} (hτ : 0 < τ) {n : ℕ} (N : E[X]) (hNm : N.Monic)
    (hNd : N.natDegree = n + 1) (hN : Bd τ (τ ^ (n + 1)) N.coeff) :
    ∀ d (F : E[X]), F.natDegree ≤ d → Bd τ T F.coeff → Bd τ T (F %ₘ N).coeff := by
  intro d
  induction d using Nat.strong_induction_on with
  | _ d ih =>
    intro F hFd hF
    have hT : 0 ≤ T := by
      have := hF 0; simpa using this.trans' (by positivity)
    by_cases hdn : d ≤ n
    · have : F %ₘ N = F := by
        rw [modByMonic_eq_self_iff hNm]
        exact degree_lt_degree (by omega)
      rw [this]; exact hF
    · obtain ⟨d', rfl⟩ : ∃ d', d = d' + 1 := ⟨d - 1, by omega⟩
      have hdn' : n ≤ d' := by omega
      set e := d' - n with he
      set a := F.coeff (d' + 1) with ha
      set F' : E[X] := F - C a * (X ^ e * N) with hF'
      have hcoef : ∀ k, F'.coeff k = F.coeff k - a * (if e ≤ k then N.coeff (k - e) else 0) := by
        intro k
        rw [hF', coeff_sub, coeff_C_mul, coeff_X_pow_mul']
      have hNlead : N.coeff (n + 1) = 1 := by rw [← hNd]; exact hNm.coeff_natDegree
      have hF'd : F'.natDegree ≤ d' := by
        rw [natDegree_le_iff_coeff_eq_zero]
        intro k hk
        rw [hcoef]
        by_cases hk1 : k = d' + 1
        · subst hk1
          have h1 : d' + 1 - e = n + 1 := by omega
          rw [if_pos (by omega), h1, hNlead]
          simp [ha]
        · have hkF : F.coeff k = 0 := coeff_eq_zero_of_natDegree_lt (by omega)
          have hkN : (if e ≤ k then N.coeff (k - e) else 0) = 0 := by
            split_ifs with h1
            · exact coeff_eq_zero_of_natDegree_lt (by omega)
            · rfl
          rw [hkF, hkN]; simp
      have hFF : F %ₘ N = F' %ₘ N := by
        have : F = F' + (C a * X ^ e) * N := by rw [hF']; ring
        conv_lhs => rw [this]
        rw [add_modByMonic, mul_self_modByMonic hNm, add_zero]
      have hBd' : Bd τ T F'.coeff := by
        intro k
        rw [hcoef]
        have hM : ‖a * (if e ≤ k then N.coeff (k - e) else 0)‖ * τ ^ k ≤ T := by
          by_cases hek : e ≤ k
          · rw [if_pos hek]
            obtain ⟨j, rfl⟩ : ∃ j, k = j + e := ⟨k - e, by omega⟩
            rw [Nat.add_sub_cancel]
            have h1 := hF (d' + 1)
            have h2 := hN j
            have h3 : (‖a‖ * τ ^ (d' + 1)) * (‖N.coeff j‖ * τ ^ j) ≤ T * τ ^ (n + 1) :=
              mul_le_mul h1 h2 (by positivity) hT
            have h4 : ‖a * N.coeff j‖ * τ ^ (j + e) * τ ^ (n + 1) =
                (‖a‖ * τ ^ (d' + 1)) * (‖N.coeff j‖ * τ ^ j) := by
              have : d' + 1 = e + (n + 1) := by omega
              rw [norm_mul, this, pow_add, pow_add, pow_add]; ring
            rw [← h4] at h3
            exact le_of_mul_le_mul_right h3 (pow_pos hτ _)
          · rw [if_neg hek]; simpa using hT
        have h5 := norm_sub_le_max' (F.coeff k) (a * (if e ≤ k then N.coeff (k - e) else 0))
        calc ‖F.coeff k - a * (if e ≤ k then N.coeff (k - e) else 0)‖ * τ ^ k
            ≤ max ‖F.coeff k‖ ‖a * (if e ≤ k then N.coeff (k - e) else 0)‖ * τ ^ k :=
              mul_le_mul_of_nonneg_right h5 (pow_nonneg hτ.le _)
          _ = max (‖F.coeff k‖ * τ ^ k)
                (‖a * (if e ≤ k then N.coeff (k - e) else 0)‖ * τ ^ k) :=
              max_mul_of_nonneg _ _ (pow_nonneg hτ.le _)
          _ ≤ T := max_le (hF k) hM
      rw [hFF]
      exact ih d' (Nat.lt_succ_self d') F' hF'd hBd'

end DivBd

section InterpLower

variable {E : Type} [NormedField E] [IsUltrametricDist E]

theorem interp_lower {ρ S : ℝ} (hρ : 0 < ρ) (hρ1 : ρ < 1) (hS : 0 < S) {b : ℕ} (t : ℕ → E)
    (ht : ∀ j, j ≤ b → ‖t j‖ ≤ ρ ^ 2) (hinj : Set.InjOn t (Finset.range (b + 1)))
    (G : E[X]) (hBd : Bd ρ S G.coeff) (hSt : St ρ S b G.coeff) (hAt : At ρ S b G.coeff) :
    ‖∑ j ∈ Finset.range (b + 1), G.eval (t j) /
        ∏ i ∈ (Finset.range (b + 1)).erase j, (t j - t i)‖ = ‖G.coeff b‖ := by
  set τ : ℝ := ρ ^ 2 with hτdef
  have hτ : 0 < τ := by positivity
  set N : E[X] := ∏ j ∈ Finset.range (b + 1), (X - C (t j)) with hN
  have hNm : N.Monic := nodal_monic' b t
  have hNd : N.natDegree = b + 1 := nodal_natDegree b t
  have hNB : Bd τ (τ ^ (b + 1)) N.coeff := by
    have h := (taylor_prod_clauses hτ (Finset.range (b + 1)) t 0).1
    rw [taylor_zero] at h
    have hp : ∏ j ∈ Finset.range (b + 1), max ‖(0 : E) - t j‖ τ = τ ^ (b + 1) := by
      rw [Finset.prod_congr rfl (g := fun _ => τ)]
      · simp
      · intro j hj
        have := ht j (by simpa [Nat.lt_succ_iff] using hj)
        rw [zero_sub, norm_neg]
        exact max_eq_right this
    rw [hp] at h
    exact h
  rw [delta_eq_mod b t hinj G]
  have hgb : G.coeff b ≠ 0 := by
    intro h0
    have : S = 0 := by rw [← hAt]; simp [At, h0]
    exact hS.ne' this
  have hgbpos : 0 < ‖G.coeff b‖ := norm_pos_iff.mpr hgb
  -- remainders of the powers
  have hε0 : ∀ i, i < b → ((X ^ i : E[X]) %ₘ N).coeff b = 0 := by
    intro i hi
    have : (X ^ i : E[X]) %ₘ N = X ^ i := by
      rw [modByMonic_eq_self_iff hNm]
      refine degree_lt_degree ?_
      rw [natDegree_X_pow, hNd]; omega
    rw [this, coeff_X_pow]; simp [hi.ne']
  have hεb : ((X ^ b : E[X]) %ₘ N).coeff b = 1 := by
    have : (X ^ b : E[X]) %ₘ N = X ^ b := by
      rw [modByMonic_eq_self_iff hNm]
      refine degree_lt_degree ?_
      rw [natDegree_X_pow, hNd]; omega
    rw [this, coeff_X_pow]; simp
  have hεi : ∀ i, b < i → ‖((X ^ i : E[X]) %ₘ N).coeff b‖ ≤ ρ ^ (i - b) := by
    intro i hi
    have hX : Bd τ (τ ^ i) (X ^ i : E[X]).coeff := by
      intro k
      rw [coeff_X_pow]
      by_cases hk : k = i
      · subst hk; simp
      · simp [hk]; positivity
    have h := div_bd (T := τ ^ i) hτ N hNm hNd hNB i (X ^ i) (by simp) hX b
    have h1 : ‖((X ^ i : E[X]) %ₘ N).coeff b‖ ≤ τ ^ (i - b) := by
      have hpos : 0 < τ ^ b := pow_pos hτ b
      have : τ ^ i = τ ^ (i - b) * τ ^ b := by rw [← pow_add, Nat.sub_add_cancel hi.le]
      rw [this] at h
      exact le_of_mul_le_mul_right h hpos
    refine h1.trans ?_
    rw [hτdef, ← pow_mul]
    exact pow_le_pow_of_le_one hρ.le hρ1.le (by omega)
  -- expand the remainder
  have hexp : (G %ₘ N).coeff b = ∑ i ∈ Finset.range (G.natDegree + 1),
      G.coeff i * ((X ^ i : E[X]) %ₘ N).coeff b := by
    have : G %ₘ N = ∑ i ∈ Finset.range (G.natDegree + 1),
        G.coeff i • ((X ^ i : E[X]) %ₘ N) := by
      conv_lhs => rw [G.as_sum_range_C_mul_X_pow]
      show modByMonicHom N _ = _
      rw [map_sum]
      refine Finset.sum_congr rfl (fun i _ => ?_)
      rw [← smul_eq_C_mul, map_smul]
      rfl
    rw [this, finsetSum_coeff]
    simp only [coeff_smul, smul_eq_mul]
  rw [hexp]
  have hbmem : b ∈ Finset.range (G.natDegree + 1) := by
    rw [Finset.mem_range, Nat.lt_succ_iff]
    exact le_natDegree_of_ne_zero hgb
  have hdom := norm_sum_eq_of_dominant (Finset.range (G.natDegree + 1))
    (fun i => G.coeff i * ((X ^ i : E[X]) %ₘ N).coeff b) b hbmem (by
      intro i _ hib
      simp only [hεb, mul_one]
      rcases lt_or_gt_of_ne hib with hlt | hgt
      · rw [hε0 i hlt, mul_zero, norm_zero]; exact hgbpos
      · rw [norm_mul]
        have h1 := hεi i hgt
        have h2 := hSt i hgt
        have h3 : ρ ^ i = ρ ^ (i - b) * ρ ^ b := by rw [← pow_add, Nat.sub_add_cancel hgt.le]
        have h4 : ‖G.coeff b‖ * ρ ^ b = S := hAt
        have hrb : 0 < ρ ^ b := pow_pos hρ b
        have h5 : ‖G.coeff i‖ * ρ ^ (i - b) < ‖G.coeff b‖ := by
          rw [h3, ← h4] at h2
          have : (‖G.coeff i‖ * ρ ^ (i - b)) * ρ ^ b < ‖G.coeff b‖ * ρ ^ b := by
            calc (‖G.coeff i‖ * ρ ^ (i - b)) * ρ ^ b = ‖G.coeff i‖ * (ρ ^ (i - b) * ρ ^ b) := by ring
              _ < _ := h2
          exact lt_of_mul_lt_mul_right this hrb.le
        calc ‖G.coeff i‖ * ‖((X ^ i : E[X]) %ₘ N).coeff b‖ ≤ ‖G.coeff i‖ * ρ ^ (i - b) := by
              gcongr
          _ < _ := h5)
  rw [hdom]
  simp [hεb]

end InterpLower

section Padic

variable {E : Type} [NormedField E] [IsUltrametricDist E] {p : ℕ}

theorem norm_natCast_eq_one (hp : p.Prime) (hpE : ‖(p : E)‖ < 1) {n : ℕ} (hn : ¬ p ∣ n) :
    ‖(n : E)‖ = 1 := by
  have hle : ‖(n : E)‖ ≤ 1 := IsUltrametricDist.norm_natCast_le_one E n
  by_contra hne
  have hlt : ‖(n : E)‖ < 1 := lt_of_le_of_ne hle hne
  have hcop : Nat.Coprime p n := (Nat.Prime.coprime_iff_not_dvd hp).mpr hn
  have hb := Nat.gcd_eq_gcd_ab p n
  rw [hcop] at hb
  have h1 : (1 : E) = (n : E) * (Nat.gcdB p n : E) + (p : E) * (Nat.gcdA p n : E) := by
    have := congrArg (Int.cast : ℤ → E) hb
    push_cast at this
    linear_combination this
  have h2 : ‖(1 : E)‖ < 1 := by
    rw [h1]
    refine lt_of_le_of_lt (IsUltrametricDist.norm_add_le_max _ _) (max_lt ?_ ?_)
    · rw [norm_mul]
      calc ‖(n : E)‖ * ‖((Nat.gcdB p n : ℤ) : E)‖ ≤ ‖(n : E)‖ * 1 := by
            gcongr; exact IsUltrametricDist.norm_intCast_le_one E _
        _ < 1 := by rw [mul_one]; exact hlt
    · rw [norm_mul]
      calc ‖(p : E)‖ * ‖((Nat.gcdA p n : ℤ) : E)‖ ≤ ‖(p : E)‖ * 1 := by
            gcongr; exact IsUltrametricDist.norm_intCast_le_one E _
        _ < 1 := by rw [mul_one]; exact hpE
  simp at h2

theorem norm_geom_coprime (hp : p.Prime) (hpE : ‖(p : E)‖ < 1) {U : E} (hU : ‖U - 1‖ < 1)
    {n : ℕ} (hn : ¬ p ∣ n) : ‖U ^ n - 1‖ = ‖U - 1‖ := by
  have hU1 : ‖U‖ ≤ 1 := by rw [norm_eq_one_of_sub_one_lt hU]
  rw [← geom_sum_mul, norm_mul]
  have hs : ‖∑ i ∈ Finset.range n, U ^ i‖ = 1 := by
    have h1 : ∑ i ∈ Finset.range n, U ^ i = (n : E) + ∑ i ∈ Finset.range n, (U ^ i - 1) := by
      rw [Finset.sum_sub_distrib]; simp
    rw [h1]
    rw [IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm]
    · rw [norm_natCast_eq_one hp hpE hn]
      refine max_eq_left ?_
      have : ‖∑ i ∈ Finset.range n, (U ^ i - 1)‖ < 1 := by
        refine lt_of_le_of_lt (IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg
          (C := ‖U - 1‖) (norm_nonneg _) ?_) hU
        intro i _
        exact norm_pow_sub_one_le hU1 i
      exact this.le
    · rw [norm_natCast_eq_one hp hpE hn]
      have : ‖∑ i ∈ Finset.range n, (U ^ i - 1)‖ < 1 := by
        refine lt_of_le_of_lt (IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg
          (C := ‖U - 1‖) (norm_nonneg _) ?_) hU
        intro i _
        exact norm_pow_sub_one_le hU1 i
      exact this.ne'
  rw [hs, one_mul]

theorem norm_choose_le (hp : p.Prime) (hpE : ‖(p : E)‖ < 1) {k : ℕ} (hk0 : k ≠ 0) (hkp : k < p) :
    ‖((p.choose k : ℕ) : E)‖ ≤ ‖(p : E)‖ := by
  obtain ⟨c, hc⟩ := hp.dvd_choose_self hk0 hkp
  rw [hc, Nat.cast_mul, norm_mul]
  calc ‖(p : E)‖ * ‖(c : E)‖ ≤ ‖(p : E)‖ * 1 := by
        gcongr; exact IsUltrametricDist.norm_natCast_le_one E c
    _ = ‖(p : E)‖ := mul_one _

theorem pow_sub_one_expand (b : E) (p : ℕ) (hp : 0 < p) :
    (b + 1) ^ p - 1 = ∑ k ∈ (Finset.range (p + 1)).erase 0, b ^ k * (p.choose k : E) := by
  rw [Finset.sum_erase_eq_sub (Finset.mem_range.mpr (by omega)), add_pow]
  simp

theorem pow_p_sub_one (hp : p.Prime) (hp2 : p ≠ 2) (hpE : ‖(p : E)‖ = (p : ℝ)⁻¹) {b : E}
    (hb : ‖b‖ ≤ ‖(p : E)‖) : ‖(b + 1) ^ p - 1‖ = ‖(p : E)‖ * ‖b‖ := by
  have hp3 : 3 ≤ p := by
    have := hp.two_le; omega
  have hpos : 0 < ‖(p : E)‖ := by rw [hpE]; exact inv_pos.mpr (by exact_mod_cast hp.pos)
  have hlt : ‖(p : E)‖ < 1 := by
    rw [hpE]; exact inv_lt_one_of_one_lt₀ (by exact_mod_cast hp.one_lt)
  by_cases hb0 : b = 0
  · subst hb0; simp
  have hbpos : 0 < ‖b‖ := norm_pos_iff.mpr hb0
  have hb1 : ‖b‖ < 1 := lt_of_le_of_lt hb hlt
  rw [pow_sub_one_expand b p hp.pos]
  have h1mem : 1 ∈ (Finset.range (p + 1)).erase 0 := by simp; omega
  rw [norm_sum_eq_of_dominant _ (fun k => b ^ k * (p.choose k : E)) 1 h1mem ?_]
  · simp [mul_comm]
  · intro k hk hk1
    simp only [Finset.mem_erase, Finset.mem_range] at hk
    have hk2 : 2 ≤ k := by omega
    simp only [pow_one, Nat.choose_one_right, norm_mul]
    by_cases hkp : k < p
    · have hc := norm_choose_le hp hlt (by omega) hkp
      rw [norm_pow]
      calc ‖b‖ ^ k * ‖(p.choose k : E)‖ ≤ ‖b‖ ^ k * ‖(p : E)‖ := by gcongr
        _ < ‖b‖ * ‖(p : E)‖ := by
          apply mul_lt_mul_of_pos_right _ hpos
          calc ‖b‖ ^ k ≤ ‖b‖ ^ 2 := pow_le_pow_of_le_one hbpos.le hb1.le hk2
            _ < ‖b‖ := by nlinarith
    · have hkp' : k = p := by omega
      subst hkp'
      rw [Nat.choose_self, Nat.cast_one, norm_one, mul_one, norm_pow]
      have h2 : ‖b‖ ^ (k - 1) ≤ ‖(k : E)‖ ^ 2 := by
        calc ‖b‖ ^ (k - 1) ≤ ‖b‖ ^ 2 := pow_le_pow_of_le_one hbpos.le hb1.le (by omega)
          _ ≤ ‖(k : E)‖ ^ 2 := by gcongr
      have h3 : ‖(k : E)‖ ^ 2 < ‖(k : E)‖ := by nlinarith
      calc ‖b‖ ^ k = ‖b‖ * ‖b‖ ^ (k - 1) := by
            rw [← pow_succ']; congr 1; omega
        _ < ‖b‖ * ‖(k : E)‖ := by
            apply mul_lt_mul_of_pos_left _ hbpos
            exact lt_of_le_of_lt h2 h3

theorem pow_p_sub_one_unit (hp : p.Prime) (hpE : ‖(p : E)‖ < 1) {b : E} (hb : ‖b‖ = 1) :
    ‖(b + 1) ^ p - 1‖ = 1 := by
  rw [pow_sub_one_expand b p hp.pos]
  have hpmem : p ∈ (Finset.range (p + 1)).erase 0 := by simp [hp.pos.ne']
  rw [norm_sum_eq_of_dominant _ (fun k => b ^ k * (p.choose k : E)) p hpmem ?_]
  · simp [hb]
  · intro k hk hkp
    simp only [Finset.mem_erase, Finset.mem_range] at hk
    have hkp' : k < p := by omega
    simp only [Nat.choose_self, Nat.cast_one, norm_one, mul_one, norm_pow, hb, one_pow, norm_mul]
    have hc := norm_choose_le hp hpE (by omega) hkp'
    rw [one_mul]
    exact lt_of_le_of_lt hc hpE

theorem lte (hp : p.Prime) (hp2 : p ≠ 2) (hpE : ‖(p : E)‖ = (p : ℝ)⁻¹) {U : E}
    (hU : ‖U - 1‖ ≤ ‖(p : E)‖) (n : ℕ) : ‖U ^ n - 1‖ = ‖U - 1‖ * ‖(n : E)‖ := by
  have hlt : ‖(p : E)‖ < 1 := by
    rw [hpE]; exact inv_lt_one_of_one_lt₀ (by exact_mod_cast hp.one_lt)
  have hU1 : ‖U - 1‖ < 1 := lt_of_le_of_lt hU hlt
  have hU0 : ‖U‖ ≤ 1 := by rw [norm_eq_one_of_sub_one_lt hU1]
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · simp
    by_cases hdvd : p ∣ n
    · obtain ⟨m, rfl⟩ := hdvd
      have hm : 0 < m := Nat.pos_of_mul_pos_left hn
      have hmn : m < p * m := by
        have := hp.two_le
        nlinarith
      have h1 := ih m hmn
      have h2 : ‖U ^ m - 1‖ ≤ ‖(p : E)‖ := (norm_pow_sub_one_le hU0 m).trans hU
      have h3 := pow_p_sub_one hp hp2 hpE h2
      rw [sub_add_cancel] at h3
      rw [pow_mul', h3, h1, Nat.cast_mul, norm_mul]
      ring
    · rw [norm_geom_coprime hp hlt hU1 hdvd, norm_natCast_eq_one hp hlt hdvd, mul_one]

theorem not_dvd_order (hp : p.Prime) (hpE : ‖(p : E)‖ < 1) {q : E} (hq : ‖q‖ = 1) {L : ℕ}
    (hLq : ‖q ^ L - 1‖ < 1) (hmin : ∀ n, 0 < n → ‖q ^ n - 1‖ < 1 → L ≤ n) (hL : 0 < L) :
    ¬ p ∣ L := by
  rintro ⟨L', rfl⟩
  have hL' : 0 < L' := Nat.pos_of_mul_pos_left hL
  have hlt : L' < p * L' := by
    have := hp.two_le
    nlinarith
  have h1 : ¬ ‖q ^ L' - 1‖ < 1 := fun h => absurd (hmin L' hL' h) (by omega)
  have h2 : ‖q ^ L' - 1‖ = 1 := by
    refine le_antisymm ?_ (not_lt.mp h1)
    refine (norm_sub_le_max' _ _).trans ?_
    rw [norm_pow, hq]; simp
  have h3 := pow_p_sub_one_unit hp hpE h2
  rw [sub_add_cancel, ← pow_mul, mul_comm] at h3
  rw [h3] at hLq
  exact lt_irrefl _ hLq

end Padic

section Exists

variable {E : Type} [NormedField E] [IsUltrametricDist E]

theorem exists_omega [IsAlgClosed E] {q : E} (hq : ‖q‖ = 1) {L : ℕ} (hL : 0 < L)
    (hLE : ‖(L : E)‖ = 1) (hLq : ‖q ^ L - 1‖ < 1)
    (hmin : ∀ n, 0 < n → ‖q ^ n - 1‖ < 1 → L ≤ n) :
    ∃ ω : E, IsPrimitiveRoot ω L ∧ ‖q - ω‖ < 1 := by
  classical
  have hLne : (L : E) ≠ 0 := by
    intro h0; rw [h0, norm_zero] at hLE; exact zero_ne_one hLE
  haveI : NeZero (L : E) := ⟨hLne⟩
  obtain ⟨ζ, hζ⟩ := HasEnoughRootsOfUnity.exists_primitiveRoot E L
  have hprod := IsPrimitiveRoot.pow_sub_pow_eq_prod_sub_mul (x := q) (y := (1 : E)) hL hζ
  rw [one_pow] at hprod
  have hex : ∃ ξ ∈ nthRootsFinset L (1 : E), ‖q - ξ * 1‖ < 1 := by
    by_contra hcon
    push Not at hcon
    have h1 : (1 : ℝ) ≤ ∏ ξ ∈ nthRootsFinset L (1 : E), ‖q - ξ * 1‖ := by
      calc (1 : ℝ) = ∏ ξ ∈ nthRootsFinset L (1 : E), (1 : ℝ) := by simp
        _ ≤ _ := Finset.prod_le_prod₀ (fun _ _ => zero_le_one) (fun ξ hξ => hcon ξ hξ)
    rw [← norm_prod, ← hprod] at h1
    exact absurd hLq (not_lt.mpr h1)
  obtain ⟨ξ, hξ, hlt⟩ := hex
  rw [mul_one] at hlt
  have hξL : ξ ^ L = 1 := (mem_nthRootsFinset hL 1).mp hξ
  have hξn : ‖ξ‖ = 1 := by
    have := congrArg norm hξL
    rw [norm_pow, norm_one] at this
    exact (pow_eq_one_iff_of_nonneg (norm_nonneg _) hL.ne').mp this
  refine ⟨ξ, ?_, hlt⟩
  rw [IsPrimitiveRoot.iff_def]
  refine ⟨hξL, fun l hl => ?_⟩
  have : ‖q ^ l - 1‖ < 1 := by
    have h2 := norm_pow_sub_pow_sub_one hq hξn l
    rw [hl] at h2
    exact lt_of_le_of_lt h2 hlt
  exact (qpow_small_iff hL hq hLq hmin l).mp this

end Exists

section Core1

variable {E : Type} [NormedField E] [IsUltrametricDist E]

theorem exists_cfg [IsAlgClosed E] {p : ℕ} (hp : p.Prime) (hpE : ‖(p : E)‖ = (p : ℝ)⁻¹)
    (q : E) (z : Fin 2 → E) (hq : ‖q‖ = 1) (hz : ∀ σ, ‖z σ‖ = 1) {L : ℕ} (hL : 0 < L)
    (hLq : ‖q ^ L - 1‖ < 1) (hmin : ∀ n, 0 < n → ‖q ^ n - 1‖ < 1 → L ≤ n) (hne : q ^ L ≠ 1) :
    ∃ c : Cfg E, c.q = q ∧ c.z = z ∧ c.L = L := by
  have hlt : ‖(p : E)‖ < 1 := by
    rw [hpE]; exact inv_lt_one_of_one_lt₀ (by exact_mod_cast hp.one_lt)
  have hLE : ‖(L : E)‖ = 1 :=
    norm_natCast_eq_one hp hlt (not_dvd_order hp hlt hq hLq hmin hL)
  obtain ⟨ω, hω, hωq⟩ := exists_omega hq hL hLE hLq hmin
  obtain ⟨μ, hμ⟩ := IsAlgClosed.exists_pow_nat_eq ((-1 : E) ^ (L + 1)) hL
  have hpos : 0 < ‖q ^ L - 1‖ := norm_pos_iff.mpr (sub_ne_zero.mpr hne)
  exact ⟨Cfg.mk q z L ω μ (Real.sqrt (‖q ^ L - 1‖)) hL hLE hq hz hLq hmin hω hωq hμ
    (Real.sqrt_pos.mpr hpos) ((Real.sqrt_lt_sqrt (norm_nonneg _) hLq).trans_eq Real.sqrt_one)
    (Real.sq_sqrt (norm_nonneg _)).symm, rfl, rfl, rfl⟩

end Core1

namespace Cfg

variable {E : Type} [NormedField E] [IsUltrametricDist E] (c : Cfg E)

theorem H_monic (h m : ℕ) : (Hpoly c.q c.z h m).Monic := by
  rw [c.Hpoly_eq]
  exact monic_prod_of_monic _ _ (fun x _ => monic_X_sub_C _)

theorem H_natDegree (h m : ℕ) : (Hpoly c.q c.z h m).natDegree = 2 * h := by
  rw [c.Hpoly_eq, natDegree_prod_of_monic _ _ (fun x _ => monic_X_sub_C _)]
  simp [rootsIdx, Finset.card_product]

theorem H_coeff_le (h m i : ℕ) : ‖(Hpoly c.q c.z h m).coeff i‖ ≤ 1 := by
  have h1 := (taylor_prod_clauses (E := E) zero_lt_one (rootsIdx h m) c.rootVal 0).1 i
  rw [← c.Hpoly_eq, taylor_zero] at h1
  have hp : ∏ x ∈ rootsIdx h m, max ‖(0 : E) - c.rootVal x‖ 1 = 1 := by
    apply Finset.prod_eq_one
    intro x _
    rw [zero_sub, norm_neg, rootVal, c.norm_root]; simp
  rw [hp] at h1
  simpa using h1

theorem P_coeff (h m i : ℕ) :
    (Tq c.q (Hpoly c.q c.z h m)).coeff i = c.q ^ tri i * (Hpoly c.q c.z h m).coeff i := by
  rw [Tq_eq_Tmul, coeff_Tmul]

theorem P_eval_le (h m j : ℕ) : ‖(Tq c.q (Hpoly c.q c.z h m)).eval (c.q ^ j)‖ ≤ 1 := by
  rw [eval_eq_sum_range]
  apply IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg zero_le_one
  intro i _
  rw [norm_mul, norm_pow, c.hqn j, P_coeff, norm_mul, c.hqn (tri i)]
  simp only [one_pow, mul_one, one_mul]
  exact c.H_coeff_le h m i

end Cfg

namespace Cfg

variable {E : Type} [NormedField E] [IsUltrametricDist E] (c : Cfg E)

theorem unit_diff {n i j : ℕ} (hn : n < c.L) (hij : i ≠ j) (hi : i ≤ n) (hj : j ≤ n) :
    ‖c.q ^ i - c.q ^ j‖ = 1 := by
  have key : ∀ a b : ℕ, a < b → b ≤ n → ‖c.q ^ b - c.q ^ a‖ = 1 := by
    intro a b hab hb
    have h1 : c.q ^ b - c.q ^ a = c.q ^ a * (c.q ^ (b - a) - 1) := by
      rw [mul_sub, ← pow_add, Nat.add_sub_cancel' hab.le]; ring
    rw [h1, norm_mul, c.hqn, one_mul]
    have h2 : ¬ ‖c.q ^ (b - a) - 1‖ < 1 := by
      rw [qpow_small_iff c.hL c.hq c.hLq c.hmin]
      intro hd
      have := Nat.le_of_dvd (by omega) hd
      omega
    have h3 : ‖c.q ^ (b - a) - 1‖ ≤ 1 := by
      refine (norm_sub_le_max' _ _).trans ?_
      rw [c.hqn, norm_one]; simp
    exact le_antisymm h3 (not_lt.mp h2)
  rcases lt_or_gt_of_ne hij with h | h
  · rw [norm_sub_rev]; exact key i j h hj
  · exact key j i h hi

theorem small_case (h m : ℕ) (hlt : 2 * h < c.L) :
    ∃ j, 1 ≤ ‖(Tq c.q (Hpoly c.q c.z h m)).eval (c.q ^ j)‖ := by
  set n := 2 * h with hn
  set P := Tq c.q (Hpoly c.q c.z h m) with hP
  have hinj : Set.InjOn (fun j => c.q ^ j) (Finset.range (n + 1)) := by
    intro i hi j hj hij
    by_contra hne
    have := c.unit_diff hlt hne (by simpa [Nat.lt_succ_iff] using hi)
      (by simpa [Nat.lt_succ_iff] using hj)
    simp only at hij
    rw [hij, sub_self, norm_zero] at this
    exact zero_ne_one this
  have hdeg : P.degree < ((Finset.range (n + 1)).card : WithBot ℕ) := by
    rw [Finset.card_range, degree_lt_iff_coeff_zero]
    intro k hk
    rw [hP, c.P_coeff]
    have : (Hpoly c.q c.z h m).coeff k = 0 :=
      coeff_eq_zero_of_natDegree_lt (by rw [c.H_natDegree]; omega)
    rw [this, mul_zero]
  have hlag := Lagrange.coeff_eq_sum (v := fun j => c.q ^ j) (s := Finset.range (n + 1)) hinj hdeg
  rw [Finset.card_range, Nat.add_sub_cancel] at hlag
  have hlead : ‖P.coeff n‖ = 1 := by
    rw [hP, c.P_coeff, norm_mul, c.hqn]
    have : (Hpoly c.q c.z h m).coeff n = 1 := by
      have := (c.H_monic h m).coeff_natDegree
      rwa [c.H_natDegree] at this
    rw [this]; simp
  obtain ⟨i, hi, hle⟩ := IsUltrametricDist.exists_norm_finsetSum_le_of_nonempty
    (⟨0, Finset.mem_range.mpr (by omega)⟩ : (Finset.range (n + 1)).Nonempty)
    (fun i => P.eval (c.q ^ i) / ∏ j ∈ (Finset.range (n + 1)).erase i, (c.q ^ i - c.q ^ j))
  refine ⟨i, ?_⟩
  rw [← hlag, hlead] at hle
  have hD : ‖∏ j ∈ (Finset.range (n + 1)).erase i, (c.q ^ i - c.q ^ j)‖ = 1 := by
    rw [norm_prod]
    apply Finset.prod_eq_one
    intro j hj
    have hji : j ≠ i := Finset.ne_of_mem_erase hj
    exact c.unit_diff hlt (Ne.symm hji) (by simpa [Nat.lt_succ_iff] using hi)
      (by simpa [Nat.lt_succ_iff] using Finset.mem_of_mem_erase hj)
  rw [norm_div, hD, div_one] at hle
  exact hle

end Cfg

theorem prod_dist (b j : ℕ) (hj : j ≤ b) :
    ∏ i ∈ (Finset.range (b + 1)).erase j, ((j - i) + (i - j)) =
      j.factorial * (b - j).factorial := by
  have hset : (Finset.range (b + 1)).erase j = Finset.range j ∪ Finset.Ico (j + 1) (b + 1) := by
    ext i; simp only [Finset.mem_erase, Finset.mem_range, Finset.mem_union, Finset.mem_Ico]; omega
  have hdisj : Disjoint (Finset.range j) (Finset.Ico (j + 1) (b + 1)) := by
    rw [Finset.disjoint_left]; intro i hi hi'
    simp only [Finset.mem_range, Finset.mem_Ico] at hi hi'; omega
  rw [hset, Finset.prod_union hdisj]
  have h1 : ∏ i ∈ Finset.range j, ((j - i) + (i - j)) = j.factorial := by
    rw [← Finset.prod_range_add_one_eq_factorial, ← Finset.prod_range_reflect]
    refine Finset.prod_congr rfl (fun i hi => ?_)
    have := Finset.mem_range.mp hi
    omega
  have h2 : ∏ i ∈ Finset.Ico (j + 1) (b + 1), ((j - i) + (i - j)) = (b - j).factorial := by
    rw [Finset.prod_Ico_eq_prod_range, ← Finset.prod_range_add_one_eq_factorial]
    have : b + 1 - (j + 1) = b - j := by omega
    rw [this]
    refine Finset.prod_congr rfl (fun i hi => ?_)
    omega
  rw [h1, h2]

section U

variable {E : Type} [NormedField E] [IsUltrametricDist E]

theorem norm_pow_sub_one_of_unit {U : E} (hU : ‖U - 1‖ < 1) {n : ℕ} (hn : ‖(n : E)‖ = 1) :
    ‖U ^ n - 1‖ = ‖U - 1‖ := by
  have hU1 : ‖U‖ ≤ 1 := by rw [norm_eq_one_of_sub_one_lt hU]
  rw [← geom_sum_mul, norm_mul]
  have hlt : ‖∑ i ∈ Finset.range n, (U ^ i - 1)‖ < 1 := by
    refine lt_of_le_of_lt (IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg
      (C := ‖U - 1‖) (norm_nonneg _) ?_) hU
    intro i _
    exact norm_pow_sub_one_le hU1 i
  have hs : ‖∑ i ∈ Finset.range n, U ^ i‖ = 1 := by
    have h1 : ∑ i ∈ Finset.range n, U ^ i = (n : E) + ∑ i ∈ Finset.range n, (U ^ i - 1) := by
      rw [Finset.sum_sub_distrib]; simp
    rw [h1, IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm]
    · rw [hn]; exact max_eq_left hlt.le
    · rw [hn]; exact hlt.ne'
  rw [hs, one_mul]

end U

namespace Cfg

variable {E : Type} [NormedField E] [IsUltrametricDist E] (c : Cfg E)

theorem hωne : c.ω ≠ 0 := by
  intro h; have := c.hωn; rw [h, norm_zero] at this; exact zero_ne_one this

theorem u_sub_one : ‖c.q / c.ω - 1‖ = c.ρ ^ 2 := by
  have h1 : ‖c.q / c.ω - 1‖ < 1 := by
    have : c.q / c.ω - 1 = (c.q - c.ω) / c.ω := by field_simp [c.hωne]
    rw [this, norm_div, c.hωn, div_one]; exact c.hωq
  have h2 : (c.q / c.ω) ^ c.L = c.q ^ c.L := by rw [div_pow, c.hω.pow_eq_one, div_one]
  have := norm_pow_sub_one_of_unit h1 c.hLE
  rw [h2, c.hτ] at this
  exact this.symm

theorem u_mul : c.q / c.ω * c.ω = c.q := by field_simp [c.hωne]

theorem Tq_factor (F : E[X]) :
    Tmul (fun k => (c.q / c.ω) ^ tri k) (Tmul (fun n => c.ω ^ tri n) F) = Tq c.q F := by
  rw [Tmul_Tmul, Tq_eq_Tmul]
  congr 1
  funext i
  rw [← mul_pow, c.u_mul]

theorem node_norm (hlte : ∀ n : ℕ, ‖(c.q ^ c.L) ^ n - 1‖ = c.ρ ^ 2 * ‖(n : E)‖) (r a b : ℕ) :
    ‖c.q ^ (r + c.L * a) - c.q ^ (r + c.L * b)‖ =
      c.ρ ^ 2 * ‖(((a - b) + (b - a) : ℕ) : E)‖ := by
  have key : ∀ x y : ℕ, x ≤ y →
      ‖c.q ^ (r + c.L * y) - c.q ^ (r + c.L * x)‖ = c.ρ ^ 2 * ‖((y - x : ℕ) : E)‖ := by
    intro x y hxy
    have h1 : c.q ^ (r + c.L * y) - c.q ^ (r + c.L * x) =
        c.q ^ (r + c.L * x) * ((c.q ^ c.L) ^ (y - x) - 1) := by
      rw [mul_sub, ← pow_mul, ← pow_add]
      have : r + c.L * x + c.L * (y - x) = r + c.L * y := by
        rw [add_assoc, ← mul_add, Nat.add_sub_cancel' hxy]
      rw [this]; ring
    rw [h1, norm_mul, c.hqn, one_mul, hlte]
  rcases le_total a b with hab | hab
  · rw [norm_sub_rev, key a b hab]
    have : a - b = 0 := by omega
    rw [this, zero_add]
  · rw [key b a hab]
    have : b - a = 0 := by omega
    rw [this, add_zero]

end Cfg

namespace Cfg

variable {E : Type} [NormedField E] [IsUltrametricDist E] [CharZero E] (c : Cfg E)

theorem big_case (hlte : ∀ n : ℕ, ‖(c.q ^ c.L) ^ n - 1‖ = c.ρ ^ 2 * ‖(n : E)‖) (h m : ℕ)
    (hh : 1 ≤ h) :
    ∃ j, (c.theta 0 * c.theta 1) ^ (2 * ((h + c.L - 1) / c.L)) *
        ‖(((2 * h).factorial : ℕ) : E)‖ ≤ ‖(Tq c.q (Hpoly c.q c.z h m)).eval (c.q ^ j)‖ := by
  obtain ⟨S, b, hS, hW, hlow, hup, hb⟩ := c.H_wtidx h m hh
  set u := c.q / c.ω with hu
  have hu1 : ‖u - 1‖ = c.ρ ^ 2 := c.u_sub_one
  have hu0 : ‖u‖ ≤ 1 := by
    rw [norm_eq_one_of_sub_one_lt (by rw [hu1]; nlinarith [c.hρ, c.hρ1])]
  have hWB := omega_transfer c.hL c.hLE c.hω c.hμ c.hρ (Hpoly c.q c.z h m) hW
  obtain ⟨hBd, hSt, r0, hr0, hAt⟩ := hWB
  set β : E := c.ω ^ r0 with hβ
  have hβn : ‖β‖ ≤ 1 := by rw [hβ, norm_pow, c.hωn]; simp
  have hTu := Tu_iso c.hρ c.hρ1 hS (u := u) (β := β) hu1.le hβn
    (Tmul (fun n => c.ω ^ tri n) (Hpoly c.q c.z h m)) (hBd r0 hr0) (hSt r0 hr0) hAt
  rw [c.Tq_factor] at hTu
  obtain ⟨hBd', hSt', hAt'⟩ := hTu
  set P := Tq c.q (Hpoly c.q c.z h m) with hP
  -- nodes
  set t : ℕ → E := fun j => c.q ^ (r0 + c.L * j) - β with ht
  have hnode : ∀ j, ‖t j‖ ≤ c.ρ ^ 2 := by
    intro j
    have h1 : c.q ^ (r0 + c.L * j) = β * u ^ (r0 + c.L * j) := by
      have : c.q ^ (r0 + c.L * j) = (u * c.ω) ^ (r0 + c.L * j) := by rw [hu, c.u_mul]
      have hωN : c.ω ^ (r0 + c.L * j) = β := by
        rw [pow_add, pow_mul, c.hω.pow_eq_one, one_pow, mul_one]
      rw [this, mul_pow, hωN]; ring
    have h2 : t j = β * (u ^ (r0 + c.L * j) - 1) := by
      rw [ht]; simp only; rw [h1]; ring
    rw [h2, norm_mul, hβ, norm_pow, c.hωn, one_pow, one_mul, ← hu1]
    exact norm_pow_sub_one_le hu0 _
  have hinj : Set.InjOn t (Finset.range (b + 1)) := by
    intro i _ j _ hij
    by_contra hne
    simp only [ht] at hij
    have h1 : c.q ^ (r0 + c.L * i) = c.q ^ (r0 + c.L * j) := sub_left_injective hij
    have h2 := c.node_norm hlte r0 i j
    rw [h1, sub_self, norm_zero] at h2
    have hpos : 0 < c.ρ ^ 2 := pow_pos c.hρ 2
    have h3 : ‖(((i - j) + (j - i) : ℕ) : E)‖ = 0 := by
      rcases mul_eq_zero.mp h2.symm with h | h
      · exact absurd h hpos.ne'
      · exact h
    have h4 : (((i - j) + (j - i) : ℕ) : E) = 0 := norm_eq_zero.mp h3
    have h5 : (i - j) + (j - i) = 0 := by exact_mod_cast h4
    omega
  have hint := interp_lower c.hρ c.hρ1 hS t (fun j _ => hnode j) hinj (taylor β P)
    hBd' hSt' hAt'
  obtain ⟨j, hj, hle⟩ := IsUltrametricDist.exists_norm_finsetSum_le_of_nonempty
    (⟨0, Finset.mem_range.mpr (Nat.succ_pos b)⟩ : (Finset.range (b + 1)).Nonempty)
    (fun j => (taylor β P).eval (t j) /
      ∏ i ∈ (Finset.range (b + 1)).erase j, (t j - t i))
  have hjb : j ≤ b := by simpa [Nat.lt_succ_iff] using hj
  rw [hint] at hle
  refine ⟨r0 + c.L * j, ?_⟩
  have hev : (taylor β P).eval (t j) = P.eval (c.q ^ (r0 + c.L * j)) := by
    rw [taylor_eval]; simp [ht]
  have hD : ‖∏ i ∈ (Finset.range (b + 1)).erase j, (t j - t i)‖ =
      (c.ρ ^ 2) ^ b * ‖(((j.factorial * (b - j).factorial : ℕ)) : E)‖ := by
    rw [norm_prod]
    have : ∀ i ∈ (Finset.range (b + 1)).erase j, ‖t j - t i‖ =
        c.ρ ^ 2 * ‖((((j - i) + (i - j) : ℕ)) : E)‖ := by
      intro i _
      have := c.node_norm hlte r0 j i
      rw [← this]
      simp only [ht]
      congr 1; ring
    rw [Finset.prod_congr rfl this, Finset.prod_mul_distrib, Finset.prod_const,
      Finset.card_erase_of_mem hj, Finset.card_range, Nat.add_sub_cancel, ← norm_prod,
      ← Nat.cast_prod, prod_dist b j hjb]
  rw [hev, norm_div, hD] at hle
  have hApos : 0 < ‖(((j.factorial * (b - j).factorial : ℕ)) : E)‖ := by
    apply norm_pos_iff.mpr
    exact_mod_cast (Nat.mul_pos (Nat.factorial_pos _) (Nat.factorial_pos _)).ne'
  have hρb : 0 < c.ρ ^ b := pow_pos c.hρ b
  have hDpos : 0 < (c.ρ ^ 2) ^ b * ‖(((j.factorial * (b - j).factorial : ℕ)) : E)‖ :=
    mul_pos (pow_pos (pow_pos c.hρ 2) b) hApos
  have h1 := (le_div_iff₀ hDpos).mp hle
  have hgb : ‖(taylor β P).coeff b‖ * c.ρ ^ b = S := hAt'
  have hA : ‖((b.factorial : ℕ) : E)‖ ≤ ‖(((j.factorial * (b - j).factorial : ℕ)) : E)‖ := by
    have := Nat.choose_mul_factorial_mul_factorial hjb
    have h2 : ((b.factorial : ℕ) : E) = (b.choose j : E) *
        (((j.factorial * (b - j).factorial : ℕ)) : E) := by
      rw [← this]; push_cast; ring
    rw [h2, norm_mul]
    calc ‖(b.choose j : E)‖ * ‖(((j.factorial * (b - j).factorial : ℕ)) : E)‖
        ≤ 1 * ‖(((j.factorial * (b - j).factorial : ℕ)) : E)‖ := by
          gcongr; exact IsUltrametricDist.norm_natCast_le_one E _
      _ = _ := one_mul _
  have hB : ‖(((2 * h).factorial : ℕ) : E)‖ ≤ ‖((b.factorial : ℕ) : E)‖ := by
    obtain ⟨k, hk⟩ := Nat.factorial_dvd_factorial hb
    rw [hk, Nat.cast_mul, norm_mul]
    calc ‖((b.factorial : ℕ) : E)‖ * ‖(k : E)‖ ≤ ‖((b.factorial : ℕ) : E)‖ * 1 := by
          gcongr; exact IsUltrametricDist.norm_natCast_le_one E _
      _ = _ := mul_one _
  have hSρ : S * S ≤ S * c.ρ ^ b := mul_le_mul_of_nonneg_left hup hS.le
  have h3 : ‖(taylor β P).coeff b‖ * ((c.ρ ^ 2) ^ b *
      ‖(((j.factorial * (b - j).factorial : ℕ)) : E)‖) =
      S * c.ρ ^ b * ‖(((j.factorial * (b - j).factorial : ℕ)) : E)‖ := by
    rw [← hgb, ← pow_mul, mul_comm 2 b, pow_mul, sq]; ring
  have hlow2 : ((c.theta 0 * c.theta 1) ^ ((h + c.L - 1) / c.L)) ^ 2 ≤ S * S := by
    rw [sq]; exact mul_le_mul hlow hlow (pow_pos (mul_pos (c.theta_pos 0) (c.theta_pos 1)) _).le hS.le
  calc (c.theta 0 * c.theta 1) ^ (2 * ((h + c.L - 1) / c.L)) *
        ‖(((2 * h).factorial : ℕ) : E)‖
      = ((c.theta 0 * c.theta 1) ^ ((h + c.L - 1) / c.L)) ^ 2 *
        ‖(((2 * h).factorial : ℕ) : E)‖ := by rw [mul_comm 2, pow_mul]
    _ ≤ (S * S) * ‖(((2 * h).factorial : ℕ) : E)‖ := by gcongr
    _ ≤ (S * c.ρ ^ b) * ‖(((j.factorial * (b - j).factorial : ℕ)) : E)‖ := by
        apply mul_le_mul hSρ (hB.trans hA) (norm_nonneg _) (by positivity)
    _ ≤ _ := by rw [← h3]; exact h1

end Cfg

section CoreE

variable {E : Type} [NormedField E] [IsUltrametricDist E] [IsAlgClosed E] [CharZero E]

theorem core_E {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hpE : ‖(p : E)‖ = (p : ℝ)⁻¹)
    (q : E) (z : Fin 2 → E) (hq : ‖q‖ = 1) (hz : ∀ σ, ‖z σ‖ = 1) {L : ℕ} (hL : 0 < L)
    (hLq : ‖q ^ L - 1‖ < 1) (hmin : ∀ n, 0 < n → ‖q ^ n - 1‖ < 1 → L ≤ n) (hne : q ^ L ≠ 1)
    (hdisc : ‖q ^ L - 1‖ ≤ ‖(p : E)‖) (h m : ℕ) (hh : 1 ≤ h) :
    (∀ j, ‖(Tq q (Hpoly q z h m)).eval (q ^ j)‖ ≤ 1) ∧
    (2 * h < L → ∃ j, 1 ≤ ‖(Tq q (Hpoly q z h m)).eval (q ^ j)‖) ∧
    (L ≤ 2 * h → ∃ j,
      (max (Real.sqrt ‖q ^ L - 1‖) ‖z 0 ^ L - (-1 : E) ^ (L + 1)‖ *
        max (Real.sqrt ‖q ^ L - 1‖) ‖z 1 ^ L - (-1 : E) ^ (L + 1)‖) ^ (2 * ((h + L - 1) / L)) *
        ‖(((2 * h).factorial : ℕ) : E)‖ ≤ ‖(Tq q (Hpoly q z h m)).eval (q ^ j)‖) := by
  obtain ⟨c, hcq, hcz, hcL⟩ := exists_cfg hp hpE q z hq hz hL hLq hmin hne
  subst hcL
  subst hcq
  subst hcz
  have hρ : c.ρ = Real.sqrt ‖c.q ^ c.L - 1‖ := by
    rw [c.hτ]; exact (Real.sqrt_sq c.hρ.le).symm
  refine ⟨c.P_eval_le h m, fun hlt => c.small_case h m hlt, fun hle => ?_⟩
  have hlte : ∀ n : ℕ, ‖(c.q ^ c.L) ^ n - 1‖ = c.ρ ^ 2 * ‖(n : E)‖ := by
    intro n
    rw [lte hp hp2 hpE (U := c.q ^ c.L) hdisc n, c.hτ]
  have := c.big_case hlte h m hh
  unfold Cfg.theta at this
  rw [hρ] at this
  exact this

end CoreE

theorem coeff_Tq {K : Type} [Field K] (q : K) (f : K[X]) (n : ℕ) :
    (Tq q f).coeff n = q ^ tri n * f.coeff n := by
  rw [Tq_eq_Tmul, coeff_Tmul]

theorem Tq_map {K E : Type} [Field K] [Field E] (φ : K →+* E) (q : K) (f : K[X]) :
    (Tq q f).map φ = Tq (φ q) (f.map φ) := by
  ext n
  rw [coeff_map, coeff_Tq, coeff_Tq, coeff_map, map_mul, map_pow]

theorem Hpoly_map {K E : Type} [Field K] [Field E] (φ : K →+* E) (q : K) (z : Fin 2 → K)
    (h m : ℕ) : (Hpoly q z h m).map φ = Hpoly (φ q) (fun s => φ (z s)) h m := by
  unfold Hpoly
  rw [Polynomial.map_prod]
  refine Finset.prod_congr rfl (fun s _ => ?_)
  rw [Polynomial.map_prod]
  refine Finset.prod_congr rfl (fun k _ => ?_)
  simp [map_div₀, map_pow]

theorem eval_Tq_map {K E : Type} [Field K] [Field E] (φ : K →+* E) (q : K) (z : Fin 2 → K)
    (h m j : ℕ) :
    φ ((Tq q (Hpoly q z h m)).eval (q ^ j)) =
      (Tq (φ q) (Hpoly (φ q) (fun s => φ (z s)) h m)).eval ((φ q) ^ j) := by
  rw [← Hpoly_map, ← Tq_map, eval_map, ← map_pow, eval₂_at_apply]

theorem val_le_of_norm_ge {K : Type} [NormedField K] {p : ℕ} (hp : 1 < p) {x : K} {B : ℝ}
    (h : (p : ℝ) ^ (-B) ≤ ‖x‖) : val p x ≤ ((B : ℝ) : EReal) := by
  have hp' : (1 : ℝ) < p := by exact_mod_cast hp
  have hpos : 0 < ‖x‖ := lt_of_lt_of_le (Real.rpow_pos_of_pos (by linarith) _) h
  have hx : x ≠ 0 := norm_pos_iff.mp hpos
  unfold val
  rw [if_neg hx]
  rw [EReal.coe_le_coe_iff]
  have := (Real.le_logb_iff_rpow_le hp' hpos).mpr h
  linarith

theorem val_nonneg_of_norm_le {K : Type} [NormedField K] {p : ℕ} (hp : 1 < p) {x : K}
    (h : ‖x‖ ≤ 1) : 0 ≤ val p x := by
  have hp' : (1 : ℝ) < p := by exact_mod_cast hp
  unfold val
  by_cases hx : x = 0
  · rw [if_pos hx]; exact le_top
  · rw [if_neg hx]
    rw [← EReal.coe_zero, EReal.coe_le_coe_iff]
    have hpos : 0 < ‖x‖ := norm_pos_iff.mpr hx
    have := Real.logb_nonpos hp' hpos.le h
    linarith

theorem val_le_zero_of_one_le {K : Type} [NormedField K] {p : ℕ} (hp : 1 < p) {x : K}
    (h : 1 ≤ ‖x‖) : val p x ≤ 0 := by
  have hp' : (1 : ℝ) < p := by exact_mod_cast hp
  have hx : x ≠ 0 := norm_pos_iff.mp (lt_of_lt_of_le one_pos h)
  unfold val
  rw [if_neg hx, ← EReal.coe_zero, EReal.coe_le_coe_iff]
  have := Real.logb_nonneg hp' h
  linarith

theorem R_sqrt {p : ℕ} (hp : 1 < p) {τ : ℝ} (hτ : 0 < τ) :
    Real.sqrt τ = (p : ℝ) ^ (-(-Real.logb p τ / 2)) := by
  have hp' : (1 : ℝ) < p := by exact_mod_cast hp
  rw [Real.sqrt_eq_rpow]
  have : -(-Real.logb p τ / 2) = Real.logb p τ * (1 / 2) := by ring
  rw [this, Real.rpow_mul (by linarith), Real.rpow_logb (by linarith) hp'.ne' hτ]

theorem R_theta {K : Type} [NormedField K] {p : ℕ} (hp : 1 < p) {τ : ℝ} (hτ : 0 < τ) (x : K) :
    max (Real.sqrt τ) ‖x‖ = (p : ℝ) ^ (-(truncVal p (-Real.logb p τ / 2) x)) := by
  have hp' : (1 : ℝ) < p := by exact_mod_cast hp
  unfold truncVal
  by_cases hx : x = 0
  · rw [if_pos hx, hx, norm_zero, R_sqrt hp hτ]
    exact max_eq_left (Real.rpow_nonneg (by linarith) _)
  · rw [if_neg hx, R_sqrt hp hτ]
    have hpos : 0 < ‖x‖ := norm_pos_iff.mpr hx
    have hx' : ‖x‖ = (p : ℝ) ^ (-(-Real.logb p ‖x‖)) := by
      rw [neg_neg, Real.rpow_logb (by linarith) hp'.ne' hpos]
    rw [← max_neg_neg]
    rw [(Real.monotone_rpow_of_base_ge_one hp'.le).map_max]
    rw [← hx']

theorem R_fact {E : Type} [NormedField E] [IsUltrametricDist E] {p : ℕ} (hp : p.Prime)
    (hpE : ‖(p : E)‖ = (p : ℝ)⁻¹) {n : ℕ} (hn : n ≠ 0) :
    ‖(n : E)‖ = (p : ℝ) ^ (-(padicValNat p n : ℝ)) := by
  have : Fact p.Prime := ⟨hp⟩
  have hlt : ‖(p : E)‖ < 1 := by
    rw [hpE]; exact inv_lt_one_of_one_lt₀ (by exact_mod_cast hp.one_lt)
  obtain ⟨e, n', hn', rfl⟩ := Nat.exists_eq_pow_mul_and_not_dvd hn p hp.ne_one
  have hn'0 : n' ≠ 0 := by rintro rfl; exact hn' (dvd_zero p)
  have hv : padicValNat p (p ^ e * n') = e := by
    rw [padicValNat.mul (pow_ne_zero _ hp.ne_zero) hn'0, padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd hn', add_zero]
  rw [hv, Nat.cast_mul, Nat.cast_pow, norm_mul, norm_pow, hpE,
    norm_natCast_eq_one hp hlt hn', mul_one, Real.rpow_neg (by positivity), Real.rpow_natCast,
    inv_pow]

theorem ceil_ge {h L : ℕ} (hh : 1 ≤ h) (hL : 0 < L) : (h + L - 1) / L ≤ ⌈(h : ℝ) / L⌉₊ := by
  have h1 : (h + L - 1) / L = (h - 1) / L + 1 := by
    rw [show h + L - 1 = (h - 1) + L by omega, Nat.add_div_right _ hL]
  rw [h1, Nat.succ_le_iff, Nat.lt_ceil]
  have hLr : (0 : ℝ) < L := by exact_mod_cast hL
  rw [lt_div_iff₀ hLr]
  have : ((h - 1) / L) * L ≤ h - 1 := Nat.div_mul_le_self _ _
  have h2 : (((h - 1) / L * L : ℕ) : ℝ) < h := by
    exact_mod_cast (by omega : (h - 1) / L * L < h)
  push_cast at h2
  exact h2

theorem final_of_embed {K E : Type} [NormedField K] [NormedField E] [IsUltrametricDist E]
    [IsAlgClosed E] [CharZero E] (φ : K →+* E) (hφ : ∀ x, ‖φ x‖ = ‖x‖)
    {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hpE : ‖(p : E)‖ = (p : ℝ)⁻¹)
    (hK : ∀ x : K, x ≠ 0 → ∃ n : ℤ, ‖x‖ = (p : ℝ) ^ n)
    (q : K) (z : Fin 2 → K) (h m : ℕ) (hq : ‖q‖ = 1) (hz0 : ‖z 0‖ = 1) (hz1 : ‖z 1‖ = 1)
    (hnr : ∀ n : ℕ, 0 < n → q ^ n ≠ 1) (hh : 1 ≤ h) (L : ℕ)
    (hL : IsLeast {n : ℕ | 0 < n ∧ ‖q ^ n - 1‖ < 1} L) :
    (2 * h < L → valJ p q z h m = 0) ∧
    (L ≤ 2 * h → valJ p q z h m ≤
        (((2 * (⌈(h : ℝ) / L⌉₊ : ℝ) *
            (truncVal p (-Real.logb p ‖q ^ L - 1‖ / 2) (z 0 ^ L - (-1) ^ (L + 1)) +
              truncVal p (-Real.logb p ‖q ^ L - 1‖ / 2) (z 1 ^ L - (-1) ^ (L + 1))) +
          (padicValNat p (2 * h).factorial : ℝ)) : ℝ) : EReal)) := by
  have hp1 : 1 < p := hp.one_lt
  have hp1' : (1 : ℝ) < p := by exact_mod_cast hp1
  obtain ⟨⟨hLpos, hLq⟩, hLmin⟩ := hL
  have hmin : ∀ n, 0 < n → ‖q ^ n - 1‖ < 1 → L ≤ n := fun n hn h' => hLmin ⟨hn, h'⟩
  have hnorm : ∀ n : ℕ, ‖φ q ^ n - 1‖ = ‖q ^ n - 1‖ := by
    intro n; rw [← hφ, map_sub, map_pow, map_one]
  set z' : Fin 2 → E := fun s => φ (z s) with hz'
  have hz'n : ∀ σ, ‖z' σ‖ = 1 := by
    intro σ; simp only [hz', hφ]; fin_cases σ
    · exact hz0
    · exact hz1
  have hq' : ‖φ q‖ = 1 := by rw [hφ, hq]
  have hne : φ q ^ L ≠ 1 := by
    intro hcon
    apply hnr L hLpos
    apply φ.injective
    rw [map_pow, map_one]; exact hcon
  have hτpos : 0 < ‖q ^ L - 1‖ := norm_pos_iff.mpr (sub_ne_zero.mpr (hnr L hLpos))
  have hdisc : ‖φ q ^ L - 1‖ ≤ ‖(p : E)‖ := by
    rw [hnorm, hpE]
    obtain ⟨n, hn⟩ := hK (q ^ L - 1) (norm_pos_iff.mp hτpos)
    rw [hn]
    have hn0 : n < 0 := by
      by_contra hcon
      have := one_le_zpow₀ hp1'.le (not_lt.mp hcon)
      rw [← hn] at this
      exact absurd hLq (not_lt.mpr this)
    calc (p : ℝ) ^ n ≤ (p : ℝ) ^ (-1 : ℤ) := zpow_le_zpow_right₀ hp1'.le (by omega)
      _ = (p : ℝ)⁻¹ := zpow_neg_one _
  obtain ⟨hA, hB, hC⟩ := core_E hp hp2 hpE (φ q) z' hq' hz'n hLpos
    (by rw [hnorm]; exact hLq) (fun n hn h' => hmin n hn (by rwa [hnorm] at h')) hne hdisc h m hh
  have hval : ∀ j, ‖(Tq (φ q) (Hpoly (φ q) z' h m)).eval ((φ q) ^ j)‖ =
      ‖(Tq q (Hpoly q z h m)).eval (q ^ j)‖ := by
    intro j; rw [← eval_Tq_map φ q z h m j, hφ]
  constructor
  · intro hlt
    unfold valJ
    apply le_antisymm
    · obtain ⟨j, hj⟩ := hB hlt
      rw [hval] at hj
      exact (iInf_le _ j).trans (val_le_zero_of_one_le hp1 hj)
    · refine le_iInf fun j => val_nonneg_of_norm_le hp1 ?_
      have := hA j
      rwa [hval] at this
  · intro hle
    obtain ⟨j, hj⟩ := hC hle
    rw [hval] at hj
    -- rewrite the norms in the left-hand side
    have hnz : ∀ σ : Fin 2, ‖z' σ ^ L - (-1 : E) ^ (L + 1)‖ = ‖z σ ^ L - (-1 : K) ^ (L + 1)‖ := by
      intro σ
      rw [← hφ]
      simp [hz']
    have hτ : ‖φ q ^ L - 1‖ = ‖q ^ L - 1‖ := hnorm L
    rw [hτ, hnz 0, hnz 1] at hj
    have hτ1 : ‖q ^ L - 1‖ < 1 := hLq
    have hθ1 : ∀ σ : Fin 2, max (Real.sqrt ‖q ^ L - 1‖) ‖z σ ^ L - (-1 : K) ^ (L + 1)‖ ≤ 1 := by
      intro σ
      refine max_le ?_ ?_
      · exact (Real.sqrt_lt_sqrt (norm_nonneg _) hτ1).le.trans_eq Real.sqrt_one
      · rw [← hnz σ]
        refine (norm_sub_le_max' _ _).trans ?_
        rw [norm_pow, hz'n, norm_pow, norm_neg, norm_one]; simp
    have hθpos : ∀ σ : Fin 2, 0 ≤ max (Real.sqrt ‖q ^ L - 1‖) ‖z σ ^ L - (-1 : K) ^ (L + 1)‖ :=
      fun σ => le_trans (Real.sqrt_nonneg _) (le_max_left _ _)
    have hR : ∀ σ : Fin 2, max (Real.sqrt ‖q ^ L - 1‖) ‖z σ ^ L - (-1 : K) ^ (L + 1)‖ =
        (p : ℝ) ^ (-(truncVal p (-Real.logb p ‖q ^ L - 1‖ / 2) (z σ ^ L - (-1) ^ (L + 1)))) :=
      fun σ => R_theta hp1 hτpos _
    have hfact : ‖(((2 * h).factorial : ℕ) : E)‖ = (p : ℝ) ^ (-(padicValNat p (2 * h).factorial : ℝ)) :=
      R_fact hp hpE (Nat.factorial_ne_zero _)
    rw [hfact] at hj
    set a0 := truncVal p (-Real.logb p ‖q ^ L - 1‖ / 2) (z 0 ^ L - (-1 : K) ^ (L + 1)) with ha0
    set a1 := truncVal p (-Real.logb p ‖q ^ L - 1‖ / 2) (z 1 ^ L - (-1 : K) ^ (L + 1)) with ha1
    set v : ℝ := (padicValNat p (2 * h).factorial : ℝ) with hv
    set c : ℕ := ⌈(h : ℝ) / L⌉₊ with hc
    have hpp : (0 : ℝ) < p := by linarith
    unfold valJ
    refine (iInf_le _ j).trans ?_
    refine val_le_of_norm_ge hp1 (B := 2 * (c : ℝ) * (a0 + a1) + v) ?_
    have hprod : (max (Real.sqrt ‖q ^ L - 1‖) ‖z 0 ^ L - (-1 : K) ^ (L + 1)‖ *
        max (Real.sqrt ‖q ^ L - 1‖) ‖z 1 ^ L - (-1 : K) ^ (L + 1)‖) ≤ 1 := by
      calc _ ≤ 1 * 1 := mul_le_mul (hθ1 0) (hθ1 1) (hθpos 1) zero_le_one
        _ = 1 := one_mul 1
    have hc' : (h + L - 1) / L ≤ c := ceil_ge hh hLpos
    have h1 : (max (Real.sqrt ‖q ^ L - 1‖) ‖z 0 ^ L - (-1 : K) ^ (L + 1)‖ *
        max (Real.sqrt ‖q ^ L - 1‖) ‖z 1 ^ L - (-1 : K) ^ (L + 1)‖) ^ (2 * c) =
        (p : ℝ) ^ (-(2 * (c : ℝ) * (a0 + a1))) := by
      rw [hR 0, hR 1, ← Real.rpow_add hpp, ← Real.rpow_natCast, ← Real.rpow_mul hpp.le]
      congr 1
      push_cast
      ring
    calc (p : ℝ) ^ (-(2 * (c : ℝ) * (a0 + a1) + v))
        = (p : ℝ) ^ (-(2 * (c : ℝ) * (a0 + a1))) * (p : ℝ) ^ (-v) := by
          rw [neg_add, Real.rpow_add hpp]
      _ = (max (Real.sqrt ‖q ^ L - 1‖) ‖z 0 ^ L - (-1 : K) ^ (L + 1)‖ *
          max (Real.sqrt ‖q ^ L - 1‖) ‖z 1 ^ L - (-1 : K) ^ (L + 1)‖) ^ (2 * c) *
          (p : ℝ) ^ (-v) := by rw [h1]
      _ ≤ (max (Real.sqrt ‖q ^ L - 1‖) ‖z 0 ^ L - (-1 : K) ^ (L + 1)‖ *
          max (Real.sqrt ‖q ^ L - 1‖) ‖z 1 ^ L - (-1 : K) ^ (L + 1)‖) ^ (2 * ((h + L - 1) / L)) *
          (p : ℝ) ^ (-v) := by
          apply mul_le_mul_of_nonneg_right _ (Real.rpow_nonneg hpp.le _)
          exact pow_le_pow_of_le_one (mul_nonneg (hθpos 0) (hθpos 1)) hprod (by omega)
      _ ≤ _ := hj

theorem claim : statement := by
  intro p hpf hp2 K _ _ _ _ hK q z h m hq hz0 hz1 hnr hh L hL
  have hp : p.Prime := hpf.out
  have : CompleteSpace K := FiniteDimensional.complete ℚ_[p] K
  have : CharZero K := charZero_of_injective_algebraMap (algebraMap ℚ_[p] K).injective
  have hpK : ‖(p : K)‖ = (p : ℝ)⁻¹ := by
    have : (p : K) = algebraMap ℚ_[p] K (p : ℚ_[p]) := by simp
    rw [this, norm_algebraMap', Padic.norm_p]
  letI : NontriviallyNormedField K :=
    { (inferInstance : NormedField K) with
      non_trivial := ⟨(p : K)⁻¹, by
        rw [norm_inv, hpK, inv_inv]; exact_mod_cast hp.one_lt⟩ }
  letI : NormedField (AlgebraicClosure K) := spectralNorm.normedField K (AlgebraicClosure K)
  have : CharZero (AlgebraicClosure K) :=
    charZero_of_injective_algebraMap (algebraMap K (AlgebraicClosure K)).injective
  have hφ : ∀ x : K, ‖algebraMap K (AlgebraicClosure K) x‖ = ‖x‖ :=
    fun x => spectralNorm_extends (K := K) (L := AlgebraicClosure K) x
  have : IsUltrametricDist (AlgebraicClosure K) :=
    IsUltrametricDist.isUltrametricDist_of_isNonarchimedean_norm
      (fun x y => isNonarchimedean_spectralNorm (K := K) (L := AlgebraicClosure K) x y)
  have hpE : ‖(p : AlgebraicClosure K)‖ = (p : ℝ)⁻¹ := by
    have : (p : AlgebraicClosure K) = algebraMap K (AlgebraicClosure K) (p : K) := by simp
    rw [this, hφ, hpK]
  exact final_of_embed (E := AlgebraicClosure K) (algebraMap K (AlgebraicClosure K)) hφ hp hp2 hpE
    hK q z h m hq hz0 hz1 hnr hh L hL

end Collatz.L3679
