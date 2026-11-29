/-
Collatz/SpinePotential/L8942_MaximumEnvelopeSourceConsumer/Proof.lean -- proof
of claim L8942.

Wiki claim: wiki/theory/spine_potential/L8942_maximum_envelope_source_consumer
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Sampled coefficients: `ell` is multiplicative along the sampled orbit
  (`ell_add`), and the affine carry gives `v(m) ell_j(m) <= y^s` for a
  path from `m` to `y` (`term_le`), hence pointwise finiteness.
* Least envelope: `H` satisfies the edge inequality and majorizes `v`
  (`H_edge`, `v_le_H`); any `h >= v` with the edge inequalities majorizes
  every term by induction on `j` (`term_le_of_edge`).
* Consumer: if the sampled endpoints of `m` are distinct, the series is
  paid by `sum_y H` (`series_of_injective`); otherwise the sampled orbit
  is eventually periodic, one period has coefficient below one, and the
  tail is geometric (`series_of_repeat`). A summable series forces some
  coefficient below one, so `chi m` is finite for every `m`, and the
  bridge L6001 gives L529.
* Window domination: every finite path term is dominated by a term of the
  window profile (`window_dominates`), and rearranging the nonnegative
  sums gives `sum_y H <= Gamma`.
-/
import Collatz.SpinePotential.L8942_MaximumEnvelopeSourceConsumer.Statement
import Collatz.SpinePotential.L8933_ExactSizeRenewalKernel.Proof
import Collatz.ModelsComputation.L6001_CoefficientStoppingDivergenceBridge.Proof

open scoped ENNReal

namespace Collatz.L8942

open Collatz.L8933

/-! Sampled coefficients -/

theorem S_iter (N j m : ℕ) : (S N)^[j] m = R^[N * j] m := by
  unfold S; rw [Function.iterate_mul]

theorem S_pos {m : ℕ} (hm : 1 ≤ m) (N j : ℕ) : 1 ≤ (S N)^[j] m := by
  rw [S_iter]; exact R_iter_pos hm _

theorem LL_add (m a b : ℕ) : LL m (a + b) = LL m a * LL (R^[a] m) b := by
  induction b with
  | zero => simp [LL_zero]
  | succ b ih =>
    rw [← add_assoc, LL_succ, ih, LL_succ, mul_assoc, ← Function.iterate_add_apply,
      add_comm b a]

theorem ell_zero (N m : ℕ) : ell N 0 m = 1 := by simp [ell, LL_zero]

theorem ell_nonneg (N j m : ℕ) : 0 ≤ ell N j m := LL_nonneg _ _

theorem ell_add (N i j m : ℕ) :
    ell N (i + j) m = ell N i m * ell N j ((S N)^[i] m) := by
  unfold ell
  rw [mul_add, LL_add, S_iter]

theorem ell_one (N m : ℕ) : ell N 1 m = LL m N := by simp [ell]

theorem vPrice_pos (m : ℕ) : 0 < vPrice m := by
  unfold vPrice; positivity

theorem S_succ (N j m : ℕ) : (S N)^[j + 1] m = S N ((S N)^[j] m) :=
  Function.iterate_succ_apply' _ _ _

/-! The carry bound -/

