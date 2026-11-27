/-
Collatz/ModelsComputation/L9492_RegularBoundedOddHeight/Proof.lean -- proof of
claim L9492.

Wiki claim: wiki/theory/models_computation/L9492_regular_bounded_odd_height
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The composed affine identity (1) and the step bound (2) along a halted
  orbit (`orbit_rep`, `orbit_bound`).
* The compact countable significand set of section 1: the atoms
  `± 3^a 2^j` (`a ≤ K`, `j ≤ 2K`) with 0 form a finite union of convergent
  sequences with their limit (`atoms_isCompact`, `atoms_countable`), and
  their `(K+1)`-fold sums `sumSet` stay compact and countable. Equation (3)
  puts every normalized `3^K n / 2^z ∈ [1, 2)` with `n ∈ H_K` in that set
  (`mem_sumSet_of_mem_heightSet`). A closed countable set misses an open
  interval inside `(1, 2)` (`exists_gap`).
* Density (section 2, (5)): `p log_2 b` is irrational when `b` is not a
  power of 2 (`mul_logb_ne_int`), and Dirichlet approximation turns every
  irrational rotation with a vanishing perturbation into one visiting any
  open interval modulo 1 (`rotation_hits`).
* Pumping (section 2, (4)): Mathlib's DFA pumping lemma gives the whole
  family `u v^k w` of accepted numerals; their values are
  `n_k = A b^(pk) + B` with `A > 0` (`ofDigits_replicate_flatten`), and the
  logarithm of `3^K n_k` is the perturbed rotation. Its visit to the gap
  contradicts membership in the significand set
  (`finite_of_lsb_regular`); the most-significant-first reading reduces to
  it by reversal (`regularPart_holds`).
* Matrix readouts (section 3): truncating registers at `B + 1` commutes
  with nonnegative integer linear maps (`min_dotProduct_min`), so a finite
  register automaton decides `h(n) ≤ B` (`isRegular_sublevel`); with the
  mod-3 and canonicality automata, each unit sublevel numeral language is
  regular (`isRegular_unitSublevel`). Paying descent puts the unit sublevel
  inside `H_B` (`mem_heightSet_of_pays`), and the most-significant-first
  readout is the least-significant-first readout of the transposed data
  (`msbValue_eq_transposed`).
-/
import Collatz.ModelsComputation.L9492_RegularBoundedOddHeight.Statement

namespace Collatz.L9492

open Filter Topology
open scoped Pointwise

/-! ## The composed affine identity and the step bound (section 1, (1)-(2)) -/

theorem oddSteps_succ' (n t : ℕ) :
    oddSteps n (t + 1) = n % 2 + oddSteps (collatzT n) t := by
  unfold oddSteps parityVec
  rw [Finset.sum_range_succ']
  simp only [Function.iterate_succ_apply, Function.iterate_zero, id]
  ring

theorem two_mul_collatzT_even {n : ℕ} (h : n % 2 = 0) : 2 * collatzT n = n := by
  rw [collatzT_of_even h]; omega

theorem two_mul_collatzT_odd {n : ℕ} (h : n % 2 = 1) : 2 * collatzT n = 3 * n + 1 := by
  rw [collatzT_of_odd h]; omega

/-- The composed affine identity (1): `3^r n = 2^t - SUM 3^c 2^e` over `r`
terms with `c < r` and `e < t`, where `r` is the odd-step count. -/
theorem orbit_rep : ∀ (t n : ℕ), collatzT^[t] n = 1 →
    ∃ l : List (ℕ × ℕ), l.length = oddSteps n t ∧
      (∀ p ∈ l, p.1 < oddSteps n t ∧ p.2 < t) ∧
      (3 : ℤ) ^ oddSteps n t * n = 2 ^ t - (l.map fun p => (3 : ℤ) ^ p.1 * 2 ^ p.2).sum
  | 0, n, h => by
    refine ⟨[], by simp [oddSteps], by simp, ?_⟩
    simp only [Function.iterate_zero, id] at h
    simp [oddSteps, h]
  | t + 1, n, h => by
    rw [Function.iterate_succ_apply] at h
    obtain ⟨l, hlen, hmem, heq⟩ := orbit_rep t (collatzT n) h
    rw [oddSteps_succ']
    have hsum : (l.map fun p => ((3 : ℤ) ^ p.1 * 2 ^ (p.2 + 1))).sum =
        2 * (l.map fun p => (3 : ℤ) ^ p.1 * 2 ^ p.2).sum := by
      rw [← List.sum_map_mul_left]
      congr 1
      apply List.map_congr_left
      intro p _
      ring
    rcases Nat.mod_two_eq_zero_or_one n with hn | hn
    · refine ⟨l.map fun p => (p.1, p.2 + 1), by simp [hn, hlen], ?_, ?_⟩
      · intro p hp
        simp only [List.mem_map] at hp
        obtain ⟨q, hq, rfl⟩ := hp
        have := hmem q hq
        simp only [hn, zero_add]
        omega
      · have h2 : (n : ℤ) = 2 * (collatzT n : ℤ) := by
          exact_mod_cast (two_mul_collatzT_even hn).symm
        simp only [hn, zero_add, List.map_map, Function.comp_def]
        rw [hsum, h2]
        linear_combination 2 * heq
    · refine ⟨(oddSteps (collatzT n) t, 0) :: l.map fun p => (p.1, p.2 + 1),
        by simp [hn, hlen, add_comm], ?_, ?_⟩
      · intro p hp
        simp only [List.mem_cons, List.mem_map] at hp
        rcases hp with rfl | ⟨q, hq, rfl⟩
        · simp only [hn]
          omega
        · have := hmem q hq
          simp only [hn]
          omega
      · have h2 : 2 * (collatzT n : ℤ) = 3 * n + 1 := by
          exact_mod_cast two_mul_collatzT_odd hn
        simp only [hn, List.map_cons, List.sum_cons, List.map_map, Function.comp_def]
        rw [hsum]
        linear_combination (-(3 : ℤ) ^ oddSteps (collatzT n) t) * h2 + 2 * heq

/-- The step bound (2): `2^t ≤ n 4^r`. -/
theorem orbit_bound : ∀ (t n : ℕ), collatzT^[t] n = 1 → 2 ^ t ≤ n * 4 ^ oddSteps n t
  | 0, n, h => by
    simp only [Function.iterate_zero, id] at h
    simp [h, oddSteps]
  | t + 1, n, h => by
    rw [Function.iterate_succ_apply] at h
    have ih := orbit_bound t (collatzT n) h
    rw [oddSteps_succ', pow_succ]
    rcases Nat.mod_two_eq_zero_or_one n with hn | hn
    · have h2 := two_mul_collatzT_even hn
      rw [hn, zero_add]
      calc 2 ^ t * 2 ≤ collatzT n * 4 ^ oddSteps (collatzT n) t * 2 :=
            Nat.mul_le_mul_right 2 ih
        _ = (2 * collatzT n) * 4 ^ oddSteps (collatzT n) t := by ring
        _ = n * 4 ^ oddSteps (collatzT n) t := by rw [h2]
    · have h2 := two_mul_collatzT_odd hn
      have hn1 : 1 ≤ n := by omega
      rw [hn, pow_add, pow_one]
      calc 2 ^ t * 2 ≤ collatzT n * 4 ^ oddSteps (collatzT n) t * 2 :=
            Nat.mul_le_mul_right 2 ih
        _ = (2 * collatzT n) * 4 ^ oddSteps (collatzT n) t := by ring
        _ ≤ (4 * n) * 4 ^ oddSteps (collatzT n) t :=
            Nat.mul_le_mul_right _ (by omega)
        _ = n * (4 * 4 ^ oddSteps (collatzT n) t) := by ring

/-! ## The compact countable set of significands (section 1, `A_K`, `S_K`) -/

/-- The signed atoms `± 3^a 2^j` with `a ≤ K` and integer `j ≤ J`, together
with 0 (the set `A_K` of section 1, with exponent bound `J`). -/
def atoms (K : ℕ) (J : ℤ) : Set ℝ :=
  ⋃ a : Fin (K + 1), ⋃ s : Bool,
    insert 0 (Set.range fun m : ℕ =>
      (if s then (1 : ℝ) else -1) * 3 ^ (a : ℕ) * (2 : ℝ) ^ (J - m))

theorem atoms_isCompact (K : ℕ) (J : ℤ) : IsCompact (atoms K J) := by
  refine isCompact_iUnion fun a => isCompact_iUnion fun s => ?_
  apply Filter.Tendsto.isCompact_insert_range
  have hform : (fun m : ℕ => (if s then (1 : ℝ) else -1) * 3 ^ (a : ℕ) * (2 : ℝ) ^ (J - m)) =
      fun m : ℕ => ((if s then (1 : ℝ) else -1) * 3 ^ (a : ℕ) * 2 ^ J) * (1 / 2) ^ m := by
    ext m
    rw [zpow_sub₀ (by norm_num), zpow_natCast, one_div_pow]
    ring
  rw [hform]
  simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0 : ℝ) ≤ 1 / 2)
    (by norm_num)).const_mul ((if s then (1 : ℝ) else -1) * 3 ^ (a : ℕ) * 2 ^ J)

