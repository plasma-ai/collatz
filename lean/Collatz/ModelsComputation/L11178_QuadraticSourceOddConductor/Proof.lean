/-
Collatz/ModelsComputation/L11178_QuadraticSourceOddConductor/Proof.lean -- proof of
claim L11178.

Wiki claim: wiki/theory/models_computation/L11178_quadratic_source_odd_conductor (see
Statement.lean for the statement transcription; the card's _proof.md page carries the
prose proof this module renders).

Proof route:

* Unique minimum assignments: a determinant whose entry valuations have a unique
  minimum-cost permutation has exactly that valuation (`det_val`); the Monge mixed
  differences of the 2-adic and 3-adic costs single out the reversing permutation
  (`rev_unique_min`, `det2_minor`) and the identity (`id_unique_min`, `det3_minor`).
* Deposits: the closed form of `h_k` gives `v2(h_k) = 38k + E_k` and
  `v3(h_k) = -30k - E_k - 15` (`hk_form`, `v2_hk`, `v3_hk`), hence 2-adic
  summability of `S` and the reindexed tail series for `Lambda` (`LamQ_hasSum`).
* Binary pivot: the Cramer vectors on the leftmost `n` columns are 2-integral and
  span the rational kernel (`kap_rowdot`, `decomp`); the tail of `Lambda(g^(j))` has
  the unique minimum `t = n`, so `v2(Lambda) >= nu` on `Gamma` with equality exactly
  for odd `lambda_n` (`v2_Lam_gamma`, `nuZ_eq`, `lam_part`). Clearing odd
  denominators gives the odd coset and the rank of `Gamma` (`exists_y2`,
  `odd_coset`, `finrank_ker`).
* Binary image: `v2(U(g^(j))) = -10 L_j` (`v2_U_gv`) and the identity
  `27U xi + 35U + cV = -c Lambda` (`xi_id`) give the 2-adic bounds, the congruence
  and the determinant of the directions `g^(d), g^(n)` (`v2_cong`, `elems2`).
* Ternary pivot: the Cramer vectors on the rightmost `n` columns have corrections
  of valuation at least `30(k-j)` (`v3_M3_ge`, `v3_w3_piv`, `decomp3`); the last
  deposit minimizes `H_(J+j)` (`v3_H`, `eta3_bounds`), giving `v3(V) >= -D3+7` on
  `Gamma` with the extremal free directions `0` and `m` (`v3_V_ker`, `elems3`).
* Denominator and lattice: the image lies in `Z[1/6]` (`IsS_img`, `int_of_IsS`),
  so `2^D2 3^D3` is the least common denominator (`denom_least`); the index of a
  rank-two lattice divides every determinant and equals one (`index_facts`), which
  gives both index exponents, the content prime to 6 and the local descriptions over
  `Z_2` and `Z_3` (`lattice_core`); the rank of the rational image is read off the
  same determinant (`rank_two`).
-/
import Collatz.ModelsComputation.L11178_QuadraticSourceOddConductor.Statement
import Mathlib

namespace Collatz.L11178

open Finset

theorem val_prod_eq {K : Type} [Field K] (v : AddValuation K (WithTop ℤ)) {ι : Type}
    (s : Finset ι) (f : ι → K) (c : ι → ℤ) (h : ∀ i ∈ s, v (f i) = c i) :
    v (∏ i ∈ s, f i) = ((∑ i ∈ s, c i : ℤ) : WithTop ℤ) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.prod_insert ha, Finset.sum_insert ha, v.map_mul, h a (mem_insert_self a s),
      ih (fun i hi => h i (mem_insert_of_mem hi))]
    push_cast; rfl

theorem det_val {K : Type} [Field K] (v : AddValuation K (WithTop ℤ)) {m : ℕ}
    (M : Matrix (Fin m) (Fin m) K) (cost : Fin m → Fin m → ℤ)
    (hM : ∀ i j, v (M i j) = cost i j) (σ0 : Equiv.Perm (Fin m))
    (hmin : ∀ σ : Equiv.Perm (Fin m), σ ≠ σ0 →
      ∑ i, cost i (σ0 i) < ∑ i, cost i (σ i)) :
    v M.det = ((∑ i, cost i (σ0 i) : ℤ) : WithTop ℤ) := by
  classical
  rw [← Matrix.det_transpose, Matrix.det_apply]
  have hterm : ∀ σ : Equiv.Perm (Fin m),
      v (Equiv.Perm.sign σ • ∏ i, M.transpose (σ i) i) =
        ((∑ i, cost i (σ i) : ℤ) : WithTop ℤ) := by
    intro σ
    have h1 : v (Equiv.Perm.sign σ • ∏ i, M.transpose (σ i) i)
        = v (∏ i, M.transpose (σ i) i) := by
      rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> simp [h]
    rw [h1]
    exact val_prod_eq v univ (fun i => M.transpose (σ i) i) (fun i => cost i (σ i))
      (fun i _ => hM _ _)
  rw [← Finset.add_sum_erase univ _ (mem_univ σ0)]
  have h0 := hterm σ0
  have hrest : ((∑ i, cost i (σ0 i) + 1 : ℤ) : WithTop ℤ) ≤
      v (∑ σ ∈ univ.erase σ0, Equiv.Perm.sign σ • ∏ i, M.transpose (σ i) i) := by
    apply AddValuation.map_le_sum
    intro σ hσ
    rw [hterm σ]
    exact_mod_cast hmin σ (ne_of_mem_erase hσ)
  rw [AddValuation.map_add_eq_of_lt_left, h0]
  rw [h0]
  refine lt_of_lt_of_le ?_ hrest
  exact_mod_cast Int.lt_succ _

theorem eq_rev_of_strictAnti {m : ℕ} (σ : Equiv.Perm (Fin m)) (h : StrictAnti σ) :
    σ = Fin.revPerm := by
  have h1 : StrictMono (fun i => Fin.rev (σ i)) := fun a b hab => by
    simpa using h hab
  let f : Fin m ≃o Fin m :=
    StrictMono.orderIsoOfSurjective (fun i => Fin.rev (σ i)) h1
      (fun y => ⟨σ.symm (Fin.rev y), by simp⟩)
  have : f = OrderIso.refl _ := Subsingleton.elim _ _
  refine Equiv.ext fun i => ?_
  have h2 : Fin.rev (σ i) = i := by
    have := congrArg (fun g : Fin m ≃o Fin m => g i) this
    exact this
  have h3 := congrArg Fin.rev h2
  simpa using h3

