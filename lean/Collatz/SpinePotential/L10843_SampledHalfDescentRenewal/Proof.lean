/-
Collatz/SpinePotential/L10843_SampledHalfDescentRenewal/Proof.lean --
proof of claim L10843.

Wiki claim: wiki/theory/spine_potential/L10843_sampled_half_descent_renewal
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Half descents: `gamma_cases` and `lt_gamma_iff` read `gamma` as the first
  index of a sampled half descent, so `A z` is the finite sum below it (or
  the whole sum when there is none).
* One renewal step: `SS_split` splits the sample sum of `m` at `gamma m`
  (`tau_add`, `lam_add`), and `chain_shift` shifts the chain of `m` onto the
  chain of `L m`; strong induction gives `SS_eq_tsum_cterm`, the sum over
  the chain of `lam^sigma * A`, with every terminal head kept.
* The identity `D = sum_z b(z) A(z)` (`D_eq`) reorders the nonnegative
  extended sums (`b_eq`, `tsum_band`).
* Band payments: along the chain `2^i z_i <= m` (`chain_le`) and
  `2^(j-i) z_j <= z_i` (`chain_halving`), and `lam t m * m <= T^t(m)`
  (`mul_lam_le`), which give `b_K(B_H) = 0` for `H > K`, `b_K(B_K) = V_K` and
  the bound for `H < K`; the seed mass `V_K = O(2^(-3K/4))` is `VV_le` of L10836.
* Summation: the band sums `b(B_H) = O(2^(-3H/4))` (`bB_le`), finiteness of
  the moments (`moment_ne_top`, geometric series) and of the first three paid
  sampled ages (`R_pow_le`, `lam_pay_le`).
-/
import Collatz.SpinePotential.L10843_SampledHalfDescentRenewal.Statement
import Collatz.SpinePotential.L10836_DiagonalSourceChargeIdentities.Proof

namespace Collatz.L10843

open Collatz.L10835
open scoped ENNReal

/-! ## The first sampled half descent -/

theorem gamma_le {z g : ℕ} (h : IsHalf z g) : gamma z ≤ g :=
  sInf_le ⟨g, h, rfl⟩

theorem gamma_lt_iff {z n : ℕ} : gamma z < (n : ℕ∞) ↔ ∃ g, IsHalf z g ∧ g < n := by
  unfold gamma
  rw [sInf_lt_iff]
  constructor
  · rintro ⟨a, ⟨g, hg, rfl⟩, hlt⟩
    exact ⟨g, hg, by exact_mod_cast hlt⟩
  · rintro ⟨g, hg, hlt⟩
    exact ⟨g, ⟨g, hg, rfl⟩, by exact_mod_cast hlt⟩

theorem gamma_cases (z : ℕ) : gamma z = ⊤ ∨ ∃ n : ℕ, gamma z = n ∧ IsHalf z n := by
  by_cases h : gamma z = ⊤
  · exact Or.inl h
  · right
    obtain ⟨n, hn⟩ := ENat.ne_top_iff_exists.mp h
    have h1 : gamma z < ((n + 1 : ℕ) : ℕ∞) := by
      rw [← hn]; exact_mod_cast Nat.lt_succ_self n
    obtain ⟨g, hg, hlt⟩ := gamma_lt_iff.mp h1
    have h2 := gamma_le hg
    rw [← hn] at h2
    have h3 : n ≤ g := by exact_mod_cast h2
    have : g = n := by omega
    subst this
    exact ⟨g, hn.symm, hg⟩

theorem lt_gamma_iff {z g : ℕ} :
    (g : ℕ∞) < gamma z ↔ ∀ h, 1 ≤ h → h ≤ g → ¬ 2 * R^[h] z ≤ z := by
  constructor
  · intro hlt h h1 hh hh2
    have h3 := gamma_le (z := z) ⟨h1, hh2⟩
    have h4 : (g : ℕ∞) < h := lt_of_lt_of_le hlt h3
    have h5 : g < h := by exact_mod_cast h4
    omega
  · intro H
    by_contra hn
    rw [not_lt] at hn
    have h1 : gamma z < ((g + 1 : ℕ) : ℕ∞) :=
      lt_of_le_of_lt hn (by exact_mod_cast Nat.lt_succ_self g)
    obtain ⟨h, ⟨h1, h2⟩, hlt⟩ := gamma_lt_iff.mp h1
    exact H h h1 (by omega) h2

/-! ## One renewal step -/

/-- The sample sum `sum_g lambda_tau_g(m)^sigma` of `m`. -/
noncomputable def SS (m : ℕ) : ℝ≥0∞ :=
  ∑' g : ℕ, ENNReal.ofReal (lam (tau m g) m ^ sigma)

theorem tau_add (m a b : ℕ) : tau m (a + b) = tau m a + tau (R^[a] m) b := by
  induction b with
  | zero => simp [tau]
  | succ b ih =>
    rw [← add_assoc, tau, ih, tau, ← Function.iterate_add_apply, add_comm b a]
    ring

theorem A_of_top {m : ℕ} (h : gamma m = ⊤) : A m = SS m := by
  unfold A SS
  refine tsum_congr fun g => ?_
  rw [h]; simp

theorem A_of_nat {m n : ℕ} (h : gamma m = n) :
    A m = ∑ g ∈ Finset.range n, ENNReal.ofReal (lam (tau m g) m ^ sigma) := by
  unfold A
  rw [tsum_eq_sum (s := Finset.range n)]
  · refine Finset.sum_congr rfl fun g hg => ?_
    have : (g : ℕ∞) < n := by exact_mod_cast Finset.mem_range.mp hg
    simp [h, this]
  · intro g hg
    have : ¬ (g : ℕ∞) < n := fun hh => hg (Finset.mem_range.mpr (by exact_mod_cast hh))
    simp [h, this]

