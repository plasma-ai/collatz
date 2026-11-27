/-
Collatz/G2Divergence/L49_TwoTrackWitness/Proof.lean -- proof of claim L49.

Wiki claim: wiki/theory/g2_divergence/b2/L49_two_track_witness (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Lemma T (Terras): the first `k` parities of `n` determine and are
  determined by `n mod 2^k` (`modeq_iff_word`), so every word is one
  residue class (`exists_rep`) and meets an initial interval in
  `L/2^k` plus at most one point (`cnt_bounds`, `cnt_real`).
* Two tracks: a pair of relabelings `φF`, `φG` partitioning `ℕ+` with
  `1` on the G-track (`Tracks`); `twoTrackT` conjugates `collatzT`
  onto each track (`Tracks.T_F`, `Tracks.T_G`), iterates and
  itineraries are the genuine parity words of the index
  (`iter_F`, `itinerary_F`, `itinerary_G`), and the word count splits
  over the tracks (`countWord_split`).
* Uniform discrepancy: order-isomorphic tracks turn size cutoffs into
  exact initial intervals with `L_F + L_G = N` (`exists_L`,
  `sizes_add`, `count_mono`, deviation `≤ 2`); the non-monotone block
  matching `h` is sandwiched between initial intervals
  (`count_sandwich`, deviation `≤ 8`).
* Class-A membership: `mkSys` builds the `ParitySystem` from the
  track pair, Ax1 from `count_pnat`, Ax3 from the uniform bound, Ax2
  from displacement bounds `|φ n - λ n| ≤ D` (`ax2_even_of_disp`,
  `ax2_odd_of_disp`) checked for `fMap5`, `gMap`, `hMap` (by mod-16
  cases from `decide`), `phiFMap`, `phiGMap`.
* Bad set and densities: the F-track is invariant and misses `1`
  (`bad_mem`, `bad_count_ge`); an Abel summation (`abel_id`,
  `lF_lower`) turns the count `≥ c N - K` into the lower logarithmic
  density `≥ c`, and the counting bound gives the lower natural
  density (`density_real`, `LowerBd`). The L32 consequences hold in
  every member (`derivedStatistics`, from `Collatz.L32.claim`), and
  `{sigma = ⊤}` is the complement of `{sigma < ⊤}`.
* The family `S_W(m)`: the displacement bounds with `lam = 2m/(2m-1)`
  (`disp_phiF`) and `2m` (`disp_phiG`), parity preservation, and the
  density `1 - 1/(2m)` from `L_G(N) ≤ N/(2m) + 2` (`family_ncard`).
* Meta-corollary: truth in every member is the semantic reading; the
  members `S_W(m)` refute a null bad set and any uniform lower-density
  bound below `1` (`noDensityBound_of`).
-/
import Collatz.G2Divergence.L49_TwoTrackWitness.Statement
import Collatz.G2Divergence.L32_ClassAStatistics.Proof

/-! ### Terras parity-word bijection and residue-class counting -/

namespace Collatz.L49

/-- the bit of a natural number as an element of `Fin 2` -/
def bit (n : ℕ) : Fin 2 := ⟨n % 2, Nat.mod_lt _ (by norm_num)⟩

/-- the genuine parity word of `n` -/
def word (k n : ℕ) : Fin k → Fin 2 := fun i => bit (collatzT^[i] n)

theorem bit_eq_iff (n m : ℕ) : bit n = bit m ↔ n % 2 = m % 2 := by
  simp [bit, Fin.ext_iff]

theorem word_succ_iff (k n m : ℕ) :
    word (k + 1) n = word (k + 1) m ↔ n % 2 = m % 2 ∧ word k (collatzT n) = word k (collatzT m) := by
  constructor
  · intro h
    refine ⟨?_, ?_⟩
    · have := congrFun h 0
      simpa [word, bit_eq_iff] using this
    · funext i
      have := congrFun h i.succ
      simpa [word, Function.iterate_succ_apply] using this
  · rintro ⟨h1, h2⟩
    funext i
    refine Fin.cases ?_ (fun j => ?_) i
    · simpa [word, bit_eq_iff] using h1
    · have := congrFun h2 j
      simpa [word, Function.iterate_succ_apply] using this

theorem collatzT_even (a : ℕ) : collatzT (2 * a) = a := by
  simp [collatzT]

theorem collatzT_odd (a : ℕ) : collatzT (2 * a + 1) = 3 * a + 2 := by
  have h : ¬ ((2 * a + 1) % 2 = 0) := by omega
  simp only [collatzT, h, ↓reduceIte]
  omega

theorem modeq_step (k n m : ℕ) :
    n ≡ m [MOD 2 ^ (k + 1)] ↔ n % 2 = m % 2 ∧ collatzT n ≡ collatzT m [MOD 2 ^ k] := by
  have hq : (0 : ℕ) < 2 ^ k := by positivity
  rcases Nat.even_or_odd' n with ⟨a, rfl | rfl⟩ <;> rcases Nat.even_or_odd' m with ⟨b, rfl | rfl⟩
  · rw [collatzT_even, collatzT_even]
    have : (2 * a) % 2 = (2 * b) % 2 := by omega
    simp only [this, true_and]
    rw [pow_succ, mul_comm (2 ^ k) 2]
    exact Nat.ModEq.mul_left_cancel_iff' (by norm_num) |>.symm |>.symm
  · have h1 : (2 * a) % 2 ≠ (2 * b + 1) % 2 := by omega
    constructor
    · intro h
      exfalso
      have h2 : 2 * a ≡ 2 * b + 1 [MOD 2] := by
        refine Nat.ModEq.of_dvd ?_ h
        exact dvd_pow_self 2 (Nat.succ_ne_zero k)
      exact h1 h2
    · intro h; exact absurd h.1 h1
  · have h1 : (2 * a + 1) % 2 ≠ (2 * b) % 2 := by omega
    constructor
    · intro h
      exfalso
      have h2 : 2 * a + 1 ≡ 2 * b [MOD 2] := by
        refine Nat.ModEq.of_dvd ?_ h
        exact dvd_pow_self 2 (Nat.succ_ne_zero k)
      exact h1 h2
    · intro h; exact absurd h.1 h1
  · rw [collatzT_odd, collatzT_odd]
    have : (2 * a + 1) % 2 = (2 * b + 1) % 2 := by omega
    simp only [this, true_and]
    rw [Nat.modEq_iff_dvd, Nat.modEq_iff_dvd]
    push_cast
    have hc : IsCoprime ((2 : ℤ) ^ k) 3 := by
      apply IsCoprime.pow_left
      norm_num [Int.isCoprime_iff_gcd_eq_one]
    constructor
    · intro h
      have h' : 2 * (2 : ℤ) ^ k ∣ 2 * ((b : ℤ) - a) := by
        have e1 : (2 : ℤ) ^ (k + 1) = 2 * 2 ^ k := by ring
        have e2 : 2 * ((b : ℤ) - a) = 2 * b + 1 - (2 * a + 1) := by ring
        rw [e1] at h; rw [e2]; exact h
      have h'' : (2 : ℤ) ^ k ∣ (b : ℤ) - a :=
        (mul_dvd_mul_iff_left (by norm_num : (2 : ℤ) ≠ 0)).1 h'
      have : (2 : ℤ) ^ k ∣ 3 * ((b : ℤ) - a) := Dvd.dvd.mul_left h'' 3
      convert this using 1; ring
    · intro h
      have h3 : (2 : ℤ) ^ k ∣ (b : ℤ) - a := by
        have : (2 : ℤ) ^ k ∣ 3 * ((b : ℤ) - a) := by convert h using 1; ring
        exact hc.dvd_of_dvd_mul_left this
      have : 2 * (2 : ℤ) ^ k ∣ 2 * ((b : ℤ) - a) := mul_dvd_mul_left 2 h3
      have e1 : (2 : ℤ) ^ (k + 1) = 2 * 2 ^ k := by ring
      have e2 : 2 * ((b : ℤ) - a) = 2 * b + 1 - (2 * a + 1) := by ring
      rw [e1, ← e2]; exact this

theorem modeq_iff_word (k : ℕ) : ∀ n m : ℕ, n ≡ m [MOD 2 ^ k] ↔ word k n = word k m := by
  induction k with
  | zero =>
    intro n m
    simp [Nat.modEq_one]
    funext i; exact i.elim0
  | succ k ih =>
    intro n m
    rw [modeq_step, word_succ_iff, ih]


theorem exists_rep (k : ℕ) (w : Fin k → Fin 2) : ∃ r : ℕ, ∀ n : ℕ, word k n = w ↔ n ≡ r [MOD 2 ^ k] := by
  have hbij : Function.Bijective (fun r : Fin (2 ^ k) => word k (r : ℕ)) := by
    rw [Fintype.bijective_iff_injective_and_card]
    refine ⟨?_, by simp⟩
    intro a b hab
    have h : (a : ℕ) ≡ (b : ℕ) [MOD 2 ^ k] := (modeq_iff_word k a b).2 hab
    exact Fin.ext (Nat.ModEq.eq_of_lt_of_lt h a.2 b.2)
  obtain ⟨r, hr⟩ := hbij.2 w
  refine ⟨r, fun n => ?_⟩
  rw [← hr]
  exact (modeq_iff_word k n r).symm

theorem Icc_filter_card_eq_count (P : ℕ → Prop) [DecidablePred P] (L : ℕ) :
    ((Finset.Icc 1 L).filter P).card = Nat.count (fun j => P (j + 1)) L := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [Nat.count_succ, ← ih]
    have : Finset.Icc 1 (L + 1) = insert (L + 1) (Finset.Icc 1 L) := by
      ext x; simp only [Finset.mem_Icc, Finset.mem_insert]; omega
    rw [this, Finset.filter_insert]
    split_ifs with h
    · rw [Finset.card_insert_of_notMem (by simp)]
    · simp

theorem card_Icc_modEq (q : ℕ) (hq : 0 < q) (r L : ℕ) [DecidablePred (fun n : ℕ => n ≡ r [MOD q])] :
    L / q ≤ ((Finset.Icc 1 L).filter (fun n => n ≡ r [MOD q])).card ∧
      ((Finset.Icc 1 L).filter (fun n => n ≡ r [MOD q])).card ≤ L / q + 1 := by
  rw [Icc_filter_card_eq_count]
  have h : Nat.count (fun j => j + 1 ≡ r [MOD q]) L = Nat.count (fun j => j ≡ r + q - 1 [MOD q]) L := by
    rw [Nat.count_eq_card_filter_range, Nat.count_eq_card_filter_range]
    congr 1
    apply Finset.filter_congr
    intro j _
    constructor
    · intro hj
      have : j + 1 + (q - 1) ≡ r + (q - 1) [MOD q] := hj.add_right _
      have e : j + 1 + (q - 1) = j + q := by omega
      rw [e] at this
      have e2 : j + q ≡ j [MOD q] := by simp [Nat.ModEq]
      have := e2.symm.trans this
      have e3 : r + (q - 1) = r + q - 1 := by omega
      rwa [e3] at this
    · intro hj
      have : j + 1 ≡ r + q - 1 + 1 [MOD q] := hj.add_right 1
      have e : r + q - 1 + 1 = r + q := by omega
      rw [e] at this
      have e2 : r + q ≡ r [MOD q] := by simp [Nat.ModEq]
      exact this.trans e2
  rw [h, Nat.count_modEq_card L hq (r + q - 1)]
  split_ifs <;> omega


/-- number of `n ∈ [1, L]` with parity word `w` -/
def cnt (k : ℕ) (w : Fin k → Fin 2) (L : ℕ) : ℕ :=
  ((Finset.Icc 1 L).filter (fun n => word k n = w)).card

theorem cnt_bounds (k : ℕ) (w : Fin k → Fin 2) (L : ℕ) :
    L / 2 ^ k ≤ cnt k w L ∧ cnt k w L ≤ L / 2 ^ k + 1 := by
  obtain ⟨r, hr⟩ := exists_rep k w
  have : cnt k w L = ((Finset.Icc 1 L).filter (fun n => n ≡ r [MOD 2 ^ k])).card := by
    unfold cnt
    congr 1
    apply Finset.filter_congr
    intro n _
    exact hr n
  rw [this]
  exact card_Icc_modEq (2 ^ k) (by positivity) r L

theorem cnt_real (k : ℕ) (w : Fin k → Fin 2) (L : ℕ) :
    -1 < (cnt k w L : ℝ) - L * (2⁻¹ : ℝ) ^ k ∧ (cnt k w L : ℝ) - L * (2⁻¹ : ℝ) ^ k ≤ 1 := by
  obtain ⟨h1, h2⟩ := cnt_bounds k w L
  have hq : (0 : ℝ) < 2 ^ k := by positivity
  have e : (2⁻¹ : ℝ) ^ k = 1 / 2 ^ k := by rw [inv_pow]; simp
  rw [e]
  have hd := Nat.div_add_mod L (2 ^ k)
  have hm := Nat.mod_lt L (show 0 < 2 ^ k by positivity)
  have hdr : ((L / 2 ^ k : ℕ) : ℝ) * 2 ^ k + ((L % 2 ^ k : ℕ) : ℝ) = L := by
    have : L / 2 ^ k * 2 ^ k + L % 2 ^ k = L := by rw [mul_comm]; exact hd
    exact_mod_cast this
  have hmr : ((L % 2 ^ k : ℕ) : ℝ) < 2 ^ k := by exact_mod_cast hm
  have hmr0 : (0 : ℝ) ≤ ((L % 2 ^ k : ℕ) : ℝ) := Nat.cast_nonneg _
  have h1r : ((L / 2 ^ k : ℕ) : ℝ) ≤ cnt k w L := by exact_mod_cast h1
  have h2r : (cnt k w L : ℝ) ≤ ((L / 2 ^ k : ℕ) : ℝ) + 1 := by exact_mod_cast h2
  have key : (L : ℝ) * (1 / 2 ^ k) = ((L / 2 ^ k : ℕ) : ℝ) + ((L % 2 ^ k : ℕ) : ℝ) / 2 ^ k := by
    rw [← hdr]; field_simp
  rw [key]
  have : ((L % 2 ^ k : ℕ) : ℝ) / 2 ^ k < 1 := by rw [div_lt_one hq]; exact hmr
  have : 0 ≤ ((L % 2 ^ k : ℕ) : ℝ) / 2 ^ k := by positivity
  constructor <;> linarith

end Collatz.L49

/-! ### Abel summation: logarithmic sums from counting bounds -/

namespace Collatz.L49

section Abel

variable (p : ℕ → Prop) [DecidablePred p]

/-- `#{y ∈ [1, N] : p y}` -/
def aF (N : ℕ) : ℕ := ((Finset.Icc 1 N).filter p).card

/-- `∑_{y ∈ [1, N], p y} 1/y` -/
noncomputable def lF (N : ℕ) : ℝ := ∑ y ∈ (Finset.Icc 1 N).filter p, 1 / (y : ℝ)

theorem Icc_succ_eq (N : ℕ) : Finset.Icc 1 (N + 1) = insert (N + 1) (Finset.Icc 1 N) := by
  ext x; simp only [Finset.mem_Icc, Finset.mem_insert]; omega

theorem aF_succ (N : ℕ) : (aF p (N + 1) : ℝ) = aF p N + if p (N + 1) then 1 else 0 := by
  unfold aF
  rw [Icc_succ_eq, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]; push_cast; ring
  · simp

theorem lF_succ (N : ℕ) : lF p (N + 1) = lF p N + if p (N + 1) then 1 / ((N : ℝ) + 1) else 0 := by
  unfold lF
  rw [Icc_succ_eq, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.sum_insert (by simp)]; push_cast; ring
  · simp

theorem abel_id (N : ℕ) :
    lF p (N + 1) = aF p (N + 1) / ((N : ℝ) + 1) +
      ∑ i ∈ Finset.range N, (aF p (i + 1) : ℝ) / (((i : ℝ) + 1) * ((i : ℝ) + 2)) := by
  induction N with
  | zero =>
    have h1 : lF p 1 = aF p 1 := by
      unfold lF aF
      rw [show Finset.Icc 1 1 = {1} from rfl, Finset.filter_singleton]
      split_ifs <;> simp
    simp [h1]
  | succ N ih =>
    rw [lF_succ, ih, Finset.sum_range_succ]
    have h2 := aF_succ p N
    have h3 := aF_succ p (N + 1)
    have hN : (0 : ℝ) < (N : ℝ) + 1 := by positivity
    push_cast at *
    split_ifs at h3 ⊢ with h
    · have e : (aF p (N + 1 + 1) : ℝ) = aF p (N + 1) + 1 := by rw [h3]
      rw [e]
      field_simp
      ring
    · have e : (aF p (N + 1 + 1) : ℝ) = aF p (N + 1) := by rw [h3]; ring
      rw [e]
      field_simp
      ring

theorem sum_tel (M : ℕ) :
    ∑ i ∈ Finset.range M, (1 : ℝ) / (((i : ℝ) + 1) * ((i : ℝ) + 2)) ≤ 1 := by
  have : ∀ M : ℕ, ∑ i ∈ Finset.range M, (1 : ℝ) / (((i : ℝ) + 1) * ((i : ℝ) + 2)) = 1 - 1 / ((M : ℝ) + 1) := by
    intro M
    induction M with
    | zero => simp
    | succ M ih =>
      rw [Finset.sum_range_succ, ih]
      push_cast
      field_simp
      ring
  rw [this]
  have : (0 : ℝ) ≤ 1 / ((M : ℝ) + 1) := by positivity
  linarith

theorem log_le_sum (M : ℕ) :
    Real.log ((M : ℝ) + 2) ≤ 1 + ∑ i ∈ Finset.range M, (1 : ℝ) / ((i : ℝ) + 2) := by
  induction M with
  | zero =>
    have := Real.log_le_sub_one_of_pos (show (0 : ℝ) < 2 by norm_num)
    simp; linarith
  | succ M ih =>
    rw [Finset.sum_range_succ]
    have hM : (0 : ℝ) < (M : ℝ) + 2 := by positivity
    have h := Real.log_le_sub_one_of_pos (show (0 : ℝ) < ((M : ℝ) + 3) / ((M : ℝ) + 2) by positivity)
    rw [Real.log_div (by positivity) (by positivity)] at h
    have e : ((M : ℝ) + 3) / ((M : ℝ) + 2) - 1 = 1 / ((M : ℝ) + 2) := by field_simp; ring
    rw [e] at h
    push_cast
    have e2 : (M : ℝ) + 1 + 2 = (M : ℝ) + 3 := by ring
    rw [e2]
    have e3 : ((M : ℝ) + 1 : ℝ) = (M : ℝ) + 1 := rfl
    linarith

/-- the logarithmic-sum lower bound from a counting lower bound -/
theorem lF_lower (c K : ℝ) (hc : 0 ≤ c) (hK : 0 ≤ K)
    (h : ∀ N : ℕ, c * N - K ≤ aF p N) (M : ℕ) :
    c * Real.log ((M : ℝ) + 2) - 2 * K ≤ lF p (M + 1) := by
  rw [abel_id]
  have hM : (0 : ℝ) < (M : ℝ) + 1 := by positivity
  have h1 : c - K ≤ (aF p (M + 1) : ℝ) / ((M : ℝ) + 1) := by
    rw [le_div_iff₀ hM]
    have := h (M + 1)
    push_cast at this
    nlinarith
  have h2 : ∑ i ∈ Finset.range M, (c * (1 / ((i : ℝ) + 2)) - K * (1 / (((i : ℝ) + 1) * ((i : ℝ) + 2)))) ≤
      ∑ i ∈ Finset.range M, (aF p (i + 1) : ℝ) / (((i : ℝ) + 1) * ((i : ℝ) + 2)) := by
    apply Finset.sum_le_sum
    intro i _
    have hi : (0 : ℝ) < ((i : ℝ) + 1) * ((i : ℝ) + 2) := by positivity
    have := h (i + 1)
    push_cast at this
    rw [← sub_nonneg]
    have e : (aF p (i + 1) : ℝ) / (((i : ℝ) + 1) * ((i : ℝ) + 2)) -
        (c * (1 / ((i : ℝ) + 2)) - K * (1 / (((i : ℝ) + 1) * ((i : ℝ) + 2)))) =
        ((aF p (i + 1) : ℝ) - (c * ((i : ℝ) + 1) - K)) / (((i : ℝ) + 1) * ((i : ℝ) + 2)) := by
      field_simp
    rw [e]
    exact div_nonneg (by linarith) hi.le
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum] at h2
  have h3 := log_le_sum M
  have h4 := sum_tel M
  have h5 : c * Real.log ((M : ℝ) + 2) ≤ c * (1 + ∑ i ∈ Finset.range M, (1 : ℝ) / ((i : ℝ) + 2)) :=
    mul_le_mul_of_nonneg_left h3 hc
  have h6 : K * ∑ i ∈ Finset.range M, (1 : ℝ) / (((i : ℝ) + 1) * ((i : ℝ) + 2)) ≤ K * 1 :=
    mul_le_mul_of_nonneg_left h4 hK
  nlinarith