theorem sum_swap_lt {m : ℕ} (c : Fin m → Fin m → ℤ) (σ : Equiv.Perm (Fin m))
    {i i' : Fin m} (hne : i ≠ i')
    (h : c i (σ i') + c i' (σ i) < c i (σ i) + c i' (σ i')) :
    ∑ k, c k ((σ * Equiv.swap i i') k) < ∑ k, c k (σ k) := by
  classical
  have key : ∀ g : Fin m → ℤ, ∑ k, g k = g i + g i' + ∑ k ∈ (univ.erase i).erase i', g k := by
    intro g
    rw [← Finset.add_sum_erase univ g (mem_univ i), ← Finset.add_sum_erase (univ.erase i) g
      (mem_erase.2 ⟨hne.symm, mem_univ i'⟩)]
    ring
  rw [key (fun k => c k ((σ * Equiv.swap i i') k)), key (fun k => c k (σ k))]
  have hr : ∑ k ∈ (univ.erase i).erase i', c k ((σ * Equiv.swap i i') k)
      = ∑ k ∈ (univ.erase i).erase i', c k (σ k) := by
    apply Finset.sum_congr rfl
    intro k hk
    have hk1 := ne_of_mem_erase hk
    have hk2 := ne_of_mem_erase (mem_of_mem_erase hk)
    simp [Equiv.swap_apply_of_ne_of_ne hk2 hk1]
  rw [hr]
  simp [Equiv.swap_apply_left, Equiv.swap_apply_right]
  linarith

theorem strictAnti_of_min {m : ℕ} (c : Fin m → Fin m → ℤ)
    (hc : ∀ i i' j j' : Fin m, i < i' → j < j' → c i j' + c i' j < c i j + c i' j')
    (σ : Equiv.Perm (Fin m)) (hσ : ∀ τ : Equiv.Perm (Fin m), ∑ k, c k (σ k) ≤ ∑ k, c k (τ k)) :
    StrictAnti σ := by
  intro a b hab
  by_contra hcon
  have hle : σ a < σ b := lt_of_le_of_ne (not_lt.1 hcon) (fun h => hab.ne (σ.injective h))
  have := sum_swap_lt c σ hab.ne (hc a b _ _ hab hle)
  exact absurd (hσ _) (not_le.2 this)

theorem rev_unique_min {m : ℕ} (c : Fin m → Fin m → ℤ)
    (hc : ∀ i i' j j' : Fin m, i < i' → j < j' → c i j' + c i' j < c i j + c i' j')
    (σ : Equiv.Perm (Fin m)) (hσ : σ ≠ Fin.revPerm) :
    ∑ i, c i (Fin.revPerm i) < ∑ i, c i (σ i) := by
  classical
  obtain ⟨σ0, -, hσ0⟩ := Finset.exists_min_image (univ : Finset (Equiv.Perm (Fin m)))
    (fun τ => ∑ k, c k (τ k)) ⟨1, mem_univ _⟩
  have h0 : σ0 = Fin.revPerm := eq_rev_of_strictAnti _
    (strictAnti_of_min c hc σ0 (fun τ => hσ0 τ (mem_univ _)))
  subst h0
  refine lt_of_le_of_ne (hσ0 σ (mem_univ _)) (fun heq => hσ ?_)
  exact eq_rev_of_strictAnti _ (strictAnti_of_min c hc σ (fun τ => by
    rw [← heq]; exact hσ0 τ (mem_univ _)))

theorem five_dvd_P (k : ℕ) : ∃ N : ℤ, 5 * N = -51 * 3 ^ (3 * k + 15) + 7 * 2 ^ (5 * k + 28) := by
  induction k with
  | zero => exact ⟨(-51 * 3 ^ 15 + 7 * 2 ^ 28) / 5, by norm_num⟩
  | succ k ih =>
    obtain ⟨N, hN⟩ := ih
    refine ⟨32 * N + 51 * 3 ^ (3 * k + 15), ?_⟩
    have e1 : (3 : ℤ) ^ (3 * (k + 1) + 15) = 27 * 3 ^ (3 * k + 15) := by ring
    have e2 : (2 : ℤ) ^ (5 * (k + 1) + 28) = 32 * 2 ^ (5 * k + 28) := by ring
    rw [e1, e2]
    linarith

theorem hk_form (ε : ℕ → Bool) (k : ℕ) :
    ∃ N : ℤ, ¬ (2 : ℤ) ∣ N ∧ ¬ (3 : ℤ) ∣ N ∧
      hk ε k = 2 ^ (38 * k + bigE ε k) * (N : ℚ) / 3 ^ (30 * k + bigE ε k + 15) := by
  obtain ⟨N, hN⟩ := five_dvd_P k
  refine ⟨N, ?_, ?_, ?_⟩
  · intro h
    have h5 : (2 : ℤ) ∣ 5 * N := Dvd.dvd.mul_left h 5
    rw [hN] at h5
    have : (2 : ℤ) ∣ 51 * 3 ^ (3 * k + 15) := by
      have h7 : (2 : ℤ) ∣ 7 * 2 ^ (5 * k + 28) := Dvd.dvd.mul_left (dvd_pow_self 2 (by omega)) 7
      have := dvd_sub h5 h7
      simpa using this
    have h2 := Int.prime_two.dvd_mul.1 this
    rcases h2 with h2 | h2
    · omega
    · have := Int.prime_two.dvd_of_dvd_pow h2
      omega
  · intro h
    have h5 : (3 : ℤ) ∣ 5 * N := Dvd.dvd.mul_left h 5
    rw [hN] at h5
    have h51 : (3 : ℤ) ∣ -51 * 3 ^ (3 * k + 15) :=
      Dvd.dvd.mul_right (by norm_num) _
    have : (3 : ℤ) ∣ 7 * 2 ^ (5 * k + 28) := by
      have := dvd_sub h5 h51
      simpa using this
    have h3 := Int.prime_three.dvd_mul.1 this
    rcases h3 with h3 | h3
    · omega
    · have := Int.prime_three.dvd_of_dvd_pow h3
      omega
  · have hN' : (5 : ℚ) * N = -51 * 3 ^ (3 * k + 15) + 7 * 2 ^ (5 * k + 28) := by
      exact_mod_cast hN
    simp only [hk, c0, c1, z1, z0]
    have hN2 : (N : ℚ) = (-51 * 3 ^ (3 * k + 15) + 7 * 2 ^ (5 * k + 28)) / 5 := by
      rw [eq_div_iff (by norm_num)]; linarith
    rw [hN2]
    have a27 : (27 : ℚ) ^ k = 3 ^ (3 * k) := by rw [pow_mul]; norm_num
    have b32 : (32 : ℚ) ^ k = 2 ^ (5 * k) := by rw [pow_mul]; norm_num
    simp only [div_pow, mul_pow, ← pow_mul, a27, b32]
    field_simp
    ring

section valuation

variable (p : ℕ) [hp : Fact p.Prime]

/-- The additive `p`-adic valuation on `ℚ_[p]`. -/
noncomputable abbrev vv : AddValuation ℚ_[p] (WithTop ℤ) := Padic.addValuation

theorem vv_of_ne {x : ℚ_[p]} (hx : x ≠ 0) : vv p x = (x.valuation : WithTop ℤ) :=
  Padic.addValuation.apply hx

theorem vv_p_pow (a : ℕ) : vv p ((p : ℚ_[p]) ^ a) = (a : WithTop ℤ) := by
  have hne : ((p : ℚ_[p]) ^ a) ≠ 0 := pow_ne_zero _ (by exact_mod_cast hp.out.ne_zero)
  rw [vv_of_ne p hne, Padic.valuation_pow, Padic.valuation_p]
  simp

theorem vv_int_unit {N : ℤ} (hN : ¬ (p : ℤ) ∣ N) : vv p ((N : ℤ) : ℚ_[p]) = 0 := by
  have hne : ((N : ℤ) : ℚ_[p]) ≠ 0 := by
    intro h
    have : N = 0 := by exact_mod_cast h
    exact hN (by simp [this])
  rw [vv_of_ne p hne, Padic.valuation_intCast]
  rw [padicValInt.eq_zero_of_not_dvd hN]
  simp

theorem one_div_pow_eq (m : ℕ) : (1 / (p : ℝ)) ^ m = (p : ℝ) ^ (-(m : ℤ)) := by
  simp [zpow_neg, one_div]

theorem vv_ge_iff_norm {x : ℚ_[p]} (m : ℕ) :
    ((m : ℤ) : WithTop ℤ) ≤ vv p x ↔ ‖x‖ ≤ (1 / (p : ℝ)) ^ m := by
  have h1p : (1 : ℝ) < p := by exact_mod_cast hp.out.one_lt
  rw [one_div_pow_eq]
  by_cases hx : x = 0
  · subst hx
    rw [(vv p).map_zero, norm_zero]
    constructor
    · intro; positivity
    · intro; exact le_top
  · rw [vv_of_ne p hx, Padic.norm_eq_zpow_neg_valuation hx,
      zpow_le_zpow_iff_right₀ h1p]
    constructor
    · intro h
      have : (m : ℤ) ≤ x.valuation := by exact_mod_cast h
      omega
    · intro h
      have : (m : ℤ) ≤ x.valuation := by omega
      exact_mod_cast this

theorem vv_eq_iff_norm {x : ℚ_[p]} (m : ℕ) :
    vv p x = ((m : ℤ) : WithTop ℤ) ↔ ‖x‖ = (1 / (p : ℝ)) ^ m := by
  have h1p : (1 : ℝ) < p := by exact_mod_cast hp.out.one_lt
  rw [one_div_pow_eq]
  by_cases hx : x = 0
  · subst hx
    rw [(vv p).map_zero, norm_zero]
    constructor
    · intro h; exact absurd h (by simp)
    · intro h; exact absurd h.symm (by positivity)
  · rw [vv_of_ne p hx, Padic.norm_eq_zpow_neg_valuation hx]
    constructor
    · intro h
      have : x.valuation = (m : ℤ) := by exact_mod_cast h
      rw [this]
    · intro h
      have := zpow_right_injective₀ (by positivity) h1p.ne' h
      have : x.valuation = (m : ℤ) := by omega
      rw [this]

theorem vv_int_pow_unit {q : ℤ} (hq : ¬ (p : ℤ) ∣ q) (b : ℕ) :
    vv p ((q : ℚ_[p]) ^ b) = 0 := by
  have := vv_int_unit p (N := q ^ b) (fun h => hq (Int.Prime.dvd_pow' hp.out h))
  simpa using this

end valuation

theorem v2_hk (ε : ℕ → Bool) (k : ℕ) :
    vv 2 ((hk ε k : ℚ) : ℚ_[2]) = ((38 * k + bigE ε k : ℕ) : ℤ) := by
  obtain ⟨N, h2, h3, hN⟩ := hk_form ε k
  rw [hN]
  push_cast
  rw [AddValuation.map_div, AddValuation.map_mul]
  have e1 := vv_p_pow 2 (38 * k + bigE ε k)
  have e2 := vv_int_unit 2 (N := N) (by exact_mod_cast h2)
  have e3 := vv_int_pow_unit 2 (q := 3) (by norm_num) (30 * k + bigE ε k + 15)
  simp only [Nat.cast_ofNat, Int.cast_ofNat] at e1 e2 e3
  rw [e1, e2, e3]
  simp only [add_zero, sub_zero, zero_add]
  norm_cast

theorem v3_hk (ε : ℕ → Bool) (k : ℕ) :
    vv 3 ((hk ε k : ℚ) : ℚ_[3]) = -((30 * k + bigE ε k + 15 : ℕ) : ℤ) := by
  obtain ⟨N, h2, h3, hN⟩ := hk_form ε k
  rw [hN]
  push_cast
  rw [AddValuation.map_div, AddValuation.map_mul]
  have e1 := vv_p_pow 3 (30 * k + bigE ε k + 15)
  have e2 := vv_int_unit 3 (N := N) (by exact_mod_cast h3)
  have e3 := vv_int_pow_unit 3 (q := 2) (by norm_num) (38 * k + bigE ε k)
  simp only [Nat.cast_ofNat, Int.cast_ofNat] at e1 e2 e3
  rw [e1, e2, e3]
  simp only [add_zero, zero_sub, zero_add]
  norm_cast

theorem v2_q : vv 2 ((qR : ℚ) : ℚ_[2]) = 10 := by
  have e1 := vv_p_pow 2 10
  have e3 := vv_int_pow_unit 2 (q := 3) (by norm_num) 8
  simp only [Nat.cast_ofNat, Int.cast_ofNat] at e1 e3
  have : ((qR : ℚ) : ℚ_[2]) = (2 : ℚ_[2]) ^ 10 / (3 : ℚ_[2]) ^ 8 := by
    simp [qR]
  rw [this, AddValuation.map_div, e1, e3]
  norm_num

theorem v3_q : vv 3 ((qR : ℚ) : ℚ_[3]) = -8 := by
  have e1 := vv_p_pow 3 8
  have e3 := vv_int_pow_unit 3 (q := 2) (by norm_num) 10
  simp only [Nat.cast_ofNat, Int.cast_ofNat] at e1 e3
  have : ((qR : ℚ) : ℚ_[3]) = (2 : ℚ_[3]) ^ 10 / (3 : ℚ_[3]) ^ 8 := by
    simp [qR]
  rw [this, AddValuation.map_div, e1, e3]
  norm_num

theorem nsmul_coe (a : ℕ) (z : ℤ) : a • ((z : ℤ) : WithTop ℤ) = ((a * z : ℤ) : WithTop ℤ) := by
  rw [← WithTop.coe_nsmul]; simp

theorem v2_entry (ε : ℕ → Bool) (a k : ℕ) :
    vv 2 ((qR ^ a * hk ε k : ℚ) : ℚ_[2]) = ((10 * a + 38 * k + bigE ε k : ℕ) : ℤ) := by
  rw [Rat.cast_mul, Rat.cast_pow, AddValuation.map_mul, AddValuation.map_pow, v2_q, v2_hk]
  rw [show (10 : WithTop ℤ) = ((10 : ℤ) : WithTop ℤ) from rfl, nsmul_coe, ← WithTop.coe_add]
  congr 1
  push_cast; ring

theorem v3_entry (ε : ℕ → Bool) (a k : ℕ) :
    vv 3 ((qR ^ a * hk ε k : ℚ) : ℚ_[3]) = -((8 * a + 30 * k + bigE ε k + 15 : ℕ) : ℤ) := by
  rw [Rat.cast_mul, Rat.cast_pow, AddValuation.map_mul, AddValuation.map_pow, v3_q, v3_hk]
  rw [show (-8 : WithTop ℤ) = ((-8 : ℤ) : WithTop ℤ) from rfl, nsmul_coe]
  rw [show -(((30 * k + bigE ε k + 15 : ℕ) : ℤ) : WithTop ℤ)
      = ((-((30 * k + bigE ε k + 15 : ℕ) : ℤ) : ℤ) : WithTop ℤ) from rfl,
    ← WithTop.coe_add]
  congr 1
  push_cast; ring

theorem bit_le_one (ε : ℕ → Bool) (k : ℕ) : bit ε k ≤ 1 := by
  unfold bit; split_ifs <;> omega

theorem bigE_succ (ε : ℕ → Bool) (k : ℕ) : bigE ε (k + 1) = bigE ε k + bit ε (k + 1) := by
  unfold bigE; rw [Finset.sum_range_succ _ (k + 1)]

theorem bigE_add_le (ε : ℕ → Bool) (x k : ℕ) : bigE ε x ≤ bigE ε (x + k) ∧
    bigE ε (x + k) ≤ bigE ε x + k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [← add_assoc, bigE_succ]
    have := bit_le_one ε (x + k + 1)
    omega

theorem bigE_mixed (ε : ℕ → Bool) (x u v : ℕ) :
    (bigE ε (x + u + v) : ℤ) + bigE ε x - bigE ε (x + u) - bigE ε (x + v) ≤ min u v ∧
    -(min u v : ℤ) ≤ (bigE ε (x + u + v) : ℤ) + bigE ε x - bigE ε (x + u) - bigE ε (x + v) := by
  have h1 := bigE_add_le ε x u
  have h2 := bigE_add_le ε x v
  have h3 := bigE_add_le ε (x + u) v
  have h4 := bigE_add_le ε (x + v) u
  rw [show x + v + u = x + u + v by ring] at h4
  constructor <;> omega

/-- The 2-adic cost of the entry in row value `a`, column value `b`. -/
def cost2 (ε : ℕ → Bool) (J a b : ℕ) : ℤ := 10 * a * b + 38 * (J + a + b) + bigE ε (J + a + b)

theorem cost2_monge (ε : ℕ → Bool) (J a a' b b' : ℕ) (ha : a < a') (hb : b < b') :
    cost2 ε J a b' + cost2 ε J a' b < cost2 ε J a b + cost2 ε J a' b' := by
  obtain ⟨u, rfl⟩ : ∃ u, a' = a + u + 1 := ⟨a' - a - 1, by omega⟩
  obtain ⟨v, rfl⟩ : ∃ v, b' = b + v + 1 := ⟨b' - b - 1, by omega⟩
  have := bigE_mixed ε (J + a + b) (u + 1) (v + 1)
  unfold cost2
  have e1 : J + a + (b + v + 1) = J + a + b + (v + 1) := by ring
  have e2 : J + (a + u + 1) + b = J + a + b + (u + 1) := by ring
  have e3 : J + (a + u + 1) + (b + v + 1) = J + a + b + (u + 1) + (v + 1) := by ring
  rw [e1, e2, e3]
  have hm : (min (u + 1) (v + 1) : ℤ) ≤ ((u : ℤ) + 1) * ((v : ℤ) + 1) := by
    have : min (u + 1) (v + 1) ≤ (u + 1) * (v + 1) := le_trans (min_le_left _ _)
      (Nat.le_mul_of_pos_right _ (by omega))
    exact_mod_cast this
  push_cast at this hm ⊢
  nlinarith [this.1, this.2]

theorem v2_entry_cost (ε : ℕ → Bool) (J a b : ℕ) :
    vv 2 ((qR ^ (a * b) * hk ε (J + a + b) : ℚ) : ℚ_[2]) = ((cost2 ε J a b : ℤ) : WithTop ℤ) := by
  rw [v2_entry]
  congr 1
  unfold cost2
  push_cast; ring

/-- Determinant of a 2-adic minor with increasing row values `r` and column values `s`. -/
theorem det2_minor (ε : ℕ → Bool) (J : ℕ) {m : ℕ} (r s : Fin m → ℕ)
    (hr : StrictMono r) (hs : StrictMono s) :
    vv 2 ((Matrix.of fun i j : Fin m => ((qR ^ (r i * s j) * hk ε (J + r i + s j) : ℚ) : ℚ_[2])).det)
      = ((∑ i, cost2 ε J (r i) (s (Fin.revPerm i)) : ℤ) : WithTop ℤ) := by
  apply det_val (vv 2) _ (fun i j => cost2 ε J (r i) (s j))
  · intro i j
    exact v2_entry_cost ε J (r i) (s j)
  · intro σ hσ
    exact rev_unique_min (fun i j => cost2 ε J (r i) (s j))
      (fun i i' j j' hi hj => cost2_monge ε J _ _ _ _ (hr hi) (hs hj)) σ hσ

/-- The entry `A_(t,j)` as a function of natural-number indices. -/
def Aq (ε : ℕ → Bool) (J t j : ℕ) : ℚ := qR ^ (t * j) * hk ε (J + t + j)

/-- The increasing index sequence `(0, ..., n-1, t)`. -/
def rowSeq (n t : ℕ) : Fin (n + 1) → ℕ := fun a => if (a : ℕ) < n then (a : ℕ) else t

theorem rowSeq_strictMono {n t : ℕ} (h : n ≤ t) : StrictMono (rowSeq n t) := by
  intro a b hab
  unfold rowSeq
  have : (a : ℕ) < b := hab
  split_ifs <;> omega

/-- The `(n+1) x (n+1)` determinant on rows `(0..n-1, t)`, columns `(0..n-1, j)`. -/
def Dq (ε : ℕ → Bool) (J n t j : ℕ) : ℚ :=
  (Matrix.of fun a b : Fin (n + 1) => Aq ε J (rowSeq n t a) (rowSeq n j b)).det

/-- The `n x n` determinant `det B`. -/
def Bq (ε : ℕ → Bool) (J n : ℕ) : ℚ :=
  (Matrix.of fun a b : Fin n => Aq ε J a b).det

theorem cast_det_padic (p : ℕ) [Fact p.Prime] {m : ℕ} (M : Matrix (Fin m) (Fin m) ℚ) :
    ((M.det : ℚ) : ℚ_[p]) = (Matrix.of fun i j => ((M i j : ℚ) : ℚ_[p])).det := by
  have := (Rat.castHom ℚ_[p]).map_det M
  rw [RingHom.mapMatrix_apply] at this
  exact this

theorem v2_Dq (ε : ℕ → Bool) (J n t j : ℕ) (ht : n ≤ t) (hj : n ≤ j) :
    vv 2 ((Dq ε J n t j : ℚ) : ℚ_[2]) =
      ((∑ a : Fin (n + 1), cost2 ε J (rowSeq n t a) (rowSeq n j (Fin.revPerm a)) : ℤ) : WithTop ℤ) := by
  have := det2_minor ε J (rowSeq n t) (rowSeq n j) (rowSeq_strictMono ht) (rowSeq_strictMono hj)
  rw [← this, Dq, cast_det_padic]
  rfl

theorem v2_Bq (ε : ℕ → Bool) (J n : ℕ) :
    vv 2 ((Bq ε J n : ℚ) : ℚ_[2]) =
      ((∑ a : Fin n, cost2 ε J a (Fin.revPerm a) : ℤ) : WithTop ℤ) := by
  have := det2_minor ε J (fun a : Fin n => (a : ℕ)) (fun a : Fin n => (a : ℕ))
    (fun a b h => h) (fun a b h => h)
  rw [← this, Bq, cast_det_padic]
  rfl

section series

theorem summable_of_vv_ge (u : ℕ → ℚ_[2])
    (hu : ∀ m : ℕ, ((m : ℤ) : WithTop ℤ) ≤ vv 2 (u m)) : Summable u := by
  rw [NonarchimedeanAddGroup.summable_iff_tendsto_cofinite_zero, Nat.cofinite_eq_atTop]
  rw [tendsto_zero_iff_norm_tendsto_zero]
  refine squeeze_zero (fun m => norm_nonneg _) (fun m => ?_)
    (tendsto_pow_atTop_nhds_zero_of_lt_one (r := (1 / 2 : ℝ)) (by norm_num) (by norm_num))
  have := (vv_ge_iff_norm 2 m).1 (hu m)
  simpa using this

theorem vv_ge_iff_norm_z {x : ℚ_[2]} (a : ℤ) :
    ((a : ℤ) : WithTop ℤ) ≤ vv 2 x ↔ ‖x‖ ≤ ((2 : ℕ) : ℝ) ^ (-a) := by
  have h1p : (1 : ℝ) < ((2 : ℕ) : ℝ) := by norm_num
  by_cases hx : x = 0
  · subst hx
    rw [(vv 2).map_zero, norm_zero]
    constructor
    · intro; positivity
    · intro; exact le_top
  · rw [vv_of_ne 2 hx, Padic.norm_eq_zpow_neg_valuation hx,
      zpow_le_zpow_iff_right₀ h1p]
    constructor
    · intro h
      have : a ≤ x.valuation := by exact_mod_cast h
      omega
    · intro h
      have : a ≤ x.valuation := by omega
      exact_mod_cast this

theorem vv_ge_tsum_z (u : ℕ → ℚ_[2]) (s : ℚ_[2]) (hs : HasSum u s) (a : ℤ)
    (hu : ∀ m : ℕ, ((a : ℤ) : WithTop ℤ) ≤ vv 2 (u m)) : ((a : ℤ) : WithTop ℤ) ≤ vv 2 s := by
  rw [vv_ge_iff_norm_z]
  have hpart : ∀ N : ℕ, ‖∑ m ∈ Finset.range N, u m‖ ≤ ((2 : ℕ) : ℝ) ^ (-a) := by
    intro N
    refine IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (by positivity) ?_
    intro m _
    exact (vv_ge_iff_norm_z a).1 (hu m)
  have hlim := hs.tendsto_sum_nat
  exact le_of_tendsto' hlim.norm hpart

theorem vv_hasSum_eq_first (u : ℕ → ℚ_[2]) (s : ℚ_[2]) (hs : HasSum u s) (a : ℤ)
    (h0 : vv 2 (u 0) = ((a : ℤ) : WithTop ℤ))
    (hk : ∀ k : ℕ, ((a + 1 : ℤ) : WithTop ℤ) ≤ vv 2 (u (k + 1))) :
    vv 2 s = ((a : ℤ) : WithTop ℤ) := by
  have h1 : HasSum (fun k => u (k + 1)) (s - ∑ i ∈ Finset.range 1, u i) :=
    (hasSum_nat_add_iff' 1).2 hs
  simp only [Finset.sum_range_one] at h1
  have h2 := vv_ge_tsum_z _ _ h1 (a + 1) hk
  have : s = u 0 + (s - u 0) := by ring
  rw [this, AddValuation.map_add_eq_of_lt_left, h0]
  rw [h0]
  refine lt_of_lt_of_le ?_ h2
  exact_mod_cast Int.lt_succ _

theorem vv_ge_tsum (u : ℕ → ℚ_[2]) (s : ℚ_[2]) (hs : HasSum u s) (a : ℕ)
    (hu : ∀ m : ℕ, ((a : ℤ) : WithTop ℤ) ≤ vv 2 (u m)) : ((a : ℤ) : WithTop ℤ) ≤ vv 2 s := by
  rw [vv_ge_iff_norm]
  have hpart : ∀ N : ℕ, ‖∑ m ∈ Finset.range N, u m‖ ≤ (1 / ((2 : ℕ) : ℝ)) ^ a := by
    intro N
    refine IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (by positivity) ?_
    intro m _
    exact (vv_ge_iff_norm 2 a).1 (hu m)
  have hlim := hs.tendsto_sum_nat
  exact le_of_tendsto' hlim.norm hpart

theorem two_mul_triC (k : ℕ) : 2 * triC k = k * (k - 1) := by
  unfold triC
  have : 2 ∣ k * (k - 1) := by
    rcases Nat.even_or_odd k with h | h
    · exact Dvd.dvd.mul_right (even_iff_two_dvd.1 h) _
    · exact Dvd.dvd.mul_left (even_iff_two_dvd.1 (Nat.Odd.sub_odd h odd_one)) _
  omega

theorem triC_add (a b : ℕ) : triC (a + b) = triC a + triC b + a * b := by
  have h1 := two_mul_triC (a + b)
  have h2 := two_mul_triC a
  have h3 := two_mul_triC b
  rcases a with _ | a <;> rcases b with _ | b
  · simp [triC]
  · simp [triC]
  · simp [triC]
  · simp only [Nat.add_sub_cancel] at h1 h2 h3
    have e : a + 1 + (b + 1) - 1 = a + b + 1 := by omega
    rw [e] at h1
    nlinarith

theorem summable_fq (ε : ℕ → Bool) : Summable (fun k => ((fk ε k : ℚ) : ℚ_[2])) := by
  apply summable_of_vv_ge
  intro m
  unfold fk
  rw [v2_entry]
  have : m ≤ 10 * triC m + 38 * m + bigE ε m := by omega
  exact_mod_cast this

theorem W_mul_f (ε : ℕ → Bool) (J i m : ℕ) :
    Wj J i * fk ε (J + i + m) = qR ^ triC (J + m) * Aq ε J m i := by
  have hq : (qR : ℚ) ≠ 0 := by norm_num [qR]
  have e : triC (J + i + m) = (triC i + J * i) + (triC (J + m) + m * i) := by
    have := triC_add i (J + m)
    rw [show J + i + m = i + (J + m) by ring, this]
    ring
  unfold Wj Lj fk Aq
  rw [e, pow_add, pow_add, show J + i + m = J + m + i by ring, pow_add (qR) (triC (J + m)) (m * i)]
  field_simp
  ring

/-- `U` of a rational coefficient vector. -/
def UQ (J d : ℕ) (l : ℕ → ℚ) : ℚ := ∑ i ∈ Finset.range (d + 1), Wj J i * l i

/-- `V` of a rational coefficient vector. -/
def VQ (ε : ℕ → Bool) (J d : ℕ) (l : ℕ → ℚ) : ℚ :=
  ∑ i ∈ Finset.range (d + 1), Wj J i * l i * Hj ε (J + i)

/-- `Lambda = S U - V` of a rational coefficient vector. -/
noncomputable def LamQ (ε : ℕ → Bool) (J d : ℕ) (l : ℕ → ℚ) : ℚ_[2] :=
  Ssrc ε * ((UQ J d l : ℚ) : ℚ_[2]) - ((VQ ε J d l : ℚ) : ℚ_[2])

theorem LamQ_hasSum (ε : ℕ → Bool) (J d : ℕ) (l : ℕ → ℚ) :
    HasSum (fun m : ℕ => ((qR ^ triC (J + m) *
      ∑ i ∈ Finset.range (d + 1), Aq ε J m i * l i : ℚ) : ℚ_[2])) (LamQ ε J d l) := by
  have hf := (summable_fq ε).hasSum
  have hi : ∀ i ∈ Finset.range (d + 1),
      HasSum (fun m : ℕ => ((l i * (qR ^ triC (J + m) * Aq ε J m i) : ℚ) : ℚ_[2]))
        (((Wj J i * l i : ℚ) : ℚ_[2]) * (Ssrc ε - ((Hj ε (J + i) : ℚ) : ℚ_[2]))) := by
    intro i _
    have h1 := ((hasSum_nat_add_iff' (J + i)).2 hf).mul_left (((Wj J i * l i : ℚ) : ℚ_[2]))
    have e : (Hj ε (J + i) : ℚ_[2]) = ∑ k ∈ Finset.range (J + i), ((fk ε k : ℚ) : ℚ_[2]) := by
      unfold Hj; push_cast; rfl
    rw [e]
    convert h1 using 2 with m
    · rw [← W_mul_f ε J i m, show m + (J + i) = J + i + m by ring]
      push_cast
      ring
    · rfl
  have h2 := hasSum_sum hi
  convert h2 using 1
  · funext m
    push_cast
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => by ring
  · unfold LamQ UQ VQ
    push_cast
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => by ring

end series

section kernel

/-- The `n x n` minor with columns `(0..n-1, j)` minus column `c`. -/
def Mc (ε : ℕ → Bool) (J n j : ℕ) (c : Fin (n + 1)) : ℚ :=
  (Matrix.of fun a b : Fin n => Aq ε J (a : ℕ) (rowSeq n j (c.succAbove b))).det

theorem Mc_last (ε : ℕ → Bool) (J n j : ℕ) : Mc ε J n j (Fin.last n) = Bq ε J n := by
  unfold Mc Bq
  congr 1
  ext a b
  simp [rowSeq, Fin.succAbove_last]

/-- The kernel vector attached to the free column `j`. -/
def kap (ε : ℕ → Bool) (J n j : ℕ) (i : ℕ) : ℚ :=
  if h : i < n then (-1) ^ (n + i) * Mc ε J n j ⟨i, by omega⟩
  else if i = j then Bq ε J n else 0

theorem Dq_submatrix (ε : ℕ → Bool) (J n t j : ℕ) (c : Fin (n + 1)) :
    (Matrix.of fun a b : Fin (n + 1) => Aq ε J (rowSeq n t a) (rowSeq n j b)).submatrix
      (Fin.last n).succAbove c.succAbove =
    Matrix.of fun a b : Fin n => Aq ε J (a : ℕ) (rowSeq n j (c.succAbove b)) := by
  ext a b
  simp [rowSeq, Fin.succAbove_last]

theorem kap_rowdot (ε : ℕ → Bool) (J n d j t : ℕ) (hnj : n ≤ j) (hjd : j ≤ d) :
    ∑ i ∈ Finset.range (d + 1), Aq ε J t i * kap ε J n j i = Dq ε J n t j := by
  have h1 : Dq ε J n t j = ∑ c : Fin (n + 1), (-1) ^ (n + (c : ℕ)) *
      Aq ε J t (rowSeq n j c) * Mc ε J n j c := by
    unfold Dq
    rw [Matrix.det_succ_row _ (Fin.last n)]
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [Dq_submatrix]
    simp only [Fin.val_last, Matrix.of_apply, rowSeq, lt_irrefl, if_false, Mc]
  rw [h1, Fin.sum_univ_castSucc]
  have hsub : (∑ i ∈ Finset.range (d + 1), Aq ε J t i * kap ε J n j i) =
      ∑ i ∈ insert j (Finset.range n), Aq ε J t i * kap ε J n j i := by
    symm
    apply Finset.sum_subset
    · intro i hi
      simp only [Finset.mem_insert, Finset.mem_range] at hi ⊢
      omega
    · intro i hi hni
      simp only [Finset.mem_insert, Finset.mem_range, not_or, not_lt] at hni
      simp [kap, show ¬ i < n by omega, hni.1]
  rw [hsub, Finset.sum_insert (by simp; omega), Finset.sum_range]
  have hk1 : kap ε J n j j = Bq ε J n := by simp [kap, show ¬ j < n by omega]
  have hj1 : rowSeq n j (Fin.last n) = j := by simp [rowSeq]
  rw [hk1, hj1, Mc_last, Fin.val_last, add_comm]
  congr 1
  · refine Finset.sum_congr rfl fun i _ => ?_
    have : rowSeq n j (Fin.castSucc i) = (i : ℕ) := by simp [rowSeq]
    rw [this]
    simp only [kap, i.2, dif_pos, Fin.val_castSucc]
    have e : (⟨(i : ℕ), Nat.lt_succ_of_lt i.2⟩ : Fin (n + 1)) = i.castSucc := rfl
    rw [e]
    ring
  · rw [show n + n = 2 * n by ring, pow_mul]
    simp

theorem Dq_zero (ε : ℕ → Bool) (J n t j : ℕ) (ht : t < n) : Dq ε J n t j = 0 := by
  unfold Dq
  apply Matrix.det_zero_of_row_eq (i := ⟨t, by omega⟩) (j := Fin.last n)
  · intro h
    have := congrArg Fin.val h
    simp at this
    omega
  · ext b
    simp [rowSeq, ht]

theorem kap_mem (ε : ℕ → Bool) (J n d j t : ℕ) (hnj : n ≤ j) (hjd : j ≤ d) (ht : t < n) :
    ∑ i ∈ Finset.range (d + 1), Aq ε J t i * kap ε J n j i = 0 := by
  rw [kap_rowdot ε J n d j t hnj hjd, Dq_zero ε J n t j ht]

theorem cost2_mono (ε : ℕ → Bool) (J a b b' : ℕ) (h : b ≤ b') :
    cost2 ε J a b ≤ cost2 ε J a b' := by
  have := (bigE_add_le ε (J + a + b) (b' - b)).1
  rw [show J + a + b + (b' - b) = J + a + b' by omega] at this
  unfold cost2
  have h2 : (b : ℤ) ≤ b' := by exact_mod_cast h
  have h3 : (bigE ε (J + a + b) : ℤ) ≤ bigE ε (J + a + b') := by exact_mod_cast this
  push_cast
  nlinarith [Int.natCast_nonneg a]

theorem le_apply_of_strictMono_fin {n : ℕ} (s : Fin n → ℕ) (hs : StrictMono s) (b : Fin n) :
    (b : ℕ) ≤ s b := by
  obtain ⟨k, hk⟩ : ∃ k, (b : ℕ) = k := ⟨b, rfl⟩
  induction k generalizing b with
  | zero => omega
  | succ k ih =>
    have hb : k < n := by omega
    have := ih ⟨k, hb⟩ rfl
    simp only [Fin.val_mk] at this
    have h2 : s ⟨k, hb⟩ < s b := hs (by simp [Fin.lt_def]; omega)
    omega

/-- `gamma_n = v2 (det B)`, as a sum of costs. -/
def gam (ε : ℕ → Bool) (J n : ℕ) : ℤ := ∑ a : Fin n, cost2 ε J a (Fin.revPerm a)

theorem v2_Mc_ge (ε : ℕ → Bool) (J n j : ℕ) (hnj : n ≤ j) (c : Fin (n + 1)) :
    ((gam ε J n : ℤ) : WithTop ℤ) ≤ vv 2 ((Mc ε J n j c : ℚ) : ℚ_[2]) := by
  have hs : StrictMono (fun b : Fin n => rowSeq n j (c.succAbove b)) :=
    (rowSeq_strictMono hnj).comp (Fin.strictMono_succAbove c)
  have := det2_minor ε J (fun a : Fin n => (a : ℕ)) (fun b : Fin n => rowSeq n j (c.succAbove b))
    (fun a b h => h) hs
  have e : vv 2 ((Mc ε J n j c : ℚ) : ℚ_[2]) =
      ((∑ a : Fin n, cost2 ε J a (rowSeq n j (c.succAbove (Fin.revPerm a))) : ℤ) : WithTop ℤ) := by
    rw [← this, Mc, cast_det_padic]
    rfl
  rw [e]
  refine WithTop.coe_le_coe.2 (Finset.sum_le_sum fun a _ => ?_)
  exact cost2_mono ε J a _ _ (le_apply_of_strictMono_fin _ hs _)

/-- The part of `v2 (D_(t,j))` not depending on `t`. -/
def Kj (ε : ℕ → Bool) (J n j : ℕ) : ℤ :=
  ∑ a : Fin n, cost2 ε J a (rowSeq n j (Fin.rev (Fin.castSucc a)))

theorem sumD (ε : ℕ → Bool) (J n t j : ℕ) (hn : 1 ≤ n) :
    ∑ a : Fin (n + 1), cost2 ε J (rowSeq n t a) (rowSeq n j (Fin.revPerm a)) =
      Kj ε J n j + cost2 ε J t 0 := by
  rw [Fin.sum_univ_castSucc]
  congr 1
  · refine Finset.sum_congr rfl fun a _ => ?_
    have : rowSeq n t (Fin.castSucc a) = (a : ℕ) := by simp [rowSeq]
    rw [this]; rfl
  · have h1 : rowSeq n t (Fin.last n) = t := by simp [rowSeq]
    have h2 : rowSeq n j (Fin.revPerm (Fin.last n)) = 0 := by simp [rowSeq]; omega
    rw [h1, h2]

theorem v2_term (ε : ℕ → Bool) (J n m j : ℕ) (hn : 1 ≤ n) (hm : n ≤ m) (hj : n ≤ j) :
    vv 2 ((qR ^ triC (J + m) * Dq ε J n m j : ℚ) : ℚ_[2]) =
      ((10 * (triC (J + m) : ℤ) + Kj ε J n j + cost2 ε J m 0 : ℤ) : WithTop ℤ) := by
  rw [Rat.cast_mul, Rat.cast_pow, AddValuation.map_mul, AddValuation.map_pow, v2_q,
    v2_Dq ε J n m j hm hj, sumD ε J n m j hn]
  rw [show (10 : WithTop ℤ) = ((10 : ℤ) : WithTop ℤ) from rfl, nsmul_coe, ← WithTop.coe_add]
  congr 1
  ring

theorem triC_mono (a b : ℕ) (h : a ≤ b) : triC a ≤ triC b := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le h
  rw [triC_add]; omega

theorem v2_Lam_kap (ε : ℕ → Bool) (J n d j : ℕ) (hn : 1 ≤ n) (hnj : n ≤ j) (hjd : j ≤ d) :
    vv 2 (LamQ ε J d (kap ε J n j)) =
      ((10 * (triC (J + n) : ℤ) + Kj ε J n j + cost2 ε J n 0 : ℤ) : WithTop ℤ) := by
  have hs := LamQ_hasSum ε J d (kap ε J n j)
  simp only [fun m => kap_rowdot ε J n d j m hnj hjd] at hs
  have h0 : ∀ i ∈ Finset.range n,
      ((qR ^ triC (J + i) * Dq ε J n i j : ℚ) : ℚ_[2]) = 0 := by
    intro i hi
    rw [Dq_zero ε J n i j (Finset.mem_range.1 hi)]; simp
  have h1 := (hasSum_nat_add_iff' n).2 hs
  rw [Finset.sum_eq_zero h0, sub_zero] at h1
  apply vv_hasSum_eq_first _ _ h1
  · simpa using v2_term ε J n (0 + n) j hn (by omega) hnj
  · intro k
    rw [v2_term ε J n (k + 1 + n) j hn (by omega) hnj]
    refine WithTop.coe_le_coe.2 ?_
    have e1 := triC_mono (J + n) (J + (k + 1 + n)) (by omega)
    have e2 := (bigE_add_le ε (J + n) (k + 1)).1
    unfold cost2
    simp only [add_zero, mul_zero]
    have e : J + (k + 1 + n) = J + n + (k + 1) := by ring
    rw [e] at e1 ⊢
    have e3 : (triC (J + n) : ℤ) ≤ triC (J + n + (k + 1)) := by exact_mod_cast e1
    have e4 : (bigE ε (J + n) : ℤ) ≤ bigE ε (J + n + (k + 1)) := by exact_mod_cast e2
    push_cast
    linarith

theorem Kj_sub (ε : ℕ → Bool) (J n j : ℕ) (hn : 1 ≤ n) (hnj : n ≤ j) :
    Kj ε J n j - Kj ε J n n = cost2 ε J 0 j - cost2 ε J 0 n := by
  unfold Kj
  rw [← Finset.sum_sub_distrib]
  have : ∀ a : Fin n, cost2 ε J a (rowSeq n j (Fin.rev (Fin.castSucc a))) -
      cost2 ε J a (rowSeq n n (Fin.rev (Fin.castSucc a))) =
      if (a : ℕ) = 0 then cost2 ε J 0 j - cost2 ε J 0 n else 0 := by
    intro a
    by_cases ha : (a : ℕ) = 0
    · have h1 : rowSeq n j (Fin.rev (Fin.castSucc a)) = j := by
        simp [rowSeq, Fin.val_rev, ha]
      have h2 : rowSeq n n (Fin.rev (Fin.castSucc a)) = n := by
        simp [rowSeq, Fin.val_rev, ha]
      rw [h1, h2, ha]; simp [ha]
    · have h1 : rowSeq n j (Fin.rev (Fin.castSucc a)) = rowSeq n n (Fin.rev (Fin.castSucc a)) := by
        have : (Fin.rev (Fin.castSucc a) : ℕ) < n := by simp [Fin.val_rev]; omega
        unfold rowSeq
        rw [if_pos this, if_pos this]
      rw [h1]; simp [ha]
  rw [Finset.sum_congr rfl fun a _ => this a]
  rw [Finset.sum_ite]
  have : (Finset.univ.filter fun a : Fin n => (a : ℕ) = 0).card = 1 := by
    rw [Finset.card_eq_one]
    exact ⟨⟨0, by omega⟩, by ext a; simp [Fin.ext_iff]⟩
  simp [this]

theorem UQ_lin (J d : ℕ) (s : Finset ℕ) (c : ℕ → ℚ) (f : ℕ → ℕ → ℚ) :
    UQ J d (fun i => ∑ j ∈ s, c j * f j i) = ∑ j ∈ s, c j * UQ J d (f j) := by
  unfold UQ
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring

theorem VQ_lin (ε : ℕ → Bool) (J d : ℕ) (s : Finset ℕ) (c : ℕ → ℚ) (f : ℕ → ℕ → ℚ) :
    VQ ε J d (fun i => ∑ j ∈ s, c j * f j i) = ∑ j ∈ s, c j * VQ ε J d (f j) := by
  unfold VQ
  simp only [Finset.mul_sum, Finset.sum_mul]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring

theorem LamQ_lin (ε : ℕ → Bool) (J d : ℕ) (s : Finset ℕ) (c : ℕ → ℚ) (f : ℕ → ℕ → ℚ) :
    LamQ ε J d (fun i => ∑ j ∈ s, c j * f j i) =
      ∑ j ∈ s, ((c j : ℚ) : ℚ_[2]) * LamQ ε J d (f j) := by
  unfold LamQ
  rw [UQ_lin, VQ_lin]
  push_cast
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun j _ => by ring

theorem LamQ_congr (ε : ℕ → Bool) (J d : ℕ) (l l' : ℕ → ℚ) (h : ∀ i ≤ d, l i = l' i) :
    LamQ ε J d l = LamQ ε J d l' := by
  have h1 : UQ J d l = UQ J d l' :=
    Finset.sum_congr rfl fun i hi => by rw [h i (by simpa [Nat.lt_succ_iff] using hi)]
  have h2 : VQ ε J d l = VQ ε J d l' :=
    Finset.sum_congr rfl fun i hi => by rw [h i (by simpa [Nat.lt_succ_iff] using hi)]
  unfold LamQ; rw [h1, h2]

theorem Bq_ne_zero (ε : ℕ → Bool) (J n : ℕ) : (Bq ε J n : ℚ) ≠ 0 := by
  intro h
  have := v2_Bq ε J n
  rw [h] at this
  simp only [Rat.cast_zero, (vv 2).map_zero] at this
  exact WithTop.top_ne_coe this

/-- The normalized kernel vector `g^(j) = kap_j / det B`. -/
def gv (ε : ℕ → Bool) (J n j i : ℕ) : ℚ := kap ε J n j i / Bq ε J n

theorem decomp (ε : ℕ → Bool) (J n d : ℕ) (hd : n + 1 ≤ d) (l : ℕ → ℚ)
    (hker : ∀ t < n, ∑ i ∈ Finset.range (d + 1), Aq ε J t i * l i = 0) :
    ∀ i ≤ d, l i = ∑ j ∈ Finset.Ico n (d + 1), l j * gv ε J n j i := by
  have hB := Bq_ne_zero ε J n
  set r : ℕ → ℚ := fun i => l i - ∑ j ∈ Finset.Ico n (d + 1), l j * gv ε J n j i with hr
  have hr1 : ∀ i, n ≤ i → i ≤ d → r i = 0 := by
    intro i hi1 hi2
    simp only [hr, gv, kap]
    rw [Finset.sum_eq_single i]
    · simp [show ¬ i < n by omega]; field_simp; ring
    · intro j hj hji
      simp [show ¬ i < n by omega, hji.symm]
    · intro h; simp at h; omega
    all_goals try simp
  have hr2 : ∀ t < n, ∑ i ∈ Finset.range n, Aq ε J t i * r i = 0 := by
    intro t ht
    have h1 : ∑ i ∈ Finset.range n, Aq ε J t i * r i =
        ∑ i ∈ Finset.range (d + 1), Aq ε J t i * r i := by
      apply Finset.sum_subset
      · intro i hi; simp at hi ⊢; omega
      · intro i hi hni
        simp at hi hni
        rw [hr1 i hni (by omega)]; simp
    rw [h1]
    have h2 : ∑ i ∈ Finset.range (d + 1), Aq ε J t i * r i =
        ∑ i ∈ Finset.range (d + 1), Aq ε J t i * l i -
        ∑ j ∈ Finset.Ico n (d + 1), l j / Bq ε J n *
          ∑ i ∈ Finset.range (d + 1), Aq ε J t i * kap ε J n j i := by
      simp only [hr, mul_sub, Finset.sum_sub_distrib, Finset.mul_sum]
      congr 1
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by
        simp only [gv]; ring
    rw [h2, hker t ht]
    rw [Finset.sum_eq_zero]
    · simp
    · intro j hj
      simp at hj
      rw [kap_mem ε J n d j t hj.1 (by omega) ht]; simp
  have hr3 : ∀ i < n, r i = 0 := by
    have hdet : (Matrix.of fun a b : Fin n => Aq ε J a b).det ≠ 0 := hB
    have := Matrix.eq_zero_of_mulVec_eq_zero hdet
      (v := fun i : Fin n => r i) (by
        ext a
        simp only [Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.zero_apply]
        rw [← Finset.sum_range (fun i => Aq ε J (a : ℕ) i * r i)]
        exact hr2 a a.2)
    intro i hi
    exact congrFun this ⟨i, hi⟩
  intro i hi
  have : r i = 0 := by
    by_cases h : i < n
    · exact hr3 i h
    · exact hr1 i (by omega) hi
  simpa [hr, sub_eq_zero] using this

/-- `tau_j`: the valuation of `Lambda(kap_j)`. -/
def tauJ (ε : ℕ → Bool) (J n j : ℕ) : ℤ :=
  10 * (triC (J + n) : ℤ) + Kj ε J n j + cost2 ε J n 0

/-- `nu = tau_n - gamma_n` as an integer. -/
def nuZ (ε : ℕ → Bool) (J n : ℕ) : ℤ := tauJ ε J n n - gam ε J n

theorem LamQ_gv (ε : ℕ → Bool) (J n d j : ℕ) :
    LamQ ε J d (gv ε J n j) = (((Bq ε J n)⁻¹ : ℚ) : ℚ_[2]) * LamQ ε J d (kap ε J n j) := by
  have := LamQ_lin ε J d {0} (fun _ => (Bq ε J n)⁻¹) (fun _ i => kap ε J n j i)
  simp only [Finset.sum_singleton] at this
  rw [← this]
  congr 1
  funext i
  simp [gv, div_eq_inv_mul]

theorem v2_Lam_gv (ε : ℕ → Bool) (J n d j : ℕ) (hn : 1 ≤ n) (hnj : n ≤ j) (hjd : j ≤ d) :
    vv 2 (LamQ ε J d (gv ε J n j)) = ((tauJ ε J n j - gam ε J n : ℤ) : WithTop ℤ) := by
  rw [LamQ_gv, AddValuation.map_mul, v2_Lam_kap ε J n d j hn hnj hjd, Rat.cast_inv,
    AddValuation.map_inv, v2_Bq]
  unfold tauJ gam
  rw [← WithTop.LinearOrderedAddCommGroup.coe_neg, ← WithTop.coe_add]
  congr 1
  ring

theorem Kj_ge (ε : ℕ → Bool) (J n j : ℕ) (hn : 1 ≤ n) (hnj : n < j) :
    tauJ ε J n n + 1 ≤ tauJ ε J n j := by
  have h1 := Kj_sub ε J n j hn hnj.le
  unfold tauJ
  have h2 := (bigE_add_le ε (J + n) (j - n)).1
  rw [show J + n + (j - n) = J + j by omega] at h2
  have h3 : (bigE ε (J + n) : ℤ) ≤ bigE ε (J + j) := by exact_mod_cast h2
  have h4 : (n : ℤ) + 1 ≤ j := by exact_mod_cast hnj
  unfold cost2 at h1
  simp only [add_zero, mul_zero, zero_add] at h1
  push_cast at h1
  linarith

theorem vv_int_nonneg (z : ℤ) : (0 : WithTop ℤ) ≤ vv 2 ((z : ℚ) : ℚ_[2]) := by
  have h := (vv_ge_iff_norm 2 0).2 (by
    simpa using Padic.norm_int_le_one (p := 2) z)
  simpa using h

theorem vv_int_even_ge_one (z : ℤ) (hz : ¬ Odd z) : (1 : WithTop ℤ) ≤ vv 2 ((z : ℚ) : ℚ_[2]) := by
  have h2 : (2 : ℤ) ∣ z := by
    rcases Int.even_or_odd z with h | h
    · exact even_iff_two_dvd.1 h
    · exact absurd h hz
  by_cases h0 : z = 0
  · subst h0; simp
  · have hne : ((z : ℚ) : ℚ_[2]) ≠ 0 := by
      intro h; apply h0; exact_mod_cast h
    rw [vv_of_ne 2 hne]
    rw [Rat.cast_intCast, Padic.valuation_intCast]
    have := (padicValInt_dvd_iff (p := 2) 1 z).1 (by simpa using h2)
    rcases this with h | h
    · exact absurd h h0
    · exact_mod_cast h

theorem v2_Lam_gamma (ε : ℕ → Bool) (J n d : ℕ) (hn : 1 ≤ n) (hd : n + 1 ≤ d) (l : ℕ → ℤ)
    (hker : ∀ t < n, ∑ i ∈ Finset.range (d + 1), Aq ε J t i * (l i : ℚ) = 0) :
    ((nuZ ε J n : ℤ) : WithTop ℤ) ≤ vv 2 (LamQ ε J d (fun i => (l i : ℚ))) ∧
      (vv 2 (LamQ ε J d (fun i => (l i : ℚ))) = ((nuZ ε J n : ℤ) : WithTop ℤ) ↔ Odd (l n)) := by
  have hdec := decomp ε J n d hd (fun i => (l i : ℚ)) hker
  have e : LamQ ε J d (fun i => (l i : ℚ)) =
      ∑ j ∈ Finset.Ico n (d + 1), ((l j : ℚ) : ℚ_[2]) * LamQ ε J d (gv ε J n j) := by
    rw [LamQ_congr ε J d _ (fun i => ∑ j ∈ Finset.Ico n (d + 1), (l j : ℚ) * gv ε J n j i) hdec]
    exact LamQ_lin ε J d _ (fun j => (l j : ℚ)) (fun j i => gv ε J n j i)
  have hmem : n ∈ Finset.Ico n (d + 1) := by simp; omega
  rw [e, ← Finset.add_sum_erase _ _ hmem]
  have hrest : ((nuZ ε J n + 1 : ℤ) : WithTop ℤ) ≤
      vv 2 (∑ j ∈ (Finset.Ico n (d + 1)).erase n,
        ((l j : ℚ) : ℚ_[2]) * LamQ ε J d (gv ε J n j)) := by
    apply AddValuation.map_le_sum
    intro j hj
    have hj1 := Finset.ne_of_mem_erase hj
    have hj2 := Finset.mem_Ico.1 (Finset.mem_of_mem_erase hj)
    rw [AddValuation.map_mul, v2_Lam_gv ε J n d j hn hj2.1 (by omega)]
    have := Kj_ge ε J n j hn (by omega)
    have h3 : ((nuZ ε J n + 1 : ℤ) : WithTop ℤ) ≤ ((tauJ ε J n j - gam ε J n : ℤ) : WithTop ℤ) :=
      WithTop.coe_le_coe.2 (by unfold nuZ; linarith)
    exact le_trans h3 (le_add_of_nonneg_left (vv_int_nonneg _))
  have hTn : vv 2 (((l n : ℚ) : ℚ_[2]) * LamQ ε J d (gv ε J n n)) =
      vv 2 ((l n : ℚ) : ℚ_[2]) + ((nuZ ε J n : ℤ) : WithTop ℤ) := by
    rw [AddValuation.map_mul, v2_Lam_gv ε J n d n hn le_rfl (by omega)]
    rfl
  have hlt : ((nuZ ε J n : ℤ) : WithTop ℤ) < ((nuZ ε J n + 1 : ℤ) : WithTop ℤ) := by
    exact_mod_cast Int.lt_succ _
  by_cases hodd : Odd (l n)
  · have h0 : vv 2 ((l n : ℚ) : ℚ_[2]) = 0 := by
      rw [Rat.cast_intCast]
      apply vv_int_unit
      intro h
      exact (Int.not_even_iff_odd.2 hodd) (even_iff_two_dvd.2 (by exact_mod_cast h))
    rw [h0, zero_add] at hTn
    have hv : vv 2 (((l n : ℚ) : ℚ_[2]) * LamQ ε J d (gv ε J n n) +
        ∑ j ∈ (Finset.Ico n (d + 1)).erase n, ((l j : ℚ) : ℚ_[2]) * LamQ ε J d (gv ε J n j))
        = ((nuZ ε J n : ℤ) : WithTop ℤ) := by
      rw [AddValuation.map_add_eq_of_lt_left, hTn]
      rw [hTn]; exact lt_of_lt_of_le hlt hrest
    rw [hv]
    exact ⟨le_rfl, ⟨fun _ => hodd, fun _ => rfl⟩⟩
  · have h1 := vv_int_even_ge_one (l n) hodd
    have h2 : ((nuZ ε J n + 1 : ℤ) : WithTop ℤ) ≤
        vv 2 (((l n : ℚ) : ℚ_[2]) * LamQ ε J d (gv ε J n n)) := by
      rw [hTn]
      have : ((nuZ ε J n + 1 : ℤ) : WithTop ℤ) = 1 + ((nuZ ε J n : ℤ) : WithTop ℤ) := by
        rw [show (1 : WithTop ℤ) = ((1 : ℤ) : WithTop ℤ) from rfl, ← WithTop.coe_add]
        congr 1; ring
      rw [this]
      exact add_le_add_left h1 _
    have h3 := le_trans (le_min h2 hrest) (AddValuation.map_add _ _ _)
    refine ⟨le_trans hlt.le h3, ⟨fun h => ?_, fun h => absurd h hodd⟩⟩
    rw [h] at h3
    exact absurd (lt_of_lt_of_le hlt h3) (lt_irrefl _)

theorem cost2_step (ε : ℕ → Bool) (J a k : ℕ) :
    cost2 ε J a (k + 1) - cost2 ε J a k = 10 * (a : ℤ) + 38 + (bit ε (J + a + k + 1) : ℤ) := by
  unfold cost2
  have h := bigE_succ ε (J + a + k)
  have h' : (bigE ε (J + a + (k + 1)) : ℤ) = bigE ε (J + a + k) + bit ε (J + a + k + 1) := by
    rw [← add_assoc, h]; push_cast; ring
  push_cast
  linarith

theorem nuZ_eq (ε : ℕ → Bool) (J n : ℕ) (hn : 1 ≤ n) : nuZ ε J n = (nuI ε J n : ℤ) := by
  have hrow : ∀ b : Fin (n + 1), rowSeq n n b = (b : ℕ) := by
    intro b; unfold rowSeq; split_ifs with h
    · rfl
    · have := b.2; omega
  have hK : Kj ε J n n = ∑ a : Fin n, cost2 ε J a (n - (a : ℕ)) := by
    unfold Kj
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [hrow]; simp [Fin.val_rev]
  have hg : gam ε J n = ∑ a : Fin n, cost2 ε J a (n - 1 - (a : ℕ)) := by
    unfold gam
    refine Finset.sum_congr rfl fun a _ => ?_
    simp [Fin.val_rev]
    congr 1; omega
  have hdiff : ∀ a : Fin n, cost2 ε J a (n - (a : ℕ)) - cost2 ε J a (n - 1 - (a : ℕ)) =
      10 * (a : ℤ) + 38 + (bit ε (J + n) : ℤ) := by
    intro a
    obtain ⟨k, hk⟩ : ∃ k, n = (a : ℕ) + 1 + k := ⟨n - a - 1, by have := a.2; omega⟩
    have e1 : n - (a : ℕ) = k + 1 := by omega
    have e2 : n - 1 - (a : ℕ) = k := by omega
    rw [e1, e2, cost2_step]
    have : J + (a : ℕ) + k + 1 = J + n := by omega
    rw [this]
  have hsum : ∑ a : Fin n, (10 * (a : ℤ) + 38 + (bit ε (J + n) : ℤ)) =
      10 * (triC n : ℤ) + 38 * n + n * (bit ε (J + n) : ℤ) := by
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    rw [Fin.sum_univ_eq_sum_range (fun i => (i : ℤ)) n]
    have h2 : (∑ i ∈ Finset.range n, (i : ℤ)) * 2 = (n : ℤ) * ((n : ℤ) - 1) := by
      have := Finset.sum_range_id_mul_two n
      zify [hn] at this
      exact this
    have h3 := two_mul_triC n
    have h4 : (2 : ℤ) * (triC n : ℤ) = (n : ℤ) * ((n : ℤ) - 1) := by
      zify [hn] at h3
      exact h3
    have h5 : ∑ i ∈ Finset.range n, (i : ℤ) = triC n := by linarith
    rw [h5]
    push_cast; ring
  have hlast : cost2 ε J n 0 = 38 * ((J : ℤ) + n) + bigE ε (J + n) := by
    unfold cost2; simp
  have hE : (bigE ε (J + n) : ℤ) = bigE ε (J + n) := rfl
  have hT : Kj ε J n n + cost2 ε J n 0 - gam ε J n =
      10 * (triC n : ℤ) + 38 * n + n * (bit ε (J + n) : ℤ) + 38 * ((J : ℤ) + n) +
        bigE ε (J + n) := by
    rw [hK, hg, hlast, add_sub_right_comm, ← Finset.sum_sub_distrib,
      Finset.sum_congr rfl fun a _ => hdiff a, hsum]
    ring
  unfold nuZ tauJ
  have := hT
  unfold nuI
  have e3 : triC (J + n) + triC n = triC (J + n) + triC n := rfl
  push_cast
  linarith

end kernel

section glue

/-- The additive `p`-adic valuation of a rational number. -/
noncomputable abbrev vq (p : ℕ) [Fact p.Prime] : AddValuation ℚ (WithTop ℤ) :=
  (vv p).comap (Rat.castHom ℚ_[p])

theorem vq_apply (p : ℕ) [Fact p.Prime] (x : ℚ) : vq p x = vv p ((x : ℚ) : ℚ_[p]) := rfl

theorem vq_nonneg_iff (p : ℕ) [Fact p.Prime] (x : ℚ) :
    0 ≤ vq p x ↔ ‖((x : ℚ) : ℚ_[p])‖ ≤ 1 := by
  have := vv_ge_iff_norm p (x := ((x : ℚ) : ℚ_[p])) 0
  rw [vq_apply]
  simpa using this

/-- The value at `x` is the unique minimum of the summands. -/
theorem val_sum_eq_of_unique {K : Type} [Field K] (v : AddValuation K (WithTop ℤ)) {ι : Type}
    (s : Finset ι) (f : ι → K) (i0 : ι) (h0 : i0 ∈ s) (a : ℤ) (hi0 : v (f i0) = a)
    (hrest : ∀ i ∈ s, i ≠ i0 → ((a + 1 : ℤ) : WithTop ℤ) ≤ v (f i)) :
    v (∑ i ∈ s, f i) = a := by
  classical
  rw [← Finset.add_sum_erase s f h0]
  have h2 : ((a + 1 : ℤ) : WithTop ℤ) ≤ v (∑ i ∈ s.erase i0, f i) :=
    AddValuation.map_le_sum _ fun i hi => hrest i (mem_of_mem_erase hi) (ne_of_mem_erase hi)
  rw [AddValuation.map_add_eq_of_lt_left, hi0]
  rw [hi0]
  exact lt_of_lt_of_le (by exact_mod_cast Int.lt_succ a) h2

/-- The coefficient vector of `lambda`, extended by zero past `d`. -/
def extZ {d : ℕ} (l : Fin (d + 1) → ℤ) (i : ℕ) : ℤ := if h : i < d + 1 then l ⟨i, h⟩ else 0

theorem extZ_fin {d : ℕ} (l : Fin (d + 1) → ℤ) (j : Fin (d + 1)) : extZ l j = l j := by
  simp [extZ, j.2]

theorem sum_fin_extZ {d : ℕ} (l : Fin (d + 1) → ℤ) (F : ℕ → ℚ → ℚ) :
    ∑ j : Fin (d + 1), F j (l j : ℚ) = ∑ i ∈ range (d + 1), F i (extZ l i : ℚ) := by
  rw [← Fin.sum_univ_eq_sum_range (fun i => F i (extZ l i : ℚ))]
  exact Finset.sum_congr rfl fun j _ => by rw [extZ_fin]

theorem Usum_eq (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    Usum J d l = UQ J d (fun i => (extZ l i : ℚ)) :=
  sum_fin_extZ l (fun i x => Wj J i * x)

theorem Vsum_eq (ε : ℕ → Bool) (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    Vsum ε J d l = VQ ε J d (fun i => (extZ l i : ℚ)) :=
  sum_fin_extZ l (fun i x => Wj J i * x * Hj ε (J + i))

theorem Lam_eq (ε : ℕ → Bool) (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    Lam ε J d l = LamQ ε J d (fun i => (extZ l i : ℚ)) := by
  unfold Lam LamQ; rw [Usum_eq, Vsum_eq]

theorem mem_ker_iff (ε : ℕ → Bool) (J n d : ℕ) (l : Fin (d + 1) → ℤ) :
    l ∈ kerGamma ε J n d ↔
      ∀ t < n, ∑ i ∈ range (d + 1), Aq ε J t i * (extZ l i : ℚ) = 0 := by
  have e : ∀ t : Fin n, ∑ j, Amat ε J n d t j * (l j : ℚ) =
      ∑ i ∈ range (d + 1), Aq ε J t i * (extZ l i : ℚ) := fun t =>
    sum_fin_extZ l (fun i x => Aq ε J t i * x)
  change (∀ t : Fin n, _) ↔ _
  constructor
  · intro h t ht; rw [← e ⟨t, ht⟩]; exact h ⟨t, ht⟩
  · intro h t; rw [e t]; exact h t t.2

/-- A vector indexed by `ℕ`, restricted to `0, ..., d`. -/
def finV (d : ℕ) (z : ℕ → ℤ) : Fin (d + 1) → ℤ := fun i => z i

theorem extZ_finV (d : ℕ) (z : ℕ → ℤ) (i : ℕ) (hi : i ≤ d) : extZ (finV d z) i = z i := by
  simp [extZ, finV, show i < d + 1 by omega]

theorem UQ_congr (J d : ℕ) (l l' : ℕ → ℚ) (h : ∀ i ≤ d, l i = l' i) : UQ J d l = UQ J d l' :=
  Finset.sum_congr rfl fun i hi => by rw [h i (by simpa [Nat.lt_succ_iff] using hi)]

theorem VQ_congr (ε : ℕ → Bool) (J d : ℕ) (l l' : ℕ → ℚ) (h : ∀ i ≤ d, l i = l' i) :
    VQ ε J d l = VQ ε J d l' :=
  Finset.sum_congr rfl fun i hi => by rw [h i (by simpa [Nat.lt_succ_iff] using hi)]

/-- Clearing the denominators of finitely many rationals by their product. -/
theorem exists_scale {α : Type} (s : Finset α) (x : α → ℚ) :
    ∃ m : ℕ, 0 < m ∧ (∀ a ∈ s, ∃ z : ℤ, (z : ℚ) = m * x a) ∧
      ∀ (p : ℕ) [Fact p.Prime], (∀ a ∈ s, ‖((x a : ℚ) : ℚ_[p])‖ ≤ 1) → ¬ p ∣ m := by
  classical
  refine ⟨∏ a ∈ s, (x a).den, Finset.prod_pos fun a _ => (x a).den_pos, ?_, ?_⟩
  · intro a ha
    obtain ⟨k, hk⟩ := Finset.dvd_prod_of_mem (fun a => (x a).den) ha
    refine ⟨(x a).num * k, ?_⟩
    rw [hk]; push_cast
    rw [← Rat.mul_den_eq_num]; ring
  · intro p _ h hdvd
    obtain ⟨a, ha, hpa⟩ := (Prime.dvd_finsetProd_iff (Nat.Prime.prime Fact.out) _).1 hdvd
    have hu := PadicInt.isUnit_den (x a) (h a ha)
    rw [PadicInt.isUnit_iff] at hu
    have h2 := (PadicInt.norm_int_lt_one_iff_dvd (p := p) ((x a).den : ℤ)).2
      (by exact_mod_cast hpa)
    push_cast at h2
    rw [hu] at h2
    exact lt_irrefl _ h2

end glue

section twoadic

theorem vq_neg_one_pow (p : ℕ) [Fact p.Prime] (k : ℕ) : vq p ((-1 : ℚ) ^ k) = 0 := by
  rw [AddValuation.map_pow, AddValuation.map_neg, AddValuation.map_one, nsmul_zero]

theorem vq_div_ge (p : ℕ) [Fact p.Prime] (x y : ℚ) (hy : y ≠ 0) (a b : ℤ)
    (hx : ((a : ℤ) : WithTop ℤ) ≤ vq p x) (hyb : vq p y = ((b : ℤ) : WithTop ℤ)) :
    ((a - b : ℤ) : WithTop ℤ) ≤ vq p (x / y) := by
  have e : vq p (x / y) + ((b : ℤ) : WithTop ℤ) = vq p x := by
    rw [← hyb, ← AddValuation.map_mul, div_mul_cancel₀ _ hy]
  rw [← e] at hx
  generalize vq p (x / y) = w at hx ⊢
  induction w using WithTop.recTopCoe with
  | top => exact le_top
  | coe w =>
    have : a ≤ w + b := by exact_mod_cast hx
    exact_mod_cast (by omega : a - b ≤ w)

theorem wt_add_le {a b : ℤ} {x y : WithTop ℤ} (hx : ((a : ℤ) : WithTop ℤ) ≤ x)
    (hy : ((b : ℤ) : WithTop ℤ) ≤ y) : ((a + b : ℤ) : WithTop ℤ) ≤ x + y := by
  rw [WithTop.coe_add]; exact add_le_add hx hy

theorem gv_self (ε : ℕ → Bool) (J n j : ℕ) (hnj : n ≤ j) : gv ε J n j j = 1 := by
  simp [gv, kap, show ¬ j < n by omega, Bq_ne_zero]

theorem gv_off (ε : ℕ → Bool) (J n j i : ℕ) (hi : n ≤ i) (hij : i ≠ j) : gv ε J n j i = 0 := by
  simp [gv, kap, show ¬ i < n by omega, hij]

theorem gv_lt (ε : ℕ → Bool) (J n j i : ℕ) (hi : i < n) :
    gv ε J n j i = (-1) ^ (n + i) * Mc ε J n j ⟨i, by omega⟩ / Bq ε J n := by
  simp [gv, kap, hi]

theorem v2_Bq' (ε : ℕ → Bool) (J n : ℕ) : vq 2 (Bq ε J n) = ((gam ε J n : ℤ) : WithTop ℤ) :=
  v2_Bq ε J n

theorem v2_gv_nonneg (ε : ℕ → Bool) (J n j i : ℕ) (hnj : n ≤ j) : 0 ≤ vq 2 (gv ε J n j i) := by
  by_cases hi : i < n
  · rw [gv_lt _ _ _ _ _ hi]
    have h1 : ((gam ε J n + 0 : ℤ) : WithTop ℤ) ≤ vq 2 ((-1) ^ (n + i) * Mc ε J n j ⟨i, by omega⟩) := by
      rw [AddValuation.map_mul, vq_neg_one_pow, zero_add, add_zero]
      exact v2_Mc_ge ε J n j hnj ⟨i, by omega⟩
    have := vq_div_ge 2 _ _ (Bq_ne_zero ε J n) _ _ h1 (v2_Bq' ε J n)
    simpa using this
  · by_cases hij : i = j
    · subst hij; rw [gv_self _ _ _ _ hnj]; simp
    · rw [gv_off _ _ _ _ _ (by omega) hij]; simp

theorem cost2_lt (ε : ℕ → Bool) (J a b b' : ℕ) (h : b < b') : cost2 ε J a b < cost2 ε J a b' := by
  have h1 := cost2_mono ε J a (b + 1) b' h
  have h2 := cost2_step ε J a b
  have : (0 : ℤ) ≤ bit ε (J + a + b + 1) := by positivity
  have : (0 : ℤ) ≤ a := by positivity
  linarith

theorem v2_Mc_gt (ε : ℕ → Bool) (J n j : ℕ) (hnj : n ≤ j) (c : Fin (n + 1))
    (hc : c ≠ Fin.last n) : ((gam ε J n + 1 : ℤ) : WithTop ℤ) ≤ vq 2 (Mc ε J n j c) := by
  have hs : StrictMono (fun b : Fin n => rowSeq n j (c.succAbove b)) :=
    (rowSeq_strictMono hnj).comp (Fin.strictMono_succAbove c)
  have := det2_minor ε J (fun a : Fin n => (a : ℕ)) (fun b : Fin n => rowSeq n j (c.succAbove b))
    (fun a b h => h) hs
  have e : vq 2 (Mc ε J n j c) =
      ((∑ a : Fin n, cost2 ε J a (rowSeq n j (c.succAbove (Fin.revPerm a))) : ℤ) : WithTop ℤ) := by
    rw [← this, vq_apply, Mc, cast_det_padic]
    rfl
  rw [e]
  refine WithTop.coe_le_coe.2 ?_
  have hcn : (c : ℕ) ≠ n := fun h => hc (Fin.ext (by simp [h]))
  have hn : 0 < n := by have := c.2; omega
  have hlt : ∑ a : Fin n, cost2 ε J a (Fin.revPerm a) <
      ∑ a : Fin n, cost2 ε J a (rowSeq n j (c.succAbove (Fin.revPerm a))) := by
    apply Finset.sum_lt_sum
    · intro a _; exact cost2_mono ε J a _ _ (le_apply_of_strictMono_fin _ hs _)
    · refine ⟨⟨0, hn⟩, mem_univ _, cost2_lt ε J _ _ _ ?_⟩
      have hb : ((Fin.revPerm (⟨0, hn⟩ : Fin n)) : ℕ) = n - 1 := by simp [Fin.val_rev]
      have hle : c ≤ Fin.castSucc (Fin.revPerm (⟨0, hn⟩ : Fin n)) := by
        rw [Fin.le_def, Fin.coe_castSucc, hb]; have := c.2; omega
      rw [Fin.succAbove_of_le_castSucc _ _ hle]
      have : rowSeq n j (Fin.revPerm (⟨0, hn⟩ : Fin n)).succ = j := by
        simp only [rowSeq, Fin.val_succ, hb]; rw [if_neg (by omega)]
      rw [this, hb]; omega
  unfold gam; omega

theorem v2_gv_pos (ε : ℕ → Bool) (J n j i : ℕ) (hnj : n ≤ j) (hi : i < n) :
    1 ≤ vq 2 (gv ε J n j i) := by
  rw [gv_lt _ _ _ _ _ hi]
  have h1 : ((gam ε J n + 1 : ℤ) : WithTop ℤ) ≤
      vq 2 ((-1) ^ (n + i) * Mc ε J n j ⟨i, by omega⟩) := by
    rw [AddValuation.map_mul, vq_neg_one_pow, zero_add]
    exact v2_Mc_gt ε J n j hnj ⟨i, by omega⟩ (fun h => by
      have := congrArg Fin.val h; simp at this; omega)
  have := vq_div_ge 2 _ _ (Bq_ne_zero ε J n) _ _ h1 (v2_Bq' ε J n)
  simpa using this

theorem v2_W (J i : ℕ) : vq 2 (Wj J i) = ((-(10 * Lj J i : ℕ) : ℤ) : WithTop ℤ) := by
  rw [vq_apply, Wj, Rat.cast_inv, AddValuation.map_inv, Rat.cast_pow, AddValuation.map_pow, v2_q]
  rw [show (10 : WithTop ℤ) = ((10 : ℤ) : WithTop ℤ) from rfl, nsmul_coe,
    ← WithTop.LinearOrderedAddCommGroup.coe_neg]
  congr 1; push_cast; ring

theorem v3_W (J i : ℕ) : vq 3 (Wj J i) = (((8 * Lj J i : ℕ) : ℤ) : WithTop ℤ) := by
  rw [vq_apply, Wj, Rat.cast_inv, AddValuation.map_inv, Rat.cast_pow, AddValuation.map_pow, v3_q]
  rw [show (-8 : WithTop ℤ) = ((-8 : ℤ) : WithTop ℤ) from rfl, nsmul_coe,
    ← WithTop.LinearOrderedAddCommGroup.coe_neg]
  congr 1; push_cast; ring

theorem Lj_mono (J i j : ℕ) (h : i ≤ j) : Lj J i ≤ Lj J j := by
  unfold Lj; have := triC_mono i j h; nlinarith

theorem v2_U_gv (ε : ℕ → Bool) (J n d j : ℕ) (hnj : n ≤ j) (hjd : j ≤ d) :
    vq 2 (UQ J d (gv ε J n j)) = ((-(10 * Lj J j : ℕ) : ℤ) : WithTop ℤ) := by
  unfold UQ
  apply val_sum_eq_of_unique _ _ _ j (by simp; omega)
  · rw [gv_self _ _ _ _ hnj, mul_one, v2_W]
  · intro i _ hij
    by_cases hin : i < n
    · rw [AddValuation.map_mul, v2_W]
      have := v2_gv_pos ε J n j i hnj hin
      have hL := Lj_mono J i j (by omega)
      calc ((-(10 * Lj J j : ℕ) + 1 : ℤ) : WithTop ℤ)
          ≤ ((-(10 * Lj J i : ℕ) + 1 : ℤ) : WithTop ℤ) :=
            WithTop.coe_le_coe.2 (by push_cast; omega)
        _ ≤ _ := wt_add_le le_rfl (by exact_mod_cast this)
    · rw [gv_off ε J n j i (by omega) hij, mul_zero, AddValuation.map_zero]; exact le_top

theorem gv_ker (ε : ℕ → Bool) (J n d j t : ℕ) (hnj : n ≤ j) (hjd : j ≤ d) (ht : t < n) :
    ∑ i ∈ range (d + 1), Aq ε J t i * gv ε J n j i = 0 := by
  have := kap_mem ε J n d j t hnj hjd ht
  simp only [gv, mul_div_assoc', ← Finset.sum_div, this, zero_div]

theorem exists_y2 (ε : ℕ → Bool) (J n d : ℕ) :
    ∃ m : ℕ, 0 < m ∧ ¬ 2 ∣ m ∧ ∃ Y : ℕ → Fin (d + 1) → ℤ, ∀ j, n ≤ j → j ≤ d →
      Y j ∈ kerGamma ε J n d ∧ ∀ i ≤ d, (extZ (Y j) i : ℚ) = m * gv ε J n j i := by
  classical
  obtain ⟨m, hm0, hz, hp⟩ := exists_scale ((Finset.Ico n (d + 1)) ×ˢ (range (d + 1)))
    (fun a => gv ε J n a.1 a.2)
  have h2 : ¬ 2 ∣ m := hp 2 (fun a ha => by
    rw [← vq_nonneg_iff]
    exact v2_gv_nonneg ε J n a.1 a.2 (by simp at ha; omega))
  choose! Z hZ using hz
  refine ⟨m, hm0, h2, fun j => finV d (fun i => Z (j, i)), fun j hj1 hj2 => ?_⟩
  have hv : ∀ i ≤ d, (extZ (finV d (fun i => Z (j, i))) i : ℚ) = m * gv ε J n j i := by
    intro i hi
    rw [extZ_finV d _ i hi]
    exact hZ (j, i) (by simp; omega)
  refine ⟨?_, hv⟩
  rw [mem_ker_iff]
  intro t ht
  rw [Finset.sum_congr rfl fun i hi => by
    rw [hv i (by simp at hi; omega)]]
  have := gv_ker ε J n d j t hj1 hj2 ht
  calc ∑ i ∈ range (d + 1), Aq ε J t i * (m * gv ε J n j i)
      = m * ∑ i ∈ range (d + 1), Aq ε J t i * gv ε J n j i := by
        rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring
    _ = 0 := by rw [this, mul_zero]

theorem lam_part (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ)
    (l : Fin (d + 1) → ℤ) (hl : l ∈ kerGamma ε J n d) :
    ‖Lam ε J d l‖ ≤ (1 / 2 : ℝ) ^ nuI ε J n ∧
      (‖Lam ε J d l‖ = (1 / 2 : ℝ) ^ nuI ε J n ↔ Odd (l ⟨n, by omega⟩)) := by
  have hker := (mem_ker_iff ε J n d l).1 hl
  obtain ⟨h1, h2⟩ := v2_Lam_gamma ε J n d hn hd (extZ l) hker
  rw [nuZ_eq ε J n hn, ← Lam_eq] at h1 h2
  have e : extZ l n = l ⟨n, by omega⟩ := by simp [extZ, show n < d + 1 by omega]
  rw [e] at h2
  have c1 := vv_ge_iff_norm 2 (x := Lam ε J d l) (nuI ε J n)
  have c2 := vv_eq_iff_norm 2 (x := Lam ε J d l) (nuI ε J n)
  simp only [Nat.cast_ofNat] at c1 c2
  exact ⟨c1.1 h1, c2.symm.trans h2⟩

theorem odd_coset (ε : ℕ → Bool) (n : ℕ) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ) :
    ∃ l ∈ kerGamma ε J n d, Odd (l ⟨n, by omega⟩) := by
  obtain ⟨m, -, hm2, Y, hY⟩ := exists_y2 ε J n d
  refine ⟨Y n, (hY n le_rfl (by omega)).1, ?_⟩
  have h := (hY n le_rfl (by omega)).2 n (by omega)
  rw [gv_self _ _ _ _ le_rfl, mul_one] at h
  have e : extZ (Y n) n = Y n ⟨n, by omega⟩ := by simp [extZ, show n < d + 1 by omega]
  rw [e] at h
  have h' : Y n ⟨n, by omega⟩ = (m : ℤ) := by exact_mod_cast h
  rw [h']
  have : Odd m := Nat.odd_iff.2 (by omega)
  exact_mod_cast this

theorem finrank_ker (ε : ℕ → Bool) (J n d : ℕ) (hd : n + 1 ≤ d) :
    Module.finrank ℤ (kerGamma ε J n d) = d + 1 - n := by
  obtain ⟨m, hm0, -, Y, hY⟩ := exists_y2 ε J n d
  apply le_antisymm
  · let f : kerGamma ε J n d →ₗ[ℤ] (Fin (d + 1 - n) → ℤ) :=
      (LinearMap.pi fun k : Fin (d + 1 - n) =>
        LinearMap.proj (R := ℤ) (φ := fun _ : Fin (d + 1) => ℤ) ⟨n + k, by omega⟩) ∘ₗ
        (kerGamma ε J n d).subtype
    have hf : Function.Injective f := by
      rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
      intro x hx
      have hfree : ∀ k : Fin (d + 1 - n), (x : Fin (d + 1) → ℤ) ⟨n + k, by omega⟩ = 0 :=
        fun k => congrFun hx k
      have hker := (mem_ker_iff ε J n d x).1 x.2
      have hdec := decomp ε J n d hd (fun i => (extZ (x : Fin (d + 1) → ℤ) i : ℚ)) hker
      apply Subtype.ext
      funext i
      have h1 := hdec i (by omega)
      rw [Finset.sum_eq_zero fun j hj => by
        have hj' := Finset.mem_Ico.1 hj
        have : extZ (x : Fin (d + 1) → ℤ) j = 0 := by
          have e : (⟨j, by omega⟩ : Fin (d + 1)) = ⟨n + (⟨j - n, by omega⟩ : Fin (d + 1 - n)), by
            simp; omega⟩ := Fin.ext (by simp; omega)
          simp only [extZ, show j < d + 1 by omega, dif_pos]
          rw [e]; exact hfree ⟨j - n, by omega⟩
        rw [this]; simp] at h1
      rw [extZ_fin] at h1
      simpa using h1
    have := LinearMap.finrank_le_finrank_of_injective hf
    simpa using this
  · let v : Fin (d + 1 - n) → kerGamma ε J n d := fun k =>
      ⟨Y (n + k), (hY (n + k) (by omega) (by omega)).1⟩
    have hv : LinearIndependent ℤ v := by
      rw [Fintype.linearIndependent_iff]
      intro g hg k
      have h1 := congrArg (fun x : kerGamma ε J n d =>
        ((x : Fin (d + 1) → ℤ) ⟨n + k, by omega⟩ : ℚ)) hg
      simp only [Submodule.coe_sum, Submodule.coe_smul, Finset.sum_apply, Pi.smul_apply,
        smul_eq_mul, Int.cast_sum, Int.cast_mul, ZeroMemClass.coe_zero, Pi.zero_apply,
        Int.cast_zero, v] at h1
      have h2 : ∀ k' : Fin (d + 1 - n), ((Y (n + k') ⟨n + k, by omega⟩ : ℤ) : ℚ) =
          if k' = k then (m : ℚ) else 0 := by
        intro k'
        have := (hY (n + k') (by omega) (by omega)).2 (n + k) (by omega)
        rw [show extZ (Y (n + k')) (n + k) = Y (n + k') ⟨n + k, by omega⟩ by
          simp [extZ, show n + (k : ℕ) < d + 1 by omega]] at this
        rw [this]
        by_cases hk : k' = k
        · subst hk; rw [gv_self _ _ _ _ (by omega)]; simp
        · rw [gv_off _ _ _ _ _ (by omega) (fun h => hk (Fin.ext (by omega)))]; simp [hk]
      simp only [h2, mul_ite, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true] at h1
      have hm : (m : ℚ) ≠ 0 := by exact_mod_cast hm0.ne'
      have : (g k : ℚ) = 0 := by
        rcases mul_eq_zero.1 h1 with h | h
        · exact h
        · exact absurd h hm
      exact_mod_cast this
    have := hv.fintype_card_le_finrank
    simpa using this

end twoadic

section lattice

/-- The determinant of two vectors of `ℤ × ℤ`. -/
def det2 (u w : ℤ × ℤ) : ℤ := u.1 * w.2 - w.1 * u.2

theorem finrank_lat (Lat : Submodule ℤ (ℤ × ℤ)) (x y : ℤ × ℤ) (hx : x ∈ Lat) (hy : y ∈ Lat)
    (hdet : det2 x y ≠ 0) : Module.finrank ℤ Lat = 2 := by
  apply le_antisymm
  · have := Submodule.finrank_le Lat
    simpa using this
  · have hv : LinearIndependent ℤ ![(⟨x, hx⟩ : Lat), ⟨y, hy⟩] := by
      rw [LinearIndependent.pair_iff]
      intro s t hst
      have h := congrArg Subtype.val hst
      simp only [Submodule.coe_add, Submodule.coe_smul, ZeroMemClass.coe_zero] at h
      have h1 := congrArg Prod.fst h
      have h2 := congrArg Prod.snd h
      simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul,
        Prod.fst_zero, Prod.snd_zero] at h1 h2
      unfold det2 at hdet
      have hs : s * (x.1 * y.2 - y.1 * x.2) = 0 := by linear_combination y.2 * h1 - y.1 * h2
      have ht : t * (x.1 * y.2 - y.1 * x.2) = 0 := by linear_combination x.1 * h2 - x.2 * h1
      exact ⟨(mul_eq_zero.1 hs).resolve_right hdet, (mul_eq_zero.1 ht).resolve_right hdet⟩
    have := hv.fintype_card_le_finrank
    simpa using this

theorem lat_repr (Lat : Submodule ℤ (ℤ × ℤ)) (b : Module.Basis (Fin 2) ℤ Lat) (u : ℤ × ℤ)
    (hu : u ∈ Lat) : ∃ r0 r1 : ℤ, u = r0 • (b 0 : ℤ × ℤ) + r1 • (b 1 : ℤ × ℤ) := by
  refine ⟨b.repr ⟨u, hu⟩ 0, b.repr ⟨u, hu⟩ 1, ?_⟩
  have := b.sum_repr ⟨u, hu⟩
  rw [Fin.sum_univ_two] at this
  have := congrArg Subtype.val this
  simpa using this.symm

theorem index_facts (Lat : Submodule ℤ (ℤ × ℤ)) (x y : ℤ × ℤ) (hx : x ∈ Lat) (hy : y ∈ Lat)
    (hdet : det2 x y ≠ 0) :
    (∀ u ∈ Lat, ∀ w ∈ Lat, (Lat.toAddSubgroup.index : ℤ) ∣ det2 u w) ∧
      ∃ u ∈ Lat, ∃ w ∈ Lat, (Lat.toAddSubgroup.index : ℤ) = |det2 u w| := by
  have hr := finrank_lat Lat x y hx hy hdet
  let b : Module.Basis (Fin 2) ℤ Lat := Module.finBasisOfFinrankEq ℤ Lat hr
  have hidx : Lat.toAddSubgroup.index = (det2 (b 0) (b 1)).natAbs := by
    have := Submodule.natAbs_det_basis_change (Module.Basis.finTwoProd ℤ) Lat b
    rw [Module.Basis.det_apply, Matrix.det_fin_two] at this
    simp only [Module.Basis.toMatrix_apply, Function.comp_apply,
      Module.Basis.coe_finTwoProd_repr] at this
    rw [AddSubgroup.index, show Nat.card ((ℤ × ℤ) ⧸ Lat.toAddSubgroup) =
      Nat.card ((ℤ × ℤ) ⧸ Lat) from rfl, ← this]
    simp [det2]
  refine ⟨fun u hu w hw => ?_, b 0, (b 0).2, b 1, (b 1).2, by rw [hidx]; simp⟩
  obtain ⟨r0, r1, rfl⟩ := lat_repr Lat b u hu
  obtain ⟨s0, s1, rfl⟩ := lat_repr Lat b w hw
  rw [hidx]
  refine (Int.natAbs_dvd.2 dvd_rfl).trans ⟨r0 * s1 - r1 * s0, ?_⟩
  simp only [det2, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  ring

theorem padicValNat_index (p : ℕ) [Fact p.Prime] (Lat : Submodule ℤ (ℤ × ℤ)) (K : ℕ)
    (x y : ℤ × ℤ) (hx : x ∈ Lat) (hy : y ∈ Lat) (hxy : ¬ (p : ℤ) ^ (K + 1) ∣ det2 x y)
    (hall : ∀ u ∈ Lat, ∀ w ∈ Lat, (p : ℤ) ^ K ∣ det2 u w) :
    Lat.toAddSubgroup.index ≠ 0 ∧ padicValNat p Lat.toAddSubgroup.index = K := by
  have hdet : det2 x y ≠ 0 := fun h => hxy (by rw [h]; exact dvd_zero _)
  obtain ⟨h1, u, hu, w, hw, h2⟩ := index_facts Lat x y hx hy hdet
  have hne : Lat.toAddSubgroup.index ≠ 0 := by
    intro h
    have := h1 x hx y hy
    rw [h, Nat.cast_zero, zero_dvd_iff] at this
    exact hdet this
  refine ⟨hne, ?_⟩
  have hK : p ^ K ∣ Lat.toAddSubgroup.index := by
    have := hall u hu w hw
    rw [← dvd_abs, ← h2] at this
    exact_mod_cast this
  have hK1 : ¬ p ^ (K + 1) ∣ Lat.toAddSubgroup.index := by
    intro h
    apply hxy
    refine dvd_trans ?_ (h1 x hx y hy)
    exact_mod_cast h
  have a1 := (padicValNat_dvd_iff_le hne).1 hK
  have a2 : ¬ K + 1 ≤ padicValNat p Lat.toAddSubgroup.index :=
    fun h => hK1 ((padicValNat_dvd_iff_le hne).2 h)
  omega

end lattice

section threeadic

/-- The 3-adic cost: the entry in row value `a`, column value `b` has valuation `-cost3`. -/
def cost3 (ε : ℕ → Bool) (J a b : ℕ) : ℤ :=
  8 * a * b + 30 * (J + a + b) + bigE ε (J + a + b) + 15

theorem cost3_monge (ε : ℕ → Bool) (J a a' b b' : ℕ) (ha : a < a') (hb : b < b') :
    cost3 ε J a b' + cost3 ε J a' b < cost3 ε J a b + cost3 ε J a' b' := by
  obtain ⟨u, rfl⟩ : ∃ u, a' = a + u + 1 := ⟨a' - a - 1, by omega⟩
  obtain ⟨v, rfl⟩ : ∃ v, b' = b + v + 1 := ⟨b' - b - 1, by omega⟩
  have := bigE_mixed ε (J + a + b) (u + 1) (v + 1)
  unfold cost3
  have e1 : J + a + (b + v + 1) = J + a + b + (v + 1) := by ring
  have e2 : J + (a + u + 1) + b = J + a + b + (u + 1) := by ring
  have e3 : J + (a + u + 1) + (b + v + 1) = J + a + b + (u + 1) + (v + 1) := by ring
  rw [e1, e2, e3]
  have hm : (min (u + 1) (v + 1) : ℤ) ≤ ((u : ℤ) + 1) * ((v : ℤ) + 1) := by
    have : min (u + 1) (v + 1) ≤ (u + 1) * (v + 1) := le_trans (min_le_left _ _)
      (Nat.le_mul_of_pos_right _ (by omega))
    exact_mod_cast this
  push_cast at this hm ⊢
  nlinarith [this.1, this.2]

theorem cost3_lin (ε : ℕ → Bool) (J a b b' : ℕ) (h : b ≤ b') :
    cost3 ε J a b + 30 * ((b' : ℤ) - b) ≤ cost3 ε J a b' := by
  have := (bigE_add_le ε (J + a + b) (b' - b)).1
  rw [show J + a + b + (b' - b) = J + a + b' by omega] at this
  unfold cost3
  have h2 : (b : ℤ) ≤ b' := by exact_mod_cast h
  have h3 : (bigE ε (J + a + b) : ℤ) ≤ bigE ε (J + a + b') := by exact_mod_cast this
  push_cast
  nlinarith [Int.natCast_nonneg a]

theorem v3_entry_cost (ε : ℕ → Bool) (J a b : ℕ) :
    vv 3 ((qR ^ (a * b) * hk ε (J + a + b) : ℚ) : ℚ_[3]) = ((-cost3 ε J a b : ℤ) : WithTop ℤ) := by
  rw [v3_entry, ← WithTop.LinearOrderedAddCommGroup.coe_neg]
  congr 1
  unfold cost3
  push_cast; ring

theorem eq_one_of_strictMono {m : ℕ} (σ : Equiv.Perm (Fin m)) (h : StrictMono σ) : σ = 1 := by
  let f : Fin m ≃o Fin m := StrictMono.orderIsoOfSurjective σ h σ.surjective
  have : f = OrderIso.refl _ := Subsingleton.elim _ _
  exact Equiv.ext fun i => congrArg (fun g : Fin m ≃o Fin m => g i) this

theorem strictMono_of_min {m : ℕ} (c : Fin m → Fin m → ℤ)
    (hc : ∀ i i' j j' : Fin m, i < i' → j < j' → c i j + c i' j' < c i j' + c i' j)
    (σ : Equiv.Perm (Fin m)) (hσ : ∀ τ : Equiv.Perm (Fin m), ∑ k, c k (σ k) ≤ ∑ k, c k (τ k)) :
    StrictMono σ := by
  intro a b hab
  by_contra hcon
  have hle : σ b < σ a := lt_of_le_of_ne (not_lt.1 hcon) (fun h => hab.ne (σ.injective h).symm)
  have := sum_swap_lt c σ hab.ne (hc a b _ _ hab hle)
  exact absurd (hσ _) (not_le.2 this)

theorem id_unique_min {m : ℕ} (c : Fin m → Fin m → ℤ)
    (hc : ∀ i i' j j' : Fin m, i < i' → j < j' → c i j + c i' j' < c i j' + c i' j)
    (σ : Equiv.Perm (Fin m)) (hσ : σ ≠ 1) :
    ∑ i, c i ((1 : Equiv.Perm (Fin m)) i) < ∑ i, c i (σ i) := by
  classical
  obtain ⟨σ0, -, hσ0⟩ := Finset.exists_min_image (univ : Finset (Equiv.Perm (Fin m)))
    (fun τ => ∑ k, c k (τ k)) ⟨1, mem_univ _⟩
  have h0 : σ0 = 1 := eq_one_of_strictMono _
    (strictMono_of_min c hc σ0 (fun τ => hσ0 τ (mem_univ _)))
  subst h0
  refine lt_of_le_of_ne (hσ0 σ (mem_univ _)) (fun heq => hσ ?_)
  exact eq_one_of_strictMono _ (strictMono_of_min c hc σ (fun τ => by
    rw [← heq]; exact hσ0 τ (mem_univ _)))

/-- Determinant of a 3-adic minor with increasing row values `r` and column values `s`. -/
theorem det3_minor (ε : ℕ → Bool) (J : ℕ) {m : ℕ} (r s : Fin m → ℕ)
    (hr : StrictMono r) (hs : StrictMono s) :
    vv 3 ((Matrix.of fun i j : Fin m => ((qR ^ (r i * s j) * hk ε (J + r i + s j) : ℚ) : ℚ_[3])).det)
      = ((-∑ i, cost3 ε J (r i) (s i) : ℤ) : WithTop ℤ) := by
  rw [← Finset.sum_neg_distrib]
  have := det_val (vv 3)
    (Matrix.of fun i j : Fin m => ((qR ^ (r i * s j) * hk ε (J + r i + s j) : ℚ) : ℚ_[3]))
    (fun i j => -cost3 ε J (r i) (s j)) (fun i j => v3_entry_cost ε J (r i) (s j)) 1
    (fun σ hσ => id_unique_min (fun i j => -cost3 ε J (r i) (s j))
      (fun i i' j j' hi hj => by have := cost3_monge ε J _ _ _ _ (hr hi) (hs hj); linarith) σ hσ)
  simpa using this

/-- The increasing column sequence `(j, m+1, ..., m+n)`. -/
def colSeq (n m j : ℕ) : Fin (n + 1) → ℕ := fun b => if (b : ℕ) = 0 then j else m + b

theorem colSeq_strictMono {n m j : ℕ} (h : j ≤ m) : StrictMono (colSeq n m j) := by
  intro a b hab
  unfold colSeq
  have : (a : ℕ) < b := hab
  split_ifs <;> omega

theorem colSeq_succ (n m j : ℕ) (b : Fin n) : colSeq n m j b.succ = m + 1 + b := by
  simp [colSeq]; ring

theorem colSeq_zero (n m j : ℕ) : colSeq n m j 0 = j := by simp [colSeq]

theorem succAbove_val_le {n : ℕ} (c : Fin (n + 1)) (a : Fin n) : c.succAbove a ≤ a.succ := by
  rcases lt_or_ge (Fin.castSucc a) c with h | h
  · rw [Fin.succAbove_of_castSucc_lt _ _ h, Fin.le_def]; simp
  · rw [Fin.succAbove_of_le_castSucc _ _ h]

/-- The `n x n` minor with columns `colSeq` minus column `c`. -/
def M3 (ε : ℕ → Bool) (J n m j : ℕ) (c : Fin (n + 1)) : ℚ :=
  (Matrix.of fun a b : Fin n => Aq ε J (a : ℕ) (colSeq n m j (c.succAbove b))).det

/-- The `n x n` determinant on the last columns `m+1, ..., m+n`. -/
def B3 (ε : ℕ → Bool) (J n m : ℕ) : ℚ :=
  (Matrix.of fun a b : Fin n => Aq ε J (a : ℕ) (m + 1 + b)).det

theorem M3_zero (ε : ℕ → Bool) (J n m j : ℕ) : M3 ε J n m j 0 = B3 ε J n m := by
  unfold M3 B3; congr 1; ext a b; simp [colSeq_succ]

/-- The `(n+1) x (n+1)` determinant on rows `(0..n-1, t)`, columns `colSeq`. -/
def D3 (ε : ℕ → Bool) (J n m t j : ℕ) : ℚ :=
  (Matrix.of fun a b : Fin (n + 1) => Aq ε J (rowSeq n t a) (colSeq n m j b)).det

theorem D3_submatrix (ε : ℕ → Bool) (J n m t j : ℕ) (c : Fin (n + 1)) :
    (Matrix.of fun a b : Fin (n + 1) => Aq ε J (rowSeq n t a) (colSeq n m j b)).submatrix
      (Fin.last n).succAbove c.succAbove =
    Matrix.of fun a b : Fin n => Aq ε J (a : ℕ) (colSeq n m j (c.succAbove b)) := by
  ext a b
  simp [rowSeq, Fin.succAbove_last]

theorem D3_expand (ε : ℕ → Bool) (J n m t j : ℕ) :
    D3 ε J n m t j = ∑ c : Fin (n + 1), (-1) ^ (n + (c : ℕ)) *
      Aq ε J t (colSeq n m j c) * M3 ε J n m j c := by
  unfold D3
  rw [Matrix.det_succ_row _ (Fin.last n)]
  refine Finset.sum_congr rfl fun c _ => ?_
  rw [D3_submatrix]
  simp only [Fin.val_last, Matrix.of_apply, rowSeq, lt_irrefl, if_false, M3]

theorem D3_zero (ε : ℕ → Bool) (J n m t j : ℕ) (ht : t < n) : D3 ε J n m t j = 0 := by
  unfold D3
  apply Matrix.det_zero_of_row_eq (i := ⟨t, by omega⟩) (j := Fin.last n)
  · intro h
    have := congrArg Fin.val h
    simp at this
    omega
  · ext b
    simp [rowSeq, ht]

/-- The kernel vector of the free column `j <= m`, pivots `m+1, ..., m+n`. -/
def kap3 (ε : ℕ → Bool) (J n m j : ℕ) (i : ℕ) : ℚ :=
  if i = j then (-1) ^ n * B3 ε J n m
  else if h : m < i ∧ i ≤ m + n then (-1) ^ (n + (i - m)) * M3 ε J n m j ⟨i - m, by omega⟩
  else 0

theorem kap3_rowdot (ε : ℕ → Bool) (J n m j t : ℕ) (hj : j ≤ m) :
    ∑ i ∈ range (m + n + 1), Aq ε J t i * kap3 ε J n m j i = D3 ε J n m t j := by
  rw [D3_expand, Fin.sum_univ_succ]
  have hsub : (∑ i ∈ range (m + n + 1), Aq ε J t i * kap3 ε J n m j i) =
      ∑ i ∈ insert j (Finset.Ico (m + 1) (m + n + 1)), Aq ε J t i * kap3 ε J n m j i := by
    symm
    apply Finset.sum_subset
    · intro i hi
      simp only [Finset.mem_insert, Finset.mem_Ico, Finset.mem_range] at hi ⊢
      omega
    · intro i _ hni
      simp only [Finset.mem_insert, Finset.mem_Ico, not_or, not_and, not_lt] at hni
      have h1 : ¬ (m < i ∧ i ≤ m + n) := fun h => by have := hni.2 (by omega); omega
      simp [kap3, hni.1, h1]
  rw [hsub, Finset.sum_insert (by simp; omega)]
  congr 1
  · rw [show kap3 ε J n m j j = (-1) ^ n * B3 ε J n m by simp [kap3]]
    simp only [Fin.val_zero, add_zero, colSeq_zero, M3_zero]
    ring
  · rw [Finset.sum_Ico_eq_sum_range, show m + n + 1 - (m + 1) = n by omega,
      ← Fin.sum_univ_eq_sum_range (fun k => Aq ε J t (m + 1 + k) * kap3 ε J n m j (m + 1 + k))]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [colSeq_succ]
    simp only [kap3]
    rw [ite_cond_eq_false _ _ (by simp; omega), dif_pos (by omega)]
    have e : (⟨m + 1 + (b : ℕ) - m, by omega⟩ : Fin (n + 1)) = b.succ := Fin.ext (by simp; omega)
    rw [e, Fin.val_succ, show m + 1 + (b : ℕ) - m = (b : ℕ) + 1 by omega]
    ring

/-- `G3` with `v3(B3) = -G3`. -/
def G3 (ε : ℕ → Bool) (J n m : ℕ) : ℤ := ∑ a : Fin n, cost3 ε J a (m + 1 + a)

theorem v3_B3 (ε : ℕ → Bool) (J n m : ℕ) :
    vq 3 (B3 ε J n m) = ((-G3 ε J n m : ℤ) : WithTop ℤ) := by
  have := det3_minor ε J (fun a : Fin n => (a : ℕ)) (fun a : Fin n => m + 1 + (a : ℕ))
    (fun a b h => h) (fun a b h => by simp only; have : (a : ℕ) < b := h; omega)
  unfold G3
  rw [← this, vq_apply, B3, cast_det_padic]
  rfl

theorem B3_ne_zero (ε : ℕ → Bool) (J n m : ℕ) : B3 ε J n m ≠ 0 := by
  intro h
  have := v3_B3 ε J n m
  rw [h, AddValuation.map_zero] at this
  exact WithTop.top_ne_coe this

theorem v3_M3_ge (ε : ℕ → Bool) (J n m j : ℕ) (hj : j ≤ m) (c : Fin (n + 1)) :
    ((-G3 ε J n m + 30 * ((colSeq n m j c : ℤ) - j) : ℤ) : WithTop ℤ) ≤
      vq 3 (M3 ε J n m j c) := by
  have hs : StrictMono (fun b : Fin n => colSeq n m j (c.succAbove b)) :=
    (colSeq_strictMono hj).comp (Fin.strictMono_succAbove c)
  have := det3_minor ε J (fun a : Fin n => (a : ℕ)) _ (fun a b h => h) hs
  have e : vq 3 (M3 ε J n m j c) =
      ((-∑ a : Fin n, cost3 ε J a (colSeq n m j (c.succAbove a)) : ℤ) : WithTop ℤ) := by
    rw [← this, vq_apply, M3, cast_det_padic]; rfl
  rw [e]
  refine WithTop.coe_le_coe.2 ?_
  have hsum : (∑ a : Fin n, (colSeq n m j (c.succAbove a) : ℤ)) + colSeq n m j c =
      j + ∑ a : Fin n, ((m + 1 + a : ℕ) : ℤ) := by
    have h1 := Fin.sum_univ_succAbove (fun b => (colSeq n m j b : ℤ)) c
    have h2 := Fin.sum_univ_succ (fun b => (colSeq n m j b : ℤ))
    simp only [colSeq_succ, colSeq_zero] at h2
    linarith
  have hpt : ∀ a : Fin n, cost3 ε J a (colSeq n m j (c.succAbove a)) +
      30 * (((m + 1 + a : ℕ) : ℤ) - colSeq n m j (c.succAbove a)) ≤ cost3 ε J a (m + 1 + a) := by
    intro a
    have hle : colSeq n m j (c.succAbove a) ≤ m + 1 + a := by
      rw [← colSeq_succ]; exact (colSeq_strictMono hj).monotone (succAbove_val_le c a)
    exact cost3_lin ε J a _ _ hle
  have := Finset.sum_le_sum fun a (_ : a ∈ (univ : Finset (Fin n))) => hpt a
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_sub_distrib] at this
  unfold G3
  linarith

/-- The normalized kernel vector `w^(j) = kap3_j / ((-1)^n B3)`, with `w^(j)_j = 1`. -/
def w3 (ε : ℕ → Bool) (J n m j i : ℕ) : ℚ := kap3 ε J n m j i / ((-1) ^ n * B3 ε J n m)

theorem sB3_ne_zero (ε : ℕ → Bool) (J n m : ℕ) : ((-1 : ℚ) ^ n * B3 ε J n m) ≠ 0 :=
  mul_ne_zero (pow_ne_zero _ (by norm_num)) (B3_ne_zero ε J n m)

theorem w3_self (ε : ℕ → Bool) (J n m j : ℕ) : w3 ε J n m j j = 1 := by
  rw [w3, show kap3 ε J n m j j = (-1) ^ n * B3 ε J n m by simp [kap3]]
  exact div_self (sB3_ne_zero ε J n m)

theorem w3_free (ε : ℕ → Bool) (J n m j i : ℕ) (hi : i ≤ m) (hij : i ≠ j) : w3 ε J n m j i = 0 := by
  simp [w3, kap3, hij, show ¬ m < i by omega]

theorem w3_out (ε : ℕ → Bool) (J n m j i : ℕ) (hi : m + n < i) (hij : i ≠ j) :
    w3 ε J n m j i = 0 := by
  simp [w3, kap3, hij, show ¬ i ≤ m + n by omega]

theorem w3_piv (ε : ℕ → Bool) (J n m j i : ℕ) (h1 : m < i) (h2 : i ≤ m + n) (hij : i ≠ j) :
    w3 ε J n m j i =
      (-1) ^ (n + (i - m)) * M3 ε J n m j ⟨i - m, by omega⟩ / ((-1) ^ n * B3 ε J n m) := by
  simp only [w3, kap3, hij, if_false, dif_pos (show m < i ∧ i ≤ m + n from ⟨h1, h2⟩)]

theorem v3_w3_piv (ε : ℕ → Bool) (J n m j i : ℕ) (hj : j ≤ m) (h1 : m < i) (h2 : i ≤ m + n) :
    ((30 * ((i : ℤ) - j) : ℤ) : WithTop ℤ) ≤ vq 3 (w3 ε J n m j i) := by
  rw [w3_piv ε J n m j i h1 h2 (by omega)]
  have hc := v3_M3_ge ε J n m j hj ⟨i - m, by omega⟩
  have hcs : colSeq n m j ⟨i - m, by omega⟩ = i := by
    simp only [colSeq]; rw [if_neg (by omega)]; omega
  rw [hcs] at hc
  have h1' : ((-G3 ε J n m + 30 * ((i : ℤ) - j) : ℤ) : WithTop ℤ) ≤
      vq 3 ((-1) ^ (n + (i - m)) * M3 ε J n m j ⟨i - m, by omega⟩) := by
    rw [AddValuation.map_mul, vq_neg_one_pow, zero_add]; exact hc
  have hB : vq 3 ((-1) ^ n * B3 ε J n m) = ((-G3 ε J n m : ℤ) : WithTop ℤ) := by
    rw [AddValuation.map_mul, vq_neg_one_pow, zero_add, v3_B3]
  have := vq_div_ge 3 _ _ (sB3_ne_zero ε J n m) _ _ h1' hB
  have e : (-G3 ε J n m + 30 * ((i : ℤ) - j) - -G3 ε J n m : ℤ) = 30 * ((i : ℤ) - j) := by ring
  rw [e] at this
  exact this

theorem v3_w3_nonneg (ε : ℕ → Bool) (J n m j i : ℕ) (hj : j ≤ m) : 0 ≤ vq 3 (w3 ε J n m j i) := by
  by_cases hij : i = j
  · subst hij; rw [w3_self]; simp
  by_cases h1 : m < i
  · by_cases h2 : i ≤ m + n
    · have := v3_w3_piv ε J n m j i hj h1 h2
      refine le_trans ?_ this
      exact_mod_cast (by omega : (0 : ℤ) ≤ 30 * ((i : ℤ) - j))
    · rw [w3_out ε J n m j i (by omega) hij]; simp
  · rw [w3_free ε J n m j i (by omega) hij]; simp

theorem w3_ker (ε : ℕ → Bool) (J n m j t : ℕ) (hj : j ≤ m) (ht : t < n) :
    ∑ i ∈ range (m + n + 1), Aq ε J t i * w3 ε J n m j i = 0 := by
  have := kap3_rowdot ε J n m j t hj
  rw [D3_zero ε J n m t j ht] at this
  simp only [w3, mul_div_assoc', ← Finset.sum_div, this, zero_div]

theorem decomp3 (ε : ℕ → Bool) (J n m : ℕ) (l : ℕ → ℚ)
    (hker : ∀ t < n, ∑ i ∈ range (m + n + 1), Aq ε J t i * l i = 0) :
    ∀ i ≤ m + n, l i = ∑ j ∈ range (m + 1), l j * w3 ε J n m j i := by
  set r : ℕ → ℚ := fun i => l i - ∑ j ∈ range (m + 1), l j * w3 ε J n m j i with hr
  have hr1 : ∀ i ≤ m, r i = 0 := by
    intro i hi
    simp only [hr]
    rw [Finset.sum_eq_single i]
    · rw [w3_self, mul_one, sub_self]
    · intro j _ hji; rw [w3_free ε J n m j i hi (Ne.symm hji), mul_zero]
    · intro h; simp at h; omega
  have hr2 : ∀ t < n, ∑ b : Fin n, Aq ε J t (m + 1 + b) * r (m + 1 + b) = 0 := by
    intro t ht
    have h1 : ∑ b : Fin n, Aq ε J t (m + 1 + b) * r (m + 1 + b) =
        ∑ i ∈ range (m + n + 1), Aq ε J t i * r i := by
      rw [Fin.sum_univ_eq_sum_range (fun k => Aq ε J t (m + 1 + k) * r (m + 1 + k)) n]
      have e := Finset.sum_Ico_eq_sum_range (fun i => Aq ε J t i * r i) (m + 1) (m + n + 1)
      rw [show m + n + 1 - (m + 1) = n by omega] at e
      rw [← e, ← Finset.sum_range_add_sum_Ico _ (show m + 1 ≤ m + n + 1 by omega)]
      rw [Finset.sum_eq_zero (s := range (m + 1)) fun i hi => by
        rw [hr1 i (by simp at hi; omega), mul_zero], zero_add]
    rw [h1]
    have h2 : ∑ i ∈ range (m + n + 1), Aq ε J t i * r i =
        ∑ i ∈ range (m + n + 1), Aq ε J t i * l i -
        ∑ j ∈ range (m + 1), l j *
          ∑ i ∈ range (m + n + 1), Aq ε J t i * w3 ε J n m j i := by
      simp only [hr, mul_sub, Finset.sum_sub_distrib, Finset.mul_sum]
      congr 1
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring
    rw [h2, hker t ht]
    rw [Finset.sum_eq_zero]
    · simp
    · intro j hj
      rw [w3_ker ε J n m j t (by simp at hj; omega) ht, mul_zero]
  have hr3 : ∀ b : Fin n, r (m + 1 + b) = 0 := by
    have hdet : (Matrix.of fun a b : Fin n => Aq ε J (a : ℕ) (m + 1 + b)).det ≠ 0 :=
      B3_ne_zero ε J n m
    have := Matrix.eq_zero_of_mulVec_eq_zero hdet
      (v := fun b : Fin n => r (m + 1 + b)) (by
        ext a
        simp only [Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.zero_apply]
        exact hr2 a a.2)
    intro b
    exact congrFun this b
  intro i hi
  have : r i = 0 := by
    by_cases h : i ≤ m
    · exact hr1 i h
    · have := hr3 ⟨i - m - 1, by omega⟩
      simp only at this
      rwa [show m + 1 + (i - m - 1) = i by omega] at this
  simpa [hr, sub_eq_zero] using this

/-- `phi3 k` with `v3(f_k) = -phi3 k`. -/
def phi3 (ε : ℕ → Bool) (k : ℕ) : ℤ := 8 * triC k + 30 * k + bigE ε k + 15

theorem v3_f (ε : ℕ → Bool) (k : ℕ) : vq 3 (fk ε k) = ((-phi3 ε k : ℤ) : WithTop ℤ) := by
  rw [vq_apply, fk, v3_entry, ← WithTop.LinearOrderedAddCommGroup.coe_neg]
  congr 1

theorem phi3_step (ε : ℕ → Bool) (k : ℕ) : phi3 ε k + 30 ≤ phi3 ε (k + 1) := by
  unfold phi3
  have h1 := triC_mono k (k + 1) (by omega)
  have h2 := (bigE_add_le ε k 1).1
  have h1' : (triC k : ℤ) ≤ triC (k + 1) := by exact_mod_cast h1
  have h2' : (bigE ε k : ℤ) ≤ bigE ε (k + 1) := by exact_mod_cast h2
  push_cast
  linarith

theorem v3_H (ε : ℕ → Bool) (K : ℕ) : vq 3 (Hj ε (K + 1)) = ((-phi3 ε K : ℤ) : WithTop ℤ) := by
  induction K with
  | zero => simp [Hj, v3_f]
  | succ K ih =>
    rw [Hj, Finset.sum_range_succ, ← Hj, add_comm, AddValuation.map_add_eq_of_lt_left, v3_f]
    rw [v3_f, ih]
    have := phi3_step ε K
    exact_mod_cast (by linarith : -phi3 ε (K + 1) < -phi3 ε K)

/-- `eta3 i = 8 L_i - phi3 (J+i-1)`, the valuation of `W_i H_(J+i)` when `J+i >= 1`. -/
def eta3 (ε : ℕ → Bool) (J i : ℕ) : ℤ := 8 * (Lj J i : ℤ) - phi3 ε (J + i - 1)

theorem v3_WH (ε : ℕ → Bool) (J i : ℕ) (hJi : 1 ≤ J + i) :
    vq 3 (Wj J i * Hj ε (J + i)) = ((eta3 ε J i : ℤ) : WithTop ℤ) := by
  rw [AddValuation.map_mul, v3_W, show J + i = (J + i - 1) + 1 by omega, v3_H,
    ← WithTop.coe_add]
  congr 1

theorem WH_zero (ε : ℕ → Bool) (J i : ℕ) (hJi : J + i = 0) : Wj J i * Hj ε (J + i) = 0 := by
  rw [hJi]; simp [Hj]

theorem eta3_diff (ε : ℕ → Bool) (J i u : ℕ) (hJi : 1 ≤ J + i) :
    eta3 ε J (i + u) = eta3 ε J i - 22 * u - ((bigE ε (J + i - 1 + u) : ℤ) - bigE ε (J + i - 1)) := by
  obtain ⟨x, hx⟩ : ∃ x, J + i = x + 1 := ⟨J + i - 1, by omega⟩
  have hx1 : J + i - 1 = x := by omega
  have hx2 : J + (i + u) - 1 = x + u := by omega
  unfold eta3 phi3
  rw [hx1, hx2]
  have h1 : (Lj J (i + u) : ℤ) = triC i + triC u + i * u + J * (i + u) := by
    unfold Lj; rw [triC_add]; push_cast; ring
  have h2 : (Lj J i : ℤ) = triC i + J * i := by unfold Lj; push_cast; ring
  have h3 : (triC (x + u) : ℤ) = triC x + triC u + x * u := by rw [triC_add]; push_cast; ring
  have h4 : (J : ℤ) + i = x + 1 := by exact_mod_cast hx
  push_cast
  linear_combination 8 * h1 - 8 * h2 - 8 * h3 + 8 * (u : ℤ) * h4

theorem eta3_bounds (ε : ℕ → Bool) (J i k : ℕ) (hJi : 1 ≤ J + i) (hik : i ≤ k) :
    eta3 ε J i - 23 * ((k : ℤ) - i) ≤ eta3 ε J k ∧
      eta3 ε J k + 22 * ((k : ℤ) - i) ≤ eta3 ε J i := by
  obtain ⟨u, rfl⟩ := Nat.exists_eq_add_of_le hik
  have h := eta3_diff ε J i u hJi
  have hE := bigE_add_le ε (J + i - 1) u
  have hE1 : (bigE ε (J + i - 1) : ℤ) ≤ bigE ε (J + i - 1 + u) := by exact_mod_cast hE.1
  have hE2 : (bigE ε (J + i - 1 + u) : ℤ) ≤ bigE ε (J + i - 1) + u := by exact_mod_cast hE.2
  push_cast
  constructor <;> linarith

theorem vq_int_nonneg (p : ℕ) [Fact p.Prime] (z : ℤ) : 0 ≤ vq p (z : ℚ) := by
  rw [vq_nonneg_iff]
  simpa using Padic.norm_int_le_one (p := p) z

theorem v3_U_w0 (ε : ℕ → Bool) (J n m : ℕ) : vq 3 (UQ J (m + n) (w3 ε J n m 0)) = 0 := by
  unfold UQ
  have := val_sum_eq_of_unique (vq 3) (range (m + n + 1)) (fun i => Wj J i * w3 ε J n m 0 i) 0
    (by simp) 0 (by rw [w3_self, mul_one, v3_W]; simp [Lj, triC]) (fun i hi hi0 => by
      by_cases h1 : m < i
      · rw [AddValuation.map_mul, v3_W]
        have := v3_w3_piv ε J n m 0 i (by omega) h1 (by simp at hi; omega)
        refine le_trans ?_ (wt_add_le le_rfl this)
        exact_mod_cast (by omega : (0 : ℤ) + 1 ≤ ((8 * Lj J i : ℕ) : ℤ) + 30 * ((i : ℤ) - (0 : ℕ)))
      · rw [w3_free ε J n m 0 i (by omega) hi0, mul_zero, AddValuation.map_zero]; exact le_top)
  simpa using this

theorem v3_term_piv (ε : ℕ → Bool) (J n m j i : ℕ) (hj : j ≤ m) (hm : 1 ≤ m) (h1 : m < i)
    (h2 : i ≤ m + n) :
    ((eta3 ε J m + 1 + 30 * ((m : ℤ) - j) : ℤ) : WithTop ℤ) ≤
      vq 3 (Wj J i * w3 ε J n m j i * Hj ε (J + i)) := by
  rw [show Wj J i * w3 ε J n m j i * Hj ε (J + i) = w3 ε J n m j i * (Wj J i * Hj ε (J + i)) by
    ring, AddValuation.map_mul, v3_WH ε J i (by omega)]
  have hw := v3_w3_piv ε J n m j i hj h1 h2
  have he := (eta3_bounds ε J m i (by omega) h1.le).1
  refine le_trans ?_ (wt_add_le hw le_rfl)
  exact_mod_cast (by linarith : eta3 ε J m + 1 + 30 * ((m : ℤ) - j) ≤
    30 * ((i : ℤ) - j) + eta3 ε J i)

theorem v3_V_wm (ε : ℕ → Bool) (J n m : ℕ) (hm : 1 ≤ m) :
    vq 3 (VQ ε J (m + n) (w3 ε J n m m)) = ((eta3 ε J m : ℤ) : WithTop ℤ) := by
  unfold VQ
  apply val_sum_eq_of_unique _ _ _ m (Finset.mem_range.2 (by omega))
  · rw [w3_self, mul_one, v3_WH ε J m (by omega)]
  · intro i hi him
    by_cases h1 : m < i
    · have := v3_term_piv ε J n m m i le_rfl hm h1 (by simp at hi; omega)
      simpa using this
    · rw [w3_free ε J n m m i (by omega) him, mul_zero, zero_mul, AddValuation.map_zero]
      exact le_top

theorem v3_V_w0 (ε : ℕ → Bool) (J n m : ℕ) (hm : 1 ≤ m) :
    ((eta3 ε J m + 1 : ℤ) : WithTop ℤ) ≤ vq 3 (VQ ε J (m + n) (w3 ε J n m 0)) := by
  unfold VQ
  apply AddValuation.map_le_sum
  intro i hi
  by_cases h1 : m < i
  · have := v3_term_piv ε J n m 0 i (by omega) hm h1 (by simp at hi; omega)
    refine le_trans ?_ this
    exact_mod_cast (by omega : eta3 ε J m + 1 ≤ eta3 ε J m + 1 + 30 * ((m : ℤ) - (0 : ℕ)))
  · by_cases hi0 : i = 0
    · subst hi0
      rw [w3_self, mul_one]
      by_cases hJ : J = 0
      · rw [WH_zero ε J 0 (by omega), AddValuation.map_zero]; exact le_top
      · rw [v3_WH ε J 0 (by omega)]
        have := (eta3_bounds ε J 0 m (by omega) (by omega)).2
        exact_mod_cast (by push_cast at this; linarith : eta3 ε J m + 1 ≤ eta3 ε J 0)
    · rw [w3_free ε J n m 0 i (by omega) hi0, mul_zero, zero_mul, AddValuation.map_zero]
      exact le_top

theorem v3_V_wj (ε : ℕ → Bool) (J n m j : ℕ) (hj : j ≤ m) (hm : 1 ≤ m) :
    ((eta3 ε J m : ℤ) : WithTop ℤ) ≤ vq 3 (VQ ε J (m + n) (w3 ε J n m j)) := by
  unfold VQ
  apply AddValuation.map_le_sum
  intro i hi
  by_cases h1 : m < i
  · have := v3_term_piv ε J n m j i hj hm h1 (by simp at hi; omega)
    refine le_trans ?_ this
    exact_mod_cast (by omega : eta3 ε J m ≤ eta3 ε J m + 1 + 30 * ((m : ℤ) - j))
  · by_cases hij : i = j
    · subst hij
      rw [w3_self, mul_one]
      by_cases hJ : J + i = 0
      · rw [WH_zero ε J i hJ, AddValuation.map_zero]; exact le_top
      · rw [v3_WH ε J i (by omega)]
        have := (eta3_bounds ε J i m (by omega) hj).2
        exact_mod_cast (by linarith : eta3 ε J m ≤ eta3 ε J i)
    · rw [w3_free ε J n m j i (by omega) hij, mul_zero, zero_mul, AddValuation.map_zero]
      exact le_top

theorem v3_V_ker (ε : ℕ → Bool) (J n m : ℕ) (hm : 1 ≤ m) (l : ℕ → ℤ)
    (hker : ∀ t < n, ∑ i ∈ range (m + n + 1), Aq ε J t i * (l i : ℚ) = 0) :
    ((eta3 ε J m : ℤ) : WithTop ℤ) ≤ vq 3 (VQ ε J (m + n) (fun i => (l i : ℚ))) := by
  have hdec := decomp3 ε J n m (fun i => (l i : ℚ)) hker
  rw [VQ_congr ε J (m + n) _ (fun i => ∑ j ∈ range (m + 1), (l j : ℚ) * w3 ε J n m j i) hdec,
    VQ_lin ε J (m + n) _ (fun j => (l j : ℚ)) (fun j i => w3 ε J n m j i)]
  apply AddValuation.map_le_sum
  intro j hj
  rw [AddValuation.map_mul]
  have := wt_add_le (vq_int_nonneg 3 (l j)) (v3_V_wj ε J n m j (by simp at hj; omega) hm)
  simpa using this

end threeadic

section image

theorem vq_ge_iff_dvd (p : ℕ) [Fact p.Prime] (z : ℤ) (k : ℕ) :
    ((k : ℤ) : WithTop ℤ) ≤ vq p (z : ℚ) ↔ (p : ℤ) ^ k ∣ z := by
  rw [vq_apply, vv_ge_iff_norm, one_div_pow_eq, Rat.cast_intCast]
  exact_mod_cast Padic.norm_int_le_pow_iff_dvd z k

theorem vq_int_unit (p : ℕ) [Fact p.Prime] (z : ℤ) (h : ¬ (p : ℤ) ∣ z) : vq p (z : ℚ) = 0 := by
  rw [vq_apply, Rat.cast_intCast]; exact vv_int_unit p h

theorem wt_sub_le (x : WithTop ℤ) (a b : ℤ) (h : ((b : ℤ) : WithTop ℤ) ≤ x + ((a : ℤ) : WithTop ℤ)) :
    ((b - a : ℤ) : WithTop ℤ) ≤ x := by
  induction x using WithTop.recTopCoe with
  | top => exact le_top
  | coe w =>
    have : b ≤ w + a := by exact_mod_cast h
    exact_mod_cast (by omega : b - a ≤ w)

/-- `x` lies in `Z[1/6]`. -/
def IsS (x : ℚ) : Prop := ∃ k : ℕ, ∃ z : ℤ, x * 6 ^ k = z

theorem IsS.int (z : ℤ) : IsS z := ⟨0, z, by simp⟩

theorem IsS.add {x y : ℚ} (hx : IsS x) (hy : IsS y) : IsS (x + y) := by
  obtain ⟨k, z, hz⟩ := hx
  obtain ⟨k', z', hz'⟩ := hy
  refine ⟨k + k', z * 6 ^ k' + z' * 6 ^ k, ?_⟩
  push_cast; rw [← hz, ← hz']; ring

theorem IsS.mul {x y : ℚ} (hx : IsS x) (hy : IsS y) : IsS (x * y) := by
  obtain ⟨k, z, hz⟩ := hx
  obtain ⟨k', z', hz'⟩ := hy
  refine ⟨k + k', z * z', ?_⟩
  push_cast; rw [← hz, ← hz']; ring

theorem IsS.pow {x : ℚ} (hx : IsS x) (a : ℕ) : IsS (x ^ a) := by
  induction a with
  | zero => simpa using IsS.int 1
  | succ a ih => rw [pow_succ]; exact ih.mul hx

theorem IsS.sum {α : Type} (s : Finset α) (f : α → ℚ) (h : ∀ i ∈ s, IsS (f i)) :
    IsS (∑ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using IsS.int 0
  | insert a s ha ih =>
    rw [Finset.sum_insert ha]
    exact (h a (mem_insert_self a s)).add (ih fun i hi => h i (mem_insert_of_mem hi))

theorem IsS.inv_two : IsS (2⁻¹) := ⟨1, 3, by norm_num⟩

theorem IsS.inv_three : IsS (3⁻¹) := ⟨1, 2, by norm_num⟩

theorem IsS_hk (ε : ℕ → Bool) (k : ℕ) : IsS (hk ε k) := by
  obtain ⟨N, -, -, h⟩ := hk_form ε k
  rw [h, div_eq_mul_inv, ← inv_pow]
  exact (((IsS.int 2).pow _).mul (IsS.int N)).mul (IsS.inv_three.pow _)

theorem IsS_q : IsS qR := by
  rw [qR, div_eq_mul_inv, ← inv_pow]
  exact ((IsS.int 2).pow _).mul (IsS.inv_three.pow _)

theorem IsS_W (J i : ℕ) : IsS (Wj J i) := by
  have : qR⁻¹ = (3 : ℚ) ^ 8 * (2⁻¹) ^ 10 := by norm_num [qR]
  rw [Wj, ← inv_pow, this]
  exact (((IsS.int 3).pow _).mul (IsS.inv_two.pow _)).pow _

theorem IsS_H (ε : ℕ → Bool) (j : ℕ) : IsS (Hj ε j) :=
  IsS.sum _ _ fun k _ => (IsS_q.pow _).mul (IsS_hk ε k)

theorem IsS_c : IsS cR := by
  rw [cR, div_eq_mul_inv, ← inv_pow]
  exact ((IsS.int 2).pow _).mul (IsS.inv_three.pow _)

theorem int_of_IsS (x : ℚ) (hx : IsS x) (h2 : 0 ≤ vq 2 x) (h3 : 0 ≤ vq 3 x) :
    ∃ z : ℤ, (z : ℚ) = x := by
  obtain ⟨k, z, hz⟩ := hx
  have hden : (x.den : ℤ) ∣ 6 ^ k := by
    have hx' : x = Rat.divInt z (6 ^ k) := by
      rw [Rat.divInt_eq_div]; push_cast; rw [← hz]; field_simp
    have := Rat.den_dvd z (6 ^ k)
    rw [← hx'] at this
    exact this
  have hc : ∀ (p : ℕ) [Fact p.Prime], 0 ≤ vq p x → Nat.Coprime p x.den := by
    intro p _ h
    rw [vq_nonneg_iff] at h
    have hu := PadicInt.isUnit_den x h
    rw [PadicInt.isUnit_iff] at hu
    rw [Nat.Prime.coprime_iff_not_dvd Fact.out]
    intro hd
    have h2 := (PadicInt.norm_int_lt_one_iff_dvd (p := p) (x.den : ℤ)).2 (by exact_mod_cast hd)
    push_cast at h2
    rw [hu] at h2
    exact lt_irrefl _ h2
  have c6 : Nat.Coprime x.den (6 ^ k) := by
    apply Nat.Coprime.pow_right
    rw [show (6 : ℕ) = 2 * 3 by norm_num]
    exact Nat.Coprime.mul_right (hc 2 h2).symm (hc 3 h3).symm
  have h1 : x.den = 1 := Nat.Coprime.eq_one_of_dvd c6 (by exact_mod_cast hden)
  exact ⟨x.num, Rat.coe_int_num_of_den_eq_one h1⟩

theorem v2_27 : vq 2 (27 : ℚ) = 0 := by
  have := vq_int_unit 2 27 (by norm_num); simpa using this

theorem v2_35 : vq 2 (35 : ℚ) = 0 := by
  have := vq_int_unit 2 35 (by norm_num); simpa using this

theorem v3_35 : vq 3 (35 : ℚ) = 0 := by
  have := vq_int_unit 3 35 (by norm_num); simpa using this

theorem v3_27 : vq 3 (27 : ℚ) = ((3 : ℤ) : WithTop ℤ) := by
  have := vv_p_pow 3 3
  rw [vq_apply]; push_cast at this ⊢; norm_num at this ⊢; exact this

theorem v2_c : vq 2 cR = ((11 : ℤ) : WithTop ℤ) := by
  have e1 := vv_p_pow 2 11
  have e3 := vv_int_pow_unit 2 (q := 3) (by norm_num) 7
  simp only [Nat.cast_ofNat, Int.cast_ofNat] at e1 e3
  have : ((cR : ℚ) : ℚ_[2]) = (2 : ℚ_[2]) ^ 11 / (3 : ℚ_[2]) ^ 7 := by simp [cR]
  rw [vq_apply, this, AddValuation.map_div, e1, e3]
  rfl

theorem v3_c : vq 3 cR = ((-7 : ℤ) : WithTop ℤ) := by
  have e1 := vv_p_pow 3 7
  have e3 := vv_int_pow_unit 3 (q := 2) (by norm_num) 11
  simp only [Nat.cast_ofNat, Int.cast_ofNat] at e1 e3
  have : ((cR : ℚ) : ℚ_[3]) = (2 : ℚ_[3]) ^ 11 / (3 : ℚ_[3]) ^ 7 := by simp [cR]
  rw [vq_apply, this, AddValuation.map_div, e1, e3]
  rfl

theorem v2_Usum_ge (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    ((-(D2I J d : ℤ) : ℤ) : WithTop ℤ) ≤ vq 2 (Usum J d l) := by
  apply AddValuation.map_le_sum
  intro j _
  rw [AddValuation.map_mul, v2_W]
  refine le_trans ?_ (wt_add_le le_rfl (vq_int_nonneg 2 (l j)))
  have := Lj_mono J j d (by omega)
  exact_mod_cast (by unfold D2I; push_cast; omega :
    -((D2I J d : ℕ) : ℤ) ≤ -((10 * Lj J j : ℕ) : ℤ) + 0)

theorem v3_UQ_nonneg (J d : ℕ) (l : ℕ → ℚ) (h : ∀ i, 0 ≤ vq 3 (l i)) : 0 ≤ vq 3 (UQ J d l) := by
  apply AddValuation.map_le_sum
  intro i _
  rw [AddValuation.map_mul, v3_W]
  have := add_le_add (show (0 : WithTop ℤ) ≤ (((8 * Lj J i : ℕ) : ℤ) : WithTop ℤ) by
    exact_mod_cast (Int.natCast_nonneg _)) (h i)
  simpa using this

theorem v3_Usum_nonneg (J d : ℕ) (l : Fin (d + 1) → ℤ) : 0 ≤ vq 3 (Usum J d l) := by
  rw [Usum_eq]; exact v3_UQ_nonneg J d _ fun i => vq_int_nonneg 3 _

theorem v2_S_nonneg (ε : ℕ → Bool) : 0 ≤ vv 2 (Ssrc ε) := by
  have := vv_ge_tsum _ _ (summable_fq ε).hasSum 0 (fun k => by
    unfold fk
    rw [v2_entry]
    exact_mod_cast (Int.natCast_nonneg _))
  simpa [Ssrc] using this

theorem v2_xi_nonneg (ε : ℕ → Bool) : 0 ≤ vv 2 (xiSrc ε) := by
  unfold xiSrc
  rw [AddValuation.map_div, AddValuation.map_neg]
  have h27 : vv 2 (27 : ℚ_[2]) = 0 := by have := v2_27; rw [vq_apply] at this; simpa using this
  rw [h27, sub_zero]
  refine le_trans (le_min ?_ ?_) (AddValuation.map_add _ _ _)
  · have := v2_35; rw [vq_apply] at this; simp at this ⊢
  · rw [AddValuation.map_mul]
    have := wt_add_le (a := 11) (b := 0) (le_of_eq v2_c.symm) (by simpa using v2_S_nonneg ε)
    exact le_trans (by norm_num) this

theorem xi_id (ε : ℕ → Bool) (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    (((imgMap ε J d l).1 : ℚ) : ℚ_[2]) * xiSrc ε + (((imgMap ε J d l).2 : ℚ) : ℚ_[2]) =
      -((cR : ℚ) : ℚ_[2]) * Lam ε J d l := by
  simp only [imgMap, xiSrc, Lam]
  push_cast
  field_simp
  ring

theorem v2_Lam_ge (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ)
    (l : Fin (d + 1) → ℤ) (hl : l ∈ kerGamma ε J n d) :
    (((nuI ε J n : ℕ) : ℤ) : WithTop ℤ) ≤ vv 2 (Lam ε J d l) := by
  have hker := (mem_ker_iff ε J n d l).1 hl
  have h1 := (v2_Lam_gamma ε J n d hn hd (extZ l) hker).1
  rw [nuZ_eq ε J n hn, ← Lam_eq] at h1
  exact h1

/-- The 2-adic congruence `v2(a xi + b) >= 11 + nu` on `Gamma`. -/
theorem v2_cong (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ)
    (l : Fin (d + 1) → ℤ) (hl : l ∈ kerGamma ε J n d) :
    ((11 + nuI ε J n : ℤ) : WithTop ℤ) ≤
      vv 2 ((((imgMap ε J d l).1 : ℚ) : ℚ_[2]) * xiSrc ε + (((imgMap ε J d l).2 : ℚ) : ℚ_[2])) := by
  rw [xi_id, AddValuation.map_mul, AddValuation.map_neg]
  have h := v2_c; rw [vq_apply] at h
  rw [h]
  exact wt_add_le le_rfl (v2_Lam_ge ε n hn d hd J l hl)

theorem v2_b_ge (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ)
    (l : Fin (d + 1) → ℤ) (hl : l ∈ kerGamma ε J n d) :
    ((-(D2I J d : ℤ) : ℤ) : WithTop ℤ) ≤ vq 2 (imgMap ε J d l).2 := by
  have e : (((imgMap ε J d l).2 : ℚ) : ℚ_[2]) =
      ((((imgMap ε J d l).1 : ℚ) : ℚ_[2]) * xiSrc ε + (((imgMap ε J d l).2 : ℚ) : ℚ_[2])) +
        (-(xiSrc ε * (((imgMap ε J d l).1 : ℚ) : ℚ_[2]))) := by ring
  rw [vq_apply, e]
  refine le_trans (le_min ?_ ?_) (AddValuation.map_add _ _ _)
  · refine le_trans ?_ (v2_cong ε n hn d hd J l hl)
    exact_mod_cast (by omega : -((D2I J d : ℕ) : ℤ) ≤ 11 + nuI ε J n)
  · rw [AddValuation.map_neg, AddValuation.map_mul]
    have ha : ((-(D2I J d : ℤ) : ℤ) : WithTop ℤ) ≤ vq 2 (imgMap ε J d l).1 := by
      simp only [imgMap]
      rw [AddValuation.map_mul, v2_27, zero_add]
      exact v2_Usum_ge J d l
    have := wt_add_le (a := 0) (by simpa using v2_xi_nonneg ε) ha
    rw [vq_apply] at this
    simpa using this

theorem UQ_smul (J d : ℕ) (c : ℚ) (l : ℕ → ℚ) : UQ J d (fun i => c * l i) = c * UQ J d l := by
  unfold UQ; rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring

theorem VQ_smul (ε : ℕ → Bool) (J d : ℕ) (c : ℚ) (l : ℕ → ℚ) :
    VQ ε J d (fun i => c * l i) = c * VQ ε J d l := by
  unfold VQ; rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring

theorem LamQ_smul (ε : ℕ → Bool) (J d : ℕ) (c : ℚ) (l : ℕ → ℚ) :
    LamQ ε J d (fun i => c * l i) = ((c : ℚ) : ℚ_[2]) * LamQ ε J d l := by
  unfold LamQ; rw [UQ_smul, VQ_smul]; push_cast; ring

theorem det_img (ε : ℕ → Bool) (J d : ℕ) (y1 y2 : Fin (d + 1) → ℤ) :
    ((((imgMap ε J d y1).1 * (imgMap ε J d y2).2 - (imgMap ε J d y2).1 * (imgMap ε J d y1).2 : ℚ)
      : ℚ_[2])) = 27 * ((cR : ℚ) : ℚ_[2]) *
        (((Usum J d y2 : ℚ) : ℚ_[2]) * Lam ε J d y1 - ((Usum J d y1 : ℚ) : ℚ_[2]) * Lam ε J d y2) := by
  simp only [imgMap, Lam]
  push_cast
  ring

theorem elems2 (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ) :
    ∃ y1 ∈ kerGamma ε J n d, ∃ y2 ∈ kerGamma ε J n d,
      vq 2 (imgMap ε J d y1).1 = ((-(D2I J d : ℤ) : ℤ) : WithTop ℤ) ∧
      vq 2 ((imgMap ε J d y1).1 * (imgMap ε J d y2).2 - (imgMap ε J d y2).1 * (imgMap ε J d y1).2)
        = ((11 + nuI ε J n - D2I J d : ℤ) : WithTop ℤ) := by
  obtain ⟨m, -, hm2, Y, hY⟩ := exists_y2 ε J n d
  have hU : ∀ j, n ≤ j → j ≤ d → Usum J d (Y j) = m * UQ J d (gv ε J n j) := by
    intro j h1 h2
    rw [Usum_eq, UQ_congr J d _ (fun i => (m : ℚ) * gv ε J n j i) (hY j h1 h2).2, UQ_smul]
  have hL : ∀ j, n ≤ j → j ≤ d → Lam ε J d (Y j) = ((m : ℚ) : ℚ_[2]) * LamQ ε J d (gv ε J n j) := by
    intro j h1 h2
    rw [Lam_eq, LamQ_congr ε J d _ (fun i => (m : ℚ) * gv ε J n j i) (hY j h1 h2).2, LamQ_smul]
  have hm : vq 2 (m : ℚ) = 0 := by
    have := vq_int_unit 2 (m : ℤ) (by exact_mod_cast hm2); simpa using this
  refine ⟨Y d, (hY d (by omega) le_rfl).1, Y n, (hY n le_rfl (by omega)).1, ?_, ?_⟩
  · simp only [imgMap]
    rw [AddValuation.map_mul, v2_27, zero_add, hU d (by omega) le_rfl, AddValuation.map_mul, hm,
      zero_add, v2_U_gv ε J n d d (by omega) le_rfl]
    rfl
  · rw [vq_apply, det_img, hU d (by omega) le_rfl, hU n le_rfl (by omega), hL d (by omega) le_rfl,
      hL n le_rfl (by omega)]
    have e : ((((m : ℚ) * UQ J d (gv ε J n n) : ℚ)) : ℚ_[2]) * (((m : ℚ) : ℚ_[2]) *
        LamQ ε J d (gv ε J n d)) - (((m * UQ J d (gv ε J n d) : ℚ)) : ℚ_[2]) *
        (((m : ℚ) : ℚ_[2]) * LamQ ε J d (gv ε J n n)) =
        (((m : ℚ) ^ 2 : ℚ) : ℚ_[2]) * (-(((UQ J d (gv ε J n d) : ℚ) : ℚ_[2]) *
          LamQ ε J d (gv ε J n n)) + ((UQ J d (gv ε J n n) : ℚ) : ℚ_[2]) *
          LamQ ε J d (gv ε J n d)) := by push_cast; ring
    rw [e]
    have hc := v2_c; rw [vq_apply] at hc
    have hm' : vv 2 (((m : ℚ) ^ 2 : ℚ) : ℚ_[2]) = 0 := by
      rw [← vq_apply, AddValuation.map_pow, hm, nsmul_zero]
    have h27 : vv 2 (27 : ℚ_[2]) = 0 := by have := v2_27; rw [vq_apply] at this; simpa using this
    have hT2 : vv 2 (-(((UQ J d (gv ε J n d) : ℚ) : ℚ_[2]) * LamQ ε J d (gv ε J n n))) =
        ((nuI ε J n - D2I J d : ℤ) : WithTop ℤ) := by
      rw [AddValuation.map_neg, AddValuation.map_mul, ← vq_apply, v2_U_gv ε J n d d (by omega) le_rfl,
        v2_Lam_gv ε J n d n hn le_rfl (by omega), show tauJ ε J n n - gam ε J n = nuZ ε J n from rfl,
        nuZ_eq ε J n hn, ← WithTop.coe_add]
      congr 1; unfold D2I; push_cast; ring
    have hT1 : ((nuI ε J n - D2I J d + 1 : ℤ) : WithTop ℤ) ≤
        vv 2 (((UQ J d (gv ε J n n) : ℚ) : ℚ_[2]) * LamQ ε J d (gv ε J n d)) := by
      rw [AddValuation.map_mul, ← vq_apply, v2_U_gv ε J n d n le_rfl (by omega),
        v2_Lam_gv ε J n d d hn (by omega) le_rfl, ← WithTop.coe_add]
      refine WithTop.coe_le_coe.2 ?_
      have h1 := Kj_ge ε J n d hn (by omega)
      have h2 := nuZ_eq ε J n hn
      have h3 := Lj_mono J n d (by omega)
      unfold nuZ at h2
      unfold D2I
      push_cast
      omega
    rw [AddValuation.map_mul, AddValuation.map_mul, AddValuation.map_mul, h27, hc, hm',
      AddValuation.map_add_eq_of_lt_left, hT2]
    · rw [zero_add, zero_add, ← WithTop.coe_add]
      congr 1; ring
    · rw [hT2]; exact lt_of_lt_of_le (by exact_mod_cast Int.lt_succ _) hT1

theorem D3_eq (ε : ℕ → Bool) (J n m : ℕ) (hm : 1 ≤ m) :
    (D3I ε J n (m + n) : ℤ) = 7 - eta3 ε J m := by
  obtain ⟨x, hx⟩ : ∃ x, J + m = x + 1 := ⟨J + m - 1, by omega⟩
  have e1 : J + (m + n) - n - 1 = x := by omega
  have e2 : J + m - 1 = x := by omega
  unfold D3I eta3 phi3 Lj
  rw [e1, e2]
  have h1 := triC_add x 1
  have h2 := triC_add J m
  rw [← hx, h2] at h1
  have h0 : triC 1 = 0 := rfl
  rw [h0] at h1
  have key : (triC J : ℤ) + triC m + J * m = triC x + x := by exact_mod_cast (by omega :
    triC J + triC m + J * m = triC x + x)
  push_cast
  linarith

theorem v3_b_ge (ε : ℕ → Bool) (n : ℕ) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ)
    (l : Fin (d + 1) → ℤ) (hl : l ∈ kerGamma ε J n d) :
    ((-(D3I ε J n d : ℤ) : ℤ) : WithTop ℤ) ≤ vq 3 (imgMap ε J d l).2 := by
  obtain ⟨m, rfl⟩ : ∃ m, d = m + n := ⟨d - n, by omega⟩
  have hm : 1 ≤ m := by omega
  have hker := (mem_ker_iff ε J n (m + n) l).1 hl
  have hV := v3_V_ker ε J n m hm (extZ l) hker
  rw [← Vsum_eq] at hV
  simp only [imgMap]
  refine le_trans (le_min ?_ ?_) (AddValuation.map_add _ _ _)
  · rw [AddValuation.map_mul, v3_35, zero_add]
    refine le_trans ?_ (v3_Usum_nonneg J (m + n) l)
    exact_mod_cast (by omega : -((D3I ε J n (m + n) : ℕ) : ℤ) ≤ 0)
  · rw [AddValuation.map_mul, v3_c]
    have := wt_add_le (le_refl ((-7 : ℤ) : WithTop ℤ)) hV
    refine le_trans ?_ this
    have := D3_eq ε J n m hm
    exact_mod_cast (by omega : -((D3I ε J n (m + n) : ℕ) : ℤ) ≤ -7 + eta3 ε J m)

theorem exists_y3 (ε : ℕ → Bool) (J n m : ℕ) :
    ∃ k : ℕ, 0 < k ∧ ¬ 3 ∣ k ∧ ∃ Y : ℕ → Fin (m + n + 1) → ℤ, ∀ j ≤ m,
      Y j ∈ kerGamma ε J n (m + n) ∧ ∀ i ≤ m + n, (extZ (Y j) i : ℚ) = k * w3 ε J n m j i := by
  classical
  obtain ⟨k, hk0, hz, hp⟩ := exists_scale ((range (m + 1)) ×ˢ (range (m + n + 1)))
    (fun a => w3 ε J n m a.1 a.2)
  have h3 : ¬ 3 ∣ k := hp 3 (fun a ha => by
    rw [← vq_nonneg_iff]
    exact v3_w3_nonneg ε J n m a.1 a.2 (by simp at ha; omega))
  choose! Z hZ using hz
  refine ⟨k, hk0, h3, fun j => finV (m + n) (fun i => Z (j, i)), fun j hj => ?_⟩
  have hv : ∀ i ≤ m + n, (extZ (finV (m + n) (fun i => Z (j, i))) i : ℚ) = k * w3 ε J n m j i := by
    intro i hi
    rw [extZ_finV (m + n) _ i hi]
    exact hZ (j, i) (by simp; omega)
  refine ⟨?_, hv⟩
  rw [mem_ker_iff]
  intro t ht
  rw [Finset.sum_congr rfl fun i hi => by
    rw [hv i (by simp at hi; omega)]]
  have := w3_ker ε J n m j t hj ht
  calc ∑ i ∈ range (m + n + 1), Aq ε J t i * (k * w3 ε J n m j i)
      = k * ∑ i ∈ range (m + n + 1), Aq ε J t i * w3 ε J n m j i := by
        rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring
    _ = 0 := by rw [this, mul_zero]

theorem elems3 (ε : ℕ → Bool) (n : ℕ) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ) :
    ∃ y3 ∈ kerGamma ε J n d, ∃ y4 ∈ kerGamma ε J n d,
      vq 3 (imgMap ε J d y3).1 = ((3 : ℤ) : WithTop ℤ) ∧
      ((-(D3I ε J n d : ℤ) + 1 : ℤ) : WithTop ℤ) ≤ vq 3 (imgMap ε J d y3).2 ∧
      vq 3 (imgMap ε J d y4).2 = ((-(D3I ε J n d : ℤ) : ℤ) : WithTop ℤ) := by
  obtain ⟨m, rfl⟩ : ∃ m, d = m + n := ⟨d - n, by omega⟩
  have hm : 1 ≤ m := by omega
  have hD := D3_eq ε J n m hm
  have hD22 : 22 ≤ D3I ε J n (m + n) := by unfold D3I; omega
  obtain ⟨k, -, hk3, Y, hY⟩ := exists_y3 ε J n m
  have hU : ∀ j ≤ m, Usum J (m + n) (Y j) = k * UQ J (m + n) (w3 ε J n m j) := by
    intro j hj
    rw [Usum_eq, UQ_congr J (m + n) _ (fun i => (k : ℚ) * w3 ε J n m j i) (hY j hj).2, UQ_smul]
  have hV : ∀ j ≤ m, Vsum ε J (m + n) (Y j) = k * VQ ε J (m + n) (w3 ε J n m j) := by
    intro j hj
    rw [Vsum_eq, VQ_congr ε J (m + n) _ (fun i => (k : ℚ) * w3 ε J n m j i) (hY j hj).2, VQ_smul]
  have hk : vq 3 (k : ℚ) = 0 := by
    have := vq_int_unit 3 (k : ℤ) (by exact_mod_cast hk3); simpa using this
  have hb : ∀ j ≤ m, (imgMap ε J (m + n) (Y j)).2 =
      k * (35 * UQ J (m + n) (w3 ε J n m j) + cR * VQ ε J (m + n) (w3 ε J n m j)) := by
    intro j hj; simp only [imgMap]; rw [hU j hj, hV j hj]; ring
  have hUn : ∀ j ≤ m, 0 ≤ vq 3 (35 * UQ J (m + n) (w3 ε J n m j)) := by
    intro j hj
    rw [AddValuation.map_mul, v3_35, zero_add]
    exact v3_UQ_nonneg J (m + n) _ fun i => v3_w3_nonneg ε J n m j i hj
  refine ⟨Y 0, (hY 0 (by omega)).1, Y m, (hY m le_rfl).1, ?_, ?_, ?_⟩
  · simp only [imgMap]
    rw [hU 0 (by omega), AddValuation.map_mul, AddValuation.map_mul, v3_27, hk, v3_U_w0]
    rfl
  · rw [hb 0 (by omega), AddValuation.map_mul, hk, zero_add]
    refine le_trans (le_min ?_ ?_) (AddValuation.map_add _ _ _)
    · refine le_trans ?_ (hUn 0 (by omega))
      exact_mod_cast (by omega : -((D3I ε J n (m + n) : ℕ) : ℤ) + 1 ≤ 0)
    · rw [AddValuation.map_mul, v3_c]
      refine le_trans ?_ (wt_add_le le_rfl (v3_V_w0 ε J n m hm))
      exact_mod_cast (by omega : -((D3I ε J n (m + n) : ℕ) : ℤ) + 1 ≤ -7 + (eta3 ε J m + 1))
  · rw [hb m le_rfl, AddValuation.map_mul, hk, zero_add, add_comm,
      AddValuation.map_add_eq_of_lt_left]
    · rw [AddValuation.map_mul, v3_c, v3_V_wm ε J n m hm, ← WithTop.coe_add]
      congr 1; omega
    · rw [AddValuation.map_mul, v3_c, v3_V_wm ε J n m hm, ← WithTop.coe_add]
      refine lt_of_lt_of_le ?_ (hUn m le_rfl)
      exact_mod_cast (by omega : -7 + eta3 ε J m < 0)

end image

section final

theorem vN0 (a b : ℕ) : vq 2 ((2 ^ a * 3 ^ b : ℕ) : ℚ) = ((a : ℤ) : WithTop ℤ) ∧
    vq 3 ((2 ^ a * 3 ^ b : ℕ) : ℚ) = ((b : ℤ) : WithTop ℤ) := by
  push_cast
  constructor
  · rw [AddValuation.map_mul, vq_apply, vq_apply]
    have e1 := vv_p_pow 2 a
    have e3 := vv_int_pow_unit 2 (q := 3) (by norm_num) b
    push_cast at e1 e3 ⊢
    rw [e1, e3, add_zero]
  · rw [AddValuation.map_mul, vq_apply, vq_apply]
    have e1 := vv_int_pow_unit 3 (q := 2) (by norm_num) a
    have e3 := vv_p_pow 3 b
    push_cast at e1 e3 ⊢
    rw [e1, e3, zero_add]

theorem IsS_img (ε : ℕ → Bool) (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    IsS (imgMap ε J d l).1 ∧ IsS (imgMap ε J d l).2 := by
  have hU : IsS (Usum J d l) := IsS.sum _ _ fun j _ => (IsS_W J j).mul (IsS.int _)
  have hV : IsS (Vsum ε J d l) :=
    IsS.sum _ _ fun j _ => ((IsS_W J j).mul (IsS.int _)).mul (IsS_H ε _)
  have h27 : IsS 27 := by simpa using IsS.int 27
  have h35 : IsS 35 := by simpa using IsS.int 35
  exact ⟨h27.mul hU, (h35.mul hU).add (IsS_c.mul hV)⟩

theorem v2_a_ge (ε : ℕ → Bool) (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    ((-(D2I J d : ℤ) : ℤ) : WithTop ℤ) ≤ vq 2 (imgMap ε J d l).1 := by
  simp only [imgMap]
  rw [AddValuation.map_mul, v2_27, zero_add]
  exact v2_Usum_ge J d l

theorem v3_a_ge (ε : ℕ → Bool) (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    ((3 : ℤ) : WithTop ℤ) ≤ vq 3 (imgMap ε J d l).1 := by
  simp only [imgMap]
  rw [AddValuation.map_mul, v3_27]
  have := wt_add_le (b := 0) (le_refl ((3 : ℤ) : WithTop ℤ))
    (by exact_mod_cast v3_Usum_nonneg J d l)
  simpa using this

theorem denom_least (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ) :
    IsLeast {N | IsCommonDenom ε J n d N} (2 ^ D2I J d * 3 ^ D3I ε J n d) := by
  obtain ⟨hN2, hN3⟩ := vN0 (D2I J d) (D3I ε J n d)
  constructor
  · refine ⟨by positivity, fun l hl => ?_⟩
    obtain ⟨hSa, hSb⟩ := IsS_img ε J d l
    have hNS : IsS ((2 ^ D2I J d * 3 ^ D3I ε J n d : ℕ) : ℚ) :=
      ⟨0, ((2 ^ D2I J d * 3 ^ D3I ε J n d : ℕ) : ℤ), by rw [pow_zero, mul_one, Int.cast_natCast]⟩
    constructor
    · apply int_of_IsS _ (hNS.mul hSa)
      · rw [AddValuation.map_mul, hN2]
        refine le_trans ?_ (wt_add_le le_rfl (v2_a_ge ε J d l))
        simp
      · rw [AddValuation.map_mul, hN3]
        refine le_trans ?_ (wt_add_le le_rfl (v3_a_ge ε J d l))
        exact_mod_cast (by omega : (0 : ℤ) ≤ (D3I ε J n d : ℤ) + 3)
    · apply int_of_IsS _ (hNS.mul hSb)
      · rw [AddValuation.map_mul, hN2]
        refine le_trans ?_ (wt_add_le le_rfl (v2_b_ge ε n hn d hd J l hl))
        simp
      · rw [AddValuation.map_mul, hN3]
        refine le_trans ?_ (wt_add_le le_rfl (v3_b_ge ε n d hd J l hl))
        simp
  · rintro N' ⟨hpos, hN'⟩
    obtain ⟨y1, hy1, y2, hy2, ha1, -⟩ := elems2 ε n hn d hd J
    obtain ⟨y3, hy3, y4, hy4, -, -, hb4⟩ := elems3 ε n d hd J
    obtain ⟨⟨z1, hz1⟩, -⟩ := hN' y1 hy1
    obtain ⟨-, ⟨z4, hz4⟩⟩ := hN' y4 hy4
    have h2 : 2 ^ D2I J d ∣ N' := by
      have hv : 0 ≤ vq 2 (z1 : ℚ) := vq_int_nonneg 2 z1
      rw [hz1, AddValuation.map_mul, ha1] at hv
      have := wt_sub_le (vq 2 (N' : ℚ)) (-(D2I J d : ℤ)) 0 (by exact_mod_cast hv)
      have h := (vq_ge_iff_dvd 2 (N' : ℤ) (D2I J d)).1 (by simpa using this)
      exact_mod_cast h
    have h3 : 3 ^ D3I ε J n d ∣ N' := by
      have hv : 0 ≤ vq 3 (z4 : ℚ) := vq_int_nonneg 3 z4
      rw [hz4, AddValuation.map_mul, hb4] at hv
      have := wt_sub_le (vq 3 (N' : ℚ)) (-(D3I ε J n d : ℤ)) 0 (by exact_mod_cast hv)
      have h := (vq_ge_iff_dvd 3 (N' : ℤ) (D3I ε J n d)).1 (by simpa using this)
      exact_mod_cast h
    have hcop : Nat.Coprime (2 ^ D2I J d) (3 ^ D3I ε J n d) := Nat.Coprime.pow _ _ (by norm_num)
    exact Nat.le_of_dvd hpos (hcop.mul_dvd_of_dvd_of_dvd h2 h3)

theorem imgMap_add (ε : ℕ → Bool) (J d : ℕ) (l1 l2 : Fin (d + 1) → ℤ) :
    imgMap ε J d (l1 + l2) = imgMap ε J d l1 + imgMap ε J d l2 :=
  (imgLin ε J d).map_add l1 l2

theorem imgMap_smul (ε : ℕ → Bool) (J d : ℕ) (z : ℤ) (l : Fin (d + 1) → ℤ) :
    imgMap ε J d (z • l) = z • imgMap ε J d l :=
  (imgLin ε J d).map_smul z l

theorem mem_cleared (ε : ℕ → Bool) (J n d N : ℕ) (p : ℤ × ℤ) :
    p ∈ clearedLat ε J n d N ↔ ∃ l ∈ kerGamma ε J n d,
      (p.1 : ℚ) = N * (imgMap ε J d l).1 ∧ (p.2 : ℚ) = N * (imgMap ε J d l).2 := by
  constructor
  · intro hp
    induction hp using Submodule.span_induction with
    | mem x hx => exact hx
    | zero => exact ⟨0, zero_mem _, by simp [imgMap, Usum, Vsum]⟩
    | add x y _ _ hx hy =>
      obtain ⟨l1, h1, a1, b1⟩ := hx
      obtain ⟨l2, h2, a2, b2⟩ := hy
      refine ⟨l1 + l2, add_mem h1 h2, ?_, ?_⟩ <;>
        simp only [imgMap_add, Prod.fst_add, Prod.snd_add, Int.cast_add, a1, a2, b1, b2] <;> ring
    | smul z x _ hx =>
      obtain ⟨l, h, a, b⟩ := hx
      refine ⟨z • l, Submodule.smul_mem _ z h, ?_, ?_⟩ <;>
        simp only [imgMap_smul, Prod.smul_fst, Prod.smul_snd] <;>
        simp only [smul_eq_mul, zsmul_eq_mul, Int.cast_mul, a, b] <;> ring
  · rintro ⟨l, hl, h1, h2⟩
    exact Submodule.subset_span ⟨l, hl, h1, h2⟩

theorem exists_content (M : Submodule ℤ (ℤ × ℤ)) (p0 : ℤ × ℤ) (hp0 : p0 ∈ M) (hne : p0.1 ≠ 0) :
    ∃ g : ℕ, IsContent M g := by
  classical
  let I : Ideal ℤ := Ideal.span {z | ∃ p ∈ M, z = p.1 ∨ z = p.2}
  let g := (Submodule.IsPrincipal.generator I).natAbs
  have hI : I = Ideal.span {(g : ℤ)} := by
    rw [Int.span_natAbs, Ideal.span_singleton_generator]
  have hmem : ∀ z, z ∈ I ↔ (g : ℤ) ∣ z := fun z => by rw [hI, Ideal.mem_span_singleton]
  refine ⟨g, ?_, ?_, ?_⟩
  · rw [Nat.pos_iff_ne_zero]
    intro h0
    have := (hmem p0.1).1 (Ideal.subset_span ⟨p0, hp0, Or.inl rfl⟩)
    rw [h0, Nat.cast_zero, zero_dvd_iff] at this
    exact hne this
  · intro p hp
    exact ⟨(hmem _).1 (Ideal.subset_span ⟨p, hp, Or.inl rfl⟩),
      (hmem _).1 (Ideal.subset_span ⟨p, hp, Or.inr rfl⟩)⟩
  · intro m hm
    have hle : I ≤ Ideal.span {(m : ℤ)} := by
      rw [Ideal.span_le]
      rintro z ⟨p, hp, rfl | rfl⟩
      · exact Ideal.mem_span_singleton.2 (hm p hp).1
      · exact Ideal.mem_span_singleton.2 (hm p hp).2
    have hg : (g : ℤ) ∈ I := (hmem _).2 dvd_rfl
    have := Ideal.mem_span_singleton.1 (hle hg)
    exact_mod_cast this

theorem mem_normLat (M : Submodule ℤ (ℤ × ℤ)) (g : ℕ) (x : ℤ × ℤ) :
    x ∈ normLat M g ↔ ((g : ℤ) * x.1, (g : ℤ) * x.2) ∈ M := by
  unfold normLat
  rw [Submodule.mem_comap]
  rfl

theorem rank_two (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ) :
    Module.finrank ℤ ((kerGamma ε J n d).map (imgLin ε J d)) = 2 := by
  obtain ⟨y1, hy1, y2, hy2, -, hdet⟩ := elems2 ε n hn d hd J
  have hdet0 : (imgMap ε J d y1).1 * (imgMap ε J d y2).2 -
      (imgMap ε J d y2).1 * (imgMap ε J d y1).2 ≠ 0 := by
    intro h; rw [h, AddValuation.map_zero] at hdet; exact WithTop.top_ne_coe hdet
  apply le_antisymm
  · let P := (kerGamma ε J n d).map (imgLin ε J d)
    let b := Module.Free.chooseBasis ℤ P
    have hli : LinearIndependent ℤ (P.subtype ∘ b) :=
      b.linearIndependent.map' P.subtype (Submodule.ker_subtype P)
    have hliQ : LinearIndependent ℚ (P.subtype ∘ b) :=
      (LinearIndependent.iff_fractionRing ℤ ℚ).1 hli
    have := hliQ.fintype_card_le_finrank
    rw [Module.finrank_eq_card_chooseBasisIndex]
    simpa using this
  · have hv : LinearIndependent ℤ ![(⟨imgMap ε J d y1, ⟨y1, hy1, rfl⟩⟩ :
        (kerGamma ε J n d).map (imgLin ε J d)), ⟨imgMap ε J d y2, ⟨y2, hy2, rfl⟩⟩] := by
      rw [LinearIndependent.pair_iff]
      intro s t hst
      have h := congrArg Subtype.val hst
      simp only [Submodule.coe_add, Submodule.coe_smul, ZeroMemClass.coe_zero] at h
      have h1 := congrArg Prod.fst h
      have h2 := congrArg Prod.snd h
      simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd,
        Prod.fst_zero, Prod.snd_zero] at h1 h2
      simp only [zsmul_eq_mul] at h1 h2
      have hs : (s : ℚ) * ((imgMap ε J d y1).1 * (imgMap ε J d y2).2 -
          (imgMap ε J d y2).1 * (imgMap ε J d y1).2) = 0 := by
        linear_combination (imgMap ε J d y2).2 * h1 - (imgMap ε J d y2).1 * h2
      have ht : (t : ℚ) * ((imgMap ε J d y1).1 * (imgMap ε J d y2).2 -
          (imgMap ε J d y2).1 * (imgMap ε J d y1).2) = 0 := by
        linear_combination (imgMap ε J d y1).1 * h2 - (imgMap ε J d y1).2 * h1
      exact ⟨by exact_mod_cast (mul_eq_zero.1 hs).resolve_right hdet0,
        by exact_mod_cast (mul_eq_zero.1 ht).resolve_right hdet0⟩
    have := hv.fintype_card_le_finrank
    simpa using this

theorem vv2_ge_iff (x : ℚ_[2]) (K : ℕ) :
    ((K : ℤ) : WithTop ℤ) ≤ vv 2 x ↔ ‖x‖ ≤ (1 / 2 : ℝ) ^ K := by
  have := vv_ge_iff_norm 2 (x := x) K
  simp only [Nat.cast_ofNat] at this
  exact this

theorem vv_padicInt_nonneg (z : ℤ_[2]) : 0 ≤ vv 2 (z : ℚ_[2]) := by
  have := (vv2_ge_iff (z : ℚ_[2]) 0).2 (by simpa using PadicInt.norm_le_one z)
  simpa using this

theorem not_dvd_of_vq (p : ℕ) [Fact p.Prime] (z : ℤ) (k : ℕ)
    (h : vq p (z : ℚ) = ((k : ℤ) : WithTop ℤ)) : ¬ (p : ℤ) ^ (k + 1) ∣ z := by
  intro hd
  have := (vq_ge_iff_dvd p z (k + 1)).2 hd
  rw [h] at this
  have := WithTop.coe_le_coe.1 this
  omega

theorem val_div_ge {K : Type} [Field K] (v : AddValuation K (WithTop ℤ)) (x y : K) (hy : y ≠ 0)
    (a b : ℤ) (hx : ((a : ℤ) : WithTop ℤ) ≤ v x) (hyb : v y = ((b : ℤ) : WithTop ℤ)) :
    ((a - b : ℤ) : WithTop ℤ) ≤ v (x / y) := by
  have e : v (x / y) + ((b : ℤ) : WithTop ℤ) = v x := by
    rw [← hyb, ← AddValuation.map_mul, div_mul_cancel₀ _ hy]
  rw [← e] at hx
  generalize v (x / y) = w at hx ⊢
  induction w using WithTop.recTopCoe with
  | top => exact le_top
  | coe w =>
    have : a ≤ w + b := by exact_mod_cast hx
    exact_mod_cast (by omega : a - b ≤ w)

/-- The local lattice conclusions, from the cleared lattice's local data. -/
theorem lattice_core (M : Submodule ℤ (ℤ × ℤ)) (ξ : ℚ_[2]) (K2 K3 : ℕ)
    (hM2 : ∀ q ∈ M, ((K2 : ℤ) : WithTop ℤ) ≤ vv 2 (((q.1 : ℤ) : ℚ_[2]) * ξ + ((q.2 : ℤ) : ℚ_[2])))
    (hM3 : ∀ q ∈ M, (3 : ℤ) ^ K3 ∣ q.1)
    (q1 q2 q3 q4 : ℤ × ℤ) (h1 : q1 ∈ M) (h2 : q2 ∈ M) (h3 : q3 ∈ M) (h4 : q4 ∈ M)
    (hq1 : vq 2 (q1.1 : ℚ) = 0) (hq12 : vq 2 (det2 q1 q2 : ℚ) = ((K2 : ℤ) : WithTop ℤ))
    (hq3 : vq 3 (q3.1 : ℚ) = ((K3 : ℤ) : WithTop ℤ)) (hq3' : 1 ≤ vq 3 (q3.2 : ℚ))
    (hq4 : vq 3 (q4.2 : ℚ) = 0) :
    ∃ g : ℕ, IsContent M g ∧ Nat.Coprime g 6 ∧
      (normLat M g).toAddSubgroup.index ≠ 0 ∧
      padicValNat 2 (normLat M g).toAddSubgroup.index = K2 ∧
      padicValNat 3 (normLat M g).toAddSubgroup.index = K3 ∧
      (∀ p : ℤ_[2] × ℤ_[2], p ∈ normLat2 M g ↔
        ‖(p.1 : ℚ_[2]) * ξ + (p.2 : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ K2) ∧
      (∃ p ∈ normLat2 M g, IsUnit p.1) ∧
      (∀ p ∈ normLat M g, (3 : ℤ) ^ K3 ∣ p.1) ∧
      (∃ p ∈ normLat M g, ¬ (3 : ℤ) ^ (K3 + 1) ∣ p.1) ∧
      (∃ p ∈ normLat M g, ¬ (3 : ℤ) ∣ p.2) := by
  obtain ⟨g, hg⟩ := exists_content M q1 h1 (fun h => by rw [h] at hq1; simp at hq1)
  have hg2 : ¬ (2 : ℤ) ∣ g := by
    intro h
    have := (vq_ge_iff_dvd 2 q1.1 1).2 (by simpa using h.trans (hg.2.1 q1 h1).1)
    rw [hq1] at this
    exact absurd (WithTop.coe_le_coe.1 this) (by norm_num)
  have hg3 : ¬ (3 : ℤ) ∣ g := by
    intro h
    have := (vq_ge_iff_dvd 3 q4.2 1).2 (by simpa using h.trans (hg.2.1 q4 h4).2)
    rw [hq4] at this
    exact absurd (WithTop.coe_le_coe.1 this) (by norm_num)
  have hvg2 : vq 2 (g : ℚ) = 0 := by have := vq_int_unit 2 (g : ℤ) hg2; simpa using this
  have hvg3 : vq 3 (g : ℚ) = 0 := by have := vq_int_unit 3 (g : ℤ) hg3; simpa using this
  have hvg2' : vv 2 (g : ℚ_[2]) = 0 := by have := vv_int_unit 2 (N := (g : ℤ)) hg2; simpa using this
  have hcop : Nat.Coprime g 6 := by
    rw [show (6 : ℕ) = 2 * 3 from rfl]
    apply Nat.Coprime.mul_right
    · exact Nat.coprime_comm.1 ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2
        (fun h => hg2 (by exact_mod_cast h)))
    · exact Nat.coprime_comm.1 ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2
        (fun h => hg3 (by exact_mod_cast h)))
  have hdown : ∀ q ∈ M, ∃ x ∈ normLat M g, (g : ℤ) * x.1 = q.1 ∧ (g : ℤ) * x.2 = q.2 := by
    intro q hq
    obtain ⟨u, hu⟩ := (hg.2.1 q hq).1
    obtain ⟨v, hv⟩ := (hg.2.1 q hq).2
    refine ⟨(u, v), ?_, hu.symm, hv.symm⟩
    rw [mem_normLat]
    simp only
    rw [← hu, ← hv]
    exact hq
  have hup : ∀ x ∈ normLat M g, ((g : ℤ) * x.1, (g : ℤ) * x.2) ∈ M :=
    fun x hx => (mem_normLat M g x).1 hx
  have hv2 : ∀ x : ℤ, vq 2 (((g : ℤ) * x : ℤ) : ℚ) = vq 2 (x : ℚ) := by
    intro x; push_cast; rw [AddValuation.map_mul, hvg2, zero_add]
  have hv3 : ∀ x : ℤ, vq 3 (((g : ℤ) * x : ℤ) : ℚ) = vq 3 (x : ℚ) := by
    intro x; push_cast; rw [AddValuation.map_mul, hvg3, zero_add]
  have hr : ∀ x ∈ normLat M g,
      ((K2 : ℤ) : WithTop ℤ) ≤ vv 2 (((x.1 : ℤ) : ℚ_[2]) * ξ + ((x.2 : ℤ) : ℚ_[2])) := by
    intro x hx
    have := hM2 _ (hup x hx)
    have e : ((((g : ℤ) * x.1 : ℤ) : ℤ) : ℚ_[2]) * ξ + ((((g : ℤ) * x.2 : ℤ) : ℤ) : ℚ_[2]) =
        (g : ℚ_[2]) * (((x.1 : ℤ) : ℚ_[2]) * ξ + ((x.2 : ℤ) : ℚ_[2])) := by push_cast; ring
    simp only at this
    rw [e, AddValuation.map_mul, hvg2', zero_add] at this
    exact this
  have hdiv3 : ∀ x ∈ normLat M g, (3 : ℤ) ^ K3 ∣ x.1 := by
    intro x hx
    have := (vq_ge_iff_dvd 3 x.1 K3).1 (by
      rw [← hv3]; exact (vq_ge_iff_dvd 3 _ K3).2 (by exact_mod_cast hM3 _ (hup x hx)))
    exact_mod_cast this
  obtain ⟨x1, hx1, e11, e12⟩ := hdown q1 h1
  obtain ⟨x2, hx2, e21, e22⟩ := hdown q2 h2
  obtain ⟨x3, hx3, e31, e32⟩ := hdown q3 h3
  obtain ⟨x4, hx4, e41, e42⟩ := hdown q4 h4
  have hx1v : vq 2 (x1.1 : ℚ) = 0 := by rw [← hv2, e11, hq1]
  have hdet12 : vq 2 (det2 x1 x2 : ℚ) = ((K2 : ℤ) : WithTop ℤ) := by
    have e : det2 q1 q2 = (g : ℤ) ^ 2 * det2 x1 x2 := by
      unfold det2; rw [← e11, ← e12, ← e21, ← e22]; ring
    rw [e] at hq12
    push_cast at hq12
    rw [AddValuation.map_mul, AddValuation.map_pow, hvg2, nsmul_zero, zero_add] at hq12
    exact hq12
  have hx3v : vq 3 (x3.1 : ℚ) = ((K3 : ℤ) : WithTop ℤ) := by rw [← hv3, e31, hq3]
  have hx3v' : 1 ≤ vq 3 (x3.2 : ℚ) := by rw [← hv3, e32]; exact hq3'
  have hx4v : vq 3 (x4.2 : ℚ) = 0 := by rw [← hv3, e42, hq4]
  have hx4v' : ((K3 : ℤ) : WithTop ℤ) ≤ vq 3 (x4.1 : ℚ) := (vq_ge_iff_dvd 3 _ K3).2 (hdiv3 x4 hx4)
  have hdet34 : vq 3 (det2 x3 x4 : ℚ) = ((K3 : ℤ) : WithTop ℤ) := by
    have e : (det2 x3 x4 : ℚ) = (x3.1 : ℚ) * x4.2 + -((x4.1 : ℚ) * x3.2) := by
      unfold det2; push_cast; ring
    rw [e, AddValuation.map_add_eq_of_lt_left]
    · rw [AddValuation.map_mul, hx3v, hx4v, add_zero]
    · rw [AddValuation.map_mul, hx3v, hx4v, add_zero, AddValuation.map_neg, AddValuation.map_mul]
      refine lt_of_lt_of_le ?_ (add_le_add hx4v' hx3v')
      rw [← WithTop.coe_one, ← WithTop.coe_add]
      exact WithTop.coe_lt_coe.2 (by omega)
  have hall2 : ∀ u ∈ normLat M g, ∀ w ∈ normLat M g, (2 : ℤ) ^ K2 ∣ det2 u w := by
    intro u hu w hw
    suffices h : ((K2 : ℤ) : WithTop ℤ) ≤ vq 2 (det2 u w : ℚ) by
      have := (vq_ge_iff_dvd 2 _ K2).1 h; exact_mod_cast this
    rw [vq_apply]
    have e : (((det2 u w : ℤ) : ℚ) : ℚ_[2]) =
        ((u.1 : ℤ) : ℚ_[2]) * (((w.1 : ℤ) : ℚ_[2]) * ξ + ((w.2 : ℤ) : ℚ_[2])) -
          ((w.1 : ℤ) : ℚ_[2]) * (((u.1 : ℤ) : ℚ_[2]) * ξ + ((u.2 : ℤ) : ℚ_[2])) := by
      unfold det2; push_cast; ring
    rw [e]
    refine le_trans (le_min ?_ ?_) (AddValuation.map_sub _ _ _)
    · rw [AddValuation.map_mul]
      have := wt_add_le (a := 0) (by simpa using vv_int_nonneg u.1) (hr w hw)
      simpa using this
    · rw [AddValuation.map_mul]
      have := wt_add_le (a := 0) (by simpa using vv_int_nonneg w.1) (hr u hu)
      simpa using this
  have hall3 : ∀ u ∈ normLat M g, ∀ w ∈ normLat M g, (3 : ℤ) ^ K3 ∣ det2 u w := by
    intro u hu w hw
    unfold det2
    exact dvd_sub (dvd_mul_of_dvd_left (hdiv3 u hu) _) (dvd_mul_of_dvd_left (hdiv3 w hw) _)
  obtain ⟨hne, hp2⟩ := padicValNat_index 2 (normLat M g) K2 x1 x2 hx1 hx2
    (by exact_mod_cast not_dvd_of_vq 2 _ K2 hdet12) hall2
  obtain ⟨-, hp3⟩ := padicValNat_index 3 (normLat M g) K3 x3 x4 hx3 hx4
    (by exact_mod_cast not_dvd_of_vq 3 _ K3 hdet34) hall3
  have hX : (((x1.1 : ℤ) : ℤ_[2]), ((x1.2 : ℤ) : ℤ_[2])) ∈ normLat2 M g :=
    Submodule.subset_span ⟨x1, hx1, rfl⟩
  have hY : (((x2.1 : ℤ) : ℤ_[2]), ((x2.2 : ℤ) : ℤ_[2])) ∈ normLat2 M g :=
    Submodule.subset_span ⟨x2, hx2, rfl⟩
  have hfwd : ∀ p ∈ normLat2 M g,
      ‖(p.1 : ℚ_[2]) * ξ + (p.2 : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ K2 := by
    intro p hp
    induction hp using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨a, ha, rfl⟩ := hx
      have := (vv2_ge_iff _ _).1 (hr a ha)
      simpa using this
    | zero => simp
    | add x y _ _ hx hy =>
      have e : ((x + y).1 : ℚ_[2]) * ξ + ((x + y).2 : ℚ_[2]) =
          ((x.1 : ℚ_[2]) * ξ + x.2) + ((y.1 : ℚ_[2]) * ξ + y.2) := by
        simp only [Prod.fst_add, Prod.snd_add, PadicInt.coe_add]; ring
      rw [e]
      exact le_trans (IsUltrametricDist.norm_add_le_max _ _) (max_le hx hy)
    | smul r x _ hx =>
      have e : ((r • x).1 : ℚ_[2]) * ξ + ((r • x).2 : ℚ_[2]) =
          (r : ℚ_[2]) * ((x.1 : ℚ_[2]) * ξ + x.2) := by
        simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul, PadicInt.coe_mul]; ring
      rw [e, norm_mul]
      exact le_trans (mul_le_of_le_one_left (norm_nonneg _) (PadicInt.norm_le_one r)) hx
  refine ⟨g, hg, hcop, hne, hp2, hp3, fun p => ⟨hfwd p, fun hp => ?_⟩, ?_, hdiv3,
    ⟨x3, hx3, not_dvd_of_vq 3 _ K3 hx3v⟩, ⟨x4, hx4, ?_⟩⟩
  · -- the reverse inclusion over `Z_2`
    have hrp : ((K2 : ℤ) : WithTop ℤ) ≤ vv 2 ((p.1 : ℚ_[2]) * ξ + (p.2 : ℚ_[2])) :=
      (vv2_ge_iff _ _).2 hp
    set X1 : ℚ_[2] := ((x1.1 : ℤ) : ℚ_[2]) with hX1
    set X2 : ℚ_[2] := ((x1.2 : ℤ) : ℚ_[2]) with hX2
    set Y1 : ℚ_[2] := ((x2.1 : ℤ) : ℚ_[2]) with hY1
    set Y2 : ℚ_[2] := ((x2.2 : ℤ) : ℚ_[2]) with hY2
    have hδ : vv 2 (X1 * Y2 - Y1 * X2) = ((K2 : ℤ) : WithTop ℤ) := by
      rw [← hdet12, vq_apply]; congr 1; unfold det2; push_cast; ring
    have hδ0 : X1 * Y2 - Y1 * X2 ≠ 0 := by
      intro h; rw [h, AddValuation.map_zero] at hδ; exact WithTop.top_ne_coe hδ
    have hnα : ((K2 : ℤ) : WithTop ℤ) ≤ vv 2 ((p.1 : ℚ_[2]) * Y2 - Y1 * p.2) := by
      have e : (p.1 : ℚ_[2]) * Y2 - Y1 * p.2 =
          (p.1 : ℚ_[2]) * (Y1 * ξ + Y2) - Y1 * ((p.1 : ℚ_[2]) * ξ + p.2) := by ring
      rw [e]
      refine le_trans (le_min ?_ ?_) (AddValuation.map_sub _ _ _)
      · rw [AddValuation.map_mul]
        have := wt_add_le (a := 0) (by simpa using vv_padicInt_nonneg p.1) (hr x2 hx2)
        simpa using this
      · rw [AddValuation.map_mul]
        have := wt_add_le (a := 0) (by simpa using vv_int_nonneg x2.1) hrp
        simpa using this
    have hnβ : ((K2 : ℤ) : WithTop ℤ) ≤ vv 2 (X1 * p.2 - (p.1 : ℚ_[2]) * X2) := by
      have e : X1 * p.2 - (p.1 : ℚ_[2]) * X2 =
          X1 * ((p.1 : ℚ_[2]) * ξ + p.2) - (p.1 : ℚ_[2]) * (X1 * ξ + X2) := by ring
      rw [e]
      refine le_trans (le_min ?_ ?_) (AddValuation.map_sub _ _ _)
      · rw [AddValuation.map_mul]
        have := wt_add_le (a := 0) (by simpa using vv_int_nonneg x1.1) hrp
        simpa using this
      · rw [AddValuation.map_mul]
        have := wt_add_le (a := 0) (by simpa using vv_padicInt_nonneg p.1) (hr x1 hx1)
        simpa using this
    have hα : ‖((p.1 : ℚ_[2]) * Y2 - Y1 * p.2) / (X1 * Y2 - Y1 * X2)‖ ≤ 1 := by
      have h0 := val_div_ge (vv 2) _ _ hδ0 _ _ hnα hδ
      rw [sub_self] at h0
      have := (vv2_ge_iff _ 0).1 (by exact_mod_cast h0)
      rwa [pow_zero] at this
    have hβ : ‖(X1 * p.2 - (p.1 : ℚ_[2]) * X2) / (X1 * Y2 - Y1 * X2)‖ ≤ 1 := by
      have h0 := val_div_ge (vv 2) _ _ hδ0 _ _ hnβ hδ
      rw [sub_self] at h0
      have := (vv2_ge_iff _ 0).1 (by exact_mod_cast h0)
      rwa [pow_zero] at this
    let α : ℤ_[2] := ⟨_, hα⟩
    let β : ℤ_[2] := ⟨_, hβ⟩
    have hpe : p = α • (((x1.1 : ℤ) : ℤ_[2]), ((x1.2 : ℤ) : ℤ_[2])) +
        β • (((x2.1 : ℤ) : ℤ_[2]), ((x2.2 : ℤ) : ℤ_[2])) := by
      ext
      · apply Subtype.ext
        change (p.1 : ℚ_[2]) = ((α * ((x1.1 : ℤ) : ℤ_[2]) + β * ((x2.1 : ℤ) : ℤ_[2]) : ℤ_[2]) : ℚ_[2])
        rw [PadicInt.coe_add, PadicInt.coe_mul, PadicInt.coe_mul, PadicInt.coe_intCast,
          PadicInt.coe_intCast]
        change (p.1 : ℚ_[2]) = ((p.1 : ℚ_[2]) * Y2 - Y1 * p.2) / (X1 * Y2 - Y1 * X2) * X1 +
          (X1 * p.2 - (p.1 : ℚ_[2]) * X2) / (X1 * Y2 - Y1 * X2) * Y1
        rw [div_mul_eq_mul_div, div_mul_eq_mul_div, ← add_div, eq_div_iff hδ0]
        ring
      · apply Subtype.ext
        change (p.2 : ℚ_[2]) = ((α * ((x1.2 : ℤ) : ℤ_[2]) + β * ((x2.2 : ℤ) : ℤ_[2]) : ℤ_[2]) : ℚ_[2])
        rw [PadicInt.coe_add, PadicInt.coe_mul, PadicInt.coe_mul, PadicInt.coe_intCast,
          PadicInt.coe_intCast]
        change (p.2 : ℚ_[2]) = ((p.1 : ℚ_[2]) * Y2 - Y1 * p.2) / (X1 * Y2 - Y1 * X2) * X2 +
          (X1 * p.2 - (p.1 : ℚ_[2]) * X2) / (X1 * Y2 - Y1 * X2) * Y2
        rw [div_mul_eq_mul_div, div_mul_eq_mul_div, ← add_div, eq_div_iff hδ0]
        ring
    rw [hpe]
    exact add_mem (Submodule.smul_mem _ _ hX) (Submodule.smul_mem _ _ hY)
  · refine ⟨_, hX, ?_⟩
    rw [PadicInt.isUnit_iff]
    have hnd : ¬ (2 : ℤ) ∣ x1.1 := by
      have := not_dvd_of_vq 2 _ 0 (by simpa using hx1v); simpa using this
    refine le_antisymm (PadicInt.norm_le_one _) (not_lt.1 fun h => hnd ?_)
    exact (PadicInt.norm_int_lt_one_iff_dvd _).1 h
  · have := not_dvd_of_vq 3 _ 0 (by simpa using hx4v); simpa using this

end final

theorem claim : statement := by
  intro ε n hn d hd J
  obtain ⟨hN2, hN3⟩ := vN0 (D2I J d) (D3I ε J n d)
  have hden := (denom_least ε n hn d hd J).1
  set N0 := 2 ^ D2I J d * 3 ^ D3I ε J n d with hN0
  have hM : ∀ l ∈ kerGamma ε J n d, ∃ q ∈ clearedLat ε J n d N0,
      (q.1 : ℚ) = N0 * (imgMap ε J d l).1 ∧ (q.2 : ℚ) = N0 * (imgMap ε J d l).2 := by
    intro l hl
    obtain ⟨⟨a, ha⟩, ⟨b, hb⟩⟩ := hden.2 l hl
    exact ⟨(a, b), (mem_cleared ε J n d N0 (a, b)).2 ⟨l, hl, ha, hb⟩, ha, hb⟩
  have hM2 : ∀ q ∈ clearedLat ε J n d N0, (((D2I J d + 11 + nuI ε J n : ℕ) : ℤ) : WithTop ℤ) ≤
      vv 2 (((q.1 : ℤ) : ℚ_[2]) * xiSrc ε + ((q.2 : ℤ) : ℚ_[2])) := by
    intro q hq
    obtain ⟨l, hl, e1, e2⟩ := (mem_cleared ε J n d N0 q).1 hq
    have c1 : ((q.1 : ℤ) : ℚ_[2]) = (((N0 : ℚ) * (imgMap ε J d l).1 : ℚ) : ℚ_[2]) := by
      rw [← e1, Rat.cast_intCast]
    have c2 : ((q.2 : ℤ) : ℚ_[2]) = (((N0 : ℚ) * (imgMap ε J d l).2 : ℚ) : ℚ_[2]) := by
      rw [← e2, Rat.cast_intCast]
    have e : ((q.1 : ℤ) : ℚ_[2]) * xiSrc ε + ((q.2 : ℤ) : ℚ_[2]) =
        (((N0 : ℚ)) : ℚ_[2]) * ((((imgMap ε J d l).1 : ℚ) : ℚ_[2]) * xiSrc ε +
          (((imgMap ε J d l).2 : ℚ) : ℚ_[2])) := by
      rw [c1, c2]; push_cast; ring
    rw [e, AddValuation.map_mul, ← vq_apply, hN2]
    have := wt_add_le (le_refl (((D2I J d : ℕ) : ℤ) : WithTop ℤ)) (v2_cong ε n hn d hd J l hl)
    refine le_trans ?_ this
    exact_mod_cast (by push_cast; omega : ((D2I J d + 11 + nuI ε J n : ℕ) : ℤ) ≤
      (D2I J d : ℤ) + (11 + nuI ε J n))
  have hM3 : ∀ q ∈ clearedLat ε J n d N0, (3 : ℤ) ^ (D3I ε J n d + 3) ∣ q.1 := by
    intro q hq
    obtain ⟨l, hl, e1, -⟩ := (mem_cleared ε J n d N0 q).1 hq
    have := (vq_ge_iff_dvd 3 q.1 (D3I ε J n d + 3)).1 (by
      rw [e1, AddValuation.map_mul, hN3]
      refine le_trans ?_ (wt_add_le le_rfl (v3_a_ge ε J d l))
      exact_mod_cast (by push_cast; omega : ((D3I ε J n d + 3 : ℕ) : ℤ) ≤ (D3I ε J n d : ℤ) + 3))
    exact_mod_cast this
  obtain ⟨y1, hy1, y2, hy2, ha1, hdet⟩ := elems2 ε n hn d hd J
  obtain ⟨y3, hy3, y4, hy4, ha3, hb3, hb4⟩ := elems3 ε n d hd J
  obtain ⟨q1, hq1, a1, b1⟩ := hM y1 hy1
  obtain ⟨q2, hq2, a2, b2⟩ := hM y2 hy2
  obtain ⟨q3, hq3, a3, b3⟩ := hM y3 hy3
  obtain ⟨q4, hq4, -, b4⟩ := hM y4 hy4
  have v1 : vq 2 (q1.1 : ℚ) = 0 := by
    rw [a1, AddValuation.map_mul, hN2, ha1, ← WithTop.coe_add]; simp
  have v12 : vq 2 (det2 q1 q2 : ℚ) = (((D2I J d + 11 + nuI ε J n : ℕ) : ℤ) : WithTop ℤ) := by
    have e : (det2 q1 q2 : ℚ) = (N0 : ℚ) ^ 2 * ((imgMap ε J d y1).1 * (imgMap ε J d y2).2 -
        (imgMap ε J d y2).1 * (imgMap ε J d y1).2) := by
      unfold det2; push_cast; rw [a1, a2, b1, b2]; ring
    rw [e, AddValuation.map_mul, AddValuation.map_pow, hN2, hdet, nsmul_coe, ← WithTop.coe_add]
    refine congrArg (fun z : ℤ => (z : WithTop ℤ)) ?_
    push_cast; ring
  have v3 : vq 3 (q3.1 : ℚ) = (((D3I ε J n d + 3 : ℕ) : ℤ) : WithTop ℤ) := by
    rw [a3, AddValuation.map_mul, hN3, ha3, ← WithTop.coe_add]
    refine congrArg (fun z : ℤ => (z : WithTop ℤ)) ?_
    push_cast; ring
  have v3' : 1 ≤ vq 3 (q3.2 : ℚ) := by
    rw [b3, AddValuation.map_mul, hN3]
    refine le_trans ?_ (wt_add_le le_rfl hb3)
    exact_mod_cast (by omega : (1 : ℤ) ≤ (D3I ε J n d : ℤ) + (-(D3I ε J n d : ℤ) + 1))
  have v4 : vq 3 (q4.2 : ℚ) = 0 := by
    rw [b4, AddValuation.map_mul, hN3, hb4, ← WithTop.coe_add]; simp
  obtain ⟨g, hg, hcop, hne, hp2, hp3, hZ2, hU2, hd3, ⟨x3, hx3, hx3'⟩, hz4⟩ :=
    lattice_core (clearedLat ε J n d N0) (xiSrc ε) (D2I J d + 11 + nuI ε J n) (D3I ε J n d + 3)
      hM2 hM3 q1 q2 q3 q4 hq1 hq2 hq3 hq4 v1 v12 v3 v3' v4
  exact ⟨finrank_ker ε J n d hd, fun l hl => lam_part ε n hn d hd J l hl,
    odd_coset ε n d hd J, rank_two ε n hn d hd J, denom_least ε n hn d hd J, g, hg, hcop, hne,
    hp2, hp3, hZ2, hU2, hd3, ⟨x3, hx3, by rwa [show D3I ε J n d + 4 = D3I ε J n d + 3 + 1 by ring]⟩,
    hz4⟩

end Collatz.L11178