theorem SS_split {m n : ℕ} (h : gamma m = n) :
    SS m = A m + ENNReal.ofReal (lam (tau m n) m ^ sigma) * SS (R^[n] m) := by
  have h1 : SS m = ∑ g ∈ Finset.range n, ENNReal.ofReal (lam (tau m g) m ^ sigma) +
      ∑' k : ℕ, ENNReal.ofReal (lam (tau m (k + n)) m ^ sigma) :=
    (Summable.sum_add_tsum_nat_add' (f := fun g => ENNReal.ofReal (lam (tau m g) m ^ sigma))
      (k := n) ENNReal.summable).symm
  rw [h1, A_of_nat h]
  congr 1
  unfold SS
  rw [← ENNReal.tsum_mul_left]
  refine tsum_congr fun k => ?_
  rw [add_comm k n, tau_add, Collatz.L10836.lam_add, ← R_iter, Real.mul_rpow
    (Collatz.L10836.lam_pos _ _).le (Collatz.L10836.lam_pos _ _).le,
    ENNReal.ofReal_mul (Real.rpow_nonneg (Collatz.L10836.lam_pos _ _).le _)]

/-! ## The chain -/

/-- Adding a time offset to a chain state. -/
def shift (c : ℕ) (p : ℕ × ℕ) : ℕ × ℕ :=
  (p.1, c + p.2)

theorem step_shift (z t c : ℕ) :
    step (z, c + t) = (step (z, t)).map (shift c) := by
  unfold step
  by_cases h : gamma z = ⊤
  · simp [h]
  · simp [h, shift, add_assoc]

theorem chain_top {m : ℕ} (h : gamma m = ⊤) (i : ℕ) : chain m (i + 1) = none := by
  induction i with
  | zero => simp [chain, step, h]
  | succ i ih => rw [chain, ih]; rfl

theorem chain_shift {m n : ℕ} (h : gamma m = n) (i : ℕ) :
    chain m (i + 1) = (chain (L m) i).map (shift (tau m n)) := by
  induction i with
  | zero =>
    simp [chain, step, h, L, shift]
  | succ i ih =>
    rw [chain, ih, chain]
    cases hc : chain (L m) i with
    | none => simp
    | some p =>
      obtain ⟨z, t⟩ := p
      have := step_shift z t (tau m n)
      simp only [Option.map_some, Option.bind_some]
      exact this

/-- The contribution of the index `i` of the chain of `m`. -/
noncomputable def cterm (m i : ℕ) : ℝ≥0∞ :=
  match chain m i with
  | some (z, t) => ENNReal.ofReal (lam t m ^ sigma) * A z
  | none => 0

theorem cterm_zero (m : ℕ) : cterm m 0 = A m := by
  simp [cterm, chain, Collatz.L10836.lam_zero]

theorem cterm_succ_top {m : ℕ} (h : gamma m = ⊤) (i : ℕ) : cterm m (i + 1) = 0 := by
  simp [cterm, chain_top h]

theorem cterm_succ {m n : ℕ} (h : gamma m = n) (i : ℕ) :
    cterm m (i + 1) = ENNReal.ofReal (lam (tau m n) m ^ sigma) * cterm (L m) i := by
  unfold cterm
  rw [chain_shift h i]
  cases hc : chain (L m) i with
  | none => simp
  | some p =>
    obtain ⟨z, t⟩ := p
    simp only [Option.map_some, shift]
    rw [Collatz.L10836.lam_add, Real.mul_rpow (Collatz.L10836.lam_pos _ _).le
      (Collatz.L10836.lam_pos _ _).le, ENNReal.ofReal_mul
      (Real.rpow_nonneg (Collatz.L10836.lam_pos _ _).le _), mul_assoc]
    have hL : collatzT^[tau m n] m = L m := by
      rw [← R_iter]; simp [L, h]
    rw [hL]

theorem L_facts {m n : ℕ} (hm : 1 ≤ m) (h : gamma m = n) (hh : IsHalf m n) :
    L m = R^[n] m ∧ 1 ≤ L m ∧ L m < m := by
  have hL : L m = R^[n] m := by simp [L, h]
  have h1 : 1 ≤ R^[n] m := Collatz.L10836.R_iter_pos hm n
  have h2 := hh.2
  refine ⟨hL, by rw [hL]; exact h1, by rw [hL]; omega⟩