theorem lF_ratio (c K : ℝ) (hc : 0 ≤ c) (hK : 0 ≤ K)
    (h : ∀ N : ℕ, c * N - K ≤ aF p N) (δ : ℝ) (hδ : 0 < δ) :
    ∀ᶠ N : ℕ in Filter.atTop, c - δ ≤ lF p N / Real.log N := by
  have hlog : Filter.Tendsto (fun N : ℕ => Real.log N) Filter.atTop Filter.atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [hlog.eventually_ge_atTop (2 * K / δ + 1), Filter.eventually_ge_atTop 2] with N hN hN2
  obtain ⟨M, rfl⟩ : ∃ M, N = M + 1 := ⟨N - 1, by omega⟩
  have hl := lF_lower p c K hc hK h M
  have hpos : 0 < Real.log ((M + 1 : ℕ) : ℝ) := by
    have : (1 : ℝ) < ((M + 1 : ℕ) : ℝ) := by
      have : 2 ≤ M + 1 := hN2
      exact_mod_cast this
    exact Real.log_pos this
  have hmono : Real.log ((M + 1 : ℕ) : ℝ) ≤ Real.log ((M : ℝ) + 2) := by
    apply Real.log_le_log (by positivity)
    push_cast; linarith
  have hK2 : 2 * K / δ < Real.log ((M + 1 : ℕ) : ℝ) := by linarith
  have hK3 : 2 * K < δ * Real.log ((M + 1 : ℕ) : ℝ) := by
    rw [div_lt_iff₀ hδ] at hK2; linarith
  rw [le_div_iff₀ hpos]
  nlinarith [mul_le_mul_of_nonneg_left hmono hc]

theorem aF_ratio (c K : ℝ) (h : ∀ N : ℕ, c * N - K ≤ aF p N) (δ : ℝ) (hδ : 0 < δ) :
    ∀ᶠ N : ℕ in Filter.atTop, c - δ ≤ (aF p N : ℝ) / N := by
  filter_upwards [(tendsto_natCast_atTop_atTop (R := ℝ)).eventually_gt_atTop (K / δ),
    Filter.eventually_gt_atTop 0] with N hN hN0
  have hpos : (0 : ℝ) < N := by exact_mod_cast hN0
  rw [le_div_iff₀ hpos]
  rw [div_lt_iff₀ hδ] at hN
  have := h N
  nlinarith

end Abel

end Collatz.L49

/-! ### Two-track systems: tracks, itineraries and word counts -/

namespace Collatz.L49

/-- Hypotheses on a pair of relabelings making a two-track partition of `ℕ+`
with the true cycle `{1, 2}` on the G-track. -/
structure Tracks (φF φG : ℕ → ℕ) : Prop where
  injF : Function.Injective φF
  injG : Function.Injective φG
  F0 : φF 0 = 0
  G0 : φG 0 = 0
  disj : ∀ n m, 1 ≤ n → 1 ≤ m → φF n ≠ φG m
  cover : ∀ x, 1 ≤ x → (∃ n, φF n = x) ∨ ∃ n, φG n = x
  G1 : φG 1 = 1

theorem collatzT_pos {n : ℕ} (h : 1 ≤ n) : 1 ≤ collatzT n := by
  unfold collatzT; split_ifs <;> omega

