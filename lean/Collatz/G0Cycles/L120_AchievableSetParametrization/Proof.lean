/-
Collatz/G0Cycles/L120_AchievableSetParametrization/Proof.lean -- proof of
claim L120.

Wiki claim: wiki/theory/g0_cycles/L120_achievable_set_parametrization (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Setup (rho and the affine composite): `wordMap_affine` writes the
  composite of `T`'s branches as `slope * x + const`, `slope_shape`
  evaluates the slope `3^k / 2^n`, and `wordMap_eq`,
  `iterate_eq_wordMap` and `rhoAffine_holds` give the parenthetical:
  the affine form, `T^n(x)` for a natural `x` carrying the word, and
  the unique fixed point `rho/D`.
* The accumulator `rho -> 3 rho + 2^i` at each odd step, unrolled
  (`rho_acc`), and the term count for ones at strictly increasing
  positions (`rho_positions`): `rho = SUM_t 3^(k-1-t) 2^(q_t)`.
* (1) Bijection: a valid displacement gives `k` ones with one at index
  0 (`IsValid.isShapeWord`); two valid displacements with the same
  word have strictly monotone positions with one range
  (`dispWord_injOn`); a normalized shape word is the displacement of
  its sorted 1-positions (`dispWord_surjOn`, through
  `Finset.orderEmbOfFin`).
* (2) Evaluation: `rho_positions` at the shifted positions, with
  `2^(p_t + u_t) = 2^(p_t) 2^(u_t)` (`rho_dispWord`, `term_int`,
  `evaluation_holds`).
* Block compositions: the positions closed by `n` at index `k`
  (`pext`) telescope the blocks (`blocks_eq`, `sum_blocks_eq`); a
  valid displacement has blocks `≥ 1` summing to `n`, and conversely
  (`isValid_of_blocks`); the composition determines the displacement
  (`blocks_injective`) and every composition of `n` is attained
  (`ofBlocks`, `blocks_ofBlocks`).
* (3) Reachability: a greedy move from a block above the target to a
  block below it lowers the L1 distance by exactly 2
  (`dist_blockMove`, `exists_donor`), so `greedy_path` reaches the
  target through compositions with entries `≥ 1`; a block-move keeps
  validity (`IsValid.of_move`), the base word is valid
  (`base_valid`, from `n > k`), and `reach_path` and
  `reachability_holds` transfer the path to displacements and give
  the achievable-set identity.
* (4) Single moves: a position shift `δ` changes each block by
  consecutive differences of `δ` (`blocks_shift`); the shifted
  candidate has the moved composition, so it is the post-move
  displacement, and the evaluator gives `+S` or `-S/2`
  (`singleMove_holds`).
* `claim` composes the five parts.
-/
import Collatz.G0Cycles.L120_AchievableSetParametrization.Statement

namespace Collatz.L120

/-! Setup: the affine composite of `T` over a word -/

/-- The slope of the composite `wordMap s m`: the product of the
branch slopes `3/2` (letter 1) and `1/2` (letter 0). -/
def slope {n : ℕ} (s : Fin n → Bool) (m : ℕ) : ℚ :=
  ∏ i ∈ Finset.range m, if h : i < n then (if s ⟨i, h⟩ then 3 / 2 else 1 / 2) else 1

theorem wordMap_affine {n : ℕ} (s : Fin n → Bool) (m : ℕ) (x : ℚ) :
    wordMap s m x = slope s m * x + wordMap s m 0 := by
  induction m with
  | zero => simp [wordMap, slope]
  | succ m ih =>
    unfold wordMap
    rw [slope, Finset.prod_range_succ, ← slope]
    by_cases h : m < n
    · simp only [h, ↓reduceDIte, ih]
      cases s ⟨m, h⟩ <;> simp only [stepT, Bool.false_eq_true, ↓reduceIte] <;> ring
    · simp only [h, ↓reduceDIte, ih]
      ring

theorem slope_shape {n k : ℕ} {s : Fin n → Bool}
    (hs : (Finset.univ.filter fun i => s i = true).card = k) :
    slope s n = 3 ^ k / 2 ^ n := by
  have hkn : k ≤ n := by
    rw [← hs]
    exact (Finset.card_filter_le _ _).trans (by simp)
  have hrest : (Finset.univ.filter fun i : Fin n => ¬ s i = true).card = n - k := by
    have := Finset.card_filter_add_card_filter_not
      (s := (Finset.univ : Finset (Fin n))) (fun i => s i = true)
    simp only [Finset.card_univ, Fintype.card_fin] at this
    omega
  rw [slope, ← Fin.prod_univ_eq_prod_range
    (fun i => if h : i < n then (if s ⟨i, h⟩ then (3 / 2 : ℚ) else 1 / 2) else 1) n]
  simp only [Fin.is_lt, dite_true, Fin.eta]
  rw [Finset.prod_ite, Finset.prod_const, Finset.prod_const, hs, hrest]
  have hn : n = k + (n - k) := by omega
  conv_rhs => rw [hn]
  rw [pow_add, div_pow, div_pow, one_pow]
  field_simp

/-- The parenthetical: the composite is `x ↦ (3^k x + rho)/2^n`. -/
theorem wordMap_eq {n k : ℕ} {s : Fin n → Bool}
    (hs : (Finset.univ.filter fun i => s i = true).card = k) (x : ℚ) :
    wordMap s n x = (3 ^ k * x + rho s) / 2 ^ n := by
  rw [wordMap_affine, slope_shape hs, rho]
  field_simp

/-- A natural `x` carrying `s` follows the composite: `T^m(x)` is
`wordMap s m x` for `m ≤ n`. -/
theorem iterate_eq_wordMap {n : ℕ} (s : Fin n → Bool) (x : ℕ)
    (hx : ∀ i : Fin n, parityVec x i.val = (s i).toNat) :
    ∀ m ≤ n, ((collatzT^[m] x : ℕ) : ℚ) = wordMap s m x := by
  intro m
  induction m with
  | zero => intro _; simp [wordMap]
  | succ m ih =>
    intro hm
    have hmn : m < n := by omega
    have hp := hx ⟨m, hmn⟩
    simp only [parityVec] at hp
    rw [Function.iterate_succ_apply', wordMap]
    simp only [hmn, ↓reduceDIte]
    rw [← ih (by omega), stepT]
    set y := collatzT^[m] x
    cases hsm : s ⟨m, hmn⟩
    · rw [hsm] at hp
      simp only [Bool.toNat_false] at hp
      rw [collatzT_of_even hp]
      simp only [Bool.false_eq_true, ↓reduceIte]
      rw [Nat.cast_div (Nat.dvd_of_mod_eq_zero hp) (by norm_num)]
      norm_num
    · rw [hsm] at hp
      simp only [Bool.toNat_true] at hp
      rw [collatzT_of_odd hp]
      simp only [↓reduceIte]
      rw [Nat.cast_div (Nat.dvd_of_mod_eq_zero (by omega)) (by norm_num)]
      push_cast
      ring

theorem rhoAffine_holds {n k : ℕ} (hD : 0 < (2 : ℤ) ^ n - 3 ^ k) : rhoAffine n k := by
  intro s hs
  have hD' : (2 : ℚ) ^ n - 3 ^ k ≠ 0 := by
    have : (0 : ℚ) < (2 : ℚ) ^ n - 3 ^ k := by exact_mod_cast hD
    exact this.ne'
  refine ⟨wordMap_eq hs.1, fun x hx => ?_, fun x => ?_⟩
  · rw [iterate_eq_wordMap s x hx n le_rfl, wordMap_eq hs.1]
  · rw [wordMap_eq hs.1, div_eq_iff (pow_ne_zero _ (by norm_num)), eq_div_iff hD']
    constructor <;> intro h <;> linear_combination -h

/-! The rho accumulator: rho -> 3 rho + 2^i at each odd step i -/

/-- The letter at index `j`, `false` past the end of the word. -/
def bit {n : ℕ} (s : Fin n → Bool) (j : ℕ) : Bool :=
  if h : j < n then s ⟨j, h⟩ else false

/-- The number of ones at indices `j < i < m`. -/
def cnt {n : ℕ} (s : Fin n → Bool) (j m : ℕ) : ℕ :=
  ∑ i ∈ Finset.range m, if j < i ∧ bit s i = true then 1 else 0

theorem cnt_self {n : ℕ} (s : Fin n → Bool) (m : ℕ) : cnt s m m = 0 := by
  apply Finset.sum_eq_zero
  intro i hi
  rw [Finset.mem_range] at hi
  split_ifs with h
  · omega
  · rfl

/-- Unrolled accumulator: `2^m wordMap s m 0` is the sum over the ones
`j < m` of `3^(ones in (j, m)) 2^j`. -/
theorem rho_acc {n : ℕ} (s : Fin n → Bool) :
    ∀ m ≤ n, (2 : ℚ) ^ m * wordMap s m 0 =
      ∑ j ∈ Finset.range m, if bit s j = true then (3 : ℚ) ^ cnt s j m * 2 ^ j else 0 := by
  intro m
  induction m with
  | zero => intro _; simp [wordMap]
  | succ m ih =>
    intro hm
    have hmn : m < n := by omega
    have hb : bit s m = s ⟨m, hmn⟩ := by simp [bit, hmn]
    have hcnt : ∀ j ∈ Finset.range m,
        cnt s j (m + 1) = cnt s j m + if bit s m = true then 1 else 0 := by
      intro j hj
      rw [Finset.mem_range] at hj
      simp only [cnt, Finset.sum_range_succ]
      congr 1
      by_cases hbm : bit s m = true <;> simp [hbm, hj]
    rw [Finset.sum_range_succ, Finset.sum_congr rfl (fun j hj => by rw [hcnt j hj]),
      cnt, Finset.sum_range_succ]
    rw [show (∑ i ∈ Finset.range m, if m < i ∧ bit s i = true then 1 else 0) = 0 from
      cnt_self s m]
    rw [wordMap]
    simp only [hmn, ↓reduceDIte]
    have ih' := ih (by omega)
    rw [← hb]
    cases hbm : bit s m
    · simp only [stepT, Bool.false_eq_true, ↓reduceIte, add_zero]
      rw [← ih', pow_succ]
      ring
    · simp only [stepT, ↓reduceIte, lt_self_iff_false, false_and, add_zero, pow_zero,
        one_mul, pow_succ]
      have h3 : (∑ x ∈ Finset.range m,
          if bit s x = true then (3 : ℚ) ^ cnt s x m * 3 * 2 ^ x else 0) =
          3 * ∑ x ∈ Finset.range m,
            if bit s x = true then (3 : ℚ) ^ cnt s x m * 2 ^ x else 0 := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun x _ => ?_
        split_ifs <;> ring
      rw [h3, ← ih']
      ring

/-- The rho formula for the word whose ones sit at the strictly
increasing positions `q`: `rho = SUM_t 3^(k-1-t) 2^(q_t)`. -/
theorem rho_positions {n k : ℕ} (s : Fin n → Bool) (q : Fin k → ℕ) (hq : StrictMono q)
    (hqn : ∀ t, q t < n) (hs : ∀ i : Fin n, s i = true ↔ ∃ t, q t = i.val) :
    rho s = ∑ t, (3 : ℚ) ^ (k - 1 - t.val) * 2 ^ (q t) := by
  have hbit : ∀ j, bit s j = true ↔ ∃ t, q t = j := by
    intro j
    unfold bit
    split_ifs with h
    · exact hs ⟨j, h⟩
    · simp only [false_iff, not_exists]
      intro t ht
      exact h (ht ▸ hqn t)
  rw [rho, rho_acc s n le_rfl, ← Finset.sum_filter]
  have himg : (Finset.range n).filter (fun j => bit s j = true) = Finset.univ.image q := by
    ext j
    simp only [Finset.mem_filter, Finset.mem_range, hbit, Finset.mem_image, Finset.mem_univ,
      true_and]
    constructor
    · rintro ⟨_, t, rfl⟩
      exact ⟨t, rfl⟩
    · rintro ⟨t, rfl⟩
      exact ⟨hqn t, t, rfl⟩
  rw [himg, Finset.sum_image (fun a _ b _ h => hq.injective h)]
  refine Finset.sum_congr rfl fun t _ => ?_
  have hc : cnt s (q t) n = k - 1 - t.val := by
    rw [cnt, ← Finset.card_filter]
    have : (Finset.range n).filter (fun i => q t < i ∧ bit s i = true) =
        (Finset.Ioi t).image q := by
      ext i
      simp only [Finset.mem_filter, Finset.mem_range, hbit, Finset.mem_image, Finset.mem_Ioi]
      constructor
      · rintro ⟨_, hlt, t', rfl⟩
        exact ⟨t', hq.lt_iff_lt.mp hlt, rfl⟩
      · rintro ⟨t', ht', rfl⟩
        exact ⟨hqn t', hq ht', t', rfl⟩
    rw [this, Finset.card_image_of_injective _ hq.injective, Fin.card_Ioi]
  rw [hc]

/-! Displacements: positions, the word `s(u)`, and evaluation -/

theorem basePos_zero {n k : ℕ} (hk : 0 < k) : basePos n k ⟨0, hk⟩ = 0 := by
  simp [basePos]

theorem IsValid.pos_zero {n k : ℕ} {u : Fin k → ℤ} (hu : IsValid n k u) (hk : 0 < k) :
    pos n k u ⟨0, hk⟩ = 0 := by
  obtain ⟨⟨hk', h0⟩, -, -⟩ := hu
  simp [pos, basePos_zero hk, h0]

theorem IsValid.toNat_strictMono {n k : ℕ} {u : Fin k → ℤ} (hu : IsValid n k u) :
    StrictMono fun t => (pos n k u t).toNat := by
  intro a b hab
  have h1 := hu.2.1 hab
  have h2 := (hu.2.2 a).1
  simp only
  omega

theorem IsValid.toNat_lt {n k : ℕ} {u : Fin k → ℤ} (hu : IsValid n k u) (t : Fin k) :
    (pos n k u t).toNat < n := by
  have := hu.2.2 t
  omega

theorem IsValid.dispWord_iff {n k : ℕ} {u : Fin k → ℤ} (hu : IsValid n k u) (i : Fin n) :
    dispWord n k u i = true ↔ ∃ t, (pos n k u t).toNat = i.val := by
  simp only [dispWord, decide_eq_true_eq]
  constructor
  · rintro ⟨t, ht⟩
    exact ⟨t, by omega⟩
  · rintro ⟨t, ht⟩
    have := (hu.2.2 t).1
    exact ⟨t, by omega⟩

theorem two_zpow_pos {n k : ℕ} {u : Fin k → ℤ} (hu : IsValid n k u) (t : Fin k) :
    (2 : ℚ) ^ (pos n k u t).toNat = (2 : ℚ) ^ (basePos n k t) * 2 ^ u t := by
  rw [← zpow_natCast, Int.toNat_of_nonneg (hu.2.2 t).1, pos, zpow_add₀ (by norm_num),
    zpow_natCast]

/-- (2) the mass evaluator: `rho(s(u)) = SUM_t M_t 2^(u_t)`. -/
theorem rho_dispWord {n k : ℕ} {u : Fin k → ℤ} (hu : IsValid n k u) :
    rho (dispWord n k u) = ∑ t, (mass n k t : ℚ) * 2 ^ u t := by
  rw [rho_positions _ _ hu.toNat_strictMono hu.toNat_lt hu.dispWord_iff]
  refine Finset.sum_congr rfl fun t _ => ?_
  rw [two_zpow_pos hu, mass]
  push_cast
  ring

theorem term_int {n k : ℕ} {u : Fin k → ℤ} (hu : IsValid n k u) (t : Fin k) :
    (mass n k t : ℚ) * 2 ^ u t =
      ((3 ^ (k - 1 - t.val) * 2 ^ (pos n k u t).toNat : ℤ) : ℚ) := by
  rw [mass]
  push_cast
  rw [two_zpow_pos hu]
  ring

theorem evaluation_holds (n k : ℕ) : evaluation n k := by
  intro u hu
  refine ⟨rho_dispWord hu, ⟨∑ t, 3 ^ (k - 1 - t.val) * 2 ^ (pos n k u t).toNat, ?_⟩,
    fun t => ⟨(hu.2.2 t).1, _, term_int hu t⟩⟩
  rw [rho_dispWord hu]
  push_cast
  exact Finset.sum_congr rfl fun t _ => by rw [term_int hu t]; push_cast; rfl

/-! (1) the bijection with valid displacements -/

theorem IsValid.isShapeWord {n k : ℕ} {u : Fin k → ℤ} (hu : IsValid n k u) :
    IsShapeWord n k (dispWord n k u) := by
  obtain ⟨hk, h0⟩ := hu.1
  have hn : 0 < n := by
    have := hu.2.2 ⟨0, hk⟩
    omega
  refine ⟨?_, hn, ?_⟩
  · let f : Fin k → Fin n := fun t => ⟨(pos n k u t).toNat, hu.toNat_lt t⟩
    have hf : Function.Injective f := fun a b h =>
      hu.toNat_strictMono.injective (congrArg Fin.val h)
    have : (Finset.univ.filter fun i => dispWord n k u i = true) = Finset.univ.image f := by
      ext i
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, hu.dispWord_iff,
        Finset.mem_image, f, Fin.ext_iff]
    rw [this, Finset.card_image_of_injective _ hf, Finset.card_univ, Fintype.card_fin]
  · rw [hu.dispWord_iff]
    exact ⟨⟨0, hk⟩, by rw [hu.pos_zero hk]; rfl⟩

theorem dispWord_injOn (n k : ℕ) : Set.InjOn (dispWord n k) {u | IsValid n k u} := by
  intro u hu u' hu' h
  have hr : ∀ {a b : Fin k → ℤ}, IsValid n k a → IsValid n k b →
      dispWord n k a = dispWord n k b → Set.range (pos n k a) ⊆ Set.range (pos n k b) := by
    intro a b ha hb hab x ⟨t, ht⟩
    have hb' := ha.2.2 t
    have hi : (pos n k a t).toNat < n := ha.toNat_lt t
    have h1 : dispWord n k a ⟨(pos n k a t).toNat, hi⟩ = true :=
      (ha.dispWord_iff _).mpr ⟨t, rfl⟩
    rw [hab, hb.dispWord_iff] at h1
    obtain ⟨t', ht'⟩ := h1
    have := (hb.2.2 t').1
    exact ⟨t', by simp only at ht'; omega⟩
  have hpos : pos n k u = pos n k u' :=
    (StrictMono.range_inj_of_wellFoundedLT hu.2.1 hu'.2.1).mp
      (Set.Subset.antisymm (hr hu hu' h) (hr hu' hu h.symm))
  funext t
  have := congrFun hpos t
  simp only [pos] at this
  omega

theorem dispWord_surjOn (n k : ℕ) :
    Set.SurjOn (dispWord n k) {u | IsValid n k u} {s | IsShapeWord n k s} := by
  intro s ⟨hcard, hn, hs0⟩
  set S := Finset.univ.filter fun i : Fin n => s i = true
  have h0S : (⟨0, hn⟩ : Fin n) ∈ S := by simp [S, hs0]
  have hk : 0 < k := hcard ▸ Finset.card_pos.mpr ⟨_, h0S⟩
  let e := S.orderEmbOfFin hcard
  have he0 : (e ⟨0, hk⟩).val = 0 := by
    have hmin : e ⟨0, hk⟩ = S.min' ⟨_, h0S⟩ := Finset.orderEmbOfFin_zero hcard hk
    have hle : S.min' ⟨_, h0S⟩ ≤ ⟨0, hn⟩ := Finset.min'_le _ _ h0S
    rw [hmin]
    exact Nat.le_zero.mp hle
  let u : Fin k → ℤ := fun t => ((e t).val : ℤ) - basePos n k t
  have hpos : ∀ t, pos n k u t = (e t).val := by
    intro t
    simp only [pos, u]
    ring
  have hu : IsValid n k u := by
    refine ⟨⟨hk, ?_⟩, ?_, fun t => ?_⟩
    · simp only [u, he0, basePos_zero hk]
      rfl
    · intro a b hab
      rw [hpos, hpos]
      exact_mod_cast e.strictMono hab
    · rw [hpos]
      have := (e t).isLt
      omega
  refine ⟨u, hu, ?_⟩
  funext i
  rw [Bool.eq_iff_iff, hu.dispWord_iff]
  have hmem : i ∈ S ↔ s i = true := by simp [S]
  rw [← hmem, ← Finset.mem_coe, ← Finset.range_orderEmbOfFin S hcard]
  simp only [hpos, Int.toNat_natCast, Set.mem_range, Fin.ext_iff]
  rfl

theorem bijection_holds (n k : ℕ) : bijection n k :=
  ⟨fun _ hu => hu.isShapeWord, dispWord_injOn n k, dispWord_surjOn n k⟩

/-! Block compositions: the positions extended by `n` at index `k` -/

/-- The shifted positions on `ℕ`, closed by `n` at every index `≥ k`;
the blocks are its consecutive differences. -/
def pext (n k : ℕ) (u : Fin k → ℤ) (j : ℕ) : ℤ :=
  if h : j < k then pos n k u ⟨j, h⟩ else n

theorem pext_fin {n k : ℕ} (u : Fin k → ℤ) (t : Fin k) : pext n k u t.val = pos n k u t := by
  simp [pext]

theorem pext_ge {n k : ℕ} (u : Fin k → ℤ) {j : ℕ} (hj : k ≤ j) : pext n k u j = n := by
  simp [pext, show ¬ j < k by omega]

theorem blocks_eq {n k : ℕ} (u : Fin k → ℤ) (t : Fin k) :
    blocks n k u t = pext n k u (t.val + 1) - pext n k u t.val := by
  rw [pext_fin]
  rfl

theorem sum_blocks_eq {n k : ℕ} (u : Fin k → ℤ) :
    ∑ t, blocks n k u t = n - pext n k u 0 := by
  simp only [blocks_eq]
  rw [Fin.sum_univ_eq_sum_range (fun j => pext n k u (j + 1) - pext n k u j) k,
    Finset.sum_range_sub, pext_ge u le_rfl]

theorem IsValid.one_le_blocks {n k : ℕ} {u : Fin k → ℤ} (hu : IsValid n k u) (t : Fin k) :
    1 ≤ blocks n k u t := by
  unfold blocks
  split_ifs with h
  · have := hu.2.1 (show t < ⟨t.val + 1, h⟩ from Fin.mk_lt_mk.mpr (by omega))
    omega
  · have := (hu.2.2 t).2
    omega

theorem IsValid.sum_blocks {n k : ℕ} {u : Fin k → ℤ} (hu : IsValid n k u) :
    ∑ t, blocks n k u t = n := by
  obtain ⟨hk, -⟩ := hu.1
  rw [sum_blocks_eq, show (0 : ℕ) = (⟨0, hk⟩ : Fin k).val from rfl, pext_fin,
    hu.pos_zero hk]
  ring

/-- A displacement whose blocks are all `≥ 1` and sum to `n` is valid. -/
theorem isValid_of_blocks {n k : ℕ} (hk : 0 < k) {u : Fin k → ℤ}
    (h1 : ∀ t, 1 ≤ blocks n k u t) (hsum : ∑ t, blocks n k u t = n) : IsValid n k u := by
  have h0 : pext n k u 0 = 0 := by
    rw [sum_blocks_eq] at hsum
    omega
  have hstep : ∀ j < k, pext n k u j + 1 ≤ pext n k u (j + 1) := by
    intro j hj
    have := h1 ⟨j, hj⟩
    rw [blocks_eq] at this
    simp only at this
    omega
  have hmono : ∀ a b, a ≤ b → b ≤ k →
      pext n k u a + ((b - a : ℕ) : ℤ) ≤ pext n k u b := by
    intro a b hab
    induction b, hab using Nat.le_induction with
    | base => intro _; simp
    | succ b hab ih =>
      intro hb
      have := hstep b (by omega)
      have := ih (by omega)
      have hc : ((b + 1 - a : ℕ) : ℤ) = ((b - a : ℕ) : ℤ) + 1 := by omega
      omega
  refine ⟨⟨hk, ?_⟩, ?_, fun t => ?_⟩
  · have := pext_fin (n := n) u ⟨0, hk⟩
    simp only at this
    rw [h0, pos, basePos_zero hk] at this
    omega
  · intro a b hab
    have := hmono a.val b.val (le_of_lt hab) b.isLt.le
    rw [pext_fin, pext_fin] at this
    have : ((b.val - a.val : ℕ) : ℤ) ≥ 1 := by
      have : a.val < b.val := hab
      omega
    omega
  · have hA := hmono 0 t.val (Nat.zero_le _) t.isLt.le
    have hB := hmono t.val k t.isLt.le le_rfl
    rw [pext_fin] at hA hB
    rw [pext_ge u le_rfl] at hB
    have : ((k - t.val : ℕ) : ℤ) ≥ 1 := by
      have := t.isLt
      omega
    constructor <;> omega

/-- The block composition determines the displacement. -/
theorem blocks_injective {n k : ℕ} {u u' : Fin k → ℤ} (h : blocks n k u = blocks n k u') :
    u = u' := by
  have hd : ∀ d ≤ k, pext n k u (k - d) = pext n k u' (k - d) := by
    intro d
    induction d with
    | zero => intro _; simp [pext_ge]
    | succ d ih =>
      intro hd
      have hb := congrFun h ⟨k - (d + 1), by omega⟩
      rw [blocks_eq, blocks_eq] at hb
      simp only at hb
      have he : k - (d + 1) + 1 = k - d := by omega
      rw [he, ih (by omega)] at hb
      omega
  funext t
  have := hd (k - t.val) (by omega)
  rw [show k - (k - t.val) = t.val by omega, pext_fin, pext_fin] at this
  simp only [pos] at this
  omega

/-- The displacement with prescribed block composition `c`: positions
the prefix sums of `c`. -/
def ofBlocks (n k : ℕ) (c : Fin k → ℤ) : Fin k → ℤ :=
  fun t => (∑ j ∈ Finset.range t.val, if h : j < k then c ⟨j, h⟩ else 0) - basePos n k t

theorem blocks_ofBlocks {n k : ℕ} {c : Fin k → ℤ} (hsum : ∑ t, c t = n) :
    blocks n k (ofBlocks n k c) = c := by
  set cN : ℕ → ℤ := fun j => if h : j < k then c ⟨j, h⟩ else 0
  have hp : ∀ j, pext n k (ofBlocks n k c) j = if j < k then ∑ i ∈ Finset.range j, cN i
      else (n : ℤ) := by
    intro j
    unfold pext
    split_ifs with h
    · simp only [pos, ofBlocks]
      ring
    · rfl
  have htot : ∑ i ∈ Finset.range k, cN i = n := by
    rw [← hsum, ← Fin.sum_univ_eq_sum_range cN k]
    simp [cN]
  funext t
  rw [blocks_eq, hp, hp]
  simp only [t.isLt, ↓reduceIte]
  split_ifs with h
  · rw [Finset.sum_range_succ]
    simp [cN, t.isLt]
  · have ht : t.val + 1 = k := by omega
    have hr : ∑ i ∈ Finset.range k, cN i = ∑ i ∈ Finset.range (t.val + 1), cN i := by
      rw [ht]
    rw [← htot, hr, Finset.sum_range_succ]
    simp [cN, t.isLt]

/-! (3) reachability: the greedy block-move path -/

theorem blockMove_apply {k : ℕ} (c : Fin k → ℤ) {i j : Fin k} (hij : i ≠ j) (t : Fin k) :
    blockMove c i j t = c t - (if t = i then 1 else 0) + (if t = j then 1 else 0) := by
  unfold blockMove
  by_cases hti : t = i
  · subst hti
    simp [hij]
  · by_cases htj : t = j
    · subst htj
      simp [hti]
    · simp [hti, htj]

theorem sum_blockMove {k : ℕ} (c : Fin k → ℤ) {i j : Fin k} (hij : i ≠ j) :
    ∑ t, blockMove c i j t = ∑ t, c t := by
  simp only [blockMove_apply c hij, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
  ring

theorem one_le_blockMove {k : ℕ} {c : Fin k → ℤ} {i j : Fin k} (hij : i ≠ j)
    (h1 : ∀ t, 1 ≤ c t) (hi : 2 ≤ c i) (t : Fin k) : 1 ≤ blockMove c i j t := by
  rw [blockMove_apply c hij]
  have := h1 t
  by_cases hti : t = i
  · subst hti
    simp [hij]
    omega
  · by_cases htj : t = j
    · subst htj
      simp [hti]
      omega
    · simp [hti, htj]
      omega

/-- A greedy move lowers the L1 distance to the target by exactly 2. -/
theorem dist_blockMove {k : ℕ} {b c : Fin k → ℤ} {i j : Fin k} (hij : i ≠ j)
    (hi : c i < b i) (hj : b j < c j) :
    ∑ t, |blockMove b i j t - c t| + 2 = ∑ t, |b t - c t| := by
  have hpt : ∀ t, |blockMove b i j t - c t| + (if t = i then 1 else 0) +
      (if t = j then 1 else 0) = |b t - c t| := by
    intro t
    rw [blockMove_apply b hij]
    by_cases hti : t = i
    · subst hti
      simp only [↓reduceIte, hij]
      rw [abs_of_nonneg (by omega), abs_of_nonneg (by omega)]
      ring
    · by_cases htj : t = j
      · subst htj
        simp only [hti, ↓reduceIte]
        rw [abs_of_nonpos (by omega), abs_of_nonpos (by omega)]
        ring
      · simp [hti, htj]
  rw [← Finset.sum_congr rfl fun t _ => hpt t, Finset.sum_add_distrib, Finset.sum_add_distrib,
    Finset.sum_ite_eq', Finset.sum_ite_eq']
  simp only [Finset.mem_univ, ↓reduceIte]
  ring

/-- Two distinct compositions of the same total have a block above and
a block below the target. -/
theorem exists_donor {k : ℕ} {b c : Fin k → ℤ} (hsum : ∑ t, b t = ∑ t, c t)
    (hbc : b ≠ c) :
    ∃ i j, c i < b i ∧ b j < c j := by
  have hup : ∃ i, c i < b i := by
    by_contra h
    simp only [not_exists, not_lt] at h
    exact hbc (funext fun t => (Finset.sum_eq_sum_iff_of_le fun t _ => h t).mp hsum t
      (Finset.mem_univ t))
  have hdown : ∃ j, b j < c j := by
    by_contra h
    simp only [not_exists, not_lt] at h
    exact hbc (funext fun t => ((Finset.sum_eq_sum_iff_of_le fun t _ => h t).mp hsum.symm t
      (Finset.mem_univ t)).symm)
  obtain ⟨i, hi⟩ := hup
  obtain ⟨j, hj⟩ := hdown
  exact ⟨i, j, hi, hj⟩

/-- The greedy path on compositions: from `b` to `c` (entries `≥ 1`,
equal totals) by single block-moves, every intermediate composition
with entries `≥ 1` and the same total. -/
theorem greedy_path {k : ℕ} :
    ∀ N : ℕ, ∀ b c : Fin k → ℤ, (∀ t, 1 ≤ b t) → (∀ t, 1 ≤ c t) →
      ∑ t, b t = ∑ t, c t → ∑ t, |b t - c t| ≤ N →
      ∃ (m : ℕ) (w : ℕ → Fin k → ℤ), w 0 = b ∧ w m = c ∧
        (∀ l ≤ m, (∀ t, 1 ≤ w l t) ∧ ∑ t, w l t = ∑ t, b t) ∧
        ∀ l < m, IsBlockMove (w l) (w (l + 1)) := by
  intro N
  induction N with
  | zero =>
    intro b c hb hc hsum hN
    by_cases hbc : b = c
    · subst hbc
      exact ⟨0, fun _ => b, rfl, rfl, fun l _ => ⟨hb, rfl⟩,
        fun l hl => absurd hl (by omega)⟩
    · obtain ⟨i, j, hi, hj⟩ := exists_donor hsum hbc
      have hij : i ≠ j := by rintro rfl; omega
      have := dist_blockMove hij hi hj
      have : 0 ≤ ∑ t, |blockMove b i j t - c t| :=
        Finset.sum_nonneg fun t _ => abs_nonneg _
      push_cast at hN
      omega
  | succ N ih =>
    intro b c hb hc hsum hN
    by_cases hbc : b = c
    · subst hbc
      exact ⟨0, fun _ => b, rfl, rfl, fun l _ => ⟨hb, rfl⟩,
        fun l hl => absurd hl (by omega)⟩
    · obtain ⟨i, j, hi, hj⟩ := exists_donor hsum hbc
      have hij : i ≠ j := by rintro rfl; omega
      have hi2 : 2 ≤ b i := by have := hc i; omega
      have hd := dist_blockMove hij hi hj
      obtain ⟨m, w, hw0, hwm, hwl, hmv⟩ := ih (blockMove b i j) c
        (one_le_blockMove hij hb hi2) hc (by rw [sum_blockMove b hij, hsum])
        (by push_cast at hN; omega)
      refine ⟨m + 1, fun l => if l = 0 then b else w (l - 1), by simp, by simp [hwm],
        fun l hl => ?_, fun l hl => ?_⟩
      · rcases l with _ | l
        · exact ⟨hb, rfl⟩
        · simp only [Nat.add_one_ne_zero, ↓reduceIte, Nat.add_sub_cancel]
          obtain ⟨h1, h2⟩ := hwl l (by omega)
          exact ⟨h1, by rw [h2, sum_blockMove b hij]⟩
      · rcases l with _ | l
        · simp only [↓reduceIte, Nat.zero_add, Nat.one_ne_zero, Nat.sub_self, hw0]
          exact ⟨i, j, hij, hi2, rfl⟩
        · simp only [Nat.add_one_ne_zero, ↓reduceIte, Nat.add_sub_cancel]
          exact hmv l (by omega)

/-- A block-move from a valid displacement lands on a valid one. -/
theorem IsValid.of_move {n k : ℕ} {a b : Fin k → ℤ} (ha : IsValid n k a)
    (hm : IsBlockMove (blocks n k a) (blocks n k b)) : IsValid n k b := by
  obtain ⟨i, j, hij, hi, hb⟩ := hm
  refine isValid_of_blocks ha.1.1 ?_ ?_
  · rw [hb]
    exact one_le_blockMove hij ha.one_le_blocks hi
  · rw [hb, sum_blockMove _ hij, ha.sum_blocks]

/-- The base word is valid: at a rung `2^n > 3^k` forces `n > k`. -/
theorem base_valid {n k : ℕ} (hk : 1 ≤ k) (hD : 0 < (2 : ℤ) ^ n - 3 ^ k) :
    IsValid n k 0 := by
  have hkn : k < n := by
    by_contra h
    have h1 : (2 : ℤ) ^ n ≤ 2 ^ k := pow_le_pow_right₀ (by norm_num) (not_lt.mp h)
    have h2 : (2 : ℤ) ^ k ≤ 3 ^ k := pow_le_pow_left₀ (by norm_num) (by norm_num) k
    linarith
  refine ⟨⟨hk, rfl⟩, ?_, fun t => ?_⟩
  · intro a b hab
    simp only [pos, basePos, Pi.zero_apply, add_zero, Nat.cast_lt]
    have hab' : a.val + 1 ≤ b.val := hab
    calc a.val * n / k < a.val * n / k + 1 := Nat.lt_succ_self _
      _ = (a.val * n + k) / k := (Nat.add_div_right _ (by omega)).symm
      _ ≤ b.val * n / k := Nat.div_le_div_right (by nlinarith)
  · have : basePos n k t < n := by
      rw [basePos, Nat.div_lt_iff_lt_mul (by omega)]
      have := t.isLt
      nlinarith
    simp only [pos, Pi.zero_apply, add_zero]
    omega

/-- (3) every valid displacement is reached from the base word through
valid words. -/
theorem reach_path {n k : ℕ} (hk : 1 ≤ k) (hD : 0 < (2 : ℤ) ^ n - 3 ^ k)
    {u : Fin k → ℤ} (hu : IsValid n k u) :
    ∃ (m : ℕ) (w : ℕ → Fin k → ℤ), w 0 = 0 ∧ w m = u ∧
      (∀ l ≤ m, IsValid n k (w l) ∧ IsShapeWord n k (dispWord n k (w l))) ∧
      ∀ l < m, IsBlockMove (blocks n k (w l)) (blocks n k (w (l + 1))) := by
  have h0 := base_valid hk hD
  obtain ⟨m, w, hw0, hwm, hwl, hmv⟩ := greedy_path
    (∑ t, |blocks n k 0 t - blocks n k u t|).toNat (blocks n k 0) (blocks n k u)
    h0.one_le_blocks hu.one_le_blocks (by rw [h0.sum_blocks, hu.sum_blocks])
    (Int.self_le_toNat _)
  have hbw : ∀ l ≤ m, blocks n k (ofBlocks n k (w l)) = w l := fun l hl =>
    blocks_ofBlocks (by rw [(hwl l hl).2, h0.sum_blocks])
  have hval : ∀ l ≤ m, IsValid n k (ofBlocks n k (w l)) := fun l hl =>
    isValid_of_blocks hk (by rw [hbw l hl]; exact (hwl l hl).1)
      (by rw [hbw l hl, (hwl l hl).2, h0.sum_blocks])
  refine ⟨m, fun l => ofBlocks n k (w l), blocks_injective (n := n) ?_,
    blocks_injective (n := n) ?_,
    fun l hl => ⟨hval l hl, (hval l hl).isShapeWord⟩, fun l hl => ?_⟩
  · rw [hbw 0 (Nat.zero_le _), hw0]
  · rw [hbw m le_rfl, hwm]
  · simp only
    rw [hbw l hl.le, hbw (l + 1) hl]
    exact hmv l hl

theorem reachability_holds {n k : ℕ} (hk : 1 ≤ k) (hD : 0 < (2 : ℤ) ^ n - 3 ^ k) :
    reachability n k := by
  refine ⟨fun u hu => ⟨hu.one_le_blocks, hu.sum_blocks⟩, fun u hu => reach_path hk hD hu,
    Set.ext fun r => ⟨?_, ?_⟩⟩
  · rintro ⟨u, hr, rfl⟩
    have hu : IsValid n k u := by
      induction hr with
      | refl => exact base_valid hk hD
      | tail _ hm ih => exact ih.of_move hm
    exact ⟨u, hu, rho_dispWord hu⟩
  · rintro ⟨u, hu, rfl⟩
    obtain ⟨m, w, hw0, hwm, -, hmv⟩ := reach_path hk hD hu
    have hrt : ∀ l ≤ m, Relation.ReflTransGen
        (fun a b => IsBlockMove (blocks n k a) (blocks n k b)) 0 (w l) := by
      intro l
      induction l with
      | zero => intro _; rw [hw0]
      | succ l ih => intro hl; exact (ih (by omega)).tail (hmv l (by omega))
    exact ⟨u, hwm ▸ hrt m le_rfl, (rho_dispWord hu).symm⟩

/-! (4) the single-move shift algebra -/

/-- Shifting the positions by `δ` (vanishing past the last index)
changes each block by the difference of consecutive shifts. -/
theorem blocks_shift {n k : ℕ} (u : Fin k → ℤ) (δ : ℕ → ℤ)
    (hδ : ∀ s, k ≤ s → δ s = 0) (t : Fin k) :
    blocks n k (fun t => u t + δ t.val) t = blocks n k u t + δ (t.val + 1) - δ t.val := by
  have hp : ∀ s, pext n k (fun t => u t + δ t.val) s = pext n k u s + δ s := by
    intro s
    unfold pext
    split_ifs with h
    · simp only [pos]
      ring
    · rw [hδ s (by omega)]
      ring
  rw [blocks_eq, blocks_eq, hp, hp]
  ring

theorem singleMove_holds (n k : ℕ) : singleMove n k := by
  intro u hu i j hij hi u' hu'
  have hv' : IsValid n k u' := hu.of_move ⟨i, j, hij, hi, hu'⟩
  constructor
  · intro hji
    rw [Fin.lt_def] at hji
    set δ : ℕ → ℤ := fun s => if j.val < s ∧ s ≤ i.val then 1 else 0 with hδdef
    have hδ : ∀ s, k ≤ s → δ s = 0 := by
      intro s hs
      have := i.isLt
      simp only [δ]
      split_ifs <;> omega
    have hũ : u' = fun t => u t + δ t.val := by
      apply blocks_injective (n := n)
      rw [hu']
      funext t
      rw [blocks_shift u δ hδ t]
      simp only [blockMove, δ, Fin.ext_iff]
      split_ifs <;> omega
    have hform : ∀ t, u' t = if j < t ∧ t ≤ i then u t + 1 else u t := by
      intro t
      rw [hũ]
      simp only [δ, Fin.lt_def, Fin.le_iff_val_le_val]
      split_ifs <;> ring
    refine ⟨hform, ?_⟩
    rw [rho_dispWord hv', rho_dispWord hu, shiftSum, Finset.sum_filter, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [hform t]
    split_ifs
    · rw [zpow_add_one₀ (by norm_num)]
      ring
    · ring
  · intro hij'
    rw [Fin.lt_def] at hij'
    set δ : ℕ → ℤ := fun s => if i.val < s ∧ s ≤ j.val then -1 else 0 with hδdef
    have hδ : ∀ s, k ≤ s → δ s = 0 := by
      intro s hs
      have := j.isLt
      simp only [δ]
      split_ifs <;> omega
    have hũ : u' = fun t => u t + δ t.val := by
      apply blocks_injective (n := n)
      rw [hu']
      funext t
      rw [blocks_shift u δ hδ t]
      simp only [blockMove, δ, Fin.ext_iff]
      split_ifs <;> omega
    have hform : ∀ t, u' t = if i < t ∧ t ≤ j then u t - 1 else u t := by
      intro t
      rw [hũ]
      simp only [δ, Fin.lt_def, Fin.le_iff_val_le_val]
      split_ifs <;> ring
    refine ⟨hform, ?_⟩
    rw [rho_dispWord hv', rho_dispWord hu, shiftSum, Finset.sum_div, Finset.sum_filter,
      ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [hform t]
    split_ifs
    · rw [zpow_sub_one₀ (by norm_num)]
      ring
    · ring

theorem claim : statement := by
  intro n k hk hD
  exact ⟨rhoAffine_holds hD, bijection_holds n k, evaluation_holds n k,
    reachability_holds hk hD, singleMove_holds n k⟩

end Collatz.L120