theorem SS_eq_tsum_cterm (m : ℕ) (hm : 1 ≤ m) : SS m = ∑' i, cterm m i := by
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    rcases gamma_cases m with h | ⟨n, h, hh⟩
    · rw [tsum_eq_single 0 (fun i hi => by
        obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hi
        exact cterm_succ_top h j), cterm_zero, A_of_top h]
    · obtain ⟨hL, hL1, hL2⟩ := L_facts hm h hh
      rw [tsum_eq_zero_add' ENNReal.summable, cterm_zero]
      simp_rw [cterm_succ h]
      rw [ENNReal.tsum_mul_left, ← ih (L m) hL2 hL1, SS_split h, hL]

/-! ## Invariants of the chain -/

theorem step_some {z t z' t' : ℕ} (h : step (z, t) = some (z', t')) :
    2 * z' ≤ z ∧ ∃ s, t' = t + s ∧ collatzT^[s] z = z' := by
  unfold step at h
  by_cases hg : gamma z = ⊤
  · simp [hg] at h
  · simp only [hg, ↓reduceIte] at h
    simp only [Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    rcases gamma_cases z with h1 | ⟨n, hn, hh⟩
    · exact absurd h1 hg
    · have hL : L z = R^[n] z := by simp [L, hn]
      refine ⟨by rw [hL]; exact hh.2, tau z n, by simp [hn], ?_⟩
      simp only [L, hn, ENat.toNat_natCast]
      rw [← R_iter]

theorem chain_visit {m i z t : ℕ} (h : chain m i = some (z, t)) : collatzT^[t] m = z := by
  induction i generalizing z t with
  | zero => simp [chain] at h; obtain ⟨rfl, rfl⟩ := h; rfl
  | succ i ih =>
    rw [chain] at h
    cases hc : chain m i with
    | none => simp [hc] at h
    | some p =>
      obtain ⟨z0, t0⟩ := p
      rw [hc] at h
      obtain ⟨-, s, rfl, hs⟩ := step_some (by simpa using h)
      rw [add_comm, Function.iterate_add_apply, ih hc, hs]

theorem chain_halving {m j zj tj : ℕ} (h : chain m j = some (zj, tj)) {i : ℕ} (hij : i ≤ j) :
    ∃ zi ti, chain m i = some (zi, ti) ∧ 2 ^ (j - i) * zj ≤ zi := by
  induction j generalizing zj tj with
  | zero =>
    have : i = 0 := by omega
    subst this
    exact ⟨zj, tj, h, by simp⟩
  | succ j ih =>
    rcases Nat.lt_or_ge j i with hlt | hge
    · have : i = j + 1 := by omega
      subst this
      exact ⟨zj, tj, h, by simp⟩
    · rw [chain] at h
      cases hc : chain m j with
      | none => simp [hc] at h
      | some p =>
        obtain ⟨z0, t0⟩ := p
        rw [hc] at h
        obtain ⟨h2, -⟩ := step_some (by simpa using h)
        obtain ⟨zi, ti, hi, hle⟩ := ih hc hge
        refine ⟨zi, ti, hi, ?_⟩
        have : j + 1 - i = (j - i) + 1 := by omega
        rw [this, pow_succ]
        calc 2 ^ (j - i) * 2 * zj = 2 ^ (j - i) * (2 * zj) := by ring
          _ ≤ 2 ^ (j - i) * z0 := Nat.mul_le_mul_left _ h2
          _ ≤ zi := hle

theorem chain_le {m i z t : ℕ} (h : chain m i = some (z, t)) : 2 ^ i * z ≤ m := by
  obtain ⟨zi, ti, h0, hle⟩ := chain_halving h (Nat.zero_le i)
  simp [chain] at h0
  obtain ⟨rfl, rfl⟩ := h0
  simpa using hle

theorem chain_pos {m i z t : ℕ} (hm : 1 ≤ m) (h : chain m i = some (z, t)) : 1 ≤ z := by
  rw [← chain_visit h]
  exact iter_pos hm t

/-! ## The identity `D = sum_z b(z) A(z)` -/

theorem ww_nonneg (m : ℕ) : 0 ≤ ww m := by
  unfold ww; positivity

theorem tsum_band_ind {X : ℝ≥0∞} (m : ℕ) :
    ∑' K : ℕ, (if m ∈ band K then X else 0) = if 1 ≤ m then X else 0 := by
  by_cases hm : 1 ≤ m
  · simp only [hm, ↓reduceIte]
    rw [tsum_eq_single (Nat.log 2 m)]
    · have : m ∈ band (Nat.log 2 m) := by
        simp only [band, Finset.mem_Ico]
        exact (Nat.log_eq_iff (Or.inr ⟨by norm_num, by omega⟩)).mp rfl
      simp only [this, ↓reduceIte]
    · intro K hK
      have : m ∉ band K := by
        simp only [band, Finset.mem_Ico]
        intro hh
        exact hK ((Nat.log_eq_iff (Or.inr ⟨by norm_num, by omega⟩)).mpr hh).symm
      simp only [this, ↓reduceIte]
  · have h0 : m = 0 := by omega
    subst h0
    simp [band]

theorem tsum_perm4 (F : ℕ → ℕ → ℕ → ℕ → ℝ≥0∞) :
    ∑' z, ∑' K, ∑' m, ∑' i, F z K m i = ∑' m, ∑' i, ∑' K, ∑' z, F z K m i := by
  calc ∑' z, ∑' K, ∑' m, ∑' i, F z K m i
      = ∑' K, ∑' z, ∑' m, ∑' i, F z K m i := ENNReal.tsum_comm
    _ = ∑' K, ∑' m, ∑' z, ∑' i, F z K m i := tsum_congr fun K => ENNReal.tsum_comm
    _ = ∑' K, ∑' m, ∑' i, ∑' z, F z K m i :=
        tsum_congr fun K => tsum_congr fun m => ENNReal.tsum_comm
    _ = ∑' m, ∑' K, ∑' i, ∑' z, F z K m i := ENNReal.tsum_comm
    _ = ∑' m, ∑' i, ∑' K, ∑' z, F z K m i := tsum_congr fun m => ENNReal.tsum_comm

theorem bTerm_tsum_A (K m i : ℕ) :
    ∑' z, bTerm K z m i * A z =
      if m ∈ band K then ENNReal.ofReal (ww m) * cterm m i else 0 := by
  cases hc : chain m i with
  | none => simp [bTerm, cterm, hc]
  | some p =>
    obtain ⟨z0, t⟩ := p
    rw [tsum_eq_single z0]
    · by_cases hk : m ∈ band K
      · simp [bTerm, cterm, hc, hk, ENNReal.ofReal_mul (ww_nonneg m), mul_assoc]
      · simp [bTerm, hc, hk]
    · intro z hz
      simp [bTerm, hc, Ne.symm hz]

theorem sum_b_A : ∑' z, b z * A z =
    ∑' m, ∑' i, if 1 ≤ m then ENNReal.ofReal (ww m) * cterm m i else 0 := by
  have h1 : ∀ z, b z * A z = ∑' K, ∑' m, ∑' i, bTerm K z m i * A z := by
    intro z
    unfold b bK
    rw [← ENNReal.tsum_mul_right]
    refine tsum_congr fun K => ?_
    rw [← ENNReal.tsum_mul_right]
    refine tsum_congr fun m => ?_
    rw [← ENNReal.tsum_mul_right]
  rw [tsum_congr h1, tsum_perm4 (fun z K m i => bTerm K z m i * A z)]
  refine tsum_congr fun m => tsum_congr fun i => ?_
  simp_rw [bTerm_tsum_A]
  exact tsum_band_ind m

theorem D_eq : D = ∑' z, b z * A z := by
  rw [sum_b_A]
  unfold D
  refine tsum_congr fun m => ?_
  by_cases hm : 1 ≤ m
  · simp only [hm, ↓reduceIte]
    change _ * SS m = _
    rw [SS_eq_tsum_cterm m hm, ENNReal.tsum_mul_left]
  · simp [hm]

/-! ## Band payments -/

/-- The contribution of the index `i` of the chain of `m` to `b_K(B_H)`. -/
noncomputable def gTerm (K H m i : ℕ) : ℝ≥0∞ :=
  match chain m i with
  | some (z, t) =>
    if m ∈ band K ∧ z ∈ band H then ENNReal.ofReal (ww m * lam t m ^ sigma) else 0
  | none => 0

theorem bKB_eq (K H : ℕ) : bKB K H = ∑' m, ∑' i, gTerm K H m i := by
  unfold bKB bK
  have h1 : ∀ m, ∑ z ∈ band H, ∑' i, bTerm K z m i = ∑' i, ∑ z ∈ band H, bTerm K z m i :=
    fun m => (Summable.tsum_finsetSum (fun _ _ => ENNReal.summable)).symm
  rw [(Summable.tsum_finsetSum (fun _ _ => ENNReal.summable)).symm]
  refine tsum_congr fun m => ?_
  rw [h1 m]
  refine tsum_congr fun i => ?_
  cases hc : chain m i with
  | none => simp [bTerm, gTerm, hc]
  | some p =>
    obtain ⟨z0, t⟩ := p
    by_cases hk : m ∈ band K
    · simp [bTerm, gTerm, hc, hk, Finset.sum_ite_eq]
    · simp [bTerm, gTerm, hc, hk]

theorem band_lt {K H : ℕ} {m z : ℕ} (hm : m ∈ band K) (hz : z ∈ band H) (hzm : z ≤ m) :
    H ≤ K := by
  simp only [band, Finset.mem_Ico] at hm hz
  by_contra h
  have : 2 ^ (K + 1) ≤ 2 ^ H := Nat.pow_le_pow_right (by norm_num) (by omega)
  omega

theorem bKB_lt {K H : ℕ} (h : K < H) : bKB K H = 0 := by
  rw [bKB_eq]
  refine (ENNReal.tsum_eq_zero.mpr fun m => ENNReal.tsum_eq_zero.mpr fun i => ?_)
  cases hc : chain m i with
  | none => simp [gTerm, hc]
  | some p =>
    obtain ⟨z, t⟩ := p
    have hle := chain_le hc
    have hz : z ≤ m := le_trans (Nat.le_mul_of_pos_left _ (by positivity)) hle
    by_cases hk : m ∈ band K ∧ z ∈ band H
    · exact absurd (band_lt hk.1 hk.2 hz) (by omega)
    · simp [gTerm, hc, hk]

theorem gTerm_self_zero {K m i : ℕ} (hi : i ≠ 0) : gTerm K K m i = 0 := by
  cases hc : chain m i with
  | none => simp [gTerm, hc]
  | some p =>
    obtain ⟨z, t⟩ := p
    by_cases hk : m ∈ band K ∧ z ∈ band K
    · exfalso
      have hle := chain_le hc
      obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hi
      have hle' : 2 ^ (j + 1) * z ≤ m := hle
      have h2 : 2 ^ 1 ≤ 2 ^ (j + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
      have h3 : 2 ^ (j + 1) * z ≥ 2 * z := by
        calc 2 ^ (j + 1) * z ≥ 2 ^ 1 * z := Nat.mul_le_mul_right _ h2
          _ = 2 * z := by norm_num
      have := hk.1; have := hk.2
      simp only [band, Finset.mem_Ico] at hk
      have h4 : 2 ^ (K + 1) = 2 * 2 ^ K := by ring
      omega
    · simp [gTerm, hc, hk]

theorem tsum_band_mul (f : ℕ → ℝ≥0∞) (K : ℕ) :
    ∑' m, (if m ∈ band K then f m else 0) = ∑ m ∈ band K, f m := by
  rw [tsum_eq_sum (s := band K)]
  · exact Finset.sum_congr rfl fun m hm => by simp [hm]
  · intro m hm; simp [hm]

theorem bKB_self (K : ℕ) : bKB K K = ENNReal.ofReal (VV K) := by
  rw [bKB_eq]
  have h1 : ∀ m, ∑' i, gTerm K K m i = if m ∈ band K then ENNReal.ofReal (ww m) else 0 := by
    intro m
    rw [tsum_eq_single 0 (fun i hi => gTerm_self_zero hi)]
    by_cases hk : m ∈ band K
    · simp [gTerm, chain, hk, Collatz.L10836.lam_zero]
    · simp [gTerm, chain, hk]
  simp_rw [h1]
  rw [tsum_band_mul, VV, ENNReal.ofReal_sum_of_nonneg (fun m _ => ww_nonneg m)]

theorem tsum_le_of_unique (f : ℕ → ℝ≥0∞) (c : ℝ≥0∞) (hc : ∀ i, f i ≤ c)
    (hu : ∀ i j, f i ≠ 0 → f j ≠ 0 → i = j) : ∑' i, f i ≤ c := by
  by_cases h : ∃ i, f i ≠ 0
  · obtain ⟨i0, hi0⟩ := h
    rw [tsum_eq_single i0 (fun j hj => by
      by_contra hne
      exact hj (hu j i0 hne hi0))]
    exact hc i0
  · push Not at h
    simp [h]

theorem lam_le_band {K H m z t : ℕ} (hm : m ∈ band K) (hz : z ∈ band H)
    (hv : collatzT^[t] m = z) :
    lam t m ^ sigma ≤ (2 : ℝ) ^ (sigma * ((H : ℝ) + 1 - K)) := by
  simp only [band, Finset.mem_Ico] at hm hz
  have hm1 : 1 ≤ m := le_trans Nat.one_le_two_pow hm.1
  have h1 := Collatz.L10836.mul_lam_le hm1 t
  rw [hv] at h1
  have h2 : (2 : ℝ) ^ K ≤ m := by exact_mod_cast hm.1
  have h3 : (z : ℝ) < 2 ^ (H + 1) := by exact_mod_cast hz.2
  have hl := Collatz.L10836.lam_pos t m
  have h4 : (2 : ℝ) ^ K * lam t m ≤ 2 ^ (H + 1) := by
    nlinarith
  have h5 : lam t m ≤ (2 : ℝ) ^ ((H : ℝ) + 1 - K) := by
    have : (2 : ℝ) ^ ((H : ℝ) + 1 - K) = 2 ^ (H + 1) / 2 ^ K := by
      rw [show (H : ℝ) + 1 - K = ((H + 1 : ℕ) : ℝ) - (K : ℕ) by push_cast; ring,
        Real.rpow_sub (by norm_num), Real.rpow_natCast, Real.rpow_natCast]
    rw [this, le_div_iff₀ (by positivity)]
    linarith
  calc lam t m ^ sigma ≤ ((2 : ℝ) ^ ((H : ℝ) + 1 - K)) ^ sigma :=
        Real.rpow_le_rpow hl.le h5 (by unfold sigma; norm_num)
    _ = _ := by
        rw [← Real.rpow_mul (by norm_num), mul_comm]

theorem gTerm_ne_zero {K H m i : ℕ} (h : gTerm K H m i ≠ 0) :
    ∃ z t, chain m i = some (z, t) ∧ z ∈ band H := by
  cases hc : chain m i with
  | none => simp [gTerm, hc] at h
  | some p =>
    obtain ⟨z, t⟩ := p
    by_cases hk : m ∈ band K ∧ z ∈ band H
    · exact ⟨z, t, rfl, hk.2⟩
    · simp [gTerm, hc, hk] at h

theorem chain_band_lt {m H i j zi ti zj tj : ℕ} (hij : i < j) (hi : chain m i = some (zi, ti))
    (hj : chain m j = some (zj, tj)) (hzi : zi ∈ band H) (hzj : zj ∈ band H) : False := by
  obtain ⟨zi', ti', hi', hle⟩ := chain_halving hj hij.le
  rw [hi] at hi'
  obtain ⟨rfl, rfl⟩ := Option.some.inj hi' |> Prod.mk.inj
  have h2 : 2 ^ 1 ≤ 2 ^ (j - i) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have h3 : 2 ^ 1 * zj ≤ 2 ^ (j - i) * zj := Nat.mul_le_mul_right _ h2
  simp only [band, Finset.mem_Ico] at hzi hzj
  have h4 : 2 ^ (H + 1) = 2 * 2 ^ H := by ring
  omega

theorem chain_band_unique {m H i j zi ti zj tj : ℕ} (hi : chain m i = some (zi, ti))
    (hj : chain m j = some (zj, tj)) (hzi : zi ∈ band H) (hzj : zj ∈ band H) : i = j := by
  rcases lt_trichotomy i j with h | h | h
  · exact (chain_band_lt h hi hj hzi hzj).elim
  · exact h
  · exact (chain_band_lt h hj hi hzj hzi).elim

theorem bKB_gt {K H : ℕ} :
    bKB K H ≤ ENNReal.ofReal ((2 : ℝ) ^ (sigma * ((H : ℝ) + 1 - K)) * VV K) := by
  rw [bKB_eq]
  set c : ℝ := (2 : ℝ) ^ (sigma * ((H : ℝ) + 1 - K)) with hc
  calc ∑' m, ∑' i, gTerm K H m i
      ≤ ∑' m, (if m ∈ band K then ENNReal.ofReal (ww m * c) else 0) := by
        refine ENNReal.tsum_le_tsum fun m => ?_
        by_cases hk : m ∈ band K
        · simp only [hk, ↓reduceIte]
          refine tsum_le_of_unique _ _ (fun i => ?_) (fun i j hi hj => ?_)
          · cases hch : chain m i with
            | none => simp [gTerm, hch]
            | some p =>
              obtain ⟨z, t⟩ := p
              by_cases hz : z ∈ band H
              · simp only [gTerm, hch, hk, hz, and_self, ↓reduceIte]
                refine ENNReal.ofReal_le_ofReal (mul_le_mul_of_nonneg_left ?_ (ww_nonneg m))
                exact lam_le_band hk hz (chain_visit hch)
              · simp [gTerm, hch, hz]
          · obtain ⟨zi, ti, hi1, hi2⟩ := gTerm_ne_zero hi
            obtain ⟨zj, tj, hj1, hj2⟩ := gTerm_ne_zero hj
            exact chain_band_unique hi1 hj1 hi2 hj2
        · simp only [hk, ↓reduceIte]
          refine le_of_eq (ENNReal.tsum_eq_zero.mpr fun i => ?_)
          cases hch : chain m i with
          | none => simp [gTerm, hch]
          | some p => obtain ⟨z, t⟩ := p; simp [gTerm, hch, hk]
    _ = ∑ m ∈ band K, ENNReal.ofReal (ww m * c) := tsum_band_mul _ K
    _ = ENNReal.ofReal (c * VV K) := by
        rw [← ENNReal.ofReal_sum_of_nonneg (fun m _ =>
          mul_nonneg (ww_nonneg m) (by positivity)), VV, Finset.mul_sum]
        exact congrArg _ (Finset.sum_congr rfl fun m _ => mul_comm _ _)

/-! ## The seed mass and the band sums of `b` -/

theorem ww_eq_L (m : ℕ) : ww m = Collatz.L10836.ww m := by
  rw [Collatz.L10836.ww_eq]
  unfold ww Collatz.L10836.aa
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]

theorem VV_le (K : ℕ) :
    VV K ≤ 6 / (3 - Collatz.L10836.aa) * (2 : ℝ) ^ (-((3 : ℝ) / 4) * K) := by
  have : VV K = Collatz.L10836.VV K := by
    rw [Collatz.L10836.VV_eq]
    exact Finset.sum_congr rfl fun m _ => ww_eq_L m
  rw [this]
  exact Collatz.L10836.VV_le K

theorem tsum_ofReal_geom {c r : ℝ} (hc : 0 ≤ c) (hr0 : 0 ≤ r) (hr1 : r < 1) :
    ∑' j : ℕ, ENNReal.ofReal (c * r ^ j) = ENNReal.ofReal (c * (1 - r)⁻¹) := by
  rw [← ENNReal.ofReal_tsum_of_nonneg (fun j => by positivity)
    ((summable_geometric_of_lt_one hr0 hr1).mul_left c), tsum_mul_left,
    tsum_geometric_of_lt_one hr0 hr1]

theorem bB_eq (H : ℕ) : bB H = ∑' K, bKB K H := by
  unfold bB bKB b
  exact (Summable.tsum_finsetSum (fun _ _ => ENNReal.summable)).symm

/-- The geometric ratio `2^(-(sigma + 3/4))` of the band sums. -/
noncomputable def rho : ℝ :=
  (2 : ℝ) ^ (-(sigma + 3 / 4))

theorem rho_pos : 0 < rho := by unfold rho; positivity

theorem rho_lt_one : rho < 1 := by
  unfold rho sigma
  exact Real.rpow_lt_one_of_one_lt_of_neg (by norm_num) (by norm_num)

theorem one_le_two_rpow_sigma : 1 ≤ (2 : ℝ) ^ sigma :=
  Real.one_le_rpow (by norm_num) (by unfold sigma; norm_num)

theorem bKB_le_geom (H j : ℕ) :
    bKB (j + H) H ≤ ENNReal.ofReal
      (6 / (3 - Collatz.L10836.aa) * (2 : ℝ) ^ sigma * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)
        * rho ^ j) := by
  have h3 : 0 < 3 - Collatz.L10836.aa := by linarith [Collatz.L10836.aa_lt_three]
  have hC : 0 ≤ 6 / (3 - Collatz.L10836.aa) := by positivity
  have hs := one_le_two_rpow_sigma
  rcases Nat.eq_zero_or_pos j with rfl | hj
  · simp only [zero_add, bKB_self]
    refine ENNReal.ofReal_le_ofReal ?_
    have := VV_le H
    have h4 : 0 ≤ (2 : ℝ) ^ (-((3 : ℝ) / 4) * H) := by positivity
    simp only [pow_zero, mul_one]
    nlinarith [mul_nonneg hC h4]
  · refine bKB_gt.trans (ENNReal.ofReal_le_ofReal ?_)
    have h1 := VV_le (j + H)
    have h2 : (0 : ℝ) ≤ (2 : ℝ) ^ (sigma * ((H : ℝ) + 1 - ((j + H : ℕ) : ℝ))) := by positivity
    refine (mul_le_mul_of_nonneg_left h1 h2).trans (le_of_eq ?_)
    unfold rho
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    have e : (2 : ℝ) ^ (sigma * ((H : ℝ) + 1 - ((j + H : ℕ) : ℝ))) *
        (6 / (3 - Collatz.L10836.aa) * (2 : ℝ) ^ (-((3 : ℝ) / 4) * ((j + H : ℕ) : ℝ))) =
        6 / (3 - Collatz.L10836.aa) * ((2 : ℝ) ^ (sigma * ((H : ℝ) + 1 - ((j + H : ℕ) : ℝ))) *
        (2 : ℝ) ^ (-((3 : ℝ) / 4) * ((j + H : ℕ) : ℝ))) := by ring
    rw [e]
    have e2 : 6 / (3 - Collatz.L10836.aa) * (2 : ℝ) ^ sigma * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)
        * (2 : ℝ) ^ (-(sigma + 3 / 4) * (j : ℝ)) =
        6 / (3 - Collatz.L10836.aa) * ((2 : ℝ) ^ sigma * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)
        * (2 : ℝ) ^ (-(sigma + 3 / 4) * (j : ℝ))) := by ring
    rw [e2]
    congr 1
    rw [← Real.rpow_add (by norm_num), ← Real.rpow_add (by norm_num),
      ← Real.rpow_add (by norm_num)]
    congr 1
    push_cast
    ring