theorem atoms_countable (K : ℕ) (J : ℤ) : (atoms K J).Countable :=
  Set.countable_iUnion fun _ => Set.countable_iUnion fun _ => (Set.countable_range _).insert 0

theorem zero_mem_atoms (K : ℕ) (J : ℤ) : (0 : ℝ) ∈ atoms K J :=
  Set.mem_iUnion.2 ⟨0, Set.mem_iUnion.2 ⟨true, Set.mem_insert _ _⟩⟩

theorem atom_mem_atoms {K a : ℕ} {J j : ℤ} (ha : a ≤ K) (hj : j ≤ J) (s : Bool) :
    (if s then (1 : ℝ) else -1) * 3 ^ a * (2 : ℝ) ^ j ∈ atoms K J := by
  refine Set.mem_iUnion.2 ⟨⟨a, by omega⟩, Set.mem_iUnion.2 ⟨s, Set.mem_insert_of_mem _ ?_⟩⟩
  refine ⟨(J - j).toNat, ?_⟩
  simp only
  congr 2
  omega

/-- `k`-fold sums of elements of `A` (with `sumSet A 0 = {0}`). -/
def sumSet (A : Set ℝ) : ℕ → Set ℝ
  | 0 => {0}
  | m + 1 => A + sumSet A m

theorem sumSet_isCompact {A : Set ℝ} (hA : IsCompact A) : ∀ m, IsCompact (sumSet A m)
  | 0 => isCompact_singleton
  | m + 1 => hA.add (sumSet_isCompact hA m)

theorem sumSet_countable {A : Set ℝ} (hA : A.Countable) : ∀ m, (sumSet A m).Countable
  | 0 => Set.countable_singleton 0
  | m + 1 => by
    rw [sumSet, ← Set.image2_add]
    exact hA.image2 (sumSet_countable hA m) _

theorem sumSet_succ_supset {A : Set ℝ} (h0 : (0 : ℝ) ∈ A) (m : ℕ) :
    sumSet A m ⊆ sumSet A (m + 1) := by
  intro x hx
  have := Set.add_mem_add h0 hx
  rwa [zero_add] at this

theorem sumSet_mono {A : Set ℝ} (h0 : (0 : ℝ) ∈ A) {m m' : ℕ} (h : m ≤ m') :
    sumSet A m ⊆ sumSet A m' := by
  induction h with
  | refl => exact le_rfl
  | step _ ih => exact ih.trans (sumSet_succ_supset h0 _)

theorem list_sum_mem_sumSet {A : Set ℝ} :
    ∀ l : List ℝ, (∀ x ∈ l, x ∈ A) → l.sum ∈ sumSet A l.length
  | [], _ => by simp [sumSet]
  | x :: l, h => by
    rw [List.sum_cons, List.length_cons, sumSet]
    exact Set.add_mem_add (h x List.mem_cons_self)
      (list_sum_mem_sumSet l fun y hy => h y (List.mem_cons_of_mem x hy))

