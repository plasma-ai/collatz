/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Boundary.lean --
claim L607, N17, N19, N20: the boundary excursion and return set, the
three-arm composition, the intercept pinning and gap sparsity.

The boundary lemmas (N17.1, N17.2) are ℕ-arithmetic on the recursion
`n_{k+1} = ⌈3 n_k / 2⌉` plus N15.0's odd-run index law. The return-set
reduction (N17) runs on the injectivity of a divergent orbit. The
three-arm composition (N19) splits on the thin set and on N18's drift
dichotomy, and identifies the realized offset test with the ideal phase
test off the thin set (N15). The pinning (N20.1, N20) evaluates the
lifted phase at an exit `n_a` and at a hit `2 n_{k-1}` through the jitter
`J_j = -log_r(n_j / (M r^j))`, and telescopes N9.2 between them; the gap
bounds (N20.2, N20.3) sum the per-gap master relation
`||M_l alpha|| ≤ G_l + C r^{-min(a_l, k_l)}` (`hitGap_distZ_le`).
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Occupancy
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Rotation
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Algebra.Order.Field.GeomSum

namespace Collatz.L607

open Filter

/-! ### N17.1 and N17.2: the boundary recursion -/

private theorem bnd_afsClassStart_one : afsClassStart 1 = 1 := rfl

private theorem bnd_afsClassStart_two : afsClassStart 2 = 2 := rfl

/-- The boundary recursion in ℕ-linear form: `3 n_k ≤ 2 n_{k+1} ≤ 3 n_k + 1`. -/
private theorem bnd_afsClassStart_succ_bounds {k : ℕ} (hk : 1 ≤ k) :
    3 * afsClassStart k ≤ 2 * afsClassStart (k + 1) ∧
      2 * afsClassStart (k + 1) ≤ 3 * afsClassStart k + 1 := by
  rw [afsClassStart_succ hk]; omega

/-- `n_a = 2 n_b` only at `(a, b) = (2, 1)`. -/
theorem afsClassStart_eq_two_mul_iff {a b : ℕ} (ha : 1 ≤ a) (hb : 1 ≤ b) :
    afsClassStart a = 2 * afsClassStart b ↔ a = 2 ∧ b = 1 := by
  constructor
  · intro h
    have hb1 := one_le_afsClassStart hb
    have hab : b < a := by
      by_contra hab
      have := afsClassStart_strictMono.monotone (not_lt.mp hab)
      omega
    have h1 := bnd_afsClassStart_succ_bounds hb
    rcases Nat.lt_or_ge a (b + 2) with h2 | h2
    · obtain rfl : a = b + 1 := by omega
      have hn : afsClassStart b = afsClassStart 1 := by rw [bnd_afsClassStart_one]; omega
      have := afsClassStart_strictMono.injective hn
      omega
    · have h3 := bnd_afsClassStart_succ_bounds (show 1 ≤ b + 1 by omega)
      have h4 := afsClassStart_strictMono.monotone h2
      rw [show b + 1 + 1 = b + 2 by omega] at h3
      omega
  · rintro ⟨rfl, rfl⟩; rfl

/-- The climb of N17.1: from `n_j` the orbit runs through `n_{j+l}` for
`l ≤ v_2(n_j + 1)`. -/
theorem iterate_afsClassStart_climb {j : ℕ} (hj : 1 ≤ j) :
    ∀ l ≤ padicValNat 2 (afsClassStart j + 1),
      collatzT^[l] (afsClassStart j) = afsClassStart (j + l) := by
  obtain ⟨-, -, hodd⟩ := jitterInterior_holds
  intro l
  induction l with
  | zero => intro; rfl
  | succ l ih =>
    intro hl
    have ho := (hodd j hj).1 (j + l) (by omega) (by omega)
    rw [Function.iterate_succ_apply', ih (by omega), collatzT_of_odd ho,
      ← afsClassStart_succ (by omega), add_assoc]

/-- **N17.1 (the exact excursion).** -/
theorem excursion_holds : excursion := by
  obtain ⟨-, -, hodd⟩ := jitterInterior_holds
  refine ⟨fun j _ => ?_, fun j hj => ?_, fun a b ha hb => afsClassStart_eq_two_mul_iff ha hb,
    fun a ha he => ?_⟩
  · rw [collatzT_of_even (by omega)]; omega
  · refine ⟨fun l hl => ?_, (hodd j hj).2⟩
    have ho := (hodd j hj).1 (j + l) (by omega) (by omega)
    exact ⟨ho, by rw [collatzT_of_odd ho, ← afsClassStart_succ (by omega)]⟩
  · rw [collatzT_of_even he]
    constructor
    · rintro ⟨b, hb, hv⟩
      exact ((afsClassStart_eq_two_mul_iff ha hb).mp (by omega)).1
    · rintro rfl; exact ⟨1, le_rfl, rfl⟩

/-- **N17.2 (boundary entry).** -/
theorem boundaryEntry_holds : boundaryEntry := by
  intro j z hj hz
  rcases Nat.mod_two_eq_zero_or_one z with h | h
  · rw [collatzT_of_even h] at hz
    exact Or.inl ⟨⟨h, by omega⟩, fun ⟨_, h', _⟩ => by omega⟩
  · rw [collatzT_of_odd h] at hz
    refine Or.inr ⟨?_, fun ⟨h', _⟩ => by omega⟩
    have hj2 : 2 ≤ j := by
      by_contra hj2
      obtain rfl : j = 1 := by omega
      rw [bnd_afsClassStart_one] at hz; omega
    have hs := bnd_afsClassStart_succ_bounds (k := j - 1) (by omega)
    rw [show j - 1 + 1 = j by omega] at hs
    refine ⟨hj2, h, ?_, ?_⟩ <;> omega

/-! ### Divergent orbits, passes and thin hits -/

/-- On a divergent orbit the value `2` never occurs (`2 → 1 → 2` would repeat it). -/
private theorem bnd_iterate_ne_two_of_divergent {n : ℕ} (hd : L529.DivergentOrbit n) (t : ℕ) :
    collatzT^[t] n ≠ 2 := by
  intro h2
  have : collatzT^[2 + t] n = collatzT^[t] n := by
    rw [Function.iterate_add_apply, h2]; rfl
  have := iterate_injective_of_divergent hd this
  omega

private theorem bnd_afsPassSource_eq_iterate (n i : ℕ) :
    afsPassSource n i = collatzT^[afsPassTime n i] n := rfl

private theorem bnd_afsPassSource_injective_of_divergent {n : ℕ} (hn : 1 ≤ n)
    (hd : L529.DivergentOrbit n) : Function.Injective (afsPassSource n) := fun _ _ h =>
  (afsPassTime_strictMono hn).injective (iterate_injective_of_divergent hd h)

private theorem bnd_afsPassHalf_injective_of_divergent {n : ℕ} (hn : 1 ≤ n)
    (hd : L529.DivergentOrbit n) : Function.Injective (afsPassHalf n) := fun i i' h => by
  rw [afsPassHalf_eq hn, afsPassHalf_eq hn] at h
  have := iterate_injective_of_divergent hd h
  exact (afsPassTime_strictMono hn).injective (by omega)

/-- A divergent orbit's pass sources are never `2` (the terminal thin source). -/
private theorem bnd_afsPassSource_ne_two_of_divergent {n : ℕ} (hd : L529.DivergentOrbit n)
    (i : ℕ) : afsPassSource n i ≠ 2 :=
  bnd_iterate_ne_two_of_divergent hd _

private theorem bnd_afsLen_tendsto : Tendsto afsLen atTop atTop :=
  tendsto_atTop_atTop.mpr fun K => ⟨afsClassStart K, fun y hy => by
    simpa [afsLen_afsClassStart] using afsLen_mono hy⟩