/-- The constant of the band-sum decay `b(B_H) = O(2^(-3H/4))`. -/
noncomputable def CC : ℝ :=
  6 / (3 - Collatz.L10836.aa) * (2 : ℝ) ^ sigma * (1 - rho)⁻¹

theorem CC_nonneg : 0 ≤ CC := by
  have h3 : 0 < 3 - Collatz.L10836.aa := by linarith [Collatz.L10836.aa_lt_three]
  have := rho_lt_one
  unfold CC
  have : 0 < 1 - rho := by linarith
  positivity

theorem bB_le (H : ℕ) : bB H ≤ ENNReal.ofReal (CC * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)) := by
  have h3 : 0 < 3 - Collatz.L10836.aa := by linarith [Collatz.L10836.aa_lt_three]
  have hC : 0 ≤ 6 / (3 - Collatz.L10836.aa) := by positivity
  rw [bB_eq, ← Summable.sum_add_tsum_nat_add' (k := H) ENNReal.summable,
    Finset.sum_eq_zero (fun K hK => bKB_lt (Finset.mem_range.mp hK)), zero_add]
  calc ∑' j, bKB (j + H) H
      ≤ ∑' j : ℕ, ENNReal.ofReal
        (6 / (3 - Collatz.L10836.aa) * (2 : ℝ) ^ sigma * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)
          * rho ^ j) := ENNReal.tsum_le_tsum fun j => bKB_le_geom H j
    _ = ENNReal.ofReal (6 / (3 - Collatz.L10836.aa) * (2 : ℝ) ^ sigma *
          (2 : ℝ) ^ (-((3 : ℝ) / 4) * H) * (1 - rho)⁻¹) :=
        tsum_ofReal_geom (by positivity) rho_pos.le rho_lt_one
    _ = _ := by
        unfold CC
        congr 1
        ring