theorem LL_le {m : ℕ} (hm : 1 ≤ m) (n : ℕ) :
    LL m n ≤ ((R^[n] m : ℝ) / m) ^ sExp := by
  unfold LL
  apply Real.rpow_le_rpow (lam_nonneg _ _) _ (by norm_num [sExp])
  have h := (Collatz.L6001.pow_mul_iterate m (TT m n)).1
  rw [TT_iter] at h
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  rw [le_div_iff₀ hm']
  unfold lam
  rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
  have h' : ((3 ^ Collatz.L6001.oddCount m (TT m n) * m : ℕ) : ℝ) ≤
      ((2 ^ TT m n * R^[n] m : ℕ) : ℝ) := by exact_mod_cast h
  push_cast at h'
  have e : oddCount (TT m n) m = Collatz.L6001.oddCount m (TT m n) := rfl
  rw [e]
  linarith

theorem vPrice_mul_le {m : ℕ} (hm : 1 ≤ m) : vPrice m * (m : ℝ) ^ sExp ≤ 1 := by
  have hm1 : (1 : ℝ) ≤ m := by exact_mod_cast hm
  have h2 : (2 : ℝ) ^ padicValNat 3 (m + 1) ≤ (m : ℝ) + 1 := by
    have h3 : 3 ^ padicValNat 3 (m + 1) ≤ m + 1 :=
      Nat.le_of_dvd (by omega) pow_padicValNat_dvd
    have : 2 ^ padicValNat 3 (m + 1) ≤ m + 1 :=
      (Nat.pow_le_pow_left (by norm_num) _).trans h3
    exact_mod_cast this
  have hpos : (0 : ℝ) < (m : ℝ) + 1 := by linarith
  have e : ((m : ℝ) + 1) ^ alphaExp = ((m : ℝ) + 1) * ((m : ℝ) + 1) ^ sExp := by
    rw [show alphaExp = 1 + sExp by norm_num [alphaExp, sExp], Real.rpow_add hpos,
      Real.rpow_one]
  have hs : (m : ℝ) ^ sExp ≤ ((m : ℝ) + 1) ^ sExp :=
    Real.rpow_le_rpow (by linarith) (by linarith) (by norm_num [sExp])
  have hs0 : (0 : ℝ) < ((m : ℝ) + 1) ^ sExp := Real.rpow_pos_of_pos hpos _
  unfold vPrice
  rw [e, div_mul_eq_mul_div, div_le_one (by positivity)]
  calc (2 : ℝ) ^ padicValNat 3 (m + 1) * (m : ℝ) ^ sExp
      ≤ ((m : ℝ) + 1) * ((m : ℝ) + 1) ^ sExp :=
        mul_le_mul h2 hs (Real.rpow_nonneg (by linarith) _) hpos.le
    _ = _ := rfl

theorem term_le {m : ℕ} (hm : 1 ≤ m) (n : ℕ) :
    vPrice m * LL m n ≤ ((R^[n] m : ℕ) : ℝ) ^ sExp := by
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  have h1 := LL_le hm n
  rw [Real.div_rpow (Nat.cast_nonneg _) hm'.le] at h1
  have h2 := vPrice_mul_le hm
  have hM : 1 ≤ (m : ℝ) ^ sExp := Real.one_le_rpow (by exact_mod_cast hm) (by norm_num [sExp])
  have h4 : 0 ≤ ((R^[n] m : ℕ) : ℝ) ^ sExp := Real.rpow_nonneg (Nat.cast_nonneg _) _
  have hv : vPrice m ≤ 1 := by nlinarith [vPrice_pos m]
  calc vPrice m * LL m n
      ≤ vPrice m * (((R^[n] m : ℕ) : ℝ) ^ sExp / (m : ℝ) ^ sExp) :=
        mul_le_mul_of_nonneg_left h1 (vPrice_pos m).le
    _ ≤ 1 * (((R^[n] m : ℕ) : ℝ) ^ sExp / 1) := by
        apply mul_le_mul hv _ (by positivity) zero_le_one
        exact div_le_div_of_nonneg_left h4 one_pos hM
    _ = _ := by ring

/-! The envelope `H` -/

theorem term_le_H {N m j : ℕ} (hm : 1 ≤ m) :
    ENNReal.ofReal (vPrice m * ell N j m) ≤ H N ((S N)^[j] m) :=
  le_iSup_of_le m <| le_iSup_of_le hm <| le_iSup_of_le j <| le_iSup_of_le rfl le_rfl

theorem H_le {N y : ℕ} {c : ℝ≥0∞}
    (h : ∀ m : ℕ, 1 ≤ m → ∀ j : ℕ, (S N)^[j] m = y →
      ENNReal.ofReal (vPrice m * ell N j m) ≤ c) : H N y ≤ c :=
  iSup_le fun m => iSup_le fun hm => iSup_le fun j => iSup_le fun hj => h m hm j hj

theorem H_lt_top (N y : ℕ) : H N y < ⊤ := by
  refine lt_of_le_of_lt (H_le (c := ENNReal.ofReal ((y : ℝ) ^ sExp)) ?_) ENNReal.ofReal_lt_top
  intro m hm j hj
  apply ENNReal.ofReal_le_ofReal
  have := term_le hm (N * j)
  rw [← S_iter, hj] at this
  exact this

theorem v_le_H (N y : ℕ) (hy : 1 ≤ y) : ENNReal.ofReal (vPrice y) ≤ H N y := by
  have := term_le_H (N := N) (m := y) (j := 0) hy
  simpa [ell_zero] using this

theorem H_edge (N m : ℕ) :
    ENNReal.ofReal (LL m N) * H N m ≤ H N (S N m) := by
  unfold H
  simp only [ENNReal.mul_iSup]
  refine iSup_le fun m' => iSup_le fun hm' => iSup_le fun j => iSup_le fun hj => ?_
  have h1 := term_le_H (N := N) (m := m') (j := j + 1) hm'
  rw [S_succ, hj] at h1
  refine le_trans (le_of_eq ?_) h1
  rw [ell_add, hj, ell_one, ← ENNReal.ofReal_mul (LL_nonneg _ _)]
  congr 1
  ring

theorem term_le_of_edge {N : ℕ} {h : ℕ → ℝ≥0∞}
    (hv : ∀ y : ℕ, 1 ≤ y → ENNReal.ofReal (vPrice y) ≤ h y)
    (he : ∀ m : ℕ, 1 ≤ m → ENNReal.ofReal (LL m N) * h m ≤ h (S N m))
    {m : ℕ} (hm : 1 ≤ m) (j : ℕ) :
    ENNReal.ofReal (vPrice m * ell N j m) ≤ h ((S N)^[j] m) := by
  induction j with
  | zero => simpa [ell_zero] using hv m hm
  | succ j ih =>
    have hp := S_pos hm N j
    rw [S_succ, ell_add, ell_one, ← mul_assoc, ENNReal.ofReal_mul (by
      exact mul_nonneg (vPrice_pos m).le (ell_nonneg _ _ _))]
    calc ENNReal.ofReal (vPrice m * ell N j m) * ENNReal.ofReal (LL ((S N)^[j] m) N)
        ≤ h ((S N)^[j] m) * ENNReal.ofReal (LL ((S N)^[j] m) N) := by gcongr
      _ = ENNReal.ofReal (LL ((S N)^[j] m) N) * h ((S N)^[j] m) := mul_comm _ _
      _ ≤ _ := he _ hp

/-! The sampled series of one source -/

theorem ell_lt_one_of_cycle {N p w : ℕ} (hN : 1 ≤ N) (hw : 1 ≤ w) (hp : 1 ≤ p)
    (hc : (S N)^[p] w = w) : ell N p w < 1 := by
  unfold ell LL
  set t := TT w (N * p) with ht
  have h1 : N * p ≤ t := le_TT w (N * p)
  have h2 : 1 ≤ N * p := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hc' : collatzT^[t] w = w := by rw [ht, TT_iter, ← S_iter]; exact hc
  have h3 := Collatz.L6001.cycle_contracts hw (h2.trans h1) hc'
  have e : oddCount t w = Collatz.L6001.oddCount w t := rfl
  have h4 : lam t w < 1 := by
    unfold lam
    rw [e, div_lt_one (by positivity)]
    exact_mod_cast h3
  exact Real.rpow_lt_one (lam_nonneg _ _) h4 (by norm_num [sExp])

theorem partial_sum_bound {f : ℕ → ℝ} (hf : ∀ j, 0 ≤ f j) {i p : ℕ} {ρ : ℝ}
    (hρ0 : 0 ≤ ρ) (hρ : ρ < 1) (hstep : ∀ j, i ≤ j → f (j + p) ≤ ρ * f j) (J : ℕ) :
    ∑ j ∈ Finset.range J, f j ≤ (∑ j ∈ Finset.range (i + p), f j) / (1 - ρ) := by
  have hmono : ∀ a b : ℕ, a ≤ b → ∑ j ∈ Finset.range a, f j ≤ ∑ j ∈ Finset.range b, f j :=
    fun a b hab => Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hab)
      (fun j _ _ => hf j)
  have key : ∀ n : ℕ, ∑ j ∈ Finset.range (i + p + n), f j ≤
      ∑ j ∈ Finset.range (i + p), f j + ρ * ∑ j ∈ Finset.range (i + n), f j := by
    intro n
    induction n with
    | zero =>
      simp only [add_zero]
      have : 0 ≤ ρ * ∑ j ∈ Finset.range i, f j :=
        mul_nonneg hρ0 (Finset.sum_nonneg fun j _ => hf j)
      linarith
    | succ n ih =>
      have h := hstep (i + n) (by omega)
      rw [show i + p + (n + 1) = (i + p + n) + 1 by omega, Finset.sum_range_succ,
        show i + (n + 1) = (i + n) + 1 by omega, Finset.sum_range_succ,
        show i + p + n = i + n + p by omega]
      rw [show i + p + n = i + n + p by omega] at ih
      nlinarith
  have hJ := key J
  have h1 := hmono (i + J) (i + p + J) (by omega)
  have h2 := hmono J (i + p + J) (by omega)
  have h0 : 0 ≤ ∑ j ∈ Finset.range (i + p), f j := Finset.sum_nonneg fun j _ => hf j
  rw [le_div_iff₀ (by linarith)]
  nlinarith

theorem series_of_repeat {N m a b : ℕ} (hN : 1 ≤ N) (hm : 1 ≤ m) (hab : a < b)
    (h : (S N)^[a] m = (S N)^[b] m) : ∑' j : ℕ, ENNReal.ofReal (ell N j m) ≠ ⊤ := by
  obtain ⟨p, rfl⟩ : ∃ p, b = a + p := ⟨b - a, by omega⟩
  have hp : 1 ≤ p := by omega
  have per : ∀ j, a ≤ j → (S N)^[j + p] m = (S N)^[j] m := by
    intro j hj
    obtain ⟨d, rfl⟩ : ∃ d, j = a + d := ⟨j - a, by omega⟩
    rw [show a + d + p = d + (a + p) by omega, Function.iterate_add_apply, ← h,
      ← Function.iterate_add_apply, add_comm]
  have cyc : ∀ j, a ≤ j → (S N)^[p] ((S N)^[j] m) = (S N)^[j] m := by
    intro j hj
    rw [← Function.iterate_add_apply, add_comm]
    exact per j hj
  have lt1 : ∀ j, a ≤ j → ell N p ((S N)^[j] m) < 1 :=
    fun j hj => ell_lt_one_of_cycle hN (S_pos hm N j) hp (cyc j hj)
  obtain ⟨r0, hr0, hmax⟩ := Finset.exists_max_image (Finset.range p)
    (fun r => ell N p ((S N)^[a + r] m)) ⟨0, by simp; omega⟩
  set ρ := ell N p ((S N)^[a + r0] m) with hρdef
  have hρ1 : ρ < 1 := lt1 _ (by omega)
  have hρ0 : 0 ≤ ρ := ell_nonneg _ _ _
  have bound : ∀ j, a ≤ j → ell N p ((S N)^[j] m) ≤ ρ := by
    intro j
    induction j using Nat.strong_induction_on with
    | _ j ih =>
      intro hj
      by_cases hjp : j < a + p
      · exact hmax (j - a) (by simp; omega) |> fun h' => by
          rw [show a + (j - a) = j by omega] at h'; exact h'
      · have := ih (j - p) (by omega) (by omega)
        have e := per (j - p) (by omega)
        rw [show j - p + p = j by omega] at e
        rw [e]; exact this
  have hstep : ∀ j, a ≤ j → ell N (j + p) m ≤ ρ * ell N j m := by
    intro j hj
    rw [ell_add]
    nlinarith [bound j hj, ell_nonneg N j m]
  have hb := partial_sum_bound (f := fun j => ell N j m) (fun j => ell_nonneg _ _ _)
    hρ0 hρ1 hstep
  refine ne_top_of_le_ne_top (ENNReal.ofReal_ne_top
    (r := (∑ j ∈ Finset.range (a + p), ell N j m) / (1 - ρ))) ?_
  refine ENNReal.tsum_le_of_sum_range_le fun n => ?_
  rw [← ENNReal.ofReal_sum_of_nonneg fun j _ => ell_nonneg _ _ _]
  exact ENNReal.ofReal_le_ofReal (hb n)

theorem series_of_injective {N m : ℕ} (hm : 1 ≤ m)
    (hinj : Function.Injective fun j : ℕ => (S N)^[j] m)
    (hH : ∑' y : ℕ, H N y ≠ ⊤) : ∑' j : ℕ, ENNReal.ofReal (ell N j m) ≠ ⊤ := by
  have hle : ∀ K : ℕ, ENNReal.ofReal (vPrice m) *
      ∑ j ∈ Finset.range K, ENNReal.ofReal (ell N j m) ≤ ∑' y : ℕ, H N y := by
    intro K
    rw [Finset.mul_sum]
    calc ∑ j ∈ Finset.range K, ENNReal.ofReal (vPrice m) * ENNReal.ofReal (ell N j m)
        ≤ ∑ j ∈ Finset.range K, H N ((S N)^[j] m) := by
          refine Finset.sum_le_sum fun j _ => ?_
          rw [← ENNReal.ofReal_mul (vPrice_pos m).le]
          exact term_le_H hm
      _ = ∑ y ∈ (Finset.range K).image fun j : ℕ => (S N)^[j] m, H N y :=
          (Finset.sum_image fun a _ b _ hab => hinj hab).symm
      _ ≤ _ := ENNReal.sum_le_tsum _
  have h1 : ENNReal.ofReal (vPrice m) * ∑' j : ℕ, ENNReal.ofReal (ell N j m) ≤
      ∑' y : ℕ, H N y := by
    rw [← ENNReal.tsum_mul_left]
    refine ENNReal.tsum_le_of_sum_range_le fun n => ?_
    rw [← Finset.mul_sum]
    exact hle n
  intro htop
  rw [htop, ENNReal.mul_top (by simpa using vPrice_pos m)] at h1
  exact hH (top_le_iff.mp h1)

theorem series_finite {N : ℕ} (hN : 1 ≤ N) (hH : ∑' y : ℕ, H N y ≠ ⊤) {m : ℕ}
    (hm : 1 ≤ m) : ∑' j : ℕ, ENNReal.ofReal (ell N j m) ≠ ⊤ := by
  by_cases hinj : Function.Injective fun j : ℕ => (S N)^[j] m
  · exact series_of_injective hm hinj hH
  · simp only [Function.Injective, not_forall] at hinj
    obtain ⟨a, b, hab, hne⟩ := hinj
    rcases lt_or_gt_of_ne hne with h | h
    · exact series_of_repeat hN hm h hab
    · exact series_of_repeat hN hm h hab.symm

theorem chi_lt_top {N m : ℕ} (hN : 1 ≤ N)
    (hs : ∑' j : ℕ, ENNReal.ofReal (ell N j m) ≠ ⊤) : Collatz.L6001.chi m < ⊤ := by
  have hsum : Summable fun j => ell N j m := by
    have := ENNReal.summable_toReal hs
    simpa [ENNReal.toReal_ofReal (ell_nonneg N _ m)] using this
  have hlim := hsum.tendsto_atTop_zero
  obtain ⟨K, hK⟩ := Filter.eventually_atTop.mp (hlim.eventually (gt_mem_nhds one_pos))
  set j := max K 1 with hj
  have h1 : ell N j m < 1 := hK j (le_max_left _ _)
  have hj1 : 1 ≤ j := le_max_right _ _
  rw [Collatz.L6001.chi_lt_top_iff]
  refine ⟨TT m (N * j), (Nat.one_le_iff_ne_zero.mpr (by positivity)).trans (le_TT _ _), ?_⟩
  unfold ell LL at h1
  have h2 : lam (TT m (N * j)) m < 1 := by
    by_contra hc
    exact absurd h1 (not_lt.mpr (Real.one_le_rpow (not_lt.mp hc) (by norm_num [sExp])))
  unfold lam at h2
  rw [div_lt_one (by positivity)] at h2
  have e : oddCount (TT m (N * j)) m = Collatz.L6001.oddCount m (TT m (N * j)) := rfl
  rw [e] at h2
  exact_mod_cast h2

/-! Window domination -/

theorem sigma_spec {N m j : ℕ} (h : ¬ (j : ℕ∞) < sigma N m) :
    ∃ s : ℕ, 1 ≤ s ∧ s ≤ j ∧ vPrice m * ell N s m ≤ vPrice ((S N)^[s] m) := by
  by_contra hne
  push Not at hne
  apply h
  have : ((j + 1 : ℕ) : ℕ∞) ≤ sigma N m := by
    refine le_iInf₂ fun s hs => ?_
    have : j < s := by
      by_contra hc
      exact absurd hs.2 (not_le.mpr (hne s hs.1 (not_lt.mp hc)))
    exact_mod_cast this
  exact lt_of_lt_of_le (by exact_mod_cast Nat.lt_succ_self j) this

theorem window_dominates {N : ℕ} :
    ∀ (J m : ℕ), 1 ≤ m → ∃ z r : ℕ, 1 ≤ z ∧ (r : ℕ∞) < sigma N z ∧
      (S N)^[r] z = (S N)^[J] m ∧ vPrice m * ell N J m ≤ vPrice z * ell N r z := by
  intro J
  induction J using Nat.strong_induction_on with
  | _ J ih =>
    intro m hm
    by_cases hJ : (J : ℕ∞) < sigma N m
    · exact ⟨m, J, hm, hJ, rfl, le_rfl⟩
    · obtain ⟨s, hs1, hsJ, hs⟩ := sigma_spec hJ
      obtain ⟨z, r, hz, hr, hrz, hle⟩ := ih (J - s) (by omega) ((S N)^[s] m) (S_pos hm N s)
      refine ⟨z, r, hz, hr, ?_, ?_⟩
      · rw [hrz, ← Function.iterate_add_apply, show J - s + s = J by omega]
      · have e : ell N J m = ell N s m * ell N (J - s) ((S N)^[s] m) := by
          rw [← ell_add, show s + (J - s) = J by omega]
        rw [e]
        have h0 := ell_nonneg N (J - s) ((S N)^[s] m)
        calc vPrice m * (ell N s m * ell N (J - s) ((S N)^[s] m))
            = (vPrice m * ell N s m) * ell N (J - s) ((S N)^[s] m) := by ring
          _ ≤ vPrice ((S N)^[s] m) * ell N (J - s) ((S N)^[s] m) :=
            mul_le_mul_of_nonneg_right hs h0
          _ ≤ _ := hle

/-- The window occupation term of `(m, j)` at the endpoint `y`. -/
noncomputable def winTerm (N y m j : ℕ) : ℝ≥0∞ :=
  if y = (S N)^[j] m then
    (if 1 ≤ m ∧ (j : ℕ∞) < sigma N m then ENNReal.ofReal (vPrice m * ell N j m) else 0)
  else 0

theorem H_le_window (N y : ℕ) : H N y ≤ ∑' m : ℕ, ∑' j : ℕ, winTerm N y m j := by
  refine H_le fun m hm J hJ => ?_
  obtain ⟨z, r, hz, hr, hrz, hle⟩ := window_dominates (N := N) J m hm
  refine le_trans (ENNReal.ofReal_le_ofReal hle) ?_
  refine le_trans (le_of_eq ?_)
    ((ENNReal.le_tsum r).trans (ENNReal.le_tsum (f := fun m => ∑' j, winTerm N y m j) z))
  have hy : y = (S N)^[r] z := by rw [hrz, hJ]
  simp [winTerm, hy, hz, hr]

theorem sum_window (N : ℕ) :
    ∑' y : ℕ, ∑' m : ℕ, ∑' j : ℕ, winTerm N y m j = Gamma N := by
  rw [ENNReal.tsum_comm]
  unfold Gamma
  refine tsum_congr fun m => ?_
  rw [ENNReal.tsum_comm]
  by_cases hm : 1 ≤ m
  · simp only [hm, ↓reduceIte]
    rw [← ENNReal.tsum_mul_left]
    refine tsum_congr fun j => ?_
    have : ∀ y : ℕ, winTerm N y m j =
        if y = (S N)^[j] m then
          (if (j : ℕ∞) < sigma N m then ENNReal.ofReal (vPrice m * ell N j m) else 0)
        else 0 := by
      intro y
      unfold winTerm
      simp [hm]
    simp only [this]
    rw [tsum_ite_eq]
    by_cases hj : (j : ℕ∞) < sigma N m
    · simp only [hj, ↓reduceIte]
      rw [ENNReal.ofReal_mul (vPrice_pos m).le]
    · simp [hj]
  · simp only [hm, ↓reduceIte]
    have : ∀ j y : ℕ, winTerm N y m j = 0 := by
      intro j y
      unfold winTerm
      simp [hm]
    simp [this]

/-! The claim -/

theorem pointwiseFinite_proof : pointwiseFinite := fun N _ y => H_lt_top N y

theorem leastEnvelope_proof : leastEnvelope := by
  intro N _
  refine ⟨⟨fun y hy => v_le_H N y hy, fun m _ => H_edge N m⟩, ?_⟩
  rintro h ⟨hv, he⟩ y
  exact H_le fun m hm j hj => hj ▸ term_le_of_edge hv he hm j

theorem sourceConsumer_proof : sourceConsumer := by
  intro N hN hH
  refine ⟨fun m hm => series_finite hN hH hm, fun m hm hd => ?_⟩
  obtain ⟨hb, -, -⟩ := (Collatz.L6001.claim : Collatz.L6001.statement)
  exact (hb.mpr fun m' hm' => chi_lt_top hN (series_finite hN hH hm')) m hm hd

theorem windowBound_proof : windowBound := by
  intro N _
  rw [← sum_window]
  exact ENNReal.tsum_le_tsum (H_le_window N)

theorem claim : statement :=
  ⟨pointwiseFinite_proof, leastEnvelope_proof, sourceConsumer_proof, windowBound_proof⟩

end Collatz.L8942