/-- Equation (3): a normalized `3^K n / 2^z` with `n ∈ H_K` and
`3^K n < 2^(z+1)` lies in the `(K+1)`-fold sum set of the atoms with
exponents at most `2K`. -/
theorem mem_sumSet_of_mem_heightSet {K n : ℕ} (hn : n ∈ heightSet K) {z : ℤ}
    (hz : (3 : ℝ) ^ K * n < 2 ^ (z + 1)) :
    (3 : ℝ) ^ K * n / 2 ^ z ∈ sumSet (atoms K (2 * K)) (K + 1) := by
  obtain ⟨hpos, t, hreach, -, hodd⟩ := hn
  obtain ⟨l, hlen, hmem, heq⟩ := orbit_rep t n hreach
  have hbound := orbit_bound t n hreach
  set r := oddSteps n t with hr
  -- the exponent bound `t - z ≤ 2K`
  have htz : (t : ℤ) ≤ z + 2 * K := by
    have h4 : (n : ℝ) * 4 ^ r ≤ n * 4 ^ K :=
      mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by norm_num) hodd) (by positivity)
    have h1 : (2 : ℝ) ^ t ≤ n * 4 ^ r := by exact_mod_cast hbound
    have h3 : (1 : ℝ) ≤ 3 ^ K := one_le_pow₀ (by norm_num)
    have hlt : (2 : ℝ) ^ (t : ℤ) < 2 ^ (z + 1 + 2 * K) := by
      rw [zpow_natCast, zpow_add₀ (by norm_num), zpow_mul, zpow_natCast]
      have : (n : ℝ) ≤ 3 ^ K * n := le_mul_of_one_le_left (by positivity) h3
      calc (2 : ℝ) ^ t ≤ n * 4 ^ K := h1.trans h4
        _ ≤ 3 ^ K * n * 4 ^ K := by gcongr
        _ < 2 ^ (z + 1) * 4 ^ K := by gcongr
        _ = 2 ^ (z + 1) * ((2 : ℝ) ^ (2 : ℤ)) ^ K := by norm_num
    rw [zpow_lt_zpow_iff_right₀ (by norm_num)] at hlt
    omega
  set κ : ℝ := 3 ^ (K - r) / 2 ^ z with hκ
  set L : List ℝ := (κ * 2 ^ t) ::
    l.map fun p => -κ * ((3 : ℝ) ^ p.1 * 2 ^ p.2) with hL
  have hsum : (3 : ℝ) ^ K * n / 2 ^ z = L.sum := by
    have heqR : (3 : ℝ) ^ r * n = 2 ^ t - (l.map fun p => (3 : ℝ) ^ p.1 * 2 ^ p.2).sum := by
      have := congrArg (fun x : ℤ => (x : ℝ)) heq
      push_cast at this
      simpa [List.map_map, Function.comp_def] using this
    rw [hL, List.sum_cons, List.sum_map_mul_left, hκ]
    have h3 : (3 : ℝ) ^ K = 3 ^ (K - r) * 3 ^ r := by
      rw [← pow_add, Nat.sub_add_cancel hodd]
    rw [h3]
    field_simp
    linear_combination heqR
  rw [hsum]
  have hLlen : L.length ≤ K + 1 := by
    rw [hL, List.length_cons, List.length_map, hlen]
    omega
  refine sumSet_mono (zero_mem_atoms _ _) hLlen (list_sum_mem_sumSet L ?_)
  intro x hx
  rw [hL, List.mem_cons, List.mem_map] at hx
  rcases hx with rfl | ⟨p, hp, rfl⟩
  · have := atom_mem_atoms (K := K) (a := K - r) (J := 2 * K) (j := t - z) (by omega)
      (by omega) true
    convert this using 1
    rw [hκ, zpow_sub₀ (by norm_num), zpow_natCast]
    simp only [ite_true]
    ring
  · have hp' := hmem p hp
    have := atom_mem_atoms (K := K) (a := p.1 + (K - r)) (J := 2 * K) (j := p.2 - z)
      (by omega) (by omega) false
    convert this using 1
    rw [hκ, zpow_sub₀ (by norm_num), zpow_natCast, pow_add]
    simp only [Bool.false_eq_true, ite_false]
    ring

/-! ## A gap in a closed countable set -/

theorem exists_gap {S : Set ℝ} (hc : IsClosed S) (hS : S.Countable) :
    ∃ c d : ℝ, 0 < c ∧ c < d ∧ d ≤ 2 ∧ ∀ x, c < x → x < d → x ∉ S := by
  have hnot : ¬ Set.Ioo (1 : ℝ) 2 ⊆ S := by
    intro hsub
    have := (hS.mono hsub)
    rw [Cardinal.Real.Ioo_countable_iff] at this
    norm_num at this
  obtain ⟨y, hy, hyS⟩ := Set.not_subset.1 hnot
  obtain ⟨ε, hε, hball⟩ := Metric.isOpen_iff.1 hc.isOpen_compl y hyS
  set δ := min ε (min (y - 1) (2 - y)) with hδ
  have hδpos : 0 < δ := lt_min hε (lt_min (by linarith [hy.1]) (by linarith [hy.2]))
  have hδε : δ ≤ ε := min_le_left _ _
  have hδ1 : δ ≤ y - 1 := (min_le_right _ _).trans (min_le_left _ _)
  have hδ2 : δ ≤ 2 - y := (min_le_right _ _).trans (min_le_right _ _)
  refine ⟨y - δ, y + δ, by linarith [hy.1], by linarith, by linarith, fun x hx1 hx2 => ?_⟩
  apply hball
  rw [Metric.mem_ball, Real.dist_eq, abs_lt]
  constructor <;> linarith

/-! ## Density of a perturbed irrational rotation (section 2, (5)) -/

theorem rotation_hits {α : ℝ} (hα : ∀ q : ℕ, 0 < q → ∀ j : ℤ, (q : ℝ) * α ≠ j) (β : ℝ)
    {ε : ℕ → ℝ} (hε : Tendsto ε atTop (𝓝 0)) {u v : ℝ} (huv : u < v) :
    ∃ k : ℕ, ∃ z : ℤ, u < k * α + β + ε k - z ∧ k * α + β + ε k - z < v := by
  set δ := (v - u) / 4 with hδ
  have hδpos : 0 < δ := by rw [hδ]; linarith
  obtain ⟨N, hN⟩ := Metric.tendsto_atTop.1 hε δ hδpos
  obtain ⟨n, hn⟩ := exists_nat_one_div_lt hδpos
  obtain ⟨q, hq0, -, hq⟩ := Real.exists_nat_abs_mul_sub_round_le α (Nat.succ_pos n)
  set j := round ((q : ℝ) * α) with hj
  set η := (q : ℝ) * α - j with hη
  have hηne : η ≠ 0 := sub_ne_zero.2 (hα q hq0 j)
  have hηδ : |η| < δ := by
    refine lt_of_le_of_lt hq (lt_of_le_of_lt ?_ hn)
    push_cast
    gcongr
    linarith
  set γ := (N : ℝ) * α + β with hγ
  -- the visit: `w + m η` lands in `(u + δ, v - δ)` for suitable `z₀`, `m`
  have hvisit : ∃ m : ℕ, ∃ z₀ : ℤ, u + δ < γ - z₀ + m * η ∧ γ - z₀ + m * η < v - δ := by
    rcases lt_or_gt_of_ne hηne with hneg | hpos
    · set z₀ := ⌊γ - (v - δ)⌋ with hz₀
      have hw : v - δ ≤ γ - z₀ := by
        have := Int.floor_le (γ - (v - δ)); linarith
      set x := (γ - z₀ - (v - δ)) / (-η) with hx
      have hx0 : 0 ≤ x := div_nonneg (by linarith) (by linarith)
      refine ⟨⌊x⌋₊ + 1, z₀, ?_, ?_⟩
      · have h1 : (⌊x⌋₊ : ℝ) * (-η) ≤ x * (-η) :=
          mul_le_mul_of_nonneg_right (Nat.floor_le hx0) (by linarith)
        have h2 : x * (-η) = γ - z₀ - (v - δ) := by
          rw [hx]; field_simp
        have habs : -η < δ := by rw [abs_of_neg hneg] at hηδ; exact hηδ
        push_cast
        nlinarith
      · have h1 : x * (-η) < ((⌊x⌋₊ : ℝ) + 1) * (-η) :=
          mul_lt_mul_of_pos_right (Nat.lt_floor_add_one x) (by linarith)
        have h2 : x * (-η) = γ - z₀ - (v - δ) := by
          rw [hx]; field_simp
        push_cast
        nlinarith
    · set z₀ := ⌈γ - (u + δ)⌉ with hz₀
      have hw : γ - z₀ ≤ u + δ := by
        have := Int.le_ceil (γ - (u + δ)); linarith
      set x := (u + δ - (γ - z₀)) / η with hx
      have hx0 : 0 ≤ x := div_nonneg (by linarith) hpos.le
      refine ⟨⌊x⌋₊ + 1, z₀, ?_, ?_⟩
      · have h1 : x * η < ((⌊x⌋₊ : ℝ) + 1) * η :=
          mul_lt_mul_of_pos_right (Nat.lt_floor_add_one x) hpos
        have h2 : x * η = u + δ - (γ - z₀) := by
          rw [hx]; field_simp
        push_cast
        nlinarith
      · have h1 : (⌊x⌋₊ : ℝ) * η ≤ x * η :=
          mul_le_mul_of_nonneg_right (Nat.floor_le hx0) hpos.le
        have h2 : x * η = u + δ - (γ - z₀) := by
          rw [hx]; field_simp
        have habs : η < δ := by rw [abs_of_pos hpos] at hηδ; exact hηδ
        push_cast
        nlinarith
  obtain ⟨m, z₀, hlo, hhi⟩ := hvisit
  refine ⟨N + m * q, z₀ + m * j, ?_, ?_⟩
  · have hεk := hN (N + m * q) (by omega)
    rw [Real.dist_eq, sub_zero, abs_lt] at hεk
    have : ((N + m * q : ℕ) : ℝ) * α + β - ((z₀ + m * j : ℤ) : ℝ) = γ - z₀ + m * η := by
      rw [hγ, hη]; push_cast; ring
    linarith
  · have hεk := hN (N + m * q) (by omega)
    rw [Real.dist_eq, sub_zero, abs_lt] at hεk
    have : ((N + m * q : ℕ) : ℝ) * α + β - ((z₀ + m * j : ℤ) : ℝ) = γ - z₀ + m * η := by
      rw [hγ, hη]; push_cast; ring
    linarith