theorem iter_collatzT_pos {n : ℕ} (h : 1 ≤ n) (k : ℕ) : 1 ≤ collatzT^[k] n := by
  induction k with
  | zero => simpa using h
  | succ k ih => rw [Function.iterate_succ_apply']; exact collatzT_pos ih

variable {φF φG : ℕ → ℕ}

theorem Tracks.posF (h : Tracks φF φG) {n : ℕ} (hn : 1 ≤ n) : 1 ≤ φF n := by
  by_contra hc
  have : φF n = 0 := by omega
  rw [← h.F0] at this
  have := h.injF this
  omega

theorem Tracks.posG (h : Tracks φF φG) {n : ℕ} (hn : 1 ≤ n) : 1 ≤ φG n := by
  by_contra hc
  have : φG n = 0 := by omega
  rw [← h.G0] at this
  have := h.injG this
  omega

theorem Tracks.notF (h : Tracks φF φG) {n : ℕ} (hn : 1 ≤ n) : φG n ∉ Set.range φF := by
  rintro ⟨j, hj⟩
  have hj1 : 1 ≤ j := by
    by_contra hc
    have : j = 0 := by omega
    subst this
    have := h.posG hn
    rw [h.F0] at hj
    omega
  exact h.disj j n hj1 hn hj

theorem Tracks.T_F (h : Tracks φF φG) {n : ℕ} (_hn : 1 ≤ n) :
    twoTrackT φF φG (φF n) = φF (collatzT n) := by
  have hr : φF n ∈ Set.range φF := ⟨n, rfl⟩
  simp only [twoTrackT, hr, ite_true]
  rw [Function.leftInverse_invFun h.injF n]

theorem Tracks.T_G (h : Tracks φF φG) {n : ℕ} (hn : 1 ≤ n) :
    twoTrackT φF φG (φG n) = φG (collatzT n) := by
  simp only [twoTrackT, h.notF hn, ite_false]
  rw [Function.leftInverse_invFun h.injG n]

theorem Tracks.Pi_F (h : Tracks φF φG) (n : ℕ) :
    twoTrackPi φF φG (φF n) = n % 2 := by
  have hr : φF n ∈ Set.range φF := ⟨n, rfl⟩
  simp only [twoTrackPi, hr, ite_true]
  rw [Function.leftInverse_invFun h.injF n]

theorem Tracks.Pi_G (h : Tracks φF φG) {n : ℕ} (hn : 1 ≤ n) :
    twoTrackPi φF φG (φG n) = n % 2 := by
  simp only [twoTrackPi, h.notF hn, ite_false]
  rw [Function.leftInverse_invFun h.injG n]

theorem Tracks.T_pos (h : Tracks φF φG) {x : ℕ} (hx : 1 ≤ x) : 1 ≤ twoTrackT φF φG x := by
  rcases h.cover x hx with ⟨n, rfl⟩ | ⟨n, rfl⟩
  · have hn : 1 ≤ n := by
      by_contra hc
      have : n = 0 := by omega
      subst this; rw [h.F0] at hx; omega
    rw [h.T_F hn]; exact h.posF (collatzT_pos hn)
  · have hn : 1 ≤ n := by
      by_contra hc
      have : n = 0 := by omega
      subst this; rw [h.G0] at hx; omega
    rw [h.T_G hn]; exact h.posG (collatzT_pos hn)

/-- the system map on `ℕ+` -/
noncomputable def sysT (h : Tracks φF φG) (x : ℕ+) : ℕ+ :=
  ⟨twoTrackT φF φG x, h.T_pos x.pos⟩

/-- the system parity on `ℕ+` -/
noncomputable def sysPi (φF φG : ℕ → ℕ) (x : ℕ+) : Fin 2 := bit (twoTrackPi φF φG x)

theorem sysT_val (h : Tracks φF φG) (x : ℕ+) : ((sysT h x : ℕ+) : ℕ) = twoTrackT φF φG x := rfl

theorem sysT_iter_val (h : Tracks φF φG) (k : ℕ) (x : ℕ+) :
    (((sysT h)^[k] x : ℕ+) : ℕ) = (twoTrackT φF φG)^[k] x := by
  induction k with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', sysT_val, ih]

theorem iter_F (h : Tracks φF φG) {n : ℕ} (hn : 1 ≤ n) (k : ℕ) :
    (twoTrackT φF φG)^[k] (φF n) = φF (collatzT^[k] n) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih,
      h.T_F (iter_collatzT_pos hn k)]

theorem iter_G (h : Tracks φF φG) {n : ℕ} (hn : 1 ≤ n) (k : ℕ) :
    (twoTrackT φF φG)^[k] (φG n) = φG (collatzT^[k] n) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih,
      h.T_G (iter_collatzT_pos hn k)]

theorem itinerary_F (h : Tracks φF φG) {n : ℕ} (hn : 1 ≤ n) (k : ℕ) (x : ℕ+)
    (hx : (x : ℕ) = φF n) :
    L32.itinerary (sysT h) (sysPi φF φG) k x = word k n := by
  funext i
  simp only [L32.itinerary, word, sysPi]
  have : (((sysT h)^[i] x : ℕ+) : ℕ) = φF (collatzT^[i] n) := by
    rw [sysT_iter_val, hx, iter_F h hn]
  rw [this, h.Pi_F]
  simp [bit]

theorem itinerary_G (h : Tracks φF φG) {n : ℕ} (hn : 1 ≤ n) (k : ℕ) (x : ℕ+)
    (hx : (x : ℕ) = φG n) :
    L32.itinerary (sysT h) (sysPi φF φG) k x = word k n := by
  funext i
  simp only [L32.itinerary, word, sysPi]
  have : (((sysT h)^[i] x : ℕ+) : ℕ) = φG (collatzT^[i] n) := by
    rw [sysT_iter_val, hx, iter_G h hn]
  rw [this, h.Pi_G (iter_collatzT_pos hn i)]
  simp [bit]


theorem Tracks.idxF (h : Tracks φF φG) {n : ℕ} (hx : 1 ≤ φF n) : 1 ≤ n := by
  by_contra hc
  have : n = 0 := by omega
  subst this; rw [h.F0] at hx; omega

theorem Tracks.idxG (h : Tracks φF φG) {n : ℕ} (hx : 1 ≤ φG n) : 1 ≤ n := by
  by_contra hc
  have : n = 0 := by omega
  subst this; rw [h.G0] at hx; omega

/-- the index set of a track below `N` with word `w` -/
def AT (φ : ℕ → ℕ) (k : ℕ) (w : Fin k → Fin 2) (N : ℕ) : Set ℕ :=
  {n | 1 ≤ n ∧ φ n ≤ N ∧ word k n = w}

theorem AT_finite (hinj : Function.Injective φF) (k : ℕ) (w : Fin k → Fin 2) (N : ℕ) :
    (AT φF k w N).Finite := by
  apply Set.Finite.subset ((Set.finite_Iic N).preimage hinj.injOn)
  intro n hn
  exact hn.2.1

theorem countWord_split (h : Tracks φF φG) (k : ℕ) (w : Fin k → Fin 2) (N : ℕ) :
    L32.countWord (sysT h) (fun x : ℕ+ => (x : ℕ)) (sysPi φF φG) k w N =
      (AT φF k w N).ncard + (AT φG k w N).ncard := by
  unfold L32.countWord
  rw [← Set.ncard_image_of_injective _ PNat.coe_injective]
  have himg : PNat.val '' {x : ℕ+ | (x : ℕ) ≤ N ∧ L32.itinerary (sysT h) (sysPi φF φG) k x = w} =
      φF '' AT φF k w N ∪ φG '' AT φG k w N := by
    ext y
    constructor
    · rintro ⟨x, ⟨hxN, hxw⟩, rfl⟩
      rcases h.cover x x.pos with ⟨n, hn⟩ | ⟨n, hn⟩
      · have hn1 : 1 ≤ n := h.idxF (by rw [hn]; exact x.pos)
        left
        refine ⟨n, ⟨hn1, by rw [hn]; exact hxN, ?_⟩, hn⟩
        rw [← itinerary_F h hn1 k x hn.symm]; exact hxw
      · have hn1 : 1 ≤ n := h.idxG (by rw [hn]; exact x.pos)
        right
        refine ⟨n, ⟨hn1, by rw [hn]; exact hxN, ?_⟩, hn⟩
        rw [← itinerary_G h hn1 k x hn.symm]; exact hxw
    · rintro (⟨n, ⟨hn1, hnN, hnw⟩, rfl⟩ | ⟨n, ⟨hn1, hnN, hnw⟩, rfl⟩)
      · refine ⟨(⟨φF n, h.posF hn1⟩ : ℕ+), ⟨hnN, ?_⟩, rfl⟩
        have := itinerary_F h hn1 k (⟨φF n, h.posF hn1⟩ : ℕ+) rfl
        rw [this]; exact hnw
      · refine ⟨(⟨φG n, h.posG hn1⟩ : ℕ+), ⟨hnN, ?_⟩, rfl⟩
        have := itinerary_G h hn1 k (⟨φG n, h.posG hn1⟩ : ℕ+) rfl
        rw [this]; exact hnw
  have hdisj : Disjoint (φF '' AT φF k w N) (φG '' AT φG k w N) := by
    rw [Set.disjoint_left]
    rintro y ⟨n, ⟨hn1, _⟩, rfl⟩ ⟨m, ⟨hm1, _⟩, hm⟩
    exact h.disj n m hn1 hm1 hm.symm
  rw [himg, Set.ncard_union_eq hdisj ((AT_finite h.injF k w N).image _)
    ((AT_finite h.injG k w N).image _), Set.ncard_image_of_injective _ h.injF,
    Set.ncard_image_of_injective _ h.injG]

theorem AT_eq_cnt {φ : ℕ → ℕ} (k : ℕ) (w : Fin k → Fin 2) (N L : ℕ)
    (hB : ∀ n, 1 ≤ n → (φ n ≤ N ↔ n ≤ L)) : (AT φ k w N).ncard = cnt k w L := by
  have : AT φ k w N = ↑((Finset.Icc 1 L).filter (fun n => word k n = w)) := by
    ext n
    simp only [AT, Set.mem_ofPred_eq, Finset.coe_filter, Finset.mem_Icc]
    constructor
    · rintro ⟨h1, h2, h3⟩; exact ⟨⟨h1, (hB n h1).1 h2⟩, h3⟩
    · rintro ⟨⟨h1, h2⟩, h3⟩; exact ⟨h1, (hB n h1).2 h2, h3⟩
  rw [this, Set.ncard_coe_finset]; rfl

theorem exists_L {φ : ℕ → ℕ} (hmono : StrictMono φ) (h0 : φ 0 = 0) (N : ℕ) :
    ∃ L, L ≤ N ∧ ∀ n, 1 ≤ n → (φ n ≤ N ↔ n ≤ L) := by
  refine ⟨Nat.findGreatest (fun n => φ n ≤ N) N, Nat.findGreatest_le N, fun n hn => ?_⟩
  constructor
  · intro h
    exact Nat.le_findGreatest (P := fun n => φ n ≤ N) (le_trans (hmono.id_le n) h) h
  · intro h
    have hspec : φ (Nat.findGreatest (fun n => φ n ≤ N) N) ≤ N :=
      Nat.findGreatest_spec (P := fun n => φ n ≤ N) (Nat.zero_le N) (by simp [h0])
    exact le_trans (hmono.monotone h) hspec


theorem sizes_add (h : Tracks φF φG) (N LF LG : ℕ)
    (hF : ∀ n, 1 ≤ n → (φF n ≤ N ↔ n ≤ LF)) (hG : ∀ n, 1 ≤ n → (φG n ≤ N ↔ n ≤ LG)) :
    LF + LG = N := by
  have hset : (Set.Icc 1 N : Set ℕ) = φF '' (Set.Icc 1 LF) ∪ φG '' (Set.Icc 1 LG) := by
    ext y
    simp only [Set.mem_Icc, Set.mem_union, Set.mem_image]
    constructor
    · rintro ⟨hy1, hyN⟩
      rcases h.cover y hy1 with ⟨n, rfl⟩ | ⟨n, rfl⟩
      · have hn1 := h.idxF hy1
        exact Or.inl ⟨n, ⟨hn1, (hF n hn1).1 hyN⟩, rfl⟩
      · have hn1 := h.idxG hy1
        exact Or.inr ⟨n, ⟨hn1, (hG n hn1).1 hyN⟩, rfl⟩
    · rintro (⟨n, ⟨hn1, hn2⟩, rfl⟩ | ⟨n, ⟨hn1, hn2⟩, rfl⟩)
      · exact ⟨h.posF hn1, (hF n hn1).2 hn2⟩
      · exact ⟨h.posG hn1, (hG n hn1).2 hn2⟩
  have hdisj : Disjoint (φF '' (Set.Icc 1 LF)) (φG '' (Set.Icc 1 LG)) := by
    rw [Set.disjoint_left]
    rintro y ⟨n, ⟨hn1, _⟩, rfl⟩ ⟨m, ⟨hm1, _⟩, hm⟩
    exact h.disj n m hn1 hm1 hm.symm
  have := congrArg Set.ncard hset
  rw [Set.ncard_union_eq hdisj ((Set.finite_Icc 1 LF).image _) ((Set.finite_Icc 1 LG).image _),
    Set.ncard_image_of_injective _ h.injF, Set.ncard_image_of_injective _ h.injG] at this
  simpa using this.symm

theorem count_mono (h : Tracks φF φG) (hF : StrictMono φF) (hG : StrictMono φG)
    (k : ℕ) (w : Fin k → Fin 2) (N : ℕ) :
    |(L32.countWord (sysT h) (fun x : ℕ+ => (x : ℕ)) (sysPi φF φG) k w N : ℝ) -
      N * (2⁻¹ : ℝ) ^ k| ≤ 2 := by
  obtain ⟨LF, -, hLF⟩ := exists_L hF h.F0 N
  obtain ⟨LG, -, hLG⟩ := exists_L hG h.G0 N
  have hN := sizes_add h N LF LG hLF hLG
  rw [countWord_split h, AT_eq_cnt k w N LF hLF, AT_eq_cnt k w N LG hLG]
  have h1 := cnt_real k w LF
  have h2 := cnt_real k w LG
  have : (N : ℝ) = LF + LG := by exact_mod_cast hN.symm
  rw [abs_le]
  push_cast
  rw [this]
  constructor <;> nlinarith [h1.1, h1.2, h2.1, h2.2]