/-! ## The moments -/

theorem b_zero : b 0 = 0 := by
  unfold b bK
  refine ENNReal.tsum_eq_zero.mpr fun K => ENNReal.tsum_eq_zero.mpr fun m =>
    ENNReal.tsum_eq_zero.mpr fun i => ?_
  cases hc : chain m i with
  | none => simp [bTerm, hc]
  | some p =>
    obtain ⟨z, t⟩ := p
    by_cases hk : m ∈ band K
    · have hm1 : 1 ≤ m := by
        simp only [band, Finset.mem_Ico] at hk
        exact le_trans Nat.one_le_two_pow hk.1
      have := chain_pos hm1 hc
      simp [bTerm, hc]
      intro _ h
      omega
    · simp [bTerm, hc, hk]

theorem tsum_band {f : ℕ → ℝ≥0∞} (h0 : f 0 = 0) :
    ∑' z, f z = ∑' H, ∑ z ∈ band H, f z := by
  have h1 : ∀ z, f z = ∑' H, (if z ∈ band H then f z else 0) := by
    intro z
    rw [tsum_band_ind]
    by_cases hz : 1 ≤ z
    · simp [hz]
    · have : z = 0 := by omega
      subst this
      simp [h0]
  calc ∑' z, f z = ∑' z, ∑' H, (if z ∈ band H then f z else 0) := tsum_congr h1
    _ = ∑' H, ∑' z, (if z ∈ band H then f z else 0) := ENNReal.tsum_comm
    _ = _ := tsum_congr fun H => tsum_band_mul f H