/-! ## Irrationality of `p log_2 b` (section 2) -/

theorem eq_two_pow_of_pow_eq {b e f : ℕ} (hb : b ≠ 0) (he : 0 < e) (h : b ^ e = 2 ^ f) :
    ∃ m : ℕ, b = 2 ^ m := by
  refine ⟨_, Nat.eq_prime_pow_of_unique_prime_dvd (p := 2) hb fun {d} hd hdb => ?_⟩
  have : d ∣ 2 ^ f := h ▸ (dvd_pow hdb he.ne')
  exact (Nat.prime_dvd_prime_iff_eq hd Nat.prime_two).1 (hd.dvd_of_dvd_pow this)

theorem mul_logb_ne_int {b p : ℕ} (hb : 2 ≤ b) (hpow : ∀ m : ℕ, b ≠ 2 ^ m) (hp : 0 < p) :
    ∀ q : ℕ, 0 < q → ∀ j : ℤ, (q : ℝ) * (p * Real.logb 2 b) ≠ j := by
  intro q hq j hj
  have hbR : (0 : ℝ) < b := by positivity
  have h2b : (2 : ℝ) ^ Real.logb 2 b = b := Real.rpow_logb (by norm_num) (by norm_num) hbR
  have hpowR : (b : ℝ) ^ (q * p) = (2 : ℝ) ^ (j : ℝ) := by
    rw [← h2b, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), ← hj]
    push_cast
    ring_nf
  rw [Real.rpow_intCast] at hpowR
  have hj0 : 0 ≤ j := by
    by_contra hneg
    have h1 : (2 : ℝ) ^ j < 1 := zpow_lt_one_of_neg₀ (by norm_num) (by omega)
    have h2 : (1 : ℝ) ≤ (b : ℝ) ^ (q * p) := one_le_pow₀ (by exact_mod_cast (by omega : 1 ≤ b))
    linarith
  obtain ⟨f, rfl⟩ := Int.eq_ofNat_of_zero_le hj0
  rw [zpow_natCast] at hpowR
  have hnat : b ^ (q * p) = 2 ^ f := by exact_mod_cast hpowR
  obtain ⟨m, hm⟩ := eq_two_pow_of_pow_eq (by omega) (Nat.mul_pos hq hp) hnat
  exact hpow m hm

/-! ## Numerals -/

theorem numeral_map_val {b : ℕ} (hb : 2 ≤ b) (n : ℕ) :
    (numeral b n).map Fin.val = Nat.digits b n := by
  unfold numeral
  have key : ∀ l : List ℕ, (∀ d ∈ l, d < b) →
      (l.filterMap fun d => if h : d < b then some (⟨d, h⟩ : Fin b) else none).map Fin.val =
        l := by
    intro l hl
    induction l with
    | nil => rfl
    | cons d l ih =>
      have hd := hl d List.mem_cons_self
      simp only [List.filterMap_cons, hd, ↓reduceDIte, List.map_cons]
      rw [ih fun e he => hl e (List.mem_cons_of_mem d he)]
  exact key _ fun d hd => Nat.digits_lt_base (by omega) hd

theorem length_numeral {b : ℕ} (hb : 2 ≤ b) (n : ℕ) :
    (numeral b n).length = (Nat.digits b n).length := by
  rw [← numeral_map_val hb, List.length_map]

theorem ofDigits_numeral {b : ℕ} (hb : 2 ≤ b) (n : ℕ) :
    Nat.ofDigits b ((numeral b n).map Fin.val) = n := by
  rw [numeral_map_val hb, Nat.ofDigits_digits]

/-! ## The pumped family (section 2, (4)) -/

theorem ofDigits_replicate_flatten (b : ℕ) (y : List ℕ) :
    ∀ k : ℕ, ((Nat.ofDigits b (List.replicate k y).flatten : ℕ) : ℝ) * ((b : ℝ) ^ y.length - 1) =
      ((Nat.ofDigits b y : ℕ) : ℝ) * ((b : ℝ) ^ (y.length * k) - 1)
  | 0 => by simp
  | k + 1 => by
    have ih := ofDigits_replicate_flatten b y k
    rw [List.replicate_succ, List.flatten_cons, Nat.ofDigits_append]
    push_cast at ih ⊢
    have hpw : (b : ℝ) ^ (y.length * (k + 1)) = (b : ℝ) ^ y.length * (b : ℝ) ^ (y.length * k) := by
      ring
    rw [hpw]
    linear_combination (b : ℝ) ^ y.length * ih