/-- The `l`-th thin hit is a thin source. -/
theorem hitPass_mem {n : ℕ} (hH : {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite)
    (l : ℕ) : afsPassSource n (hitPass n l) ∈ afsThinSet :=
  Nat.nth_mem_of_infinite hH l

/-- Thin-hit pass indices increase strictly. -/
theorem hitPass_strictMono {n : ℕ} (hH : {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite) :
    StrictMono (hitPass n) :=
  Nat.nth_strictMono hH

/-- N17.1 on the orbit: after a thin hit `x_i = 2 n_j` the odd run is the climb, and the
next even source is the even boundary `n_{j + v_2(n_j + 1)}`. -/
theorem afsPassSource_succ_of_thin {n i j : ℕ} (hn : 1 ≤ n) (hj : 1 ≤ j)
    (hx : afsPassSource n i = 2 * afsClassStart j) :
    afsPassSource n (i + 1) = afsClassStart (j + padicValNat 2 (afsClassStart j + 1)) := by
  obtain ⟨-, -, hodd⟩ := jitterInterior_holds
  have hy : afsPassHalf n i = afsClassStart j := by
    rw [afsPassHalf, hx]; omega
  have hclimb := iterate_afsClassStart_climb hj
  have hsucc := afsPassSource_succ hn i
  rw [hy] at hsucc
  rcases lt_trichotomy (afsPassRun n i) (padicValNat 2 (afsClassStart j + 1)) with h | h | h
  · exfalso
    have he := afsPassSource_even hn (i + 1)
    rw [hsucc, hclimb _ h.le] at he
    have := (hodd j hj).1 (j + afsPassRun n i) (by omega) (by omega)
    omega
  · rw [hsucc, h, hclimb _ le_rfl]
  · exfalso
    have ho := afsPassRun_odd hn i _ h
    rw [hy, hclimb _ le_rfl] at ho
    have := (hodd j hj).2
    omega

/-! ### N17: the return-set reduction -/

/-- Each thin hit lands on `B` one step later. -/
private theorem bnd_boundaryVisits_infinite_of_thin {n : ℕ} (hn : 1 ≤ n)
    (hH : {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite) :
    {t : ℕ | collatzT^[t] n ∈ afsBoundarySet}.Infinite := by
  have hinj : Set.InjOn (fun i => afsPassTime n i + 1) {i | afsPassSource n i ∈ afsThinSet} :=
    fun i _ i' _ h => (afsPassTime_strictMono hn).injective (by simpa using h)
  refine (hH.image hinj).mono ?_
  rintro _ ⟨i, ⟨j, hj, hx⟩, rfl⟩
  refine ⟨j, hj, ?_⟩
  show collatzT^[afsPassTime n i + 1] n = afsClassStart j
  rw [← afsPassHalf_eq hn, afsPassHalf, hx]; omega

/-- Block entrances: on a divergent orbit visiting `B` infinitely often, thin sources occur
at arbitrarily late times (every block is finite, and N17.2 forces its entrance to come
from a thin source). -/
private theorem bnd_exists_thin_time_ge {n : ℕ} (hn : 1 ≤ n) (hd : L529.DivergentOrbit n)
    (hB : {t : ℕ | collatzT^[t] n ∈ afsBoundarySet}.Infinite) (T₀ : ℕ) :
    ∃ t, T₀ ≤ t ∧ collatzT^[t] n ∈ afsThinSet := by
  -- some time at or after `T₀` is off the boundary
  obtain ⟨u, hu, huB⟩ : ∃ u, T₀ ≤ u ∧ collatzT^[u] n ∉ afsBoundarySet := by
    by_contra hall
    simp only [not_exists, not_and, not_not] at hall
    obtain ⟨t, ht, htT⟩ := (evenTimes_infinite hn).exists_gt T₀
    obtain ⟨a, ha, hv⟩ := hall t htT.le
    have h1 := hall (t + 1) (by omega)
    rw [Function.iterate_succ_apply', hv] at h1
    have ht' : afsClassStart a % 2 = 0 := hv ▸ ht
    have ha2 := (excursion_holds.2.2.2 a ha ht').mp h1
    exact bnd_iterate_ne_two_of_divergent hd t (by rw [hv, ha2]; rfl)
  -- the first boundary visit after `u` is entered from a thin source
  have hex : ∃ t, u < t ∧ collatzT^[t] n ∈ afsBoundarySet := by
    obtain ⟨t, ht, hut⟩ := hB.exists_gt u; exact ⟨t, hut, ht⟩
  classical
  obtain ⟨t, ⟨hut, j, hj, hv⟩, hmin⟩ :
      ∃ t, (u < t ∧ collatzT^[t] n ∈ afsBoundarySet) ∧
        ∀ t' < t, ¬ (u < t' ∧ collatzT^[t'] n ∈ afsBoundarySet) :=
    ⟨Nat.find hex, Nat.find_spec hex, fun _ h => Nat.find_min hex h⟩
  have hprev : collatzT^[t - 1] n ∉ afsBoundarySet := by
    rcases Nat.eq_or_lt_of_le (show u ≤ t - 1 by omega) with h | h
    · rw [← h]; exact huB
    · exact fun hB' => hmin (t - 1) (by omega) ⟨h, hB'⟩
  have hT : collatzT (collatzT^[t - 1] n) = afsClassStart j := by
    rw [show t = t - 1 + 1 by omega, Function.iterate_succ_apply'] at hv; exact hv
  refine ⟨t - 1, by omega, ?_⟩
  rcases boundaryEntry_holds j _ hj hT with ⟨⟨-, h⟩, -⟩ | ⟨⟨hj2, -, -, h⟩, -⟩
  · exact ⟨j, hj, h⟩
  · exact absurd ⟨j - 1, by omega, h⟩ hprev

private theorem bnd_thin_infinite_of_boundaryVisits {n : ℕ} (hn : 1 ≤ n)
    (hd : L529.DivergentOrbit n)
    (hB : {t : ℕ | collatzT^[t] n ∈ afsBoundarySet}.Infinite) :
    {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite := by
  refine Set.infinite_of_forall_exists_gt fun i => ?_
  obtain ⟨t, ht, j, hj, hv⟩ := bnd_exists_thin_time_ge hn hd hB (afsPassTime n i + 1)
  obtain ⟨i', hi'⟩ := exists_afsPassTime_eq hn (show collatzT^[t] n % 2 = 0 by omega)
  refine ⟨i', ⟨j, hj, ?_⟩, ?_⟩
  · rw [bnd_afsPassSource_eq_iterate, hi']; exact hv
  · exact (afsPassTime_strictMono hn).lt_iff_lt.mp (by omega)

private theorem bnd_divergentOrbit_iterate {n : ℕ} (hd : L529.DivergentOrbit n) (t : ℕ) :
    L529.DivergentOrbit (collatzT^[t] n) := by
  refine (hd.comp (tendsto_add_atTop_nat t)).congr fun k => ?_
  simp only [Function.comp, Function.iterate_add_apply]

private theorem bnd_pdDepths_iterate {n : ℕ} (h : L527.PdDepthsTendToInfinity n) (t : ℕ) :
    L527.PdDepthsTendToInfinity (collatzT^[t] n) := by
  intro V
  obtain ⟨K, hK⟩ := h V
  refine ⟨K, fun k hk hpd => ?_⟩
  rw [← Function.iterate_add_apply] at hpd ⊢
  exact hK (k + t) (by omega) hpd

private theorem bnd_boundaryVisits_iterate {n : ℕ}
    (hB : {t : ℕ | collatzT^[t] n ∈ afsBoundarySet}.Infinite) (t₀ : ℕ) :
    {t : ℕ | collatzT^[t] (collatzT^[t₀] n) ∈ afsBoundarySet}.Infinite := by
  refine Set.infinite_of_forall_exists_gt fun a => ?_
  obtain ⟨b, hb, hab⟩ := hB.exists_gt (a + t₀)
  refine ⟨b - t₀, ?_, by omega⟩
  show collatzT^[b - t₀] (collatzT^[t₀] n) ∈ afsBoundarySet
  rwa [← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)]

/-- N17 (a1): infinitely many thin hits iff a boundary-seed tail visiting `B` infinitely
often. -/
theorem thin_infinite_iff {n : ℕ} (hn : 1 ≤ n) (hd : L529.DivergentOrbit n) :
    {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite ↔
      ∃ t₀ j : ℕ, 1 ≤ j ∧ collatzT^[t₀] n = afsClassStart j ∧
        {t : ℕ | collatzT^[t] n ∈ afsBoundarySet}.Infinite := by
  constructor
  · intro hH
    have hB := bnd_boundaryVisits_infinite_of_thin hn hH
    obtain ⟨t₀, j, hj, hv⟩ := hB.nonempty
    exact ⟨t₀, j, hj, hv, hB⟩
  · rintro ⟨-, -, -, -, hB⟩
    exact bnd_thin_infinite_of_boundaryVisits hn hd hB

/-- **N17 (the return-set reduction).** -/
theorem returnSet_holds : returnSet := by
  refine ⟨fun n hn hd => ⟨thin_infinite_iff hn hd,
    (bnd_afsPassHalf_injective_of_divergent hn hd).injOn, fun hH => ⟨?_, ?_⟩⟩, ?_⟩
  · intro l l' hll'
    have hm := (hitPass_strictMono hH).monotone hll'
    have ht := (afsPassTime_strictMono hn).monotone hm
    refine ⟨afsPassTime n (hitPass n l') - afsPassTime n (hitPass n l), ?_⟩
    rw [afsPassHalf_eq hn, afsPassHalf_eq hn, ← Function.iterate_add_apply]
    congr 1; omega
  · have h1 : Tendsto (fun l => afsPassTime n (hitPass n l) + 1) atTop atTop :=
      (tendsto_add_atTop_nat 1).comp
        ((afsPassTime_strictMono hn).tendsto_atTop.comp (hitPass_strictMono hH).tendsto_atTop)
    refine (bnd_afsLen_tendsto.comp (hd.comp h1)).congr fun l => ?_
    simp only [Function.comp, afsPassHalf_eq hn]
  · constructor
    · rintro ⟨n, hn, hd, h1, hH⟩
      obtain ⟨t₀, j, hj, hv, hB⟩ := (thin_infinite_iff hn hd).mp hH
      refine ⟨j, hj, ?_, ?_, ?_⟩
      · rw [← hv]; exact bnd_divergentOrbit_iterate hd t₀
      · rw [← hv]; exact bnd_pdDepths_iterate h1 t₀
      · rw [← hv]; exact bnd_boundaryVisits_iterate hB t₀
    · rintro ⟨j, hj, hd, h1, hB⟩
      have hn := one_le_afsClassStart hj
      exact ⟨_, hn, hd, h1, (thin_infinite_iff hn hd).mpr ⟨0, j, hj, rfl, hB⟩⟩

/-! ### N20.1: the jitter and the pinned phases -/

private theorem bnd_afsM_pos : 0 < afsM := by linarith [afsM_bounds.1]

/-- A sharper upper bound `M ≤ 474 (2/3)^15 < 1.0825`, from `theta_15 ≤ 1` and
`n_15 = 473`. -/
private theorem bnd_afsM_le : afsM ≤ 474 * (2 / 3 : ℝ) ^ 15 := by
  have h := (afsTheta_bounds (k := 15) (by norm_num)).2
  have h15 : afsClassStart 15 = 473 := by decide
  rw [afsTheta, h15] at h
  calc afsM = afsM * (3 / 2 : ℝ) ^ 15 * (2 / 3 : ℝ) ^ 15 := by ring
    _ ≤ 474 * (2 / 3 : ℝ) ^ 15 := by gcongr; push_cast at h; linarith

/-- The guard constant: `(9M/8)^2 < 3/2`. -/
theorem nine_afsM_div_eight_sq_lt : (9 * afsM / 8) ^ 2 < 3 / 2 := by
  have h0 := bnd_afsM_pos
  have h1 := bnd_afsM_le
  calc (9 * afsM / 8) ^ 2 ≤ (9 * (474 * (2 / 3 : ℝ) ^ 15) / 8) ^ 2 := by gcongr
    _ < 3 / 2 := by norm_num

private theorem bnd_log_three_halves_gt : (3 : ℝ) / 8 < Real.log (3 / 2) := by
  rw [Real.log_div (by norm_num) (by norm_num)]
  have := Real.log_three_gt_d9
  have := Real.log_two_lt_d9
  norm_num at *
  linarith

/-- `pinConst = 3/(M ln r) < 8`. -/
theorem pinConst_lt : pinConst < 8 := by
  have h0 := afsM_bounds.1
  have hL := bnd_log_three_halves_gt
  rw [pinConst, div_lt_iff₀ (by positivity)]
  nlinarith

/-- The normalized boundary `n_j / r^j` is at least `n_1 / r = 2/3`. -/
private theorem bnd_two_thirds_le_afsClassStart_div {j : ℕ} (hj : 1 ≤ j) :
    (2 / 3 : ℝ) ≤ afsClassStart j / (3 / 2) ^ j := by
  have := afsClassStart_div_monotone hj
  simp only [bnd_afsClassStart_one] at this
  norm_num at this ⊢
  exact this

/-- The normalized boundary `n_j / r^j` is at least `n_2 / r^2 = 8/9` from `j = 2` on. -/
private theorem bnd_eight_ninths_le_afsClassStart_div {j : ℕ} (hj : 2 ≤ j) :
    (8 / 9 : ℝ) ≤ afsClassStart j / (3 / 2) ^ j := by
  have := afsClassStart_div_monotone hj
  simp only [bnd_afsClassStart_two] at this
  norm_num at this ⊢
  exact this

/-- `1 - theta_j r^{-j}/M = n_j / (M r^j)`. -/
private theorem bnd_one_sub_afsTheta_eq (j : ℕ) :
    1 - afsTheta j * ((3 : ℝ) / 2) ^ (-(j : ℤ)) / afsM =
      afsClassStart j / (afsM * (3 / 2) ^ j) := by
  have := bnd_afsM_pos
  rw [afsTheta, zpow_neg, zpow_natCast]
  field_simp
  ring

/-- **The jitter** `J_j = -log_r(n_j / (M r^j))` at a boundary `j ≥ 1`:
`0 < J_j < 2 r^{-j}/(M ln r)`, and `J_j ≤ log_r(9M/8) < 1/2` from `j = 2` on. -/
theorem afsJitter_bounds {j : ℕ} (hj : 1 ≤ j) :
    0 < -Real.logb (3 / 2) (afsClassStart j / (afsM * (3 / 2) ^ j)) ∧
      -Real.logb (3 / 2) (afsClassStart j / (afsM * (3 / 2) ^ j)) <
        2 * ((3 : ℝ) / 2) ^ (-(j : ℤ)) / (afsM * Real.log (3 / 2)) ∧
      (2 ≤ j → -Real.logb (3 / 2) (afsClassStart j / (afsM * (3 / 2) ^ j)) < 1 / 2) := by
  obtain ⟨hθ0, hθ1⟩ := jitterInterior_holds.1 j hj
  obtain ⟨hM1, hM2⟩ := afsM_bounds
  have hM0 : 0 < afsM := by linarith
  have hL : 0 < Real.log (3 / 2) := Real.log_pos (by norm_num)
  have hrj : 0 < ((3 : ℝ) / 2) ^ j := by positivity
  have hMr : 0 < afsM * ((3 : ℝ) / 2) ^ j := by positivity
  have hn1 : (1 : ℝ) ≤ afsClassStart j := by exact_mod_cast one_le_afsClassStart hj
  have hw0 : 0 < (afsClassStart j : ℝ) / (afsM * (3 / 2) ^ j) := by positivity
  have h1w : 1 - (afsClassStart j : ℝ) / (afsM * (3 / 2) ^ j) =
      afsTheta j / (afsM * (3 / 2) ^ j) := by
    rw [afsTheta]; field_simp
  have hw1 : (afsClassStart j : ℝ) / (afsM * (3 / 2) ^ j) < 1 := by
    have : 0 < afsTheta j / (afsM * (3 / 2) ^ j) := by positivity
    linarith
  have hwM : (afsClassStart j : ℝ) / (afsM * (3 / 2) ^ j) =
      (afsClassStart j / (3 / 2) ^ j) / afsM := by
    field_simp
  set w := (afsClassStart j : ℝ) / (afsM * (3 / 2) ^ j) with hw
  -- the normalized boundary is at least `2/3`, so `w ≥ (2/3)/M > 1/2`
  have hw2 : 1 / 2 ≤ w := by
    have := bnd_two_thirds_le_afsClassStart_div hj
    rw [hwM, le_div_iff₀ hM0]
    linarith
  have hlogw : Real.log w < 0 := Real.log_neg hw0 hw1
  -- `-log w ≤ 1/w - 1 ≤ 2 (1 - w)` on `[1/2, 1]`
  have hlog_le : -Real.log w ≤ 2 * (1 - w) := by
    have h := Real.one_sub_inv_le_log_of_pos hw0
    have : w⁻¹ ≤ 3 - 2 * w := by
      rw [inv_le_iff_one_le_mul₀ hw0]
      nlinarith
    linarith
  have hlogb : -Real.logb (3 / 2) w = -Real.log w / Real.log (3 / 2) := by
    rw [Real.logb, neg_div]
  refine ⟨?_, ?_, fun hj2 => ?_⟩
  · rw [hlogb]; exact div_pos (by linarith) hL
  · have hz : 1 - w < ((3 : ℝ) / 2) ^ (-(j : ℤ)) / afsM := by
      rw [h1w, zpow_neg, zpow_natCast, div_lt_div_iff₀ hMr hM0]
      rw [inv_mul_eq_div, mul_div_assoc, div_self hrj.ne', mul_one]
      nlinarith
    rw [hlogb, ← div_div]
    apply div_lt_div_of_pos_right _ hL
    calc -Real.log w ≤ 2 * (1 - w) := hlog_le
      _ < 2 * (((3 : ℝ) / 2) ^ (-(j : ℤ)) / afsM) := by linarith
      _ = 2 * ((3 : ℝ) / 2) ^ (-(j : ℤ)) / afsM := by ring
  · -- `w ≥ (8/9)/M`, so `-log w ≤ log(9M/8)`, and `(9M/8)^2 < r`
    have h89 := bnd_eight_ninths_le_afsClassStart_div hj2
    have hwge : 8 / (9 * afsM) ≤ w := by
      rw [hwM, div_le_div_iff₀ (by positivity) hM0]
      nlinarith
    have hneg : -Real.log w ≤ Real.log (9 * afsM / 8) := by
      rw [← Real.log_inv]
      apply Real.log_le_log (inv_pos.mpr hw0)
      rw [inv_le_comm₀ hw0 (by positivity)]
      calc (9 * afsM / 8)⁻¹ = 8 / (9 * afsM) := by field_simp
        _ ≤ w := hwge
    have hsq : 2 * Real.log (9 * afsM / 8) < Real.log (3 / 2) := by
      have hp := Real.log_pow (9 * afsM / 8) 2
      push_cast at hp
      rw [← hp]
      exact Real.log_lt_log (by positivity) nine_afsM_div_eight_sq_lt
    rw [hlogb, div_lt_iff₀ hL]
    linarith

/-- The phase at a boundary source `x_i = n_a`. -/
theorem afsPhase_of_boundary {n i a : ℕ} (hx : afsPassSource n i = afsClassStart a) :
    afsPhase n i = Real.logb (3 / 2) (afsClassStart a / (afsM * (3 / 2) ^ a)) := by
  rw [afsPhase, hx, afsLen_afsClassStart]

/-- A pass source equal to `n_a` has `a ≥ 2` (even sources are at least `2`). -/
private theorem bnd_two_le_of_afsPassSource_eq {n i a : ℕ} (hn : 1 ≤ n)
    (hx : afsPassSource n i = afsClassStart a) : 2 ≤ a := by
  have h2 := two_le_afsPassSource hn i
  rw [hx] at h2
  exact afsClassStart_strictMono.le_iff_le.mp (by rw [bnd_afsClassStart_two]; exact h2)

/-- `r^t = 4/3`: the threshold `t = log_r 2 - 1` in multiplicative form. -/
private theorem bnd_rpow_afsCut : ((3 : ℝ) / 2) ^ afsCut = 4 / 3 := by
  rw [afsCut, afsBeta, Real.rpow_sub (by norm_num), Real.rpow_logb (by norm_num) (by norm_num)
    (by norm_num), Real.rpow_one]
  norm_num

/-- The phase at a thin source `x_i = 2 n_{k-1}`: `p_i = t - J_{k-1}`. -/
theorem afsPhase_of_thin {n i k : ℕ} (hk : 2 ≤ k)
    (hx : afsPassSource n i = 2 * afsClassStart (k - 1)) :
    afsPhase n i = afsCut +
      Real.logb (3 / 2) (afsClassStart (k - 1) / (afsM * (3 / 2) ^ (k - 1))) := by
  have hlen := thresholdDiscrepancy_holds.2.2 k hk
  have hM0 := bnd_afsM_pos
  have hn1 : (1 : ℝ) ≤ afsClassStart (k - 1) := by
    exact_mod_cast one_le_afsClassStart (show 1 ≤ k - 1 by omega)
  rw [afsPhase, hx, hlen]
  have hsplit : ((2 * afsClassStart (k - 1) : ℕ) : ℝ) / (afsM * (3 / 2) ^ k) =
      (4 / 3) * (afsClassStart (k - 1) / (afsM * (3 / 2) ^ (k - 1))) := by
    obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
    rw [Nat.add_sub_cancel, pow_succ]
    push_cast
    field_simp
    ring
  rw [hsplit, Real.logb_mul (by norm_num) (by positivity), ← bnd_rpow_afsCut,
    Real.logb_rpow (by norm_num) (by norm_num)]

/-- `tauHit k = J_{k-1}`. -/
theorem tauHit_eq {k : ℕ} (hk : 1 ≤ k) :
    tauHit k = -Real.logb (3 / 2) (afsClassStart (k - 1) / (afsM * (3 / 2) ^ (k - 1))) := by
  rw [tauHit, ← bnd_one_sub_afsTheta_eq]
  congr 4
  push_cast [Nat.cast_sub hk]
  ring

/-- `2 r^{-(k-1)} = 3 r^{-k}`. -/
private theorem bnd_two_mul_zpow_pred {k : ℕ} (hk : 1 ≤ k) :
    2 * ((3 : ℝ) / 2) ^ (-((k - 1 : ℕ) : ℤ)) = 3 * ((3 : ℝ) / 2) ^ (-(k : ℤ)) := by
  obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
  rw [Nat.add_sub_cancel, zpow_neg, zpow_neg, zpow_natCast, zpow_natCast, pow_succ]
  field_simp

/-- Telescoped N9.2: `p_{i+m} = p_i + sum_{j<m} (delta_{i+j} - beta + d_{i+j})`. -/
theorem afsPhase_add_eq {n : ℕ} (hn : 1 ≤ n) (i m : ℕ) :
    afsPhase n (i + m) = afsPhase n i +
      ∑ j ∈ Finset.range m,
        ((afsPassOffset n (i + j) : ℝ) - afsBeta + afsDrift n (i + j)) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, ← add_assoc i m 1,
      (phaseEngine_holds.2 n hn (i + m)).2.2.2.1, ih]
    ring

/-- `||x|| ≤ |x - z|` for every integer `z`. -/
private theorem bnd_afsDistZ_le (x : ℝ) (z : ℤ) : afsDistZ x ≤ |x - z| :=
  round_le x z

/-- `||u + z|| = |u|` for an integer `z` and `|u| < 1/2`. -/
private theorem bnd_afsDistZ_add_int {u : ℝ} (hu : |u| < 1 / 2) (z : ℤ) :
    afsDistZ (u + z) = |u| := by
  have hr : round u = 0 := by
    rw [round_eq_zero_iff]
    obtain ⟨h1, h2⟩ := abs_lt.mp hu
    exact ⟨by linarith, h2⟩
  rw [afsDistZ, round_add_intCast, hr]
  push_cast
  ring_nf

/-- **N20.1 and N20 (the excursion pins the intercept; the master relation).** -/
theorem interceptPinning_holds : interceptPinning := by
  have hL : 0 < Real.log (3 / 2) := Real.log_pos (by norm_num)
  have hM0 := bnd_afsM_pos
  have hD : 0 < afsM * Real.log (3 / 2) := by positivity
  -- the exit side
  have hexit : ∀ n i a : ℕ, 1 ≤ n → afsPassSource n i = afsClassStart a →
      afsLen (afsPassSource n i) = a ∧
      afsPhase n i =
        Real.logb (3 / 2) (1 - afsTheta a * ((3 : ℝ) / 2) ^ (-(a : ℤ)) / afsM) ∧
      -2 * ((3 : ℝ) / 2) ^ (-(a : ℤ)) / (afsM * Real.log (3 / 2)) < afsPhase n i ∧
      afsPhase n i < 0 := by
    intro n i a hn hx
    have ha := bnd_two_le_of_afsPassSource_eq hn hx
    obtain ⟨h1, h2, -⟩ := afsJitter_bounds (show 1 ≤ a by omega)
    have hp := afsPhase_of_boundary hx
    refine ⟨by rw [hx, afsLen_afsClassStart], by rw [hp, bnd_one_sub_afsTheta_eq], ?_,
      by linarith⟩
    have : -2 * ((3 : ℝ) / 2) ^ (-(a : ℤ)) / (afsM * Real.log (3 / 2)) =
        -(2 * ((3 : ℝ) / 2) ^ (-(a : ℤ)) / (afsM * Real.log (3 / 2))) := by ring
    linarith
  -- the hit side
  have hhit : ∀ n i k : ℕ, 1 ≤ n → 2 ≤ k →
      afsPassSource n i = 2 * afsClassStart (k - 1) →
      afsPhase n i = afsCut - tauHit k ∧ 0 < tauHit k ∧
      tauHit k < 3 * ((3 : ℝ) / 2) ^ (-(k : ℤ)) / (afsM * Real.log (3 / 2)) := by
    intro n i k hn hk hx
    obtain ⟨h1, h2, -⟩ := afsJitter_bounds (show 1 ≤ k - 1 by omega)
    rw [bnd_two_mul_zpow_pred (by omega)] at h2
    rw [afsPhase_of_thin hk hx, tauHit_eq (by omega)]
    exact ⟨by ring, h1, h2⟩
  refine ⟨hexit, hhit, ?_, pinConst_lt, nine_afsM_div_eight_sq_lt⟩
  intro n i i' a k hn hii' hk hxa hxk
  obtain ⟨-, -, hpa, hpa0⟩ := hexit n i a hn hxa
  obtain ⟨hpk, hτ0, hτ⟩ := hhit n i' k hn hk hxk
  have ha := bnd_two_le_of_afsPassSource_eq hn hxa
  have hJa := afsJitter_bounds (show 1 ≤ a by omega)
  have hJk := afsJitter_bounds (show 1 ≤ k - 1 by omega)
  rw [← afsPhase_of_boundary hxa] at hJa
  rw [← tauHit_eq (by omega)] at hJk
  -- telescope N9.2 from `i` to `i'`
  obtain ⟨m, rfl⟩ : ∃ m, i' = i + m := ⟨i' - i, by omega⟩
  have hG : ∑ j ∈ Finset.Ico i (i + m), afsDrift n j =
      ∑ j ∈ Finset.range m, afsDrift n (i + j) := by
    rw [Finset.sum_Ico_eq_sum_range, Nat.add_sub_cancel_left]
  rw [hG, Nat.add_sub_cancel_left]
  have hG0 : 0 ≤ ∑ j ∈ Finset.range m, afsDrift n (i + j) :=
    Finset.sum_nonneg fun j _ => (phaseEngine_holds.2 n hn (i + j)).2.2.2.2.1
  have htel := afsPhase_add_eq hn i m
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range,
    nsmul_eq_mul] at htel
  set G := ∑ j ∈ Finset.range m, afsDrift n (i + j)
  set S := ∑ j ∈ Finset.range m, afsPassOffset n (i + j) with hS
  have hScast : (∑ j ∈ Finset.range m, (afsPassOffset n (i + j) : ℝ)) = (S : ℝ) := by
    rw [hS]; push_cast; rfl
  rw [hScast] at htel
  -- the congruence
  have hcong : ((m : ℝ) + 1) * afsAlpha + G =
      -afsPhase n i - tauHit k + (((2 * m + 1 : ℤ) - S : ℤ) : ℝ) := by
    rw [afsAlpha]
    push_cast
    rw [afsCut] at hpk
    linarith
  -- the size of `tau~_a - tau_k`
  have hEa : ((3 : ℝ) / 2) ^ (-(a : ℤ)) ≤ ((3 : ℝ) / 2) ^ (-(min a k : ℤ)) :=
    zpow_le_zpow_right₀ (by norm_num) (by omega)
  have hEk : ((3 : ℝ) / 2) ^ (-(k : ℤ)) ≤ ((3 : ℝ) / 2) ^ (-(min a k : ℤ)) :=
    zpow_le_zpow_right₀ (by norm_num) (by omega)
  have hC : pinConst * ((3 : ℝ) / 2) ^ (-(min a k : ℤ)) =
      3 * ((3 : ℝ) / 2) ^ (-(min a k : ℤ)) / (afsM * Real.log (3 / 2)) := by
    rw [pinConst]; ring
  have hbound : |-afsPhase n i - tauHit k| ≤ pinConst * ((3 : ℝ) / 2) ^ (-(min a k : ℤ)) := by
    rw [hC]
    have hpos : 0 < ((3 : ℝ) / 2) ^ (-(a : ℤ)) := zpow_pos (by norm_num) _
    have h1 : 2 * ((3 : ℝ) / 2) ^ (-(a : ℤ)) / (afsM * Real.log (3 / 2)) ≤
        3 * ((3 : ℝ) / 2) ^ (-(min a k : ℤ)) / (afsM * Real.log (3 / 2)) :=
      div_le_div_of_nonneg_right (by linarith) hD.le
    have h2 : 3 * ((3 : ℝ) / 2) ^ (-(k : ℤ)) / (afsM * Real.log (3 / 2)) ≤
        3 * ((3 : ℝ) / 2) ^ (-(min a k : ℤ)) / (afsM * Real.log (3 / 2)) :=
      div_le_div_of_nonneg_right (by linarith) hD.le
    rw [abs_le]
    constructor <;> linarith [hJa.1, hJa.2.1, hτ0, hτ]
  refine ⟨hG0, by linarith, ⟨_, hcong⟩, hbound, fun hk3 => ?_, fun hguard => ?_⟩
  · have h1 := hJa.2.2 ha
    have h2 := hJk.2.2 (by omega)
    rw [abs_lt]
    constructor <;> linarith [hJa.1]
  · have hdist := bnd_afsDistZ_add_int hguard ((2 * m + 1 : ℤ) - S)
    rw [← hcong] at hdist
    refine ⟨hdist, ?_⟩
    calc afsDistZ (((m : ℝ) + 1) * afsAlpha)
        ≤ |((m : ℝ) + 1) * afsAlpha - (round (((m : ℝ) + 1) * afsAlpha + G) : ℝ)| :=
          bnd_afsDistZ_le _ _
      _ = |(((m : ℝ) + 1) * afsAlpha + G - (round (((m : ℝ) + 1) * afsAlpha + G) : ℝ)) +
            (-G)| := by ring_nf
      _ ≤ afsDistZ (((m : ℝ) + 1) * afsAlpha + G) + |-G| := abs_add_le _ _
      _ ≤ G + pinConst * ((3 : ℝ) / 2) ^ (-(min a k : ℤ)) := by
          rw [hdist, abs_neg, abs_of_nonneg hG0]; linarith

/-! ### N19: the three-arm composition -/

/-- The ideal phase test: `t ≤ p_i` iff `y_i ≥ M r^{k-1}` with `k = ell(x_i)`. -/
private theorem bnd_afsCut_le_afsPhase_iff {n i : ℕ} (hn : 1 ≤ n) :
    afsCut ≤ afsPhase n i ↔
      afsM * (3 / 2) ^ (afsLen (afsPassSource n i) - 1) ≤
        ((afsPassSource n i / 2 : ℕ) : ℝ) := by
  have hx2 := two_le_afsPassSource hn i
  have hxe := afsPassSource_even hn i
  have hk := one_le_afsLen (show 1 ≤ afsPassSource n i by omega)
  have hM0 := bnd_afsM_pos
  have hx : (afsPassSource n i : ℝ) = 2 * ((afsPassSource n i / 2 : ℕ) : ℝ) := by
    have : afsPassSource n i = 2 * (afsPassSource n i / 2) := by omega
    exact_mod_cast this
  have hx0 : (0 : ℝ) < afsPassSource n i := by
    exact_mod_cast (show 0 < afsPassSource n i by omega)
  rw [afsPhase, Real.le_logb_iff_rpow_le (by norm_num) (by positivity), bnd_rpow_afsCut,
    le_div_iff₀ (by positivity)]
  obtain ⟨k', hk'⟩ : ∃ k', afsLen (afsPassSource n i) = k' + 1 :=
    ⟨_, (Nat.sub_add_cancel hk).symm⟩
  rw [hk', Nat.add_sub_cancel, pow_succ, hx]
  constructor <;> intro h <;> linarith

/-- Off the thin set the realized offset test is the ideal phase test (N15 with N2). -/
theorem afsPassOffset_eq_one_iff_of_not_thin {n i : ℕ} (hn : 1 ≤ n)
    (hi : afsPassSource n i ∉ afsThinSet) :
    afsPassOffset n i = 1 ↔ afsCut ≤ afsPhase n i := by
  have hx2 := two_le_afsPassSource hn i
  have hxe := afsPassSource_even hn i
  rw [bnd_afsCut_le_afsPhase_iff hn, afsPassOffset, afsOffset_eq_one_iff hxe hx2]
  have hxor := (thresholdDiscrepancy_holds.1 _ hxe hx2).1
  have hne : afsPassSource n i / 2 ≠ afsClassStart (afsLen (afsPassSource n i) - 1) := by
    intro h
    apply hi
    have hpos : 1 ≤ afsLen (afsPassSource n i) - 1 := by
      by_contra h0
      rw [show afsLen (afsPassSource n i) - 1 = 0 by omega] at h
      have : afsClassStart 0 = 0 := rfl
      omega
    exact ⟨_, hpos, by omega⟩
  constructor
  · intro h
    by_contra hq
    exact hne (hxor.mp (Or.inl ⟨by omega, hq⟩))
  · intro h
    by_contra hp
    exact hne (hxor.mp (Or.inr ⟨h, by omega⟩))

/-- **N19 (the three-arm composition).** -/
theorem threeArm_holds : threeArm := by
  refine ⟨fun n hn hd _h1 => ?_, fun n hn hd _h1 hfin hs => ?_⟩
  · by_cases hH : {i : ℕ | afsPassSource n i ∈ afsThinSet}.Finite
    · by_cases hs : Summable (afsDrift n)
      · exact Or.inl ⟨hH, hs⟩
      · obtain ⟨-, hocc⟩ := driftOccupancy_holds
        obtain ⟨-, hsum, hdiv⟩ := hocc n hn
        obtain ⟨-, -, hfrac, -⟩ := hdiv hd
        exact Or.inr (Or.inr fun ho => hs (hsum.mpr (hfrac.mpr ho)))
    · exact Or.inr (Or.inl ((thin_infinite_iff hn hd).mp hH))
  · obtain ⟨i₀, hi₀⟩ := hfin.bddAbove
    have hnot : ∀ i, i₀ + 1 ≤ i → afsPassSource n i ∉ afsThinSet := fun i hi hH => by
      have := hi₀ hH; omega
    refine ⟨i₀ + 1, hnot, ?_, fun i hi => ?_⟩
    · refine (tendsto_sum_nat_add (afsDrift n)).congr fun i => ?_
      exact tsum_congr fun j => by rw [add_comm]
    · have hstep := (phaseEngine_holds.2 n hn i).2.2.2.1
      have hs' : Summable fun j => afsDrift n (i + j) := by
        have := (summable_nat_add_iff i).mpr hs
        simpa [add_comm] using this
      have hsplit : ∑' j, afsDrift n (i + j) = afsDrift n i + ∑' j, afsDrift n (i + 1 + j) := by
        rw [hs'.tsum_eq_zero_add, add_zero]
        congr 1
        exact tsum_congr fun j => by rw [add_assoc, add_comm 1 j]
      have hq : afsPhase n (i + 1) + ∑' j, afsDrift n (i + 1 + j) =
          (afsPhase n i + ∑' j, afsDrift n (i + j)) + afsPassOffset n i - afsBeta := by
        rw [hsplit, hstep]; ring
      refine ⟨hq, ?_, afsPassOffset_eq_one_iff_of_not_thin hn (hnot i hi)⟩
      have : (afsPhase n i + ∑' j, afsDrift n (i + j)) + afsPassOffset n i - afsBeta =
          ((afsPhase n i + ∑' j, afsDrift n (i + j)) + afsAlpha) +
            (((afsPassOffset n i : ℤ) - 2 : ℤ) : ℝ) := by
        rw [afsAlpha]; push_cast; ring
      rw [hq, this, Int.fract_add_intCast]

/-! ### N20.2 and N20.3: gap sparsity -/

/-- N20.2's exit: on a divergent orbit with infinitely many thin hits, the pass after each hit
is an even boundary `n_a` (`a = ell(x)`) off the thin set. -/
theorem exit_afsPassSource {n : ℕ} (hn : 1 ≤ n) (hd : L529.DivergentOrbit n)
    (hH : {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite) (l : ℕ) :
    afsPassSource n (hitPass n l + 1) =
        afsClassStart (afsLen (afsPassSource n (hitPass n l + 1))) ∧
      afsPassSource n (hitPass n l + 1) ∉ afsThinSet := by
  obtain ⟨j, hj, hx⟩ := hitPass_mem hH l
  have he := afsPassSource_succ_of_thin hn hj hx
  refine ⟨by rw [he, afsLen_afsClassStart], ?_⟩
  rintro ⟨b, hb, hb'⟩
  rw [he] at hb'
  have := (afsClassStart_eq_two_mul_iff (by omega) hb).mp hb'
  apply bnd_afsPassSource_ne_two_of_divergent hd (hitPass n l + 1)
  rw [he, this.1]; rfl

/-- A thin source on a divergent orbit has height `k ≥ 3` and is `2 n_{k-1}`. -/
theorem thin_afsPassSource_height {n i : ℕ} (hd : L529.DivergentOrbit n)
    (hH : afsPassSource n i ∈ afsThinSet) :
    3 ≤ afsLen (afsPassSource n i) ∧
      afsPassSource n i = 2 * afsClassStart (afsLen (afsPassSource n i) - 1) := by
  obtain ⟨j, hj, hx⟩ := hH
  have hj2 : 2 ≤ j := by
    by_contra h
    obtain rfl : j = 1 := by omega
    exact bnd_afsPassSource_ne_two_of_divergent hd i (by rw [hx]; rfl)
  have hlen := thresholdDiscrepancy_holds.2.2 (j + 1) (by omega)
  rw [Nat.add_sub_cancel] at hlen
  rw [hx, hlen, Nat.add_sub_cancel]
  exact ⟨by omega, rfl⟩

/-- **The per-gap master relation** (N20 at gap `l`, the input to N20.2 and N20.3). On a
divergent orbit with infinitely many thin hits, the exit `e = hitPass n l + 1` (`x_e = n_a`)
precedes the next hit `i' = hitPass n (l + 1)` (`x_{i'} = 2 n_{k-1}`, `k ≥ 3`), and
`||M_l alpha|| ≤ G_l + C r^{-min(a,k)}` with `G_l = sum_{e ≤ j < i'} d_j`. -/
theorem hitGap_distZ_le {n : ℕ} (hn : 1 ≤ n) (hd : L529.DivergentOrbit n)
    (hH : {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite) (l : ℕ) :
    hitPass n l + 1 < hitPass n (l + 1) ∧
      afsDistZ ((hitGap n l : ℝ) * afsAlpha) ≤
        ∑ j ∈ Finset.Ico (hitPass n l + 1) (hitPass n (l + 1)), afsDrift n j +
          pinConst * ((3 : ℝ) / 2) ^ (-(min (afsLen (afsPassSource n (hitPass n l + 1)))
            (afsLen (afsPassSource n (hitPass n (l + 1)))) : ℤ)) := by
  obtain ⟨hxa, hnot⟩ := exit_afsPassSource hn hd hH l
  obtain ⟨hk3, hxk⟩ := thin_afsPassSource_height hd (hitPass_mem hH (l + 1))
  have hlt : hitPass n l + 1 < hitPass n (l + 1) := by
    have := hitPass_strictMono hH (show l < l + 1 by omega)
    rcases Nat.lt_or_ge (hitPass n l + 1) (hitPass n (l + 1)) with h | h
    · exact h
    · exfalso; apply hnot
      rw [show hitPass n l + 1 = hitPass n (l + 1) by omega]
      exact hitPass_mem hH (l + 1)
  refine ⟨hlt, ?_⟩
  obtain ⟨-, -, -, -, hguard, hdist⟩ :=
    interceptPinning_holds.2.2.1 n _ _ _ _ hn hlt (by omega) hxa hxk
  have hgap : (hitGap n l : ℝ) = ((hitPass n (l + 1) - (hitPass n l + 1) : ℕ) : ℝ) + 1 := by
    rw [hitGap, show hitPass n (l + 1) - hitPass n l =
      (hitPass n (l + 1) - (hitPass n l + 1)) + 1 by omega]
    push_cast; ring
  rw [hgap]
  exact (hdist (hguard hk3)).2

/-- Disjoint blocks of a nonnegative summable series are summable. -/
private theorem bnd_summable_blocks {f : ℕ → ℝ} (hf0 : ∀ j, 0 ≤ f j) (hf : Summable f)
    {h : ℕ → ℕ} (hh : StrictMono h) :
    Summable fun l => ∑ j ∈ Finset.Ico (h l + 1) (h (l + 1)), f j := by
  have key : ∀ L, ∑ l ∈ Finset.range L, ∑ j ∈ Finset.Ico (h l + 1) (h (l + 1)), f j ≤
      ∑ j ∈ Finset.range (h L), f j := by
    intro L
    induction L with
    | zero => simpa using Finset.sum_nonneg fun j _ => hf0 j
    | succ L ih =>
      rw [Finset.sum_range_succ, ← Finset.sum_range_add_sum_Ico f (hh.monotone (Nat.le_succ L))]
      exact add_le_add ih (Finset.sum_le_sum_of_subset_of_nonneg
        (Finset.Ico_subset_Ico_left (Nat.le_succ _)) fun j _ _ => hf0 j)
  exact summable_of_sum_range_le (fun l => Finset.sum_nonneg fun j _ => hf0 j)
    fun L => (key L).trans (hf.sum_le_tsum _ fun j _ => hf0 j)

/-- `l ↦ r^{-a_l}` is summable along any injective `a`. -/
private theorem bnd_summable_zpow_comp {a : ℕ → ℕ} (ha : Function.Injective a) :
    Summable fun l => ((3 : ℝ) / 2) ^ (-(a l : ℤ)) := by
  have hg : Summable fun j : ℕ => ((3 : ℝ) / 2) ^ (-(j : ℤ)) := by
    refine (summable_geometric_of_lt_one (r := (2 / 3 : ℝ)) (by norm_num) (by norm_num)).congr
      fun j => ?_
    rw [zpow_neg, zpow_natCast, ← inv_pow]; norm_num
  exact hg.comp_injective ha

private theorem bnd_zpow_neg_min_le (a k : ℕ) :
    ((3 : ℝ) / 2) ^ (-(min a k : ℤ)) ≤
      ((3 : ℝ) / 2) ^ (-(a : ℤ)) + ((3 : ℝ) / 2) ^ (-(k : ℤ)) := by
  have h1 : 0 < ((3 : ℝ) / 2) ^ (-(a : ℤ)) := zpow_pos (by norm_num) _
  have h2 : 0 < ((3 : ℝ) / 2) ^ (-(k : ℤ)) := zpow_pos (by norm_num) _
  rcases le_total a k with h | h
  · rw [show (min a k : ℤ) = a by omega]; linarith
  · rw [show (min a k : ℤ) = k by omega]; linarith

/-- `r^{-j} ≤ M / c` whenever `0 < c ≤ n_j` (from `n_j ≤ M r^j`). -/
private theorem bnd_zpow_neg_le {j : ℕ} {c : ℝ} (hc : 0 < c) (hjc : c ≤ afsClassStart j) :
    ((3 : ℝ) / 2) ^ (-(j : ℤ)) ≤ afsM / c := by
  have h := afsClassStart_div_le_afsM j
  have hrj : 0 < ((3 : ℝ) / 2) ^ j := by positivity
  rw [div_le_iff₀ hrj] at h
  rw [zpow_neg, zpow_natCast, le_div_iff₀ hc, inv_mul_le_iff₀ hrj]
  linarith

private theorem bnd_exit_height_injective {n : ℕ} (hn : 1 ≤ n) (hd : L529.DivergentOrbit n)
    (hH : {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite) :
    Function.Injective fun l => afsLen (afsPassSource n (hitPass n l + 1)) := by
  intro l l' h
  have hx : afsPassSource n (hitPass n l + 1) = afsPassSource n (hitPass n l' + 1) :=
    calc afsPassSource n (hitPass n l + 1)
        = afsClassStart (afsLen (afsPassSource n (hitPass n l + 1))) :=
          (exit_afsPassSource hn hd hH l).1
      _ = afsClassStart (afsLen (afsPassSource n (hitPass n l' + 1))) := by
          simp only at h; rw [h]
      _ = afsPassSource n (hitPass n l' + 1) := (exit_afsPassSource hn hd hH l').1.symm
  have := bnd_afsPassSource_injective_of_divergent hn hd hx
  exact (hitPass_strictMono hH).injective (by omega)

private theorem bnd_hit_height_injective {n : ℕ} (hn : 1 ≤ n) (hd : L529.DivergentOrbit n)
    (hH : {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite) :
    Function.Injective fun l => afsLen (afsPassSource n (hitPass n (l + 1))) := by
  intro l l' h
  have hx : afsPassSource n (hitPass n (l + 1)) = afsPassSource n (hitPass n (l' + 1)) :=
    calc afsPassSource n (hitPass n (l + 1))
        = 2 * afsClassStart (afsLen (afsPassSource n (hitPass n (l + 1))) - 1) :=
          (thin_afsPassSource_height hd (hitPass_mem hH (l + 1))).2
      _ = 2 * afsClassStart (afsLen (afsPassSource n (hitPass n (l' + 1))) - 1) := by
          simp only at h; rw [h]
      _ = afsPassSource n (hitPass n (l' + 1)) :=
          (thin_afsPassSource_height hd (hitPass_mem hH (l' + 1))).2.symm
  have := (hitPass_strictMono hH).injective (bnd_afsPassSource_injective_of_divergent hn hd hx)
  omega

/-- **N20.2 (gap sparsity) and N20.3 (its unconditional form under exponential growth).** -/
theorem gapSparsity_holds : gapSparsity := by
  have hpin : 0 ≤ pinConst := by
    have := bnd_afsM_pos
    have : 0 < Real.log (3 / 2) := Real.log_pos (by norm_num)
    rw [pinConst]; positivity
  refine ⟨fun n hn hd hH => ⟨fun l => ?_, fun hs => ?_⟩,
    fun n A ρ hn hd hH hA hρ hy => ?_⟩
  · obtain ⟨hxa, hnot⟩ := exit_afsPassSource hn hd hH l
    refine ⟨⟨_, ?_, hxa⟩, hnot⟩
    have := two_le_afsPassSource hn (hitPass n l + 1)
    exact one_le_afsLen (by omega)
  · have hd0 : ∀ j, 0 ≤ afsDrift n j := fun j => (phaseEngine_holds.2 n hn j).2.2.2.2.1
    have hG := bnd_summable_blocks hd0 hs (hitPass_strictMono hH)
    have ha := bnd_summable_zpow_comp (bnd_exit_height_injective hn hd hH)
    have hk := bnd_summable_zpow_comp (bnd_hit_height_injective hn hd hH)
    refine Summable.of_nonneg_of_le (fun l => abs_nonneg _) (fun l => ?_)
      (hG.add ((ha.add hk).mul_left pinConst))
    refine (hitGap_distZ_le hn hd hH l).2.trans ?_
    gcongr
    exact bnd_zpow_neg_min_le _ _
  · have hd0 : ∀ j, 0 ≤ afsDrift n j := fun j => (phaseEngine_holds.2 n hn j).2.2.2.2.1
    have hρ0 : 0 < ρ := by linarith
    have hq0 : 0 < ρ⁻¹ := inv_pos.mpr hρ0
    have hq1 : ρ⁻¹ < 1 := inv_lt_one_of_one_lt₀ hρ
    have hdle : ∀ j, afsDrift n j ≤ 3 / A * ρ⁻¹ ^ j := by
      intro j
      have hAj : 0 < A * ρ ^ j := by positivity
      have h3 : afsDrift n j ≤ 3 / (afsPassHalf n j : ℝ) := by
        obtain ⟨-, hocc⟩ := driftOccupancy_holds
        obtain ⟨hterm, -⟩ := hocc n hn
        rcases Nat.eq_zero_or_pos (afsPassRun n j) with h0 | h0
        · rw [(hterm j).1.mpr h0]
          have : (0 : ℝ) < afsPassHalf n j := lt_of_lt_of_le hAj (hy j)
          positivity
        · exact ((hterm j).2 h0).2.le
      calc afsDrift n j ≤ 3 / (afsPassHalf n j : ℝ) := h3
        _ ≤ 3 / (A * ρ ^ j) := div_le_div_of_nonneg_left (by norm_num) hAj (hy j)
        _ = 3 / A * ρ⁻¹ ^ j := by rw [inv_pow]; field_simp
    have hs : Summable (afsDrift n) :=
      Summable.of_nonneg_of_le hd0 hdle ((summable_geometric_of_lt_one hq0.le hq1).mul_left _)
    refine ⟨hs, 3 / A / (1 - ρ⁻¹) + pinConst * afsM / A, fun l => ?_⟩
    obtain ⟨hlt, h⟩ := hitGap_distZ_le hn hd hH l
    obtain ⟨hxa, -⟩ := exit_afsPassSource hn hd hH l
    obtain ⟨hk3, hxk⟩ := thin_afsPassSource_height hd (hitPass_mem hH (l + 1))
    set e := hitPass n l + 1 with he
    set i' := hitPass n (l + 1)
    set a := afsLen (afsPassSource n e)
    set k := afsLen (afsPassSource n i')
    have hAe : 0 < A * ρ ^ e := by positivity
    -- the drift block is a geometric tail from `e`
    have hGle : ∑ j ∈ Finset.Ico e i', afsDrift n j ≤ 3 / A / (1 - ρ⁻¹) * ρ⁻¹ ^ e :=
      calc ∑ j ∈ Finset.Ico e i', afsDrift n j
          ≤ ∑ j ∈ Finset.Ico e i', 3 / A * ρ⁻¹ ^ j :=
            Finset.sum_le_sum fun j _ => hdle j
        _ = 3 / A * ∑ j ∈ Finset.Ico e i', ρ⁻¹ ^ j := by rw [Finset.mul_sum]
        _ ≤ 3 / A * (ρ⁻¹ ^ e / (1 - ρ⁻¹)) := by
            gcongr; exact geom_sum_Ico_le_of_lt_one hq0.le hq1
        _ = 3 / A / (1 - ρ⁻¹) * ρ⁻¹ ^ e := by ring
    -- both heights sit above `A rho^e`
    have hya : A * ρ ^ e ≤ afsClassStart a := by
      have h1 := hy e
      have h2 : (afsPassSource n e : ℝ) = 2 * (afsPassHalf n e : ℝ) := by
        have := afsPassSource_even hn e
        have : afsPassSource n e = 2 * afsPassHalf n e := by rw [afsPassHalf]; omega
        exact_mod_cast this
      have h3 : (0 : ℝ) ≤ afsPassHalf n e := by positivity
      rw [← hxa]; linarith
    have hyk : A * ρ ^ e ≤ afsClassStart (k - 1) := by
      have h1 := hy i'
      have h2 : afsPassHalf n i' = afsClassStart (k - 1) := by
        rw [afsPassHalf, hxk]; omega
      have h3 : A * ρ ^ e ≤ A * ρ ^ i' :=
        mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hρ.le hlt.le) hA.le
      rw [← h2]; linarith
    have hmin : ((3 : ℝ) / 2) ^ (-(min a k : ℤ)) ≤ afsM / (A * ρ ^ e) := by
      rcases le_total a k with hak | hak
      · rw [show (min a k : ℤ) = a by omega]
        exact bnd_zpow_neg_le hAe hya
      · rw [show (min a k : ℤ) = k by omega]
        calc ((3 : ℝ) / 2) ^ (-(k : ℤ)) ≤ ((3 : ℝ) / 2) ^ (-((k - 1 : ℕ) : ℤ)) :=
              zpow_le_zpow_right₀ (by norm_num) (by omega)
          _ ≤ afsM / (A * ρ ^ e) := bnd_zpow_neg_le hAe hyk
    calc afsDistZ ((hitGap n l : ℝ) * afsAlpha)
        ≤ ∑ j ∈ Finset.Ico e i', afsDrift n j +
            pinConst * ((3 : ℝ) / 2) ^ (-(min a k : ℤ)) := h
      _ ≤ 3 / A / (1 - ρ⁻¹) * ρ⁻¹ ^ e + pinConst * (afsM / (A * ρ ^ e)) := by gcongr
      _ = (3 / A / (1 - ρ⁻¹) + pinConst * afsM / A) *
            ρ ^ (-((hitPass n l + 1 : ℕ) : ℤ)) := by
          rw [← he, zpow_neg, zpow_natCast, inv_pow]
          field_simp

end Collatz.L607