theorem count_sandwich (h : Tracks fMap5 φG)
    (hdisp : ∀ n, 1 ≤ n → 5 * n ≤ 4 * φG n + 8 ∧ 4 * φG n ≤ 5 * n + 8)
    (k : ℕ) (w : Fin k → Fin 2) (N : ℕ) :
    |(L32.countWord (sysT h) (fun x : ℕ+ => (x : ℕ)) (sysPi fMap5 φG) k w N : ℝ) -
      N * (2⁻¹ : ℝ) ^ k| ≤ 8 := by
  have hFN : ∀ n, 1 ≤ n → (fMap5 n ≤ N ↔ n ≤ N / 5) := by
    intro n _; unfold fMap5; omega
  rw [countWord_split h, AT_eq_cnt k w N (N / 5) hFN]
  set Lm : ℕ := (4 * N - 8) / 5 with hLm
  set Lp : ℕ := (4 * N + 8) / 5 with hLp
  have hlow : cnt k w Lm ≤ (AT φG k w N).ncard := by
    have hsub : (↑((Finset.Icc 1 Lm).filter (fun n => word k n = w)) : Set ℕ) ⊆ AT φG k w N := by
      intro n hn
      simp only [Finset.coe_filter, Finset.mem_Icc, Set.mem_ofPred_eq] at hn
      obtain ⟨⟨h1, h2⟩, h3⟩ := hn
      have := (hdisp n h1).2
      refine ⟨h1, ?_, h3⟩
      omega
    have := Set.ncard_le_ncard hsub (AT_finite h.injG k w N)
    rwa [Set.ncard_coe_finset] at this
  have hup : (AT φG k w N).ncard ≤ cnt k w Lp := by
    have hsub : AT φG k w N ⊆ (↑((Finset.Icc 1 Lp).filter (fun n => word k n = w)) : Set ℕ) := by
      intro n hn
      obtain ⟨h1, h2, h3⟩ := hn
      have := (hdisp n h1).1
      simp only [Finset.coe_filter, Finset.mem_Icc, Set.mem_ofPred_eq]
      refine ⟨⟨h1, ?_⟩, h3⟩
      omega
    have := Set.ncard_le_ncard hsub (Finset.finite_toSet _)
    rwa [Set.ncard_coe_finset] at this
  have hLm5 : 5 * Lm ≤ 4 * N ∧ 4 * N ≤ 5 * Lm + 12 := by omega
  have hLp5 : 5 * Lp ≤ 4 * N + 8 ∧ 4 * N + 8 ≤ 5 * Lp + 4 := by omega
  have hA5 : 5 * (N / 5) ≤ N ∧ N ≤ 5 * (N / 5) + 4 := by omega
  have c1 := cnt_real k w (N / 5)
  have c2 := cnt_real k w Lm
  have c3 := cnt_real k w Lp
  have hlowR : (cnt k w Lm : ℝ) ≤ ((AT φG k w N).ncard : ℝ) := by exact_mod_cast hlow
  have hupR : ((AT φG k w N).ncard : ℝ) ≤ (cnt k w Lp : ℝ) := by exact_mod_cast hup
  have hx0 : (0 : ℝ) ≤ (2⁻¹ : ℝ) ^ k := by positivity
  have hx1 : (2⁻¹ : ℝ) ^ k ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  set x : ℝ := (2⁻¹ : ℝ) ^ k with hx
  have hLm5R : 5 * (Lm : ℝ) ≤ 4 * N ∧ 4 * (N : ℝ) ≤ 5 * Lm + 12 := by
    constructor <;> exact_mod_cast (by omega : _)
  have hLp5R : 5 * (Lp : ℝ) ≤ 4 * N + 8 ∧ 4 * (N : ℝ) + 8 ≤ 5 * Lp + 4 := by
    constructor <;> exact_mod_cast (by omega : _)
  have hA5R : 5 * ((N / 5 : ℕ) : ℝ) ≤ N ∧ (N : ℝ) ≤ 5 * ((N / 5 : ℕ) : ℝ) + 4 := by
    constructor <;> exact_mod_cast (by omega : _)
  have e1 : ((N / 5 : ℕ) : ℝ) * x ≤ (N / 5 : ℝ) * x := by
    apply mul_le_mul_of_nonneg_right _ hx0; linarith [hA5R.1]
  have e2 : (N / 5 : ℝ) * x - 4 / 5 * x ≤ ((N / 5 : ℕ) : ℝ) * x := by
    nlinarith [hA5R.2]
  have e3 : (Lp : ℝ) * x ≤ ((4 * N + 8) / 5 : ℝ) * x := by
    apply mul_le_mul_of_nonneg_right _ hx0; linarith [hLp5R.1]
  have e4 : ((4 * N - 12) / 5 : ℝ) * x ≤ (Lm : ℝ) * x := by
    apply mul_le_mul_of_nonneg_right _ hx0; linarith [hLm5R.2]
  rw [abs_le]
  push_cast
  constructor <;> nlinarith [c1.1, c1.2, c2.1, c3.2, hx0, hx1]

end Collatz.L49

/-! ### Density bridges from `ℕ+` to `ℕ` and liminf lemmas -/

namespace Collatz.L49

open Filter
open scoped Classical

theorem aF_eq_ncard (C : Set ℕ) (N : ℕ) : aF (· ∈ C) N = (C ∩ Set.Icc 1 N).ncard := by
  have : C ∩ Set.Icc 1 N = ↑((Finset.Icc 1 N).filter (· ∈ C)) := by
    ext y; simp only [Set.mem_inter_iff, Finset.coe_filter, Finset.mem_Icc, Set.mem_Icc, Set.mem_ofPred_eq]; tauto
  rw [this, Set.ncard_coe_finset]; rfl

theorem lF_eq_finsum (C : Set ℕ) (N : ℕ) :
    lF (· ∈ C) N = ∑ᶠ y ∈ C ∩ Set.Icc 1 N, 1 / (y : ℝ) := by
  have : C ∩ Set.Icc 1 N = ↑((Finset.Icc 1 N).filter (· ∈ C)) := by
    ext y; simp only [Set.mem_inter_iff, Finset.coe_filter, Finset.mem_Icc, Set.mem_Icc, Set.mem_ofPred_eq]; tauto
  rw [this, finsum_mem_coe_finset]; rfl

theorem aF_mono {C D : Set ℕ} (h : C ⊆ D) (N : ℕ) : aF (· ∈ C) N ≤ aF (· ∈ D) N := by
  unfold aF
  apply Finset.card_le_card
  intro y; simp only [Finset.mem_filter]; exact fun ⟨a, b⟩ => ⟨a, h b⟩

theorem lF_mono {C D : Set ℕ} (h : C ⊆ D) (N : ℕ) : lF (· ∈ C) N ≤ lF (· ∈ D) N := by
  unfold lF
  apply Finset.sum_le_sum_of_subset_of_nonneg
  · intro y; simp only [Finset.mem_filter]; exact fun ⟨a, b⟩ => ⟨a, h b⟩
  · intros; positivity

theorem bridge_inter (Y : Set ℕ+) (N : ℕ) :
    PNat.val '' (Y ∩ {x | (x : ℕ) ≤ N}) = (PNat.val '' Y) ∩ Set.Icc 1 N := by
  ext y
  constructor
  · rintro ⟨x, ⟨hx, hxN⟩, rfl⟩
    exact ⟨⟨x, hx, rfl⟩, x.pos, hxN⟩
  · rintro ⟨⟨x, hx, rfl⟩, h1, h2⟩
    exact ⟨x, ⟨hx, h2⟩, rfl⟩

theorem bridge_ncard (Y : Set ℕ+) (N : ℕ) :
    (Y ∩ {x : ℕ+ | (fun x : ℕ+ => (x : ℕ)) x ≤ N}).ncard =
      ((PNat.val '' Y) ∩ Set.Icc 1 N).ncard := by
  rw [← bridge_inter, Set.ncard_image_of_injective _ PNat.coe_injective]

theorem bridge_sum (Y : Set ℕ+) (N : ℕ) :
    ∑ᶠ x ∈ Y ∩ {x : ℕ+ | (fun x : ℕ+ => (x : ℕ)) x ≤ N}, 1 / (((fun x : ℕ+ => (x : ℕ)) x : ℕ) : ℝ) =
      ∑ᶠ y ∈ (PNat.val '' Y) ∩ Set.Icc 1 N, 1 / (y : ℝ) := by
  rw [← bridge_inter, finsum_mem_image (PNat.coe_injective.injOn)]

