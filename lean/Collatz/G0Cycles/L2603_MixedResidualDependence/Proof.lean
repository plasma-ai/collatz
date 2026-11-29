/-
Collatz/G0Cycles/L2603_MixedResidualDependence/Proof.lean -- proof of
claim L2603.

Wiki claim: wiki/theory/g0_cycles/L2603_mixed_residual_dependence (see
Statement.lean for the statement transcription).

Proof route:

* Residue calculus: for coordinates whose denominator divides `q`
  (coprime to the modulus) `rho` is characterized by `x = r + s w` with
  `r < s` and `w` again of denominator dividing `q` (`rho_spec`,
  `rho_unique`); this gives the mixed-radix identity
  `rho_mul` and the reduction `rho_mod` of `rho_(s k)` to `rho_s`.
* Rank prefix sums: `prefixSum` obeys the pointwise recursion, is
  injective, integral on integral vectors, and `y = h0 + 2 P a`
  (`y_eq`); `B` is injective.
* The denominator of `a` is exactly `q` (`commonDen_dvd`), and `B b` is
  integral (`matB_b_int`), by the rows `A y = c`.
* The case analysis: zero quotient forces `a` integral; otherwise
  dependence is `b2 = lam * b3`, and the six residue classes mod 6
  decide the sign of `t` in the noncentral branch and `u = v` in the
  central one.
-/
import Collatz.G0Cycles.L2603_MixedResidualDependence.Statement

namespace Collatz.L2603

/-- `x` has denominator dividing `q`. -/
def IsQ (q : ℕ) (x : ℚ) : Prop := ∃ z : ℤ, (q : ℚ) * x = z

theorem IsQ.add {q : ℕ} {x y : ℚ} (hx : IsQ q x) (hy : IsQ q y) :
    IsQ q (x + y) := by
  obtain ⟨a, ha⟩ := hx
  obtain ⟨b, hb⟩ := hy
  exact ⟨a + b, by push_cast; rw [mul_add, ha, hb]⟩

theorem IsQ.sub {q : ℕ} {x y : ℚ} (hx : IsQ q x) (hy : IsQ q y) :
    IsQ q (x - y) := by
  obtain ⟨a, ha⟩ := hx
  obtain ⟨b, hb⟩ := hy
  exact ⟨a - b, by push_cast; rw [mul_sub, ha, hb]⟩

theorem IsQ.mul_int {q : ℕ} {x : ℚ} (hx : IsQ q x) (n : ℤ) :
    IsQ q (n * x) := by
  obtain ⟨a, ha⟩ := hx
  exact ⟨n * a, by push_cast; rw [← ha]; ring⟩

theorem IsQ.mul_nat {q : ℕ} {x : ℚ} (hx : IsQ q x) (n : ℕ) :
    IsQ q (n * x) := by
  simpa using hx.mul_int n

theorem isQ_int (q : ℕ) (n : ℤ) : IsQ q (n : ℚ) :=
  ⟨q * n, by push_cast; ring⟩

theorem isQ_nat (q n : ℕ) : IsQ q (n : ℚ) := by
  simpa using isQ_int q n

