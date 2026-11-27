/-
Collatz/SpinePotential/L12951_CriticalTightSourceConsumer/Proof.lean -- proof of
claim L12951.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L12951_critical_tight_source_consumer
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The survivor has bounded increasing `Gamma` (card section 1): a survivor has
  `chi = infinity`, so its orbit never repeats (claim L6001), and the exact
  orbit identity `2^t T^t(m) = 3^A_t m exp(C_t)` with the carry `C_t` bounded by
  claim L6000 gives `Gamma_n = m exp(C_(4n)) <= m exp(K/3)`; `Gamma_(n+1) =
  Gamma_n + h_n` with `h_n >= 0` (`gam_eq_exp`, `gam_le`, `gam_succ`,
  `hstep_nonneg`).
* The literal word `pbit m` of the survivor carries the series of claim L12949
  (`seriesH_eq`, `seriesG_eq`, `gammaSeq_eq`); an l1 vector `b` with
  `sum_j b_j Gamma_(n+j) = 1` is a degree-1 conserved tensor, so L12949 makes `G`
  rational, against the nonrationality of L11424 (`conserved_false`; finitely many
  nonzero `h_n` also make `G` rational, `rat_of_finite`).
* Compactness: a coordinatewise subsequence of bounded tight coefficient
  vectors converges against every bounded test sequence (`exists_limit`,
  by Tychonoff on `ℕ → ℝ` and the uniform tails); the source row and the carry
  rows `i < h` pass to the limit, and telescoping them gives the conserved
  identity for every `n` (`conserved_of_boundedTight`).
* A bounded moment for a proper weight, or a bounded Hilbert cost for `u`
  with `sum u_j^(-2)` finite, gives bounded tight coefficients (`moment_boundedTight`,
  `hilbert_boundedTight`, by the Cauchy-Schwarz bound `cs_tail`); `u_j = j + 1`
  is the case `summable_succ_sq`; `positive_part` collects the first conjunct.
* The boundary (card section 2): on a literal word whose source and first `h`
  carry rows have no linear dependence, the columns of source and rows span
  `ℝ^(h+1)` on a finite set of indices (`no_functional`, `exists_basis`); the
  bump `beta_j = Gamma_j / (u_j^2 Z)` on a far interval `[J, K]` has source
  exactly 1, cost `1 / Z` and carry residuals tending to zero, and the
  residuals are removed on the fixed finite set (`bump_source`, `bump_cost`,
  `bump_pair`, `small_correction`, `approx_zero`).
* The witness word: every bit odd except the first bit of each block whose index
  is a power of two. Its `h_n` are positive and summable, so `Gamma_n`
  converges; in a long stretch of ordinary blocks `h_(n+1) = (16/81) h_n` while
  after an ordinary block a defect block has `h_(n+1) = (608/1755) h_n`, so no
  nonzero constant-coefficient recurrence holds even eventually (`aa_geo`,
  `norec_eventual`, `norec`), whence `G` is nonrational (`not_rational`) and
  `negative_part` follows.
-/
import Collatz.SpinePotential.L12951_CriticalTightSourceConsumer.Statement
import Collatz.SpinePotential.L12949_ConservedPolynomialRationality.Proof
import Collatz.SpinePotential.L11424_NonrationalNormalizedSurvivor.Proof
import Collatz.ModelsComputation.L6000_FinitePrefixReciprocalBound.Proof
import Collatz.ModelsComputation.L6001_CoefficientStoppingDivergenceBridge.Proof
import Mathlib

open Filter Topology

namespace Collatz.L12951

theorem fin_tsum_eq {g : ℕ → ℝ} {N : ℕ} (h : ∀ j, N ≤ j → g j = 0) :
    ∑' j, g j = ∑ j ∈ Finset.range N, g j :=
  tsum_eq_sum (fun j hj => h j (by simpa using hj))

theorem fin_summable {g : ℕ → ℝ} {N : ℕ} (h : ∀ j, N ≤ j → g j = 0) : Summable g :=
  summable_of_ne_finset_zero (s := Finset.range N) (fun j hj => h j (by simpa using hj))

/-- the indicator of the tail `j ≥ J` of a summable sequence is summable -/
theorem tail_summable {g : ℕ → ℝ} (hg : Summable g) (J : ℕ) :
    Summable (fun j => if J ≤ j then g j else 0) := by
  refine Summable.of_norm_bounded hg.abs (fun j => ?_)
  by_cases h : J ≤ j <;> simp [h]

theorem split_tsum {g : ℕ → ℝ} (hg : Summable g) (J : ℕ) :
    ∑' j, g j = ∑ j ∈ Finset.range J, g j + ∑' j, (if J ≤ j then g j else 0) := by
  have h1 : (fun j => g j) = fun j => (if j < J then g j else 0) + (if J ≤ j then g j else 0) := by
    funext j; by_cases h : j < J
    · simp [h, not_le.mpr h]
    · simp [h, not_lt.mp h]
  have h2 : Summable (fun j => if j < J then g j else 0) :=
    fin_summable (N := J) (fun j hj => by simp [not_lt.mpr hj])
  rw [h1, Summable.tsum_add h2 (tail_summable hg J)]
  congr 1
  rw [fin_tsum_eq (N := J) (fun j hj => by simp [not_lt.mpr hj])]
  exact Finset.sum_congr rfl (fun j hj => by simp [Finset.mem_range.mp hj])


/-- a bounded multiple of a summable sequence is summable -/
theorem mul_bdd_summable {g f : ℕ → ℝ} {B : ℝ} (hg : Summable g) (hf : ∀ j, |f j| ≤ B) :
    Summable (fun j => g j * f j) := by
  refine Summable.of_norm_bounded (hg.abs.mul_left B) (fun j => ?_)
  rw [Real.norm_eq_abs, abs_mul, mul_comm]
  exact mul_le_mul_of_nonneg_right (hf j) (abs_nonneg _)

theorem tail_abs_bound {g f : ℕ → ℝ} {B : ℝ} (hg : Summable g) (hf : ∀ j, |f j| ≤ B) (J : ℕ) :
    |∑' j, (if J ≤ j then g j * f j else 0)| ≤ B * ∑' j, (if J ≤ j then |g j| else 0) := by
  have hgf := mul_bdd_summable hg hf
  have hs1 : Summable (fun j => ‖if J ≤ j then g j * f j else 0‖) :=
    (tail_summable hgf J).abs.congr (fun j => by simp)
  have hs2 : Summable (fun j => if J ≤ j then |g j| else 0) := tail_summable hg.abs J
  have hB : 0 ≤ B := (abs_nonneg _).trans (hf 0)
  calc |∑' j, (if J ≤ j then g j * f j else 0)|
      = ‖∑' j, (if J ≤ j then g j * f j else 0)‖ := (Real.norm_eq_abs _).symm
    _ ≤ ∑' j, ‖if J ≤ j then g j * f j else 0‖ := norm_tsum_le_tsum_norm hs1
    _ ≤ ∑' j, B * (if J ≤ j then |g j| else 0) := by
        refine Summable.tsum_le_tsum (fun j => ?_) hs1 (hs2.mul_left B)
        by_cases h : J ≤ j
        · simp only [h, ite_true, Real.norm_eq_abs, abs_mul]
          rw [mul_comm]
          exact mul_le_mul_of_nonneg_right (hf j) (abs_nonneg _)
        · simp [h]
    _ = B * ∑' j, (if J ≤ j then |g j| else 0) := tsum_mul_left