theorem two_rpow_pow (a : ℝ) (n : ℕ) : ((2 : ℝ) ^ a) ^ n = (2 : ℝ) ^ (a * n) := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]

theorem band_rpow_le {H z : ℕ} (hz : z ∈ band H) {κ : ℝ} (hκ : 0 ≤ κ) :
    ((z : ℝ) + 1) ^ κ ≤ ((2 : ℝ) ^ κ) ^ H * (2 : ℝ) ^ κ := by
  simp only [band, Finset.mem_Ico] at hz
  have h1 : (z : ℝ) + 1 ≤ (2 : ℝ) ^ (H + 1) := by exact_mod_cast hz.2
  calc ((z : ℝ) + 1) ^ κ ≤ ((2 : ℝ) ^ (H + 1)) ^ κ :=
        Real.rpow_le_rpow (by positivity) h1 hκ
    _ = _ := by
        rw [← Real.rpow_natCast, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num),
          ← Real.rpow_mul (by norm_num), ← Real.rpow_add (by norm_num)]
        congr 1
        push_cast
        ring

theorem moment_ne_top {κ : ℝ} (hκ : κ < 3 / 4) :
    ∑' z : ℕ, b z * ENNReal.ofReal (((z : ℝ) + 1) ^ κ) ≠ ⊤ := by
  have hκ'0 : 0 ≤ max κ 0 := le_max_right _ _
  have hκ'lt : max κ 0 < 3 / 4 := max_lt hκ (by norm_num)
  set κ' := max κ 0 with hκ'
  rw [tsum_band (by simp [b_zero])]
  have hq1 : (2 : ℝ) ^ (κ' - 3 / 4) < 1 :=
    Real.rpow_lt_one_of_one_lt_of_neg (by norm_num) (by linarith)
  have hq0 : 0 < (2 : ℝ) ^ (κ' - 3 / 4) := by positivity
  have hH : ∀ H : ℕ, ∑ z ∈ band H, b z * ENNReal.ofReal (((z : ℝ) + 1) ^ κ) ≤
      ENNReal.ofReal (CC * (2 : ℝ) ^ κ' * ((2 : ℝ) ^ (κ' - 3 / 4)) ^ H) := by
    intro H
    calc ∑ z ∈ band H, b z * ENNReal.ofReal (((z : ℝ) + 1) ^ κ)
        ≤ ∑ z ∈ band H, b z * ENNReal.ofReal (((2 : ℝ) ^ κ') ^ H * (2 : ℝ) ^ κ') := by
          refine Finset.sum_le_sum fun z hz => mul_le_mul_right ?_ _
          refine ENNReal.ofReal_le_ofReal ?_
          calc ((z : ℝ) + 1) ^ κ ≤ ((z : ℝ) + 1) ^ κ' :=
                Real.rpow_le_rpow_of_exponent_le (by
                  have : (0 : ℝ) ≤ z := Nat.cast_nonneg z
                  linarith) (le_max_left _ _)
            _ ≤ _ := band_rpow_le hz hκ'0
      _ = bB H * ENNReal.ofReal (((2 : ℝ) ^ κ') ^ H * (2 : ℝ) ^ κ') := by
          rw [bB, Finset.sum_mul]
      _ ≤ ENNReal.ofReal (CC * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)) *
            ENNReal.ofReal (((2 : ℝ) ^ κ') ^ H * (2 : ℝ) ^ κ') :=
          mul_le_mul_left (bB_le H) _
      _ = _ := by
          rw [← ENNReal.ofReal_mul (mul_nonneg CC_nonneg (by positivity))]
          congr 1
          rw [two_rpow_pow, two_rpow_pow]
          have e : (2 : ℝ) ^ (-((3 : ℝ) / 4) * H) * ((2 : ℝ) ^ (κ' * H) * (2 : ℝ) ^ κ') =
              (2 : ℝ) ^ κ' * (2 : ℝ) ^ ((κ' - 3 / 4) * H) := by
            rw [← Real.rpow_add (by norm_num), ← Real.rpow_add (by norm_num),
              ← Real.rpow_add (by norm_num)]
            congr 1
            ring
          calc CC * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H) * ((2 : ℝ) ^ (κ' * H) * (2 : ℝ) ^ κ')
              = CC * ((2 : ℝ) ^ (-((3 : ℝ) / 4) * H) *
                ((2 : ℝ) ^ (κ' * H) * (2 : ℝ) ^ κ')) := by ring
            _ = _ := by rw [e]; ring
  refine ne_top_of_le_ne_top ?_ (ENNReal.tsum_le_tsum hH)
  rw [tsum_ofReal_geom (mul_nonneg CC_nonneg (by positivity)) hq0.le hq1]
  exact ENNReal.ofReal_ne_top

/-! ## The paid sampled ages -/

theorem logb_two_three_ge : 1 ≤ Real.logb 2 3 := by
  rw [Real.le_logb_iff_rpow_le (by norm_num) (by norm_num)]; norm_num

theorem logb_two_three_lt : Real.logb 2 3 < 7 / 4 := by
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  refine lt_of_pow_lt_pow_left₀ 4 (by positivity) ?_
  have : ((2 : ℝ) ^ ((7 : ℝ) / 4)) ^ 4 = 128 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  rw [this]; norm_num

/-- The exponent `sigma (d^2 - 1)` of the third paid age, `d = log_2 3`. -/
noncomputable def kappa0 : ℝ :=
  sigma * (Real.logb 2 3 ^ 2 - 1)

theorem kappa0_lt : kappa0 < 3 / 4 := by
  have h1 := logb_two_three_ge
  have h2 := logb_two_three_lt
  unfold kappa0 sigma
  nlinarith

theorem R_pow_le {z : ℕ} (hz : 1 ≤ z) (j : ℕ) :
    ((R^[j] z : ℕ) : ℝ) + 1 ≤ ((z : ℝ) + 1) ^ (Real.logb 2 3 ^ j) := by
  have hd0 : 0 ≤ Real.logb 2 3 := le_trans zero_le_one logb_two_three_ge
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    have hx : 1 ≤ R^[j] z := Collatz.L10836.R_iter_pos hz j
    have h1 : ((R (R^[j] z) : ℕ) : ℝ) + 1 ≤ (((R^[j] z : ℕ) : ℝ) + 1) ^ Real.logb 2 3 :=
      window_le hx le_rfl
    calc ((R (R^[j] z) : ℕ) : ℝ) + 1 ≤ (((R^[j] z : ℕ) : ℝ) + 1) ^ Real.logb 2 3 := h1
      _ ≤ (((z : ℝ) + 1) ^ (Real.logb 2 3 ^ j)) ^ Real.logb 2 3 :=
          Real.rpow_le_rpow (by positivity) ih hd0
      _ = _ := by
          rw [← Real.rpow_mul (by positivity), pow_succ]

theorem lam_pay_le {z : ℕ} (hz : 1 ≤ z) {g : ℕ} (hg : g ≤ 2) :
    lam (tau z g) z ^ sigma ≤ (2 : ℝ) ^ sigma * ((z : ℝ) + 1) ^ kappa0 := by
  have hd1 := logb_two_three_ge
  have hz0 : (0 : ℝ) < z := by exact_mod_cast hz
  have h1 := Collatz.L10836.mul_lam_le hz (tau z g)
  rw [← R_iter] at h1
  have h2 := R_pow_le hz g
  have h3 : ((z : ℝ) + 1) ^ (Real.logb 2 3 ^ g) ≤ ((z : ℝ) + 1) ^ (Real.logb 2 3 ^ 2) :=
    Real.rpow_le_rpow_of_exponent_le (by linarith) (pow_le_pow_right₀ hd1 hg)
  have hP : ((z : ℝ) + 1) ^ (Real.logb 2 3 ^ 2) =
      ((z : ℝ) + 1) * ((z : ℝ) + 1) ^ (Real.logb 2 3 ^ 2 - 1) := by
    rw [← Real.rpow_one_add' (by linarith) (by nlinarith)]
    congr 1; ring
  have hP0 : 0 < ((z : ℝ) + 1) ^ (Real.logb 2 3 ^ 2 - 1) := by positivity
  have hl := Collatz.L10836.lam_pos (tau z g) z
  have h4 : lam (tau z g) z ≤ 2 * ((z : ℝ) + 1) ^ (Real.logb 2 3 ^ 2 - 1) := by
    refine le_of_mul_le_mul_left ?_ hz0
    have h5 : (z : ℝ) * lam (tau z g) z ≤ ((z : ℝ) + 1) *
        ((z : ℝ) + 1) ^ (Real.logb 2 3 ^ 2 - 1) := by
      rw [← hP]; linarith [Nat.cast_nonneg (α := ℝ) (R^[g] z)]
    have h6 : ((z : ℝ) + 1) * ((z : ℝ) + 1) ^ (Real.logb 2 3 ^ 2 - 1) ≤
        z * (2 * ((z : ℝ) + 1) ^ (Real.logb 2 3 ^ 2 - 1)) := by
      have hz1 : (1 : ℝ) ≤ z := by exact_mod_cast hz
      nlinarith
    linarith
  calc lam (tau z g) z ^ sigma
      ≤ (2 * ((z : ℝ) + 1) ^ (Real.logb 2 3 ^ 2 - 1)) ^ sigma :=
        Real.rpow_le_rpow hl.le h4 (by unfold sigma; norm_num)
    _ = _ := by
        rw [Real.mul_rpow (by norm_num) hP0.le, ← Real.rpow_mul (by positivity)]
        unfold kappa0
        rw [mul_comm sigma]

theorem pay_ne_top :
    ∑' z : ℕ, b z * ∑ g ∈ Finset.range 3,
      (if (g : ℕ∞) < gamma z then ENNReal.ofReal (lam (tau z g) z ^ sigma) else 0) ≠ ⊤ := by
  have hle : ∀ z : ℕ, b z * ∑ g ∈ Finset.range 3,
      (if (g : ℕ∞) < gamma z then ENNReal.ofReal (lam (tau z g) z ^ sigma) else 0) ≤
      (3 * ENNReal.ofReal ((2 : ℝ) ^ sigma)) *
        (b z * ENNReal.ofReal (((z : ℝ) + 1) ^ kappa0)) := by
    intro z
    rcases Nat.eq_zero_or_pos z with rfl | hz
    · simp [b_zero]
    · have h1 : ∀ g ∈ Finset.range 3,
          (if (g : ℕ∞) < gamma z then ENNReal.ofReal (lam (tau z g) z ^ sigma) else 0) ≤
          ENNReal.ofReal ((2 : ℝ) ^ sigma) * ENNReal.ofReal (((z : ℝ) + 1) ^ kappa0) := by
        intro g hg
        rw [← ENNReal.ofReal_mul (by positivity)]
        split_ifs
        · exact ENNReal.ofReal_le_ofReal (lam_pay_le hz (by
            have := Finset.mem_range.mp hg; omega))
        · exact zero_le
      calc b z * ∑ g ∈ Finset.range 3,
            (if (g : ℕ∞) < gamma z then ENNReal.ofReal (lam (tau z g) z ^ sigma) else 0)
          ≤ b z * ∑ g ∈ Finset.range 3, (ENNReal.ofReal ((2 : ℝ) ^ sigma) *
              ENNReal.ofReal (((z : ℝ) + 1) ^ kappa0)) :=
            mul_le_mul_right (Finset.sum_le_sum h1) _
        _ = (3 * ENNReal.ofReal ((2 : ℝ) ^ sigma)) *
              (b z * ENNReal.ofReal (((z : ℝ) + 1) ^ kappa0)) := by
            simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
            push_cast
            ring
  refine ne_top_of_le_ne_top ?_ (ENNReal.tsum_le_tsum hle)
  rw [ENNReal.tsum_mul_left]
  exact ENNReal.mul_ne_top (ENNReal.mul_ne_top (by simp) ENNReal.ofReal_ne_top)
    (moment_ne_top kappa0_lt)

/-! ## The claim -/

theorem claim : statement :=
  ⟨D_eq, fun _ _ h => bKB_lt h, bKB_self, fun _ _ _ => bKB_gt, ⟨CC, bB_le⟩,
    fun _ hκ => moment_ne_top hκ, pay_ne_top⟩

end Collatz.L10843