theorem IsQ.sum {q : ℕ} {ι : Type} (s : Finset ι) {f : ι → ℚ}
    (h : ∀ i ∈ s, IsQ q (f i)) : IsQ q (∑ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | insert i s hi ih =>
    rw [Finset.sum_insert hi]
    exact (h i (Finset.mem_insert_self _ _)).add
      (ih fun j hj => h j (Finset.mem_insert_of_mem hj))

theorem den_dvd_of_isQ {q : ℕ} {x : ℚ} (hq : 0 < q) (hx : IsQ q x) :
    x.den ∣ q := by
  obtain ⟨z, hz⟩ := hx
  have hq' : (q : ℚ) ≠ 0 := by positivity
  have hx' : x = (z : ℚ) / q := by
    field_simp; rw [mul_comm]; exact hz
  have := Rat.den_dvd z q
  rw [Rat.divInt_eq_div] at this
  push_cast at this
  rw [← hx'] at this
  exact_mod_cast this

theorem rho_spec {q s : ℕ} (hq : 0 < q) (hs : 0 < s) (hqs : Nat.Coprime q s)
    {x : ℚ} (hx : IsQ q x) :
    ∃ r : ℕ, rho s x = r ∧ r < s ∧ ∃ w, IsQ q w ∧ x = r + s * w := by
  have : NeZero s := ⟨hs.ne'⟩
  have hden := den_dvd_of_isQ hq hx
  obtain ⟨f, hf⟩ := hden
  have hcop : Nat.Coprime x.den s :=
    Nat.Coprime.coprime_dvd_left ⟨f, hf⟩ hqs
  obtain ⟨z, hz⟩ := hx
  set r : ℕ := ((x.num : ZMod s) * (x.den : ZMod s)⁻¹).val with hr
  have hrlt : r < s := ZMod.val_lt _
  have hrc : (r : ZMod s) = (x.num : ZMod s) * (x.den : ZMod s)⁻¹ :=
    ZMod.natCast_zmod_val _
  have hmul : (r : ZMod s) * (x.den : ZMod s) = (x.num : ZMod s) := by
    rw [hrc, mul_assoc, mul_comm ((x.den : ZMod s)⁻¹), ZMod.coe_mul_inv_eq_one _ hcop,
      mul_one]
  have hdvd : (s : ℤ) ∣ x.num - r * x.den := by
    rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
    push_cast
    rw [hmul, sub_self]
  obtain ⟨k, hk⟩ := hdvd
  have hden0 : (x.den : ℚ) ≠ 0 := by positivity
  refine ⟨r, rfl, hrlt, (k : ℚ) / x.den, ⟨f * k, ?_⟩, ?_⟩
  · have : (q : ℚ) = x.den * f := by exact_mod_cast hf
    rw [this]; push_cast; field_simp
  · have hk' : (x.num : ℚ) - r * x.den = s * k := by exact_mod_cast hk
    have hxn : x * x.den = x.num := Rat.mul_den_eq_num x
    field_simp
    linarith

theorem rho_unique {q s r : ℕ} (hq : 0 < q) (hs : 0 < s) (hqs : Nat.Coprime q s)
    {x w : ℚ} (hr : r < s) (hw : IsQ q w) (hx : x = r + s * w) (hxq : IsQ q x) :
    rho s x = r := by
  obtain ⟨r', hr', hr'lt, w', hw', hx'⟩ := rho_spec hq hs hqs hxq
  rw [hr']
  have hsub : IsQ q (w - w') := hw.sub hw'
  obtain ⟨zz, hzz⟩ := hsub
  have h1 : ((s : ℤ) : ℚ) * zz = ((q : ℤ) : ℚ) * ((r' : ℤ) - r) := by
    push_cast
    rw [← hzz]
    have : (s : ℚ) * (w - w') = (r' : ℚ) - r := by linarith
    rw [← this]; ring
  have h2 : (s : ℤ) * zz = q * ((r' : ℤ) - r) := by exact_mod_cast h1
  have h3 : (s : ℤ) ∣ q * ((r' : ℤ) - r) := ⟨zz, h2.symm⟩
  have hcop : IsCoprime (s : ℤ) (q : ℤ) :=
    Nat.isCoprime_iff_coprime.mpr hqs.symm
  have h4 : (s : ℤ) ∣ (r' : ℤ) - r := hcop.dvd_of_dvd_mul_left h3
  have h5 : (r' : ℤ) - r = 0 := by
    obtain ⟨k, hk⟩ := h4
    have : (r' : ℤ) < s := by exact_mod_cast hr'lt
    have : (r : ℤ) < s := by exact_mod_cast hr
    have : (0 : ℤ) ≤ r' := by positivity
    have : (0 : ℤ) ≤ r := by positivity
    have hs' : (0 : ℤ) < s := by exact_mod_cast hs
    have hk0 : k = 0 := by
      by_contra hne
      rcases lt_or_gt_of_ne hne with hneg | hpos
      · nlinarith
      · nlinarith
    rw [hk, hk0, mul_zero]
  have : r' = r := by exact_mod_cast (sub_eq_zero.mp h5)
  rw [this]

theorem rho_mul {q s t : ℕ} (hq : 0 < q) (hs : 0 < s) (ht : 0 < t)
    (hqst : Nat.Coprime q (s * t)) {x : ℚ} (hx : IsQ q x) :
    ∃ w, IsQ q w ∧ x = rho s x + s * w ∧
      rho (s * t) x = rho s x + s * rho t w := by
  have hqs : Nat.Coprime q s := Nat.Coprime.coprime_dvd_right (dvd_mul_right s t) hqst
  have hqt : Nat.Coprime q t := Nat.Coprime.coprime_dvd_right (dvd_mul_left t s) hqst
  obtain ⟨r1, hr1, hr1lt, w, hw, hxw⟩ := rho_spec hq hs hqs hx
  obtain ⟨r2, hr2, hr2lt, w2, hw2, hww⟩ := rho_spec hq ht hqt hw
  refine ⟨w, hw, by rw [hr1]; exact hxw, ?_⟩
  have hlt : r1 + s * r2 < s * t := by
    have : s * r2 + s ≤ s * t := by
      calc s * r2 + s = s * (r2 + 1) := by ring
        _ ≤ s * t := Nat.mul_le_mul_left _ hr2lt
    omega
  have := rho_unique (q := q) (s := s * t) (r := r1 + s * r2) hq (Nat.mul_pos hs ht) hqst
    (w := w2) hlt hw2 (by
      rw [hxw, hww]; push_cast; ring) hx
  rw [this, hr1, hr2]; push_cast; ring

theorem rho_mod {q s k r : ℕ} (hq : 0 < q) (hs : 0 < s) (hk : 0 < k)
    (hqsk : Nat.Coprime q (s * k)) {x : ℚ} (hx : IsQ q x)
    (hr : rho (s * k) x = r) : rho s x = ((r % s : ℕ) : ℚ) := by
  have hqs : Nat.Coprime q s := Nat.Coprime.coprime_dvd_right (dvd_mul_right s k) hqsk
  obtain ⟨r', hr', hr'lt, w, hw, hxw⟩ := rho_spec hq (Nat.mul_pos hs hk) hqsk hx
  have hrr : r' = r := by rw [hr'] at hr; exact_mod_cast hr
  subst hrr
  refine rho_unique (q := q) (s := s) hq hs hqs (Nat.mod_lt _ hs)
    (w := ((r' / s : ℕ) : ℚ) + k * w) ((isQ_nat q _).add (hw.mul_nat k)) ?_ hx
  have h1 : (r' : ℚ) = ((r' % s : ℕ) : ℚ) + s * ((r' / s : ℕ) : ℚ) := by
    exact_mod_cast (Nat.mod_add_div r' s).symm
  rw [hxw, h1]; push_cast; ring

section Prefix

variable {K : ℕ}

/-- The rank prefix sum, at a rank. -/
def pre (v : Fin K → ℚ) (j : Fin K) : ℚ := ∑ k ∈ Finset.univ.filter fun k => k ≤ j, v k

theorem prefixSum_eq (σ : Equiv.Perm (Fin K)) (v : Fin K → ℚ) (i : Fin K) :
    prefixSum σ v i = pre v (σ.symm i) := rfl

theorem pre_zero (v : Fin K → ℚ) {j : Fin K} (h : (j : ℕ) = 0) : pre v j = v j := by
  unfold pre
  rw [Finset.sum_eq_single j]
  · intro k hk hkj
    exfalso
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Fin.le_def] at hk
    exact hkj (Fin.ext (by omega))
  · intro hj; simp at hj

theorem pre_succ (v : Fin K → ℚ) {j j' : Fin K} (h : (j' : ℕ) = (j : ℕ) + 1) :
    pre v j' = pre v j + v j' := by
  unfold pre
  have : (Finset.univ.filter fun k : Fin K => k ≤ j') =
      insert j' (Finset.univ.filter fun k : Fin K => k ≤ j) := by
    ext k
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert, Fin.le_def,
      Fin.ext_iff]
    omega
  rw [this, Finset.sum_insert (by
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, not_le, Fin.lt_def]; omega), add_comm]

theorem pre_add (v w : Fin K → ℚ) (j : Fin K) : pre (v + w) j = pre v j + pre w j := by
  simp [pre, Finset.sum_add_distrib]

theorem pre_smul (c : ℚ) (v : Fin K → ℚ) (j : Fin K) : pre (c • v) j = c * pre v j := by
  simp [pre, Finset.mul_sum]

theorem pre_eq_zero_imp (v : Fin K → ℚ) (h : ∀ j, pre v j = 0) : v = 0 := by
  funext j
  by_cases hj : (j : ℕ) = 0
  · rw [← pre_zero v hj, h]; rfl
  · have := pre_succ v (j := ⟨(j : ℕ) - 1, by omega⟩) (j' := j) (by simp; omega)
    rw [h, h] at this
    simpa using this.symm

theorem pre_isQ {q : ℕ} {v : Fin K → ℚ} (h : ∀ j, IsQ q (v j)) (j : Fin K) :
    IsQ q (pre v j) :=
  IsQ.sum _ fun k _ => h k

end Prefix

open Fin.NatCast in
theorem stepMap_inj {K : ℕ} [NeZero K] {e : Fin K → ℕ} {m : ℕ} (hmo : Odd m)
    (he : ∀ i, 1 ≤ e i) {v : Fin K → ℚ} (hv : stepMap e m v = 0) : v = 0 := by
  have hrow : ∀ i, 2 ^ e i * v (finRotate K i) = m * v i := by
    intro i
    have := congrFun hv i
    simp only [stepMap, Pi.zero_apply] at this
    linarith
  by_cases hz : ∃ i, v i = 0
  · obtain ⟨i, hi⟩ := hz
    obtain ⟨k, rfl⟩ : ∃ k, K = k + 1 := ⟨K - 1, by have := NeZero.pos K; omega⟩
    have hstep : ∀ l : Fin (k + 1), v l = 0 → v (l + 1) = 0 := by
      intro l hl
      have := hrow l
      rw [hl, finRotate_apply] at this
      have h2 : (2 : ℚ) ^ e l ≠ 0 := by positivity
      simpa [h2] using this
    have hall : ∀ n : ℕ, v (i + (n : Fin (k + 1))) = 0 := by
      intro n
      induction n with
      | zero => simpa using hi
      | succ n ih =>
        have := hstep _ ih
        simpa [Nat.cast_succ, add_assoc] using this
    funext j
    have := hall ((j - i : Fin (k + 1)) : ℕ)
    rw [Fin.cast_val_eq_self, add_sub_cancel] at this
    exact this
  · push Not at hz
    exfalso
    have hprod : ∏ i, (2 ^ e i * v (finRotate K i)) = ∏ i, ((m : ℚ) * v i) :=
      Finset.prod_congr rfl fun i _ => hrow i
    rw [Finset.prod_mul_distrib, Finset.prod_mul_distrib,
      Equiv.prod_comp (finRotate K) v, Finset.prod_pow_eq_pow_sum] at hprod
    simp only [Finset.prod_const, Finset.card_univ, Fintype.card_fin] at hprod
    have hne : ∏ i, v i ≠ 0 := Finset.prod_ne_zero_iff.2 fun i _ => hz i
    have hpow : (2 : ℚ) ^ (∑ i, e i) = (m : ℚ) ^ K := mul_right_cancel₀ hne hprod
    have hpowN : 2 ^ (∑ i, e i) = m ^ K := by exact_mod_cast hpow
    have hE : (∑ i, e i) ≠ 0 := by
      have : K ≤ ∑ i, e i := by
        calc K = ∑ _i : Fin K, 1 := by simp
          _ ≤ ∑ i, e i := Finset.sum_le_sum fun i _ => he i
      have := NeZero.pos K
      omega
    have h1 : Even (2 ^ (∑ i, e i)) := (Nat.even_pow).2 ⟨even_two, hE⟩
    have h2 : Odd (m ^ K) := hmo.pow
    rw [hpowN] at h1
    exact (Nat.not_even_iff_odd.2 h2) h1

section Cycle

variable {K : ℕ}

theorem stepMap_add (e : Fin K → ℕ) (m : ℕ) (v w : Fin K → ℚ) (i : Fin K) :
    stepMap e m (v + w) i = stepMap e m v i + stepMap e m w i := by
  simp only [stepMap, Pi.add_apply]; ring

theorem stepMap_smul (e : Fin K → ℕ) (m : ℕ) (c : ℚ) (v : Fin K → ℚ) (i : Fin K) :
    stepMap e m (c • v) i = c * stepMap e m v i := by
  simp only [stepMap, Pi.smul_apply, smul_eq_mul]; ring

theorem stepMap_sub (e : Fin K → ℕ) (m : ℕ) (v w : Fin K → ℚ) (i : Fin K) :
    stepMap e m (v - w) i = stepMap e m v i - stepMap e m w i := by
  simp only [stepMap, Pi.sub_apply]; ring

theorem prefixSum_add (σ : Equiv.Perm (Fin K)) (v w : Fin K → ℚ) :
    prefixSum σ (v + w) = prefixSum σ v + prefixSum σ w := by
  funext i; simp only [prefixSum_eq, pre_add, Pi.add_apply]

theorem prefixSum_smul (σ : Equiv.Perm (Fin K)) (c : ℚ) (v : Fin K → ℚ) :
    prefixSum σ (c • v) = c • prefixSum σ v := by
  funext i; simp only [prefixSum_eq, pre_smul, Pi.smul_apply, smul_eq_mul]

theorem prefixSum_sub (σ : Equiv.Perm (Fin K)) (v w : Fin K → ℚ) :
    prefixSum σ (v - w) = prefixSum σ v - prefixSum σ w := by
  have h := prefixSum_add σ (v - w) w
  rw [sub_add_cancel] at h
  rw [h]; abel

theorem matB_add (e : Fin K → ℕ) (m : ℕ) (σ : Equiv.Perm (Fin K)) (v w : Fin K → ℚ)
    (i : Fin K) : matB e m σ (v + w) i = matB e m σ v i + matB e m σ w i := by
  simp only [matB, prefixSum_add, stepMap_add]

theorem matB_smul (e : Fin K → ℕ) (m : ℕ) (σ : Equiv.Perm (Fin K)) (c : ℚ)
    (v : Fin K → ℚ) (i : Fin K) : matB e m σ (c • v) i = c * matB e m σ v i := by
  simp only [matB, prefixSum_smul, stepMap_smul]

theorem matB_sub (e : Fin K → ℕ) (m : ℕ) (σ : Equiv.Perm (Fin K)) (v w : Fin K → ℚ)
    (i : Fin K) : matB e m σ (v - w) i = matB e m σ v i - matB e m σ w i := by
  simp only [matB, prefixSum_sub, stepMap_sub]

theorem matB_inj [NeZero K] {e : Fin K → ℕ} {m : ℕ} (hmo : Odd m) (he : ∀ i, 1 ≤ e i)
    (σ : Equiv.Perm (Fin K)) {v : Fin K → ℚ} (hv : matB e m σ v = 0) : v = 0 := by
  have h1 := stepMap_inj hmo he hv
  apply pre_eq_zero_imp
  intro j
  have := congrFun h1 (σ j)
  simpa [prefixSum_eq] using this

theorem matB_isQ {q : ℕ} {e : Fin K → ℕ} {m : ℕ} (σ : Equiv.Perm (Fin K))
    {v : Fin K → ℚ} (hv : ∀ j, IsQ q (v j)) (i : Fin K) : IsQ q (matB e m σ v i) := by
  have hp : ∀ i, IsQ q (prefixSum σ v i) := fun i => pre_isQ hv _
  have h1 := (hp (finRotate K i)).mul_nat (2 ^ e i)
  have h2 := (hp i).mul_nat m
  have h3 := h1.sub h2
  simpa [matB, stepMap] using h3

theorem two_pre_gaps (y : Fin K → ℚ) (L : ℕ) (σ : Equiv.Perm (Fin K)) (j : Fin K) :
    2 * pre (rankGaps y L σ) j = y (σ j) - L - 2 * (j : ℕ) := by
  suffices h : ∀ n : ℕ, ∀ j : Fin K, (j : ℕ) = n →
      2 * pre (rankGaps y L σ) j = y (σ j) - L - 2 * (j : ℕ) from h _ j rfl
  intro n
  induction n with
  | zero =>
    intro j hj
    rw [pre_zero _ hj]
    simp only [rankGaps, hj, dite_true]
    simp
    ring
  | succ n ih =>
    intro j hj
    have hlt : n < K := by have := j.isLt; omega
    have := pre_succ (rankGaps y L σ) (j := ⟨n, hlt⟩) (j' := j) (by simpa using hj)
    rw [this, mul_add, ih ⟨n, hlt⟩ rfl]
    have hj0 : ¬ (j : ℕ) = 0 := by omega
    have hjj : (⟨(j : ℕ) - 1, by omega⟩ : Fin K) = ⟨n, hlt⟩ := Fin.ext (by simp; omega)
    simp only [rankGaps, hj0, dite_false, hjj]
    simp only [hj]
    push_cast
    ring

theorem y_eq (y : Fin K → ℚ) (L : ℕ) (σ : Equiv.Perm (Fin K)) (i : Fin K) :
    y i = baseProfile L σ i + 2 * prefixSum σ (rankGaps y L σ) i := by
  have := two_pre_gaps y L σ (σ.symm i)
  rw [Equiv.apply_symm_apply] at this
  simp only [baseProfile, prefixSum_eq]
  linarith

theorem isQ_one_of {q M : ℕ} {x : ℚ} (hq : IsQ q x) (hcop : Nat.Coprime q M) (hM : 0 < M)
    {n : ℤ} (hn : (M : ℚ) * x = n) : IsQ 1 x := by
  obtain ⟨z, hz⟩ := hq
  have h1 : (q : ℚ) * n = M * z := by rw [← hn, ← hz]; ring
  have h2 : (q : ℤ) * n = M * z := by exact_mod_cast h1
  have h3 : (M : ℤ) ∣ q * n := ⟨z, h2⟩
  have hc : IsCoprime (M : ℤ) (q : ℤ) := Nat.isCoprime_iff_coprime.mpr hcop.symm
  obtain ⟨k, hk⟩ := hc.dvd_of_dvd_mul_left h3
  refine ⟨k, ?_⟩
  have hM' : (M : ℚ) ≠ 0 := by positivity
  have : (n : ℚ) = M * k := by exact_mod_cast hk
  rw [Nat.cast_one, one_mul]
  apply mul_left_cancel₀ hM'
  rw [hn, this]

end Cycle

theorem IsQ.two_mul {q : ℕ} {x : ℚ} (hx : IsQ q x) : IsQ q (2 * x) := by
  simpa using hx.mul_nat 2

theorem isQ_one_iff {x : ℚ} : IsQ 1 x ↔ ∃ z : ℤ, x = z := by
  simp [IsQ]

theorem rho_quot {q s : ℕ} (hq : 0 < q) (hs : 0 < s) (hqs : Nat.Coprime q s) {x : ℚ}
    (hx : IsQ q x) :
    IsQ q ((x - rho s x) / s) ∧ IsQ 1 (rho s x) ∧ x = rho s x + s * ((x - rho s x) / s) := by
  obtain ⟨r, hr, hrlt, w, hw, hxw⟩ := rho_spec hq hs hqs hx
  have hs' : (s : ℚ) ≠ 0 := by positivity
  have hw' : (x - rho s x) / s = w := by
    rw [hr, hxw]; field_simp; ring
  rw [hw', hr]
  refine ⟨hw, isQ_nat 1 r, hxw⟩

section Cycle2

variable {K : ℕ}

theorem stepMap_isQ {q : ℕ} {e : Fin K → ℕ} {m : ℕ} {v : Fin K → ℚ}
    (hv : ∀ i, IsQ q (v i)) (i : Fin K) : IsQ q (stepMap e m v i) := by
  have h1 := (hv (finRotate K i)).mul_nat (2 ^ e i)
  have h2 := (hv i).mul_nat m
  simpa [stepMap] using h1.sub h2

theorem isQ_y (y : Fin K → ℚ) (hy : ∀ i, Odd (y i).num ∧ Odd (y i).den)
    (hqodd : Odd (commonDen y)) (i : Fin K) :
    ∃ Y : ℤ, Odd Y ∧ (commonDen y : ℚ) * y i = Y := by
  have hd : (y i).den ∣ commonDen y := Finset.dvd_lcm (f := fun i => (y i).den)
    (Finset.mem_univ i)
  obtain ⟨f, hf⟩ := hd
  have hfodd : Odd f := by
    have : Odd ((y i).den * f) := hf ▸ hqodd
    exact (Nat.odd_mul.1 this).2
  refine ⟨(y i).num * f, (hy i).1.mul (Int.odd_coe_nat f |>.2 hfodd), ?_⟩
  have hx : (y i) * (y i).den = (y i).num := Rat.mul_den_eq_num (y i)
  have : (commonDen y : ℚ) = (y i).den * f := by exact_mod_cast hf
  rw [this]; push_cast
  rw [← hx]; ring

theorem isQ_a (y : Fin K → ℚ) (hy : ∀ i, Odd (y i).num ∧ Odd (y i).den) (L : ℕ)
    (hL : Odd L) (σ : Equiv.Perm (Fin K)) (hqodd : Odd (commonDen y)) (j : Fin K) :
    IsQ (commonDen y) (rankGaps y L σ j) := by
  obtain ⟨Y1, hY1, h1⟩ := isQ_y y hy hqodd (σ j)
  have hqL : Odd ((commonDen y : ℤ) * L) :=
    (Int.odd_coe_nat _ |>.2 hqodd).mul (Int.odd_coe_nat _ |>.2 hL)
  unfold rankGaps
  split_ifs with h
  · obtain ⟨w, hw⟩ := hY1.sub_odd hqL
    refine ⟨w, ?_⟩
    have hw' : (Y1 : ℚ) - (commonDen y : ℚ) * L = w + w := by exact_mod_cast hw
    rw [← h1] at hw'
    linarith
  · obtain ⟨Y2, hY2, h2⟩ := isQ_y y hy hqodd (σ ⟨(j : ℕ) - 1, by omega⟩)
    obtain ⟨w, hw⟩ := hY1.sub_odd hY2
    refine ⟨w - commonDen y, ?_⟩
    have hw' : (Y1 : ℚ) - Y2 = w + w := by exact_mod_cast hw
    rw [← h1, ← h2] at hw'
    push_cast
    linarith

theorem commonDen_dvd (y : Fin K → ℚ) (L : ℕ) (σ : Equiv.Perm (Fin K)) {Q : ℕ}
    (hQ : 0 < Q) (ha : ∀ j, IsQ Q (rankGaps y L σ j)) : commonDen y ∣ Q := by
  apply Finset.lcm_dvd
  intro i _
  have hb : IsQ Q (baseProfile L σ i) := by
    unfold baseProfile
    exact (isQ_nat Q L).add (isQ_nat Q _).two_mul
  have hy : IsQ Q (y i) := by
    rw [y_eq y L σ i]
    exact hb.add (pre_isQ ha _).two_mul
  exact den_dvd_of_isQ hQ hy

theorem matB_b_int (y : Fin K → ℚ) (e : Fin K → ℕ) (m : ℕ) (c : ℤ) (L : ℕ)
    (σ : Equiv.Perm (Fin K)) (d : ℕ)
    (hrows : ∀ i, 2 ^ e i * y (finRotate K i) = m * y i + c) (hq : 0 < commonDen y)
    (hd : 1 ≤ d) (hcop : Nat.Coprime (commonDen y) (6 * d))
    (ha : ∀ j, IsQ (commonDen y) (rankGaps y L σ j)) (i : Fin K) :
    IsQ 1 (matB e m σ (fun j => (rankGaps y L σ j - rho d (rankGaps y L σ j)) / d) i) := by
  set a := rankGaps y L σ with hadef
  have hd0 : 0 < d := hd
  have hcd : Nat.Coprime (commonDen y) d :=
    Nat.Coprime.coprime_dvd_right ⟨6, by ring⟩ hcop
  have hc2d : Nat.Coprime (commonDen y) (2 * d) :=
    Nat.Coprime.coprime_dvd_right ⟨3, by ring⟩ hcop
  set b : Fin K → ℚ := fun j => (a j - rho d (a j)) / d with hb
  set ra : Fin K → ℚ := fun j => rho d (a j) with hra
  have hbq : ∀ j, IsQ (commonDen y) (b j) := fun j => (rho_quot hq hd0 hcd (ha j)).1
  have hraq : ∀ j, IsQ 1 (ra j) := fun j => (rho_quot hq hd0 hcd (ha j)).2.1
  have hdb : (d : ℚ) • b = a - ra := by
    funext j
    have hd' : (d : ℚ) ≠ 0 := by positivity
    simp only [hb, hra, Pi.smul_apply, smul_eq_mul, Pi.sub_apply]
    field_simp
  have hyv : y = baseProfile L σ + (2 : ℚ) • prefixSum σ a := by
    funext i; simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]; exact y_eq y L σ i
  have hprof : (fun i => profile L σ a d i) = baseProfile L σ + (2 : ℚ) • prefixSum σ ra := by
    funext i; simp [profile, hra]
  have hrow_i : stepMap e m y i = c := by
    have := hrows i
    simp only [stepMap]; linarith
  have e1 : stepMap e m y i = stepMap e m (baseProfile L σ) i + 2 * matB e m σ a i := by
    rw [hyv, stepMap_add, stepMap_smul]; rfl
  have e2 : stepMap e m (fun i => profile L σ a d i) i =
      stepMap e m (baseProfile L σ) i + 2 * matB e m σ ra i := by
    rw [hprof, stepMap_add, stepMap_smul]; rfl
  have e3 : (d : ℚ) * matB e m σ b i = matB e m σ a i - matB e m σ ra i := by
    rw [← matB_smul, hdb, matB_sub]
  have hprofQ : ∀ i, IsQ 1 (profile L σ a d i) := by
    intro i
    unfold profile baseProfile
    exact ((isQ_nat 1 L).add (isQ_nat 1 _).two_mul).add
      (pre_isQ (q := 1) hraq _).two_mul
  obtain ⟨n, hn⟩ := stepMap_isQ (e := e) (m := m) hprofQ i
  have e4 : ((2 * d : ℕ) : ℚ) * matB e m σ b i = ((c - n : ℤ) : ℚ) := by
    have hn' : stepMap e m (fun i => profile L σ a d i) i = n := by simpa using hn
    push_cast
    rw [← hn']
    linarith
  exact isQ_one_of (matB_isQ σ hbq i) hc2d (by omega) e4

end Cycle2

theorem rho_mix {q s t : ℕ} (hq : 0 < q) (hs : 0 < s) (ht : 0 < t)
    (hqst : Nat.Coprime q (t * s)) {x : ℚ} (hx : IsQ q x) :
    rho (t * s) x = rho s x + s * rho t ((x - rho s x) / s) := by
  rw [mul_comm] at hqst ⊢
  obtain ⟨w, _, hxw, h⟩ := rho_mul hq hs ht hqst hx
  have hs' : (s : ℚ) ≠ 0 := by positivity
  have hw : (x - rho s x) / s = w := by
    rw [div_eq_iff hs']; linarith
  rw [hw]; exact h

theorem coord_data {q : ℕ} (hq : 0 < q) (hcop : Nat.Coprime q 6) {x : ℚ} (hx : IsQ q x) :
    ∃ r : ℕ, r < 6 ∧ rho 6 x = r ∧ rho 2 x = ((r % 2 : ℕ) : ℚ) ∧
      rho 3 x = ((r % 3 : ℕ) : ℚ) := by
  obtain ⟨r, hr, hrlt, _⟩ := rho_spec hq (by norm_num) hcop hx
  refine ⟨r, hrlt, hr, ?_, ?_⟩
  · exact rho_mod (s := 2) (k := 3) hq (by norm_num) (by norm_num) (by simpa using hcop) hx
      (by simpa using hr)
  · exact rho_mod (s := 3) (k := 2) hq (by norm_num) (by norm_num) (by simpa using hcop) hx
      (by simpa using hr)

theorem coord_sign {lam β b u v : ℚ} {r : ℕ} (hr : r < 6) (hu : u = ((r % 2 : ℕ) : ℚ))
    (hv : v = ((r % 3 : ℕ) : ℚ)) (hb : (r : ℚ) ≤ b) (hlam : 0 < lam) (hne : lam ≠ 3 / 2)
    (hβ : β = 2 * lam / (2 * lam - 3)) (hbb : b = u + β * (v - u)) :
    (3 / 2 < lam → 0 ≤ v - u) ∧ (lam < 3 / 2 → v - u ≤ 0) ∧ -1 ≤ v - u ∧ v - u ≤ 2 := by
  have h3 : 2 * lam - 3 ≠ 0 := fun h => hne (by linarith)
  have hβ1 : 3 / 2 < lam → 1 < β := by
    intro h
    rw [hβ, lt_div_iff₀ (by linarith)]; linarith
  have hβ2 : lam < 3 / 2 → β < 0 := by
    intro h
    rw [hβ]
    exact div_neg_of_pos_of_neg (by linarith) (by linarith)
  interval_cases r <;> simp at hu hv <;> subst hu hv <;>
  refine ⟨fun h => ?_, fun h => ?_, ?_, ?_⟩ <;> (try norm_num at hb hbb ⊢) <;> first
    | linarith
    | (have := hβ1 h; linarith)
    | (have := hβ2 h; linarith)

theorem abs_prefix_le {K : ℕ} (σ : Equiv.Perm (Fin K)) (t : Fin K → ℚ) (i : Fin K) :
    |prefixSum σ t i| ≤ ∑ j, |t j| := by
  unfold prefixSum
  calc |∑ k ∈ Finset.univ.filter fun k => k ≤ σ.symm i, t k|
      ≤ ∑ k ∈ Finset.univ.filter fun k => k ≤ σ.symm i, |t k| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ j, |t j| :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          fun _ _ _ => abs_nonneg _

theorem prefix_nonneg {K : ℕ} (σ : Equiv.Perm (Fin K)) {t : Fin K → ℚ} (ht : ∀ j, 0 ≤ t j)
    (i : Fin K) : 0 ≤ prefixSum σ t i :=
  Finset.sum_nonneg fun k _ => ht k

theorem prefix_nonpos {K : ℕ} (σ : Equiv.Perm (Fin K)) {t : Fin K → ℚ} (ht : ∀ j, t j ≤ 0)
    (i : Fin K) : prefixSum σ t i ≤ 0 :=
  Finset.sum_nonpos fun k _ => ht k

theorem abs_comb_le {α β x y S : ℚ} (hα : 0 ≤ α) (hβ : 0 ≤ β) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hxS : x ≤ S) (hyS : y ≤ S) : |α * x - β * y| ≤ max α β * S := by
  have hS : 0 ≤ S := hx.trans hxS
  have h1 : α * x ≤ max α β * S :=
    mul_le_mul (le_max_left _ _) hxS hx (le_trans hα (le_max_left _ _))
  have h2 : β * y ≤ max α β * S :=
    mul_le_mul (le_max_right _ _) hyS hy (le_trans hα (le_max_left _ _))
  have h3 : 0 ≤ α * x := mul_nonneg hα hx
  have h4 : 0 ≤ β * y := mul_nonneg hβ hy
  rw [abs_le]; constructor <;> linarith

theorem matB_abs_le {K : ℕ} (e : Fin K → ℕ) (m : ℕ) (σ : Equiv.Perm (Fin K))
    {t : Fin K → ℚ} (hsign : (∀ j, 0 ≤ t j) ∨ (∀ j, t j ≤ 0)) (i : Fin K) :
    |matB e m σ t i| ≤ max (m : ℚ) (2 ^ (e i)) * ∑ j, |t j| := by
  have hx := abs_prefix_le σ t (finRotate K i)
  have hy := abs_prefix_le σ t i
  have hmax : max ((2 : ℚ) ^ e i) (m : ℚ) = max (m : ℚ) (2 ^ e i) := max_comm _ _
  rw [← hmax]
  unfold matB stepMap
  rcases hsign with h | h
  · exact abs_comb_le (by positivity) (by positivity) (prefix_nonneg σ h _) (prefix_nonneg σ h _)
      ((le_abs_self _).trans hx) ((le_abs_self _).trans hy)
  · have := abs_comb_le (α := 2 ^ e i) (β := m) (by positivity) (by positivity)
      (x := -prefixSum σ t (finRotate K i)) (y := -prefixSum σ t i)
      (neg_nonneg.2 (prefix_nonpos σ h _)) (neg_nonneg.2 (prefix_nonpos σ h _))
      ((neg_le_abs _).trans hx) ((neg_le_abs _).trans hy)
    rwa [show (2 : ℚ) ^ e i * -prefixSum σ t (finRotate K i) - m * -prefixSum σ t i
      = -(2 ^ e i * prefixSum σ t (finRotate K i) - m * prefixSum σ t i) by ring,
      abs_neg] at this

theorem prefixSum_inj {K : ℕ} (σ : Equiv.Perm (Fin K)) {X Y : Fin K → ℚ}
    (h : prefixSum σ X = prefixSum σ Y) : X = Y := by
  have h0 : prefixSum σ (X - Y) = 0 := by rw [prefixSum_sub, h, sub_self]
  have : X - Y = 0 := by
    apply pre_eq_zero_imp
    intro j
    have := congrFun h0 (σ j)
    simpa [prefixSum_eq] using this
  exact sub_eq_zero.mp this

theorem IsQ.of_one {x : ℚ} (h : IsQ 1 x) (q : ℕ) : IsQ q x := by
  obtain ⟨z, hz⟩ := h
  exact ⟨q * z, by push_cast; rw [← hz]; simp⟩

theorem profile_congr {K : ℕ} (L : ℕ) (σ : Equiv.Perm (Fin K)) (a : Fin K → ℚ) {s s' : ℕ}
    (h : ∀ j, rho s (a j) = rho s' (a j)) : profile L σ a s = profile L σ a s' := by
  have : (fun j => rho s (a j)) = fun j => rho s' (a j) := funext h
  funext i
  simp only [profile, this]

theorem profile_inj {K : ℕ} (L : ℕ) (σ : Equiv.Perm (Fin K)) (a : Fin K → ℚ) {s s' : ℕ}
    (h : profile L σ a s = profile L σ a s') : ∀ j, rho s (a j) = rho s' (a j) := by
  have : (fun j => rho s (a j)) = fun j => rho s' (a j) := by
    apply prefixSum_inj σ
    funext i
    have := congrFun h i
    simp only [profile] at this
    linarith
  exact fun j => congrFun this j

theorem main {K : ℕ} [NeZero K] (e : Fin K → ℕ) (m : ℕ) (L : ℕ) (σ : Equiv.Perm (Fin K))
    (d q : ℕ) (hmo : Odd m) (he : ∀ i, 1 ≤ e i) (hd : 1 ≤ d) (hq : 0 < q)
    (hcop : Nat.Coprime q (6 * d)) (a b b2 b3 : Fin K → ℚ)
    (hqa : ∀ j, IsQ q (a j))
    (hdiv : ∀ Q : ℕ, 0 < Q → (∀ j, IsQ Q (a j)) → q ∣ Q)
    (hBb : ∀ i, IsQ 1 (matB e m σ b i))
    (hage : ∀ j, rho (6 * d) (a j) ≤ a j)
    (hb : b = fun j => (a j - rho d (a j)) / d)
    (hb2 : b2 = fun j => (b j - rho 2 (b j)) / 2)
    (hb3 : b3 = fun j => (b j - rho 3 (b j)) / 3)
    (hdep : ∃ α β : ℚ, (α ≠ 0 ∨ β ≠ 0) ∧ α • matB e m σ b2 + β • matB e m σ b3 = 0) :
    ((b2 = 0 ∨ b3 = 0) → q = 1) ∧
    (b2 ≠ 0 → b3 ≠ 0 →
      ∃ lam : ℚ, 0 < lam ∧ b2 = lam • b3 ∧
        (lam = 3 / 2 ↔ (profile L σ a (2 * d) = profile L σ a (3 * d) ∧
          profile L σ a (3 * d) = profile L σ a (6 * d))) ∧
        (lam ≠ 3 / 2 → ∀ (β : ℚ) (t : Fin K → ℚ) (S : ℚ),
          β = 2 * lam / (2 * lam - 3) →
          t = (fun j => rho 3 (b j) - rho 2 (b j)) →
          S = ∑ j, |t j| →
          (t ≠ 0 ∧ ((∀ j, 0 ≤ t j) ∨ (∀ j, t j ≤ 0))) ∧
          (∀ i, ∃ z : ℤ, matB e m σ t i = z ∧ (q : ℤ) ∣ z) ∧
          ((q : ℚ) ≤
              Finset.univ.sup' Finset.univ_nonempty
                (fun i => |matB e m σ t i|) ∧
            Finset.univ.sup' Finset.univ_nonempty
                (fun i => |matB e m σ t i|) ≤
              max (m : ℚ) (2 ^ (Finset.univ.sup' Finset.univ_nonempty e)) * S ∧
            max (m : ℚ) (2 ^ (Finset.univ.sup' Finset.univ_nonempty e)) * S ≤
              2 * K *
                max (m : ℚ) (2 ^ (Finset.univ.sup' Finset.univ_nonempty e))))) := by
  have hd0 : 0 < d := hd
  have hdQ : (0 : ℚ) < d := by exact_mod_cast hd0
  have hcop6 : Nat.Coprime q 6 := Nat.Coprime.coprime_dvd_right ⟨d, rfl⟩ hcop
  have hcopd : Nat.Coprime q d := Nat.Coprime.coprime_dvd_right ⟨6, by ring⟩ hcop
  have hcop2 : Nat.Coprime q (2 * d) := Nat.Coprime.coprime_dvd_right ⟨3, by ring⟩ hcop
  have hcop3 : Nat.Coprime q (3 * d) := Nat.Coprime.coprime_dvd_right ⟨2, by ring⟩ hcop
  have hbj_def : ∀ j, b j = (a j - rho d (a j)) / d := fun j => by rw [hb]
  have hb2j : ∀ j, b2 j = (b j - rho 2 (b j)) / 2 := fun j => by rw [hb2]
  have hb3j : ∀ j, b3 j = (b j - rho 3 (b j)) / 3 := fun j => by rw [hb3]
  have hbj : ∀ j, IsQ q (b j) ∧ IsQ 1 (rho d (a j)) ∧ a j = rho d (a j) + d * b j := by
    intro j; rw [hbj_def j]; exact rho_quot hq hd0 hcopd (hqa j)
  have hbq : ∀ j, IsQ q (b j) := fun j => (hbj j).1
  have hmix6 : ∀ j, rho (6 * d) (a j) = rho d (a j) + d * rho 6 (b j) := by
    intro j; rw [rho_mix hq hd0 (by norm_num) hcop (hqa j), ← hbj_def j]
  have hmix2 : ∀ j, rho (2 * d) (a j) = rho d (a j) + d * rho 2 (b j) := by
    intro j; rw [rho_mix hq hd0 (by norm_num) hcop2 (hqa j), ← hbj_def j]
  have hmix3 : ∀ j, rho (3 * d) (a j) = rho d (a j) + d * rho 3 (b j) := by
    intro j; rw [rho_mix hq hd0 (by norm_num) hcop3 (hqa j), ← hbj_def j]
  have hb6 : ∀ j, rho 6 (b j) ≤ b j := by
    intro j
    have h1 := hage j
    rw [hmix6 j] at h1
    have h2 := (hbj j).2.2
    have : (d : ℚ) * rho 6 (b j) ≤ d * b j := by linarith
    exact le_of_mul_le_mul_left this hdQ
  have hcd : ∀ j, ∃ r : ℕ, r < 6 ∧ rho 6 (b j) = r ∧ rho 2 (b j) = ((r % 2 : ℕ) : ℚ) ∧
      rho 3 (b j) = ((r % 3 : ℕ) : ℚ) := fun j => coord_data hq hcop6 (hbq j)
  have hb2nn : ∀ j, 0 ≤ b2 j := by
    intro j
    obtain ⟨r, hr, h6, h2, h3⟩ := hcd j
    have h := hb6 j
    rw [h6] at h
    have : ((r % 2 : ℕ) : ℚ) ≤ r := by exact_mod_cast Nat.mod_le r 2
    rw [hb2j, h2]
    exact div_nonneg (by linarith) (by norm_num)
  have hb3nn : ∀ j, 0 ≤ b3 j := by
    intro j
    obtain ⟨r, hr, h6, h2, h3⟩ := hcd j
    have h := hb6 j
    rw [h6] at h
    have : ((r % 3 : ℕ) : ℚ) ≤ r := by exact_mod_cast Nat.mod_le r 3
    rw [hb3j, h3]
    exact div_nonneg (by linarith) (by norm_num)
  have hu1 : ∀ j, IsQ 1 (rho 2 (b j)) := by
    intro j
    obtain ⟨r, hr, h6, h2, h3⟩ := hcd j
    rw [h2]; exact isQ_nat 1 _
  have hv1 : ∀ j, IsQ 1 (rho 3 (b j)) := by
    intro j
    obtain ⟨r, hr, h6, h2, h3⟩ := hcd j
    rw [h3]; exact isQ_nat 1 _
  have hq1 : (∀ j, IsQ 1 (b j)) → q = 1 := by
    intro h
    have h1 : ∀ j, IsQ 1 (a j) := fun j => by
      rw [(hbj j).2.2]; exact (hbj j).2.1.add ((h j).mul_nat d)
    have := hdiv 1 one_pos h1
    exact Nat.dvd_one.1 this
  refine ⟨?_, ?_⟩
  · rintro (h | h)
    · apply hq1
      intro j
      have h0 : b2 j = 0 := by rw [h]; rfl
      rw [hb2j] at h0
      have : b j = rho 2 (b j) := by linarith
      rw [this]; exact hu1 j
    · apply hq1
      intro j
      have h0 : b3 j = 0 := by rw [h]; rfl
      rw [hb3j] at h0
      have : b j = rho 3 (b j) := by linarith
      rw [this]; exact hv1 j
  intro hb2ne hb3ne
  obtain ⟨α, β, hab, hrel⟩ := hdep
  have hlin : α • b2 + β • b3 = 0 := by
    apply matB_inj hmo he σ
    funext i
    rw [matB_add, matB_smul, matB_smul]
    simpa using congrFun hrel i
  have hlinj : ∀ j, α * b2 j + β * b3 j = 0 := fun j => by
    simpa using congrFun hlin j
  obtain ⟨j3, hj3⟩ := Function.ne_iff.1 hb3ne
  obtain ⟨j2, hj2⟩ := Function.ne_iff.1 hb2ne
  have hα : α ≠ 0 := by
    intro h0
    have hβ : β ≠ 0 := hab.resolve_left (not_not.2 h0)
    apply hb3ne
    funext j
    have := hlinj j
    rw [h0] at this
    simpa [hβ] using this
  have hβ : β ≠ 0 := by
    intro h0
    apply hb2ne
    funext j
    have := hlinj j
    rw [h0] at this
    simpa [hα] using this
  set lam : ℚ := -β / α with hlamdef
  have hb2lam : b2 = lam • b3 := by
    funext j
    have := hlinj j
    simp only [Pi.smul_apply, smul_eq_mul, hlamdef]
    field_simp
    linarith
  have hb3pos : 0 < b3 j3 := lt_of_le_of_ne (hb3nn j3) (Ne.symm hj3)
  have hlam0 : 0 ≤ lam := by
    by_contra hneg
    push Not at hneg
    have h1 : b2 j3 = lam * b3 j3 := by rw [hb2lam]; rfl
    have := hb2nn j3
    nlinarith
  have hlam : 0 < lam := by
    rcases hlam0.lt_or_eq with h | h
    · exact h
    · exfalso
      apply hb2ne
      rw [hb2lam, ← h]; simp
  have hb2lamj : ∀ j, b2 j = lam * b3 j := fun j => by rw [hb2lam]; rfl
  have h1 : ∀ j, (3 - 2 * lam) * b j = 3 * rho 2 (b j) - 2 * lam * rho 3 (b j) := by
    intro j
    have h := hb2lamj j
    rw [hb2j, hb3j] at h
    linear_combination (6 : ℚ) * h
  have huv : lam = 3 / 2 ↔ ∀ j, rho 2 (b j) = rho 3 (b j) := by
    constructor
    · intro hl j
      have := h1 j
      rw [hl] at this
      linarith
    · intro huv
      have h2 : (3 - 2 * lam) * (b j3 - rho 2 (b j3)) = 0 := by
        have := h1 j3
        rw [← huv j3] at this
        linear_combination this
      rcases mul_eq_zero.1 h2 with h | h
      · linarith
      · exfalso
        apply hj3
        rw [hb3j, ← huv j3]
        have : b j3 - rho 2 (b j3) = 0 := h
        rw [this]; simp
  have hprof : (profile L σ a (2 * d) = profile L σ a (3 * d) ∧
      profile L σ a (3 * d) = profile L σ a (6 * d)) ↔ ∀ j, rho 2 (b j) = rho 3 (b j) := by
    constructor
    · rintro ⟨h, -⟩ j
      have := profile_inj L σ a h j
      rw [hmix2 j, hmix3 j] at this
      have h' : (d : ℚ) * rho 2 (b j) = d * rho 3 (b j) := by linarith
      exact mul_left_cancel₀ hdQ.ne' h'
    · intro huv
      have hA : profile L σ a (2 * d) = profile L σ a (3 * d) :=
        profile_congr L σ a fun j => by rw [hmix2 j, hmix3 j, huv j]
      refine ⟨hA, profile_congr L σ a fun j => ?_⟩
      obtain ⟨r, hr, h6, h2, h3⟩ := hcd j
      have h23 := huv j
      rw [h2, h3] at h23
      have hrr : r % 3 = r := by
        have : r % 2 = r % 3 := by exact_mod_cast h23
        omega
      rw [hmix3 j, hmix6 j, h6, h3, hrr]
  refine ⟨lam, hlam, hb2lam, huv.trans hprof.symm, ?_⟩
  intro hne β t S hβ ht hS
  have htj : ∀ j, t j = rho 3 (b j) - rho 2 (b j) := fun j => by rw [ht]
  have h3ne : 2 * lam - 3 ≠ 0 := fun h => hne (by linarith)
  have hbb : ∀ j, b j = rho 2 (b j) + β * t j := by
    intro j
    rw [htj j, hβ]
    have := h1 j
    field_simp
    linear_combination (-1 : ℚ) * this
  have hsg : ∀ j, (3 / 2 < lam → 0 ≤ t j) ∧ (lam < 3 / 2 → t j ≤ 0) ∧ -1 ≤ t j ∧ t j ≤ 2 := by
    intro j
    obtain ⟨r, hr, h6, h2, h3⟩ := hcd j
    have hbr := hb6 j
    rw [h6] at hbr
    have hbj' := hbb j
    rw [htj j] at hbj'
    rw [htj j]
    exact coord_sign hr h2 h3 hbr hlam hne hβ hbj'
  have hsign : (∀ j, 0 ≤ t j) ∨ (∀ j, t j ≤ 0) := by
    rcases lt_or_gt_of_ne hne with h | h
    · exact Or.inr fun j => (hsg j).2.1 h
    · exact Or.inl fun j => (hsg j).1 h
  have htne : t ≠ 0 := by
    intro h0
    apply hne
    apply huv.2
    intro j
    have := congrFun h0 j
    rw [htj j] at this
    simp only [Pi.zero_apply] at this
    linarith
  have ht1 : ∀ j, IsQ 1 (t j) := fun j => by rw [htj j]; exact (hv1 j).sub (hu1 j)
  have hBt : ∀ i, IsQ 1 (matB e m σ t i) := fun i => matB_isQ σ ht1 i
  have hbvec : b = (fun j => rho 2 (b j)) + β • t := by
    funext j; simpa using hbb j
  have hdenq : q ∣ β.den := by
    apply hdiv β.den β.den_pos
    intro j
    have hβq : IsQ β.den β := ⟨β.num, by rw [mul_comm]; exact Rat.mul_den_eq_num β⟩
    have hbjq : IsQ β.den (b j) := by
      rw [hbb j]
      obtain ⟨z, hz⟩ := ht1 j
      have htz : t j = z := by simpa using hz
      refine ((hu1 j).of_one _).add ?_
      rw [htz, mul_comm]; exact hβq.mul_int z
    rw [(hbj j).2.2]
    exact ((hbj j).2.1.of_one _).add (hbjq.mul_nat d)
  have hBu : ∀ i, IsQ 1 (matB e m σ (fun j => rho 2 (b j)) i) := fun i => matB_isQ σ hu1 i
  have hdivt : ∀ i, ∃ z : ℤ, matB e m σ t i = z ∧ (q : ℤ) ∣ z := by
    intro i
    obtain ⟨zt, hzt⟩ := isQ_one_iff.1 (hBt i)
    refine ⟨zt, hzt, ?_⟩
    obtain ⟨zb, hzb⟩ := isQ_one_iff.1 (hBb i)
    obtain ⟨zu, hzu⟩ := isQ_one_iff.1 (hBu i)
    have hrel : matB e m σ b i =
        matB e m σ (fun j => rho 2 (b j)) i + β * matB e m σ t i := by
      conv_lhs => rw [hbvec]
      rw [matB_add, matB_smul]
    have h5 : β * zt = (zb : ℚ) - zu := by
      rw [← hzb, ← hzu, ← hzt]; linarith
    have hden := Rat.mul_den_eq_num β
    have h6 : (β.num : ℚ) * zt = (β.den : ℚ) * ((zb : ℚ) - zu) := by
      rw [← hden]; linear_combination (β.den : ℚ) * h5
    have h7 : β.num * zt = (β.den : ℤ) * (zb - zu) := by exact_mod_cast h6
    have hc : IsCoprime (β.den : ℤ) β.num := by
      rw [Int.isCoprime_iff_gcd_eq_one, Int.gcd_comm]
      simpa [Int.gcd] using β.reduced
    have h8 : (β.den : ℤ) ∣ zt := hc.dvd_of_dvd_mul_left ⟨zb - zu, h7⟩
    exact (Int.natCast_dvd_natCast.2 hdenq).trans h8
  have hZ : ∃ i, matB e m σ t i ≠ 0 := by
    by_contra hall
    push Not at hall
    exact htne (matB_inj hmo he σ (funext hall))
  obtain ⟨i0, hi0⟩ := hZ
  obtain ⟨z0, hz0, hqz0⟩ := hdivt i0
  have hz0ne : z0 ≠ 0 := by intro h; apply hi0; rw [hz0, h]; simp
  have hqle : (q : ℚ) ≤ |matB e m σ t i0| := by
    have h1 : (q : ℤ) ≤ |z0| := Int.le_of_dvd (abs_pos.2 hz0ne) ((dvd_abs _ _).2 hqz0)
    rw [hz0, ← Int.cast_abs]
    exact_mod_cast h1
  have hS0 : 0 ≤ S := hS ▸ Finset.sum_nonneg fun j _ => abs_nonneg _
  have hMnn : (0 : ℚ) ≤ max (m : ℚ) (2 ^ (Finset.univ.sup' Finset.univ_nonempty e)) :=
    le_max_of_le_left (Nat.cast_nonneg m)
  have hup : ∀ i, |matB e m σ t i| ≤
      max (m : ℚ) (2 ^ (Finset.univ.sup' Finset.univ_nonempty e)) * S := by
    intro i
    refine (matB_abs_le e m σ hsign i).trans ?_
    rw [← hS]
    apply mul_le_mul_of_nonneg_right _ hS0
    apply max_le_max le_rfl
    exact pow_le_pow_right₀ (by norm_num) (Finset.le_sup' e (Finset.mem_univ i))
  have hSK : S ≤ 2 * K := by
    rw [hS]
    calc ∑ j, |t j| ≤ ∑ _j : Fin K, (2 : ℚ) :=
          Finset.sum_le_sum fun j _ =>
            abs_le.2 ⟨by linarith [(hsg j).2.2.1], (hsg j).2.2.2⟩
      _ = 2 * K := by simp [mul_comm]
  refine ⟨⟨htne, hsign⟩, hdivt, ?_, ?_, ?_⟩
  · exact hqle.trans (Finset.le_sup' (fun i => |matB e m σ t i|) (Finset.mem_univ i0))
  · exact Finset.sup'_le _ _ fun i _ => hup i
  · calc _ ≤ max (m : ℚ) (2 ^ (Finset.univ.sup' Finset.univ_nonempty e)) * (2 * K) :=
          mul_le_mul_of_nonneg_left hSK hMnn
      _ = _ := by ring

theorem claim : statement := by
  intro K _ y e m c L σ d hpos hodd hinj he hm hmo hc hrows hL1 hLo hmono hd hcop
    a b b2 b3 ha hage hb hb2 hb3 hdep
  have hq : 0 < commonDen y := by
    rcases Nat.eq_zero_or_pos (commonDen y) with h | h
    · rw [h, Nat.coprime_zero_left] at hcop
      omega
    · exact h
  have hqodd : Odd (commonDen y) := by
    by_contra hev
    have h2 : 2 ∣ commonDen y := by
      rw [Nat.not_odd_iff_even] at hev
      exact even_iff_two_dvd.1 hev
    have h3 : Nat.Coprime 2 (6 * d) := Nat.Coprime.coprime_dvd_left h2 hcop
    have h4 := Nat.Coprime.eq_one_of_dvd h3 ⟨3 * d, by ring⟩
    omega
  have hqa : ∀ j, IsQ (commonDen y) (a j) := by
    subst ha
    exact isQ_a y hodd L hLo σ hqodd
  have hdiv : ∀ Q : ℕ, 0 < Q → (∀ j, IsQ Q (a j)) → commonDen y ∣ Q := by
    subst ha
    exact fun Q hQ h => commonDen_dvd y L σ hQ h
  have hBb : ∀ i, IsQ 1 (matB e m σ b i) := by
    subst ha hb
    exact fun i => matB_b_int y e m c L σ d hrows hq hd hcop
      (fun j => isQ_a y hodd L hLo σ hqodd j) i
  exact main e m L σ d (commonDen y) hmo he hd hq hcop a b b2 b3 hqa hdiv hBb hage hb hb2 hb3
    hdep

end Collatz.L2603