/-- real-valued density bounds from a counting bound on a subset of the image. -/
theorem density_real (Y : Set ℕ+) (C : Set ℕ) (hC : C ⊆ PNat.val '' Y) (c K : ℝ) (hc : 0 ≤ c)
    (hK : 0 ≤ K) (h : ∀ N : ℕ, c * N - K ≤ ((C ∩ Set.Icc 1 N).ncard : ℝ)) (δ : ℝ) (hδ : 0 < δ) :
    (∀ᶠ N : ℕ in atTop, c - δ ≤
      (((Y ∩ {x : ℕ+ | (fun x : ℕ+ => (x : ℕ)) x ≤ N}).ncard : ℕ) : ℝ) / N) ∧
    (∀ᶠ N : ℕ in atTop, c - δ ≤
      (∑ᶠ x ∈ Y ∩ {x : ℕ+ | (fun x : ℕ+ => (x : ℕ)) x ≤ N},
        1 / (((fun x : ℕ+ => (x : ℕ)) x : ℕ) : ℝ)) / Real.log N) := by
  have hA : ∀ N : ℕ, c * N - K ≤ (aF (· ∈ C) N : ℝ) := by
    intro N; rw [aF_eq_ncard]; exact h N
  have hA' : ∀ N : ℕ, c * N - K ≤ (aF (· ∈ PNat.val '' Y) N : ℝ) := by
    intro N
    have := aF_mono hC N
    have h2 : (aF (· ∈ C) N : ℝ) ≤ aF (· ∈ PNat.val '' Y) N := by exact_mod_cast this
    linarith [hA N]
  constructor
  · filter_upwards [aF_ratio (· ∈ PNat.val '' Y) c K hA' δ hδ] with N hN
    rw [bridge_ncard, ← aF_eq_ncard]; exact hN
  · filter_upwards [lF_ratio (· ∈ PNat.val '' Y) c K hc hK hA' δ hδ] with N hN
    rw [bridge_sum, ← lF_eq_finsum]; exact hN

theorem le_liminf_ofReal (u : ℕ → ENNReal) (v : ℕ → ℝ) (c : ℝ)
    (huv : ∀ᶠ N : ℕ in atTop, u N = ENNReal.ofReal (v N))
    (h : ∀ δ : ℝ, 0 < δ → ∀ᶠ N : ℕ in atTop, c - δ ≤ v N) :
    ENNReal.ofReal c ≤ liminf u atTop := by
  apply ENNReal.le_of_forall_pos_le_add
  intro ε hε _
  have hεr : (0 : ℝ) < ε := by exact_mod_cast hε
  have h1 : ENNReal.ofReal (c - ε) ≤ liminf u atTop := by
    apply Filter.le_liminf_of_le (by isBoundedDefault)
    filter_upwards [huv, h ε hεr] with N h1 h2
    rw [h1]; exact ENNReal.ofReal_le_ofReal h2
  calc ENNReal.ofReal c = ENNReal.ofReal ((c - ε) + ε) := by ring_nf
    _ ≤ ENNReal.ofReal (c - ε) + ENNReal.ofReal ε := ENNReal.ofReal_add_le
    _ ≤ liminf u atTop + ε := by
      gcongr
      · simp

theorem not_tendsto_of_lower (v : ℕ → ℝ) (c : ℝ) (hc : 0 < c)
    (h : ∀ δ : ℝ, 0 < δ → ∀ᶠ N : ℕ in atTop, c - δ ≤ v N) :
    ¬ Tendsto v atTop (nhds 0) := by
  intro ht
  have h1 := h (c / 2) (by linarith)
  have h2 : ∀ᶠ N : ℕ in atTop, v N < c / 2 :=
    ht.eventually (gt_mem_nhds (by linarith))
  obtain ⟨N, hN1, hN2⟩ := (h1.and h2).exists
  linarith

end Collatz.L49

/-! ### The parity system built from a two-track pair; bad-set density -/

namespace Collatz.L49

variable {φF φG : ℕ → ℕ}

theorem count_pnat (N : ℕ) : L32.count (fun x : ℕ+ => (x : ℕ)) N = N := by
  unfold L32.count
  have : PNat.val '' {x : ℕ+ | (x : ℕ) ≤ N} = Set.Icc 1 N := by
    ext y
    constructor
    · rintro ⟨x, hx, rfl⟩; exact ⟨x.pos, hx⟩
    · rintro ⟨h1, h2⟩; exact ⟨⟨y, h1⟩, h2, rfl⟩
  rw [← Set.ncard_image_of_injective _ PNat.coe_injective, this]
  simp

theorem track_cases (h : Tracks φF φG) (x : ℕ+) :
    (∃ n, 1 ≤ n ∧ (x : ℕ) = φF n) ∨ ∃ n, 1 ≤ n ∧ (x : ℕ) = φG n := by
  rcases h.cover x x.pos with ⟨n, hn⟩ | ⟨n, hn⟩
  · exact Or.inl ⟨n, h.idxF (by rw [hn]; exact x.pos), hn.symm⟩
  · exact Or.inr ⟨n, h.idxG (by rw [hn]; exact x.pos), hn.symm⟩

theorem sysPi_val (x : ℕ+) : ((sysPi φF φG x : Fin 2) : ℕ) = twoTrackPi φF φG x := by
  unfold sysPi bit twoTrackPi
  simp only
  split_ifs <;> exact Nat.mod_mod _ _

/-- the parity system on `ℕ+` built from a two-track pair. -/
noncomputable def mkSys (h : Tracks φF φG) (C1 C2 : ℝ) (hC1 : 1 ≤ C1) (hC2 : 1 ≤ C2)
    (hFe : ∀ n : ℕ, 1 ≤ n → n % 2 = 0 → |(φF (collatzT n) : ℝ) - φF n / 2| ≤ C1)
    (hFo : ∀ n : ℕ, 1 ≤ n → n % 2 = 1 → |(φF (collatzT n) : ℝ) - 3 * φF n / 2| ≤ C1)
    (hGe : ∀ n : ℕ, 1 ≤ n → n % 2 = 0 → |(φG (collatzT n) : ℝ) - φG n / 2| ≤ C1)
    (hGo : ∀ n : ℕ, 1 ≤ n → n % 2 = 1 → |(φG (collatzT n) : ℝ) - 3 * φG n / 2| ≤ C1)
    (hcount : ∀ k : ℕ, ∀ w : Fin k → Fin 2, ∀ N : ℕ,
      |(L32.countWord (sysT h) (fun x : ℕ+ => (x : ℕ)) (sysPi φF φG) k w N : ℝ) -
        N * (2⁻¹ : ℝ) ^ k| ≤ C2) : L32.ParitySystem ℕ+ where
  T := sysT h
  s := fun x => (x : ℕ)
  pi := sysPi φF φG
  C0 := 1
  C1 := C1
  C2 := C2
  countable := inferInstance
  infinite := inferInstance
  s_pos := fun x => x.pos
  C0_ge := le_refl _
  C1_ge := hC1
  C2_ge := hC2
  ax1 := by
    intro N hN
    rw [count_pnat]
    simp only [sub_self, abs_zero, one_mul]
    exact Real.sqrt_nonneg _
  ax2_even := by
    intro x hx
    have hx' : twoTrackPi φF φG x = 0 := by
      rw [← sysPi_val]; exact congrArg Fin.val hx
    rcases track_cases h x with ⟨n, hn, hxn⟩ | ⟨n, hn, hxn⟩
    · have hp : n % 2 = 0 := by rw [hxn, h.Pi_F] at hx'; exact hx'
      have hT : ((sysT h x : ℕ+) : ℕ) = φF (collatzT n) := by rw [sysT_val, hxn, h.T_F hn]
      show |(((sysT h x : ℕ+) : ℕ) : ℝ) - ((x : ℕ) : ℝ) / 2| ≤ C1
      rw [hT, hxn]; exact hFe n hn hp
    · have hp : n % 2 = 0 := by rw [hxn, h.Pi_G hn] at hx'; exact hx'
      have hT : ((sysT h x : ℕ+) : ℕ) = φG (collatzT n) := by rw [sysT_val, hxn, h.T_G hn]
      show |(((sysT h x : ℕ+) : ℕ) : ℝ) - ((x : ℕ) : ℝ) / 2| ≤ C1
      rw [hT, hxn]; exact hGe n hn hp
  ax2_odd := by
    intro x hx
    have hx' : twoTrackPi φF φG x = 1 := by
      rw [← sysPi_val]; exact congrArg Fin.val hx
    rcases track_cases h x with ⟨n, hn, hxn⟩ | ⟨n, hn, hxn⟩
    · have hp : n % 2 = 1 := by rw [hxn, h.Pi_F] at hx'; exact hx'
      have hT : ((sysT h x : ℕ+) : ℕ) = φF (collatzT n) := by rw [sysT_val, hxn, h.T_F hn]
      show |(((sysT h x : ℕ+) : ℕ) : ℝ) - 3 * ((x : ℕ) : ℝ) / 2| ≤ C1
      rw [hT, hxn]; exact hFo n hn hp
    · have hp : n % 2 = 1 := by rw [hxn, h.Pi_G hn] at hx'; exact hx'
      have hT : ((sysT h x : ℕ+) : ℕ) = φG (collatzT n) := by rw [sysT_val, hxn, h.T_G hn]
      show |(((sysT h x : ℕ+) : ℕ) : ℝ) - 3 * ((x : ℕ) : ℝ) / 2| ≤ C1
      rw [hT, hxn]; exact hGo n hn hp
  ax3 := by
    intro N hN k hk _ w
    have h1 := hcount k w N
    have h2 : (1 : ℝ) ≤ Real.sqrt N := by
      rw [Real.one_le_sqrt]; exact_mod_cast (by omega : 1 ≤ N)
    nlinarith


theorem derivedStatistics {X : Type} (S : L32.ParitySystem X) : DerivedStatistics S := by
  obtain ⟨h1, h2, h3⟩ := L32.claim X S
  refine ⟨h1, h2, h3, ?_⟩
  have h4 := (L32.count_ratio_tendsto S).sub h2
  rw [sub_self] at h4
  refine h4.congr (fun N => ?_)
  have := L32.ratio_add_compl S {x | L32.sigma S x < ⊤} N
  have e : {x | L32.sigma S x = ⊤} = {x | L32.sigma S x < ⊤}ᶜ := by
    ext x; simp [lt_top_iff_ne_top]
  rw [e]
  show _ = L32.ratio S _ N
  unfold L32.ratio at this ⊢
  linarith

theorem IsTrackSystem.eqs (h : Tracks φF φG) {S : L32.ParitySystem ℕ+}
    (hS : IsTrackSystem φF φG S) :
    S.s = (fun x : ℕ+ => (x : ℕ)) ∧ S.T = sysT h ∧ S.pi = sysPi φF φG := by
  obtain ⟨hs, hT, hp⟩ := hS
  refine ⟨hs, funext fun x => PNat.eq (by rw [hT x, sysT_val]), funext fun x => Fin.ext ?_⟩
  rw [hp x, sysPi_val]

theorem uniform_of (h : Tracks φF φG) {S : L32.ParitySystem ℕ+}
    (hS : IsTrackSystem φF φG S) (c : ℝ)
    (hc : ∀ k : ℕ, ∀ w : Fin k → Fin 2, ∀ N : ℕ,
      |(L32.countWord (sysT h) (fun x : ℕ+ => (x : ℕ)) (sysPi φF φG) k w N : ℝ) -
        N * (2⁻¹ : ℝ) ^ k| ≤ c) : UniformDiscrepancy S c := by
  obtain ⟨hs, hT, hp⟩ := IsTrackSystem.eqs h hS
  intro N _ k _ w
  rw [hs, hT, hp]
  exact hc k w N

/-- the lower density bounds of the bad set, in real eventual form -/
def LowerBd (S : L32.ParitySystem ℕ+) (c : ℝ) : Prop :=
  (∀ δ : ℝ, 0 < δ → ∀ᶠ N : ℕ in Filter.atTop,
    c - δ ≤ ((badSet S ∩ {x | S.s x ≤ N}).ncard : ℝ) / N) ∧
  (∀ δ : ℝ, 0 < δ → ∀ᶠ N : ℕ in Filter.atTop,
    c - δ ≤ (∑ᶠ x ∈ badSet S ∩ {x | S.s x ≤ N}, 1 / (S.s x : ℝ)) / Real.log N)

theorem LowerBd.nat {S : L32.ParitySystem ℕ+} {c : ℝ} (h : LowerBd S c) :
    ENNReal.ofReal c ≤ lowerDensity S.s (badSet S) := by
  apply le_liminf_ofReal _ (fun N => ((badSet S ∩ {x | S.s x ≤ N}).ncard : ℝ) / N) c _ h.1
  filter_upwards [Filter.eventually_gt_atTop 0] with N hN
  have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
  rw [ENNReal.ofReal_div_of_pos hNpos]
  simp

theorem LowerBd.log {S : L32.ParitySystem ℕ+} {c : ℝ} (h : LowerBd S c) :
    ENNReal.ofReal c ≤ lowerLogDensity S.s (badSet S) := by
  apply le_liminf_ofReal _ (fun N => (∑ᶠ x ∈ badSet S ∩ {x | S.s x ≤ N}, 1 / (S.s x : ℝ)) /
    Real.log N) c _ h.2
  filter_upwards [Filter.eventually_gt_atTop 1] with N hN
  have hNpos : (0 : ℝ) < Real.log N := Real.log_pos (by exact_mod_cast hN)
  rw [ENNReal.ofReal_div_of_pos hNpos]

theorem LowerBd.not_nat_null {S : L32.ParitySystem ℕ+} {c : ℝ} (hc : 0 < c) (h : LowerBd S c) :
    ¬ L32.HasNaturalDensity S.s (badSet S) 0 :=
  not_tendsto_of_lower _ c hc h.1

theorem LowerBd.not_log_null {S : L32.ParitySystem ℕ+} {c : ℝ} (hc : 0 < c) (h : LowerBd S c) :
    ¬ HasLogDensity S.s (badSet S) 0 :=
  not_tendsto_of_lower _ c hc h.2

theorem bad_mem (h : Tracks φF φG) {S : L32.ParitySystem ℕ+} (hS : IsTrackSystem φF φG S)
    {n : ℕ} (hn : 1 ≤ n) (x : ℕ+) (hx : (x : ℕ) = φF n) : x ∈ badSet S := by
  obtain ⟨hs, hT, hp⟩ := IsTrackSystem.eqs h hS
  intro k
  rw [hs, hT]
  show (((sysT h)^[k] x : ℕ+) : ℕ) ≠ 1
  rw [sysT_iter_val, hx, iter_F h hn]
  intro h1
  have hk := iter_collatzT_pos hn k
  have := h.disj _ 1 hk le_rfl
  rw [h.G1] at this
  exact this h1

theorem lowerBd_of (h : Tracks φF φG) {S : L32.ParitySystem ℕ+} (hS : IsTrackSystem φF φG S)
    (c K : ℝ) (hc : 0 ≤ c) (hK : 0 ≤ K)
    (hcnt : ∀ N : ℕ, c * N - K ≤ (({n : ℕ | 1 ≤ n ∧ φF n ≤ N}).ncard : ℝ)) : LowerBd S c := by
  obtain ⟨hs, hT, hp⟩ := IsTrackSystem.eqs h hS
  have key := fun δ hδ => density_real (badSet S) {y | ∃ n, 1 ≤ n ∧ φF n = y} (by
      rintro y ⟨n, hn, rfl⟩
      exact ⟨⟨φF n, h.posF hn⟩, bad_mem h hS hn _ rfl, rfl⟩) c K hc hK (by
      intro N
      have : ({y | ∃ n, 1 ≤ n ∧ φF n = y} ∩ Set.Icc 1 N) = φF '' {n : ℕ | 1 ≤ n ∧ φF n ≤ N} := by
        ext y
        constructor
        · rintro ⟨⟨n, hn, rfl⟩, h1, h2⟩; exact ⟨n, ⟨hn, h2⟩, rfl⟩
        · rintro ⟨n, ⟨hn, h2⟩, rfl⟩; exact ⟨⟨n, hn, rfl⟩, h.posF hn, h2⟩
      rw [this, Set.ncard_image_of_injective _ h.injF]
      exact hcnt N) δ hδ
  refine ⟨fun δ hδ => ?_, fun δ hδ => ?_⟩
  · rw [hs]; exact (key δ hδ).1
  · rw [hs]; exact (key δ hδ).2

end Collatz.L49

/-! ### The members `S_W` (relabeling `g`) and displacement-to-Ax2 -/

namespace Collatz.L49

variable {φF φG : ℕ → ℕ}

theorem ax2_even_of_disp (φ : ℕ → ℕ) (lam D : ℝ)
    (hd : ∀ n : ℕ, 1 ≤ n → |(φ n : ℝ) - lam * n| ≤ D) (n : ℕ) (hn : 1 ≤ n) (he : n % 2 = 0) :
    |(φ (collatzT n) : ℝ) - φ n / 2| ≤ 3 * D / 2 := by
  obtain ⟨a, rfl⟩ : ∃ a, n = 2 * a := ⟨n / 2, by omega⟩
  rw [collatzT_even]
  have h1 := hd a (by omega)
  have h2 := hd (2 * a) hn
  push_cast at h2
  rw [abs_le] at *
  constructor <;> nlinarith [h1.1, h1.2, h2.1, h2.2]

theorem ax2_odd_of_disp (φ : ℕ → ℕ) (lam D : ℝ) (hlam : 0 ≤ lam)
    (hd : ∀ n : ℕ, 1 ≤ n → |(φ n : ℝ) - lam * n| ≤ D) (n : ℕ) (hn : 1 ≤ n) (ho : n % 2 = 1) :
    |(φ (collatzT n) : ℝ) - 3 * φ n / 2| ≤ 5 * D / 2 + lam / 2 := by
  obtain ⟨a, rfl⟩ : ∃ a, n = 2 * a + 1 := ⟨n / 2, by omega⟩
  rw [collatzT_odd]
  have h1 := hd (3 * a + 2) (by omega)
  have h2 := hd (2 * a + 1) hn
  push_cast at h1 h2
  rw [abs_le] at *
  constructor <;> nlinarith [h1.1, h1.2, h2.1, h2.2]

/-! ### the G-track relabeling `g` -/

theorem gMap_strictMono : StrictMono gMap := by
  intro a b hab; unfold gMap; omega

theorem tracks_g : Tracks fMap5 gMap where
  injF := by intro a b h; unfold fMap5 at h; omega
  injG := gMap_strictMono.injective
  F0 := by unfold fMap5; omega
  G0 := by unfold gMap; omega
  disj := by intro n m hn hm; unfold fMap5 gMap; omega
  cover := by
    intro x hx
    by_cases h5 : x % 5 = 0
    · left; exact ⟨x / 5, by unfold fMap5; omega⟩
    · right; exact ⟨x - x / 5, by unfold gMap; omega⟩
  G1 := by unfold gMap; omega

theorem disp_g (n : ℕ) (hn : 1 ≤ n) : |(gMap n : ℝ) - 5 / 4 * n| ≤ 1 := by
  have h1 : 4 * gMap n ≤ 5 * n := by unfold gMap; omega
  have h2 : 5 * n ≤ 4 * gMap n + 4 := by unfold gMap; omega
  have h1' : 4 * (gMap n : ℝ) ≤ 5 * n := by exact_mod_cast h1
  have h2' : 5 * (n : ℝ) ≤ 4 * gMap n + 4 := by exact_mod_cast h2
  rw [abs_le]; constructor <;> linarith

theorem disp_f5 (n : ℕ) (_hn : 1 ≤ n) : |(fMap5 n : ℝ) - 5 * n| ≤ 0 := by
  unfold fMap5; push_cast; simp


theorem f5_set (N : ℕ) : {n : ℕ | 1 ≤ n ∧ fMap5 n ≤ N} = Set.Icc 1 (N / 5) := by
  ext n; simp only [Set.mem_ofPred_eq, Set.mem_Icc, fMap5]; omega

theorem f5_ncard (N : ℕ) : ({n : ℕ | 1 ≤ n ∧ fMap5 n ≤ N}).ncard = N / 5 := by
  rw [f5_set]; simp

theorem bad_count_ge (h : Tracks φF φG) {S : L32.ParitySystem ℕ+} (hS : IsTrackSystem φF φG S)
    (N : ℕ) : ({n : ℕ | 1 ≤ n ∧ φF n ≤ N}).ncard ≤
      (badSet S ∩ {x | S.s x ≤ N}).ncard := by
  obtain ⟨hs, hT, hp⟩ := IsTrackSystem.eqs h hS
  have hsub : φF '' {n : ℕ | 1 ≤ n ∧ φF n ≤ N} ⊆ PNat.val '' (badSet S ∩ {x | S.s x ≤ N}) := by
    rintro y ⟨n, ⟨hn, hnN⟩, rfl⟩
    exact ⟨⟨φF n, h.posF hn⟩, ⟨bad_mem h hS hn _ rfl, by rw [hs]; exact hnN⟩, rfl⟩
  have hfin : (PNat.val '' (badSet S ∩ {x | S.s x ≤ N})).Finite := by
    apply Set.Finite.subset (Set.finite_Icc 1 N)
    rintro y ⟨x, ⟨_, hx⟩, rfl⟩
    rw [hs] at hx
    exact ⟨x.pos, hx⟩
  have := Set.ncard_le_ncard hsub hfin
  rwa [Set.ncard_image_of_injective _ h.injF,
    Set.ncard_image_of_injective _ PNat.coe_injective] at this

theorem positiveDensity_of (h : Tracks fMap5 φG) {S : L32.ParitySystem ℕ+}
    (hS : IsTrackSystem fMap5 φG S) : PositiveDensity S := by
  have hbd : LowerBd S (1 / 5) := by
    apply lowerBd_of h hS (1 / 5) 1 (by norm_num) (by norm_num)
    intro N
    rw [f5_ncard]
    have : (N : ℝ) ≤ 5 * ((N / 5 : ℕ) : ℝ) + 4 := by exact_mod_cast (by omega : N ≤ 5 * (N / 5) + 4)
    linarith
  refine ⟨fun N _ => ?_, hbd.nat, hbd.log⟩
  have := bad_count_ge h hS N
  rwa [f5_ncard] at this


theorem mkSys_track (h : Tracks φF φG) (C1 C2 : ℝ) (hC1 : 1 ≤ C1) (hC2 : 1 ≤ C2) hFe hFo hGe hGo
    hcount : IsTrackSystem φF φG (mkSys h C1 C2 hC1 hC2 hFe hFo hGe hGo hcount) :=
  ⟨rfl, fun _ => rfl, fun x => sysPi_val x⟩

theorem f5_strictMono : StrictMono fMap5 := by
  intro a b hab; unfold fMap5; omega

theorem exists_SW : ∃ S : L32.ParitySystem ℕ+, IsTrackSystem fMap5 gMap S ∧
    S.C0 = 1 ∧ S.C1 = 4 ∧ S.C2 = 2 ∧
    PositiveDensity S ∧ DerivedStatistics S ∧ UniformDiscrepancy S 2 := by
  have h := tracks_g
  have hFe : ∀ n : ℕ, 1 ≤ n → n % 2 = 0 → |(fMap5 (collatzT n) : ℝ) - fMap5 n / 2| ≤ 4 := by
    intro n hn he
    have := ax2_even_of_disp fMap5 5 0 disp_f5 n hn he
    linarith [(abs_nonneg _ : 0 ≤ |(fMap5 (collatzT n) : ℝ) - fMap5 n / 2|)]
  have hFo : ∀ n : ℕ, 1 ≤ n → n % 2 = 1 → |(fMap5 (collatzT n) : ℝ) - 3 * fMap5 n / 2| ≤ 4 := by
    intro n hn ho
    have := ax2_odd_of_disp fMap5 5 0 (by norm_num) disp_f5 n hn ho
    linarith
  have hGe : ∀ n : ℕ, 1 ≤ n → n % 2 = 0 → |(gMap (collatzT n) : ℝ) - gMap n / 2| ≤ 4 := by
    intro n hn he
    have := ax2_even_of_disp gMap (5 / 4) 1 disp_g n hn he
    linarith
  have hGo : ∀ n : ℕ, 1 ≤ n → n % 2 = 1 → |(gMap (collatzT n) : ℝ) - 3 * gMap n / 2| ≤ 4 := by
    intro n hn ho
    have := ax2_odd_of_disp gMap (5 / 4) 1 (by norm_num) disp_g n hn ho
    linarith
  have hcount : ∀ k : ℕ, ∀ w : Fin k → Fin 2, ∀ N : ℕ,
      |(L32.countWord (sysT h) (fun x : ℕ+ => (x : ℕ)) (sysPi fMap5 gMap) k w N : ℝ) -
        N * (2⁻¹ : ℝ) ^ k| ≤ 2 := fun k w N => count_mono h f5_strictMono gMap_strictMono k w N
  have hS := mkSys_track h 4 2 (by norm_num) (by norm_num) hFe hFo hGe hGo hcount
  refine ⟨_, hS, rfl, rfl, rfl, positiveDensity_of h hS, derivedStatistics _, uniform_of h hS 2 hcount⟩

end Collatz.L49

/-! ### The parity-preserving member `S_W'` (block matching `h`) -/

namespace Collatz.L49

theorem hTab_inj : ∀ t < 16, ∀ t' < 16, hTable.getD t 0 = hTable.getD t' 0 → t = t' := by
  decide

theorem hTab_range : ∀ t < 16, 1 ≤ hTable.getD t 0 ∧ hTable.getD t 0 ≤ 19 ∧ hTable.getD t 0 % 5 ≠ 0 := by
  decide

theorem hTab_cover : ∀ u, 1 ≤ u → u ≤ 20 → u % 5 ≠ 0 → ∃ t < 16, hTable.getD t 0 = u := by
  decide +revert

theorem hTab_par : ∀ t < 16, hTable.getD t 0 % 2 = (t + 1) % 2 := by decide

theorem hTab_disp : ∀ t < 16, 5 * (t + 1) ≤ 4 * hTable.getD t 0 + 8 ∧
    4 * hTable.getD t 0 ≤ 5 * (t + 1) + 8 := by decide


theorem hMap_parts (n : ℕ) (hn : 1 ≤ n) :
    ∃ Q t : ℕ, t < 16 ∧ n = 16 * Q + t + 1 ∧ hMap n = 20 * Q + hTable.getD t 0 := by
  refine ⟨(n - 1) / 16, (n - 1) % 16, Nat.mod_lt _ (by norm_num), by omega, ?_⟩
  unfold hMap
  simp only [show n ≠ 0 by omega, ↓reduceIte]

theorem hMap_pos {n : ℕ} (hn : 1 ≤ n) : 1 ≤ hMap n := by
  obtain ⟨Q, t, ht, _, he⟩ := hMap_parts n hn
  have := (hTab_range t ht).1
  omega

theorem tracks_h : Tracks fMap5 hMap where
  injF := by intro a b h; unfold fMap5 at h; omega
  injG := by
    intro a b hab
    rcases Nat.eq_zero_or_pos a with rfl | ha
    · rcases Nat.eq_zero_or_pos b with rfl | hb
      · rfl
      · have := hMap_pos hb
        have h0 : hMap 0 = 0 := by simp [hMap]
        omega
    · rcases Nat.eq_zero_or_pos b with rfl | hb
      · have := hMap_pos ha
        have h0 : hMap 0 = 0 := by simp [hMap]
        omega
      · obtain ⟨Qa, ta, hta, hea, hma⟩ := hMap_parts a ha
        obtain ⟨Qb, tb, htb, heb, hmb⟩ := hMap_parts b hb
        have r1 := hTab_range ta hta
        have r2 := hTab_range tb htb
        rw [hma, hmb] at hab
        have e1 : hTable.getD ta 0 = hTable.getD tb 0 := by omega
        have e2 := hTab_inj ta hta tb htb e1
        omega
  F0 := by unfold fMap5; omega
  G0 := by simp [hMap]
  disj := by
    intro n m hn hm
    obtain ⟨Q, t, ht, he, hmm⟩ := hMap_parts m hm
    have := (hTab_range t ht).2.2
    unfold fMap5
    omega
  cover := by
    intro x hx
    by_cases h5 : x % 5 = 0
    · left; exact ⟨x / 5, by unfold fMap5; omega⟩
    · right
      obtain ⟨t, ht, htu⟩ := hTab_cover ((x - 1) % 20 + 1) (by omega) (by omega) (by omega)
      refine ⟨16 * ((x - 1) / 20) + t + 1, ?_⟩
      obtain ⟨Q, t', ht', he, hmm⟩ := hMap_parts (16 * ((x - 1) / 20) + t + 1) (by omega)
      have h1 : Q = (x - 1) / 20 := by omega
      have h2 : t' = t := by omega
      rw [hmm, h1, h2, htu]
      omega
  G1 := by decide

theorem hdisp_h (n : ℕ) (hn : 1 ≤ n) : 5 * n ≤ 4 * hMap n + 8 ∧ 4 * hMap n ≤ 5 * n + 8 := by
  obtain ⟨Q, t, ht, he, hmm⟩ := hMap_parts n hn
  have := hTab_disp t ht
  omega

theorem hMap_par (n : ℕ) (hn : 1 ≤ n) : hMap n % 2 = n % 2 := by
  obtain ⟨Q, t, ht, he, hmm⟩ := hMap_parts n hn
  have := hTab_par t ht
  omega

theorem disp_h (n : ℕ) (hn : 1 ≤ n) : |(hMap n : ℝ) - 5 / 4 * n| ≤ 2 := by
  obtain ⟨h1, h2⟩ := hdisp_h n hn
  have h1' : 5 * (n : ℝ) ≤ 4 * hMap n + 8 := by exact_mod_cast h1
  have h2' : 4 * (hMap n : ℝ) ≤ 5 * n + 8 := by exact_mod_cast h2
  rw [abs_le]; constructor <;> linarith

theorem exists_SW' : ∃ S : L32.ParitySystem ℕ+, IsTrackSystem fMap5 hMap S ∧
    S.C0 = 1 ∧ S.C1 = 6 ∧ S.C2 = 8 ∧
    PositiveDensity S ∧ DerivedStatistics S ∧ UniformDiscrepancy S 8 ∧ AxP S := by
  have h := tracks_h
  have hFe : ∀ n : ℕ, 1 ≤ n → n % 2 = 0 → |(fMap5 (collatzT n) : ℝ) - fMap5 n / 2| ≤ 6 := by
    intro n hn he
    have := ax2_even_of_disp fMap5 5 0 disp_f5 n hn he
    linarith [(abs_nonneg _ : 0 ≤ |(fMap5 (collatzT n) : ℝ) - fMap5 n / 2|)]
  have hFo : ∀ n : ℕ, 1 ≤ n → n % 2 = 1 → |(fMap5 (collatzT n) : ℝ) - 3 * fMap5 n / 2| ≤ 6 := by
    intro n hn ho
    have := ax2_odd_of_disp fMap5 5 0 (by norm_num) disp_f5 n hn ho
    linarith
  have hGe : ∀ n : ℕ, 1 ≤ n → n % 2 = 0 → |(hMap (collatzT n) : ℝ) - hMap n / 2| ≤ 6 := by
    intro n hn he
    have := ax2_even_of_disp hMap (5 / 4) 2 disp_h n hn he
    linarith
  have hGo : ∀ n : ℕ, 1 ≤ n → n % 2 = 1 → |(hMap (collatzT n) : ℝ) - 3 * hMap n / 2| ≤ 6 := by
    intro n hn ho
    have := ax2_odd_of_disp hMap (5 / 4) 2 (by norm_num) disp_h n hn ho
    linarith
  have hcount : ∀ k : ℕ, ∀ w : Fin k → Fin 2, ∀ N : ℕ,
      |(L32.countWord (sysT h) (fun x : ℕ+ => (x : ℕ)) (sysPi fMap5 hMap) k w N : ℝ) -
        N * (2⁻¹ : ℝ) ^ k| ≤ 8 := fun k w N => count_sandwich h hdisp_h k w N
  have hS := mkSys_track h 6 8 (by norm_num) (by norm_num) hFe hFo hGe hGo hcount
  refine ⟨_, hS, rfl, rfl, rfl, positiveDensity_of h hS, derivedStatistics _, uniform_of h hS 8 hcount, ?_⟩
  intro x
  obtain ⟨hs, hT, hp⟩ := IsTrackSystem.eqs h hS
  rw [hs, hp]
  show ((sysPi fMap5 hMap x : Fin 2) : ℕ) = (x : ℕ) % 2
  rw [sysPi_val]
  rcases track_cases h x with ⟨n, hn, hxn⟩ | ⟨n, hn, hxn⟩
  · rw [hxn, h.Pi_F]; unfold fMap5; omega
  · rw [hxn, h.Pi_G hn]; exact (hMap_par n hn).symm

end Collatz.L49

/-! ### The family `S_W(m)` -/

namespace Collatz.L49

variable {m n : ℕ}

theorem phiG_form (hn : 1 ≤ n) : phiGMap m n = 4 * m * ((n - 1) / 2) + ((n - 1) % 2 + 1) := by
  unfold phiGMap; simp only [show n ≠ 0 by omega, ↓reduceIte]; omega

theorem phiF_form (_hm : 1 ≤ m) (hn : 1 ≤ n) :
    phiFMap m n = 4 * m * ((n - 1) / (4 * m - 2)) + ((n - 1) % (4 * m - 2) + 3) := by
  unfold phiFMap; simp only [show n ≠ 0 by omega, ↓reduceIte]; omega

theorem phiG_divmod (hm : 1 ≤ m) (hn : 1 ≤ n) :
    (phiGMap m n - 1) / (4 * m) = (n - 1) / 2 ∧ (phiGMap m n - 1) % (4 * m) = (n - 1) % 2 := by
  have e : phiGMap m n - 1 = (n - 1) % 2 + 4 * m * ((n - 1) / 2) := by
    rw [phiG_form hn]; omega
  have hb : (n - 1) % 2 < 4 * m := by omega
  rw [e, Nat.add_mul_div_left _ _ (by omega : 0 < 4 * m), Nat.add_mul_mod_self_left,
    Nat.div_eq_of_lt hb, Nat.mod_eq_of_lt hb]
  simp

theorem phiF_divmod (hm : 1 ≤ m) (hn : 1 ≤ n) :
    (phiFMap m n - 1) / (4 * m) = (n - 1) / (4 * m - 2) ∧
      (phiFMap m n - 1) % (4 * m) = (n - 1) % (4 * m - 2) + 2 := by
  have e : phiFMap m n - 1 = ((n - 1) % (4 * m - 2) + 2) + 4 * m * ((n - 1) / (4 * m - 2)) := by
    rw [phiF_form hm hn]; omega
  have hb : (n - 1) % (4 * m - 2) + 2 < 4 * m := by
    have := Nat.mod_lt (n - 1) (show 0 < 4 * m - 2 by omega)
    omega
  rw [e, Nat.add_mul_div_left _ _ (by omega : 0 < 4 * m), Nat.add_mul_mod_self_left,
    Nat.div_eq_of_lt hb, Nat.mod_eq_of_lt hb]
  simp

theorem phiG_pos (hn : 1 ≤ n) : 1 ≤ phiGMap m n := by
  rw [phiG_form hn]; omega

theorem phiF_pos (hm : 1 ≤ m) (hn : 1 ≤ n) : 3 ≤ phiFMap m n := by
  rw [phiF_form hm hn]; omega


theorem tracks_family (hm : 1 ≤ m) : Tracks (phiFMap m) (phiGMap m) where
  injF := by
    intro a b hab
    have z : phiFMap m 0 = 0 := by simp [phiFMap]
    rcases Nat.eq_zero_or_pos a with rfl | ha
    · rcases Nat.eq_zero_or_pos b with rfl | hb
      · rfl
      · have := phiF_pos hm hb; omega
    · rcases Nat.eq_zero_or_pos b with rfl | hb
      · have := phiF_pos hm ha; omega
      · have e1 := phiF_divmod hm ha
        have e2 := phiF_divmod hm hb
        rw [hab] at e1
        have hd : (a - 1) / (4 * m - 2) = (b - 1) / (4 * m - 2) := by rw [← e1.1, e2.1]
        have hr : (a - 1) % (4 * m - 2) = (b - 1) % (4 * m - 2) := by
          have := e1.2.symm.trans e2.2; omega
        have d1 := Nat.div_add_mod (a - 1) (4 * m - 2)
        have d2 := Nat.div_add_mod (b - 1) (4 * m - 2)
        rw [hd, hr] at d1
        omega
  injG := by
    intro a b hab
    have z : phiGMap m 0 = 0 := by simp [phiGMap]
    rcases Nat.eq_zero_or_pos a with rfl | ha
    · rcases Nat.eq_zero_or_pos b with rfl | hb
      · rfl
      · have := phiG_pos (m := m) hb; omega
    · rcases Nat.eq_zero_or_pos b with rfl | hb
      · have := phiG_pos (m := m) ha; omega
      · have e1 := phiG_divmod hm ha
        have e2 := phiG_divmod hm hb
        rw [hab] at e1
        have hd : (a - 1) / 2 = (b - 1) / 2 := by rw [← e1.1, e2.1]
        have hr : (a - 1) % 2 = (b - 1) % 2 := by rw [← e1.2, e2.2]
        omega
  F0 := by simp [phiFMap]
  G0 := by simp [phiGMap]
  disj := by
    intro a b ha hb hab
    have e1 := phiF_divmod hm ha
    have e2 := phiG_divmod hm hb
    rw [hab] at e1
    have := e1.2.symm.trans e2.2
    omega
  cover := by
    intro x hx
    have hq : 0 < 4 * m := by omega
    have hdm := Nat.div_add_mod (x - 1) (4 * m)
    have hr := Nat.mod_lt (x - 1) hq
    generalize (x - 1) / (4 * m) = Q at hdm
    generalize hrr : (x - 1) % (4 * m) = r at hdm hr
    by_cases hr2 : r < 2
    · right
      refine ⟨2 * Q + r + 1, ?_⟩
      rw [phiG_form (by omega)]
      have h1 : (2 * Q + r + 1 - 1) / 2 = Q := by omega
      have h2 : (2 * Q + r + 1 - 1) % 2 = r := by omega
      rw [h1, h2]; omega
    · left
      have hpos : 0 < 4 * m - 2 := by omega
      have h3 : r - 2 < 4 * m - 2 := by omega
      refine ⟨(4 * m - 2) * Q + (r - 2) + 1, ?_⟩
      have hn1 : (4 * m - 2) * Q + (r - 2) + 1 - 1 = (4 * m - 2) * Q + (r - 2) := by omega
      rw [phiF_form hm (by omega), hn1, Nat.mul_add_div hpos, Nat.div_eq_of_lt h3,
        Nat.mul_add_mod, Nat.mod_eq_of_lt h3, Nat.add_zero]
      omega
  G1 := by simp [phiGMap]


theorem phiG_strictMono (hm : 1 ≤ m) : StrictMono (phiGMap m) := by
  apply strictMono_nat_of_lt_succ
  intro n
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · have z : phiGMap m 0 = 0 := by simp [phiGMap]
    have := phiG_pos (m := m) (n := 0 + 1) (by omega)
    omega
  · rw [phiG_form hn, phiG_form (by omega : 1 ≤ n + 1)]
    rcases Nat.mod_two_eq_zero_or_one (n - 1) with h | h
    · have e : (n + 1 - 1) / 2 = (n - 1) / 2 := by omega
      have e2 : (n + 1 - 1) % 2 = 1 := by omega
      rw [e, e2, h]; omega
    · have e : (n + 1 - 1) / 2 = (n - 1) / 2 + 1 := by omega
      have e2 : (n + 1 - 1) % 2 = 0 := by omega
      rw [e, e2, h, Nat.mul_add]; omega

theorem phiF_strictMono (hm : 1 ≤ m) : StrictMono (phiFMap m) := by
  apply strictMono_nat_of_lt_succ
  intro n
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · have z : phiFMap m 0 = 0 := by simp [phiFMap]
    have := phiF_pos hm (n := 0 + 1) (by omega)
    omega
  · have hpos : 0 < 4 * m - 2 := by omega
    rw [phiF_form hm hn, phiF_form hm (by omega : 1 ≤ n + 1)]
    have hdm := Nat.div_add_mod (n - 1) (4 * m - 2)
    have hi := Nat.mod_lt (n - 1) hpos
    generalize (n - 1) / (4 * m - 2) = Q at *
    generalize (n - 1) % (4 * m - 2) = i at *
    have hn' : n + 1 - 1 = (4 * m - 2) * Q + (i + 1) := by omega
    rw [hn']
    by_cases hlt : i + 1 < 4 * m - 2
    · rw [Nat.mul_add_div hpos, Nat.div_eq_of_lt hlt, Nat.mul_add_mod, Nat.mod_eq_of_lt hlt]
      simp only [Nat.add_zero]
      omega
    · have e : (4 * m - 2) * Q + (i + 1) = (4 * m - 2) * (Q + 1) := by
        rw [Nat.mul_add, Nat.mul_one]; omega
      rw [e, Nat.mul_div_cancel_left _ hpos, Nat.mul_mod_right, Nat.mul_add]
      omega


theorem disp_phiG (hm : 1 ≤ m) (hn : 1 ≤ n) :
    |(phiGMap m n : ℝ) - 2 * m * n| ≤ 4 * m := by
  have hmr : (1 : ℝ) ≤ m := by exact_mod_cast hm
  have hp : (phiGMap m n : ℝ) = 4 * m * (((n - 1) / 2 : ℕ) : ℝ) + (((n - 1) % 2 : ℕ) + 1) := by
    rw [phiG_form hn]; push_cast; ring
  have hnr : (n : ℝ) = 2 * (((n - 1) / 2 : ℕ) : ℝ) + ((n - 1) % 2 : ℕ) + 1 := by
    have : n = 2 * ((n - 1) / 2) + (n - 1) % 2 + 1 := by omega
    exact_mod_cast this
  rw [hp, hnr, abs_le]
  rcases Nat.mod_two_eq_zero_or_one (n - 1) with h | h <;> rw [h] <;> push_cast <;>
    constructor <;> nlinarith

theorem phiG_par (hn : 1 ≤ n) : phiGMap m n % 2 = n % 2 := by
  rw [phiG_form hn]
  have : 4 * m * ((n - 1) / 2) = 2 * (2 * m * ((n - 1) / 2)) := by ring
  omega

theorem phiF_par (hm : 1 ≤ m) (hn : 1 ≤ n) : phiFMap m n % 2 = n % 2 := by
  rw [phiF_form hm hn]
  have h1 : 4 * m * ((n - 1) / (4 * m - 2)) = 2 * (2 * m * ((n - 1) / (4 * m - 2))) := by ring
  have h2 : (n - 1) % (4 * m - 2) % 2 = (n - 1) % 2 :=
    Nat.mod_mod_of_dvd _ (by exact ⟨2 * m - 1, by omega⟩)
  omega

theorem disp_phiF (hm : 1 ≤ m) (hn : 1 ≤ n) :
    |(phiFMap m n : ℝ) - 2 * m / (2 * m - 1) * n| ≤ 2 := by
  have hmr : (1 : ℝ) ≤ m := by exact_mod_cast hm
  have hpos : 0 < 4 * m - 2 := by omega
  have hdm := Nat.div_add_mod (n - 1) (4 * m - 2)
  have hi := Nat.mod_lt (n - 1) hpos
  have hp := phiF_form hm hn
  generalize (n - 1) / (4 * m - 2) = Q at *
  generalize (n - 1) % (4 * m - 2) = i at *
  have hq : ((4 * m - 2 : ℕ) : ℝ) = 4 * m - 2 := by
    rw [Nat.cast_sub (by omega)]; push_cast; ring
  have hnr : (n : ℝ) = (4 * m - 2) * Q + i + 1 := by
    have : n = (4 * m - 2) * Q + i + 1 := by omega
    rw [this]; push_cast [Nat.cast_sub (show 2 ≤ 4 * m by omega)]; ring
  have hpr : (phiFMap m n : ℝ) = 4 * m * Q + (i + 3) := by
    rw [hp]; push_cast; ring
  have hir : (i : ℝ) ≤ 4 * m - 3 := by
    have : i + 3 ≤ 4 * m := by omega
    have : (i : ℝ) + 3 ≤ 4 * m := by exact_mod_cast this
    linarith
  have hi0 : (0 : ℝ) ≤ i := Nat.cast_nonneg _
  have h2m : (0 : ℝ) < 2 * m - 1 := by linarith
  have hl : 2 * (m : ℝ) / (2 * m - 1) * (2 * m - 1) = 2 * m := by field_simp
  have key : (2 * (m : ℝ) - 1) * ((phiFMap m n : ℝ) - 2 * m / (2 * m - 1) * n) = 4 * m - 3 - i := by
    calc (2 * (m : ℝ) - 1) * ((phiFMap m n : ℝ) - 2 * m / (2 * m - 1) * n)
        = (2 * m - 1) * phiFMap m n - (2 * (m : ℝ) / (2 * m - 1) * (2 * m - 1)) * n := by ring
      _ = (2 * m - 1) * phiFMap m n - 2 * m * n := by rw [hl]
      _ = 4 * m - 3 - i := by rw [hpr, hnr]; ring
  rw [abs_le]
  constructor
  · by_contra hc
    have hc := not_le.1 hc
    nlinarith
  · by_contra hc
    have hc := not_le.1 hc
    nlinarith


theorem family_ncard (hm : 1 ≤ m) (N : ℕ) :
    (1 - 1 / (2 * (m : ℝ))) * N - 2 ≤ (({n : ℕ | 1 ≤ n ∧ phiFMap m n ≤ N}).ncard : ℝ) := by
  have hmr : (1 : ℝ) ≤ m := by exact_mod_cast hm
  obtain ⟨LF, -, hLF⟩ := exists_L (phiF_strictMono hm) (by simp [phiFMap]) N
  obtain ⟨LG, -, hLG⟩ := exists_L (phiG_strictMono hm) (by simp [phiGMap]) N
  have hN := sizes_add (tracks_family hm) N LF LG hLF hLG
  have hset : {n : ℕ | 1 ≤ n ∧ phiFMap m n ≤ N} = Set.Icc 1 LF := by
    ext n
    simp only [Set.mem_ofPred_eq, Set.mem_Icc]
    constructor
    · rintro ⟨h1, h2⟩; exact ⟨h1, (hLF n h1).1 h2⟩
    · rintro ⟨h1, h2⟩; exact ⟨h1, (hLF n h1).2 h2⟩
  rw [hset]
  simp only [Nat.card_Icc, Set.ncard_eq_toFinset_card', Set.toFinset_Icc]
  simp only [Nat.add_sub_cancel]
  have hLGb : (LG : ℝ) ≤ N / (2 * m) + 2 := by
    rcases Nat.eq_zero_or_pos LG with h0 | hpos
    · rw [h0]; push_cast; positivity
    · have h1 := (hLG LG hpos).2 le_rfl
      have h2 := disp_phiG hm hpos
      have h3 : (phiGMap m LG : ℝ) ≤ N := by exact_mod_cast h1
      rw [abs_le] at h2
      have h4 : 2 * (m : ℝ) * LG ≤ N + 4 * m := by linarith [h2.1]
      rw [div_add' _ _ _ (by positivity), le_div_iff₀ (by positivity)]
      nlinarith
  have hNr : (N : ℝ) = LF + LG := by exact_mod_cast hN.symm
  have : (N : ℝ) / (2 * m) = 1 / (2 * m) * N := by ring
  nlinarith


theorem exists_family (hm : 3 ≤ m) : ∃ S : L32.ParitySystem ℕ+, FamilySpec m S ∧
    LowerBd S (1 - 1 / (2 * (m : ℝ))) := by
  have hm1 : 1 ≤ m := by omega
  have hmr : (3 : ℝ) ≤ m := by exact_mod_cast hm
  have h := tracks_family hm1
  have hlam : 2 * (m : ℝ) / (2 * m - 1) ≤ 2 := by
    rw [div_le_iff₀ (by linarith)]; linarith
  have hlam0 : 0 ≤ 2 * (m : ℝ) / (2 * m - 1) := by
    apply div_nonneg <;> linarith
  have hFe : ∀ n : ℕ, 1 ≤ n → n % 2 = 0 →
      |(phiFMap m (collatzT n) : ℝ) - phiFMap m n / 2| ≤ 11 * m := by
    intro n hn he
    have := ax2_even_of_disp (phiFMap m) _ 2 (fun n hn => disp_phiF hm1 hn) n hn he
    linarith
  have hFo : ∀ n : ℕ, 1 ≤ n → n % 2 = 1 →
      |(phiFMap m (collatzT n) : ℝ) - 3 * phiFMap m n / 2| ≤ 11 * m := by
    intro n hn ho
    have := ax2_odd_of_disp (phiFMap m) _ 2 hlam0 (fun n hn => disp_phiF hm1 hn) n hn ho
    linarith
  have hGe : ∀ n : ℕ, 1 ≤ n → n % 2 = 0 →
      |(phiGMap m (collatzT n) : ℝ) - phiGMap m n / 2| ≤ 11 * m := by
    intro n hn he
    have := ax2_even_of_disp (phiGMap m) (2 * m) (4 * m) (fun n hn => disp_phiG hm1 hn) n hn he
    linarith
  have hGo : ∀ n : ℕ, 1 ≤ n → n % 2 = 1 →
      |(phiGMap m (collatzT n) : ℝ) - 3 * phiGMap m n / 2| ≤ 11 * m := by
    intro n hn ho
    have := ax2_odd_of_disp (phiGMap m) (2 * m) (4 * m) (by positivity)
      (fun n hn => disp_phiG hm1 hn) n hn ho
    linarith
  have hcount : ∀ k : ℕ, ∀ w : Fin k → Fin 2, ∀ N : ℕ,
      |(L32.countWord (sysT h) (fun x : ℕ+ => (x : ℕ)) (sysPi (phiFMap m) (phiGMap m)) k w N : ℝ) -
        N * (2⁻¹ : ℝ) ^ k| ≤ 2 := fun k w N =>
    count_mono h (phiF_strictMono hm1) (phiG_strictMono hm1) k w N
  have hS := mkSys_track h (11 * m) 2 (by linarith) (by norm_num) hFe hFo hGe hGo hcount
  refine ⟨_, ⟨hS, rfl, rfl, rfl, ?_, uniform_of h hS 2 hcount⟩, ?_⟩
  · intro x
    obtain ⟨hs, hT, hp⟩ := IsTrackSystem.eqs h hS
    rw [hs, hp]
    show ((sysPi (phiFMap m) (phiGMap m) x : Fin 2) : ℕ) = (x : ℕ) % 2
    rw [sysPi_val]
    rcases track_cases h x with ⟨n, hn, hxn⟩ | ⟨n, hn, hxn⟩
    · rw [hxn, h.Pi_F]; exact (phiF_par hm1 hn).symm
    · rw [hxn, h.Pi_G hn]; exact (phiG_par hn).symm
  · apply lowerBd_of h hS _ 2 _ (by norm_num)
    · exact family_ncard hm1
    · have : 1 / (2 * (m : ℝ)) ≤ 1 := by
        rw [div_le_one (by positivity)]; linarith
      linarith

end Collatz.L49

/-! ### The meta-corollary and the claim -/

namespace Collatz.L49

theorem family_big (ε : ℝ) (hε : 0 < ε) : ∃ m : ℕ, 3 ≤ m ∧ 1 / ε < 2 * (m : ℝ) ∧
    ∃ S : L32.ParitySystem ℕ+, FamilySpec m S ∧ LowerBd S (1 - 1 / (2 * (m : ℝ))) ∧
      1 / (2 * (m : ℝ)) < ε := by
  set m : ℕ := max 3 (⌈1 / ε⌉₊ + 1) with hm
  have h3 : 3 ≤ m := le_max_left _ _
  have h1 : (⌈1 / ε⌉₊ + 1 : ℕ) ≤ m := le_max_right _ _
  have h1r : ((⌈1 / ε⌉₊ + 1 : ℕ) : ℝ) ≤ m := by exact_mod_cast h1
  have h2 := Nat.le_ceil (1 / ε)
  push_cast at h1r
  have hmr : (0 : ℝ) < m := by exact_mod_cast (by omega : 0 < m)
  have hlt : 1 / ε < 2 * (m : ℝ) := by linarith
  obtain ⟨S, hS, hb⟩ := exists_family h3
  refine ⟨m, h3, hlt, S, hS, hb, ?_⟩
  rw [div_lt_iff₀ (by positivity)]
  rw [div_lt_iff₀ hε] at hlt
  linarith

theorem noDensityBound_of (Γ : (X : Type) → L32.ParitySystem X → Prop)
    (hΓ : ∀ (m : ℕ) (S : L32.ParitySystem ℕ+), 3 ≤ m → FamilySpec m S → Γ ℕ+ S) :
    NoDensityBound Γ := by
  intro P hP
  refine ⟨?_, fun ε0 hε0 => ⟨?_, ?_⟩⟩
  · intro hall
    obtain ⟨S, hS, hb⟩ := exists_family (m := 3) le_rfl
    have hc : (0 : ℝ) < 1 - 1 / (2 * ((3 : ℕ) : ℝ)) := by norm_num
    rcases hall ℕ+ S (hP ℕ+ S (hΓ 3 S le_rfl hS)) with hn | hl
    · exact hb.not_nat_null hc hn
    · exact hb.not_log_null hc hl
  · intro hall
    obtain ⟨m, hm3, -, S, hS, hb, hlt⟩ := family_big (min (ε0 / 2) (1 / 2)) (by positivity)
    have h := hall ℕ+ S (hP ℕ+ S (hΓ m S hm3 hS))
    have hmin1 := min_le_left (ε0 / 2) (1 / 2)
    have hmin2 := min_le_right (ε0 / 2) (1 / 2)
    have hpos : (0 : ℝ) < 1 - 1 / (2 * (m : ℝ)) := by linarith
    have h2 := lt_of_lt_of_le ((ENNReal.ofReal_lt_ofReal_iff hpos).2
      (show 1 - ε0 < 1 - 1 / (2 * (m : ℝ)) by linarith)) hb.nat
    exact absurd h (not_le.2 h2)
  · intro hall
    obtain ⟨m, hm3, -, S, hS, hb, hlt⟩ := family_big (min (ε0 / 2) (1 / 2)) (by positivity)
    have h := hall ℕ+ S (hP ℕ+ S (hΓ m S hm3 hS))
    have hmin1 := min_le_left (ε0 / 2) (1 / 2)
    have hmin2 := min_le_right (ε0 / 2) (1 / 2)
    have hpos : (0 : ℝ) < 1 - 1 / (2 * (m : ℝ)) := by linarith
    have h2 := lt_of_lt_of_le ((ENNReal.ofReal_lt_ofReal_iff hpos).2
      (show 1 - ε0 < 1 - 1 / (2 * (m : ℝ)) by linarith)) hb.log
    exact absurd h (not_le.2 h2)

theorem claim : statement := by
  refine ⟨exists_SW, exists_SW', ?_, ?_, ?_, ?_⟩
  · intro m hm
    obtain ⟨S, hS, hb⟩ := exists_family hm
    have hmr : (3 : ℝ) ≤ m := by exact_mod_cast hm
    refine ⟨S, hS, hb.nat, ?_⟩
    refine le_trans (ENNReal.ofReal_le_ofReal ?_) hb.nat
    have : 1 / (2 * (m : ℝ)) ≤ 1 / (m : ℝ) := by
      apply one_div_le_one_div_of_le (by linarith); linarith
    linarith
  · intro ε hε
    obtain ⟨m, hm3, hlt, S, hS, hb, hε'⟩ := family_big ε hε
    refine ⟨m, hm3, hlt, S, hS, ?_, ?_⟩
    · exact le_trans (ENNReal.ofReal_le_ofReal (by linarith)) hb.nat
    · exact le_trans (ENNReal.ofReal_le_ofReal (by linarith)) hb.log
  · exact noDensityBound_of _ (fun _ _ _ _ => trivial)
  · exact noDensityBound_of _ (fun _ S _ hS => hS.2.2.2.2.1)

end Collatz.L49
