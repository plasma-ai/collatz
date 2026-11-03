/-
Collatz/Wall/L30_GoldenMeanConjugacy/Proof.lean -- proof of claim L30.

Wiki claim: wiki/theory/wall/foundations/L30_golden_mean_conjugacy (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* 2-adic arithmetic: divisibility by `2^k` is the norm bound `(1/2)^k`
  (`two_pow_dvd_iff_norm_le`) and the kernel of `toZModPow k`
  (`toZModPow_eq_iff`); every point is even or `1 + 2Z_2`
  (`two_dvd_or_two_dvd_sub_one`), and `3` is a unit (`exists_inv_three`).
* Conventions and (i): both maps agree with `collatzC`/`collatzT` on the
  naturals (`charterC_natCast`, `shortcutT_natCast`); on a common parity
  class each at most doubles distances (`norm_charterC_sub_le`,
  `norm_shortcutT_sub_le`), hence is continuous; the two affine branches
  give the preimage sets (`preimage_even`, `preimage_odd`).
* (ii) by induction on the level: `x == x' (mod 2^(k+1))` gives
  `T x == T x' (mod 2^k)` (`shortcutT_congr`), so the first `k` parities
  depend only on `x mod 2^k` (`itinT_eq_of_dvd`), and conversely equal
  parities force the congruence by inverting the branch
  (`dvd_of_itinT_eq`); the induced map `terrasMap` is injective between
  sets of size `2^k`, hence bijective. `Q` is injective by the limit of the
  congruences, surjective by a Cauchy tower of residues
  (`itinT_surjective`), and a homeomorphism as a continuous bijection from
  compact `Z_2` (`itinTHomeo`).
* Cylinders and Haar: prefix cylinders are a π-system generating the
  product σ-algebra (`isPiSystem_cyl`, `generateFrom_cyl`, `ext_cyl`);
  residue classes are translates partitioning `Z_2` into `2^k` pieces of
  Haar mass `(1/2)^k` (`haarZ2_cls`); a T-parity cylinder is a residue
  class (`itinT_preimage_cyl`), so `Q_* Haar` is the Bernoulli measure on
  cylinders (`map_itinT_haarZ2`).
* (iii): the block recursion `psi t = w(t_0) psi(sigma t)`
  (`psi_zero`, `psi_succ_of_false`, `psi_one_of_true`,
  `psi_succ_succ_of_true`) gives no factor `11` (`psi_no_one_one`),
  injectivity, and the left-to-right parse `gmDec` as inverse on
  `Sigma_GM` (`psi_gmDec`); `psi` is continuous coordinatewise, hence a
  homeomorphism onto `Sigma_GM` (`psiHomeo`). The C-time gluing
  `pi = psi o Q` is the strong induction `itinC_eq_psi` (an odd T-step
  spends two C-steps), and `pi` is the composite homeomorphism.
* (iv): sigma-preimages in `Sigma_GM` are `0s`, `1s` or only `0s`
  (`shiftPre_of_false`, `shiftPre_of_true`); `pi` carries C-preimages
  onto them (`image_preimage_itinC`) injectively, and (i) gives the counts.
* (v) Markov measure: existence as the push by `psi` of the Bernoulli
  measure with first-symbol density `2 * stat` (`markovMu`), whose cylinder
  masses follow from the block recursion and Bernoulli independence of the
  first coordinate (`bernoulliHalf_first`, `two_mul_bernoulliHalf_psi`,
  `markovMu_cyl`); uniqueness, sigma-invariance (`markovWeight_shift`, the
  stationarity) and concentration on `Sigma_GM`
  (`markovWeight_append_tt`) on cylinders.
* (v) `nu`: `invFun pi` is measurable (the inverse homeomorphism on
  `Sigma_GM`, constant off it); C-invariance from `pi o C = sigma o pi`
  almost everywhere; `nu(odds) = mu_M[1] = 1/3`; nonatomic by the
  geometric cylinder bound (`chainWeight_le`, `IsGMMarkov.singleton`), so
  the countable `Z+` is null.
* (v) Haar: T-invariance by conjugating through `Q` to the
  sigma-invariant Bernoulli measure (`map_shortcutT_haarZ2`); every ball
  is a residue class (`IsBall.eq_cls`), and `C⁻¹(c + 2^k Z_2)` is
  `2c + 2^(k+1) Z_2` plus, over an even ball, the odd class
  `(c - 1)/3 + 2^k Z_2` (`preimage_cls_of_even`, `preimage_cls_of_odd`),
  giving the defects `3/2` and `1/2` and failure of C-invariance at
  `2Z_2`.
-/
import Collatz.Wall.L30_GoldenMeanConjugacy.Statement

namespace Collatz.L30

open MeasureTheory Filter Topology
open scoped ENNReal

/-! ### 2-adic arithmetic -/

theorem two_dvd_iff_norm_lt_one (x : ℤ_[2]) : (2 : ℤ_[2]) ∣ x ↔ ‖x‖ < 1 := by
  rw [PadicInt.norm_lt_one_iff_dvd]
  norm_num

theorem two_pow_dvd_iff_norm_le (x : ℤ_[2]) (k : ℕ) :
    (2 : ℤ_[2]) ^ k ∣ x ↔ ‖x‖ ≤ (1 / 2 : ℝ) ^ k := by
  have h := PadicInt.norm_le_pow_iff_mem_span_pow (p := 2) x k
  rw [Ideal.mem_span_singleton] at h
  simp only [Nat.cast_ofNat, zpow_neg, zpow_natCast] at h
  rw [one_div, inv_pow]
  exact h.symm

theorem toZModPow_eq_zero_iff (k : ℕ) (x : ℤ_[2]) :
    PadicInt.toZModPow k x = 0 ↔ (2 : ℤ_[2]) ^ k ∣ x := by
  rw [← RingHom.mem_ker, PadicInt.ker_toZModPow, Ideal.mem_span_singleton]
  norm_num

theorem toZModPow_eq_iff (k : ℕ) (x y : ℤ_[2]) :
    PadicInt.toZModPow k x = PadicInt.toZModPow k y ↔ (2 : ℤ_[2]) ^ k ∣ x - y := by
  rw [← sub_eq_zero, ← map_sub, toZModPow_eq_zero_iff]

theorem not_two_dvd_one : ¬ (2 : ℤ_[2]) ∣ 1 := by
  rw [two_dvd_iff_norm_lt_one, norm_one]
  exact lt_irrefl 1

theorem two_dvd_or_two_dvd_sub_one (x : ℤ_[2]) : (2 : ℤ_[2]) ∣ x ∨ (2 : ℤ_[2]) ∣ x - 1 := by
  have h : ∀ r : ZMod (2 ^ 1), r = 0 ∨ r = 1 := by decide
  rcases h (PadicInt.toZModPow 1 x) with h0 | h1
  · left
    simpa using (toZModPow_eq_zero_iff 1 x).mp h0
  · right
    have := (toZModPow_eq_iff 1 x 1).mp (by rw [h1, map_one])
    simpa using this

theorem odd_iff_two_dvd_sub_one (x : ℤ_[2]) : ¬ (2 : ℤ_[2]) ∣ x ↔ (2 : ℤ_[2]) ∣ x - 1 := by
  constructor
  · intro h
    exact (two_dvd_or_two_dvd_sub_one x).resolve_left h
  · intro h h'
    apply not_two_dvd_one
    have := dvd_sub h' h
    simpa using this

theorem two_dvd_three_mul_add_one {x : ℤ_[2]} (hx : ¬ (2 : ℤ_[2]) ∣ x) :
    (2 : ℤ_[2]) ∣ 3 * x + 1 := by
  obtain ⟨c, hc⟩ := (odd_iff_two_dvd_sub_one x).mp hx
  exact ⟨3 * c + 2, by linear_combination 3 * hc⟩

theorem not_two_dvd_three_mul_add_one {x : ℤ_[2]} (hx : (2 : ℤ_[2]) ∣ x) :
    ¬ (2 : ℤ_[2]) ∣ 3 * x + 1 := by
  rw [odd_iff_two_dvd_sub_one]
  obtain ⟨c, hc⟩ := hx
  exact ⟨3 * c, by linear_combination 3 * hc⟩

theorem two_dvd_iff_of_two_dvd_sub {x y : ℤ_[2]} (h : (2 : ℤ_[2]) ∣ x - y) :
    (2 : ℤ_[2]) ∣ x ↔ (2 : ℤ_[2]) ∣ y := by
  constructor
  · intro hx
    have := dvd_sub hx h
    simpa using this
  · intro hy
    have := dvd_add h hy
    simpa using this

theorem exists_inv_three : ∃ u : ℤ_[2], 3 * u = 1 := by
  have h3 : ‖((3 : ℕ) : ℤ_[2])‖ = 1 :=
    PadicInt.norm_natCast_eq_one_iff.mpr (by norm_num)
  have hu : IsUnit (3 : ℤ_[2]) := PadicInt.isUnit_iff.mpr (by simpa using h3)
  exact hu.exists_right_inv

theorem norm_two : ‖(2 : ℤ_[2])‖ = 1 / 2 := by
  have := PadicInt.norm_p (p := 2)
  simpa using this

theorem norm_three : ‖(3 : ℤ_[2])‖ = 1 := by
  have h3 : ‖((3 : ℕ) : ℤ_[2])‖ = 1 :=
    PadicInt.norm_natCast_eq_one_iff.mpr (by norm_num)
  simpa using h3

theorem eq_of_forall_two_pow_dvd {x y : ℤ_[2]} (h : ∀ k : ℕ, (2 : ℤ_[2]) ^ k ∣ x - y) :
    x = y := by
  by_contra hne
  have hpos : 0 < ‖x - y‖ := norm_pos_iff.mpr (sub_ne_zero.mpr hne)
  obtain ⟨k, hk⟩ := exists_pow_lt_of_lt_one hpos (by norm_num : (1 / 2 : ℝ) < 1)
  have := (two_pow_dvd_iff_norm_le (x - y) k).mp (h k)
  linarith

/-! ### Halving and the two maps -/

theorem two_mul_half {y : ℤ_[2]} (h : (2 : ℤ_[2]) ∣ y) : 2 * half y = y := by
  unfold half
  simp only [h, ↓reduceDIte]
  exact (Classical.choose_spec h).symm

theorem half_two_mul (c : ℤ_[2]) : half (2 * c) = c :=
  mul_left_cancel₀ two_ne_zero (two_mul_half (dvd_mul_right 2 c))

theorem charterC_of_even {x : ℤ_[2]} (h : (2 : ℤ_[2]) ∣ x) : charterC x = half x := by
  unfold charterC
  simp only [h, ↓reduceIte]

theorem charterC_of_odd {x : ℤ_[2]} (h : ¬ (2 : ℤ_[2]) ∣ x) : charterC x = 3 * x + 1 := by
  unfold charterC
  simp only [h, ↓reduceIte]

theorem shortcutT_of_even {x : ℤ_[2]} (h : (2 : ℤ_[2]) ∣ x) : shortcutT x = half x := by
  unfold shortcutT
  simp only [h, ↓reduceIte]

theorem shortcutT_of_odd {x : ℤ_[2]} (h : ¬ (2 : ℤ_[2]) ∣ x) :
    shortcutT x = half (3 * x + 1) := by
  unfold shortcutT
  simp only [h, ↓reduceIte]

theorem par_eq_false_iff (x : ℤ_[2]) : par x = false ↔ (2 : ℤ_[2]) ∣ x := by
  unfold par
  simp

theorem par_eq_true_iff (x : ℤ_[2]) : par x = true ↔ ¬ (2 : ℤ_[2]) ∣ x := by
  unfold par
  simp

theorem par_congr {x y : ℤ_[2]} (h : (2 : ℤ_[2]) ∣ x - y) : par x = par y := by
  have hiff := two_dvd_iff_of_two_dvd_sub h
  cases hx : par x <;> cases hy : par y
  · rfl
  · rw [par_eq_false_iff] at hx
    rw [par_eq_true_iff] at hy
    exact absurd (hiff.mp hx) hy
  · rw [par_eq_true_iff] at hx
    rw [par_eq_false_iff] at hy
    exact absurd (hiff.mpr hy) hx
  · rfl

/-! ### Conventions: extension of the integer maps and continuity -/

theorem charterC_natCast (n : ℕ) : charterC (n : ℤ_[2]) = ((collatzC n : ℕ) : ℤ_[2]) := by
  obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' n
  · have hd : (2 : ℤ_[2]) ∣ ((2 * m : ℕ) : ℤ_[2]) := ⟨m, by push_cast; ring⟩
    rw [charterC_of_even hd, collatzC_of_even (by omega)]
    have : ((2 * m : ℕ) : ℤ_[2]) = 2 * (m : ℤ_[2]) := by push_cast; ring
    rw [this, half_two_mul]
    congr 1
    omega
  · have hd : ¬ (2 : ℤ_[2]) ∣ ((2 * m + 1 : ℕ) : ℤ_[2]) := by
      rw [odd_iff_two_dvd_sub_one]
      exact ⟨m, by push_cast; ring⟩
    rw [charterC_of_odd hd, collatzC_of_odd (by omega)]
    push_cast
    ring

theorem shortcutT_natCast (n : ℕ) : shortcutT (n : ℤ_[2]) = ((collatzT n : ℕ) : ℤ_[2]) := by
  obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' n
  · have hd : (2 : ℤ_[2]) ∣ ((2 * m : ℕ) : ℤ_[2]) := ⟨m, by push_cast; ring⟩
    rw [shortcutT_of_even hd, collatzT_of_even (by omega)]
    have : ((2 * m : ℕ) : ℤ_[2]) = 2 * (m : ℤ_[2]) := by push_cast; ring
    rw [this, half_two_mul]
    congr 1
    omega
  · have hd : ¬ (2 : ℤ_[2]) ∣ ((2 * m + 1 : ℕ) : ℤ_[2]) := by
      rw [odd_iff_two_dvd_sub_one]
      exact ⟨m, by push_cast; ring⟩
    rw [shortcutT_of_odd hd, collatzT_of_odd (by omega)]
    have h1 : 3 * ((2 * m + 1 : ℕ) : ℤ_[2]) + 1 = 2 * ((3 * m + 2 : ℕ) : ℤ_[2]) := by
      push_cast; ring
    rw [h1, half_two_mul]
    congr 1
    omega

/-- On a common parity class the charter map at most doubles distances. -/
theorem norm_charterC_sub_le {x y : ℤ_[2]} (h : (2 : ℤ_[2]) ∣ x - y) :
    ‖charterC x - charterC y‖ ≤ 2 * ‖x - y‖ := by
  by_cases hx : (2 : ℤ_[2]) ∣ x
  · have hy : (2 : ℤ_[2]) ∣ y := (two_dvd_iff_of_two_dvd_sub h).mp hx
    rw [charterC_of_even hx, charterC_of_even hy]
    have he : x - y = 2 * (half x - half y) := by
      rw [mul_sub, two_mul_half hx, two_mul_half hy]
    rw [he, norm_mul, norm_two]
    linarith
  · have hy : ¬ (2 : ℤ_[2]) ∣ y := fun hy => hx ((two_dvd_iff_of_two_dvd_sub h).mpr hy)
    rw [charterC_of_odd hx, charterC_of_odd hy]
    have he : 3 * x + 1 - (3 * y + 1) = 3 * (x - y) := by ring
    rw [he, norm_mul, norm_three]
    linarith [norm_nonneg (x - y)]

/-- On a common parity class the shortcut map exactly doubles distances. -/
theorem norm_shortcutT_sub_le {x y : ℤ_[2]} (h : (2 : ℤ_[2]) ∣ x - y) :
    ‖shortcutT x - shortcutT y‖ ≤ 2 * ‖x - y‖ := by
  by_cases hx : (2 : ℤ_[2]) ∣ x
  · have hy : (2 : ℤ_[2]) ∣ y := (two_dvd_iff_of_two_dvd_sub h).mp hx
    rw [shortcutT_of_even hx, shortcutT_of_even hy]
    have he : x - y = 2 * (half x - half y) := by
      rw [mul_sub, two_mul_half hx, two_mul_half hy]
    rw [he, norm_mul, norm_two]
    linarith
  · have hy : ¬ (2 : ℤ_[2]) ∣ y := fun hy => hx ((two_dvd_iff_of_two_dvd_sub h).mpr hy)
    rw [shortcutT_of_odd hx, shortcutT_of_odd hy]
    have hx' := two_mul_half (two_dvd_three_mul_add_one hx)
    have hy' := two_mul_half (two_dvd_three_mul_add_one hy)
    have he : 3 * (x - y) = 2 * (half (3 * x + 1) - half (3 * y + 1)) := by
      linear_combination -hx' + hy'
    have hn : ‖3 * (x - y)‖ = ‖2 * (half (3 * x + 1) - half (3 * y + 1))‖ := by rw [he]
    rw [norm_mul, norm_mul, norm_two, norm_three] at hn
    linarith

theorem continuous_of_norm_sub_le {f : ℤ_[2] → ℤ_[2]}
    (hf : ∀ x y : ℤ_[2], (2 : ℤ_[2]) ∣ x - y → ‖f x - f y‖ ≤ 2 * ‖x - y‖) :
    Continuous f := by
  rw [Metric.continuous_iff]
  intro b ε hε
  refine ⟨min 1 (ε / 2), lt_min one_pos (half_pos hε), fun a ha => ?_⟩
  rw [dist_eq_norm] at ha ⊢
  have h1 : ‖a - b‖ < 1 := lt_of_lt_of_le ha (min_le_left _ _)
  have h2 : ‖a - b‖ < ε / 2 := lt_of_lt_of_le ha (min_le_right _ _)
  have := hf a b ((two_dvd_iff_norm_lt_one _).mpr h1)
  linarith

theorem continuous_charterC : Continuous charterC :=
  continuous_of_norm_sub_le fun _ _ h => norm_charterC_sub_le h

theorem continuous_shortcutT : Continuous shortcutT :=
  continuous_of_norm_sub_le fun _ _ h => norm_shortcutT_sub_le h

theorem continuous_par : Continuous par := by
  rw [continuous_discrete_rng]
  intro b
  cases b
  · have : par ⁻¹' {false} = {x | ‖x‖ < 1} := by
      ext x
      simp [par_eq_false_iff, two_dvd_iff_norm_lt_one]
    rw [this]
    exact isOpen_lt continuous_norm continuous_const
  · have : par ⁻¹' {true} = {x | (1 / 2 : ℝ) < ‖x‖} := by
      ext x
      have := two_pow_dvd_iff_norm_le x 1
      simp only [pow_one] at this
      simp [par_eq_true_iff, this]
    rw [this]
    exact isOpen_lt continuous_const continuous_norm

theorem conventions_holds : conventions :=
  ⟨charterC_natCast, shortcutT_natCast, continuous_charterC, continuous_shortcutT⟩

/-! ### (i) Branch structure -/

theorem charterC_two_mul (y : ℤ_[2]) : charterC (2 * y) = y := by
  rw [charterC_of_even (dvd_mul_right 2 y), half_two_mul]

theorem charterC_surjective : Function.Surjective charterC :=
  fun y => ⟨2 * y, charterC_two_mul y⟩

theorem three_ne_zero' : (3 : ℤ_[2]) ≠ 0 := by
  intro h
  have := norm_three
  rw [h, norm_zero] at this
  exact zero_ne_one this

theorem three_mul_cancel {a b : ℤ_[2]} (h : 3 * a = 3 * b) : a = b :=
  mul_left_cancel₀ three_ne_zero' h

theorem preimage_even {y : ℤ_[2]} (hy : (2 : ℤ_[2]) ∣ y) :
    ∃ z : ℤ_[2], 3 * z = y - 1 ∧ ¬ (2 : ℤ_[2]) ∣ z ∧ 2 * y ≠ z ∧
      charterC ⁻¹' {y} = {2 * y, z} := by
  obtain ⟨u, hu⟩ := exists_inv_three
  refine ⟨u * (y - 1), by linear_combination (y - 1) * hu, ?_, ?_, ?_⟩
  · intro hz
    apply not_two_dvd_one
    have h1 : (2 : ℤ_[2]) ∣ 3 * (u * (y - 1)) := dvd_mul_of_dvd_right hz 3
    have h2 : 3 * (u * (y - 1)) = y - 1 := by linear_combination (y - 1) * hu
    rw [h2] at h1
    have := dvd_sub hy h1
    simpa using this
  · intro he
    apply not_two_dvd_one
    have h1 : (2 : ℤ_[2]) ∣ 3 * (u * (y - 1)) := by
      rw [← he]
      exact dvd_mul_of_dvd_right (dvd_mul_right 2 y) 3
    have h2 : 3 * (u * (y - 1)) = y - 1 := by linear_combination (y - 1) * hu
    rw [h2] at h1
    have := dvd_sub hy h1
    simpa using this
  · ext x
    simp only [Set.mem_preimage, Set.mem_singleton_iff, Set.mem_insert_iff]
    constructor
    · intro hx
      by_cases he : (2 : ℤ_[2]) ∣ x
      · left
        rw [charterC_of_even he] at hx
        rw [← hx, two_mul_half he]
      · right
        rw [charterC_of_odd he] at hx
        apply three_mul_cancel
        linear_combination hx + (1 - y) * hu
    · rintro (rfl | rfl)
      · exact charterC_two_mul y
      · have hodd : ¬ (2 : ℤ_[2]) ∣ u * (y - 1) := by
          intro hz
          apply not_two_dvd_one
          have h1 : (2 : ℤ_[2]) ∣ 3 * (u * (y - 1)) := dvd_mul_of_dvd_right hz 3
          have h2 : 3 * (u * (y - 1)) = y - 1 := by linear_combination (y - 1) * hu
          rw [h2] at h1
          have := dvd_sub hy h1
          simpa using this
        rw [charterC_of_odd hodd]
        linear_combination (y - 1) * hu

theorem preimage_odd {y : ℤ_[2]} (hy : ¬ (2 : ℤ_[2]) ∣ y) : charterC ⁻¹' {y} = {2 * y} := by
  ext x
  simp only [Set.mem_preimage, Set.mem_singleton_iff]
  constructor
  · intro hx
    by_cases he : (2 : ℤ_[2]) ∣ x
    · rw [charterC_of_even he] at hx
      rw [← hx, two_mul_half he]
    · rw [charterC_of_odd he] at hx
      exact absurd (hx ▸ two_dvd_three_mul_add_one he) hy
  · rintro rfl
    exact charterC_two_mul y

theorem branchStructure_holds : branchStructure :=
  ⟨continuous_charterC, charterC_surjective, fun _ hy => preimage_even hy,
    fun _ hy => preimage_odd hy⟩

/-! ### (ii) The Terras bijection and the full-shift conjugacy -/

theorem itinT_zero (x : ℤ_[2]) : itinT x 0 = par x := rfl

theorem itinT_succ (x : ℤ_[2]) (i : ℕ) : itinT x (i + 1) = itinT (shortcutT x) i := by
  simp [itinT, Function.iterate_succ_apply]

theorem itinT_shortcutT (x : ℤ_[2]) : itinT (shortcutT x) = shift (itinT x) := by
  funext i
  rw [shift, itinT_succ]

/-- `x == x' (mod 2^(k+1))` gives `T x == T x' (mod 2^k)`. -/
theorem shortcutT_congr {k : ℕ} {x x' : ℤ_[2]} (h : (2 : ℤ_[2]) ^ (k + 1) ∣ x - x') :
    (2 : ℤ_[2]) ^ k ∣ shortcutT x - shortcutT x' := by
  obtain ⟨m, hm⟩ := h
  have h2 : (2 : ℤ_[2]) ∣ x - x' := ⟨2 ^ k * m, by rw [hm]; ring⟩
  by_cases hx : (2 : ℤ_[2]) ∣ x
  · have hx' : (2 : ℤ_[2]) ∣ x' := (two_dvd_iff_of_two_dvd_sub h2).mp hx
    rw [shortcutT_of_even hx, shortcutT_of_even hx']
    refine ⟨m, mul_left_cancel₀ (two_ne_zero (α := ℤ_[2])) ?_⟩
    rw [mul_sub, two_mul_half hx, two_mul_half hx', hm]
    ring
  · have hx' : ¬ (2 : ℤ_[2]) ∣ x' := fun h' => hx ((two_dvd_iff_of_two_dvd_sub h2).mpr h')
    rw [shortcutT_of_odd hx, shortcutT_of_odd hx']
    refine ⟨3 * m, mul_left_cancel₀ (two_ne_zero (α := ℤ_[2])) ?_⟩
    rw [mul_sub, two_mul_half (two_dvd_three_mul_add_one hx),
      two_mul_half (two_dvd_three_mul_add_one hx')]
    linear_combination 3 * hm

/-- The first `k` T-parities depend only on `x mod 2^k`. -/
theorem itinT_eq_of_dvd : ∀ k : ℕ, ∀ x x' : ℤ_[2], (2 : ℤ_[2]) ^ k ∣ x - x' →
    ∀ i < k, itinT x i = itinT x' i := by
  intro k
  induction k with
  | zero => intro x x' _ i hi; omega
  | succ k ih =>
    intro x x' h i hi
    cases i with
    | zero =>
      rw [itinT_zero, itinT_zero]
      exact par_congr (dvd_trans (dvd_pow_self 2 (Nat.succ_ne_zero k)) h)
    | succ i =>
      rw [itinT_succ, itinT_succ]
      exact ih _ _ (shortcutT_congr h) i (by omega)

/-- Equal first `k` T-parities force `x == x' (mod 2^k)`. -/
theorem dvd_of_itinT_eq : ∀ k : ℕ, ∀ x x' : ℤ_[2], (∀ i < k, itinT x i = itinT x' i) →
    (2 : ℤ_[2]) ^ k ∣ x - x' := by
  intro k
  induction k with
  | zero => intro x x' _; simp
  | succ k ih =>
    intro x x' h
    have hT := ih (shortcutT x) (shortcutT x') fun i hi => by
      rw [← itinT_succ, ← itinT_succ]
      exact h (i + 1) (by omega)
    obtain ⟨m, hm⟩ := hT
    have h0 : par x = par x' := h 0 (by omega)
    by_cases hx : (2 : ℤ_[2]) ∣ x
    · have hx' : (2 : ℤ_[2]) ∣ x' := by
        rw [← par_eq_false_iff] at hx ⊢
        rw [← h0, hx]
      rw [shortcutT_of_even hx, shortcutT_of_even hx'] at hm
      refine ⟨m, ?_⟩
      rw [← two_mul_half hx, ← two_mul_half hx']
      linear_combination 2 * hm
    · have hx' : ¬ (2 : ℤ_[2]) ∣ x' := by
        rw [← par_eq_true_iff] at hx ⊢
        rw [← h0, hx]
      rw [shortcutT_of_odd hx, shortcutT_of_odd hx'] at hm
      obtain ⟨u, hu⟩ := exists_inv_three
      have e1 := two_mul_half (two_dvd_three_mul_add_one hx)
      have e2 := two_mul_half (two_dvd_three_mul_add_one hx')
      refine ⟨u * m, ?_⟩
      linear_combination (-(x - x')) * hu - u * e1 + u * e2 + 2 * u * hm

theorem natCast_val_toZModPow (k : ℕ) (r : ZMod (2 ^ k)) :
    PadicInt.toZModPow k ((r.val : ℕ) : ℤ_[2]) = r := by
  rw [map_natCast, ZMod.natCast_zmod_val]

/-- The induced map from residues mod `2^k` to the first `k` T-parities. -/
noncomputable def terrasMap (k : ℕ) (r : ZMod (2 ^ k)) : Fin k → Bool :=
  fun i => itinT ((r.val : ℕ) : ℤ_[2]) i

theorem terrasMap_toZModPow (k : ℕ) (x : ℤ_[2]) :
    terrasMap k (PadicInt.toZModPow k x) = fun i : Fin k => itinT x i := by
  funext i
  apply itinT_eq_of_dvd k
  · rw [← toZModPow_eq_iff, natCast_val_toZModPow]
  · exact i.2

theorem terrasMap_injective (k : ℕ) : Function.Injective (terrasMap k) := by
  intro r r' h
  have hd := dvd_of_itinT_eq k ((r.val : ℕ) : ℤ_[2]) ((r'.val : ℕ) : ℤ_[2])
    fun i hi => congrFun h ⟨i, hi⟩
  rw [← toZModPow_eq_iff, natCast_val_toZModPow, natCast_val_toZModPow] at hd
  exact hd

theorem terrasMap_bijective (k : ℕ) : Function.Bijective (terrasMap k) := by
  rw [Fintype.bijective_iff_injective_and_card]
  refine ⟨terrasMap_injective k, ?_⟩
  simp [ZMod.card]

theorem itinT_injective : Function.Injective itinT := by
  intro x x' h
  exact eq_of_forall_two_pow_dvd fun k =>
    dvd_of_itinT_eq k x x' fun i _ => congrFun h i

theorem itinT_surjective : Function.Surjective itinT := by
  intro t
  have hr : ∀ k : ℕ, ∃ r : ZMod (2 ^ k), terrasMap k r = fun i : Fin k => t i :=
    fun k => (terrasMap_bijective k).2 _
  choose r hr using hr
  set a : ℕ → ℤ_[2] := fun k => (((r k).val : ℕ) : ℤ_[2]) with ha
  have hat : ∀ k, ∀ i < k, itinT (a k) i = t i := fun k i hi =>
    congrFun (hr k) ⟨i, hi⟩
  have hdiv : ∀ k m, k ≤ m → (2 : ℤ_[2]) ^ k ∣ a m - a k := fun k m hkm =>
    dvd_of_itinT_eq k _ _ fun i hi => by rw [hat m i (by omega), hat k i hi]
  have hcauchy : CauchySeq a := by
    refine cauchySeq_of_le_geometric_two (C := 2) fun n => ?_
    rw [dist_comm, dist_eq_norm]
    have := (two_pow_dvd_iff_norm_le _ n).mp (hdiv n (n + 1) (by omega))
    calc ‖a (n + 1) - a n‖ ≤ (1 / 2 : ℝ) ^ n := this
      _ = 2 / 2 / 2 ^ n := by rw [div_self two_ne_zero, one_div_pow]
  obtain ⟨x, hx⟩ := cauchySeq_tendsto_of_complete hcauchy
  have hclose : ∀ k, (2 : ℤ_[2]) ^ k ∣ x - a k := by
    intro k
    rw [two_pow_dvd_iff_norm_le, ← dist_eq_norm]
    have hmem : x ∈ Metric.closedBall (a k) ((1 / 2 : ℝ) ^ k) := by
      refine Metric.isClosed_closedBall.mem_of_tendsto hx ?_
      rw [eventually_atTop]
      refine ⟨k, fun m hm => ?_⟩
      rw [Metric.mem_closedBall, dist_eq_norm]
      exact (two_pow_dvd_iff_norm_le _ k).mp (hdiv k m hm)
    exact hmem
  refine ⟨x, funext fun i => ?_⟩
  rw [itinT_eq_of_dvd (i + 1) x (a (i + 1)) (hclose (i + 1)) i (by omega)]
  exact hat (i + 1) i (by omega)

theorem itinT_bijective : Function.Bijective itinT :=
  ⟨itinT_injective, itinT_surjective⟩

theorem continuous_itinT : Continuous itinT :=
  continuous_pi fun i => continuous_par.comp (continuous_shortcutT.iterate i)

/-- `Q` as a homeomorphism `Z_2 ≃ₜ {0,1}^N`. -/
noncomputable def itinTHomeo : ℤ_[2] ≃ₜ (ℕ → Bool) :=
  Continuous.homeoOfEquivCompactToT2 (f := Equiv.ofBijective itinT itinT_bijective)
    continuous_itinT

theorem coe_itinTHomeo : ⇑itinTHomeo = itinT := rfl

theorem fullShift_finite (k : ℕ) : ∃ f : ZMod (2 ^ k) → (Fin k → Bool), Function.Bijective f ∧
    ∀ x : ℤ_[2], f (PadicInt.toZModPow k x) = fun i : Fin k => itinT x i :=
  ⟨terrasMap k, terrasMap_bijective k, terrasMap_toZModPow k⟩

theorem itinT_depends (k : ℕ) (x x' : ℤ_[2])
    (h : PadicInt.toZModPow k x = PadicInt.toZModPow k x') :
    ∀ i < k, itinT x i = itinT x' i :=
  itinT_eq_of_dvd k x x' ((toZModPow_eq_iff k x x').mp h)

/-! ### (iii) The block substitution and the golden-mean conjugacy -/

/-- The first `n` symbols of a sequence. -/
def pre (t : ℕ → Bool) (n : ℕ) : List Bool :=
  (List.range n).map t

theorem length_pre (t : ℕ → Bool) (n : ℕ) : (pre t n).length = n := by
  simp [pre]

theorem pre_succ (t : ℕ → Bool) (n : ℕ) : pre t (n + 1) = pre t n ++ [t n] := by
  simp [pre, List.range_succ]

theorem pre_succ' (t : ℕ → Bool) (n : ℕ) : pre t (n + 1) = t 0 :: pre (shift t) n := by
  simp [pre, List.range_succ_eq_map, shift, Function.comp_def]

theorem getD_pre {t : ℕ → Bool} {n i : ℕ} (hi : i < n) : (pre t n).getD i false = t i := by
  simp [pre, List.getD_eq_getElem?_getD, hi]

theorem psiWord_cons (b : Bool) (l : List Bool) :
    psiWord (b :: l) = psiBlock b ++ psiWord l := by
  simp [psiWord]

theorem psiWord_append (l l' : List Bool) : psiWord (l ++ l') = psiWord l ++ psiWord l' := by
  simp [psiWord]

theorem length_le_length_psiWord (l : List Bool) : l.length ≤ (psiWord l).length := by
  induction l with
  | nil => simp [psiWord]
  | cons b l ih =>
    rw [psiWord_cons, List.length_append, List.length_cons]
    cases b <;> simp [psiBlock] <;> omega

theorem lt_length_psiWord_pre (t : ℕ → Bool) {n m : ℕ} (h : n < m) :
    n < (psiWord (pre t m)).length := by
  have := length_le_length_psiWord (pre t m)
  rw [length_pre] at this
  omega

theorem psiWord_pre_prefix (t : ℕ → Bool) {n m : ℕ} (h : n ≤ m) :
    ∃ r, psiWord (pre t m) = psiWord (pre t n) ++ r := by
  induction m, h using Nat.le_induction with
  | base => exact ⟨[], by simp⟩
  | succ m _ ih =>
    obtain ⟨r, hr⟩ := ih
    exact ⟨r ++ psiBlock (t m), by rw [pre_succ, psiWord_append, hr]; simp [psiWord]⟩

theorem psi_def (t : ℕ → Bool) (n : ℕ) : psi t n = (psiWord (pre t (n + 1))).getD n false :=
  rfl

/-- Symbol `n` of `psi t` can be read off any prefix of blocks covering it. -/
theorem psi_eq_getD (t : ℕ → Bool) {n m : ℕ} (hn : n < (psiWord (pre t m)).length) :
    psi t n = (psiWord (pre t m)).getD n false := by
  rw [psi_def]
  rcases le_total (n + 1) m with h | h
  · obtain ⟨r, hr⟩ := psiWord_pre_prefix t h
    rw [hr, List.getD_append _ _ _ _ (lt_length_psiWord_pre t (Nat.lt_succ_self n))]
  · obtain ⟨r, hr⟩ := psiWord_pre_prefix t h
    rw [hr, List.getD_append _ _ _ _ hn]

theorem psi_zero (t : ℕ → Bool) : psi t 0 = t 0 := by
  rw [psi_def, pre_succ', psiWord_cons]
  cases t 0 <;> simp [psiBlock]

theorem psi_succ_of_false {t : ℕ → Bool} (h : t 0 = false) (n : ℕ) :
    psi t (n + 1) = psi (shift t) n := by
  rw [psi_def, pre_succ', psiWord_cons, h, psi_def]
  simp [psiBlock]

theorem psi_one_of_true {t : ℕ → Bool} (h : t 0 = true) : psi t 1 = false := by
  rw [psi_def, pre_succ', psiWord_cons, h]
  simp [psiBlock]

theorem psi_succ_succ_of_true {t : ℕ → Bool} (h : t 0 = true) (n : ℕ) :
    psi t (n + 2) = psi (shift t) n := by
  rw [psi_def, pre_succ', psiWord_cons, h,
    psi_eq_getD (shift t) (lt_length_psiWord_pre (shift t) (by omega : n < n + 2))]
  simp [psiBlock]

/-- Every 1 of `psi t` heads a block `10`: no factor `11` occurs. -/
theorem psi_no_one_one : ∀ k : ℕ, ∀ t : ℕ → Bool, psi t k = true → psi t (k + 1) = false := by
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    intro t hk
    cases h0 : t 0
    · cases k with
      | zero =>
        rw [psi_zero, h0] at hk
        exact absurd hk (by simp)
      | succ m =>
        rw [psi_succ_of_false h0] at hk ⊢
        exact ih m (by omega) _ hk
    · cases k with
      | zero => exact psi_one_of_true h0
      | succ m =>
        cases m with
        | zero =>
          rw [psi_one_of_true h0] at hk
          exact absurd hk (by simp)
        | succ j =>
          rw [show j + 1 + 1 = j + 2 from rfl, psi_succ_succ_of_true h0] at hk
          rw [show j + 1 + 1 + 1 = (j + 1) + 2 from rfl, psi_succ_succ_of_true h0]
          exact ih j (by omega) _ hk

theorem psi_mem (t : ℕ → Bool) : psi t ∈ goldenMean := by
  intro k hk
  have := psi_no_one_one k t hk.1
  rw [hk.2] at this
  exact absurd this (by simp)

theorem shift_mem {s : ℕ → Bool} (hs : s ∈ goldenMean) : shift s ∈ goldenMean :=
  fun k => hs (k + 1)

/-- Unique block parsing, injectivity half. -/
theorem psi_injective : Function.Injective psi := by
  have key : ∀ i : ℕ, ∀ t t' : ℕ → Bool, psi t = psi t' → t i = t' i := by
    intro i
    induction i with
    | zero =>
      intro t t' h
      rw [← psi_zero t, ← psi_zero t', h]
    | succ i ih =>
      intro t t' h
      have h0 : t 0 = t' 0 := by rw [← psi_zero t, ← psi_zero t', h]
      have hs : psi (shift t) = psi (shift t') := by
        funext n
        cases h1 : t 0
        · have h1' : t' 0 = false := h0 ▸ h1
          rw [← psi_succ_of_false h1, ← psi_succ_of_false h1', h]
        · have h1' : t' 0 = true := h0 ▸ h1
          rw [← psi_succ_succ_of_true h1, ← psi_succ_succ_of_true h1', h]
      exact ih _ _ hs
  intro t t' h
  funext i
  exact key i t t' h

/-- The block positions of the left-to-right parse of a golden-mean word. -/
def gmPos (s : ℕ → Bool) : ℕ → ℕ
  | 0 => 0
  | i + 1 => gmPos s i + (if s (gmPos s i) then 2 else 1)

/-- The left-to-right decoding of a golden-mean word. -/
def gmDec (s : ℕ → Bool) : ℕ → Bool :=
  fun i => s (gmPos s i)

theorem gmPos_succ_of_false {s : ℕ → Bool} (h : s 0 = false) (i : ℕ) :
    gmPos s (i + 1) = gmPos (shift s) i + 1 := by
  induction i with
  | zero => simp [gmPos, h]
  | succ i ih =>
    rw [gmPos, ih, gmPos,
      show shift s (gmPos (shift s) i) = s (gmPos (shift s) i + 1) from rfl]
    omega

theorem gmPos_succ_of_true {s : ℕ → Bool} (h : s 0 = true) (i : ℕ) :
    gmPos s (i + 1) = gmPos (shift (shift s)) i + 2 := by
  induction i with
  | zero => simp [gmPos, h]
  | succ i ih =>
    rw [gmPos, ih, gmPos,
      show shift (shift s) (gmPos (shift (shift s)) i) = s (gmPos (shift (shift s)) i + 2) from rfl]
    omega

theorem shift_gmDec_of_false {s : ℕ → Bool} (h : s 0 = false) :
    shift (gmDec s) = gmDec (shift s) := by
  funext i
  simp only [shift, gmDec]
  rw [gmPos_succ_of_false h]

theorem shift_gmDec_of_true {s : ℕ → Bool} (h : s 0 = true) :
    shift (gmDec s) = gmDec (shift (shift s)) := by
  funext i
  simp only [shift, gmDec]
  rw [gmPos_succ_of_true h]

theorem gmDec_zero (s : ℕ → Bool) : gmDec s 0 = s 0 := rfl

/-- Unique block parsing, surjectivity half: `psi` decodes back. -/
theorem psi_gmDec : ∀ n : ℕ, ∀ s ∈ goldenMean, psi (gmDec s) n = s n := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro s hs
    cases h0 : s 0
    · have hd : gmDec s 0 = false := by rw [gmDec_zero, h0]
      cases n with
      | zero => rw [psi_zero, hd, h0]
      | succ m =>
        rw [psi_succ_of_false hd, shift_gmDec_of_false h0]
        exact ih m (by omega) _ (shift_mem hs)
    · have hd : gmDec s 0 = true := by rw [gmDec_zero, h0]
      cases n with
      | zero => rw [psi_zero, hd, h0]
      | succ m =>
        cases m with
        | zero =>
          rw [psi_one_of_true hd]
          cases h1 : s 1
          · rfl
          · exact absurd ⟨h0, h1⟩ (hs 0)
        | succ j =>
          rw [show j + 1 + 1 = j + 2 from rfl, psi_succ_succ_of_true hd, shift_gmDec_of_true h0]
          exact ih j (by omega) _ (shift_mem (shift_mem hs))

theorem pre_eq_ofFn (t : ℕ → Bool) (n : ℕ) : pre t n = List.ofFn fun i : Fin n => t i := by
  apply List.ext_getElem <;> simp [pre]

theorem continuous_psi : Continuous psi := by
  refine continuous_pi fun n => ?_
  have : (fun t : ℕ → Bool => psi t n) =
      (fun u : Fin (n + 1) → Bool => (psiWord (List.ofFn u)).getD n false) ∘
        (fun (t : ℕ → Bool) (i : Fin (n + 1)) => t i) := by
    funext t
    simp only [Function.comp, psi_def, pre_eq_ofFn]
  rw [this]
  exact continuous_of_discreteTopology.comp (continuous_pi fun i => continuous_apply _)

/-- `psi` as an equivalence onto `Sigma_GM`. -/
noncomputable def psiEquiv : (ℕ → Bool) ≃ goldenMean :=
  Equiv.ofBijective (fun t => ⟨psi t, psi_mem t⟩)
    ⟨fun _ _ h => psi_injective (congrArg Subtype.val h),
      fun s => ⟨gmDec s.1, Subtype.ext (funext fun n => psi_gmDec n s.1 s.2)⟩⟩

/-- `psi` as a homeomorphism `{0,1}^N ≃ₜ Sigma_GM`. -/
noncomputable def psiHomeo : (ℕ → Bool) ≃ₜ goldenMean :=
  Continuous.homeoOfEquivCompactToT2 (f := psiEquiv) (continuous_psi.subtype_mk _)

theorem coe_psiHomeo (t : ℕ → Bool) : (psiHomeo t : ℕ → Bool) = psi t := rfl

theorem itinC_zero (x : ℤ_[2]) : itinC x 0 = par x := rfl

theorem itinC_succ (x : ℤ_[2]) (n : ℕ) : itinC x (n + 1) = itinC (charterC x) n := by
  simp [itinC, Function.iterate_succ_apply]

theorem itinC_charterC (x : ℤ_[2]) : itinC (charterC x) = shift (itinC x) := by
  funext n
  rw [shift, itinC_succ]

/-- The C-time gluing: `pi = psi o Q`. -/
theorem itinC_eq_psi : ∀ n : ℕ, ∀ x : ℤ_[2], itinC x n = psi (itinT x) n := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro x
    by_cases hx : (2 : ℤ_[2]) ∣ x
    · have h0 : itinT x 0 = false := by rw [itinT_zero, par_eq_false_iff]; exact hx
      cases n with
      | zero => rw [itinC_zero, psi_zero, itinT_zero]
      | succ m =>
        rw [itinC_succ, psi_succ_of_false h0, ← itinT_shortcutT, charterC_of_even hx,
          ← shortcutT_of_even hx]
        exact ih m (by omega) _
    · have h0 : itinT x 0 = true := by rw [itinT_zero, par_eq_true_iff]; exact hx
      cases n with
      | zero => rw [itinC_zero, psi_zero, itinT_zero]
      | succ m =>
        cases m with
        | zero =>
          rw [itinC_succ, itinC_zero, psi_one_of_true h0, charterC_of_odd hx, par_eq_false_iff]
          exact two_dvd_three_mul_add_one hx
        | succ j =>
          rw [itinC_succ, itinC_succ, show j + 1 + 1 = j + 2 from rfl,
            psi_succ_succ_of_true h0, ← itinT_shortcutT, charterC_of_odd hx,
            charterC_of_even (two_dvd_three_mul_add_one hx), ← shortcutT_of_odd hx]
          exact ih j (by omega) _

theorem itinC_eq (x : ℤ_[2]) : itinC x = psi (itinT x) :=
  funext fun n => itinC_eq_psi n x

/-- `pi` as a homeomorphism `Z_2 ≃ₜ Sigma_GM`. -/
noncomputable def itinCHomeo : ℤ_[2] ≃ₜ goldenMean :=
  itinTHomeo.trans psiHomeo

theorem coe_itinCHomeo (x : ℤ_[2]) : (itinCHomeo x : ℕ → Bool) = itinC x := by
  rw [itinC_eq]
  rfl

theorem itinC_mem (x : ℤ_[2]) : itinC x ∈ goldenMean := by
  rw [itinC_eq]
  exact psi_mem _

theorem itinC_injective : Function.Injective itinC := by
  intro x x' h
  rw [itinC_eq, itinC_eq] at h
  exact itinT_injective (psi_injective h)

theorem exists_itinC_eq {s : ℕ → Bool} (hs : s ∈ goldenMean) : ∃ x : ℤ_[2], itinC x = s := by
  refine ⟨itinCHomeo.symm ⟨s, hs⟩, ?_⟩
  rw [← coe_itinCHomeo, Homeomorph.apply_symm_apply]

theorem goldenMeanConjugacy_holds : goldenMeanConjugacy :=
  ⟨psi_mem, ⟨psiHomeo, coe_psiHomeo⟩, itinC_eq, ⟨itinCHomeo, coe_itinCHomeo⟩, itinC_charterC⟩

/-! ### (iv) Count match -/

theorem eq_scons (u : ℕ → Bool) : u = scons (u 0) (shift u) := by
  funext n
  cases n <;> rfl

theorem scons_mem {b : Bool} {s : ℕ → Bool} (hs : s ∈ goldenMean)
    (hb : b = true → s 0 = false) : scons b s ∈ goldenMean := by
  intro k
  cases k with
  | zero =>
    rintro ⟨h1, h2⟩
    have := hb h1
    simp only [scons] at h2
    rw [this] at h2
    exact absurd h2 (by simp)
  | succ k => exact hs k

theorem scons_ne (s : ℕ → Bool) : scons false s ≠ scons true s := by
  intro h
  have := congrFun h 0
  simp [scons] at this

theorem shiftPre_of_false {s : ℕ → Bool} (hs : s ∈ goldenMean) (h0 : s 0 = false) :
    {u | u ∈ goldenMean ∧ shift u = s} = {scons false s, scons true s} := by
  ext u
  simp only [Set.mem_ofPred_eq, Set.mem_insert_iff, Set.mem_singleton_iff]
  constructor
  · rintro ⟨_, rfl⟩
    have hu := eq_scons u
    cases h : u 0
    · rw [h] at hu
      exact Or.inl hu
    · rw [h] at hu
      exact Or.inr hu
  · rintro (rfl | rfl)
    · exact ⟨scons_mem hs (by simp), rfl⟩
    · exact ⟨scons_mem hs fun _ => h0, rfl⟩

theorem shiftPre_of_true {s : ℕ → Bool} (hs : s ∈ goldenMean) (h0 : s 0 = true) :
    {u | u ∈ goldenMean ∧ shift u = s} = {scons false s} := by
  ext u
  simp only [Set.mem_ofPred_eq, Set.mem_singleton_iff]
  constructor
  · rintro ⟨hu, rfl⟩
    have he := eq_scons u
    cases h : u 0
    · rw [h] at he
      exact he
    · exact absurd ⟨h, h0⟩ (hu 0)
  · rintro rfl
    exact ⟨scons_mem hs (by simp), rfl⟩

theorem image_preimage_itinC (x : ℤ_[2]) :
    itinC '' (charterC ⁻¹' {x}) = {u | u ∈ goldenMean ∧ shift u = itinC x} := by
  ext u
  constructor
  · rintro ⟨z, hz, rfl⟩
    rw [Set.mem_preimage, Set.mem_singleton_iff] at hz
    exact ⟨itinC_mem z, by rw [← itinC_charterC, hz]⟩
  · rintro ⟨hu, hsh⟩
    obtain ⟨z, rfl⟩ := exists_itinC_eq hu
    refine ⟨z, ?_, rfl⟩
    rw [Set.mem_preimage, Set.mem_singleton_iff]
    apply itinC_injective
    rw [itinC_charterC, hsh]

open scoped Classical in
theorem ncard_preimage_charterC (x : ℤ_[2]) :
    (charterC ⁻¹' {x}).ncard = if (2 : ℤ_[2]) ∣ x then 2 else 1 := by
  by_cases hx : (2 : ℤ_[2]) ∣ x
  · simp only [hx, ↓reduceIte]
    obtain ⟨z, _, _, hne, hpre⟩ := preimage_even hx
    rw [hpre, Set.ncard_pair hne]
  · simp only [hx, ↓reduceIte]
    rw [preimage_odd hx, Set.ncard_singleton]

theorem countMatch_holds : countMatch := by
  refine ⟨fun s hs h0 => ⟨shiftPre_of_false hs h0, ?_⟩, fun s hs h0 => ⟨shiftPre_of_true hs h0, ?_⟩,
    fun x => par_eq_false_iff x, image_preimage_itinC, fun x => ⟨?_, ncard_preimage_charterC x⟩⟩
  · rw [shiftPre_of_false hs h0, Set.ncard_pair (scons_ne s)]
  · rw [shiftPre_of_true hs h0, Set.ncard_singleton]
  · rw [← image_preimage_itinC, Set.ncard_image_of_injective _ itinC_injective]

/-! ### Prefix cylinders: a generating π-system on `{0,1}^N` -/

theorem cyl_nil : cyl [] = Set.univ := by
  ext s
  simp [cyl]

theorem cyl_cons (b : Bool) (w : List Bool) :
    cyl (b :: w) = {s | s 0 = b} ∩ shift ⁻¹' cyl w := by
  ext s
  simp only [cyl, Set.mem_ofPred_eq, Set.mem_inter_iff, Set.mem_preimage, List.length_cons]
  constructor
  · intro h
    exact ⟨h 0 (by omega), fun i hi => h (i + 1) (by omega)⟩
  · rintro ⟨h0, h⟩ i hi
    cases i with
    | zero => simpa using h0
    | succ i =>
      have := h i (by omega)
      simp only [shift] at this
      simpa using this

theorem mem_cyl_pre {s s₀ : ℕ → Bool} {n : ℕ} :
    s ∈ cyl (pre s₀ n) ↔ ∀ i < n, s i = s₀ i := by
  simp only [cyl, Set.mem_ofPred_eq, length_pre]
  constructor
  · intro h i hi
    rw [h i hi, getD_pre hi]
  · intro h i hi
    rw [h i hi, getD_pre hi]

theorem self_mem_cyl_pre (s : ℕ → Bool) (n : ℕ) : s ∈ cyl (pre s n) :=
  mem_cyl_pre.mpr fun _ _ => rfl

theorem measurableSet_cyl (w : List Bool) : MeasurableSet (cyl w) := by
  have : cyl w = ⋂ (i : ℕ) (_ : i < w.length), (fun s : ℕ → Bool => s i) ⁻¹' {w.getD i false} := by
    ext s
    simp [cyl]
  rw [this]
  exact MeasurableSet.iInter fun i => MeasurableSet.iInter fun _ =>
    measurable_pi_apply i (measurableSet_singleton _)

theorem isPiSystem_cyl : IsPiSystem (Set.range cyl) := by
  rintro _ ⟨u, rfl⟩ _ ⟨v, rfl⟩ ⟨s₀, hu, hv⟩
  refine ⟨pre s₀ (max u.length v.length), ?_⟩
  ext s
  rw [mem_cyl_pre]
  constructor
  · intro h
    refine ⟨fun i hi => ?_, fun i hi => ?_⟩
    · rw [h i (lt_max_of_lt_left hi), hu i hi]
    · rw [h i (lt_max_of_lt_right hi), hv i hi]
  · rintro ⟨h1, h2⟩ i hi
    rcases lt_max_iff.mp hi with hi | hi
    · rw [h1 i hi, hu i hi]
    · rw [h2 i hi, hv i hi]

theorem generateFrom_cyl :
    (MeasurableSpace.pi : MeasurableSpace (ℕ → Bool)) =
      MeasurableSpace.generateFrom (Set.range cyl) := by
  apply le_antisymm
  · rw [MeasurableSpace.pi_eq_generateFrom_projections]
    refine MeasurableSpace.generateFrom_le ?_
    rintro _ ⟨i, A, -, rfl⟩
    have : Function.eval i ⁻¹' A =
        ⋃ (w : List Bool) (_ : w.length = i + 1 ∧ w.getD i false ∈ A), cyl w := by
      ext s
      simp only [Set.mem_preimage, Function.eval, Set.mem_iUnion, exists_prop]
      constructor
      · intro hs
        refine ⟨pre s (i + 1), ⟨length_pre s (i + 1), ?_⟩, self_mem_cyl_pre s (i + 1)⟩
        rw [getD_pre (Nat.lt_succ_self i)]
        exact hs
      · rintro ⟨w, ⟨hw, hA⟩, hs⟩
        rw [hs i (by omega)]
        exact hA
    rw [this]
    exact MeasurableSet.iUnion fun w => MeasurableSet.iUnion fun _ =>
      MeasurableSpace.measurableSet_generateFrom ⟨w, rfl⟩
  · refine MeasurableSpace.generateFrom_le ?_
    rintro _ ⟨w, rfl⟩
    exact measurableSet_cyl w

/-- Finite measures on `{0,1}^N` agreeing on prefix cylinders are equal. -/
theorem ext_cyl {μ ν : Measure (ℕ → Bool)} [IsFiniteMeasure μ]
    (h : ∀ w, μ (cyl w) = ν (cyl w)) : μ = ν :=
  ext_of_generate_finite (Set.range cyl) generateFrom_cyl isPiSystem_cyl
    (by rintro _ ⟨w, rfl⟩; exact h w) (by rw [← cyl_nil]; exact h [])

theorem measurable_shift : Measurable shift :=
  measurable_pi_iff.mpr fun k => measurable_pi_apply (k + 1)

theorem measurableSet_first (b : Bool) : MeasurableSet {t : ℕ → Bool | t 0 = b} := by
  have := (measurableSet_singleton b).preimage (measurable_pi_apply (X := fun _ : ℕ => Bool) 0)
  exact this

/-! ### The Bernoulli measure -/

theorem coinHalf_singleton (b : Bool) : coinHalf {b} = 1 / 2 := by
  cases b <;> simp [coinHalf]

instance instIsProbabilityMeasureCoinHalfL30 : IsProbabilityMeasure coinHalf := by
  constructor
  rw [show (Set.univ : Set Bool) = {false} ∪ {true} by ext b; cases b <;> simp,
    measure_union (by simp) (measurableSet_singleton _), coinHalf_singleton, coinHalf_singleton,
    ENNReal.add_halves]

theorem bernoulliHalf_cyl (w : List Bool) : bernoulliHalf (cyl w) = (1 / 2) ^ w.length := by
  have : cyl w = Set.pi (↑(Finset.range w.length)) fun i => {w.getD i false} := by
    ext s
    simp [cyl, Set.mem_pi]
  rw [this, bernoulliHalf, Measure.infinitePi_pi _ fun i _ => measurableSet_singleton _]
  simp [coinHalf_singleton]

instance instIsProbabilityMeasureBernoulliHalfL30 : IsProbabilityMeasure bernoulliHalf := by
  unfold bernoulliHalf
  infer_instance

/-- Bernoulli independence of the first coordinate:
`bern({t_0 = b} ∩ sigma⁻¹ A) = bern(A) / 2`. -/
theorem bernoulliHalf_first {A : Set (ℕ → Bool)} (hA : MeasurableSet A) (b : Bool) :
    bernoulliHalf ({t | t 0 = b} ∩ shift ⁻¹' A) = 1 / 2 * bernoulliHalf A := by
  have hm : (bernoulliHalf.restrict {t | t 0 = b}).map shift = (1 / 2 : ℝ≥0∞) • bernoulliHalf := by
    refine ext_cyl fun w => ?_
    rw [Measure.map_apply measurable_shift (measurableSet_cyl w),
      Measure.restrict_apply (measurable_shift (measurableSet_cyl w)), Set.inter_comm,
      ← cyl_cons, bernoulliHalf_cyl, Measure.smul_apply, bernoulliHalf_cyl, smul_eq_mul,
      List.length_cons, pow_succ, mul_comm]
  have := congrArg (fun μ : Measure (ℕ → Bool) => μ A) hm
  simp only [Measure.map_apply measurable_shift hA, Measure.restrict_apply (measurable_shift hA),
    Measure.smul_apply, smul_eq_mul] at this
  rw [Set.inter_comm]
  exact this

theorem bernoulliHalf_shift : bernoulliHalf.map shift = bernoulliHalf := by
  refine ext_cyl fun w => ?_
  rw [Measure.map_apply measurable_shift (measurableSet_cyl w)]
  have hsplit : shift ⁻¹' cyl w =
      ({t | t 0 = false} ∩ shift ⁻¹' cyl w) ∪ ({t | t 0 = true} ∩ shift ⁻¹' cyl w) := by
    ext t
    cases h : t 0 <;> simp [h]
  have hmeas : MeasurableSet ({t : ℕ → Bool | t 0 = true} ∩ shift ⁻¹' cyl w) :=
    (measurableSet_first true).inter (measurable_shift (measurableSet_cyl w))
  rw [hsplit, measure_union _ hmeas,
    bernoulliHalf_first (measurableSet_cyl w), bernoulliHalf_first (measurableSet_cyl w),
    ← add_mul, ENNReal.add_halves, one_mul]
  rw [Set.disjoint_left]
  rintro t ⟨h1, -⟩ ⟨h2, -⟩
  simp only [Set.mem_ofPred_eq] at h1 h2
  rw [h1] at h2
  exact absurd h2 (by simp)

/-! ### Haar measure on residue classes -/

instance instIsProbabilityMeasureHaarZ2L30 : IsProbabilityMeasure haarZ2 := by
  constructor
  have := Measure.addHaarMeasure_self (K₀ := (⊤ : TopologicalSpace.PositiveCompacts ℤ_[2]))
  simpa [haarZ2] using this

instance instIsAddLeftInvariantHaarZ2L30 : haarZ2.IsAddLeftInvariant := by
  unfold haarZ2
  infer_instance

/-- The residue class `c + 2^k Z_2`. -/
def cls (c : ℤ_[2]) (k : ℕ) : Set ℤ_[2] :=
  {x | (2 : ℤ_[2]) ^ k ∣ x - c}

theorem cls_eq_closedBall (c : ℤ_[2]) (k : ℕ) :
    cls c k = Metric.closedBall c ((1 / 2 : ℝ) ^ k) := by
  ext x
  rw [Metric.mem_closedBall, dist_eq_norm, ← two_pow_dvd_iff_norm_le]
  rfl

theorem measurableSet_cls (c : ℤ_[2]) (k : ℕ) : MeasurableSet (cls c k) := by
  rw [cls_eq_closedBall]
  exact Metric.isClosed_closedBall.measurableSet

theorem mem_cls_val_iff (k : ℕ) (r : ZMod (2 ^ k)) (x : ℤ_[2]) :
    x ∈ cls ((r.val : ℕ) : ℤ_[2]) k ↔ PadicInt.toZModPow k x = r := by
  rw [cls, Set.mem_ofPred_eq, ← toZModPow_eq_iff, natCast_val_toZModPow]

theorem haarZ2_cls_eq (c : ℤ_[2]) (k : ℕ) : haarZ2 (cls c k) = haarZ2 (cls 0 k) := by
  have : cls c k = (fun h => -c + h) ⁻¹' cls 0 k := by
    ext x
    simp only [cls, Set.mem_ofPred_eq, Set.mem_preimage, sub_zero]
    rw [neg_add_eq_sub]
  rw [this, measure_preimage_add]

theorem haarZ2_cls (c : ℤ_[2]) (k : ℕ) : haarZ2 (cls c k) = (1 / 2) ^ k := by
  have hU : (Set.univ : Set ℤ_[2]) = ⋃ r : ZMod (2 ^ k), cls ((r.val : ℕ) : ℤ_[2]) k := by
    ext x
    simp only [Set.mem_univ, Set.mem_iUnion, true_iff]
    exact ⟨PadicInt.toZModPow k x, (mem_cls_val_iff k _ x).mpr rfl⟩
  have hdisj : Pairwise (Function.onFun Disjoint fun r : ZMod (2 ^ k) =>
      cls ((r.val : ℕ) : ℤ_[2]) k) := by
    intro r r' hne
    rw [Function.onFun, Set.disjoint_left]
    intro x h1 h2
    rw [mem_cls_val_iff] at h1 h2
    exact hne (h1.symm.trans h2)
  have h1 := measure_univ (μ := haarZ2)
  rw [hU, measure_iUnion hdisj fun r => measurableSet_cls _ k, tsum_fintype] at h1
  simp only [haarZ2_cls_eq _ k, Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul] at h1
  rw [haarZ2_cls_eq c k, one_div, ← ENNReal.inv_pow]
  apply ENNReal.eq_inv_of_mul_eq_one_left
  rw [mul_comm]
  exact_mod_cast h1

/-- The T-parity cylinder of a word is a residue class. -/
theorem itinT_preimage_cyl (w : List Bool) :
    ∃ c : ℤ_[2], itinT ⁻¹' cyl w = cls c w.length := by
  obtain ⟨r, hr⟩ := (terrasMap_bijective w.length).2 fun i => w.getD i false
  refine ⟨((r.val : ℕ) : ℤ_[2]), ?_⟩
  ext x
  rw [mem_cls_val_iff, Set.mem_preimage]
  constructor
  · intro hx
    apply terrasMap_injective
    rw [hr, terrasMap_toZModPow]
    funext i
    exact hx i i.2
  · intro hx i hi
    have := congrFun (terrasMap_toZModPow w.length x) ⟨i, hi⟩
    rw [hx, hr] at this
    exact this.symm

theorem map_itinT_haarZ2 : haarZ2.map itinT = bernoulliHalf := by
  refine ext_cyl fun w => ?_
  rw [Measure.map_apply continuous_itinT.measurable (measurableSet_cyl w), bernoulliHalf_cyl]
  obtain ⟨c, hc⟩ := itinT_preimage_cyl w
  rw [hc, haarZ2_cls]

theorem fullShiftConjugacy_holds : fullShiftConjugacy :=
  ⟨fullShift_finite, itinT_depends, ⟨itinTHomeo, coe_itinTHomeo⟩, itinT_shortcutT,
    map_itinT_haarZ2⟩

/-! ### (v) The Markov data and the Markov weights -/

theorem gmStat_add : gmStat false + gmStat true = 1 := by
  simp only [gmStat]
  rw [← ENNReal.toReal_eq_toReal_iff' (by finiteness) (by finiteness),
    ENNReal.toReal_add (by finiteness) (by finiteness)]
  simp [ENNReal.toReal_div]
  norm_num

theorem gmStat_stationary (b : Bool) :
    gmStat false * gmTrans false b + gmStat true * gmTrans true b = gmStat b := by
  cases b <;> simp only [gmStat, gmTrans] <;>
    rw [← ENNReal.toReal_eq_toReal_iff' (by finiteness) (by finiteness),
      ENNReal.toReal_add (by finiteness) (by finiteness)] <;>
    simp [ENNReal.toReal_mul, ENNReal.toReal_div] <;> norm_num

theorem markovData_holds : markovData := by
  refine ⟨gmStat_add, fun a => ?_, gmStat_stationary⟩
  cases a
  · simp only [gmTrans]
    exact ENNReal.add_halves 1
  · simp [gmTrans]

theorem chainWeight_append_tt (a : Bool) (u : List Bool) :
    chainWeight a (u ++ [true, true]) = 0 := by
  induction u generalizing a with
  | nil => cases a <;> simp [chainWeight, gmTrans]
  | cons c u ih => rw [List.cons_append, chainWeight, ih, mul_zero]

theorem markovWeight_append_tt (u : List Bool) : markovWeight (u ++ [true, true]) = 0 := by
  cases u with
  | nil => simp [markovWeight, chainWeight, gmTrans]
  | cons c u => rw [List.cons_append, markovWeight, chainWeight_append_tt, mul_zero]

/-- The geometric cylinder bound: of any two consecutive transitions at least
one leaves state 0 and carries probability 1/2. -/
theorem chainWeight_le (a : Bool) (w : List Bool) :
    chainWeight a w ≤ (1 / 2) ^ ((w.length + (if a then 0 else 1)) / 2) := by
  induction w generalizing a with
  | nil =>
    cases a <;> simp [chainWeight]
  | cons c w ih =>
    rw [chainWeight, List.length_cons]
    cases a
    · simp only [gmTrans, Bool.false_eq_true, ↓reduceIte]
      calc 1 / 2 * chainWeight c w ≤ 1 / 2 * (1 / 2) ^ ((w.length + (if c then 0 else 1)) / 2) :=
            mul_le_mul' le_rfl (ih c)
        _ ≤ 1 / 2 * (1 / 2) ^ (w.length / 2) :=
            mul_le_mul' le_rfl (pow_le_pow_right_of_le_one' (by norm_num) (by omega))
        _ = (1 / 2) ^ ((w.length + 1 + 1) / 2) := by
            rw [show (w.length + 1 + 1) / 2 = w.length / 2 + 1 by omega, pow_succ, mul_comm]
    · cases c
      · simp only [gmTrans, one_mul, ↓reduceIte, add_zero]
        have := ih false
        simp only [Bool.false_eq_true, ↓reduceIte] at this
        exact this
      · simp [gmTrans]

theorem markovWeight_cons_le (a : Bool) (w : List Bool) :
    markovWeight (a :: w) ≤ (1 / 2) ^ (w.length / 2) := by
  rw [markovWeight]
  have hs : gmStat a ≤ 1 := by
    cases a <;> simp only [gmStat] <;> exact ENNReal.div_le_of_le_mul (by norm_num)
  calc gmStat a * chainWeight a w ≤ 1 * (1 / 2) ^ ((w.length + (if a then 0 else 1)) / 2) :=
        mul_le_mul' hs (chainWeight_le a w)
    _ ≤ (1 / 2) ^ (w.length / 2) := by
        rw [one_mul]
        exact pow_le_pow_right_of_le_one' (by norm_num) (by omega)

theorem markovWeight_shift (w : List Bool) :
    markovWeight (false :: w) + markovWeight (true :: w) = markovWeight w := by
  cases w with
  | nil =>
    simp only [markovWeight, chainWeight, mul_one]
    exact gmStat_add
  | cons c w =>
    simp only [markovWeight, chainWeight]
    rw [← mul_assoc, ← mul_assoc, ← add_mul, gmStat_stationary]

/-! ### (v) Existence of the Markov measure: a weighted push of Bernoulli by psi -/

theorem shift_psi_of_false {t : ℕ → Bool} (h : t 0 = false) : shift (psi t) = psi (shift t) :=
  funext fun n => psi_succ_of_false h n

theorem shift_shift_psi_of_true {t : ℕ → Bool} (h : t 0 = true) :
    shift (shift (psi t)) = psi (shift t) :=
  funext fun n => psi_succ_succ_of_true h n

theorem psi_preimage_cyl_false (w : List Bool) :
    psi ⁻¹' cyl (false :: w) = {t | t 0 = false} ∩ shift ⁻¹' (psi ⁻¹' cyl w) := by
  ext t
  rw [cyl_cons]
  simp only [Set.mem_preimage, Set.mem_inter_iff, Set.mem_ofPred_eq, psi_zero]
  constructor
  · rintro ⟨h0, h⟩
    exact ⟨h0, by rw [← shift_psi_of_false h0]; exact h⟩
  · rintro ⟨h0, h⟩
    exact ⟨h0, by rw [shift_psi_of_false h0]; exact h⟩

theorem psi_preimage_cyl_true_nil : psi ⁻¹' cyl [true] = {t | t 0 = true} := by
  ext t
  rw [cyl_cons, cyl_nil]
  simp [psi_zero]

theorem psi_preimage_cyl_true_false (w : List Bool) :
    psi ⁻¹' cyl (true :: false :: w) = {t | t 0 = true} ∩ shift ⁻¹' (psi ⁻¹' cyl w) := by
  ext t
  rw [cyl_cons, cyl_cons]
  simp only [Set.mem_preimage, Set.mem_inter_iff, Set.mem_ofPred_eq, psi_zero]
  constructor
  · rintro ⟨h0, -, h⟩
    exact ⟨h0, by rw [← shift_shift_psi_of_true h0]; exact h⟩
  · rintro ⟨h0, h⟩
    refine ⟨h0, ?_, by rw [shift_shift_psi_of_true h0]; exact h⟩
    exact psi_one_of_true h0

theorem psi_preimage_cyl_true_true (w : List Bool) :
    psi ⁻¹' cyl (true :: true :: w) = ∅ := by
  ext t
  rw [cyl_cons, cyl_cons]
  simp only [Set.mem_preimage, Set.mem_inter_iff, Set.mem_ofPred_eq, psi_zero,
    Set.mem_empty_iff_false, iff_false, not_and]
  intro h0 h1
  have : psi t 1 = true := h1
  rw [psi_one_of_true h0] at this
  exact absurd this (by simp)

theorem measurableSet_psi_preimage_cyl (w : List Bool) : MeasurableSet (psi ⁻¹' cyl w) :=
  continuous_psi.measurable (measurableSet_cyl w)

theorem bernoulliHalf_first_set (b : Bool) : bernoulliHalf {t | t 0 = b} = 1 / 2 := by
  have := bernoulliHalf_first MeasurableSet.univ b
  rw [Set.preimage_univ, Set.inter_univ, measure_univ, mul_one] at this
  exact this

/-- `2 * bern(psi⁻¹ [b w]) = P(b -> w_0) * ...`, by the block recursion. -/
theorem two_mul_bernoulliHalf_psi (b : Bool) (w : List Bool) :
    2 * bernoulliHalf (psi ⁻¹' cyl (b :: w)) = chainWeight b w := by
  have hhalf : ∀ a : ℝ≥0∞, 2 * (1 / 2 * a) = a := fun a => by
    rw [← mul_assoc, ENNReal.mul_div_cancel (by norm_num) (by norm_num), one_mul]
  induction w generalizing b with
  | nil =>
    cases b
    · rw [psi_preimage_cyl_false, cyl_nil, Set.preimage_univ, Set.preimage_univ, Set.inter_univ,
        bernoulliHalf_first_set, chainWeight, ENNReal.mul_div_cancel (by norm_num) (by norm_num)]
    · rw [psi_preimage_cyl_true_nil, bernoulliHalf_first_set, chainWeight,
        ENNReal.mul_div_cancel (by norm_num) (by norm_num)]
  | cons c w ih =>
    cases b
    · rw [psi_preimage_cyl_false, bernoulliHalf_first (measurableSet_psi_preimage_cyl _),
        hhalf, chainWeight, gmTrans, ← ih c, ← mul_assoc,
        ENNReal.div_mul_cancel (by norm_num) (by norm_num), one_mul]
    · cases c
      · rw [psi_preimage_cyl_true_false, bernoulliHalf_first (measurableSet_psi_preimage_cyl _),
          hhalf, chainWeight, gmTrans, one_mul, ← ih false, psi_preimage_cyl_false,
          bernoulliHalf_first (measurableSet_psi_preimage_cyl _), hhalf]
      · rw [psi_preimage_cyl_true_true, measure_empty, mul_zero, chainWeight, gmTrans, zero_mul]

/-- The Markov measure as the push by `psi` of the Bernoulli measure with
first-symbol density `2 * stat`. -/
noncomputable def markovMu : Measure (ℕ → Bool) :=
  ((2 * gmStat false) • bernoulliHalf.restrict {t | t 0 = false} +
    (2 * gmStat true) • bernoulliHalf.restrict {t | t 0 = true}).map psi

theorem psi_preimage_cyl_cons_subset (b : Bool) (w : List Bool) :
    psi ⁻¹' cyl (b :: w) ⊆ {t | t 0 = b} := by
  intro t ht
  rw [Set.mem_preimage, cyl_cons] at ht
  have := ht.1
  simp only [Set.mem_ofPred_eq, psi_zero] at this
  exact this

theorem markovMu_cyl (w : List Bool) : markovMu (cyl w) = markovWeight w := by
  rw [markovMu, Measure.map_apply continuous_psi.measurable (measurableSet_cyl w),
    Measure.add_apply, Measure.smul_apply, Measure.smul_apply, smul_eq_mul, smul_eq_mul,
    Measure.restrict_apply (measurableSet_psi_preimage_cyl w),
    Measure.restrict_apply (measurableSet_psi_preimage_cyl w)]
  have hhalf : ∀ a : ℝ≥0∞, 2 * a * (1 / 2) = a := fun a => by
    rw [mul_comm, ← mul_assoc, ENNReal.div_mul_cancel (by norm_num) (by norm_num), one_mul]
  cases w with
  | nil =>
    rw [cyl_nil, Set.preimage_univ, Set.univ_inter, Set.univ_inter, bernoulliHalf_first_set,
      bernoulliHalf_first_set, hhalf, hhalf, gmStat_add, markovWeight]
  | cons b w =>
    have hsub := psi_preimage_cyl_cons_subset b w
    have hdisj : ∀ c : Bool, c ≠ b → psi ⁻¹' cyl (b :: w) ∩ {t | t 0 = c} = ∅ := by
      intro c hc
      ext t
      simp only [Set.mem_inter_iff, Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false,
        not_and]
      intro ht htc
      exact hc (htc.symm.trans (hsub ht))
    rw [markovWeight, ← two_mul_bernoulliHalf_psi]
    cases b
    · rw [Set.inter_eq_left.mpr hsub, hdisj true (by simp), measure_empty, mul_zero, add_zero,
        mul_assoc, mul_left_comm]
    · rw [Set.inter_eq_left.mpr hsub, hdisj false (by simp), measure_empty, mul_zero, zero_add,
        mul_assoc, mul_left_comm]

theorem isGMMarkov_markovMu : IsGMMarkov markovMu :=
  markovMu_cyl

/-! ### (v) Uniqueness and invariance of the Markov measure -/

theorem IsGMMarkov.univ {μ : Measure (ℕ → Bool)} (hμ : IsGMMarkov μ) : μ Set.univ = 1 := by
  rw [← cyl_nil, hμ, markovWeight]

theorem IsGMMarkov.isProbabilityMeasure {μ : Measure (ℕ → Bool)} (hμ : IsGMMarkov μ) :
    IsProbabilityMeasure μ :=
  ⟨hμ.univ⟩

theorem IsGMMarkov.unique {μ ν : Measure (ℕ → Bool)} (hμ : IsGMMarkov μ) (hν : IsGMMarkov ν) :
    μ = ν := by
  have := hμ.isProbabilityMeasure
  exact ext_cyl fun w => by rw [hμ, hν]

theorem pre_add_two (s : ℕ → Bool) (k : ℕ) : pre s (k + 2) = pre s k ++ [s k, s (k + 1)] := by
  rw [pre_succ, pre_succ, List.append_assoc]
  rfl

theorem IsGMMarkov.compl_goldenMean {μ : Measure (ℕ → Bool)} (hμ : IsGMMarkov μ) :
    μ goldenMeanᶜ = 0 := by
  have hsub : goldenMeanᶜ ⊆ ⋃ u : List Bool, cyl (u ++ [true, true]) := by
    intro s hs
    simp only [goldenMean, Set.mem_compl_iff, Set.mem_ofPred_eq, not_forall, not_not] at hs
    obtain ⟨k, h1, h2⟩ := hs
    refine Set.mem_iUnion.mpr ⟨pre s k, ?_⟩
    have := self_mem_cyl_pre s (k + 2)
    rwa [pre_add_two, h1, h2] at this
  exact measure_mono_null hsub (measure_iUnion_null fun u => by
    rw [hμ, markovWeight_append_tt])

theorem shift_preimage_cyl (w : List Bool) :
    shift ⁻¹' cyl w = cyl (false :: w) ∪ cyl (true :: w) := by
  ext s
  rw [cyl_cons, cyl_cons]
  cases h : s 0 <;> simp [h]

theorem IsGMMarkov.map_shift {μ : Measure (ℕ → Bool)} (hμ : IsGMMarkov μ) : μ.map shift = μ := by
  have := hμ.isProbabilityMeasure
  refine ext_cyl fun w => ?_
  rw [Measure.map_apply measurable_shift (measurableSet_cyl w), shift_preimage_cyl,
    measure_union _ (measurableSet_cyl _), hμ, hμ, hμ, markovWeight_shift]
  rw [Set.disjoint_left]
  intro s h1 h2
  have e1 := h1 0 (by simp)
  have e2 := h2 0 (by simp)
  simp only [List.getD_cons_zero] at e1 e2
  rw [e1] at e2
  exact absurd e2 (by simp)

/-! ### (v) The pulled-back measure `nu` on `Z_2` -/

theorem measurableSet_goldenMean : MeasurableSet goldenMean := by
  have : goldenMean = ⋂ k : ℕ, ({t : ℕ → Bool | t k = true} ∩ {t | t (k + 1) = true})ᶜ := by
    ext s
    simp [goldenMean]
  rw [this]
  refine MeasurableSet.iInter fun k => (MeasurableSet.inter ?_ ?_).compl
  · exact (measurableSet_singleton true).preimage (measurable_pi_apply (X := fun _ : ℕ => Bool) k)
  · exact (measurableSet_singleton true).preimage
      (measurable_pi_apply (X := fun _ : ℕ => Bool) (k + 1))

theorem itinC_invFun {s : ℕ → Bool} (hs : s ∈ goldenMean) :
    itinC (Function.invFun itinC s) = s :=
  Function.invFun_eq (exists_itinC_eq hs)

theorem measurable_invFun_itinC : Measurable (Function.invFun itinC) := by
  refine measurable_of_restrict_of_restrict_compl measurableSet_goldenMean ?_ ?_
  · have : goldenMean.domRestrict (Function.invFun itinC) = fun s => itinCHomeo.symm s := by
      funext s
      apply itinC_injective
      rw [Set.domRestrict_apply, itinC_invFun s.2, ← coe_itinCHomeo, Homeomorph.apply_symm_apply]
    rw [this]
    exact itinCHomeo.symm.continuous.measurable
  · refine measurable_const' fun s s' => ?_
    have hn : ∀ s : (goldenMeanᶜ : Set (ℕ → Bool)), ¬ ∃ x, itinC x = s := by
      rintro s ⟨x, hx⟩
      exact s.2 (hx ▸ itinC_mem x)
    rw [Set.domRestrict_apply, Set.domRestrict_apply, Function.invFun_neg (hn s),
      Function.invFun_neg (hn s')]

theorem pushNu_apply (μ : Measure (ℕ → Bool)) {A : Set ℤ_[2]} (hA : MeasurableSet A) :
    pushNu μ A = μ (Function.invFun itinC ⁻¹' A) :=
  Measure.map_apply measurable_invFun_itinC hA

theorem pushNu_isProbabilityMeasure {μ : Measure (ℕ → Bool)} (hμ : IsGMMarkov μ) :
    IsProbabilityMeasure (pushNu μ) := by
  have := hμ.isProbabilityMeasure
  exact (Measure.isProbabilityMeasure_map_iff measurable_invFun_itinC.aemeasurable).mpr this

theorem pushNu_map_charterC {μ : Measure (ℕ → Bool)} (hμ : IsGMMarkov μ) :
    (pushNu μ).map charterC = pushNu μ := by
  unfold pushNu
  rw [Measure.map_map continuous_charterC.measurable measurable_invFun_itinC]
  have hae : charterC ∘ Function.invFun itinC =ᵐ[μ] Function.invFun itinC ∘ shift := by
    have hmem : goldenMean ∈ ae μ := mem_ae_iff.mpr hμ.compl_goldenMean
    filter_upwards [hmem] with s hs
    apply itinC_injective
    simp only [Function.comp]
    rw [itinC_charterC, itinC_invFun hs, itinC_invFun (shift_mem hs)]
  rw [Measure.map_congr hae, ← Measure.map_map measurable_invFun_itinC measurable_shift,
    hμ.map_shift]

theorem measurableSet_odds : MeasurableSet odds := by
  have : odds = par ⁻¹' {true} := by
    ext x
    simp [odds, par_eq_true_iff]
  rw [this]
  exact continuous_par.measurable (measurableSet_singleton _)

theorem pushNu_odds {μ : Measure (ℕ → Bool)} (hμ : IsGMMarkov μ) : pushNu μ odds = 1 / 3 := by
  rw [pushNu_apply μ measurableSet_odds, ← measure_inter_conull hμ.compl_goldenMean]
  have : Function.invFun itinC ⁻¹' odds ∩ goldenMean = cyl [true] ∩ goldenMean := by
    ext s
    simp only [Set.mem_inter_iff, Set.mem_preimage, and_congr_left_iff]
    intro hs
    rw [show (Function.invFun itinC s ∈ odds) ↔ itinC (Function.invFun itinC s) 0 = true from
      (par_eq_true_iff _).symm, itinC_invFun hs, cyl_cons, cyl_nil]
    simp
  rw [this, measure_inter_conull hμ.compl_goldenMean, hμ]
  simp [markovWeight, chainWeight, gmStat]

theorem IsGMMarkov.singleton {μ : Measure (ℕ → Bool)} (hμ : IsGMMarkov μ) (s : ℕ → Bool) :
    μ {s} = 0 := by
  have hb : ∀ n : ℕ, μ {s} ≤ (1 / 2) ^ n := by
    intro n
    calc μ {s} ≤ μ (cyl (pre s (2 * n + 1))) :=
          measure_mono (Set.singleton_subset_iff.mpr (self_mem_cyl_pre s _))
      _ = markovWeight (pre s (2 * n + 1)) := hμ _
      _ ≤ (1 / 2) ^ ((pre (shift s) (2 * n)).length / 2) := by
          rw [pre_succ']
          exact markovWeight_cons_le _ _
      _ = (1 / 2) ^ n := by
          rw [length_pre]
          congr 1
          omega
  have ht := ENNReal.tendsto_pow_atTop_nhds_zero_iff.mpr (by norm_num : (1 / 2 : ℝ≥0∞) < 1)
  exact le_antisymm (ge_of_tendsto' ht hb) zero_le

theorem pushNu_singleton {μ : Measure (ℕ → Bool)} (hμ : IsGMMarkov μ) (x : ℤ_[2]) :
    pushNu μ {x} = 0 := by
  rw [pushNu_apply μ (measurableSet_singleton x), ← measure_inter_conull hμ.compl_goldenMean]
  refine measure_mono_null ?_ (hμ.singleton (itinC x))
  rintro s ⟨hs1, hs2⟩
  rw [Set.mem_preimage, Set.mem_singleton_iff] at hs1
  rw [Set.mem_singleton_iff, ← itinC_invFun hs2, hs1]

theorem pushNu_posInts {μ : Measure (ℕ → Bool)} (hμ : IsGMMarkov μ) : pushNu μ posInts = 0 := by
  have hc : posInts.Countable :=
    (Set.countable_range fun n : ℕ => (n : ℤ_[2])).mono (by rintro x ⟨n, -, rfl⟩; exact ⟨n, rfl⟩)
  have : NullSingletonClass (pushNu μ) := ⟨pushNu_singleton hμ⟩
  exact hc.measure_zero _

theorem markovMeasure_holds : markovMeasure :=
  ⟨⟨markovMu, isGMMarkov_markovMu⟩, fun _ _ hμ hν => hμ.unique hν, fun _ hμ =>
    ⟨hμ.compl_goldenMean, hμ.map_shift, pushNu_isProbabilityMeasure hμ, pushNu_map_charterC hμ,
      pushNu_odds hμ, pushNu_singleton hμ, pushNu_posInts hμ⟩⟩

/-! ### (v) Haar measure: T-invariance and the C-defect on balls -/

theorem norm_eq_half_pow {y : ℤ_[2]} (hy : y ≠ 0) : ∃ v : ℕ, ‖y‖ = (1 / 2 : ℝ) ^ v :=
  ⟨y.valuation, by
    rw [PadicInt.norm_eq_zpow_neg_valuation hy]
    simp [zpow_neg, zpow_natCast, one_div, inv_pow]⟩

theorem closedBall_eq_cls (c : ℤ_[2]) {r : ℝ} (hr : 0 < r) :
    ∃ k : ℕ, Metric.closedBall c r = cls c k := by
  classical
  have hex : ∃ n : ℕ, (1 / 2 : ℝ) ^ n ≤ r := by
    obtain ⟨n, hn⟩ := exists_pow_lt_of_lt_one hr (by norm_num : (1 / 2 : ℝ) < 1)
    exact ⟨n, hn.le⟩
  refine ⟨Nat.find hex, ?_⟩
  ext x
  rw [Metric.mem_closedBall, dist_eq_norm, cls, Set.mem_ofPred_eq, two_pow_dvd_iff_norm_le]
  constructor
  · intro h
    by_cases h0 : x - c = 0
    · rw [h0, norm_zero]
      positivity
    · obtain ⟨v, hv⟩ := norm_eq_half_pow h0
      rw [hv] at h ⊢
      exact pow_le_pow_of_le_one (by norm_num) (by norm_num) (Nat.find_min' hex h)
  · intro h
    exact le_trans h (Nat.find_spec hex)

theorem ball_eq_cls (c : ℤ_[2]) {r : ℝ} (hr : 0 < r) :
    ∃ k : ℕ, Metric.ball c r = cls c k := by
  classical
  have hex : ∃ n : ℕ, (1 / 2 : ℝ) ^ n < r :=
    exists_pow_lt_of_lt_one hr (by norm_num : (1 / 2 : ℝ) < 1)
  refine ⟨Nat.find hex, ?_⟩
  ext x
  rw [Metric.mem_ball, dist_eq_norm, cls, Set.mem_ofPred_eq, two_pow_dvd_iff_norm_le]
  constructor
  · intro h
    by_cases h0 : x - c = 0
    · rw [h0, norm_zero]
      positivity
    · obtain ⟨v, hv⟩ := norm_eq_half_pow h0
      rw [hv] at h ⊢
      exact pow_le_pow_of_le_one (by norm_num) (by norm_num) (Nat.find_min' hex h)
  · intro h
    exact lt_of_le_of_lt h (Nat.find_spec hex)

theorem IsBall.eq_cls {B : Set ℤ_[2]} (hB : IsBall B) : ∃ c : ℤ_[2], ∃ k : ℕ, B = cls c k := by
  obtain ⟨c, r, hr, rfl | rfl⟩ := hB
  · obtain ⟨k, hk⟩ := ball_eq_cls c hr
    exact ⟨c, k, hk⟩
  · obtain ⟨k, hk⟩ := closedBall_eq_cls c hr
    exact ⟨c, k, hk⟩

theorem mem_cls_self (c : ℤ_[2]) (k : ℕ) : c ∈ cls c k := by
  simp [cls]

theorem cls_zero (c : ℤ_[2]) : cls c 0 = Set.univ := by
  ext x
  simp [cls]

theorem not_two_dvd_third {c u : ℤ_[2]} (hc : (2 : ℤ_[2]) ∣ c) (hu : 3 * u = 1) :
    ¬ (2 : ℤ_[2]) ∣ u * (c - 1) := by
  intro hz
  apply not_two_dvd_one
  have h1 : (2 : ℤ_[2]) ∣ 3 * (u * (c - 1)) := dvd_mul_of_dvd_right hz 3
  have h2 : 3 * (u * (c - 1)) = c - 1 := by linear_combination (c - 1) * hu
  rw [h2] at h1
  have := dvd_sub hc h1
  simpa using this

/-- The even branch: `C x ∈ c + 2^k Z_2` with `x` even iff `x ∈ 2c + 2^(k+1) Z_2`. -/
theorem even_mem_preimage_iff {c x : ℤ_[2]} {k : ℕ} :
    ((2 : ℤ_[2]) ∣ x ∧ charterC x ∈ cls c k) ↔ x ∈ cls (2 * c) (k + 1) := by
  simp only [cls, Set.mem_ofPred_eq]
  constructor
  · rintro ⟨hx, m, hm⟩
    rw [charterC_of_even hx] at hm
    have e := two_mul_half hx
    exact ⟨m, by linear_combination -e + 2 * hm⟩
  · rintro ⟨m, hm⟩
    have hx : (2 : ℤ_[2]) ∣ x := ⟨c + 2 ^ k * m, by linear_combination hm⟩
    refine ⟨hx, m, ?_⟩
    rw [charterC_of_even hx]
    have e := two_mul_half hx
    apply mul_left_cancel₀ (two_ne_zero (α := ℤ_[2]))
    linear_combination e + hm

theorem preimage_cls_of_even {c : ℤ_[2]} {k : ℕ} (hc : (2 : ℤ_[2]) ∣ c) (hk : 1 ≤ k)
    {u : ℤ_[2]} (hu : 3 * u = 1) :
    charterC ⁻¹' cls c k = cls (2 * c) (k + 1) ∪ cls (u * (c - 1)) k := by
  ext x
  rw [Set.mem_preimage, Set.mem_union, ← even_mem_preimage_iff]
  constructor
  · intro h
    by_cases hx : (2 : ℤ_[2]) ∣ x
    · exact Or.inl ⟨hx, h⟩
    · right
      rw [charterC_of_odd hx] at h
      obtain ⟨m, hm⟩ := h
      exact ⟨u * m, by linear_combination (-x) * hu + u * hm⟩
  · rintro (⟨-, h⟩ | ⟨m, hm⟩)
    · exact h
    · have hd : (2 : ℤ_[2]) ∣ x - u * (c - 1) :=
        dvd_trans (dvd_pow_self 2 (by omega)) ⟨m, hm⟩
      have hx : ¬ (2 : ℤ_[2]) ∣ x := fun hx =>
        not_two_dvd_third hc hu ((two_dvd_iff_of_two_dvd_sub hd).mp hx)
      rw [charterC_of_odd hx]
      exact ⟨3 * m, by linear_combination 3 * hm + (c - 1) * hu⟩

theorem preimage_cls_of_odd {c : ℤ_[2]} {k : ℕ} (hc : ¬ (2 : ℤ_[2]) ∣ c) (hk : 1 ≤ k) :
    charterC ⁻¹' cls c k = cls (2 * c) (k + 1) := by
  ext x
  rw [Set.mem_preimage, ← even_mem_preimage_iff]
  constructor
  · intro h
    by_cases hx : (2 : ℤ_[2]) ∣ x
    · exact ⟨hx, h⟩
    · exfalso
      rw [charterC_of_odd hx] at h
      have hd : (2 : ℤ_[2]) ∣ 3 * x + 1 - c := dvd_trans (dvd_pow_self 2 (by omega)) h
      exact hc ((two_dvd_iff_of_two_dvd_sub hd).mp (two_dvd_three_mul_add_one hx))
  · rintro ⟨-, h⟩
    exact h

theorem even_of_mem_cls_succ {c x : ℤ_[2]} {k : ℕ} (h : x ∈ cls (2 * c) (k + 1)) :
    (2 : ℤ_[2]) ∣ x :=
  ((even_mem_preimage_iff (c := c) (k := k)).mpr h).1

theorem haarZ2_preimage_even_ball {c : ℤ_[2]} {k : ℕ} (hc : (2 : ℤ_[2]) ∣ c) (hk : 1 ≤ k) :
    haarZ2 (charterC ⁻¹' cls c k) = 3 / 2 * haarZ2 (cls c k) := by
  obtain ⟨u, hu⟩ := exists_inv_three
  rw [preimage_cls_of_even hc hk hu, measure_union _ (measurableSet_cls _ _), haarZ2_cls,
    haarZ2_cls, haarZ2_cls]
  · rw [← ENNReal.toReal_eq_toReal_iff' (by finiteness) (by finiteness),
      ENNReal.toReal_add (by finiteness) (by finiteness)]
    simp [ENNReal.toReal_mul, ENNReal.toReal_div, ENNReal.toReal_pow, pow_succ]
    ring
  · rw [Set.disjoint_left]
    intro x h1 h2
    have hx := even_of_mem_cls_succ h1
    have hd : (2 : ℤ_[2]) ∣ x - u * (c - 1) := dvd_trans (dvd_pow_self 2 (by omega)) h2
    exact not_two_dvd_third hc hu ((two_dvd_iff_of_two_dvd_sub hd).mp hx)

theorem haarZ2_preimage_odd_ball {c : ℤ_[2]} {k : ℕ} (hc : ¬ (2 : ℤ_[2]) ∣ c) (hk : 1 ≤ k) :
    haarZ2 (charterC ⁻¹' cls c k) = 1 / 2 * haarZ2 (cls c k) := by
  rw [preimage_cls_of_odd hc hk, haarZ2_cls, haarZ2_cls, pow_succ, mul_comm]

theorem map_shortcutT_haarZ2 : haarZ2.map shortcutT = haarZ2 := by
  have h : (haarZ2.map shortcutT).map itinT = haarZ2.map itinT := by
    rw [Measure.map_map continuous_itinT.measurable continuous_shortcutT.measurable,
      show itinT ∘ shortcutT = shift ∘ itinT from funext itinT_shortcutT,
      ← Measure.map_map measurable_shift continuous_itinT.measurable, map_itinT_haarZ2,
      bernoulliHalf_shift]
  let e : ℤ_[2] ≃ᵐ (ℕ → Bool) := itinTHomeo.toMeasurableEquiv
  have he : (⇑e : ℤ_[2] → ℕ → Bool) = itinT := rfl
  rw [← he] at h
  have := congrArg (Measure.map e.symm) h
  rwa [MeasurableEquiv.map_symm_map, MeasurableEquiv.map_symm_map] at this

theorem cls_subset_evens {c : ℤ_[2]} {k : ℕ} (h : cls c k ⊆ evens) :
    (2 : ℤ_[2]) ∣ c ∧ 1 ≤ k := by
  refine ⟨h (mem_cls_self c k), ?_⟩
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · rw [cls_zero] at h
    exact absurd (h (Set.mem_univ 1)) not_two_dvd_one
  · exact hk

theorem cls_subset_odds {c : ℤ_[2]} {k : ℕ} (h : cls c k ⊆ odds) :
    ¬ (2 : ℤ_[2]) ∣ c ∧ 1 ≤ k := by
  refine ⟨h (mem_cls_self c k), ?_⟩
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · rw [cls_zero] at h
    exact absurd (dvd_zero 2) (h (Set.mem_univ 0))
  · exact hk

theorem haarDefect_holds : haarDefect := by
  have heven : ∀ B : Set ℤ_[2], IsBall B → B ⊆ evens →
      haarZ2 (charterC ⁻¹' B) = 3 / 2 * haarZ2 B := by
    intro B hB hsub
    obtain ⟨c, k, rfl⟩ := hB.eq_cls
    obtain ⟨hc, hk⟩ := cls_subset_evens hsub
    exact haarZ2_preimage_even_ball hc hk
  refine ⟨map_shortcutT_haarZ2, ?_, heven, ?_, ?_⟩
  · intro h
    have hB : IsBall (cls 0 1) :=
      ⟨0, (1 / 2 : ℝ) ^ 1, by norm_num, Or.inr (cls_eq_closedBall 0 1)⟩
    have hsub : cls 0 1 ⊆ evens := by
      intro x hx
      simpa [cls, evens] using hx
    have h1 := heven _ hB hsub
    rw [← Measure.map_apply continuous_charterC.measurable (measurableSet_cls 0 1), h,
      haarZ2_cls] at h1
    have h2 := congrArg ENNReal.toReal h1
    simp [ENNReal.toReal_mul, ENNReal.toReal_div] at h2
    norm_num at h2
  · intro B hB hsub
    obtain ⟨c, k, rfl⟩ := hB.eq_cls
    obtain ⟨hc, hk⟩ := cls_subset_odds hsub
    exact haarZ2_preimage_odd_ball hc hk
  · have : odds = cls 1 1 := by
      ext x
      simp [odds, cls, odd_iff_two_dvd_sub_one]
    rw [this, haarZ2_cls, pow_one]

theorem claim : statement :=
  ⟨conventions_holds, branchStructure_holds, fullShiftConjugacy_holds, goldenMeanConjugacy_holds,
    countMatch_holds, markovData_holds, markovMeasure_holds, haarDefect_holds⟩

end Collatz.L30