theorem exists_limit (b : ℕ → ℕ → ℝ) (C : ℝ)
    (hsupp : ∀ k, ∃ N, ∀ j, N ≤ j → b k j = 0)
    (hC : ∀ k, ∑' j, |b k j| ≤ C)
    (htight : ∀ ε : ℝ, 0 < ε → ∃ J : ℕ, ∀ k, ∑' j, (if J ≤ j then |b k j| else 0) ≤ ε) :
    ∃ (β : ℕ → ℝ) (φ : ℕ → ℕ), StrictMono φ ∧ Summable (fun j => |β j|) ∧
      ∀ f : ℕ → ℝ, ∀ B : ℝ, (∀ j, |f j| ≤ B) →
        Tendsto (fun k => ∑' j, b (φ k) j * f j) atTop (𝓝 (∑' j, β j * f j)) := by
  have hsum : ∀ k, Summable (fun j => |b k j|) := fun k => by
    obtain ⟨N, hN⟩ := hsupp k
    exact fin_summable (N := N) (fun j hj => by simp [hN j hj])
  have hbd : ∀ k j, |b k j| ≤ C := fun k j =>
    ((hsum k).le_tsum j (fun i _ => abs_nonneg _)).trans (hC k)
  have hK : IsCompact (Set.pi Set.univ fun _ : ℕ => Set.Icc (-C) C) :=
    isCompact_univ_pi (fun _ => isCompact_Icc)
  obtain ⟨a, -, φ, hφ, hlim⟩ := hK.tendsto_subseq (x := fun k => b k)
    (fun k j _ => abs_le.mp (hbd k j))
  have hco : ∀ j, Tendsto (fun k => b (φ k) j) atTop (𝓝 (a j)) :=
    fun j => (tendsto_pi_nhds.1 hlim) j
  have hhead : ∀ n, ∑ j ∈ Finset.range n, |a j| ≤ C := fun n =>
    le_of_tendsto' (tendsto_finsetSum _ (fun j _ => (hco j).abs)) (fun k =>
      ((hsum (φ k)).sum_le_tsum _ (fun i _ => abs_nonneg _)).trans (hC (φ k)))
  have hasum : Summable (fun j => |a j|) :=
    summable_of_sum_range_le (fun n => abs_nonneg _) hhead
  have hatail : ∀ ε : ℝ, ∀ J : ℕ, (∀ k, ∑' j, (if J ≤ j then |b k j| else 0) ≤ ε) →
      ∑' j, (if J ≤ j then |a j| else 0) ≤ ε := by
    intro ε J hε
    refine Real.tsum_le_of_sum_range_le (fun j => by split_ifs <;> simp) (fun n => ?_)
    have hT : Tendsto (fun k => ∑ j ∈ Finset.range n, (if J ≤ j then |b (φ k) j| else 0))
        atTop (𝓝 (∑ j ∈ Finset.range n, (if J ≤ j then |a j| else 0))) := by
      refine tendsto_finsetSum _ (fun j _ => ?_)
      by_cases hj : J ≤ j
      · simp only [hj, ite_true]; exact (hco j).abs
      · simp only [hj, ite_false]; exact tendsto_const_nhds
    refine le_of_tendsto' hT (fun k => ?_)
    exact ((tail_summable (hsum (φ k)) J).sum_le_tsum _
        (fun i _ => by split_ifs <;> simp)).trans (hε (φ k))
  refine ⟨a, φ, hφ, hasum, fun f B hf => ?_⟩
  have hB : 0 ≤ B := (abs_nonneg _).trans (hf 0)
  have hfa := mul_bdd_summable hasum.of_abs hf
  rw [Metric.tendsto_atTop]
  intro ε hε
  obtain ⟨J, hJ⟩ := htight (ε / (4 * (B + 1))) (by positivity)
  have hJa := hatail _ J hJ
  have hh : Tendsto (fun k => ∑ j ∈ Finset.range J, b (φ k) j * f j) atTop
      (𝓝 (∑ j ∈ Finset.range J, a j * f j)) :=
    tendsto_finsetSum _ (fun j _ => (hco j).mul_const _)
  obtain ⟨K, hK⟩ := (Metric.tendsto_atTop.1 hh) (ε / 2) (by positivity)
  refine ⟨K, fun k hk => ?_⟩
  have hbk : Summable (fun j => b (φ k) j * f j) := by
    obtain ⟨N, hN⟩ := hsupp (φ k)
    exact fin_summable (N := N) (fun j hj => by simp [hN j hj])
  have e1 := split_tsum hbk J
  have e2 := split_tsum hfa J
  have t1 := tail_abs_bound (hsum (φ k)).of_abs hf J
  have t2 := tail_abs_bound hasum.of_abs hf J
  have hKk := hK k hk
  rw [Real.dist_eq] at hKk ⊢
  rw [e1, e2]
  have hBε : B * (ε / (4 * (B + 1))) * 2 < ε / 2 := by
    rw [show B * (ε / (4 * (B + 1))) * 2 = ε / 2 * (B / (B + 1)) by field_simp; ring]
    have : B / (B + 1) < 1 := by rw [div_lt_one (by positivity)]; linarith
    nlinarith [this]
  have t1' : |∑' j, (if J ≤ j then b (φ k) j * f j else 0)| ≤ B * (ε / (4 * (B + 1))) :=
    t1.trans (mul_le_mul_of_nonneg_left (hJ (φ k)) hB)
  have t2' : |∑' j, (if J ≤ j then a j * f j else 0)| ≤ B * (ε / (4 * (B + 1))) :=
    t2.trans (mul_le_mul_of_nonneg_left hJa hB)
  calc |(∑ j ∈ Finset.range J, b (φ k) j * f j + ∑' j, (if J ≤ j then b (φ k) j * f j else 0)) -
        (∑ j ∈ Finset.range J, a j * f j + ∑' j, (if J ≤ j then a j * f j else 0))|
      = |(∑ j ∈ Finset.range J, b (φ k) j * f j - ∑ j ∈ Finset.range J, a j * f j) +
        (∑' j, (if J ≤ j then b (φ k) j * f j else 0)) -
        (∑' j, (if J ≤ j then a j * f j else 0))| := by congr 1; ring
    _ ≤ |∑ j ∈ Finset.range J, b (φ k) j * f j - ∑ j ∈ Finset.range J, a j * f j| +
        |∑' j, (if J ≤ j then b (φ k) j * f j else 0)| +
        |∑' j, (if J ≤ j then a j * f j else 0)| := by
        refine (abs_sub _ _).trans ?_
        gcongr
        exact abs_add_le _ _
    _ < ε := by linarith


/-! ## The survivor: bounded increasing `Gamma` -/

theorem oddSteps_eq_oddCount (m t : ℕ) : oddSteps m t = L6001.oddCount m t := by
  unfold oddSteps L6001.oddCount parityVec
  rw [Finset.card_filter]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[j] m) with h | h <;> simp [h]

theorem chi_top {m : ℕ} (h : IsSurvivor m) : L6001.chi m = ⊤ := by
  rw [L6001.chi_eq_top_iff]
  intro t _ hlt
  have h1 := h.2 t
  unfold coefficient at h1
  rw [le_div_iff₀ (by positivity), one_mul, oddSteps_eq_oddCount] at h1
  have h2 : (3 : ℝ) ^ (L6001.oddCount m t) < 2 ^ t := by exact_mod_cast hlt
  linarith

theorem gam_eq_exp {m : ℕ} (hm : 0 < m) (n : ℕ) :
    gam m n = m * Real.exp (L6000.prefixCarry (4 * n) (fun i => collatzT^[i] m)) := by
  have h := L6001.two_pow_mul_iterate_eq hm (4 * n)
  rw [← oddSteps_eq_oddCount] at h
  unfold gam L11424.seriesY L11424.blockX L11424.blockO
  push_cast
  rw [pow_mul] at h
  norm_num at h
  field_simp
  linarith

theorem gam_le {m : ℕ} (hs : IsSurvivor m) (n : ℕ) :
    gam m n ≤ m * Real.exp (L6000.reciprocalConst / 3) := by
  have hm := hs.1
  have hd : L6001.Diverges m := L6001.diverges_of_chi_eq_top (chi_top hs)
  rw [gam_eq_exp hm]
  have hprefix : L6000.IsDistinctPrefix (4 * n) (fun i => collatzT^[i] m) :=
    ⟨fun i _ => L6001.iterate_pos hm i, fun i _ j _ h => hd.injective h,
      fun i _ => Function.iterate_succ_apply' _ _ _⟩
  have hC := L6000.carry hprefix le_rfl (fun i _ => by exact_mod_cast L6001.iterate_pos hm i)
  rw [Real.one_rpow, mul_one] at hC
  gcongr

theorem hstep_nonneg (m n : ℕ) : 0 ≤ hstep m n := by
  unfold hstep L11424.seriesG
  rw [L11424.blockB_eq]
  push_cast
  positivity

theorem gam_zero (m : ℕ) : gam m 0 = m := by
  simp [gam, L11424.seriesY, L11424.blockX, L11424.blockO, oddSteps]

theorem gam_succ (m n : ℕ) : gam m (n + 1) = gam m n + hstep m n := by
  have h := congrArg (Rat.cast : ℚ → ℝ) (L11424.seriesY_succ m n)
  push_cast at h
  unfold gam hstep
  rw [pow_succ]
  linear_combination (16 : ℝ) ^ n * h

theorem gam_eq_sum (m n : ℕ) : gam m n = m + ∑ i ∈ Finset.range n, hstep m i := by
  induction n with
  | zero => simp [gam_zero]
  | succ n ih => rw [gam_succ, ih, Finset.sum_range_succ]; ring

theorem lam_mul_gam (m j : ℕ) : lam m j * gam m j = L11424.blockX m j := by
  unfold lam gam L11424.seriesY
  push_cast
  field_simp

/-! ## The literal word of the survivor and claims L12949, L11424 -/

theorem count_eq (m t : ℕ) :
    ((List.range t).map (L11424.pbit m)).count true = oddSteps m t := by
  induction t with
  | zero => simp [oddSteps]
  | succ t ih =>
    rw [List.range_succ, List.map_append, List.count_append, ih]
    simp only [oddSteps, Finset.sum_range_succ, L11424.parityVec_eq] at ih ⊢
    cases hb : L11424.pbit m t <;> simp [List.count_cons, hb]

theorem carry4 : ∀ a b c d : Bool,
    L12949.carry [a, b, c, d] = L11424.carry (a, b, c, d) := by
  decide

theorem blockCarry_eq (m n : ℕ) :
    L12949.blockCarry (L11424.pbit m) n = L11424.carry (L11424.word m n) := by
  unfold L12949.blockCarry L12949.blockBits L11424.word
  simp only [List.range_succ, List.range_zero, List.nil_append]
  exact carry4 _ _ _ _

theorem seriesH_eq (m n : ℕ) :
    L12949.seriesH (L11424.pbit m) n = 16 ^ n * L11424.seriesG m n := by
  unfold L12949.seriesH L11424.seriesG
  rw [blockCarry_eq, L11424.blockB_eq]
  unfold L12949.oddCount
  rw [count_eq]
  unfold L11424.blockO
  push_cast
  ring

theorem seriesG_eq (m : ℕ) :
    L12949.seriesG (L11424.pbit m) = PowerSeries.mk (L11424.seriesG m) := by
  ext n
  simp only [L12949.seriesG, PowerSeries.coeff_mk, seriesH_eq]
  rw [← mul_assoc, ← mul_pow, inv_mul_cancel₀ (by norm_num), one_pow, one_mul]

theorem seriesH_cast (m n : ℕ) : ((L12949.seriesH (L11424.pbit m) n : ℚ) : ℝ) = hstep m n := by
  rw [seriesH_eq]; unfold hstep; push_cast; ring

theorem gammaSeq_eq (m n : ℕ) : L12949.gammaSeq (L11424.pbit m) (m : ℝ) n = gam m n := by
  unfold L12949.gammaSeq
  rw [gam_eq_sum]
  simp only [seriesH_cast]

theorem sigma_top {m : ℕ} (hs : IsSurvivor m) : L11424.sigma m = ⊤ := by
  unfold L11424.sigma
  rw [dif_neg]
  push Not
  intro u _
  have h1 := hs.2 u
  unfold coefficient at h1
  have h2 : ((1 : ℚ) : ℝ) ≤ (((3 : ℚ) ^ oddSteps m u / 2 ^ u : ℚ) : ℝ) := by
    push_cast; exact h1
  exact Rat.cast_le.mp h2

theorem rat_of_finite (g : ℕ → ℚ) (N : ℕ) (h : ∀ n, N < n → g n = 0) :
    L11424.IsRationalSeries (PowerSeries.mk g) := by
  refine ⟨∑ k ∈ Finset.range (N + 1), Polynomial.monomial k (g k), 1, one_ne_zero, ?_⟩
  ext n
  simp only [Polynomial.coe_one, one_mul, PowerSeries.coeff_mk, Polynomial.coeff_coe,
    Polynomial.finsetSum_coeff, Polynomial.coeff_monomial]
  by_cases hn : n ≤ N
  · rw [Finset.sum_eq_single n]
    · simp
    · intro k _ hk; simp [hk]
    · intro hn'; exact absurd (Finset.mem_range.mpr (by omega)) hn'
  · rw [h n (by omega)]
    refine (Finset.sum_eq_zero (fun k hk => ?_)).symm
    have : k ≠ n := by have := Finset.mem_range.mp hk; omega
    simp [this]

theorem conserved_false {m : ℕ} (hs : IsSurvivor m) {b : ℕ → ℝ} (hb : IsConserved m b) :
    False := by
  have hm := hs.1
  have hmono : Monotone (gam m) :=
    monotone_nat_of_le_succ (fun n => by rw [gam_succ]; linarith [hstep_nonneg m n])
  have hbdd : BddAbove (Set.range (gam m)) :=
    ⟨_, by rintro _ ⟨n, rfl⟩; exact gam_le hs n⟩
  have hlim := tendsto_atTop_ciSup hmono hbdd
  have hΓ : 0 < ⨆ n, gam m n := by
    refine lt_of_lt_of_le ?_ (le_ciSup hbdd 0)
    rw [gam_zero]; exact_mod_cast hm
  have hnon := (L11424.claim m hm (sigma_top hs)).2
  have hinf : {n | L12949.seriesH (L11424.pbit m) n ≠ 0}.Infinite := by
    intro hfin
    apply hnon
    obtain ⟨N, hN⟩ := hfin.bddAbove
    refine rat_of_finite _ N (fun n hn => ?_)
    by_contra hne
    have h16 : L12949.seriesH (L11424.pbit m) n ≠ 0 := by
      rw [seriesH_eq]; exact mul_ne_zero (by positivity) hne
    exact absurd (hN h16) (by omega)
  have hsymm : ∀ (σ : Equiv.Perm (Fin 1)) (J : Fin 1 → ℕ),
      (fun J : Fin 1 → ℕ => b (J 0)) (J ∘ σ) = (fun J : Fin 1 → ℕ => b (J 0)) J := by
    intro σ J
    have : σ = 1 := Subsingleton.elim _ _
    subst this; simp
  have hsumm : Summable (fun J : Fin 1 → ℕ => |b (J 0)|) :=
    (Equiv.funUnique (Fin 1) ℕ).summable_iff.mpr hb.1
  have hcons : ∀ n : ℕ, ∑' J : Fin 1 → ℕ, b (J 0) *
      ∏ l, L12949.gammaSeq (L11424.pbit m) (m : ℝ) (n + J l) = 1 := by
    intro n
    have := (Equiv.funUnique (Fin 1) ℕ).tsum_eq (fun j => b j * gam m (n + j))
    simp only [gammaSeq_eq, Finset.univ_unique, Finset.prod_singleton]
    rw [← hb.2 n, ← this]
    rfl
  have hrat := L12949.claim (L11424.pbit m) (m : ℝ) _ hinf
    (by simpa [← funext (gammaSeq_eq m)] using hlim) hΓ 1 le_rfl (fun J => b (J 0)) hsymm hsumm hcons
  rw [seriesG_eq] at hrat
  exact hnon hrat

/-! ## From a bounded tight family to a conserved functional -/

theorem beta_zero {m h : ℕ} {c : ℕ → ℤ} (hr : IsRelation m h c) :
    ∃ N : ℕ, ∀ j, N ≤ j → beta m c j = 0 := by
  obtain ⟨N, hN⟩ := hr.1
  exact ⟨N, fun j hj => by simp [beta, hN j hj]⟩

theorem beta_source {m h : ℕ} {c : ℕ → ℤ} (hr : IsRelation m h c) :
    ∑' j, beta m c j * gam m j = 1 := by
  have key : ∀ j, beta m c j * gam m j = (c j : ℝ) * (L11424.blockX m j : ℝ) / source m c := by
    intro j
    unfold beta
    rw [div_mul_eq_mul_div, mul_assoc, lam_mul_gam]
  simp_rw [key]
  rw [tsum_div_const]
  exact div_self hr.2.1

theorem beta_row {m h : ℕ} {c : ℕ → ℤ} (hr : IsRelation m h c) {i : ℕ} (hi : i < h) :
    ∑' j, beta m c j * hstep m (i + j) = 0 := by
  have key : ∀ j, beta m c j * hstep m (i + j) =
      (c j : ℝ) * lam m j * hstep m (i + j) / source m c := fun j => by
    unfold beta; ring
  simp_rw [key]
  rw [tsum_div_const, hr.2.2 i hi, zero_div]

theorem gam_nonneg (m n : ℕ) : 0 ≤ gam m n := by
  rw [gam_eq_sum]
  exact add_nonneg (Nat.cast_nonneg m) (Finset.sum_nonneg (fun i _ => hstep_nonneg m i))

theorem hstep_le {m : ℕ} (hs : IsSurvivor m) (n : ℕ) :
    hstep m n ≤ m * Real.exp (L6000.reciprocalConst / 3) := by
  have h1 := gam_le hs (n + 1)
  rw [gam_succ] at h1
  linarith [gam_nonneg m n]

theorem conserved_of_boundedTight {m : ℕ} (hs : IsSurvivor m) {R : Set (ℕ × (ℕ → ℤ))}
    (hR : IsFamily m R) (hbt : BoundedTight m R) : ∃ b : ℕ → ℝ, IsConserved m b := by
  choose r hrR hrH using hR.2
  obtain ⟨C, hC⟩ := hbt.1
  obtain ⟨β, φ, hφ, hasum, hlim⟩ := exists_limit (fun k j => beta m (r k).2 j) C
    (fun k => beta_zero (hR.1 _ (hrR k)))
    (fun k => hC _ (hrR k)) (fun ε hε => by
      obtain ⟨J, hJ⟩ := hbt.2 ε hε
      exact ⟨J, fun k => hJ _ (hrR k)⟩)
  set B := (m : ℝ) * Real.exp (L6000.reciprocalConst / 3) with hB
  refine ⟨β, hasum, fun n => ?_⟩
  induction n with
  | zero =>
    have hg : ∀ j, |gam m (0 + j)| ≤ B := fun j => by
      rw [abs_of_nonneg (gam_nonneg _ _)]; exact gam_le hs _
    refine tendsto_nhds_unique (hlim _ B hg) (tendsto_const_nhds.congr (fun k => ?_))
    simp only [zero_add]
    exact (beta_source (hR.1 _ (hrR (φ k)))).symm
  | succ n ih =>
    have hg : ∀ j, |gam m (n + j)| ≤ B := fun j => by
      rw [abs_of_nonneg (gam_nonneg _ _)]; exact gam_le hs _
    have hh : ∀ j, |hstep m (n + j)| ≤ B := fun j => by
      rw [abs_of_nonneg (hstep_nonneg _ _)]; exact hstep_le hs _
    have hrow : ∑' j, β j * hstep m (n + j) = 0 := by
      refine tendsto_nhds_unique (hlim _ B hh) (tendsto_const_nhds.congr' ?_)
      filter_upwards [eventually_gt_atTop n] with k hk
      exact (beta_row (hR.1 _ (hrR (φ k))) (lt_of_lt_of_le hk
        ((hφ.id_le k).trans (hrH _)))).symm
    have e : ∀ j, β j * gam m (n + 1 + j) = β j * gam m (n + j) + β j * hstep m (n + j) := by
      intro j
      rw [show n + 1 + j = (n + j) + 1 by ring, gam_succ]; ring
    simp_rw [e]
    rw [Summable.tsum_add (mul_bdd_summable hasum.of_abs hg) (mul_bdd_summable hasum.of_abs hh),
      ih, hrow, add_zero]

/-! ## Moments and Hilbert costs imply tightness -/

theorem abs_beta_summable {m h : ℕ} {c : ℕ → ℤ} (hr : IsRelation m h c) :
    Summable (fun j => |beta m c j|) := by
  obtain ⟨N, hN⟩ := beta_zero hr
  exact fin_summable (N := N) (fun j hj => by simp [hN j hj])

theorem moment_boundedTight {m : ℕ} {R : Set (ℕ × (ℕ → ℤ))} (hR : IsFamily m R) {w : ℕ → ℝ}
    (hw1 : ∀ j, 1 ≤ w j) (hwt : Tendsto w atTop atTop) (hmom : HasMoment m R w) :
    BoundedTight m R := by
  obtain ⟨C, hC⟩ := hmom
  have hs2 : ∀ r ∈ R, Summable (fun j => |beta m r.2 j| * w j) := fun r hr => by
    obtain ⟨N, hN⟩ := beta_zero (hR.1 r hr)
    exact fin_summable (N := N) (fun j hj => by simp [hN j hj])
  have hle : ∀ r ∈ R, ∑' j, |beta m r.2 j| ≤ ∑' j, |beta m r.2 j| * w j := fun r hr =>
    Summable.tsum_le_tsum (fun j => le_mul_of_one_le_right (abs_nonneg _) (hw1 j))
      (abs_beta_summable (hR.1 r hr)) (hs2 r hr)
  have hC0 : 0 ≤ C := by
    obtain ⟨r, hr, -⟩ := hR.2 0
    exact (tsum_nonneg (fun j => abs_nonneg _)).trans ((hle r hr).trans (hC r hr))
  refine ⟨⟨C, fun r hr => (hle r hr).trans (hC r hr)⟩, fun ε hε => ?_⟩
  obtain ⟨J, hJ⟩ := eventually_atTop.1 (hwt.eventually_ge_atTop ((C + 1) / ε))
  refine ⟨J, fun r hr => ?_⟩
  have hCe : 0 < ε / (C + 1) := by positivity
  calc ∑' j, (if J ≤ j then |beta m r.2 j| else 0)
      ≤ ∑' j, ε / (C + 1) * (|beta m r.2 j| * w j) := by
        refine Summable.tsum_le_tsum (fun j => ?_) (tail_summable (abs_beta_summable (hR.1 r hr)) J)
          ((hs2 r hr).mul_left _)
        by_cases hj : J ≤ j
        · simp only [hj, ite_true]
          have hw := hJ j hj
          have : 1 ≤ ε / (C + 1) * w j := by
            rw [div_mul_eq_mul_div, le_div_iff₀ (by positivity)]
            rw [div_le_iff₀ hε] at hw
            nlinarith
          nlinarith [abs_nonneg (beta m r.2 j)]
        · simp only [hj, ite_false]
          exact mul_nonneg hCe.le (mul_nonneg (abs_nonneg _) (by linarith [hw1 j]))
    _ = ε / (C + 1) * ∑' j, |beta m r.2 j| * w j := tsum_mul_left
    _ ≤ ε / (C + 1) * C := mul_le_mul_of_nonneg_left (hC r hr) hCe.le
    _ ≤ ε := by
        rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
        nlinarith

theorem cs_tail {g u : ℕ → ℝ} {N : ℕ} (hN : ∀ j, N ≤ j → g j = 0) (hu : ∀ j, 0 < u j)
    (hs : Summable fun j => (u j)⁻¹ ^ 2) (J : ℕ) :
    (∑' j, (if J ≤ j then |g j| else 0)) ^ 2 ≤
      (∑' j, (if J ≤ j then (u j)⁻¹ ^ 2 else 0)) * ∑' j, (u j * g j) ^ 2 := by
  rw [fin_tsum_eq (N := N) (fun j hj => by simp [hN j hj]),
    fin_tsum_eq (N := N) (g := fun j => (u j * g j) ^ 2) (fun j hj => by simp [hN j hj])]
  have hT : ∑ j ∈ Finset.range N, (if J ≤ j then (u j)⁻¹ ^ 2 else 0) ≤
      ∑' j, (if J ≤ j then (u j)⁻¹ ^ 2 else 0) :=
    (tail_summable hs J).sum_le_tsum _ (fun j _ => by split_ifs <;> positivity)
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq (Finset.range N)
    (fun j => if J ≤ j then (u j)⁻¹ else 0) (fun j => u j * |g j|)
  have e1 : ∀ j, (if J ≤ j then (u j)⁻¹ else 0) * (u j * |g j|) = if J ≤ j then |g j| else 0 := by
    intro j
    by_cases hj : J ≤ j
    · simp only [hj, ite_true]; have := (hu j).ne'; field_simp
    · simp [hj]
  have e2 : ∀ j, (if J ≤ j then (u j)⁻¹ else 0) ^ 2 = if J ≤ j then (u j)⁻¹ ^ 2 else 0 := by
    intro j; by_cases hj : J ≤ j <;> simp [hj]
  have e3 : ∀ j, (u j * |g j|) ^ 2 = (u j * g j) ^ 2 := by
    intro j; rw [mul_pow, mul_pow, sq_abs]
  simp only [e1, e2, e3] at hcs
  refine hcs.trans (mul_le_mul_of_nonneg_right hT (Finset.sum_nonneg (fun j _ => sq_nonneg _)))

theorem hilbert_boundedTight {m : ℕ} {R : Set (ℕ × (ℕ → ℤ))} (hR : IsFamily m R) {u : ℕ → ℝ}
    (hu : ∀ j, 0 < u j) (hs : Summable fun j => (u j)⁻¹ ^ 2) (hc : HasHilbertCost m R u) :
    BoundedTight m R := by
  obtain ⟨C, hC⟩ := hc
  set C' := max C 0 with hC'
  have hCC : ∀ r ∈ R, ∑' j, (u j * beta m r.2 j) ^ 2 ≤ C' := fun r hr =>
    (hC r hr).trans (le_max_left _ _)
  have hcs : ∀ r ∈ R, ∀ J, (∑' j, (if J ≤ j then |beta m r.2 j| else 0)) ^ 2 ≤
      (∑' j, (if J ≤ j then (u j)⁻¹ ^ 2 else 0)) * C' := fun r hr J => by
    obtain ⟨N, hN⟩ := beta_zero (hR.1 r hr)
    refine (cs_tail hN hu hs J).trans (mul_le_mul_of_nonneg_left (hCC r hr)
      (tsum_nonneg (fun j => by split_ifs <;> positivity)))
  refine ⟨⟨(∑' j, (u j)⁻¹ ^ 2) * C' + 1, fun r hr => ?_⟩, fun ε hε => ?_⟩
  · have h0 := hcs r hr 0
    simp only [Nat.zero_le, ite_true] at h0
    have hx : 0 ≤ ∑' j, |beta m r.2 j| := tsum_nonneg (fun j => abs_nonneg _)
    have hT0 : 0 ≤ ∑' j, ((u j)⁻¹) ^ 2 := tsum_nonneg (fun j => sq_nonneg _)
    have hC'0 : 0 ≤ C' := le_max_right _ _
    have hTC : 0 ≤ (∑' j, ((u j)⁻¹) ^ 2) * C' := mul_nonneg hT0 hC'0
    nlinarith [sq_nonneg (∑' j, |beta m r.2 j| - 1)]
  · obtain ⟨K, -, hK⟩ := L12949.tail_small hs (fun j => sq_nonneg _)
      (show 0 < ε ^ 2 / (C' + 1) by positivity)
    refine ⟨K + 1, fun r hr => ?_⟩
    have h1 := hcs r hr (K + 1)
    have hKj : ∀ j, (K + 1 ≤ j ↔ K < j) := fun j => Nat.succ_le_iff
    simp only [hKj] at h1 ⊢
    have hC'0 : 0 ≤ C' := le_max_right _ _
    have h2 : (∑' j, (if K < j then (u j)⁻¹ ^ 2 else 0)) * C' ≤ ε ^ 2 := by
      calc _ ≤ ε ^ 2 / (C' + 1) * C' :=
            mul_le_mul_of_nonneg_right hK.le hC'0
        _ ≤ ε ^ 2 := by
            rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
            nlinarith [sq_nonneg ε]
    by_contra hcon
    push Not at hcon
    have hx0 : 0 ≤ ∑' j, (if K < j then |beta m r.2 j| else 0) :=
      tsum_nonneg (fun j => by split_ifs <;> positivity)
    nlinarith

/-! ## The positive part -/

theorem not_boundedTight {m : ℕ} (hs : IsSurvivor m) {R : Set (ℕ × (ℕ → ℤ))}
    (hR : IsFamily m R) : ¬ BoundedTight m R := fun h =>
  let ⟨_, hb⟩ := conserved_of_boundedTight hs hR h
  conserved_false hs hb

theorem summable_succ_sq : Summable (fun j : ℕ => (((j : ℝ) + 1)⁻¹) ^ 2) := by
  have := (summable_nat_add_iff 1).2 (Real.summable_nat_pow_inv.2 (by norm_num : 1 < 2))
  simpa [inv_pow] using this

theorem positive_part : ∀ m : ℕ, IsSurvivor m → ∀ R : Set (ℕ × (ℕ → ℤ)), IsFamily m R →
    (BoundedTight m R → ∃ b : ℕ → ℝ, IsConserved m b) ∧
    ¬ BoundedTight m R ∧
    (∀ w : ℕ → ℝ, (∀ j, 1 ≤ w j) → Tendsto w atTop atTop → ¬ HasMoment m R w) ∧
    (∀ u : ℕ → ℝ, (∀ j, 0 < u j) → Summable (fun j => (u j)⁻¹ ^ 2) →
      ¬ HasHilbertCost m R u) ∧
    ¬ HasHilbertCost m R (fun j => (j : ℝ) + 1) := by
  intro m hs R hR
  refine ⟨conserved_of_boundedTight hs hR, not_boundedTight hs hR,
    fun w hw1 hwt hmom => not_boundedTight hs hR (moment_boundedTight hR hw1 hwt hmom),
    fun u hu hsu hc => not_boundedTight hs hR (hilbert_boundedTight hR hu hsu hc),
    fun hc => not_boundedTight hs hR
      (hilbert_boundedTight hR (fun j => by positivity) summable_succ_sq hc)⟩

/-! ## Part II: exact costs with infimum zero -/

theorem sum_range_ext {g : ℕ → ℝ} {N M : ℕ} (hNM : N ≤ M) (h : ∀ j, N ≤ j → g j = 0) :
    ∑ j ∈ Finset.range M, g j = ∑ j ∈ Finset.range N, g j :=
  (Finset.sum_subset (Finset.range_mono hNM) (fun j _ hj => h j (by simpa using hj))).symm

/-- the cost of a small correction on a fixed finite set is small -/
theorem small_correction {h N : ℕ} (u : ℕ → ℝ) (δ : Fin (h + 1) → ℕ → ℝ) {ε : ℝ} (hε : 0 < ε) :
    ∃ ρ : ℝ, 0 < ρ ∧ ∀ y : Fin (h + 1) → ℝ, (∀ k, |y k| ≤ ρ / 2) →
      ∑ j ∈ Finset.range N, u j ^ 2 * (∑ k, y k * δ k j) ^ 2 < ε := by
  have hc : Continuous (fun y : Fin (h + 1) → ℝ =>
      ∑ j ∈ Finset.range N, u j ^ 2 * (∑ k, y k * δ k j) ^ 2) := by fun_prop
  have h0 : (∑ j ∈ Finset.range N, u j ^ 2 * (∑ k, (0 : Fin (h + 1) → ℝ) k * δ k j) ^ 2) = 0 := by
    simp
  obtain ⟨ρ, hρ, hball⟩ := Metric.continuous_iff.1 hc 0 ε hε
  refine ⟨ρ, hρ, fun y hy => ?_⟩
  have hd : dist y 0 < ρ := by
    rw [dist_pi_lt_iff hρ]
    intro k
    rw [Real.dist_eq, Pi.zero_apply, sub_zero]
    linarith [hy k]
  have := hball y hd
  rw [Real.dist_eq, h0, sub_zero] at this
  exact (le_abs_self _).trans_lt this


/-- the normalizing constant of the bump `Z = sum_(j in [J,K]) Gamma_j^2 / u_j^2` -/
noncomputable def Zs (Γ u : ℕ → ℝ) (J K : ℕ) : ℝ :=
  ∑ j ∈ Finset.Ico J (K + 1), Γ j ^ 2 / u j ^ 2

/-- the bump `beta_j = Gamma_j / (u_j^2 Z)` on `[J, K]` -/
noncomputable def bump (Γ u : ℕ → ℝ) (J K j : ℕ) : ℝ :=
  if j ∈ Finset.Ico J (K + 1) then Γ j / (u j ^ 2 * Zs Γ u J K) else 0

theorem sum_bump (Γ u : ℕ → ℝ) (J K M : ℕ) (hM : K + 1 ≤ M) (g : ℕ → ℝ) :
    ∑ j ∈ Finset.range M, bump Γ u J K j * g j =
      ∑ j ∈ Finset.Ico J (K + 1), Γ j / (u j ^ 2 * Zs Γ u J K) * g j := by
  have : ∀ j, bump Γ u J K j * g j =
      if j ∈ Finset.Ico J (K + 1) then Γ j / (u j ^ 2 * Zs Γ u J K) * g j else 0 := by
    intro j; unfold bump; split_ifs <;> simp
  simp_rw [this]
  rw [Finset.sum_ite_mem, Finset.inter_eq_right.2]
  intro j hj
  rw [Finset.mem_Ico] at hj
  exact Finset.mem_range.2 (by omega)

theorem bump_source {Γ u : ℕ → ℝ} {J K M : ℕ} (hM : K + 1 ≤ M) (hu : ∀ j, 0 < u j)
    (hZ : 0 < Zs Γ u J K) : ∑ j ∈ Finset.range M, bump Γ u J K j * Γ j = 1 := by
  rw [sum_bump Γ u J K M hM]
  have : ∀ j ∈ Finset.Ico J (K + 1), Γ j / (u j ^ 2 * Zs Γ u J K) * Γ j =
      (Γ j ^ 2 / u j ^ 2) / Zs Γ u J K := by
    intro j _
    have := (hu j).ne'
    field_simp
  rw [Finset.sum_congr rfl this, ← Finset.sum_div]
  exact div_self hZ.ne'

theorem bump_cost {Γ u : ℕ → ℝ} {J K M : ℕ} (hM : K + 1 ≤ M) (hu : ∀ j, 0 < u j)
    (hZ : 0 < Zs Γ u J K) :
    ∑ j ∈ Finset.range M, u j ^ 2 * bump Γ u J K j ^ 2 = 1 / Zs Γ u J K := by
  have h1 : ∀ j, u j ^ 2 * bump Γ u J K j ^ 2 = bump Γ u J K j * (u j ^ 2 * bump Γ u J K j) := by
    intro j; ring
  simp_rw [h1]
  rw [sum_bump Γ u J K M hM]
  have : ∀ j ∈ Finset.Ico J (K + 1), Γ j / (u j ^ 2 * Zs Γ u J K) *
      (u j ^ 2 * bump Γ u J K j) = (Γ j ^ 2 / u j ^ 2) / Zs Γ u J K ^ 2 := by
    intro j hj
    have := (hu j).ne'
    unfold bump
    rw [if_pos hj]
    field_simp
  rw [Finset.sum_congr rfl this, ← Finset.sum_div]
  have hZ' := hZ.ne'
  unfold Zs at hZ' ⊢
  field_simp

theorem bump_pair {Γ u g : ℕ → ℝ} {J K M : ℕ} {r : ℝ} (hM : K + 1 ≤ M) (hu : ∀ j, 0 < u j)
    (hΓ : ∀ j, 1 ≤ Γ j) (hZ : 0 < Zs Γ u J K) (hg0 : ∀ j, 0 ≤ g j)
    (hg : ∀ j ∈ Finset.Ico J (K + 1), g j ≤ r) :
    0 ≤ ∑ j ∈ Finset.range M, bump Γ u J K j * g j ∧
      ∑ j ∈ Finset.range M, bump Γ u J K j * g j ≤ r := by
  rw [sum_bump Γ u J K M hM]
  have hpos : ∀ j, 0 < Γ j := fun j => lt_of_lt_of_le one_pos (hΓ j)
  constructor
  · exact Finset.sum_nonneg (fun j _ => mul_nonneg (div_nonneg (hpos j).le
      (mul_nonneg (sq_nonneg _) hZ.le)) (hg0 j))
  · calc ∑ j ∈ Finset.Ico J (K + 1), Γ j / (u j ^ 2 * Zs Γ u J K) * g j
        ≤ ∑ j ∈ Finset.Ico J (K + 1), (Γ j ^ 2 / u j ^ 2) / Zs Γ u J K * r := by
          refine Finset.sum_le_sum (fun j hj => ?_)
          have h1 : Γ j / (u j ^ 2 * Zs Γ u J K) ≤ (Γ j ^ 2 / u j ^ 2) / Zs Γ u J K := by
            rw [div_div]
            have := hu j
            gcongr
            nlinarith [hΓ j]
          calc Γ j / (u j ^ 2 * Zs Γ u J K) * g j ≤
              (Γ j ^ 2 / u j ^ 2) / Zs Γ u J K * g j :=
                mul_le_mul_of_nonneg_right h1 (hg0 j)
            _ ≤ _ := mul_le_mul_of_nonneg_left (hg j hj)
                (div_nonneg (div_nonneg (sq_nonneg _) (sq_nonneg _)) hZ.le)
      _ = r := by
          rw [← Finset.sum_mul, ← Finset.sum_div]
          unfold Zs
          have := hZ.ne'
          unfold Zs at this
          field_simp


theorem corr_pair {h : ℕ} (δ : Fin (h + 1) → ℕ → ℝ) (y : Fin (h + 1) → ℝ) (f : ℕ → ℝ) (M : ℕ) :
    ∑ j ∈ Finset.range M, (∑ k, y k * δ k j) * f j =
      ∑ k, y k * ∑ j ∈ Finset.range M, δ k j * f j := by
  simp only [Finset.sum_mul, Finset.mul_sum, mul_assoc]
  exact Finset.sum_comm

theorem approx_zero {Γ a u : ℕ → ℝ} {h N : ℕ}
    (hΓ : ∀ j, 1 ≤ Γ j) (ha0 : ∀ n, 0 ≤ a n) (hat : Tendsto a atTop (𝓝 0))
    (hu : ∀ j, 0 < u j) (hdiv : ¬ Summable fun j => (u j)⁻¹ ^ 2)
    (δ : Fin (h + 1) → ℕ → ℝ) (hδN : ∀ k j, N ≤ j → δ k j = 0)
    (hδs : ∀ k, ∑ j ∈ Finset.range N, δ k j * Γ j = if k = 0 then 1 else 0)
    (hδr : ∀ k : Fin (h + 1), ∀ i, i < h →
      ∑ j ∈ Finset.range N, δ k j * a (i + j) = if k.val = i + 1 then 1 else 0)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ β : ℕ → ℝ, (∃ M, ∀ j, M ≤ j → β j = 0) ∧ ∑' j, β j * Γ j = 1 ∧
      (∀ i < h, ∑' j, β j * a (i + j) = 0) ∧ ∑' j, (u j * β j) ^ 2 < ε := by
  obtain ⟨ρ, hρ, hsmall⟩ := small_correction (N := N) u δ (ε := ε / 4) (by positivity)
  obtain ⟨J, hJ⟩ := (Metric.tendsto_atTop.1 hat) (ρ / 2) (by positivity)
  have hdiv' := (not_summable_iff_tendsto_nat_atTop_of_nonneg
    (fun j => by positivity)).1 hdiv
  obtain ⟨K, hK⟩ := ((tendsto_atTop.1 hdiv') (4 / ε + ∑ j ∈ Finset.range J, (u j)⁻¹ ^ 2 + 1)).exists
  have hJK : J ≤ K + 1 := by
    by_contra hlt
    push Not at hlt
    have h1 : ∑ j ∈ Finset.range K, (u j)⁻¹ ^ 2 ≤ ∑ j ∈ Finset.range J, (u j)⁻¹ ^ 2 :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono (by omega))
        (fun j _ _ => by positivity)
    have : 0 ≤ 4 / ε := by positivity
    linarith
  have hZ : 4 / ε < Zs Γ u J K := by
    have h1 : ∑ j ∈ Finset.Ico J (K + 1), (u j)⁻¹ ^ 2 ≤ Zs Γ u J K := by
      unfold Zs
      refine Finset.sum_le_sum (fun j _ => ?_)
      rw [inv_pow, ← one_div]
      have := hu j
      gcongr
      nlinarith [hΓ j]
    have h2 : ∑ j ∈ Finset.Ico J (K + 1), (u j)⁻¹ ^ 2 =
        ∑ j ∈ Finset.range (K + 1), (u j)⁻¹ ^ 2 - ∑ j ∈ Finset.range J, (u j)⁻¹ ^ 2 :=
      Finset.sum_Ico_eq_sub _ hJK
    have h3 : ∑ j ∈ Finset.range K, (u j)⁻¹ ^ 2 ≤ ∑ j ∈ Finset.range (K + 1), (u j)⁻¹ ^ 2 :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono (by omega))
        (fun j _ _ => by positivity)
    linarith
  have hZpos : 0 < Zs Γ u J K := lt_trans (by positivity) hZ
  set M := N + K + 1 with hM
  have hMK : K + 1 ≤ M := by omega
  have hMN : N ≤ M := by omega
  set res : ℕ → ℝ := fun i => ∑ j ∈ Finset.range M, bump Γ u J K j * a (i + j) with hres
  have hres' : ∀ i, 0 ≤ res i ∧ res i ≤ ρ / 2 := by
    intro i
    refine bump_pair hMK hu hΓ hZpos (fun j => ha0 _) (fun j hj => ?_)
    have := hJ (i + j) (by have := (Finset.mem_Ico.1 hj).1; omega)
    rw [Real.dist_eq, sub_zero] at this
    exact (le_abs_self _).trans this.le
  set y : Fin (h + 1) → ℝ := fun k => if k.val = 0 then 0 else -res (k.val - 1) with hy
  have hy' : ∀ k, |y k| ≤ ρ / 2 := by
    intro k
    simp only [hy]
    split_ifs
    · simp; positivity
    · rw [abs_neg, abs_of_nonneg (hres' _).1]; exact (hres' _).2
  set E : ℕ → ℝ := fun j => ∑ k, y k * δ k j with hE
  have hEN : ∀ j, N ≤ j → E j = 0 := fun j hj => by simp [hE, hδN _ j hj]
  have hbump0 : ∀ j, M ≤ j → bump Γ u J K j = 0 := fun j hj => by
    unfold bump
    rw [if_neg]
    intro hmem
    have := (Finset.mem_Ico.1 hmem).2
    omega
  have hβM : ∀ j, M ≤ j → bump Γ u J K j + E j = 0 := fun j hj => by
    rw [hbump0 j hj, hEN j (by omega), add_zero]
  refine ⟨fun j => bump Γ u J K j + E j, ⟨M, hβM⟩, ?_, ?_, ?_⟩
  · -- the source
    rw [fin_tsum_eq (N := M) (fun j hj => by simp [hβM j hj])]
    simp only [add_mul, Finset.sum_add_distrib]
    rw [bump_source hMK hu hZpos]
    simp only [hE]
    rw [corr_pair]
    have : ∀ k, ∑ j ∈ Finset.range M, δ k j * Γ j = if k = 0 then 1 else 0 := fun k => by
      rw [sum_range_ext (g := fun j => δ k j * Γ j) hMN (fun j hj => by simp [hδN k j hj])]
      exact hδs k
    simp only [this, mul_ite, mul_one, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
    simp [hy]
  · intro i hi
    rw [fin_tsum_eq (N := M) (fun j hj => by simp [hβM j hj])]
    simp only [add_mul, Finset.sum_add_distrib]
    simp only [hE]
    rw [corr_pair]
    have : ∀ k : Fin (h + 1), ∑ j ∈ Finset.range M, δ k j * a (i + j) =
        if k.val = i + 1 then 1 else 0 := fun k => by
      rw [sum_range_ext (g := fun j => δ k j * a (i + j)) hMN (fun j hj => by simp [hδN k j hj])]
      exact hδr k i hi
    simp only [this, mul_ite, mul_one, mul_zero]
    rw [Finset.sum_eq_single (⟨i + 1, by omega⟩ : Fin (h + 1))]
    · simp [hy, hres]
    · intro k _ hk
      have : k.val ≠ i + 1 := fun h' => hk (Fin.ext h')
      simp [this]
    · intro hmem; exact absurd (Finset.mem_univ _) hmem
  · rw [fin_tsum_eq (N := M) (fun j hj => by simp [hβM j hj])]
    have hZ' : 1 / Zs Γ u J K < ε / 4 := by
      rw [div_lt_iff₀ hZpos]
      have := (div_lt_iff₀ hε).1 hZ
      nlinarith
    have hE2 : ∑ j ∈ Finset.range M, u j ^ 2 * E j ^ 2 < ε / 4 := by
      rw [sum_range_ext (g := fun j => u j ^ 2 * E j ^ 2) hMN
        (fun j hj => by simp [hEN j hj])]
      exact hsmall y hy'
    calc ∑ j ∈ Finset.range M, (u j * (bump Γ u J K j + E j)) ^ 2
        ≤ ∑ j ∈ Finset.range M, (2 * (u j ^ 2 * bump Γ u J K j ^ 2) + 2 * (u j ^ 2 * E j ^ 2)) := by
          refine Finset.sum_le_sum (fun j _ => ?_)
          nlinarith [sq_nonneg (u j * (bump Γ u J K j - E j))]
      _ = 2 * (1 / Zs Γ u J K) + 2 * ∑ j ∈ Finset.range M, u j ^ 2 * E j ^ 2 := by
          rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, bump_cost hMK hu hZpos]
      _ < ε := by linarith


/-- the column of the source and the first `h` carry rows at index `j` -/
def column (Γ a : ℕ → ℝ) (h j : ℕ) : Fin (h + 1) → ℝ :=
  fun k => if k.val = 0 then Γ j else a (k.val - 1 + j)

theorem no_functional {Γ a : ℕ → ℝ} (h : ℕ)
    (hnorec : ∀ (D : ℕ) (q : ℕ → ℝ), (∃ i ≤ D, q i ≠ 0) →
      ¬ ∀ n, ∑ i ∈ Finset.range (D + 1), q i * a (n + i) = 0)
    (hΓ : ∀ j, Γ (j + 1) = Γ j + a j) (f : (Fin (h + 1) → ℝ) →ₗ[ℝ] ℝ)
    (hf : ∀ j, f (column Γ a h j) = 0) : f = 0 := by
  set d : Fin (h + 1) → ℝ := fun i => f (fun j => if i = j then 1 else 0) with hd
  have hfy : ∀ y : Fin (h + 1) → ℝ, f y = ∑ i, y i * d i := fun y => by
    rw [LinearMap.pi_apply_eq_sum_univ f y]; rfl
  set A : ℕ → ℝ := fun t => if ht : t < h then d ⟨t + 1, by omega⟩ else 0 with hA
  have hrel : ∀ n, d 0 * Γ n + ∑ i ∈ Finset.range h, A i * a (n + i) = 0 := by
    intro n
    have h1 := hf n
    rw [hfy, Fin.sum_univ_succ] at h1
    simp only [column, Fin.val_zero, ite_true, Fin.val_succ, Nat.succ_ne_zero, ite_false,
      Nat.add_sub_cancel] at h1
    rw [← Fin.sum_univ_eq_sum_range (fun i => A i * a (n + i)) h]
    have : ∀ i : Fin h, A i * a (n + i) = a (i + n) * d i.succ := by
      intro i
      simp only [hA, dif_pos i.isLt]
      rw [mul_comm, add_comm]
      rfl
    simp only [this]
    linarith
  by_contra hne
  have hex : ∃ k, d k ≠ 0 := by
    by_contra hall
    push Not at hall
    exact hne (LinearMap.ext (fun y => by rw [hfy]; simp [hall]))
  by_cases hd0 : d 0 = 0
  · obtain ⟨k, hk⟩ := hex
    have hk0 : k ≠ 0 := fun h0 => hk (h0 ▸ hd0)
    obtain ⟨i, rfl⟩ := Fin.exists_succ_eq.2 hk0
    refine hnorec h A ⟨i, by omega, ?_⟩ (fun n => ?_)
    · simp only [hA, dif_pos i.isLt]; exact hk
    · rw [Finset.sum_range_succ, hA]
      simp only [lt_irrefl, dif_neg, not_false_eq_true, zero_mul, add_zero]
      have := hrel n
      rw [hd0, zero_mul, zero_add] at this
      exact this
  · set q : ℕ → ℝ := fun t => (if t = 0 then d 0 else 0) + (if t = 0 then 0 else A (t - 1)) - A t
      with hq
    have hAh : A h = 0 := by simp [hA]
    have hsum1 : ∀ g : ℕ → ℝ, ∑ t ∈ Finset.range (h + 1), (if t = 0 then (0:ℝ) else A (t - 1)) * g t =
        ∑ i ∈ Finset.range h, A i * g (i + 1) := by
      intro g
      rw [Finset.sum_range_succ']
      simp
    have hsumA : ∀ g : ℕ → ℝ, ∑ t ∈ Finset.range (h + 1), A t * g t =
        ∑ i ∈ Finset.range h, A i * g i := by
      intro g
      rw [Finset.sum_range_succ, hAh]
      simp
    have hqsum : ∑ t ∈ Finset.range (h + 1), q t = d 0 := by
      have e1 := hsum1 (fun _ => 1)
      have e2 := hsumA (fun _ => 1)
      simp only [mul_one] at e1 e2
      simp only [hq, Finset.sum_sub_distrib, Finset.sum_add_distrib]
      rw [e1, e2, Finset.sum_range_succ']
      simp
    have hqrec : ∀ n, ∑ t ∈ Finset.range (h + 1), q t * a (n + t) = 0 := by
      intro n
      have e1 := hsum1 (fun t => a (n + t))
      have e2 := hsumA (fun t => a (n + t))
      have e3 : ∑ t ∈ Finset.range (h + 1), (if t = 0 then d 0 else 0) * a (n + t) = d 0 * a n := by
        rw [Finset.sum_range_succ']
        simp
      have h1 := hrel (n + 1)
      have h2 := hrel n
      have h3 := hΓ n
      simp only [hq, sub_mul, add_mul, Finset.sum_sub_distrib, Finset.sum_add_distrib]
      rw [e3, e1, e2]
      have e4 : ∑ i ∈ Finset.range h, A i * a (n + (i + 1)) =
          ∑ i ∈ Finset.range h, A i * a (n + 1 + i) :=
        Finset.sum_congr rfl (fun i _ => by rw [show n + 1 + i = n + (i + 1) by ring])
      rw [e4]
      linear_combination h1 - h2 - d 0 * h3
    refine hnorec h q ?_ hqrec
    by_contra hall
    push Not at hall
    have : ∑ t ∈ Finset.range (h + 1), q t = 0 :=
      Finset.sum_eq_zero (fun t ht => hall t (by have := Finset.mem_range.1 ht; omega))
    exact hd0 (by rw [← hqsum, this])


theorem exists_basis {Γ a : ℕ → ℝ} (h : ℕ)
    (hnorec : ∀ (D : ℕ) (q : ℕ → ℝ), (∃ i ≤ D, q i ≠ 0) →
      ¬ ∀ n, ∑ i ∈ Finset.range (D + 1), q i * a (n + i) = 0)
    (hΓ : ∀ j, Γ (j + 1) = Γ j + a j) :
    ∃ N : ℕ, ∃ δ : Fin (h + 1) → ℕ → ℝ, (∀ k j, N ≤ j → δ k j = 0) ∧
      (∀ k, ∑ j ∈ Finset.range N, δ k j * Γ j = if k = 0 then 1 else 0) ∧
      ∀ k : Fin (h + 1), ∀ i, i < h →
        ∑ j ∈ Finset.range N, δ k j * a (i + j) = if k.val = i + 1 then 1 else 0 := by
  have hspan : Submodule.span ℝ (Set.range (column Γ a h)) = ⊤ := by
    by_contra hne
    obtain ⟨f, hf0, hfle⟩ := Submodule.exists_le_ker_of_lt_top _ (lt_top_iff_ne_top.2 hne)
    exact hf0 (no_functional h hnorec hΓ f (fun j =>
      LinearMap.mem_ker.1 (hfle (Submodule.subset_span ⟨j, rfl⟩))))
  have hmem : ∀ k : Fin (h + 1), (Pi.single k (1 : ℝ) : Fin (h + 1) → ℝ) ∈
      Submodule.span ℝ (Set.range (column Γ a h)) := fun k => by
    rw [hspan]; exact Submodule.mem_top
  choose c hc using fun k => Finsupp.mem_span_range_iff_exists_finsupp.1 (hmem k)
  set N : ℕ := Finset.univ.sup (fun k => (c k).support.sup (fun j => j + 1)) with hN
  have hsupp : ∀ k, (c k).support ⊆ Finset.range N := by
    intro k j hj
    rw [Finset.mem_range]
    have h1 : j + 1 ≤ (c k).support.sup (fun j => j + 1) :=
      Finset.le_sup (f := fun j => j + 1) hj
    have h2 : (c k).support.sup (fun j => j + 1) ≤ N :=
      Finset.le_sup (f := fun k => (c k).support.sup (fun j => j + 1)) (Finset.mem_univ k)
    omega
  have hcomp : ∀ k m : Fin (h + 1), ∑ j ∈ Finset.range N, c k j * column Γ a h j m =
      if m = k then 1 else 0 := by
    intro k m
    have := congr_fun (hc k) m
    rw [Finsupp.sum_of_support_subset (c k) (hsupp k) _ (fun j _ => by simp)] at this
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.single_apply] at this
    exact this
  refine ⟨N, fun k j => c k j, fun k j hj => ?_, fun k => ?_, fun k i hi => ?_⟩
  · exact Finsupp.notMem_support_iff.1 (fun hmem' => by
      have := Finset.mem_range.1 (hsupp k hmem'); omega)
  · have := hcomp k 0
    simp only [column, Fin.val_zero, ite_true] at this
    rw [this]
    simp [eq_comm]
  · have := hcomp k ⟨i + 1, by omega⟩
    simp only [column, Nat.succ_ne_zero, ite_false, Nat.add_sub_cancel] at this
    rw [this]
    simp [Fin.ext_iff, eq_comm]


/-! ## An explicit nonrational literal word -/

section Word

open Classical

/-- the defect blocks: block `n` is a power of two -/
def IsDefect (n : ℕ) : Prop :=
  ∃ k : ℕ, n = 2 ^ k

/-- the word: every bit is odd except the first bit of each defect block -/
noncomputable def wbit (i : ℕ) : Bool :=
  if i % 4 = 0 ∧ IsDefect (i / 4) then false else true

theorem wbit_block (n r : ℕ) (hr : r < 4) :
    wbit (4 * n + r) = if r = 0 ∧ IsDefect n then false else true := by
  unfold wbit
  have h1 : (4 * n + r) % 4 = r := by omega
  have h2 : (4 * n + r) / 4 = n := by omega
  rw [h1, h2]

theorem blockBits_wbit (n : ℕ) :
    L12949.blockBits wbit n =
      if IsDefect n then [false, true, true, true] else [true, true, true, true] := by
  unfold L12949.blockBits
  rw [show List.range 4 = [0, 1, 2, 3] from rfl]
  simp only [List.map_cons, List.map_nil]
  rw [wbit_block n 0 (by norm_num), wbit_block n 1 (by norm_num), wbit_block n 2 (by norm_num),
    wbit_block n 3 (by norm_num)]
  by_cases hd : IsDefect n <;> simp [hd]

/-- the carry of a block -/
noncomputable def cblk (n : ℕ) : ℕ :=
  if IsDefect n then 38 else 65

/-- the number of odd steps of a block -/
noncomputable def oblk (n : ℕ) : ℕ :=
  if IsDefect n then 3 else 4

theorem blockCarry_wbit (n : ℕ) : L12949.blockCarry wbit n = cblk n := by
  unfold L12949.blockCarry cblk
  rw [blockBits_wbit]
  by_cases hd : IsDefect n <;> simp [hd, L12949.carry]

theorem oddCount_wbit_succ (n : ℕ) :
    L12949.oddCount wbit (n + 1) = L12949.oddCount wbit n + oblk n := by
  rw [L12949.oddCount_succ, blockBits_wbit]
  unfold oblk
  by_cases hd : IsDefect n <;> simp [hd]

theorem oddCount_wbit_zero : L12949.oddCount wbit 0 = 0 := by
  simp [L12949.oddCount]

theorem three_mul_le_oddCount (n : ℕ) : 3 * n ≤ L12949.oddCount wbit n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [oddCount_wbit_succ]
    unfold oblk
    split_ifs <;> omega

/-- the real sequence `h_n` of the word -/
noncomputable def aa (n : ℕ) : ℝ :=
  ((L12949.seriesH wbit n : ℚ) : ℝ)

theorem aa_eq (n : ℕ) :
    aa n = 16 ^ n * (cblk n : ℝ) / 3 ^ L12949.oddCount wbit (n + 1) := by
  unfold aa L12949.seriesH
  rw [blockCarry_wbit]
  push_cast
  ring

theorem cblk_pos (n : ℕ) : 0 < cblk n := by
  unfold cblk; split_ifs <;> norm_num

theorem aa_pos (n : ℕ) : 0 < aa n := by
  rw [aa_eq]
  have := cblk_pos n
  positivity

theorem aa_le (n : ℕ) : aa n ≤ 65 / 27 * (16 / 27) ^ n := by
  rw [aa_eq]
  have h1 : (cblk n : ℝ) ≤ 65 := by
    unfold cblk; split_ifs <;> norm_num
  have h2 : (27 : ℝ) ^ (n + 1) ≤ 3 ^ L12949.oddCount wbit (n + 1) := by
    rw [show (27 : ℝ) = 3 ^ 3 by norm_num, ← pow_mul]
    exact pow_le_pow_right₀ (by norm_num) (by have := three_mul_le_oddCount (n + 1); omega)
  have h3 : (0 : ℝ) < 27 ^ (n + 1) := by positivity
  calc (16 : ℝ) ^ n * (cblk n : ℝ) / 3 ^ L12949.oddCount wbit (n + 1)
      ≤ 16 ^ n * 65 / 27 ^ (n + 1) := by
        gcongr
    _ = 65 / 27 * (16 / 27) ^ n := by
        rw [div_pow, pow_succ]
        field_simp

theorem aa_summable : Summable aa :=
  Summable.of_nonneg_of_le (fun n => (aa_pos n).le) aa_le
    ((summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left _)


theorem aa_succ_normal {n : ℕ} (h0 : ¬ IsDefect n) (h1 : ¬ IsDefect (n + 1)) :
    aa (n + 1) = 16 / 81 * aa n := by
  have c0 : cblk n = 65 := by simp [cblk, h0]
  have c1 : cblk (n + 1) = 65 := by simp [cblk, h1]
  have o1 : oblk (n + 1) = 4 := by simp [oblk, h1]
  rw [aa_eq (n + 1), aa_eq n, oddCount_wbit_succ (n + 1), o1, c0, c1]
  push_cast
  rw [pow_add (3 : ℝ) _ 4, pow_succ (16 : ℝ) n]
  field_simp
  ring

theorem aa_succ_defect {n : ℕ} (h0 : ¬ IsDefect n) (h1 : IsDefect (n + 1)) :
    aa (n + 1) = 608 / 1755 * aa n := by
  have c0 : cblk n = 65 := by simp [cblk, h0]
  have c1 : cblk (n + 1) = 38 := by simp [cblk, h1]
  have o1 : oblk (n + 1) = 3 := by simp [oblk, h1]
  rw [aa_eq (n + 1), aa_eq n, oddCount_wbit_succ (n + 1), o1, c0, c1]
  push_cast
  rw [pow_add (3 : ℝ) _ 3, pow_succ (16 : ℝ) n]
  field_simp
  ring

theorem aa_geo (n m : ℕ) (hn : ∀ j, n ≤ j → j ≤ n + m → ¬ IsDefect j) :
    ∀ i ≤ m, aa (n + i) = (16 / 81) ^ i * aa n := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hi
    rw [← add_assoc, aa_succ_normal (hn _ (by omega) (by omega)) (hn _ (by omega) (by omega)),
      ih (by omega), pow_succ]
    ring

theorem norec_eventual (K D : ℕ) (q : ℕ → ℝ) (hD : q D ≠ 0) :
    ¬ ∀ n, K ≤ n → ∑ i ∈ Finset.range (D + 1), q i * aa (n + i) = 0 := by
  intro hrec
  set p : ℕ := 2 ^ (2 * (K + D + 2)) with hp
  have hp1 : 2 * (K + D + 2) < p := Nat.lt_two_pow_self
  have hnd : ∀ j, p - D - 1 ≤ j → j < p → ¬ IsDefect j := by
    rintro j hj1 hj2 ⟨l, rfl⟩
    by_cases hl : l < 2 * (K + D + 2)
    · have : 2 ^ (l + 1) ≤ p := Nat.pow_le_pow_right (by norm_num) hl
      rw [pow_succ] at this
      omega
    · have : p ≤ 2 ^ l := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega
  have hpd : IsDefect p := ⟨_, rfl⟩
  set n0 : ℕ := p - 1 - D with hn0
  have hgeo0 := aa_geo n0 D (fun j h1 h2 => hnd j (by omega) (by omega))
  have E1 : ∑ i ∈ Finset.range (D + 1), q i * (16 / 81) ^ i = 0 := by
    have := hrec n0 (by omega)
    rw [Finset.sum_congr rfl (fun i hi => by
      rw [hgeo0 i (by have := Finset.mem_range.1 hi; omega)])] at this
    have h2 : (∑ i ∈ Finset.range (D + 1), q i * (16 / 81) ^ i) * aa n0 = 0 := by
      rw [Finset.sum_mul]
      rw [← this]
      exact Finset.sum_congr rfl (fun i _ => by ring)
    exact (mul_eq_zero.1 h2).resolve_right (aa_pos n0).ne'
  rcases D with _ | D'
  · simp at E1
    exact hD E1
  · set n1 : ℕ := n0 + 1 with hn1
    have hgeo1 := aa_geo n1 D' (fun j h1 h2 => hnd j (by omega) (by omega))
    have hlast : aa (n1 + (D' + 1)) = 608 / 1755 * ((16 / 81) ^ D' * aa n1) := by
      have e1 : n1 + (D' + 1) = (n1 + D') + 1 := by ring
      rw [e1, aa_succ_defect (hnd _ (by omega) (by omega)) (by
        rw [show n1 + D' + 1 = p by omega]; exact hpd), hgeo1 D' le_rfl]
    have E2 := hrec n1 (by omega)
    rw [Finset.sum_range_succ, Finset.sum_congr rfl (fun i hi => by
      rw [hgeo1 i (by have := Finset.mem_range.1 hi; omega)]), hlast] at E2
    rw [Finset.sum_range_succ] at E1
    have h3 : (∑ i ∈ Finset.range (D' + 1), q i * (16 / 81) ^ i +
        q (D' + 1) * (608 / 1755 * (16 / 81) ^ D')) * aa n1 = 0 := by
      rw [add_mul, Finset.sum_mul]
      rw [← E2]
      congr 1
      · exact Finset.sum_congr rfl (fun i _ => by ring)
      · ring
    have h4 := (mul_eq_zero.1 h3).resolve_right (aa_pos n1).ne'
    rw [pow_succ] at E1
    have h5 : q (D' + 1) * ((16 / 81) ^ D' * (608 / 1755 - 16 / 81)) = 0 := by
      linear_combination h4 - E1
    rcases mul_eq_zero.1 h5 with h6 | h6
    · exact hD h6
    · have : (16 / 81 : ℝ) ^ D' ≠ 0 := by positivity
      rcases mul_eq_zero.1 h6 with h7 | h7
      · exact this h7
      · norm_num at h7


theorem norec (D : ℕ) (q : ℕ → ℝ) (hq : ∃ i ≤ D, q i ≠ 0) :
    ¬ ∀ n, ∑ i ∈ Finset.range (D + 1), q i * aa (n + i) = 0 := by
  obtain ⟨i0, hi0, hq0⟩ := hq
  set D' := Nat.findGreatest (fun i => q i ≠ 0) D with hD'
  have h1 : q D' ≠ 0 := Nat.findGreatest_spec (P := fun i => q i ≠ 0) hi0 hq0
  have h2 : D' ≤ D := Nat.findGreatest_le D
  have h3 : ∀ i, D' < i → i ≤ D → q i = 0 := fun i hi hiD => by
    by_contra hne
    exact Nat.findGreatest_is_greatest hi hiD hne
  intro hrec
  refine norec_eventual 0 D' q h1 (fun n _ => ?_)
  rw [Finset.sum_subset (Finset.range_mono (by omega : D' + 1 ≤ D + 1)) (fun i hi hni => ?_)]
  · exact hrec n
  · have h4 := Finset.mem_range.1 hi
    have h5 : ¬ i < D' + 1 := fun h => hni (Finset.mem_range.2 h)
    rw [h3 i (by omega) (by omega), zero_mul]

theorem not_rational : ¬ L12949.IsRationalSeries (L12949.seriesG wbit) := by
  rintro ⟨P, Q, hQ, h⟩
  obtain ⟨K, d, c, hrec⟩ := L11424.recurrence_of_rational
    (fun n => (16 : ℚ)⁻¹ ^ n * L12949.seriesH wbit n) P Q hQ h
  set q : ℕ → ℝ := fun i => if i < d then -(c i : ℝ) * 16 ^ (d - i) else 1 with hq
  have hqd : q d ≠ 0 := by simp [hq]
  refine norec_eventual K d q hqd (fun k hk => ?_)
  have h1 := congrArg (Rat.cast : ℚ → ℝ) (hrec k hk)
  push_cast at h1
  have h2 : ∀ n, (((L12949.seriesH wbit n : ℚ) : ℝ)) = aa n := fun n => rfl
  simp only [h2] at h1
  rw [Finset.sum_range_succ]
  have e : ∀ j ∈ Finset.range d, q j * aa (k + j) =
      -(c j : ℝ) * ((16 : ℝ) ^ (k + d) * ((16 : ℝ)⁻¹ ^ (k + j) * aa (k + j))) := by
    intro j hj
    have hjd := Finset.mem_range.1 hj
    have e1 : (16 : ℝ) ^ (k + d) * (16 : ℝ)⁻¹ ^ (k + j) = 16 ^ (d - j) := by
      rw [show k + d = (k + j) + (d - j) by omega, pow_add, inv_pow]
      field_simp
    simp only [hq, if_pos hjd]
    rw [← mul_assoc ((16 : ℝ) ^ (k + d)), e1]
    ring
  have h3 : (16 : ℝ) ^ (k + d) * (16 : ℝ)⁻¹ ^ (k + d) = 1 := by
    rw [inv_pow]; field_simp
  have h4 : aa (k + d) = ∑ x ∈ Finset.range d,
      (c x : ℝ) * ((16 : ℝ) ^ (k + d) * ((16 : ℝ)⁻¹ ^ (k + x) * aa (k + x))) := by
    calc aa (k + d) = (16 : ℝ) ^ (k + d) * (16 : ℝ)⁻¹ ^ (k + d) * aa (k + d) := by rw [h3, one_mul]
      _ = (16 : ℝ) ^ (k + d) * ((16 : ℝ)⁻¹ ^ (k + d) * aa (k + d)) := by ring
      _ = _ := by
        rw [h1, Finset.mul_sum]
        exact Finset.sum_congr rfl (fun x _ => by ring)
  have hqd1 : q d = 1 := by simp [hq]
  have h5 : ∑ x ∈ Finset.range d, -(c x : ℝ) * ((16 : ℝ) ^ (k + d) *
      ((16 : ℝ)⁻¹ ^ (k + x) * aa (k + x))) = -∑ x ∈ Finset.range d,
      (c x : ℝ) * ((16 : ℝ) ^ (k + d) * ((16 : ℝ)⁻¹ ^ (k + x) * aa (k + x))) := by
    simp only [neg_mul, Finset.sum_neg_distrib]
  rw [Finset.sum_congr rfl e, h5, hqd1, one_mul, ← h4]
  ring

theorem gamma_succ (j : ℕ) :
    L12949.gammaSeq wbit 1 (j + 1) = L12949.gammaSeq wbit 1 j + aa j := by
  unfold L12949.gammaSeq
  rw [Finset.sum_range_succ]
  unfold aa
  ring

theorem gamma_ge (j : ℕ) : 1 ≤ L12949.gammaSeq wbit 1 j := by
  unfold L12949.gammaSeq
  have : 0 ≤ ∑ i ∈ Finset.range j, ((L12949.seriesH wbit i : ℚ) : ℝ) :=
    Finset.sum_nonneg (fun i _ => (aa_pos i).le)
  linarith

theorem gamma_tendsto :
    Tendsto (L12949.gammaSeq wbit 1) atTop (𝓝 (1 + ∑' n, aa n)) := by
  have := aa_summable.hasSum.tendsto_sum_nat.const_add 1
  exact this

theorem negative_part : ∃ (w : ℕ → Bool) (m Γ : ℝ), {n | L12949.seriesH w n ≠ 0}.Infinite ∧
    Tendsto (L12949.gammaSeq w m) atTop (𝓝 Γ) ∧ 0 < Γ ∧
    ¬ L12949.IsRationalSeries (L12949.seriesG w) ∧
    ∀ u : ℕ → ℝ, (∀ j, 0 < u j) → ¬ Summable (fun j => (u j)⁻¹ ^ 2) →
      ∀ h : ℕ, ∀ ε : ℝ, 0 < ε → ∃ β : ℕ → ℝ,
        (∃ N : ℕ, ∀ j : ℕ, N ≤ j → β j = 0) ∧
        ∑' j, β j * L12949.gammaSeq w m j = 1 ∧
        (∀ i < h, ∑' j, β j * (L12949.seriesH w (i + j) : ℝ) = 0) ∧
        ∑' j, (u j * β j) ^ 2 < ε := by
  refine ⟨wbit, 1, 1 + ∑' n, aa n, ?_, gamma_tendsto, ?_, not_rational, ?_⟩
  · have : {n | L12949.seriesH wbit n ≠ 0} = Set.univ := by
      ext n
      simp only [Set.mem_setOf_eq, Set.mem_univ, iff_true]
      intro h0
      have := aa_pos n
      unfold aa at this
      rw [h0] at this
      simp at this
    rw [this]
    exact Set.infinite_univ
  · have : 0 ≤ ∑' n, aa n := tsum_nonneg (fun n => (aa_pos n).le)
    linarith
  · intro u hu hdiv h ε hε
    obtain ⟨N, δ, hδN, hδs, hδr⟩ := exists_basis (Γ := L12949.gammaSeq wbit 1) (a := aa) h
      norec gamma_succ
    exact approx_zero gamma_ge (fun n => (aa_pos n).le) aa_summable.tendsto_atTop_zero hu hdiv δ
      hδN hδs hδr ε hε

end Word


theorem claim : statement :=
  ⟨positive_part, negative_part⟩

end Collatz.L12951
