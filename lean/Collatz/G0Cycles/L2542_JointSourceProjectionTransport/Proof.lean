/-
Collatz/G0Cycles/L2542_JointSourceProjectionTransport/Proof.lean -- proof of
claim L2542.

Wiki claim: wiki/theory/g0_cycles/L2542_joint_source_projection_transport (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Prefix sums: the extended prefix sums satisfy `S (j + 1) = S j + w j`
  and `S (j + K) = S j + A` (`prefixSum_succ`, `prefixSum_add_K`), so
  every window sum of a periodic word is its period sum (`sum_rotate`).
* Affine closure: the recursion makes `F_f h_i = h_(i+1) F_w` an algebraic
  identity (`state_comm`); `h_i (x_i) = y_(k+i)` by induction from
  `h_0 (x_0) = y_k` (`state_apply`); the slope returns to `alpha` because
  the exponent sums agree and the constant returns because both literal
  closures give the same value at `x_0` (`state_closed`).
* Source projection: with `f_i = 2^S(i) / m^i`, `g_s = 2^H(s) / m^s`, the
  convolution identity gives `sum_t beta_t m^(-t) f_(j-t) = g_(sigma j)`
  (`part_A`); the weighted source past-sum `R` and the target past-sum
  `Q` satisfy the same increments up to the permutation, and their
  difference is the finite crossing sum `psi` (`core`, `psi_succ`,
  `psi_shift`): both sides have the same increments and scale by
  `rho = 2^A / m^K != 1` under `j -> j + K`, so their difference is zero.
  The finite sum lies in `Z[1/(2m)]` (`psi_mem`).
* Conductor: every phase has denominator dividing `D` by its literal
  closure (`phase_den_dvd`); with `alpha`, `gamma` in the localization away
  from `D` the recursion keeps all states there (`state_RD`), so `q y` is
  integral for the source conductor `q` (`conductor_dvd`).
-/
import Collatz.G0Cycles.L2542_JointSourceProjectionTransport.Statement

namespace Collatz.L2542

section PrefixSums

variable {K : ℕ} {α : Type*}

lemma periodic_add_mul {f : ℤ → α} (h : ∀ j, f (j + K) = f j) (j n : ℤ) :
    f (j + n * K) = f j := by
  induction n using Int.induction_on with
  | zero => simp
  | succ n ih =>
    have : j + ((n : ℤ) + 1) * K = (j + n * K) + K := by ring
    rw [this, h, ih]
  | pred n ih =>
    have h1 : j + (-(n : ℤ) - 1) * K + K = j + (-(n : ℤ)) * K := by ring
    have := h (j + (-(n : ℤ) - 1) * K)
    rw [h1, ih] at this
    exact this.symm

lemma prefixSum_succ (hK : 0 < K) (w : ℤ → ℕ) (hw : ∀ j, w (j + K) = w j) (j : ℤ) :
    prefixSum K w (j + 1) = prefixSum K w j + w j := by
  have hK' : (0 : ℤ) < K := by exact_mod_cast hK
  have hdm := Int.mul_ediv_add_emod j K
  have hr0 : 0 ≤ j % (K : ℤ) := Int.emod_nonneg _ hK'.ne'
  have hr1 : j % (K : ℤ) < K := Int.emod_lt_of_pos _ hK'
  have hwj : w j = w ((j % (K : ℤ)).toNat : ℤ) := by
    rw [Int.toNat_of_nonneg hr0]
    have := periodic_add_mul hw (j % (K : ℤ)) (j / K)
    rw [← this]
    congr 1
    linarith
  rcases lt_or_ge ((j % (K : ℤ)) + 1) (K : ℤ) with h | h
  · have h1 : (j + 1) / (K : ℤ) = j / K ∧ (j + 1) % (K : ℤ) = j % K + 1 := by
      rw [Int.ediv_emod_unique hK']
      refine ⟨by linarith, by linarith, h⟩
    unfold prefixSum
    rw [h1.1, h1.2, hwj]
    have : (j % (K : ℤ) + 1).toNat = (j % (K : ℤ)).toNat + 1 := by omega
    rw [this, Finset.sum_range_succ]
    ring
  · have hr : j % (K : ℤ) + 1 = K := by omega
    have h1 : (j + 1) / (K : ℤ) = j / K + 1 ∧ (j + 1) % (K : ℤ) = 0 := by
      rw [Int.ediv_emod_unique hK']
      refine ⟨by linarith, le_refl _, hK'⟩
    have h2 : (j % (K : ℤ)).toNat + 1 = K := by omega
    have h3 : ∑ i ∈ Finset.range K, (w (i : ℤ) : ℤ) =
        ∑ i ∈ Finset.range (j % (K : ℤ)).toNat, (w (i : ℤ) : ℤ) +
          w ((j % (K : ℤ)).toNat : ℤ) := by
      conv_lhs => rw [← h2]
      rw [Finset.sum_range_succ]
    unfold prefixSum
    rw [h1.1, h1.2, hwj]
    simp only [Int.toNat_zero, Finset.range_zero, Finset.sum_empty]
    rw [h3]
    ring

lemma prefixSum_add_K (hK : 0 < K) (w : ℤ → ℕ) (j : ℤ) :
    prefixSum K w (j + K) = prefixSum K w j + ∑ i ∈ Finset.range K, (w (i : ℤ) : ℤ) := by
  have hK' : (0 : ℤ) < K := by exact_mod_cast hK
  have hdm := Int.mul_ediv_add_emod j K
  have hr0 : 0 ≤ j % (K : ℤ) := Int.emod_nonneg _ hK'.ne'
  have hr1 : j % (K : ℤ) < K := Int.emod_lt_of_pos _ hK'
  have h1 : (j + K) / (K : ℤ) = j / K + 1 ∧ (j + K) % (K : ℤ) = j % K := by
    rw [Int.ediv_emod_unique hK']
    refine ⟨by linarith, hr0, hr1⟩
  unfold prefixSum
  rw [h1.1, h1.2]
  ring

lemma prefixSum_sub (hK : 0 < K) (w : ℤ → ℕ) (hw : ∀ j, w (j + K) = w j) (j : ℤ)
    (n : ℕ) :
    prefixSum K w (j + n) = prefixSum K w j + ∑ i ∈ Finset.range n, (w (j + i) : ℤ) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have : j + ((n + 1 : ℕ) : ℤ) = (j + n) + 1 := by push_cast; ring
    rw [this, prefixSum_succ hK w hw, ih, Finset.sum_range_succ]
    ring

lemma sum_rotate (hK : 0 < K) (w : ℤ → ℕ) (hw : ∀ j, w (j + K) = w j) (j : ℤ) :
    ∑ i ∈ Finset.range K, (w (j + i) : ℤ) =
      ∑ i ∈ Finset.range K, (w (i : ℤ) : ℤ) := by
  have := prefixSum_sub hK w hw j K
  rw [prefixSum_add_K hK] at this
  linarith

end PrefixSums

section Core

variable {K : ℕ}

lemma exists_bound (hK : 0 < K) (σ : ℤ → ℤ) (hσ : ∀ j, σ (j + K) = σ j + K) :
    ∃ M : ℕ, ∀ j, |σ j - j| ≤ M := by
  have hK' : (0 : ℤ) < K := by exact_mod_cast hK
  refine ⟨∑ r ∈ Finset.range K, (σ (r : ℤ) - r).natAbs, fun j => ?_⟩
  have hper : ∀ j, (fun i => σ i - i) (j + K) = (fun i => σ i - i) j := by
    intro j; simp only [hσ]; ring
  have h1 := periodic_add_mul (K := K) (f := fun i => σ i - i) hper (j % (K : ℤ)) (j / K)
  have h2 : j % (K : ℤ) + j / K * K = j := by
    have := Int.mul_ediv_add_emod j K
    linarith
  rw [h2] at h1
  rw [h1]
  have hr0 : 0 ≤ j % (K : ℤ) := Int.emod_nonneg _ hK'.ne'
  have hr1 : j % (K : ℤ) < K := Int.emod_lt_of_pos _ hK'
  have hmem : (j % (K : ℤ)).toNat ∈ Finset.range K := by
    rw [Finset.mem_range]; omega
  have := Finset.single_le_sum (f := fun r : ℕ => (σ (r : ℤ) - r).natAbs)
    (fun _ _ => Nat.zero_le _) hmem
  simp only [Int.toNat_of_nonneg hr0] at this
  have h3 : |σ (j % (K : ℤ)) - j % (K : ℤ)| =
      (((σ (j % (K : ℤ)) - j % (K : ℤ)).natAbs : ℕ) : ℤ) := by
    rw [Int.abs_eq_natAbs]
  rw [h3]
  exact_mod_cast this

/-- telescoping over an integer interval -/
lemma sum_Ico_tele (F : ℤ → ℚ) (a p : ℤ) (h : a ≤ p) :
    ∑ s ∈ Finset.Ico a p, (F (s + 1) - F s) = F p - F a := by
  induction p, h using Int.leInduction with
  | base => simp
  | succ p hp ih =>
    have : Finset.Ico a (p + 1) = insert p (Finset.Ico a p) := by
      ext s; simp only [Finset.mem_Ico, Finset.mem_insert]; omega
    rw [this, Finset.sum_insert (by simp), ih]
    ring

lemma sum_Ico_tele_ind (F : ℤ → ℚ) (a b p : ℤ) (h1 : a ≤ p) (h2 : p ≤ b) :
    ∑ s ∈ Finset.Ico a b, (F (s + 1) - F s) * (if s < p then 1 else 0) = F p - F a := by
  have : ∑ s ∈ Finset.Ico a b, (F (s + 1) - F s) * (if s < p then 1 else 0) =
      ∑ s ∈ Finset.Ico a p, (F (s + 1) - F s) := by
    simp only [mul_ite, mul_one, mul_zero]
    rw [← Finset.sum_filter]
    congr 1
    ext s
    simp only [Finset.mem_filter, Finset.mem_Ico]
    omega
  rw [this, sum_Ico_tele F a p h1]

/-- the crossing indicator of the finite correction -/
def tInd (σ τ : ℤ → ℤ) (j s : ℤ) : ℚ :=
  (if s < σ j then 1 else 0) - (if τ s < j then 1 else 0)

/-- the finite correction sum -/
def psi (M : ℕ) (σ τ : ℤ → ℤ) (g : ℤ → ℚ) (j : ℤ) : ℚ :=
  ∑ s ∈ Finset.Ico (j - M) (j + M), g s * tInd σ τ j s

lemma psi_window {M : ℕ} {σ τ : ℤ → ℤ} (hM : ∀ j, |σ j - j| ≤ M)
    (hτ : ∀ s, σ (τ s) = s) (g : ℤ → ℚ) (j a b : ℤ) (ha : a ≤ j - M)
    (hb : j + M ≤ b) :
    ∑ s ∈ Finset.Ico a b, g s * tInd σ τ j s = psi M σ τ g j := by
  symm
  apply Finset.sum_subset (Finset.Ico_subset_Ico ha hb)
  intro s hs hns
  simp only [Finset.mem_Ico, not_and_or, not_lt, not_le] at hs hns
  have h1 := hM j
  have h2 := hM (τ s)
  rw [hτ s] at h2
  rw [abs_le] at h1 h2
  have : tInd σ τ j s = 0 := by
    unfold tInd
    split_ifs <;> first | (exfalso; omega) | norm_num
  rw [this, mul_zero]

lemma psi_shift {M : ℕ} {σ τ : ℤ → ℤ} {K : ℕ}
    (hσK : ∀ j, σ (j + K) = σ j + K) (hστ : ∀ j, τ (σ j) = j)
    (hτσ : ∀ s, σ (τ s) = s) {ρ : ℚ} {g : ℤ → ℚ} (hg : ∀ s, g (s + K) = ρ * g s)
    (j : ℤ) :
    psi M σ τ g (j + K) = ρ * psi M σ τ g j := by
  have hτK : ∀ s, τ (s + K) = τ s + K := by
    intro s
    have : s + K = σ (τ s + K) := by rw [hσK, hτσ]
    rw [this, hστ]
  unfold psi
  have e1 : j + K - M = (j - M) + K := by ring
  have e2 : j + K + M = (j + M) + K := by ring
  rw [e1, e2, ← Finset.map_add_right_Ico, Finset.sum_map, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro s _
  simp only [addRightEmbedding_apply]
  unfold tInd
  rw [hg, hσK, hτK]
  have a1 : (s + K < σ j + K) ↔ s < σ j := by omega
  have a2 : (τ s + K < j + K) ↔ τ s < j := by omega
  simp only [a1, a2]
  ring

lemma psi_succ {M : ℕ} {σ τ : ℤ → ℤ} (hM : ∀ j, |σ j - j| ≤ M)
    (hτ : ∀ s, σ (τ s) = s) (hστ : ∀ j, τ (σ j) = j) {κ : ℚ} {g Q : ℤ → ℚ}
    (hQ : ∀ s, Q (s + 1) - Q s = κ * g s) (j : ℤ) :
    κ * (psi M σ τ g (j + 1) - psi M σ τ g j) =
      Q (σ (j + 1)) - Q (σ j) - κ * g (σ j) := by
  have hb1 := hM j
  have hb2 := hM (j + 1)
  rw [abs_le] at hb1 hb2
  rw [← psi_window hM hτ g (j + 1) (j - M) (j + M + 1) (by omega) (by omega),
    ← psi_window hM hτ g j (j - M) (j + M + 1) (by omega) (by omega),
    ← Finset.sum_sub_distrib, Finset.mul_sum]
  have key : ∀ s ∈ Finset.Ico (j - (M : ℤ)) (j + M + 1),
      κ * (g s * tInd σ τ (j + 1) s - g s * tInd σ τ j s) =
        (Q (s + 1) - Q s) * (if s < σ (j + 1) then 1 else 0) -
          (Q (s + 1) - Q s) * (if s < σ j then 1 else 0) -
          (Q (s + 1) - Q s) * (if s = σ j then 1 else 0) := by
    intro s _
    have h3 : (if τ s < j + 1 then (1 : ℚ) else 0) - (if τ s < j then 1 else 0) =
        if s = σ j then 1 else 0 := by
      by_cases h : s = σ j
      · subst h
        rw [hστ]
        simp
      · have h4 : τ s ≠ j := fun h' => h (by rw [← h', hτ])
        by_cases h2 : τ s < j
        · have h5 : τ s < j + 1 := by omega
          simp [h, h2, h5]
        · have h5 : ¬ τ s < j + 1 := by omega
          simp [h, h2, h5]
    have hd : tInd σ τ (j + 1) s - tInd σ τ j s =
        ((if s < σ (j + 1) then (1 : ℚ) else 0) - (if s < σ j then 1 else 0)) -
          (if s = σ j then 1 else 0) := by
      rw [← h3]
      unfold tInd
      ring
    rw [show κ * (g s * tInd σ τ (j + 1) s - g s * tInd σ τ j s) =
        (κ * g s) * (tInd σ τ (j + 1) s - tInd σ τ j s) by ring, hd, ← hQ s]
    ring
  rw [Finset.sum_congr rfl key, Finset.sum_sub_distrib, Finset.sum_sub_distrib,
    sum_Ico_tele_ind Q _ _ _ (by omega) (by omega),
    sum_Ico_tele_ind Q _ _ _ (by omega) (by omega)]
  have hmem : σ j ∈ Finset.Ico (j - (M : ℤ)) (j + M + 1) := by
    rw [Finset.mem_Ico]; omega
  have : ∑ s ∈ Finset.Ico (j - (M : ℤ)) (j + M + 1),
      (Q (s + 1) - Q s) * (if s = σ j then 1 else 0) = Q (σ j + 1) - Q (σ j) := by
    simp only [mul_ite, mul_one, mul_zero]
    rw [Finset.sum_ite_eq' _ _ _, ite_eq_left_iff.mpr (fun h => absurd hmem h)]
  rw [this, hQ]
  ring

lemma psi_mem {M : ℕ} {σ τ : ℤ → ℤ} {g : ℤ → ℚ} (S : Subring ℚ)
    (hS : ∀ s, g s ∈ S)
    (j : ℤ) : psi M σ τ g j ∈ S := by
  unfold psi
  refine Subring.sum_mem _ (fun s _ => ?_)
  unfold tInd
  split_ifs <;> simp [hS s]

/-- the finite-correction identity: the combined target minus source
past sum is a finite sum of the target weights -/
lemma core (hK : 0 < K) {ρ κ : ℚ} (hρ : ρ ≠ 1) {σ τ : ℤ → ℤ}
    (hστ : ∀ j, τ (σ j) = j) (hτσ : ∀ s, σ (τ s) = s)
    (hσK : ∀ j, σ (j + K) = σ j + K) {g Q R : ℤ → ℚ}
    (hg : ∀ s, g (s + K) = ρ * g s) (hQ : ∀ s, Q (s + 1) - Q s = κ * g s)
    (hR : ∀ j, R (j + 1) - R j = κ * g (σ j))
    (hQK : ∀ s, Q (s + K) = ρ * Q s) (hRK : ∀ j, R (j + K) = ρ * R j)
    (S : Subring ℚ) (hS : ∀ s, g s ∈ S) (j : ℤ) :
    ∃ Ψ ∈ S, Q (σ j) - R j = κ * Ψ := by
  obtain ⟨M, hM⟩ := exists_bound hK σ hσK
  set C : ℤ → ℚ := fun j => (Q (σ j) - R j) - κ * psi M σ τ g j with hC
  have hC1 : ∀ j, C (j + 1) = C j := by
    intro j
    have := psi_succ hM hτσ hστ hQ j
    have h2 := hR j
    simp only [hC]
    linarith
  have hCK : ∀ j, C (j + K) = ρ * C j := by
    intro j
    simp only [hC]
    rw [psi_shift hσK hστ hτσ hg, hσK, hQK, hRK]
    ring
  have hconst : ∀ j, C j = C 0 := by
    intro j
    induction j using Int.induction_on with
    | zero => rfl
    | succ n ih => rw [hC1, ih]
    | pred n ih =>
      have := hC1 (-(n : ℤ) - 1)
      rw [show -(n : ℤ) - 1 + 1 = -n by ring] at this
      rw [← this]; exact ih
  have hC0 : C 0 = 0 := by
    have h1 := hCK 0
    rw [zero_add, hconst K, hconst 0] at h1
    have : (1 - ρ) * C 0 = 0 := by linarith
    rcases mul_eq_zero.mp this with h | h
    · exact absurd (by linarith) hρ
    · exact h
  refine ⟨psi M σ τ g j, psi_mem S hS j, ?_⟩
  have := hconst j
  rw [hC0] at this
  simp only [hC] at this
  linarith

end Core

section PartA

variable {K : ℕ}

/-- `f_i = 2^S(i) / m^i` (and `g_s = 2^H(s) / m^s` for the target word). -/
def scal (m : ℤ) (K : ℕ) (u : ℤ → ℕ) (i : ℤ) : ℚ :=
  (2 : ℚ) ^ (prefixSum K u i) * (m : ℚ) ^ (-i)

lemma scal_succ {m : ℤ} (hm : (m : ℚ) ≠ 0) (hK : 0 < K) {u : ℤ → ℕ}
    (hu : ∀ j, u (j + K) = u j) {b : ℤ} {z : ℤ → ℚ}
    (hz : ∀ j, (m : ℚ) * z j + b = 2 ^ (u j) * z (j + 1)) (i : ℤ) :
    scal m K u (i + 1) * z (i + 1) - scal m K u i * z i = (b / m) * scal m K u i := by
  unfold scal
  rw [prefixSum_succ hK u hu, zpow_add₀ (by norm_num : (2 : ℚ) ≠ 0),
    show -(i + 1) = -i + -1 by ring, zpow_add₀ hm, zpow_neg_one, zpow_natCast]
  have := hz i
  field_simp
  linarith

lemma scal_add_K {m : ℤ} (hm : (m : ℚ) ≠ 0) (hK : 0 < K) {u : ℤ → ℕ} {A : ℕ}
    (hA : ∑ i ∈ Finset.range K, u (i : ℤ) = A) (i : ℤ) :
    scal m K u (i + K) = (2 ^ A * ((m : ℚ) ^ K)⁻¹) * scal m K u i := by
  unfold scal
  have h1 : ∑ i ∈ Finset.range K, (u (i : ℤ) : ℤ) = (A : ℤ) := by
    exact_mod_cast hA
  rw [prefixSum_add_K hK u, h1, zpow_add₀ (by norm_num : (2 : ℚ) ≠ 0),
    show -(i + (K : ℤ)) = -i + -(K : ℤ) by ring, zpow_add₀ hm]
  simp only [zpow_neg, zpow_natCast]
  ring

lemma sigma_bijective (hK : 0 < K) {c : ℤ → ℤ} (hc : ∀ j, c (j + K) = c j)
    (hbij : bijMod K c) : Function.Bijective (fun j : ℤ => j - c j) := by
  have hK' : (0 : ℤ) < K := by exact_mod_cast hK
  constructor
  · intro j j' h
    have h1 : ((j - c j : ℤ) : ZMod K) = ((j' - c j' : ℤ) : ZMod K) := by
      simp only at h; rw [h]
    have h2 := hbij.1 j j' h1
    rw [ZMod.intCast_eq_intCast_iff_dvd_sub] at h2
    obtain ⟨n, hn⟩ := h2
    have h3 : j' = j + n * K := by linarith
    have h4 := periodic_add_mul hc j n
    rw [← h3] at h4
    simp only at h
    have : n * (K : ℤ) = 0 := by linarith
    have hn0 : n = 0 := by
      rcases mul_eq_zero.mp this with h | h
      · exact h
      · omega
    rw [h3, hn0]; simp
  · intro s
    obtain ⟨j, hj⟩ := hbij.2 (s : ZMod K)
    rw [ZMod.intCast_eq_intCast_iff_dvd_sub] at hj
    obtain ⟨n, hn⟩ := hj
    refine ⟨j + n * K, ?_⟩
    simp only
    rw [periodic_add_mul hc j n]
    linarith

/-- the subring `Z[1/(2m)]` of `ℚ` -/
abbrev lam (m : ℤ) : Subring ℚ :=
  (Algebra.adjoin ℤ {((2 * (m : ℚ))⁻¹)}).toSubring

lemma lam_inv_two {m : ℤ} (hm : (m : ℚ) ≠ 0) : (2 : ℚ)⁻¹ ∈ lam m := by
  have h1 : ((2 * (m : ℚ))⁻¹) ∈ lam m := Algebra.subset_adjoin (Set.mem_singleton _)
  have h2 : (m : ℚ) ∈ lam m := intCast_mem (lam m) m
  have := (lam m).mul_mem h2 h1
  rwa [show (m : ℚ) * (2 * (m : ℚ))⁻¹ = 2⁻¹ by field_simp] at this

lemma lam_inv_m {m : ℤ} : (m : ℚ)⁻¹ ∈ lam m := by
  have h1 : ((2 * (m : ℚ))⁻¹) ∈ lam m := Algebra.subset_adjoin (Set.mem_singleton _)
  have h2 : (2 : ℚ) ∈ lam m := (natCast_mem (lam m) 2 : (((2 : ℕ) : ℚ)) ∈ lam m)
  have := (lam m).mul_mem h2 h1
  by_cases hm : (m : ℚ) = 0
  · simp [hm]
  · rwa [show (2 : ℚ) * (2 * (m : ℚ))⁻¹ = (m : ℚ)⁻¹ by field_simp] at this

lemma lam_zpow {S : Subring ℚ} {a : ℚ} (ha : a ∈ S) (ha' : a⁻¹ ∈ S) (e : ℤ) :
    a ^ e ∈ S := by
  cases e with
  | ofNat n => rw [Int.ofNat_eq_natCast, zpow_natCast]; exact S.pow_mem ha n
  | negSucc n => rw [zpow_negSucc, ← inv_pow]; exact S.pow_mem ha' _

lemma lam_two_zpow {m : ℤ} (hm : (m : ℚ) ≠ 0) (e : ℤ) : (2 : ℚ) ^ e ∈ lam m :=
  lam_zpow ((natCast_mem (lam m) 2 : (((2 : ℕ) : ℚ)) ∈ lam m)) (lam_inv_two hm) e

lemma lam_m_zpow {m : ℤ} (e : ℤ) : (m : ℚ) ^ e ∈ lam m :=
  lam_zpow (intCast_mem (lam m) m) lam_inv_m e

lemma scal_mem {m : ℤ} (hm : (m : ℚ) ≠ 0) (u : ℤ → ℕ) (i : ℤ) :
    scal m K u i ∈ lam m :=
  (lam m).mul_mem (lam_two_zpow hm _) (lam_m_zpow _)

lemma scal_inv_mem {m : ℤ} (hm : (m : ℚ) ≠ 0) (u : ℤ → ℕ) (i : ℤ) :
    (scal m K u i)⁻¹ ∈ lam m := by
  unfold scal
  rw [mul_inv, ← zpow_neg, ← zpow_neg]
  exact (lam m).mul_mem (lam_two_zpow hm _) (lam_m_zpow _)

lemma term_eq {m : ℤ} (hm : (m : ℚ) ≠ 0) (w : ℤ → ℕ) (β : ℕ → ℚ) (j : ℤ)
    (t : ℕ) :
    β t * (m : ℚ) ^ (-(t : ℤ)) * scal m K w (j - t) =
      β t * (2 : ℚ) ^ (prefixSum K w (j - t)) * (m : ℚ) ^ (-j) := by
  unfold scal
  have h1 : (m : ℚ) ^ (-(j - (t : ℤ))) = (m : ℚ) ^ (t : ℤ) * (m : ℚ) ^ (-j) := by
    rw [← zpow_add₀ hm]; congr 1; ring
  rw [h1]
  have h2 : (m : ℚ) ^ (-(t : ℤ)) * (m : ℚ) ^ (t : ℤ) = 1 := by
    rw [← zpow_add₀ hm]; simp
  linear_combination (β t * (2 : ℚ) ^ (prefixSum K w (j - t)) * (m : ℚ) ^ (-j)) * h2

lemma conv_scal {m : ℤ} (hm : (m : ℚ) ≠ 0) (w : ℤ → ℕ) (β : ℕ → ℚ) (j : ℤ) :
    ∑ t ∈ Finset.range K, β t * (m : ℚ) ^ (-(t : ℤ)) * scal m K w (j - t) =
      (m : ℚ) ^ (-j) * convSum K w β j := by
  unfold convSum
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun t _ => ?_)
  rw [term_eq hm]
  ring

lemma part_A {m b : ℤ} {A : ℕ} {w v : ℤ → ℕ} {x y : ℤ → ℚ} {β : ℕ → ℚ}
    {c : ℤ → ℤ} (hm : (m : ℚ) ≠ 0) (hK : 0 < K)
    (hw : ∀ j, w (j + K) = w j) (hv : ∀ j, v (j + K) = v j)
    (hwA : ∑ i ∈ Finset.range K, w (i : ℤ) = A)
    (hvA : ∑ i ∈ Finset.range K, v (i : ℤ) = A) (hD : (2 : ℤ) ^ A - m ^ K ≠ 0)
    (hx : ∀ j, x (j + K) = x j) (hy : ∀ j, y (j + K) = y j)
    (hxl : ∀ j, (m : ℚ) * x j + b = 2 ^ (w j) * x (j + 1))
    (hyl : ∀ j, (m : ℚ) * y j + b = 2 ^ (v j) * y (j + 1))
    (hc : ∀ j, c (j + K) = c j) (hbij : bijMod K c)
    (hZ : ∀ j, convSum K w β j =
      (m : ℚ) ^ (c j) * (2 : ℚ) ^ (prefixSum K v (j - c j))) (j : ℤ) :
    ∃ E ∈ Algebra.adjoin ℤ {((2 * (m : ℚ))⁻¹)},
      y (j - c j) =
        ∑ t ∈ Finset.range K, weight K w β j t * x (j - (t : ℤ)) + b * E := by
  obtain ⟨hinj, hsurj⟩ := sigma_bijective hK hc hbij
  set σ : ℤ → ℤ := fun j => j - c j with hσdef
  set τ : ℤ → ℤ := Function.surjInv hsurj with hτdef
  have hστ : ∀ j, τ (σ j) = j := Function.leftInverse_surjInv ⟨hinj, hsurj⟩
  have hτσ : ∀ s, σ (τ s) = s := Function.rightInverse_surjInv hsurj
  have hσK : ∀ j, σ (j + K) = σ j + K := by
    intro j; simp only [hσdef, hc]; ring
  set ρ : ℚ := 2 ^ A * ((m : ℚ) ^ K)⁻¹ with hρdef
  have hρ : ρ ≠ 1 := by
    intro h
    apply hD
    have h1 : ((2 : ℚ) ^ A) = (m : ℚ) ^ K := by
      rw [hρdef] at h
      field_simp at h
      exact h
    have h2 : (((2 : ℤ) ^ A - m ^ K : ℤ) : ℚ) = 0 := by push_cast; rw [h1]; ring
    exact_mod_cast h2
  have hg : ∀ s, scal m K v (s + K) = ρ * scal m K v s := fun s => scal_add_K hm hK hvA s
  have huj : ∀ j, ∑ t ∈ Finset.range K, β t * (m : ℚ) ^ (-(t : ℤ)) * scal m K w (j - t) =
      scal m K v (σ j) := by
    intro j
    rw [conv_scal hm, hZ j]
    unfold scal
    simp only [hσdef]
    rw [show -(j - c j) = -j + c j by ring, zpow_add₀ hm]
    ring
  set P : ℤ → ℚ := fun i => scal m K w i * x i with hP
  set Q : ℤ → ℚ := fun i => scal m K v i * y i with hQdef
  set R : ℤ → ℚ := fun j =>
    ∑ t ∈ Finset.range K, β t * (m : ℚ) ^ (-(t : ℤ)) * P (j - t) with hR
  have hQ : ∀ s, Q (s + 1) - Q s = ((b : ℚ) / m) * scal m K v s :=
    fun s => scal_succ hm hK hv hyl s
  have hRs : ∀ j, R (j + 1) - R j = ((b : ℚ) / m) * scal m K v (σ j) := by
    intro j
    rw [← huj j, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun t _ => ?_)
    have := scal_succ hm hK hw hxl (j - t)
    rw [show j + 1 - (t : ℤ) = (j - t) + 1 by ring]
    simp only [hP]
    linear_combination (β t * (m : ℚ) ^ (-(t : ℤ))) * this
  have hQK : ∀ s, Q (s + K) = ρ * Q s := by
    intro s
    simp only [hQdef]
    rw [hg, hy]; ring
  have hRK : ∀ j, R (j + K) = ρ * R j := by
    intro j
    simp only [hR, hP]
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun t _ => ?_)
    rw [show j + K - (t : ℤ) = (j - t) + K by ring, scal_add_K hm hK hwA, hx]
    ring
  obtain ⟨Ψ, hΨ, hkey⟩ := core hK hρ hστ hτσ hσK hg hQ hRs hQK hRK (lam m)
    (fun s => scal_mem hm v s) j
  have hg0 : scal m K v (σ j) ≠ 0 := by
    unfold scal
    exact mul_ne_zero (zpow_ne_zero _ (by norm_num)) (zpow_ne_zero _ hm)
  have hZg : convSum K w β j = (m : ℚ) ^ j * scal m K v (σ j) := by
    rw [hZ j]
    unfold scal
    simp only [hσdef]
    rw [show -(j - c j) = -j + c j by ring, zpow_add₀ hm]
    have : (m : ℚ) ^ j * (m : ℚ) ^ (-j) = 1 := by
      rw [← zpow_add₀ hm]; simp
    linear_combination ((m : ℚ) ^ c j * (2 : ℚ) ^ (prefixSum K v (j - c j))) * (-this)
  have hmj : (m : ℚ) ^ j ≠ 0 := zpow_ne_zero _ hm
  have hRj : R j = (m : ℚ) ^ (-j) *
      ∑ t ∈ Finset.range K, β t * (2 : ℚ) ^ (prefixSum K w (j - t)) * x (j - t) := by
    simp only [hR, hP]
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun t _ => ?_)
    have := term_eq (K := K) hm w β j t
    linear_combination (x (j - t)) * this
  have hmm : (m : ℚ) ^ j * (m : ℚ) ^ (-j) = 1 := by
    rw [← zpow_add₀ hm]; simp
  have hsum : ∑ t ∈ Finset.range K, weight K w β j t * x (j - (t : ℤ)) =
      R j / scal m K v (σ j) := by
    have h1 : ∑ t ∈ Finset.range K, weight K w β j t * x (j - (t : ℤ)) =
        (∑ t ∈ Finset.range K, β t * (2 : ℚ) ^ (prefixSum K w (j - t)) * x (j - t)) /
          convSum K w β j := by
      rw [Finset.sum_div]
      refine Finset.sum_congr rfl (fun t _ => ?_)
      unfold weight
      ring
    rw [h1, hZg, hRj, zpow_neg]
    field_simp
  refine ⟨Ψ * (m : ℚ)⁻¹ * (scal m K v (σ j))⁻¹,
    (lam m).mul_mem ((lam m).mul_mem hΨ lam_inv_m) (scal_inv_mem hm v _), ?_⟩
  rw [hsum]
  have hy0 : y (σ j) = Q (σ j) / scal m K v (σ j) := by
    simp only [hQdef]; field_simp
  have hQj : Q (σ j) = R j + (b : ℚ) / m * Ψ := by linarith
  show y (σ j) = _
  rw [hy0, hQj]
  field_simp

end PartA

section PartB

variable {K : ℕ}

lemma state_comm (m b : ℤ) (w v : ℤ → ℕ) (k : ℤ) (α γ : ℚ) (i : ℕ) (z : ℚ) :
    affineMap m b (v (k + (i : ℤ))) (stateMap m b w v k α γ i z) =
      stateMap m b w v k α γ (i + 1) (affineMap m b (w (i : ℤ)) z) := by
  unfold stateMap affineMap
  simp only [stateSeq]
  generalize (stateSeq m b w v k α γ i).1 = a
  generalize (stateSeq m b w v k α γ i).2 = g
  rw [zpow_sub₀ (by norm_num : (2 : ℚ) ≠ 0), zpow_natCast, zpow_natCast]
  field_simp
  ring

lemma state_apply (m b : ℤ) (w v : ℤ → ℕ) (x y : ℤ → ℚ) (k : ℤ) (α γ : ℚ)
    (hxl : ∀ j, (m : ℚ) * x j + b = 2 ^ (w j) * x (j + 1))
    (hyl : ∀ j, (m : ℚ) * y j + b = 2 ^ (v j) * y (j + 1))
    (h0 : α * x 0 + γ = y k) (i : ℕ) :
    stateMap m b w v k α γ i (x (i : ℤ)) = y (k + (i : ℤ)) := by
  induction i with
  | zero => simpa [stateMap, stateSeq] using h0
  | succ n ih =>
    have h1 : x ((n + 1 : ℕ) : ℤ) = affineMap m b (w (n : ℤ)) (x (n : ℤ)) := by
      unfold affineMap
      push_cast
      have := hxl (n : ℤ)
      field_simp
      linarith
    have h2 : y (k + ((n + 1 : ℕ) : ℤ)) =
        affineMap m b (v (k + (n : ℤ))) (y (k + (n : ℤ))) := by
      unfold affineMap
      push_cast
      have := hyl (k + (n : ℤ))
      rw [← add_assoc]
      field_simp
      linarith
    rw [h1, h2, ← ih, ← state_comm]

lemma state_slope (m b : ℤ) (w v : ℤ → ℕ) (k : ℤ) (α γ : ℚ) (i : ℕ) :
    (stateSeq m b w v k α γ i).1 =
      α * (2 : ℚ) ^
        (∑ n ∈ Finset.range i, ((w (n : ℤ) : ℤ) - (v (k + (n : ℤ)) : ℤ))) := by
  induction i with
  | zero => simp [stateSeq]
  | succ n ih =>
    simp only [stateSeq]
    rw [ih, Finset.sum_range_succ, zpow_add₀ (by norm_num : (2 : ℚ) ≠ 0)]
    ring

lemma state_closed_zero (hK : 0 < K) {m b : ℤ} {A : ℕ} {w v : ℤ → ℕ} {x y : ℤ → ℚ}
    {k : ℤ} {α γ : ℚ} (hv : ∀ j, v (j + K) = v j)
    (hwA : ∑ i ∈ Finset.range K, w (i : ℤ) = A)
    (hvA : ∑ i ∈ Finset.range K, v (i : ℤ) = A)
    (hx : ∀ j, x (j + K) = x j) (hy : ∀ j, y (j + K) = y j)
    (hxl : ∀ j, (m : ℚ) * x j + b = 2 ^ (w j) * x (j + 1))
    (hyl : ∀ j, (m : ℚ) * y j + b = 2 ^ (v j) * y (j + 1))
    (h0 : α * x 0 + γ = y k) :
    stateSeq m b w v k α γ K = stateSeq m b w v k α γ 0 := by
  have hslope : (stateSeq m b w v k α γ K).1 = α := by
    rw [state_slope]
    have : ∑ n ∈ Finset.range K, ((w (n : ℤ) : ℤ) - (v (k + (n : ℤ)) : ℤ)) = 0 := by
      rw [Finset.sum_sub_distrib, sum_rotate hK v hv k]
      have h1 : ∑ i ∈ Finset.range K, (w (i : ℤ) : ℤ) = (A : ℤ) := by exact_mod_cast hwA
      have h2 : ∑ i ∈ Finset.range K, (v (i : ℤ) : ℤ) = (A : ℤ) := by exact_mod_cast hvA
      rw [h1, h2]; ring
    rw [this]; simp
  have happ := state_apply m b w v x y k α γ hxl hyl h0 K
  have e1 : x ((K : ℕ) : ℤ) = x 0 := by simpa using hx 0
  have e2 : y (k + ((K : ℕ) : ℤ)) = y k := hy k
  rw [e1, e2] at happ
  unfold stateMap at happ
  rw [hslope] at happ
  apply Prod.ext
  · simpa [stateSeq] using hslope
  · simp only [stateSeq]
    linarith

lemma state_closed (hK : 0 < K) {m b : ℤ} {A : ℕ} {w v : ℤ → ℕ} {x y : ℤ → ℚ}
    {k : ℤ} {α γ : ℚ} (hw : ∀ j, w (j + K) = w j) (hv : ∀ j, v (j + K) = v j)
    (hwA : ∑ i ∈ Finset.range K, w (i : ℤ) = A)
    (hvA : ∑ i ∈ Finset.range K, v (i : ℤ) = A)
    (hx : ∀ j, x (j + K) = x j) (hy : ∀ j, y (j + K) = y j)
    (hxl : ∀ j, (m : ℚ) * x j + b = 2 ^ (w j) * x (j + 1))
    (hyl : ∀ j, (m : ℚ) * y j + b = 2 ^ (v j) * y (j + 1))
    (h0 : α * x 0 + γ = y k) (i : ℕ) :
    stateSeq m b w v k α γ (i + K) = stateSeq m b w v k α γ i := by
  induction i with
  | zero => simpa using state_closed_zero hK hv hwA hvA hx hy hxl hyl h0
  | succ n ih =>
    have e : n + 1 + K = (n + K) + 1 := by ring
    rw [e]
    simp only [stateSeq]
    rw [ih]
    have e1 : w (((n + K : ℕ)) : ℤ) = w (n : ℤ) := by
      push_cast; exact hw n
    have e2 : v (k + ((n + K : ℕ) : ℤ)) = v (k + (n : ℤ)) := by
      push_cast; rw [← add_assoc]; exact hv _
    rw [e1, e2]

end PartB

section PartC

variable {K : ℕ}

/-- `r` lies in the localization of `ℤ` away from the primes of `D`:
its reduced denominator is coprime to `D`. -/
def RD (D : ℕ) (r : ℚ) : Prop :=
  ∃ (n : ℤ) (u : ℕ), 0 < u ∧ Nat.Coprime u D ∧ r = n / u

lemma RD.add {D : ℕ} {r s : ℚ} (hr : RD D r) (hs : RD D s) : RD D (r + s) := by
  obtain ⟨n, u, hu, hcu, rfl⟩ := hr
  obtain ⟨n', u', hu', hcu', rfl⟩ := hs
  refine ⟨n * u' + n' * u, u * u', Nat.mul_pos hu hu', Nat.Coprime.mul_left hcu hcu', ?_⟩
  have h1 : (u : ℚ) ≠ 0 := by exact_mod_cast hu.ne'
  have h2 : (u' : ℚ) ≠ 0 := by exact_mod_cast hu'.ne'
  push_cast
  field_simp

lemma RD.mul {D : ℕ} {r s : ℚ} (hr : RD D r) (hs : RD D s) : RD D (r * s) := by
  obtain ⟨n, u, hu, hcu, rfl⟩ := hr
  obtain ⟨n', u', hu', hcu', rfl⟩ := hs
  refine ⟨n * n', u * u', Nat.mul_pos hu hu', Nat.Coprime.mul_left hcu hcu', ?_⟩
  push_cast
  rw [div_mul_div_comm]

lemma RD.intCast (D : ℕ) (n : ℤ) : RD D (n : ℚ) :=
  ⟨n, 1, one_pos, Nat.coprime_one_left _, by simp⟩

lemma RD.sub {D : ℕ} {r s : ℚ} (hr : RD D r) (hs : RD D s) : RD D (r - s) := by
  have : r - s = r + (-1 : ℤ) * s := by push_cast; ring
  rw [this]
  exact hr.add ((RD.intCast D (-1)).mul hs)

lemma RD.two_zpow {D : ℕ} (hD : Nat.Coprime 2 D) (e : ℤ) : RD D ((2 : ℚ) ^ e) := by
  cases e with
  | ofNat k =>
    refine ⟨2 ^ k, 1, one_pos, Nat.coprime_one_left _, ?_⟩
    simp
  | negSucc k =>
    refine ⟨1, 2 ^ (k + 1), by positivity, Nat.Coprime.pow_left _ hD, ?_⟩
    rw [zpow_negSucc]
    simp

lemma RD.den_coprime {D : ℕ} {r : ℚ} (h : RD D r) : Nat.Coprime r.den D := by
  obtain ⟨n, u, hu, hcu, rfl⟩ := h
  have h1 := Rat.den_dvd n u
  have h2 : ((n : ℚ) / (u : ℚ)) = Rat.divInt n u := by
    rw [Rat.divInt_eq_div]; push_cast; rfl
  rw [h2]
  have h3 : (Rat.divInt n (u : ℤ)).den ∣ u := by exact_mod_cast h1
  exact Nat.Coprime.coprime_dvd_left h3 hcu

lemma RD.of_den {D : ℕ} {r : ℚ} (h : Nat.Coprime r.den D) : RD D r :=
  ⟨r.num, r.den, r.den_pos, h, (Rat.num_div_den r).symm⟩

lemma state_RD {D : ℕ} (hD : Nat.Coprime 2 D) (m b : ℤ) (w v : ℤ → ℕ) (k : ℤ)
    {α γ : ℚ}
    (hα : RD D α) (hγ : RD D γ) (i : ℕ) :
    RD D (stateSeq m b w v k α γ i).1 ∧ RD D (stateSeq m b w v k α γ i).2 := by
  induction i with
  | zero => exact ⟨hα, hγ⟩
  | succ n ih =>
    obtain ⟨h1, h2⟩ := ih
    simp only [stateSeq]
    refine ⟨h1.mul (RD.two_zpow hD _), ?_⟩
    rw [div_eq_mul_inv, ← zpow_natCast, ← zpow_neg]
    refine RD.mul ?_ (RD.two_zpow hD _)
    exact (((RD.intCast D m).mul h2).add ((RD.intCast D b).mul
      ((RD.intCast D 1).sub h1 |> fun h => by simpa using h)))

lemma phase_aux {m b : ℤ} {u : ℤ → ℕ} {z : ℤ → ℚ}
    (hzl : ∀ j, (m : ℚ) * z j + b = 2 ^ (u j) * z (j + 1)) (j : ℤ) (n : ℕ) :
    ∃ N : ℤ, z (j + n) * (2 : ℚ) ^ (∑ i ∈ Finset.range n, u (j + i)) =
      (m : ℚ) ^ n * z j + b * N := by
  induction n with
  | zero => exact ⟨0, by simp⟩
  | succ n ih =>
    obtain ⟨N, hN⟩ := ih
    refine ⟨m * N + 2 ^ (∑ i ∈ Finset.range n, u (j + i)), ?_⟩
    have h := hzl (j + n)
    rw [show j + ((n + 1 : ℕ) : ℤ) = (j + n) + 1 by push_cast; ring,
      Finset.sum_range_succ, pow_add, pow_succ]
    push_cast
    linear_combination (2 : ℚ) ^ (∑ i ∈ Finset.range n, u (j + i)) * (-h) + (m : ℚ) * hN

lemma phase_den_dvd (hK : 0 < K) {m b : ℤ} {A : ℕ} {u : ℤ → ℕ} {z : ℤ → ℚ}
    (hu : ∀ j, u (j + K) = u j) (huA : ∑ i ∈ Finset.range K, u (i : ℤ) = A)
    (hz : ∀ j, z (j + K) = z j)
    (hzl : ∀ j, (m : ℚ) * z j + b = 2 ^ (u j) * z (j + 1))
    (hD : (2 : ℤ) ^ A - m ^ K ≠ 0) (j : ℤ) :
    (z j).den ∣ ((2 : ℤ) ^ A - m ^ K).natAbs := by
  obtain ⟨N, hN⟩ := phase_aux hzl j K
  have hsum : ∑ i ∈ Finset.range K, u (j + i) = A := by
    have h1 := sum_rotate hK u hu j
    have h2 : ∑ i ∈ Finset.range K, (u (i : ℤ) : ℤ) = (A : ℤ) := by exact_mod_cast huA
    rw [h2] at h1
    exact_mod_cast h1
  rw [hsum, hz j] at hN
  have hDq : (((2 : ℤ) ^ A - m ^ K : ℤ) : ℚ) ≠ 0 := by exact_mod_cast hD
  have hzj : z j = (((b * N : ℤ) : ℚ)) / (((2 : ℤ) ^ A - m ^ K : ℤ) : ℚ) := by
    rw [eq_div_iff hDq]
    push_cast
    linear_combination hN
  have h3 : z j = Rat.divInt (b * N) ((2 : ℤ) ^ A - m ^ K) := by
    rw [Rat.divInt_eq_div]; exact hzj
  have := Rat.den_dvd (b * N) ((2 : ℤ) ^ A - m ^ K)
  rw [← h3, Int.natCast_dvd] at this
  exact this

lemma den_dvd_conductor (hK : 0 < K) {x : ℤ → ℚ} (hx : ∀ j, x (j + K) = x j) (j : ℤ) :
    (x j).den ∣ conductor K x := by
  have hK' : (0 : ℤ) < K := by exact_mod_cast hK
  have h1 := periodic_add_mul hx (j % (K : ℤ)) (j / K)
  have h2 : j % (K : ℤ) + j / K * K = j := by
    have := Int.mul_ediv_add_emod j K
    linarith
  rw [h2] at h1
  rw [h1]
  have hr0 : 0 ≤ j % (K : ℤ) := Int.emod_nonneg _ hK'.ne'
  have hr1 : j % (K : ℤ) < K := Int.emod_lt_of_pos _ hK'
  have hmem : (j % (K : ℤ)).toNat ∈ Finset.range K := by
    rw [Finset.mem_range]; omega
  have := Finset.dvd_lcm (f := fun j : ℕ => (x (j : ℤ)).den) hmem
  unfold conductor
  simpa [Int.toNat_of_nonneg hr0] using this

lemma conductor_ne_zero (x : ℤ → ℚ) : conductor K x ≠ 0 := by
  unfold conductor
  intro h
  rw [Finset.lcm_eq_zero_iff] at h
  obtain ⟨j, _, hj⟩ := h
  exact (x (j : ℤ)).den_nz hj

lemma mul_den_dvd_int {q : ℕ} {r : ℚ} (h : r.den ∣ q) : ∃ z : ℤ, (q : ℚ) * r = z := by
  obtain ⟨d, hd⟩ := h
  refine ⟨d * r.num, ?_⟩
  have h3 := Rat.mul_den_eq_num r
  rw [hd]
  push_cast
  linear_combination (d : ℚ) * h3

lemma conductor_dvd (hK : 0 < K) {m b : ℤ} {w v : ℤ → ℕ} {x y : ℤ → ℚ} {k : ℤ}
    {α γ : ℚ} {D : ℕ} (hD2 : Nat.Coprime 2 D) (hDy : ∀ j, (y j).den ∣ D)
    (hα : RD D α) (hγ : RD D γ) (hx : ∀ j, x (j + K) = x j) (hy : ∀ j, y (j + K) = y j)
    (hxl : ∀ j, (m : ℚ) * x j + b = 2 ^ (w j) * x (j + 1))
    (hyl : ∀ j, (m : ℚ) * y j + b = 2 ^ (v j) * y (j + 1))
    (h0 : α * x 0 + γ = y k) : conductor K y ∣ conductor K x := by
  have hK' : (0 : ℤ) < K := by exact_mod_cast hK
  set q := conductor K x with hq
  have hq0 : q ≠ 0 := conductor_ne_zero x
  have hden : ∀ j : ℤ, (y j).den ∣ q := by
    intro j
    set i : ℕ := ((j - k) % (K : ℤ)).toNat with hi
    have hr0 : 0 ≤ (j - k) % (K : ℤ) := Int.emod_nonneg _ hK'.ne'
    have hj : j = (k + (i : ℤ)) + ((j - k) / K) * K := by
      have := Int.mul_ediv_add_emod (j - k) K
      rw [hi, Int.toNat_of_nonneg hr0]
      linarith
    have hyj : y j = y (k + (i : ℤ)) := by
      rw [hj]; exact periodic_add_mul hy _ _
    have hap := state_apply m b w v x y k α γ hxl hyl h0 i
    unfold stateMap at hap
    obtain ⟨z, hz⟩ := mul_den_dvd_int (den_dvd_conductor hK hx (i : ℤ))
    have hRDx : RD D ((q : ℚ) * x (i : ℤ)) := by rw [hz]; exact RD.intCast D z
    obtain ⟨hRa, hRg⟩ := state_RD hD2 m b w v k hα hγ i
    have hRq : RD D ((q : ℚ) * y (k + (i : ℤ))) := by
      rw [← hap]
      have h1 : (q : ℚ) * ((stateSeq m b w v k α γ i).1 * x (i : ℤ) +
          (stateSeq m b w v k α γ i).2) =
          (stateSeq m b w v k α γ i).1 * ((q : ℚ) * x (i : ℤ)) +
            ((q : ℤ) : ℚ) * (stateSeq m b w v k α γ i).2 := by
        push_cast; ring
      rw [h1]
      exact (hRa.mul hRDx).add ((RD.intCast D (q : ℤ)).mul hRg)
    rw [hyj]
    have h1 := RD.den_coprime hRq
    have h2 : ((q : ℚ) * y (k + (i : ℤ))).den ∣ (y (k + (i : ℤ))).den := by
      have := Rat.mul_den_dvd (q : ℚ) (y (k + (i : ℤ)))
      simpa using this
    have h4 : ((q : ℚ) * y (k + (i : ℤ))).den = 1 :=
      Nat.Coprime.eq_one_of_dvd h1 (h2.trans (hDy _))
    have h5 := Rat.coe_int_num_of_den_eq_one h4
    set zz := ((q : ℚ) * y (k + (i : ℤ))).num with hzz
    have hqq : (q : ℚ) ≠ 0 := by exact_mod_cast hq0
    have h6 : y (k + (i : ℤ)) = Rat.divInt zz (q : ℤ) := by
      rw [Rat.divInt_eq_div, h5]
      push_cast
      field_simp
    have := Rat.den_dvd zz (q : ℤ)
    rw [← h6] at this
    exact_mod_cast this
  unfold conductor
  exact Finset.lcm_dvd (fun j _ => hden (j : ℤ))

end PartC

theorem claim : statement := by
  intro m b K A w v x y β c hm3 hmodd hb0 hbodd hw1 hv1 hw hv hwA hvA hD hx hy hxl hyl
    hβ0 hβne hc hbij hZ
  have hK : 0 < K := by
    rcases Nat.eq_zero_or_pos K with h | h
    · subst h
      simp at hwA
      subst hwA
      simp at hD
    · exact h
  have hmq : (m : ℚ) ≠ 0 := by
    have : (3 : ℚ) ≤ m := by exact_mod_cast hm3
    linarith
  have hA1 : 1 ≤ A := by
    rw [← hwA]
    have := Finset.single_le_sum (f := fun i : ℕ => w (i : ℤ)) (fun _ _ => Nat.zero_le _)
      (Finset.mem_range.mpr hK)
    exact le_trans (hw1 0) (by simpa using this)
  have h0 : alphaInit m K w β * x 0 + gammaInit m K w β x y c = y (startIndex K c) := by
    unfold gammaInit; ring
  refine ⟨fun i => ⟨fun z => state_comm m b w v _ _ _ i z,
    state_apply m b w v x y _ _ _ hxl hyl h0 i,
    state_closed hK hw hv hwA hvA hx hy hxl hyl h0 i⟩,
    fun j => part_A hmq hK hw hv hwA hvA hD hx hy hxl hyl hc hbij hZ j, ?_⟩
  intro hα hγ
  have hDodd : Odd ((2 : ℤ) ^ A - m ^ K) := by
    have h1 : Even ((2 : ℤ) ^ A) := (Int.even_pow.mpr ⟨even_two, by omega⟩)
    have h2 : Odd (m ^ K) := hmodd.pow
    exact h1.sub_odd h2
  have hD2 : Nat.Coprime 2 ((2 : ℤ) ^ A - m ^ K).natAbs := by
    rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_two]
    obtain ⟨t, ht⟩ := hDodd
    omega
  have hdvd := conductor_dvd hK (m := m) (b := b) (w := w) (v := v) (x := x) (y := y)
    (k := startIndex K c) hD2 (fun j => phase_den_dvd hK hv hvA hy hyl hD j)
    (RD.of_den hα) (RD.of_den hγ) hx hy hxl hyl h0
  exact ⟨hdvd, fun h => Nat.dvd_one.mp (h ▸ hdvd)⟩

end Collatz.L2542