/-- An infinite subset of `H_K` whose least-significant-first numeral language
is regular yields a contradiction: the pumped family `n_k = A b^(pk) + B`
has dense normalized significands, which the compact countable sum set
cannot hold. -/
theorem finite_of_lsb_regular {b : ℕ} (hb : 2 ≤ b) (hpow : ∀ m : ℕ, b ≠ 2 ^ m) {K : ℕ}
    {S : Set ℕ} (hS : S ⊆ heightSet K) (hreg : (lsbLanguage b S).IsRegular) : S.Finite := by
  by_contra hinf
  obtain ⟨σ, _, M, hM⟩ := hreg
  obtain ⟨n, hnS, hnlt⟩ := Set.Infinite.exists_gt hinf (b ^ Fintype.card σ)
  have hlen : Fintype.card σ ≤ (numeral b n).length := by
    have h1 := Nat.lt_base_pow_length_digits (b := b) (m := n) (by omega)
    rw [length_numeral hb]
    exact ((Nat.pow_lt_pow_iff_right (by omega)).1 (lt_trans hnlt h1)).le
  have hacc : numeral b n ∈ M.accepts := by rw [hM]; exact ⟨n, hnS, rfl⟩
  obtain ⟨a, y, c, -, -, hy, hpump⟩ := M.pumping_lemma hacc hlen
  -- every repetition of the loop is accepted (the whole family, not a subsequence)
  have hfam : ∀ k : ℕ, ∃ m ∈ S, numeral b m = a ++ (List.replicate k y).flatten ++ c := by
    intro k
    have hstar : (List.replicate k y).flatten ∈ KStar.kstar ({y} : Language (Fin b)) :=
      Language.mem_kstar.2 ⟨List.replicate k y, rfl, fun z hz => by
        rw [List.eq_of_mem_replicate hz]; exact Set.mem_singleton _⟩
    have hword : a ++ (List.replicate k y).flatten ++ c ∈
        ({a} * KStar.kstar ({y} : Language (Fin b)) * {c} : Language (Fin b)) :=
      Language.mem_mul.2 ⟨a ++ (List.replicate k y).flatten,
        Language.mem_mul.2 ⟨a, Set.mem_singleton _, _, hstar, rfl⟩, c, Set.mem_singleton _, rfl⟩
    have hk : a ++ (List.replicate k y).flatten ++ c ∈ M.accepts := hpump hword
    rw [hM] at hk
    obtain ⟨m, hm, hmeq⟩ := hk
    exact ⟨m, hm, hmeq.symm⟩
  choose nk hnkS hnk using hfam
  have hnkpos : ∀ k, 0 < nk k := fun k => (hS (hnkS k)).1
  -- the values `n_k`
  set a' := a.map Fin.val with ha'
  set y' := y.map Fin.val with hy'
  set c' := c.map Fin.val with hc'
  have hP : 0 < y'.length := by
    rw [hy', List.length_map]; exact List.length_pos_of_ne_nil hy
  set ρ : ℝ := (b : ℝ) ^ y'.length with hρ
  have hb1 : (1 : ℝ) < b := by exact_mod_cast (by omega : 1 < b)
  have hρ1 : 1 < ρ := one_lt_pow₀ hb1 hP.ne'
  have hval : ∀ k, (nk k : ℝ) = Nat.ofDigits b a' + (b : ℝ) ^ a'.length *
      (Nat.ofDigits b (List.replicate k y').flatten + ρ ^ k * Nat.ofDigits b c') := by
    intro k
    have h1 := ofDigits_numeral hb (nk k)
    rw [hnk k, List.map_append, List.map_append, List.map_flatten, List.map_replicate,
      List.append_assoc, Nat.ofDigits_append, Nat.ofDigits_append] at h1
    rw [← h1]
    push_cast
    simp only [List.length_flatten, List.map_replicate, List.sum_replicate, smul_eq_mul, hρ,
      ← pow_mul, mul_comm k, ha', hy', hc']
  set A : ℝ := (b : ℝ) ^ a'.length *
    (((Nat.ofDigits b y' : ℕ) : ℝ) / (ρ - 1) + ((Nat.ofDigits b c' : ℕ) : ℝ)) with hA
  set B : ℝ := ((Nat.ofDigits b a' : ℕ) : ℝ) -
    (b : ℝ) ^ a'.length * ((Nat.ofDigits b y' : ℕ) : ℝ) / (ρ - 1) with hB
  have hform : ∀ k, (nk k : ℝ) = A * ρ ^ k + B := by
    intro k
    have hG := ofDigits_replicate_flatten b y' k
    rw [pow_mul, ← hρ] at hG
    have hρ1' : ρ - 1 ≠ 0 := by linarith
    rw [hval k, hA, hB]
    have hGe : ((Nat.ofDigits b (List.replicate k y').flatten : ℕ) : ℝ) =
        ((Nat.ofDigits b y' : ℕ) : ℝ) * (ρ ^ k - 1) / (ρ - 1) := by
      rw [eq_div_iff hρ1', hG]
    rw [hGe]
    field_simp
    ring
  have hApos : 0 < A := by
    have hA0 : 0 ≤ A := by
      rw [hA]
      have : 0 < ρ - 1 := by linarith
      positivity
    rcases hA0.lt_or_eq with h | h
    · exact h
    · exfalso
      have h01 : (nk 0 : ℝ) = nk 1 := by rw [hform 0, hform 1, ← h]; ring
      have h01' : nk 0 = nk 1 := by exact_mod_cast h01
      have := congrArg List.length ((hnk 0).symm.trans (h01' ▸ hnk 1))
      simp only [List.length_append, List.length_flatten, List.map_replicate,
        List.sum_replicate, smul_eq_mul, List.replicate_zero, List.flatten_nil,
        List.length_nil] at this
      have hy0 : 0 < y.length := List.length_pos_of_ne_nil hy
      omega
  -- the compact countable set and a gap in it
  set Sig := sumSet (atoms K (2 * K)) (K + 1) with hSig
  obtain ⟨c₀, d₀, hc₀, hcd, hd₀, hgap⟩ :=
    exists_gap (sumSet_isCompact (atoms_isCompact K (2 * K)) (K + 1)).isClosed
      (sumSet_countable (atoms_countable K (2 * K)) (K + 1))
  -- the rotation (5)
  set α : ℝ := y'.length * Real.logb 2 b with hα
  set β : ℝ := Real.logb 2 ((3 : ℝ) ^ K * A) with hβ
  set ε : ℕ → ℝ := fun k => Real.logb 2 (nk k / (A * ρ ^ k)) with hε
  have hratio : ∀ k, (nk k : ℝ) / (A * ρ ^ k) = 1 + B / A * ρ⁻¹ ^ k := by
    intro k
    have hρk : ρ ^ k ≠ 0 := by positivity
    rw [hform k, add_div, div_self (mul_ne_zero hApos.ne' hρk), inv_pow, ← div_eq_mul_inv,
      div_div]
  have hεlim : Tendsto ε atTop (𝓝 0) := by
    have h0 : Tendsto (fun k : ℕ => ρ⁻¹ ^ k) atTop (𝓝 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one (by positivity) (inv_lt_one_of_one_lt₀ hρ1)
    have h1 : Tendsto (fun k : ℕ => (nk k : ℝ) / (A * ρ ^ k)) atTop (𝓝 1) := by
      simp only [hratio]
      simpa using (h0.const_mul (B / A)).const_add 1
    have h2 := ((Real.continuousAt_log one_ne_zero).tendsto.comp h1).div_const (Real.log 2)
    simpa [hε, Real.logb, Function.comp_def] using h2
  have hid : ∀ k : ℕ, Real.logb 2 ((3 : ℝ) ^ K * nk k) = k * α + β + ε k := by
    intro k
    have hnk0 : (0 : ℝ) < nk k := by exact_mod_cast hnkpos k
    have hsplit : (3 : ℝ) ^ K * nk k = (3 ^ K * A) * ρ ^ k * (nk k / (A * ρ ^ k)) := by
      have : ρ ^ k ≠ 0 := by positivity
      field_simp
    have hlr : Real.logb 2 ρ = y'.length * Real.logb 2 b := by rw [hρ, Real.logb_pow]
    rw [hsplit, Real.logb_mul (by positivity) (by positivity),
      Real.logb_mul (by positivity) (by positivity), Real.logb_pow, hlr]
    simp only [hα, hβ, hε]
    ring
  have hlog : Real.logb 2 c₀ < Real.logb 2 d₀ := Real.logb_lt_logb one_lt_two hc₀ hcd
  obtain ⟨k, z, hlo, hhi⟩ := rotation_hits (mul_logb_ne_int hb hpow hP) β hεlim hlog
  rw [← hid k] at hlo hhi
  have hnk0 : (0 : ℝ) < nk k := by exact_mod_cast hnkpos k
  set x : ℝ := (3 : ℝ) ^ K * nk k / 2 ^ z with hx
  have hx0 : 0 < x := by positivity
  have hlogx : Real.logb 2 x = Real.logb 2 ((3 : ℝ) ^ K * nk k) - z := by
    rw [hx, Real.logb_div (by positivity) (by positivity), ← Real.rpow_intCast,
      Real.logb_rpow (by norm_num) (by norm_num)]
  have hcx : c₀ < x := by
    rw [← Real.logb_lt_logb_iff one_lt_two hc₀ hx0, hlogx]; exact hlo
  have hxd : x < d₀ := by
    rw [← Real.logb_lt_logb_iff one_lt_two hx0 (hc₀.trans hcd), hlogx]; exact hhi
  have hz : (3 : ℝ) ^ K * nk k < 2 ^ (z + 1) := by
    have hx2 : x < 2 := lt_of_lt_of_le hxd hd₀
    rw [hx, div_lt_iff₀ (by positivity)] at hx2
    rw [zpow_add_one₀ (by norm_num)]
    linarith
  exact hgap x hcx hxd (mem_sumSet_of_mem_heightSet (hS (hnkS k)) hz)

theorem msbLanguage_eq_reverse (b : ℕ) (S : Set ℕ) :
    msbLanguage b S = (lsbLanguage b S).reverse := by
  ext w
  rw [Language.mem_reverse]
  constructor
  · rintro ⟨n, hn, rfl⟩
    exact ⟨n, hn, List.reverse_reverse _⟩
  · rintro ⟨n, hn, h⟩
    exact ⟨n, hn, by rw [← h, List.reverse_reverse]⟩

/-- Section 2: every base-`b` regular subset of `H_K` is finite. -/
theorem regularPart_holds : regularPart := by
  intro b hb hpow K S hS hreg
  rcases hreg with h | h
  · exact finite_of_lsb_regular hb hpow hS h
  · rw [msbLanguage_eq_reverse, Language.isRegular_reverse_iff] at h
    exact finite_of_lsb_regular hb hpow hS h

/-! ## Truncation of nonnegative integer registers (section 3) -/

theorem min_add_min (x y T : ℕ) : min (x + y) T = min (min x T + min y T) T := by omega

theorem min_mul_min (c x T : ℕ) : min (c * x) T = min (c * min x T) T := by
  by_cases hx : x ≤ T
  · rw [min_eq_left hx]
  · rw [min_eq_right (by omega : T ≤ x)]
    rcases Nat.eq_zero_or_pos c with rfl | hc
    · simp
    · have h1 : T ≤ c * x := (by omega : T ≤ x).trans (Nat.le_mul_of_pos_left x hc)
      have h2 : T ≤ c * T := Nat.le_mul_of_pos_left T hc
      rw [min_eq_right h1, min_eq_right h2]

theorem min_sum_min {ι : Type} (s : Finset ι) (a : ι → ℕ) (T : ℕ) :
    min (∑ i ∈ s, a i) T = min (∑ i ∈ s, min (a i) T) T := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert i s hi ih =>
    rw [Finset.sum_insert hi, Finset.sum_insert hi, min_add_min, ih]
    omega

/-- Truncation at `T` commutes with a nonnegative integer linear form. -/
theorem min_dotProduct_min {d : ℕ} (f g : Fin d → ℕ) (T : ℕ) :
    min (dotProduct f g) T = min (dotProduct f fun j => min (g j) T) T := by
  unfold dotProduct
  rw [min_sum_min, min_sum_min Finset.univ (fun j => f j * min (g j) T)]
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  exact min_mul_min (f j) (g j) T

namespace MatrixReadout

variable {b d : ℕ}

/-- The register vector `M_(last letter) ... M_(first letter) v` of a word,
read least significant digit first. -/
def wordVec (R : MatrixReadout b d) (w : List (Fin b)) : Fin d → ℕ :=
  Matrix.mulVec ((w.reverse.map R.mat).prod) R.init

theorem wordVec_nil (R : MatrixReadout b d) : R.wordVec [] = R.init := by
  simp [wordVec]

theorem wordVec_append_singleton (R : MatrixReadout b d) (w : List (Fin b)) (a : Fin b) :
    R.wordVec (w ++ [a]) = Matrix.mulVec (R.mat a) (R.wordVec w) := by
  simp [wordVec, Matrix.mulVec_mulVec]

/-- The truncated register automaton: registers capped at `B + 1`, accepting
when the capped output is at most `B`. -/
def capDFA (R : MatrixReadout b d) (B : ℕ) : DFA (Fin b) (Fin d → Fin (B + 2)) where
  step s a := fun i =>
    ⟨min (Matrix.mulVec (R.mat a) (fun j => (s j : ℕ)) i) (B + 1), by omega⟩
  start := fun i => ⟨min (R.init i) (B + 1), by omega⟩
  accept := {s | min (dotProduct R.out fun j => (s j : ℕ)) (B + 1) ≤ B}

theorem capDFA_eval (R : MatrixReadout b d) (B : ℕ) (w : List (Fin b)) :
    (fun j => ((R.capDFA B).eval w j : ℕ)) = fun j => min (R.wordVec w j) (B + 1) := by
  induction w using List.reverseRecOn with
  | nil => rw [DFA.eval_nil, wordVec_nil]; rfl
  | append_singleton w a ih =>
    rw [DFA.eval_append_singleton, wordVec_append_singleton]
    funext i
    change min (Matrix.mulVec (R.mat a) (fun j => ((R.capDFA B).eval w j : ℕ)) i) (B + 1) = _
    rw [ih]
    exact (min_dotProduct_min (fun j => R.mat a i j) (R.wordVec w) (B + 1)).symm

/-- The words whose readout is at most `B` form a regular language. -/
theorem isRegular_sublevel (R : MatrixReadout b d) (B : ℕ) :
    Language.IsRegular ({w | dotProduct R.out (R.wordVec w) ≤ B} : Set (List (Fin b))) := by
  refine ⟨_, inferInstance, R.capDFA B, ?_⟩
  ext w
  rw [DFA.mem_accepts]
  change min (dotProduct R.out fun j => ((R.capDFA B).eval w j : ℕ)) (B + 1) ≤ B ↔ _
  rw [capDFA_eval, ← min_dotProduct_min]
  change _ ↔ dotProduct R.out (R.wordVec w) ≤ B
  omega

theorem lsbValue_eq (R : MatrixReadout b d) (n : ℕ) :
    R.lsbValue n = dotProduct R.out (R.wordVec (numeral b n)) := rfl

/-- The transposed readout `(v, Mᵀ, o)`. -/
def transposed (R : MatrixReadout b d) : MatrixReadout b d where
  mat a := (R.mat a).transpose
  out := R.init
  init := R.out

/-- The most-significant-first readout is the least-significant-first readout
of the transposed data. -/
theorem msbValue_eq_transposed (R : MatrixReadout b d) :
    R.msbValue = R.transposed.lsbValue := by
  funext n
  unfold msbValue lsbValue transposed
  simp only
  have hprod : ((numeral b n).reverse.map fun a => (R.mat a).transpose).prod =
      (((numeral b n).map R.mat).prod).transpose := by
    rw [Matrix.transpose_list_prod, List.map_map, List.map_reverse]
    rfl
  rw [hprod, Matrix.mulVec_transpose, dotProduct_comm R.init, ← Matrix.dotProduct_mulVec]

end MatrixReadout

/-! ## Mod-3 and canonicality filters -/

/-- Tracks `(value mod 3, b^length mod 3)` of a least-significant-first word. -/
def mod3DFA (b : ℕ) : DFA (Fin b) (ZMod 3 × ZMod 3) where
  step s a := (s.1 + s.2 * (a : ℕ), s.2 * b)
  start := (0, 1)
  accept := {s | s.1 ≠ 0}

theorem mod3DFA_eval (b : ℕ) (w : List (Fin b)) :
    (mod3DFA b).eval w =
      (((Nat.ofDigits b (w.map Fin.val) : ℕ) : ZMod 3), (b : ZMod 3) ^ w.length) := by
  induction w using List.reverseRecOn with
  | nil => rw [DFA.eval_nil]; simp [mod3DFA]
  | append_singleton w a ih =>
    rw [DFA.eval_append_singleton, ih, List.map_append, Nat.ofDigits_append]
    simp [mod3DFA, pow_succ]

theorem isRegular_not_three_dvd (b : ℕ) :
    Language.IsRegular ({w | ¬ 3 ∣ Nat.ofDigits b (w.map Fin.val)} : Set (List (Fin b))) := by
  refine ⟨_, inferInstance, mod3DFA b, ?_⟩
  ext w
  rw [DFA.mem_accepts, mod3DFA_eval]
  change ((Nat.ofDigits b (w.map Fin.val) : ℕ) : ZMod 3) ≠ 0 ↔ _
  rw [Ne, ZMod.natCast_eq_zero_iff]
  rfl

/-- Remembers whether the last letter read is a nonzero digit. -/
def lastNonzeroDFA (b : ℕ) : DFA (Fin b) Bool where
  step _ a := decide ((a : ℕ) ≠ 0)
  start := false
  accept := {true}

theorem lastNonzeroDFA_eval (b : ℕ) (w : List (Fin b)) :
    (lastNonzeroDFA b).eval w = true ↔
      ∃ (u : List (Fin b)) (a : Fin b), w = u ++ [a] ∧ (a : ℕ) ≠ 0 := by
  induction w using List.reverseRecOn with
  | nil =>
    rw [DFA.eval_nil]
    simp [lastNonzeroDFA]
  | append_singleton w a _ =>
    rw [DFA.eval_append_singleton]
    simp only [lastNonzeroDFA, decide_eq_true_eq]
    constructor
    · intro h; exact ⟨w, a, rfl, h⟩
    · rintro ⟨u, a', h, ha'⟩
      have h2 := (List.append_inj' h rfl).2
      simp only [List.cons.injEq, and_true] at h2
      rw [h2]
      exact ha'

theorem isRegular_lastNonzero (b : ℕ) :
    Language.IsRegular
      ({w | ∃ (u : List (Fin b)) (a : Fin b), w = u ++ [a] ∧ (a : ℕ) ≠ 0} :
        Set (List (Fin b))) := by
  refine ⟨_, inferInstance, lastNonzeroDFA b, ?_⟩
  ext w
  rw [DFA.mem_accepts]
  change (lastNonzeroDFA b).eval w ∈ ({true} : Set Bool) ↔ _
  rw [Set.mem_singleton_iff, lastNonzeroDFA_eval]
  rfl

/-! ## Paying readouts descend to bounded odd height (section 3) -/

theorem collatzT_pos {n : ℕ} (hn : 0 < n) : 0 < collatzT n := by
  rcases Nat.mod_two_eq_zero_or_one n with h | h
  · have := two_mul_collatzT_even h; omega
  · have := two_mul_collatzT_odd h; omega

/-- Units remain units. -/
theorem not_three_dvd_collatzT {n : ℕ} (hn : ¬ 3 ∣ n) : ¬ 3 ∣ collatzT n := by
  rcases Nat.mod_two_eq_zero_or_one n with h | h
  · have := two_mul_collatzT_even h; omega
  · have := two_mul_collatzT_odd h; omega

theorem collatzT_lt_of_even {n : ℕ} (h1 : 1 < n) (h : n % 2 = 0) : collatzT n < n := by
  have := two_mul_collatzT_even h; omega

theorem heightSet_mono {K K' : ℕ} (h : K ≤ K') : heightSet K ⊆ heightSet K' := by
  rintro n ⟨hn, t, h1, h2, h3⟩
  exact ⟨hn, t, h1, h2, h3.trans h⟩

theorem one_mem_heightSet (K : ℕ) : 1 ∈ heightSet K :=
  ⟨one_pos, 0, rfl, fun i hi => absurd hi (Nat.not_lt_zero i), by simp [oddSteps]⟩

/-- Prepending one halted step: `T n ∈ H_K` and `n ≠ 1` give
`n ∈ H_(K + n mod 2)`. -/
theorem mem_heightSet_of_collatzT {n K : ℕ} (hn : 0 < n) (h1 : n ≠ 1)
    (h : collatzT n ∈ heightSet K) : n ∈ heightSet (K + n % 2) := by
  obtain ⟨-, t, hreach, hfirst, hodd⟩ := h
  refine ⟨hn, t + 1, by rw [Function.iterate_succ_apply]; exact hreach, fun i hi => ?_, ?_⟩
  · rcases i with _ | i
    · exact h1
    · rw [Function.iterate_succ_apply]
      exact hfirst i (by omega)
  · rw [oddSteps_succ']
    omega

/-- A unit `n` with `h(n) ≤ c` reaches 1 with at most `h(n)` odd steps: each
odd unit edge pays at least 1 and the halvings after the last odd step
end at 1. -/
theorem mem_heightSet_of_pays {h : ℕ → ℕ} (hp : PaysUnitEdges h) (c : ℕ) :
    ∀ n : ℕ, h n ≤ c → 0 < n → ¬ 3 ∣ n → n ∈ heightSet (h n) := by
  induction c using Nat.strong_induction_on with
  | _ c ihc =>
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ihn =>
      intro hc hn h3
      by_cases h1 : n = 1
      · subst h1
        exact one_mem_heightSet _
      have hgt : 1 < n := by omega
      obtain ⟨hle, hodd⟩ := hp n hgt h3
      have hTpos := collatzT_pos hn
      have hT3 := not_three_dvd_collatzT h3
      rcases Nat.mod_two_eq_zero_or_one n with he | ho
      · have hm := ihn (collatzT n) (collatzT_lt_of_even hgt he) (hle.trans hc) hTpos hT3
        have := mem_heightSet_of_collatzT hn h1 hm
        rw [he, add_zero] at this
        exact heightSet_mono hle this
      · have hdrop := hodd ho
        have hm := ihc (h (collatzT n)) (by omega) (collatzT n) le_rfl hTpos hT3
        have := mem_heightSet_of_collatzT hn h1 hm
        rw [ho] at this
        exact heightSet_mono hdrop this

/-- The numeral language of a unit sublevel set is the intersection of the
truncated-readout, mod-3 and canonicality languages. -/
theorem isRegular_unitSublevel {b d : ℕ} (hb : 2 ≤ b) (R : MatrixReadout b d) (B : ℕ) :
    (lsbLanguage b {n | 0 < n ∧ ¬ 3 ∣ n ∧ R.lsbValue n ≤ B}).IsRegular := by
  have h := ((R.isRegular_sublevel B).inf (isRegular_not_three_dvd b)).inf
    (isRegular_lastNonzero b)
  convert h using 1
  ext w
  change (∃ n ∈ {n | 0 < n ∧ ¬ 3 ∣ n ∧ R.lsbValue n ≤ B}, w = numeral b n) ↔
    (dotProduct R.out (R.wordVec w) ≤ B ∧ ¬ 3 ∣ Nat.ofDigits b (w.map Fin.val)) ∧
      ∃ (u : List (Fin b)) (a : Fin b), w = u ++ [a] ∧ (a : ℕ) ≠ 0
  constructor
  · rintro ⟨n, ⟨hn, h3, hB⟩, rfl⟩
    refine ⟨⟨hB, by rw [ofDigits_numeral hb]; exact h3⟩, ?_⟩
    have hn0 : n ≠ 0 := by omega
    have hne : numeral b n ≠ [] := by
      intro h0
      have := length_numeral hb n
      rw [h0, List.length_nil] at this
      exact Nat.digits_ne_nil_iff_ne_zero.2 hn0 (List.eq_nil_of_length_eq_zero this.symm)
    refine ⟨(numeral b n).dropLast, (numeral b n).getLast hne,
      (List.dropLast_append_getLast hne).symm, fun ha0 => ?_⟩
    have hd : Nat.digits b n =
        ((numeral b n).dropLast.map Fin.val) ++ [((numeral b n).getLast hne : ℕ)] := by
      rw [← numeral_map_val hb]
      conv_lhs => rw [← List.dropLast_append_getLast hne]
      rw [List.map_append]
      rfl
    apply Nat.getLast_digit_ne_zero b hn0
    simp [hd, ha0]
  · rintro ⟨⟨hB, h3⟩, u, a, rfl, ha⟩
    set n := Nat.ofDigits b ((u ++ [a]).map Fin.val) with hn
    have hdig : Nat.digits b n = (u ++ [a]).map Fin.val := by
      refine Nat.digits_ofDigits b (by omega) _ (fun l hl => ?_) (fun _ => ?_)
      · obtain ⟨x, -, rfl⟩ := List.mem_map.1 hl
        exact x.isLt
      · simp [ha]
    have hnum : numeral b n = u ++ [a] :=
      (List.map_injective_iff.2 Fin.val_injective) (by rw [numeral_map_val hb, hdig])
    refine ⟨n, ⟨Nat.pos_of_ne_zero fun h0 => h3 (h0 ▸ dvd_zero 3), h3, ?_⟩, hnum.symm⟩
    rw [MatrixReadout.lsbValue_eq, hnum]
    exact hB

/-- Section 3 for the least-significant-first reading. -/
theorem unitSublevelsFinite_lsb {b d : ℕ} (hb : 2 ≤ b) (hpow : ∀ m : ℕ, b ≠ 2 ^ m)
    (R : MatrixReadout b d) (hp : PaysUnitEdges R.lsbValue) :
    UnitSublevelsFinite R.lsbValue := by
  intro B
  refine finite_of_lsb_regular hb hpow (K := B) ?_ (isRegular_unitSublevel hb R B)
  rintro n ⟨hn, h3, hB⟩
  exact heightSet_mono hB (mem_heightSet_of_pays hp _ n le_rfl hn h3)

/-- Section 3: paying matrix readouts have finite unit sublevel sets, in
both digit-order readings (the most-significant-first reading is the
least-significant-first reading of the transposed data). -/
theorem readoutPart_holds : readoutPart := by
  intro b hb hpow d R
  refine ⟨unitSublevelsFinite_lsb hb hpow R, fun hp => ?_⟩
  rw [R.msbValue_eq_transposed] at hp ⊢
  exact unitSublevelsFinite_lsb hb hpow R.transposed hp

theorem claim : statement :=
  ⟨regularPart_holds, readoutPart_holds⟩

end Collatz.L9492
