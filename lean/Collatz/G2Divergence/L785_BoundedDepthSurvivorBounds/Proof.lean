/-
Collatz/G2Divergence/L785_BoundedDepthSurvivorBounds/Proof.lean -- proof of
claim L785.

Wiki claim: wiki/theory/g2_divergence/L785_bounded_depth_survivor_bounds (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Parity prefixes: equal first `j` shortcut parities force congruence
  modulo `2^j` (`parity_congr`), so the parity word is injective on
  each block `[2^j, 2^(j+1))` (`parityWord_injOn`).
* Odd runs: `j + 1` consecutive odd points starting at `x` force
  `2^(j+1) ∣ x + 1` (`run_dvd`), so a survivor's parity words avoid
  `1^(B+1)` (`not_hasRun_parityWord`); this gives the occupancy bound
  (`occupancy_bound`).
* Avoidance language: the trailing-ones count `trailOnes` and the
  snoc decomposition (`hasRun_snoc`, `sum_snoc`) give the exact
  potential recursion `potential_succ` for the weight
  `phi c = 2^(B+2) - 2^(c+1)` (the expected waiting time from state
  `c`); telescoping gives `HasSum (F_B(j)/2^j) (2^(B+2)-2)`
  (`hasSum_avoid`).
* Reciprocal mass: grouping a finite set of survivors by binary length
  bounds its reciprocal sum by the series (`finite_recip_le`), whence
  summability and the `tsum` bound (`summable_recip`, `tsum_recip_le`).
* Carry telescope: the column carries are the overflow counts of the
  low parts (`carryIn_eq`), so Kummer's theorem gives
  `s_2(a) + s_2(b) - s_2(a+b)` carries (`carryCount_eq`); with
  `s_2(x+1) + v_2(x+1) = s_2(x) + 1` (`digitSum_succ_add`) and the
  Syracuse relation `3 x_i + 1 = 2^k x_(i+1)` (`succ_rel`), the
  Cesaro sums telescope (`cesaro_sum_le`).
* Growth: `2^n (x_n + 1) ≤ 3^n (x_0 + 1)` (`growth`) and
  `2^(s_2(x)) ≤ x + 1` (`two_pow_digitSum_le`) bound `s_2(x_n)` by
  `n log_2(3/2) + log_2(x_0+1)`; with `log_2(4/3) > 83/200`
  (`logb_four_thirds_gt`, from `3^200 < 2^317`) this proves (b).
* Divergent tails: every odd point of the orbit of `x_0` is some `x_i`
  (`odd_point_mem`), so it is a survivor; a divergent orbit never
  repeats (`iterate_injective`), the multiplicative orbit inequality
  (`orbit_mul_le`) bounds the correction product by `exp` of a third
  of the reciprocal mass, and divergence leaves only finitely many
  subcritical prefixes (`claim`).
-/
import Collatz.G2Divergence.L785_BoundedDepthSurvivorBounds.Statement

namespace Collatz.L785

open Filter Topology

/-! ## Shortcut steps -/

theorem T_even {n : ℕ} (h : n % 2 = 0) : 2 * collatzT n = n := by
  rw [collatzT_of_even h]; omega

theorem T_odd {n : ℕ} (h : n % 2 = 1) : 2 * collatzT n = 3 * n + 1 := by
  rw [collatzT_of_odd h]; omega

theorem T_pos {n : ℕ} (h : 1 ≤ n) : 1 ≤ collatzT n := by
  rcases Nat.mod_two_eq_zero_or_one n with hn | hn
  · have := T_even hn; omega
  · have := T_odd hn; omega

theorem iterate_T_pos {n : ℕ} (h : 1 ≤ n) (k : ℕ) : 1 ≤ collatzT^[k] n := by
  induction k with
  | zero => simpa using h
  | succ k ih => rw [Function.iterate_succ_apply']; exact T_pos ih

/-! ## Parity prefixes and occupancy -/

/-- Equal first `j` shortcut parities force congruence modulo `2^j`. -/
theorem parity_congr : ∀ (j m m' : ℕ),
    (∀ k < j, collatzT^[k] m % 2 = collatzT^[k] m' % 2) → (2 : ℤ) ^ j ∣ (m : ℤ) - m'
  | 0, _, _, _ => by simp
  | j + 1, m, m', h => by
    have h0 : m % 2 = m' % 2 := h 0 (by omega)
    have ih := parity_congr j (collatzT m) (collatzT m') (fun k hk => by
      have := h (k + 1) (by omega)
      simpa only [Function.iterate_succ_apply] using this)
    rcases Nat.mod_two_eq_zero_or_one m with hm | hm
    · have e1 : ((2 * collatzT m : ℕ) : ℤ) = m := by rw [T_even hm]
      have e2 : ((2 * collatzT m' : ℕ) : ℤ) = m' := by rw [T_even (by omega : m' % 2 = 0)]
      push_cast at e1 e2
      have : (m : ℤ) - m' = 2 * ((collatzT m : ℤ) - collatzT m') := by linarith
      rw [this, pow_succ, mul_comm ((2 : ℤ) ^ j) 2]
      exact mul_dvd_mul_left 2 ih
    · have e1 : ((2 * collatzT m : ℕ) : ℤ) = ((3 * m + 1 : ℕ) : ℤ) := by rw [T_odd hm]
      have e2 : ((2 * collatzT m' : ℕ) : ℤ) = ((3 * m' + 1 : ℕ) : ℤ) := by
        rw [T_odd (by omega : m' % 2 = 1)]
      push_cast at e1 e2
      have : 3 * ((m : ℤ) - m') = 2 * ((collatzT m : ℤ) - collatzT m') := by linarith
      have hd : (2 : ℤ) ^ (j + 1) ∣ 3 * ((m : ℤ) - m') := by
        rw [this, pow_succ, mul_comm ((2 : ℤ) ^ j) 2]
        exact mul_dvd_mul_left 2 ih
      have hc : IsCoprime ((2 : ℤ) ^ (j + 1)) 3 := IsCoprime.pow_left ⟨-1, 1, by norm_num⟩
      exact hc.dvd_of_dvd_mul_left hd

/-- `B + 1` consecutive odd points starting at `x` force
`2^(B+1) ∣ x + 1`. -/
theorem run_dvd : ∀ (B x : ℕ), (∀ k ≤ B, collatzT^[k] x % 2 = 1) → 2 ^ (B + 1) ∣ x + 1
  | 0, x, h => by
    have := h 0 le_rfl
    simp only [Function.iterate_zero, id_eq] at this
    exact Nat.dvd_of_mod_eq_zero (by omega)
  | B + 1, x, h => by
    have hx : x % 2 = 1 := h 0 (by omega)
    have ih := run_dvd B (collatzT x) (fun k hk => by
      have := h (k + 1) (by omega)
      simpa only [Function.iterate_succ_apply] using this)
    have e := T_odd hx
    have h2 : 2 ^ (B + 1 + 1) ∣ 3 * (x + 1) := by
      have : 3 * (x + 1) = 2 * (collatzT x + 1) := by omega
      rw [this, pow_succ, mul_comm (2 ^ (B + 1)) 2]
      exact mul_dvd_mul_left 2 ih
    exact (Nat.Coprime.pow_left _ (by norm_num : Nat.Coprime 2 3)).dvd_of_dvd_mul_left h2

/-- The length-`j` shortcut parity word of `m`. -/
def parityWord (j m : ℕ) : Fin j → Bool :=
  fun k => decide (collatzT^[k.val] m % 2 = 1)

theorem not_hasRun_parityWord {B m : ℕ} (hm : m ∈ survivorSet B) (j : ℕ) :
    ¬ HasRun B j (parityWord j m) := by
  rintro ⟨i, hij, hrun⟩
  have hodd : ∀ k ≤ B, collatzT^[k] (collatzT^[i] m) % 2 = 1 := by
    intro k hk
    have := hrun ⟨i + k, by omega⟩ (by simp) (by simp; omega)
    simp only [parityWord, decide_eq_true_eq] at this
    rw [← Function.iterate_add_apply, Nat.add_comm k i]
    exact this
  have hd := run_dvd B _ hodd
  have hi : Odd (collatzT^[i] m) := Nat.odd_iff.mpr (by simpa using hodd 0 (Nat.zero_le _))
  have hB := hm.2 i hi
  rw [padicValNat_dvd_iff_le (by omega)] at hd
  unfold depth at hB
  omega

theorem parityWord_injOn (j : ℕ) :
    Set.InjOn (parityWord j) (Set.Ico (2 ^ j) (2 ^ (j + 1))) := by
  intro m hm m' hm' he
  have hpar : ∀ k < j, collatzT^[k] m % 2 = collatzT^[k] m' % 2 := by
    intro k hk
    have := congrFun he ⟨k, hk⟩
    simp only [parityWord] at this
    rcases Nat.mod_two_eq_zero_or_one (collatzT^[k] m) with h1 | h1 <;>
      rcases Nat.mod_two_eq_zero_or_one (collatzT^[k] m') with h2 | h2 <;>
      simp_all
  have hd := parity_congr j m m' hpar
  simp only [Set.mem_Ico] at hm hm'
  have a1 : (2 : ℤ) ^ j ≤ m := by exact_mod_cast hm.1
  have a2 : (m : ℤ) < 2 ^ (j + 1) := by exact_mod_cast hm.2
  have b1 : (2 : ℤ) ^ j ≤ m' := by exact_mod_cast hm'.1
  have b2 : (m' : ℤ) < 2 ^ (j + 1) := by exact_mod_cast hm'.2
  rw [pow_succ] at a2 b2
  have : (m : ℤ) - m' = 0 := by
    apply Int.eq_zero_of_abs_lt_dvd hd
    rw [abs_lt]
    constructor <;> linarith
  omega

theorem occupancy_bound (B j : ℕ) :
    (survivorSet B ∩ Set.Ico (2 ^ j) (2 ^ (j + 1))).ncard ≤ avoidCount B j := by
  have h := Set.ncard_le_ncard_of_injOn (parityWord j) (t := {w | ¬ HasRun B j w})
    (fun m hm => not_hasRun_parityWord hm.1 j)
    ((parityWord_injOn j).mono Set.inter_subset_right) (Set.toFinite _)
  exact h.trans_eq (Nat.card_coe_set_eq _).symm

theorem avoidCount_zero (B : ℕ) : avoidCount B 0 = 1 := by
  have h : ∀ w : Fin 0 → Bool, ¬ HasRun B 0 w := by
    rintro w ⟨i, hi, -⟩
    omega
  rw [avoidCount, Nat.card_congr (Equiv.subtypeUnivEquiv h)]
  simp

/-! ## The avoidance language -/

/-- The number of trailing ones of a binary word. -/
def trailOnes : (n : ℕ) → (Fin n → Bool) → ℕ
  | 0, _ => 0
  | n + 1, w => if w (Fin.last n) then trailOnes n (Fin.init w) + 1 else 0

theorem trailOnes_snoc (n : ℕ) (w : Fin n → Bool) (b : Bool) :
    trailOnes (n + 1) (Fin.snoc w b) = if b then trailOnes n w + 1 else 0 := by
  simp [trailOnes, Fin.init_snoc, Fin.snoc_last]

theorem trailOnes_le : ∀ (n : ℕ) (w : Fin n → Bool), trailOnes n w ≤ n
  | 0, _ => le_rfl
  | n + 1, w => by
    have := trailOnes_le n (Fin.init w)
    simp only [trailOnes]
    split_ifs <;> omega

theorem trailOnes_spec : ∀ (n : ℕ) (w : Fin n → Bool) (k : Fin n),
    n ≤ k.val + trailOnes n w → w k = true
  | 0, _, k, _ => k.elim0
  | n + 1, w, k, hk => by
    simp only [trailOnes] at hk
    split_ifs at hk with hl
    · rcases Fin.eq_castSucc_or_eq_last k with ⟨k', rfl⟩ | rfl
      · have := trailOnes_spec n (Fin.init w) k' (by simp at hk; omega)
        simpa [Fin.init] using this
      · exact hl
    · have := k.isLt; omega

theorem trailOnes_ge : ∀ (n c : ℕ) (w : Fin n → Bool), c ≤ n →
    (∀ k : Fin n, n ≤ k.val + c → w k = true) → c ≤ trailOnes n w
  | 0, c, _, hc, _ => by simp at hc; simp [hc]
  | n + 1, 0, _, _, _ => Nat.zero_le _
  | n + 1, c + 1, w, hc, h => by
    have hl : w (Fin.last n) = true := h _ (by simp)
    simp only [trailOnes, hl, ite_true]
    have := trailOnes_ge n c (Fin.init w) (by omega) (fun k hk => by
      simpa [Fin.init] using h k.castSucc (by simp; omega))
    omega

theorem hasRun_snoc (B n : ℕ) (w : Fin n → Bool) (b : Bool) :
    HasRun B (n + 1) (Fin.snoc w b) ↔ HasRun B n w ∨ (b = true ∧ B ≤ trailOnes n w) := by
  constructor
  · rintro ⟨i, hi, hr⟩
    by_cases hin : i + (B + 1) ≤ n
    · refine Or.inl ⟨i, hin, fun k hk1 hk2 => ?_⟩
      have := hr k.castSucc (by simpa using hk1) (by simpa using hk2)
      simpa [Fin.snoc_castSucc] using this
    · have hlast := hr (Fin.last n) (by simp; omega) (by simp; omega)
      rw [Fin.snoc_last] at hlast
      refine Or.inr ⟨hlast, trailOnes_ge n B w (by omega) (fun k hk => ?_)⟩
      have := hr k.castSucc (by simp; omega) (by simp; omega)
      simpa [Fin.snoc_castSucc] using this
  · rintro (⟨i, hi, hr⟩ | ⟨hb, hB⟩)
    · refine ⟨i, by omega, fun k hk1 hk2 => ?_⟩
      rcases Fin.eq_castSucc_or_eq_last k with ⟨k', rfl⟩ | rfl
      · rw [Fin.snoc_castSucc]
        exact hr k' (by simpa using hk1) (by simpa using hk2)
      · simp at hk2; omega
    · have := trailOnes_le n w
      refine ⟨n - B, by omega, fun k hk1 hk2 => ?_⟩
      rcases Fin.eq_castSucc_or_eq_last k with ⟨k', rfl⟩ | rfl
      · rw [Fin.snoc_castSucc]
        exact trailOnes_spec n w k' (by simp at hk1; omega)
      · rw [Fin.snoc_last]; exact hb

theorem trailOnes_le_of_not_hasRun {B n : ℕ} {w : Fin n → Bool} (h : ¬ HasRun B n w) :
    trailOnes n w ≤ B := by
  by_contra hc
  have := trailOnes_le n w
  exact h ⟨n - (B + 1), by omega, fun k hk1 _ => trailOnes_spec n w k (by omega)⟩

theorem sum_snoc {M : Type*} [AddCommMonoid M] (n : ℕ) (f : (Fin (n + 1) → Bool) → M) :
    ∑ v, f v = ∑ w : Fin n → Bool, (f (Fin.snoc w false) + f (Fin.snoc w true)) := by
  rw [← (Fin.snocEquiv (fun _ => Bool)).sum_comp, Fintype.sum_prod_type, Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro w _
  rw [Fintype.sum_bool, add_comm]
  rfl

/-- The waiting-time weight `phi c = 2^(B+2) - 2^(c+1)`. -/
noncomputable def phi (B c : ℕ) : ℝ :=
  2 ^ (B + 2) - 2 ^ (c + 1)

open Classical in
/-- The weighted count of avoiding words of length `n`. -/
noncomputable def potential (B n : ℕ) : ℝ :=
  ∑ w : Fin n → Bool, if HasRun B n w then 0 else phi B (trailOnes n w)

open Classical in
/-- The count of avoiding words of length `n`, in ℝ. -/
noncomputable def aliveCount (B n : ℕ) : ℝ :=
  ∑ w : Fin n → Bool, if HasRun B n w then 0 else 1

open Classical in
theorem avoidCount_eq (B n : ℕ) : (avoidCount B n : ℝ) = aliveCount B n := by
  rw [avoidCount, Nat.card_eq_fintype_card, Fintype.card_subtype, Finset.card_filter, aliveCount]
  push_cast
  apply Finset.sum_congr rfl
  intro w _
  split_ifs <;> simp_all

theorem phi_succ (B c : ℕ) : phi B 0 + phi B (c + 1) = 2 * phi B c - 2 := by
  simp only [phi]; ring

theorem phi_top (B : ℕ) : phi B (B + 1) = 0 := by
  simp only [phi]; ring

theorem phi_nonneg {B c : ℕ} (h : c ≤ B + 1) : 0 ≤ phi B c := by
  simp only [phi, sub_nonneg]
  exact pow_le_pow_right₀ (by norm_num) (by omega)

theorem phi_le (B c : ℕ) : phi B c ≤ 2 ^ (B + 2) := by
  simp only [phi]
  have : (0 : ℝ) < 2 ^ (c + 1) := by positivity
  linarith

open Classical in
theorem potential_succ (B n : ℕ) :
    potential B (n + 1) = 2 * potential B n - 2 * aliveCount B n := by
  rw [potential, sum_snoc, potential, aliveCount, Finset.mul_sum, Finset.mul_sum,
    ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro w _
  simp only [hasRun_snoc, trailOnes_snoc]
  by_cases hw : HasRun B n w
  · simp [hw]
  · have hle := trailOnes_le_of_not_hasRun hw
    rcases Nat.lt_or_ge (trailOnes n w) B with hlt | hge
    · have : ¬ B ≤ trailOnes n w := by omega
      simp only [hw, this, false_or, Bool.false_eq_true, false_and, ite_false, true_and,
        ite_true, mul_one]
      exact phi_succ B _
    · have heq : trailOnes n w = B := by omega
      simp only [hw, hge, false_or, Bool.false_eq_true, false_and, ite_false, true_and,
        ite_true, mul_one, add_zero]
      rw [← phi_succ, heq, phi_top, add_zero]

theorem potential_zero (B : ℕ) : potential B 0 = 2 ^ (B + 2) - 2 := by
  have h : ∀ w : Fin 0 → Bool, ¬ HasRun B 0 w := by
    rintro w ⟨i, hi, -⟩
    omega
  rw [potential, Fintype.sum_unique]
  simp only [h, ite_false]
  simp [phi, trailOnes]

theorem potential_nonneg (B n : ℕ) : 0 ≤ potential B n := by
  apply Finset.sum_nonneg
  intro w _
  split_ifs with hw
  · exact le_rfl
  · exact phi_nonneg (by have := trailOnes_le_of_not_hasRun hw; omega)

theorem potential_le (B n : ℕ) : potential B n ≤ 2 ^ (B + 2) * aliveCount B n := by
  rw [potential, aliveCount, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro w _
  split_ifs
  · simp
  · rw [mul_one]; exact phi_le B _

theorem aliveCount_nonneg (B n : ℕ) : 0 ≤ aliveCount B n := by
  apply Finset.sum_nonneg
  intro w _
  split_ifs <;> norm_num

theorem partial_avoid (B n : ℕ) :
    ∑ j ∈ Finset.range n, aliveCount B j / 2 ^ j =
      potential B 0 - potential B n / 2 ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, potential_succ]
    field_simp
    ring

/-- `sum_(j>=0) F_B(j)/2^j = 2^(B+2)-2`. -/
theorem hasSum_avoid (B : ℕ) :
    HasSum (fun j : ℕ => (avoidCount B j : ℝ) / 2 ^ j) (2 ^ (B + 2) - 2) := by
  simp only [avoidCount_eq]
  have hnn : ∀ j, 0 ≤ aliveCount B j / 2 ^ j := fun j => by
    have := aliveCount_nonneg B j; positivity
  have hsum : Summable (fun j => aliveCount B j / 2 ^ j) := by
    apply summable_of_sum_range_le hnn (c := potential B 0)
    intro n
    rw [partial_avoid]
    have := potential_nonneg B n
    have : 0 ≤ potential B n / 2 ^ n := by positivity
    linarith
  have h0 := hsum.tendsto_atTop_zero
  have hP : Tendsto (fun n => potential B n / 2 ^ n) atTop (𝓝 0) := by
    have h1 : Tendsto (fun n => 2 ^ (B + 2) * (aliveCount B n / 2 ^ n)) atTop (𝓝 0) := by
      simpa using h0.const_mul ((2 : ℝ) ^ (B + 2))
    apply squeeze_zero (fun n => by have := potential_nonneg B n; positivity) _ h1
    intro n
    rw [mul_div_assoc']
    gcongr
    exact potential_le B n
  rw [hasSum_iff_tendsto_nat_of_nonneg hnn, ← potential_zero]
  simp only [partial_avoid]
  simpa using (tendsto_const_nhds (x := potential B 0)).sub hP

/-! ## Reciprocal mass -/

/-- A finite set of survivors has reciprocal sum at most `2^(B+2)-2`. -/
theorem finite_recip_le (B : ℕ) (u : Finset ℕ) (hu : ∀ m ∈ u, m ∈ survivorSet B) :
    ∑ m ∈ u, (1 : ℝ) / m ≤ 2 ^ (B + 2) - 2 := by
  classical
  rw [← Finset.sum_fiberwise_of_maps_to (g := Nat.log 2) (t := u.image (Nat.log 2))
    (fun m hm => Finset.mem_image_of_mem _ hm)]
  calc ∑ j ∈ u.image (Nat.log 2), ∑ m ∈ u with Nat.log 2 m = j, (1 : ℝ) / m
      ≤ ∑ j ∈ u.image (Nat.log 2), (avoidCount B j : ℝ) / 2 ^ j := by
        apply Finset.sum_le_sum
        intro j _
        calc ∑ m ∈ u with Nat.log 2 m = j, (1 : ℝ) / m
            ≤ ∑ m ∈ u with Nat.log 2 m = j, (1 : ℝ) / 2 ^ j := by
              apply Finset.sum_le_sum
              intro m hm
              rw [Finset.mem_filter] at hm
              have hm0 : m ≠ 0 := by
                have := (hu m hm.1).1
                rintro rfl
                simp at this
              have : 2 ^ j ≤ m := hm.2 ▸ Nat.pow_log_le_self 2 hm0
              apply one_div_le_one_div_of_le (by positivity)
              exact_mod_cast this
          _ = ((u.filter (fun m => Nat.log 2 m = j)).card : ℝ) / 2 ^ j := by
              rw [Finset.sum_const, nsmul_eq_mul]
              ring
          _ ≤ (avoidCount B j : ℝ) / 2 ^ j := by
              gcongr
              have hsub : ((u.filter (fun m => Nat.log 2 m = j) : Finset ℕ) : Set ℕ) ⊆
                  survivorSet B ∩ Set.Ico (2 ^ j) (2 ^ (j + 1)) := by
                intro m hm
                rw [Finset.mem_coe, Finset.mem_filter] at hm
                have hm0 : m ≠ 0 := by
                  have := (hu m hm.1).1
                  rintro rfl
                  simp at this
                refine ⟨hu m hm.1, hm.2 ▸ Nat.pow_log_le_self 2 hm0, ?_⟩
                have := Nat.lt_pow_succ_log_self (by norm_num : 1 < 2) m
                rw [hm.2] at this
                exact this
              calc (u.filter (fun m => Nat.log 2 m = j)).card
                  = ((u.filter (fun m => Nat.log 2 m = j) : Finset ℕ) : Set ℕ).ncard :=
                    (Set.ncard_coe_finset _).symm
                _ ≤ (survivorSet B ∩ Set.Ico (2 ^ j) (2 ^ (j + 1))).ncard :=
                    Set.ncard_le_ncard hsub ((Set.finite_Ico _ _).subset Set.inter_subset_right)
                _ ≤ avoidCount B j := occupancy_bound B j
    _ ≤ 2 ^ (B + 2) - 2 :=
        sum_le_hasSum _ (fun j _ => by positivity) (hasSum_avoid B)

theorem finite_recip_subtype_le (B : ℕ) (u : Finset (survivorSet B)) :
    ∑ m ∈ u, (1 : ℝ) / ((m : ℕ) : ℝ) ≤ 2 ^ (B + 2) - 2 := by
  have := finite_recip_le B (u.map (Function.Embedding.subtype _)) (by
    intro m hm
    rw [Finset.mem_map] at hm
    obtain ⟨x, _, rfl⟩ := hm
    exact x.2)
  rwa [Finset.sum_map] at this

theorem summable_recip (B : ℕ) :
    Summable (fun m : survivorSet B => (1 : ℝ) / ((m : ℕ) : ℝ)) :=
  summable_of_sum_le (c := 2 ^ (B + 2) - 2) (fun m => by positivity)
    (finite_recip_subtype_le B)

theorem tsum_recip_le (B : ℕ) :
    ∑' m : survivorSet B, (1 : ℝ) / ((m : ℕ) : ℝ) ≤
      ∑' j : ℕ, (avoidCount B j : ℝ) / 2 ^ j := by
  rw [(hasSum_avoid B).tsum_eq]
  exact Real.tsum_le_of_sum_le (fun m => by positivity) (finite_recip_subtype_le B)

/-! ## Carries and digit sums -/

theorem carryIn_eq (a b : ℕ) : ∀ k, carryIn a b k = (a % 2 ^ k + b % 2 ^ k) / 2 ^ k
  | 0 => by simp [carryIn, Nat.mod_one]
  | k + 1 => by
    rw [carryIn, carryIn_eq a b k, Nat.mod_pow_succ, Nat.mod_pow_succ (x := b)]
    have hk : 0 < 2 ^ k := by positivity
    rw [show a % 2 ^ k + 2 ^ k * (a / 2 ^ k % 2) + (b % 2 ^ k + 2 ^ k * (b / 2 ^ k % 2))
        = (a % 2 ^ k + b % 2 ^ k) + 2 ^ k * (a / 2 ^ k % 2 + b / 2 ^ k % 2) by ring,
      pow_succ, ← Nat.div_div_eq_div_mul, Nat.add_mul_div_left _ _ hk]
    congr 1
    ring

theorem div_eq_one_iff_of_lt {L p : ℕ} (hp : 0 < p) (hL : L < 2 * p) :
    L / p = 1 ↔ p ≤ L := by
  have h1 : L / p < 2 := Nat.div_lt_of_lt_mul (by linarith)
  have h2 : 1 ≤ L / p ↔ 1 * p ≤ L := Nat.le_div_iff_mul_le hp
  generalize L / p = q at h1 h2 ⊢
  omega

theorem carryCount_eq_kummer (a b : ℕ) : carryCount a b =
    ((Finset.Ico 1 (a + b + 2)).filter (fun i => 2 ^ i ≤ a % 2 ^ i + b % 2 ^ i)).card := by
  have hlt : ∀ i, a % 2 ^ i + b % 2 ^ i < 2 * 2 ^ i := fun i => by
    have := Nat.mod_lt a (show 0 < 2 ^ i by positivity)
    have := Nat.mod_lt b (show 0 < 2 ^ i by positivity)
    omega
  rw [carryCount]
  apply Finset.card_nbij' (fun k => k + 1) (fun i => i - 1)
  · intro k hk
    simp only [Finset.coe_filter, Set.mem_ofPred_eq, Finset.mem_range, Finset.mem_Ico] at hk ⊢
    rw [carryIn_eq, div_eq_one_iff_of_lt (by positivity) (hlt _)] at hk
    exact ⟨by omega, hk.2⟩
  · intro i hi
    simp only [Finset.coe_filter, Set.mem_ofPred_eq, Finset.mem_range, Finset.mem_Ico] at hi ⊢
    rw [carryIn_eq, div_eq_one_iff_of_lt (by positivity) (hlt _),
      show i - 1 + 1 = i by omega]
    exact ⟨by omega, hi.2⟩
  · intro k _
    simp
  · intro i hi
    simp only [Finset.coe_filter, Set.mem_ofPred_eq, Finset.mem_Ico] at hi
    simp only
    omega

/-- Kummer's carry count: `c(a, b) = s_2(a) + s_2(b) - s_2(a + b)`. -/
theorem carryCount_eq (a b : ℕ) :
    carryCount a b = digitSum a + digitSum b - digitSum (a + b) := by
  have h1 := padicValNat_choose' (p := 2) (n := b) (k := a) (b := a + b + 2)
    (by have := Nat.log_le_self 2 (b + a); omega)
  have h2 := sub_one_mul_padicValNat_choose_eq_sub_sum_digits' (p := 2) (k := a) (n := b)
  rw [carryCount_eq_kummer, ← h1, Nat.add_comm a b]
  simpa [digitSum] using h2

theorem digitSum_rec (n : ℕ) : digitSum n = n % 2 + digitSum (n / 2) := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [digitSum]
  · rw [digitSum, Nat.digits_def' (by norm_num) hn, List.sum_cons]
    rfl

theorem digitSum_two_mul (n : ℕ) : digitSum (2 * n) = digitSum n := by
  rw [digitSum_rec]
  simp

theorem digitSum_two_mul_add_one (n : ℕ) : digitSum (2 * n + 1) = digitSum n + 1 := by
  rw [digitSum_rec]
  have h1 : (2 * n + 1) % 2 = 1 := by omega
  have h2 : (2 * n + 1) / 2 = n := by omega
  rw [h1, h2]
  ring

theorem digitSum_two_pow_mul (k n : ℕ) : digitSum (2 ^ k * n) = digitSum n := by
  induction k with
  | zero => simp
  | succ k ih => rw [pow_succ, mul_comm (2 ^ k) 2, mul_assoc, digitSum_two_mul, ih]

/-- `s_2(x+1) + v_2(x+1) = s_2(x) + 1`: adding one clears the trailing
ones. -/
theorem digitSum_succ_add (x : ℕ) :
    digitSum (x + 1) + padicValNat 2 (x + 1) = digitSum x + 1 := by
  induction x using Nat.strong_induction_on with
  | _ x ih =>
    rcases Nat.mod_two_eq_zero_or_one x with hx | hx
    · have h1 : padicValNat 2 (x + 1) = 0 := padicValNat.eq_zero_of_not_dvd (by omega)
      obtain ⟨y, rfl⟩ : ∃ y, x = 2 * y := ⟨x / 2, by omega⟩
      rw [h1, digitSum_two_mul_add_one, digitSum_two_mul]
    · obtain ⟨y, rfl⟩ : ∃ y, x = 2 * y + 1 := ⟨x / 2, by omega⟩
      have hy := ih y (by omega)
      have e : 2 * y + 1 + 1 = 2 * (y + 1) := by ring
      rw [e, digitSum_two_mul, padicValNat.mul (by norm_num) (by omega),
        padicValNat.self (by norm_num), digitSum_two_mul_add_one]
      omega

theorem two_pow_digitSum_le (x : ℕ) : 2 ^ digitSum x ≤ x + 1 := by
  induction x using Nat.strong_induction_on with
  | _ x ih =>
    rcases Nat.eq_zero_or_pos x with rfl | hx
    · simp [digitSum]
    · have h := ih (x / 2) (by omega)
      rw [digitSum_rec, pow_add]
      rcases Nat.mod_two_eq_zero_or_one x with h2 | h2
      · rw [h2]
        simp only [pow_zero, one_mul]
        omega
      · rw [h2]
        simp only [pow_one]
        omega

/-! ## Successive odd points -/

theorem halve_iterate : ∀ (n w : ℕ), (∀ j < n, Even (collatzT^[j] w)) →
    collatzT^[n] w * 2 ^ n = w
  | 0, w, _ => by simp
  | n + 1, w, h => by
    have ih := halve_iterate n w (fun j hj => h j (by omega))
    have he := T_even (Nat.even_iff.mp (h n (by omega)))
    rw [Function.iterate_succ_apply', pow_succ,
      show collatzT (collatzT^[n] w) * (2 ^ n * 2) =
        2 * collatzT (collatzT^[n] w) * 2 ^ n by ring, he, ih]

theorem IsSuccessiveOddPoints.odd {x : ℕ → ℕ} (hx : IsSuccessiveOddPoints x) :
    ∀ i, Odd (x i)
  | 0 => hx.1
  | i + 1 => by
    obtain ⟨k, -, hk, -, he⟩ := hx.2 i
    rw [← he]
    exact hk

/-- The Syracuse relation `3 x_i + 1 = 2^k x_(i+1)` with `k ≥ 1`. -/
theorem succ_rel {x : ℕ → ℕ} (hx : IsSuccessiveOddPoints x) (i : ℕ) :
    ∃ k, 1 ≤ k ∧ 3 * x i + 1 = 2 ^ k * x (i + 1) := by
  obtain ⟨k, hk1, -, hke, he⟩ := hx.2 i
  refine ⟨k, hk1, ?_⟩
  have h2 := T_odd (Nat.odd_iff.mp (hx.odd i))
  obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
  have hh := halve_iterate k' (collatzT (x i)) (fun j hj => by
    have := hke (j + 1) (by omega) (by omega)
    rwa [Function.iterate_succ_apply] at this)
  rw [← Function.iterate_succ_apply, he] at hh
  rw [← h2, ← hh, pow_succ]
  ring

/-- One step of the carry telescope:
`s_2(x_i) - c_i ≤ s_2(x_(i+1)) - s_2(x_i) + B - 1`. -/
theorem step_le {B : ℕ} {x : ℕ → ℕ} (hx : IsSuccessiveOddPoints x)
    (hB : ∀ i, depth (x i) ≤ B) (i : ℕ) :
    (digitSum (x i) : ℝ) - carryCount (2 * x i) (x i + 1) ≤
      digitSum (x (i + 1)) - digitSum (x i) + B - 1 := by
  obtain ⟨k, _, hk⟩ := succ_rel hx i
  have hc := carryCount_eq (2 * x i) (x i + 1)
  rw [show 2 * x i + (x i + 1) = 3 * x i + 1 by ring, hk, digitSum_two_pow_mul,
    digitSum_two_mul] at hc
  have hs := digitSum_succ_add (x i)
  have ht := hB i
  unfold depth at ht
  have hn : digitSum (x i) + digitSum (x i) + 1 ≤
      carryCount (2 * x i) (x i + 1) + digitSum (x (i + 1)) + B := by omega
  have hr : ((digitSum (x i) + digitSum (x i) + 1 : ℕ) : ℝ) ≤
      ((carryCount (2 * x i) (x i + 1) + digitSum (x (i + 1)) + B : ℕ) : ℝ) := by
    exact_mod_cast hn
  push_cast at hr
  linarith

theorem cesaro_sum_le {B : ℕ} {x : ℕ → ℕ} (hx : IsSuccessiveOddPoints x)
    (hB : ∀ i, depth (x i) ≤ B) (n : ℕ) :
    ∑ i ∈ Finset.range n, ((digitSum (x i) : ℝ) - carryCount (2 * x i) (x i + 1)) ≤
      digitSum (x n) - digitSum (x 0) + n * ((B : ℝ) - 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    have := step_le hx hB n
    push_cast
    linarith

/-- `2^n (x_n + 1) ≤ 3^n (x_0 + 1)`. -/
theorem growth {x : ℕ → ℕ} (hx : IsSuccessiveOddPoints x) (n : ℕ) :
    2 ^ n * (x n + 1) ≤ 3 ^ n * (x 0 + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    obtain ⟨k, hk1, hk⟩ := succ_rel hx n
    have h2 : 2 * x (n + 1) ≤ 2 ^ k * x (n + 1) :=
      Nat.mul_le_mul_right _ (by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) hk1)
    have hstep : 2 * (x (n + 1) + 1) ≤ 3 * (x n + 1) := by omega
    calc 2 ^ (n + 1) * (x (n + 1) + 1) = 2 ^ n * (2 * (x (n + 1) + 1)) := by ring
      _ ≤ 2 ^ n * (3 * (x n + 1)) := Nat.mul_le_mul_left _ hstep
      _ = 3 * (2 ^ n * (x n + 1)) := by ring
      _ ≤ 3 * (3 ^ n * (x 0 + 1)) := Nat.mul_le_mul_left _ ih
      _ = 3 ^ (n + 1) * (x 0 + 1) := by ring

theorem digitSum_orbit_le {x : ℕ → ℕ} (hx : IsSuccessiveOddPoints x) (n : ℕ) :
    (digitSum (x n) : ℝ) + n ≤ n * Real.logb 2 3 + Real.logb 2 (x 0 + 1) := by
  have h1 := two_pow_digitSum_le (x n)
  have h2 := growth hx n
  have h3 : 2 ^ digitSum (x n) * 2 ^ n ≤ 3 ^ n * (x 0 + 1) :=
    calc 2 ^ digitSum (x n) * 2 ^ n ≤ (x n + 1) * 2 ^ n := Nat.mul_le_mul_right _ h1
      _ = 2 ^ n * (x n + 1) := by ring
      _ ≤ _ := h2
  have h4 : (2 : ℝ) ^ digitSum (x n) * 2 ^ n ≤ 3 ^ n * ((x 0 : ℝ) + 1) := by
    exact_mod_cast h3
  have h5 := Real.logb_le_logb_of_le (b := 2) (by norm_num) (by positivity) h4
  rw [Real.logb_mul (by positivity) (by positivity), Real.logb_mul (by positivity) (by positivity),
    Real.logb_pow, Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at h5
  linarith

theorem logb_four_thirds : Real.logb 2 (4 / 3) = 2 - Real.logb 2 3 := by
  rw [Real.logb_div (by norm_num) (by norm_num), show (4 : ℝ) = 2 ^ 2 by norm_num,
    Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
  ring

/-- `log_2(4/3) > 83/200`, from `3^200 < 2^317`. -/
theorem logb_four_thirds_gt : (83 / 200 : ℝ) < Real.logb 2 (4 / 3) := by
  have h : Real.logb 2 ((2 : ℝ) ^ 83) < Real.logb 2 ((4 / 3 : ℝ) ^ 200) :=
    Real.logb_lt_logb (by norm_num) (by positivity) (by norm_num)
  rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at h
  push_cast at h
  linarith

theorem cesaro_le {B : ℕ} {x : ℕ → ℕ} (hx : IsSuccessiveOddPoints x)
    (hB : ∀ i, depth (x i) ≤ B) (n : ℕ) :
    ∑ i ∈ Finset.range n, ((digitSum (x i) : ℝ) - carryCount (2 * x i) (x i + 1)) ≤
      n * ((B : ℝ) - Real.logb 2 (4 / 3)) +
        (Real.logb 2 (x 0 + 1) - digitSum (x 0)) := by
  have h1 := cesaro_sum_le hx hB n
  have h2 := digitSum_orbit_le hx n
  rw [logb_four_thirds]
  nlinarith

theorem cesaroBound_holds : cesaroBound := by
  intro B _ x hx hB
  refine ⟨?_, by have := logb_four_thirds_gt; linarith⟩
  set L := (B : ℝ) - Real.logb 2 (4 / 3) with hL
  set C := Real.logb 2 (x 0 + 1) - digitSum (x 0) with hC
  apply le_of_forall_gt_imp_ge_of_dense
  intro a ha
  by_cases htop : a = ⊤
  · rw [htop]
    exact le_top
  have hbot : a ≠ ⊥ := ne_bot_of_gt ha
  rw [← EReal.coe_toReal htop hbot] at ha ⊢
  set r := a.toReal
  have hr : L < r := EReal.coe_lt_coe_iff.mp ha
  refine Filter.limsup_le_of_le (by isBoundedDefault) ?_
  rw [Filter.eventually_atTop]
  refine ⟨⌈C / (r - L)⌉₊ + 1, fun n hn => ?_⟩
  rw [EReal.coe_le_coe_iff]
  have hn0 : (0 : ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  have hnC : C ≤ n * (r - L) := by
    have h1 : C / (r - L) ≤ n :=
      (Nat.le_ceil _).trans (by exact_mod_cast (by omega : ⌈C / (r - L)⌉₊ ≤ n))
    rwa [div_le_iff₀ (by linarith)] at h1
  rw [cesaroMean, inv_mul_le_iff₀ hn0]
  have := cesaro_le hx hB n
  linarith

/-! ## Divergent tails -/

/-- The shortcut times of the successive odd points. -/
theorem IsSuccessiveOddPoints.times {x : ℕ → ℕ} (hx : IsSuccessiveOddPoints x) :
    ∃ σ : ℕ → ℕ, σ 0 = 0 ∧ (∀ i, σ i < σ (i + 1)) ∧
      (∀ i, collatzT^[σ i] (x 0) = x i) ∧
      ∀ i j, σ i < j → j < σ (i + 1) → Even (collatzT^[j] (x 0)) := by
  choose k hk1 _ hke he using hx.2
  have hval : ∀ i, collatzT^[∑ l ∈ Finset.range i, k l] (x 0) = x i := by
    intro i
    induction i with
    | zero => simp
    | succ i ih => rw [Finset.sum_range_succ, add_comm, Function.iterate_add_apply, ih, he]
  refine ⟨fun i => ∑ l ∈ Finset.range i, k l, by simp, fun i => ?_, hval,
    fun i j h1 h2 => ?_⟩
  · simp only [Finset.sum_range_succ]
    have := hk1 i
    omega
  · simp only [Finset.sum_range_succ] at h1 h2
    have := hke i (j - ∑ l ∈ Finset.range i, k l) (by omega) (by omega)
    rwa [← hval i, ← Function.iterate_add_apply, Nat.sub_add_cancel h1.le] at this

/-- Every odd point of the orbit of `x_0` is one of the `x_i`. -/
theorem odd_point_mem {x : ℕ → ℕ} (hx : IsSuccessiveOddPoints x) (n : ℕ)
    (hn : Odd (collatzT^[n] (x 0))) : ∃ i, collatzT^[n] (x 0) = x i := by
  obtain ⟨σ, h0, hlt, hval, hev⟩ := hx.times
  have hloc : ∀ n, ∃ i, σ i ≤ n ∧ n < σ (i + 1) := by
    intro n
    induction n with
    | zero => exact ⟨0, by rw [h0], by have := hlt 0; omega⟩
    | succ n ih =>
      obtain ⟨i, hi1, hi2⟩ := ih
      by_cases h : n + 1 < σ (i + 1)
      · exact ⟨i, by omega, h⟩
      · exact ⟨i + 1, by omega, by have := hlt (i + 1); omega⟩
  obtain ⟨i, hi1, hi2⟩ := hloc n
  rcases Nat.eq_or_lt_of_le hi1 with h | h
  · exact ⟨i, by rw [← h, hval]⟩
  · exact absurd (hev i n h hi2) (Nat.not_even_iff_odd.mpr hn)

/-- Every odd point of the orbit of `x_0` is a survivor. -/
theorem survivor_of_odd {B : ℕ} {x : ℕ → ℕ} (hx : IsSuccessiveOddPoints x)
    (hB : ∀ i, depth (x i) ≤ B) (n : ℕ) (hn : Odd (collatzT^[n] (x 0))) :
    collatzT^[n] (x 0) ∈ survivorSet B := by
  refine ⟨hn, fun m hm => ?_⟩
  rw [← Function.iterate_add_apply] at hm ⊢
  obtain ⟨i, hi⟩ := odd_point_mem hx (m + n) hm
  rw [hi]
  exact hB i

/-- A divergent orbit never repeats a point. -/
theorem iterate_injective {y : ℕ} (hdiv : Tendsto (fun n => collatzT^[n] y) atTop atTop) :
    Function.Injective (fun n => collatzT^[n] y) := by
  intro a b hab
  simp only at hab
  by_contra hne
  wlog hlt : a < b generalizing a b
  · exact this hab.symm (Ne.symm hne) (by omega)
  have hper : ∀ q, collatzT^[a + q * (b - a)] y = collatzT^[a] y := by
    intro q
    induction q with
    | zero => simp
    | succ q ih =>
      rw [show a + (q + 1) * (b - a) = (b - a) + (a + q * (b - a)) by ring,
        Function.iterate_add_apply, ih, ← Function.iterate_add_apply,
        show b - a + a = b by omega, ← hab]
  obtain ⟨N, hN⟩ := eventually_atTop.mp (tendsto_atTop.mp hdiv (collatzT^[a] y + 1))
  have hNle : N ≤ N * (b - a) := Nat.le_mul_of_pos_right N (by omega)
  have := hN (a + N * (b - a)) (by omega)
  rw [hper] at this
  omega

/-- The reciprocal mass of the odd points of the length-`N` prefix. -/
noncomputable def oddRecip (y N : ℕ) : ℝ :=
  ∑ t ∈ (Finset.range N).filter (fun t => Odd (collatzT^[t] y)), (1 : ℝ) / (collatzT^[t] y)

/-- The multiplicative orbit inequality
`T^N(y) 2^N ≤ y 3^(O(N)) exp(1/3 · sum_(odd points) 1/z)`. -/
theorem orbit_mul_le (y : ℕ) (hy : 1 ≤ y) (N : ℕ) :
    (collatzT^[N] y : ℝ) * 2 ^ N ≤
      y * 3 ^ oddSteps y N * Real.exp ((1 / 3) * oddRecip y N) := by
  induction N with
  | zero => simp [oddSteps, oddRecip]
  | succ N ih =>
    set z := collatzT^[N] y with hz
    have hz1 : (1 : ℝ) ≤ z := by exact_mod_cast iterate_T_pos hy N
    have hO : oddSteps y (N + 1) = oddSteps y N + if Odd z then 1 else 0 := by
      simp only [oddSteps, Finset.card_filter, Finset.sum_range_succ, hz]
    have hR : oddRecip y (N + 1) = oddRecip y N + if Odd z then (1 : ℝ) / z else 0 := by
      simp only [oddRecip, Finset.sum_filter, Finset.sum_range_succ, hz]
    rw [Function.iterate_succ_apply', ← hz, hO, hR]
    by_cases ho : Odd z
    · simp only [ho, ite_true]
      have h2 : (2 * collatzT z : ℕ) = 3 * z + 1 := T_odd (Nat.odd_iff.mp ho)
      have h2' : 2 * (collatzT z : ℝ) = 3 * z + 1 := by exact_mod_cast h2
      have hexp : 1 + 1 / (3 * (z : ℝ)) ≤ Real.exp (1 / (3 * (z : ℝ))) := by
        linarith [Real.add_one_le_exp (1 / (3 * (z : ℝ)))]
      have hsplit : Real.exp (1 / 3 * (oddRecip y N + 1 / z)) =
          Real.exp (1 / 3 * oddRecip y N) * Real.exp (1 / (3 * (z : ℝ))) := by
        rw [← Real.exp_add]
        congr 1
        field_simp
      have hzpos : (0 : ℝ) < z := by linarith
      have h3 : (3 * (z : ℝ) + 1) = 3 * z * (1 + 1 / (3 * z)) := by
        field_simp
      have hpos : 0 ≤ Real.exp (1 / (3 * (z : ℝ))) := (Real.exp_pos _).le
      calc (collatzT z : ℝ) * 2 ^ (N + 1) = (3 * z + 1) * 2 ^ N := by
            rw [pow_succ, ← h2']; ring
        _ = 3 * (z * 2 ^ N) * (1 + 1 / (3 * z)) := by rw [h3]; ring
        _ ≤ 3 * (y * 3 ^ oddSteps y N * Real.exp (1 / 3 * oddRecip y N)) *
              Real.exp (1 / (3 * (z : ℝ))) := by
            have : (0 : ℝ) ≤ 1 + 1 / (3 * z) := by positivity
            have h4 : 3 * ((z : ℝ) * 2 ^ N) ≤
                3 * (y * 3 ^ oddSteps y N * Real.exp (1 / 3 * oddRecip y N)) := by linarith
            exact mul_le_mul h4 hexp this (by positivity)
        _ = y * 3 ^ (oddSteps y N + 1) * Real.exp (1 / 3 * (oddRecip y N + 1 / z)) := by
            rw [hsplit, pow_succ]; ring
    · simp only [ho, ite_false, add_zero]
      have h2 : (2 * collatzT z : ℕ) = z := T_even (Nat.even_iff.mp (Nat.not_odd_iff_even.mp ho))
      have h2' : 2 * (collatzT z : ℝ) = z := by exact_mod_cast h2
      calc (collatzT z : ℝ) * 2 ^ (N + 1) = z * 2 ^ N := by rw [pow_succ, ← h2']; ring
        _ ≤ _ := ih

theorem divergentTail_holds : divergentTail := by
  intro B _ x hx hB hdiv r W
  set y := collatzT^[r] (x 0) with hy
  have hx0 : 1 ≤ x 0 := by have := hx.1; rcases this with ⟨c, hc⟩; omega
  have hy1 : 1 ≤ y := iterate_T_pos hx0 r
  have hydiv : Tendsto (fun n => collatzT^[n] y) atTop atTop := by
    have := (tendsto_add_atTop_iff_nat r).mpr hdiv
    simpa only [hy, ← Function.iterate_add_apply] using this
  have hinj := iterate_injective hydiv
  have hK : ∀ N, oddRecip y N ≤ 2 ^ (B + 2) - 2 := by
    intro N
    rw [oddRecip, ← Finset.sum_image (f := fun m : ℕ => (1 : ℝ) / m)
      (g := fun t => collatzT^[t] y) (fun a _ b _ h => hinj h)]
    apply finite_recip_le
    intro m hm
    rw [Finset.mem_image] at hm
    obtain ⟨t, ht, rfl⟩ := hm
    rw [Finset.mem_filter] at ht
    have := survivor_of_odd hx hB (t + r) (by rw [Function.iterate_add_apply]; exact ht.2)
    rwa [Function.iterate_add_apply] at this
  set M : ℝ := y * 2 ^ W * Real.exp ((1 / 3) * (2 ^ (B + 2) - 2)) with hM
  have hev : ∀ᶠ N in atTop, M < (collatzT^[N] y : ℝ) :=
    (tendsto_natCast_atTop_atTop.comp hydiv).eventually_gt_atTop M
  obtain ⟨N0, hN0⟩ := eventually_atTop.mp hev
  apply (Set.finite_lt_nat N0).subset
  rintro N ⟨_, hN⟩
  simp only [Set.mem_ofPred_eq]
  by_contra hge
  push Not at hge
  have h1 := hN0 N hge
  have h2 := orbit_mul_le y hy1 N
  have h3 := hK N
  have h2N : (2 : ℝ) ^ ((N : ℝ) + W) = 2 ^ N * 2 ^ W := by
    rw [Real.rpow_add (by norm_num), Real.rpow_natCast]
  have h4 : (collatzT^[N] y : ℝ) * 2 ^ N ≤ 2 ^ N * M := by
    calc (collatzT^[N] y : ℝ) * 2 ^ N
        ≤ y * 3 ^ oddSteps y N * Real.exp ((1 / 3) * oddRecip y N) := h2
      _ ≤ y * 2 ^ ((N : ℝ) + W) * Real.exp ((1 / 3) * (2 ^ (B + 2) - 2)) := by
          gcongr
      _ = 2 ^ N * M := by rw [h2N, hM]; ring
  have h5 : (0 : ℝ) < 2 ^ N := by positivity
  have h6 : (collatzT^[N] y : ℝ) ≤ M := by nlinarith
  linarith

/-! ## The claim -/

theorem claim : statement :=
  ⟨fun B _ => ⟨avoidCount_zero B, occupancy_bound B⟩,
    fun B _ => ⟨summable_recip B, tsum_recip_le B, hasSum_avoid B⟩,
    cesaroBound_holds, divergentTail_holds⟩

end Collatz.L785
